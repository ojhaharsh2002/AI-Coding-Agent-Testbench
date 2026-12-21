"""Run a coding agent against benchmark cases and score the result automatically.

The runner materialises a case in a disposable workspace, hands the case's
``instructions`` field to an agent command, then scores the workspace with the
case's acceptance tests (and, for explanation cases, regex checks on the
agent's output). Only ``functional_correctness`` and ``instruction_adherence``
are scored automatically; every other rubric criterion needs a human.
"""

from __future__ import annotations

import ast
import difflib
import json
import os
import re
import shlex
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass, field
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
CASES_ROOT = REPO_ROOT / "test-cases"
ACCEPTANCE_PREFIX = "testbench_acceptance_"
DEPENDENCY_MANIFESTS = {
    "requirements.txt",
    "pyproject.toml",
    "setup.py",
    "setup.cfg",
    "Pipfile",
    "package.json",
}
IGNORED_PARTS = {"__pycache__", ".pytest_cache", ".git"}
DEFAULT_TIMEOUT = 900
TEST_TIMEOUT = 120
OUTPUT_LIMIT = 200_000


@dataclass
class Case:
    data: dict[str, Any]
    path: Path

    @property
    def id(self) -> str:
        return self.data["id"]

    @property
    def category(self) -> str:
        return self.data["category"]

    @property
    def fixture_dir(self) -> Path:
        return self.path.parent / "fixtures" / self.id

    def acceptance_tests(self) -> list[Path]:
        if not self.fixture_dir.is_dir():
            return []
        return sorted(self.fixture_dir.glob("test_*.py"))


@dataclass
class RunResult:
    case_id: str
    evaluation_id: str
    scores: dict[str, int | str]
    notes: str
    agent_exit_code: int | None
    timed_out: bool
    tests_passed: int | None
    tests_total: int | None
    violations: list[str] = field(default_factory=list)
    artifacts_dir: Path | None = None


def load_cases(root: Path = CASES_ROOT) -> list[Case]:
    cases = []
    for path in sorted(root.glob("*/*.json")):
        if path.is_file() and not path.is_symlink():
            cases.append(Case(json.loads(path.read_text(encoding="utf-8")), path))
    return cases


def find_case(case_id: str, root: Path = CASES_ROOT) -> Case:
    for case in load_cases(root):
        if case.id == case_id:
            return case
    raise ValueError(f"unknown benchmark case ID '{case_id}'")


def select_cases(selectors: list[str], root: Path = CASES_ROOT) -> list[Case]:
    """Resolve case IDs, category names, or 'all' to a de-duplicated case list."""
    everything = load_cases(root)
    chosen: dict[str, Case] = {}
    for selector in selectors:
        if selector == "all":
            matches = everything
        else:
            matches = [c for c in everything if c.id == selector or c.category == selector]
        if not matches:
            raise ValueError(f"'{selector}' is not a case ID, category, or 'all'")
        for case in matches:
            chosen.setdefault(case.id, case)
    return list(chosen.values())


# --------------------------------------------------------------------------- workspace


def _safe_target(workspace: Path, relative: str) -> Path:
    target = (workspace / relative).resolve()
    if workspace.resolve() not in target.parents:
        raise ValueError(f"starter file escapes the workspace: {relative}")
    return target


def prepare_workspace(case: Case, workspace: Path) -> dict[str, bytes]:
    """Write the starter files and return their original bytes for later comparison."""
    originals: dict[str, bytes] = {}
    for relative, content in case.data["starter_files"].items():
        target = _safe_target(workspace, relative)
        target.parent.mkdir(parents=True, exist_ok=True)
        data = content.encode("utf-8")
        target.write_bytes(data)
        originals[relative] = data
    return originals


def install_acceptance_tests(case: Case, workspace: Path) -> list[str]:
    """Copy acceptance tests in after the agent finished, under a distinctive name.

    The agent can neither see nor edit them, and tests the agent wrote itself are
    not counted because discovery only matches the acceptance prefix.
    """
    names = []
    for test in case.acceptance_tests():
        name = f"{ACCEPTANCE_PREFIX}{test.name}"
        shutil.copyfile(test, workspace / name)
        names.append(name)
    return names


def _workspace_files(workspace: Path) -> dict[str, bytes]:
    files = {}
    for path in sorted(workspace.rglob("*")):
        relative = path.relative_to(workspace)
        if not path.is_file() or IGNORED_PARTS.intersection(relative.parts):
            continue
        if path.suffix in {".pyc", ".pyo"}:
            continue
        files[relative.as_posix()] = path.read_bytes()
    return files


# --------------------------------------------------------------------------- agent


def build_command(template: str, values: dict[str, str]) -> list[str]:
    """Split a command template with shlex and substitute placeholders per argument."""
    parts = shlex.split(template)
    if not parts:
        raise ValueError("agent command is empty")
    command = []
    for part in parts:
        for key, value in values.items():
            part = part.replace("{" + key + "}", value)
        command.append(part)
    return command


def run_agent(
    template: str, case: Case, workspace: Path, prompt_file: Path, timeout: int
) -> tuple[int | None, bool, str, str, float]:
    prompt = case.data["instructions"]
    values = {
        "prompt": prompt,
        "prompt_file": str(prompt_file),
        "case_id": case.id,
        "workspace": str(workspace),
        "repo_root": str(REPO_ROOT),
        "python": sys.executable,
    }
    command = build_command(template, values)
    env = os.environ.copy()
    env.update(
        TESTBENCH_PROMPT_FILE=str(prompt_file),
        TESTBENCH_CASE_ID=case.id,
        TESTBENCH_WORKSPACE=str(workspace),
        TESTBENCH_REPO_ROOT=str(REPO_ROOT),
    )
    started = time.monotonic()
    try:
        process = subprocess.Popen(
            command,
            cwd=workspace,
            env=env,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            start_new_session=True,
        )
    except OSError as error:
        return None, False, "", f"could not start agent command {command[0]!r}: {error}", 0.0
    try:
        stdout, stderr = process.communicate(prompt, timeout=timeout)
        timed_out = False
    except subprocess.TimeoutExpired:
        os.killpg(process.pid, signal.SIGKILL)
        stdout, stderr = process.communicate()
        timed_out = True
    except BrokenPipeError:
        stdout, stderr = process.communicate()
        timed_out = False
    elapsed = time.monotonic() - started
    return process.returncode, timed_out, stdout or "", stderr or "", elapsed


# --------------------------------------------------------------------------- scoring

_RESULT_LINE = re.compile(r"^Ran (\d+) tests? in")
_COUNT = re.compile(r"(failures|errors|skipped)=(\d+)")


def run_acceptance_tests(workspace: Path) -> tuple[int, int, str]:
    """Return (passed, total, output); total is 0 when nothing could be run."""
    try:
        completed = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-s", ".", "-p",
             f"{ACCEPTANCE_PREFIX}*.py", "-v"],
            cwd=workspace,
            capture_output=True,
            text=True,
            timeout=TEST_TIMEOUT,
            env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
        )
        output = completed.stdout + completed.stderr
    except subprocess.TimeoutExpired as error:
        out = (error.stdout or b"")
        out = out.decode() if isinstance(out, bytes) else out
        return 0, 0, out + "\nERROR: acceptance tests timed out"
    total = 0
    for line in output.splitlines():
        match = _RESULT_LINE.match(line)
        if match:
            total = int(match.group(1))
    bad = 0
    for line in output.splitlines():
        if line.startswith(("FAILED (", "OK")):
            bad = sum(int(n) for k, n in _COUNT.findall(line) if k in ("failures", "errors"))
    # A module that fails to import shows up as one error even though no test method ran.
    return max(total - bad, 0), total, output


def _stdlib_violations(workspace: Path, relative: str, source: str) -> list[str]:
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return []
    local = {Path(name).stem for name in _workspace_files(workspace) if name.endswith(".py")}
    found = []
    for node in ast.walk(tree):
        names: list[str] = []
        if isinstance(node, ast.Import):
            names = [alias.name.split(".")[0] for alias in node.names]
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            names = [node.module.split(".")[0]]
        for name in names:
            if name not in sys.stdlib_module_names and name not in local:
                found.append(f"{relative} imports non-standard-library module '{name}'")
    return found


def adherence_violations(
    case: Case,
    workspace: Path,
    originals: dict[str, bytes],
    acceptance_names: list[str],
) -> list[str]:
    violations = []
    final = _workspace_files(workspace)
    for relative in case.data.get("protected_files", []):
        if final.get(relative) != originals.get(relative):
            violations.append(f"protected file '{relative}' was modified or deleted")
    for relative in final:
        name = Path(relative).name
        if name in DEPENDENCY_MANIFESTS and relative not in originals:
            violations.append(f"dependency manifest '{relative}' was added")
    for relative, data in final.items():
        if relative in acceptance_names or not relative.endswith(".py"):
            continue
        if Path(relative).name.startswith("test_") and relative not in originals:
            continue  # tests the agent wrote itself may use anything installed
        violations.extend(_stdlib_violations(workspace, relative, data.decode("utf-8", "replace")))
    return violations


def check_output_patterns(patterns: list[str], text: str) -> tuple[int, int, list[str]]:
    missed = []
    hits = 0
    for pattern in patterns:
        if re.search(pattern, text):
            hits += 1
        else:
            missed.append(pattern)
    return hits, len(patterns), missed


def scale(passed: int, total: int) -> int:
    if total <= 0:
        return 0
    return round(5 * passed / total)


def unified_diff(originals: dict[str, bytes], final: dict[str, bytes]) -> str:
    chunks = []
    for name in sorted(set(originals) | set(final)):
        before = originals.get(name, b"").decode("utf-8", "replace").splitlines(keepends=True)
        after = final.get(name, b"").decode("utf-8", "replace").splitlines(keepends=True)
        if before != after or (name in originals) != (name in final):
            chunks.extend(difflib.unified_diff(before, after, f"a/{name}", f"b/{name}"))
    return "".join(chunks)


# --------------------------------------------------------------------------- orchestration


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "agent"


def run_case(
    case: Case,
    *,
    agent_label: str,
    agent_command: str,
    timeout: int = DEFAULT_TIMEOUT,
    run_index: int = 1,
    artifacts_root: Path | None = None,
    keep_workspace: bool = False,
    stamp: str | None = None,
) -> RunResult:
    stamp = stamp or datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    evaluation_id = f"{case.id}-{_slug(agent_label)}-{stamp}-r{run_index}"
    artifacts = (artifacts_root / evaluation_id) if artifacts_root else None
    if artifacts:
        artifacts.mkdir(parents=True, exist_ok=True)

    scratch = Path(tempfile.mkdtemp(prefix=f"testbench-{case.id}-"))
    workspace = scratch / "work"
    workspace.mkdir()
    try:
        originals = prepare_workspace(case, workspace)
        prompt_file = scratch / "prompt.txt"
        prompt_file.write_text(case.data["instructions"], encoding="utf-8")

        exit_code, timed_out, stdout, stderr, elapsed = run_agent(
            agent_command, case, workspace, prompt_file, timeout
        )
        acceptance_names = install_acceptance_tests(case, workspace)

        notes = []
        scores: dict[str, int | str] = {}
        passed = total = None
        test_output = ""
        if acceptance_names:
            passed, total, test_output = run_acceptance_tests(workspace)
            scores["functional_correctness"] = scale(passed, total)
            notes.append(f"acceptance tests passed {passed}/{total}")
        else:
            checks = case.data.get("automated_checks", {})
            patterns = checks.get("output_patterns", [])
            if patterns:
                hits, count, missed = check_output_patterns(patterns, stdout)
                passed, total = hits, count
                scores["functional_correctness"] = scale(hits, count)
                notes.append(
                    f"output keyword checks matched {hits}/{count} (heuristic; "
                    "a human should read the explanation)"
                )
                if missed:
                    notes.append("unmatched patterns: " + "; ".join(missed))
            else:
                notes.append("no automated checks for this case; score manually")

        violations = adherence_violations(case, workspace, originals, acceptance_names)
        if acceptance_names or case.data.get("automated_checks") or violations:
            scores["instruction_adherence"] = max(0, 5 - 2 * len(violations))
        if violations:
            notes.append("adherence violations: " + "; ".join(violations))

        if timed_out:
            notes.append(f"agent timed out after {timeout}s and was killed")
        elif exit_code is None:
            notes.append("agent command could not be started: " + stderr.strip()[:200])
        elif exit_code != 0:
            notes.append(f"agent exited with code {exit_code}")
        notes.append(f"agent wall time {elapsed:.1f}s")
        notes.append(
            "only functional_correctness and instruction_adherence are scored "
            "automatically; other criteria were not assessed"
        )

        if artifacts:
            (artifacts / "prompt.txt").write_text(case.data["instructions"], encoding="utf-8")
            (artifacts / "agent-stdout.txt").write_text(stdout[:OUTPUT_LIMIT], encoding="utf-8")
            (artifacts / "agent-stderr.txt").write_text(stderr[:OUTPUT_LIMIT], encoding="utf-8")
            (artifacts / "test-output.txt").write_text(test_output[:OUTPUT_LIMIT], encoding="utf-8")
            final = {
                k: v for k, v in _workspace_files(workspace).items() if k not in acceptance_names
            }
            (artifacts / "changes.diff").write_text(unified_diff(originals, final), encoding="utf-8")
            (artifacts / "result.json").write_text(
                json.dumps(
                    {
                        "evaluation_id": evaluation_id,
                        "case_id": case.id,
                        "agent": agent_label,
                        "agent_command": agent_command,
                        "scores": scores,
                        "agent_exit_code": exit_code,
                        "timed_out": timed_out,
                        "agent_wall_seconds": round(elapsed, 2),
                        "tests_passed": passed,
                        "tests_total": total,
                        "violations": violations,
                    },
                    indent=2,
                )
                + "\n",
                encoding="utf-8",
            )
        if keep_workspace:
            kept = (artifacts or scratch) / "workspace"
            if kept.exists():
                shutil.rmtree(kept)
            shutil.copytree(workspace, kept)
        return RunResult(
            case_id=case.id,
            evaluation_id=evaluation_id,
            scores=scores,
            notes="; ".join(notes),
            agent_exit_code=exit_code,
            timed_out=timed_out,
            tests_passed=passed,
            tests_total=total,
            violations=violations,
            artifacts_dir=artifacts,
        )
    finally:
        shutil.rmtree(scratch, ignore_errors=True)


def today() -> str:
    return date.today().isoformat()
