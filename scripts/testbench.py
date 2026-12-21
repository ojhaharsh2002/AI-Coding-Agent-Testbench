#!/usr/bin/env python3
"""Validate benchmark cases and record or export evaluation scores."""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from datetime import date
from pathlib import Path
from pathlib import PurePosixPath, PureWindowsPath
from typing import Any, Callable, TextIO


CATEGORIES = {
    "code-generation",
    "debugging",
    "refactoring",
    "code-explanation",
    "instruction-following",
    "edge-cases",
}
DIFFICULTIES = {"introductory", "intermediate", "advanced"}
REQUIRED_FIELDS = {
    "id",
    "title",
    "category",
    "difficulty",
    "problem_statement",
    "instructions",
    "starter_files",
    "expected_behavior",
    "acceptance_criteria",
    "evaluation_checklist",
    "reproduction_instructions",
}
SCORE_CRITERIA = (
    "functional_correctness",
    "instruction_adherence",
    "code_quality",
    "debugging_accuracy",
    "maintainability",
    "test_coverage",
    "efficiency",
    "error_handling",
)
CASE_ID_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def _nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _valid_starter_path(value: Any) -> bool:
    if not _nonempty_string(value) or "\\" in value or "\0" in value or ":" in value:
        return False
    path = PurePosixPath(value)
    windows_path = PureWindowsPath(value)
    return (
        not path.is_absolute()
        and not windows_path.is_absolute()
        and not windows_path.drive
        and all(
            part not in {"", ".", ".."} for part in value.split("/")
        )
    )


def _case_files(root: Path) -> list[Path]:
    """Find JSON case definitions directly within category directories."""
    return sorted(
        path
        for category_directory in root.iterdir()
        if category_directory.is_dir() and not category_directory.is_symlink()
        for path in category_directory.glob("*.json")
        if path.is_file() and not path.is_symlink()
    )


def validate_cases(root: Path) -> list[str]:
    """Return all metadata errors found in JSON benchmark cases under root."""
    if not root.is_dir():
        return [f"{root}: test-case directory does not exist"]

    try:
        files = _case_files(root)
    except OSError as error:
        return [f"{root}: cannot discover test cases: {error}"]
    if not files:
        return [f"{root}: no JSON benchmark cases found"]

    errors: list[str] = []
    seen_ids: dict[str, Path] = {}
    for path in files:
        relative = path.relative_to(root)
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError) as error:
            errors.append(f"{relative}: cannot read file: {error}")
            continue
        except json.JSONDecodeError as error:
            errors.append(
                f"{relative}:{error.lineno}:{error.colno}: invalid JSON: {error.msg}"
            )
            continue

        if not isinstance(data, dict):
            errors.append(f"{relative}: top-level value must be a JSON object")
            continue

        missing = sorted(REQUIRED_FIELDS - data.keys())
        if missing:
            errors.append(f"{relative}: missing required fields: {', '.join(missing)}")

        for field in (
            "id",
            "title",
            "problem_statement",
            "instructions",
            "expected_behavior",
        ):
            if field in data and not _nonempty_string(data[field]):
                errors.append(f"{relative}: '{field}' must be a non-empty string")

        case_id = data.get("id")
        if _nonempty_string(case_id):
            if not CASE_ID_PATTERN.fullmatch(case_id):
                errors.append(
                    f"{relative}: 'id' must contain lowercase letters, digits, and hyphens"
                )
            previous = seen_ids.get(case_id)
            if previous:
                errors.append(
                    f"{relative}: duplicate id '{case_id}' (also in "
                    f"{previous.relative_to(root)})"
                )
            else:
                seen_ids[case_id] = path

        category = data.get("category")
        if not isinstance(category, str) or category not in CATEGORIES:
            errors.append(
                f"{relative}: 'category' must be one of "
                f"{', '.join(sorted(CATEGORIES))}"
            )
        elif path.parent.name != category:
            errors.append(
                f"{relative}: case is in '{path.parent.name}/' but category is "
                f"'{category}'"
            )

        difficulty = data.get("difficulty")
        if not isinstance(difficulty, str) or difficulty not in DIFFICULTIES:
            errors.append(
                f"{relative}: 'difficulty' must be one of "
                f"{', '.join(sorted(DIFFICULTIES))}"
            )

        starter_files = data.get("starter_files")
        if not isinstance(starter_files, dict) or not starter_files or any(
            not _valid_starter_path(name) or not isinstance(content, str)
            for name, content in starter_files.items()
        ):
            errors.append(
                f"{relative}: 'starter_files' must map safe relative paths to text"
            )

        for field in (
            "acceptance_criteria",
            "evaluation_checklist",
            "reproduction_instructions",
        ):
            value = data.get(field)
            if not isinstance(value, list) or not value:
                errors.append(f"{relative}: '{field}' must be a non-empty array")
            elif any(not _nonempty_string(item) for item in value):
                errors.append(
                    f"{relative}: every item in '{field}' must be a non-empty string"
                )

    return errors


def load_case_ids(root: Path) -> set[str]:
    """Return case IDs after validating the case directory."""
    errors = validate_cases(root)
    if errors:
        raise ValueError(
            "cannot record an evaluation because benchmark cases are invalid:\n"
            + "\n".join(errors)
        )
    return {
        json.loads(path.read_text(encoding="utf-8"))["id"]
        for path in _case_files(root)
    }


def parse_score(value: str) -> int | str:
    """Parse one rubric score, allowing N/A to remain distinct from missing."""
    if value.upper() == "N/A":
        return "N/A"
    try:
        score = int(value)
    except ValueError as error:
        raise ValueError(
            f"score '{value}' must be an integer from 0 to 5 or N/A"
        ) from error
    if not 0 <= score <= 5:
        raise ValueError(f"score '{value}' is outside the 0–5 range")
    return score


def parse_score_arguments(values: list[str]) -> dict[str, int | str]:
    scores: dict[str, int | str] = {}
    for item in values:
        criterion, separator, value = item.partition("=")
        if not separator or criterion not in SCORE_CRITERIA:
            raise ValueError(
                f"invalid score '{item}'; use criterion=0..5 or criterion=N/A "
                f"({', '.join(SCORE_CRITERIA)})"
            )
        if criterion in scores:
            raise ValueError(f"criterion '{criterion}' was provided more than once")
        scores[criterion] = parse_score(value)
    return scores


def record_evaluation(
    *,
    evaluation_id: str,
    case_id: str,
    agent: str,
    model: str,
    evaluated_on: str,
    scores: dict[str, int | str],
    notes: str,
) -> dict[str, Any]:
    if not isinstance(evaluated_on, str) or not re.fullmatch(
        r"\d{4}-\d{2}-\d{2}", evaluated_on
    ):
        raise ValueError("date must use YYYY-MM-DD format")
    try:
        date.fromisoformat(evaluated_on)
    except ValueError as error:
        raise ValueError("date must use YYYY-MM-DD format") from error
    if not _nonempty_string(evaluation_id):
        raise ValueError("evaluation ID must not be empty")
    if not _nonempty_string(case_id):
        raise ValueError("case ID must not be empty")
    if not _nonempty_string(agent):
        raise ValueError("agent must not be empty")
    if not isinstance(model, str) or not isinstance(notes, str):
        raise ValueError("model and notes must be text")
    if not isinstance(scores, dict):
        raise ValueError("scores must be an object")
    for criterion, score in scores.items():
        if criterion not in SCORE_CRITERIA:
            raise ValueError(f"unknown score criterion '{criterion}'")
        if score != "N/A" and (
            not isinstance(score, int) or isinstance(score, bool) or not 0 <= score <= 5
        ):
            raise ValueError(f"score for '{criterion}' must be 0–5 or N/A")
    return {
        "evaluation_id": evaluation_id.strip(),
        "date": evaluated_on,
        "case_id": case_id.strip(),
        "agent": agent.strip(),
        "model": model.strip() or "unknown",
        "scores": scores,
        "notes": notes.strip(),
    }


def validate_evaluation_records(records: Any) -> list[str]:
    """Return structural and value errors in persisted evaluation records."""
    if not isinstance(records, list):
        return ["expected a JSON array of evaluation records"]

    errors: list[str] = []
    seen_ids: set[str] = set()
    required_fields = {
        "evaluation_id",
        "date",
        "case_id",
        "agent",
        "model",
        "scores",
        "notes",
    }
    for index, record in enumerate(records):
        label = f"record {index + 1}"
        if not isinstance(record, dict):
            errors.append(f"{label}: expected a JSON object")
            continue

        missing = sorted(required_fields - record.keys())
        if missing:
            errors.append(f"{label}: missing required fields: {', '.join(missing)}")
            continue

        evaluation_id = record["evaluation_id"]
        if not _nonempty_string(evaluation_id) or evaluation_id != evaluation_id.strip():
            errors.append(
                f"{label}: 'evaluation_id' must be a non-empty trimmed string"
            )
        elif evaluation_id in seen_ids:
            errors.append(f"{label}: duplicate evaluation ID '{evaluation_id}'")
        else:
            seen_ids.add(evaluation_id)

        for field in ("case_id", "agent"):
            if not _nonempty_string(record[field]):
                errors.append(f"{label}: '{field}' must be a non-empty string")

        if not _nonempty_string(record["model"]):
            errors.append(f"{label}: 'model' must be a non-empty string")
        if not isinstance(record["notes"], str):
            errors.append(f"{label}: 'notes' must be text")

        evaluated_on = record["date"]
        if not isinstance(evaluated_on, str) or not re.fullmatch(
            r"\d{4}-\d{2}-\d{2}", evaluated_on
        ):
            errors.append(f"{label}: 'date' must use YYYY-MM-DD format")
        else:
            try:
                date.fromisoformat(evaluated_on)
            except ValueError:
                errors.append(f"{label}: 'date' must use YYYY-MM-DD format")

        scores = record["scores"]
        if not isinstance(scores, dict):
            errors.append(f"{label}: 'scores' must be an object")
            continue
        for criterion, score in scores.items():
            if criterion not in SCORE_CRITERIA:
                errors.append(f"{label}: unknown score criterion '{criterion}'")
            elif score != "N/A" and (
                not isinstance(score, int)
                or isinstance(score, bool)
                or not 0 <= score <= 5
            ):
                errors.append(
                    f"{label}: score for '{criterion}' must be 0–5 or N/A"
                )

    return errors


def export_records(records: list[dict[str, Any]], output_format: str, stream: TextIO) -> None:
    errors = validate_evaluation_records(records)
    if errors:
        raise ValueError("invalid evaluation records:\n" + "\n".join(errors))
    if output_format == "json":
        json.dump(records, stream, indent=2, ensure_ascii=False)
        stream.write("\n")
        return
    if output_format != "csv":
        raise ValueError("format must be json or csv")

    fields = [
        "evaluation_id",
        "date",
        "case_id",
        "agent",
        "model",
        *(f"score_{criterion}" for criterion in SCORE_CRITERIA),
        "notes",
    ]
    writer = csv.DictWriter(stream, fieldnames=fields)
    writer.writeheader()
    for record in records:
        row = {key: record.get(key, "") for key in fields if not key.startswith("score_")}
        scores = record.get("scores", {})
        for criterion in SCORE_CRITERIA:
            row[f"score_{criterion}"] = scores.get(criterion, "")
        writer.writerow(row)


def _write_output(path: str, write: Callable[[TextIO], None]) -> None:
    if path == "-":
        write(sys.stdout)
        return
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="") as stream:
        write(stream)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Validate test cases and record/export benchmark evaluations."
    )
    commands = parser.add_subparsers(dest="command", required=True)

    validate = commands.add_parser("validate", help="validate benchmark case metadata")
    validate.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "test-cases",
        help="directory containing category folders and JSON case files",
    )

    record = commands.add_parser("record", help="append one evaluation record")
    record.add_argument("--evaluation-id", required=True)
    record.add_argument("--case-id", required=True)
    record.add_argument("--agent", required=True)
    record.add_argument("--model", default="unknown")
    record.add_argument("--date", default=date.today().isoformat())
    record.add_argument(
        "--score",
        action="append",
        default=[],
        metavar="CRITERION=0..5|N/A",
        help="repeat for each criterion you assessed; omitted scores remain missing",
    )
    record.add_argument("--notes", default="")
    record.add_argument(
        "--cases",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "test-cases",
        help="benchmark case directory used to validate --case-id",
    )
    record.add_argument(
        "--output",
        default="evaluations/records.json",
        help="JSON record file to append to (default: evaluations/records.json)",
    )

    export = commands.add_parser("export", help="export evaluation records as JSON or CSV")
    export.add_argument("--input", default="evaluations/records.json")
    export.add_argument("--format", choices=("json", "csv"), required=True)
    export.add_argument("--output", default="-", help="output path, or - for stdout")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        if args.command == "validate":
            errors = validate_cases(args.root)
            if errors:
                print("\n".join(f"ERROR: {error}" for error in errors), file=sys.stderr)
                return 1
            print(f"Validated {len(_case_files(args.root))} benchmark cases.")
            return 0

        if args.command == "record":
            if args.output == "-":
                raise ValueError(
                    "record output must be a file path; '-' is only supported by export"
                )
            case_ids = load_case_ids(args.cases)
            if args.case_id not in case_ids:
                raise ValueError(f"unknown benchmark case ID '{args.case_id}'")
            output = Path(args.output)
            records = json.loads(output.read_text(encoding="utf-8")) if output.exists() else []
            existing_errors = validate_evaluation_records(records)
            if existing_errors:
                raise ValueError(
                    f"{output}: invalid evaluation records:\n"
                    + "\n".join(existing_errors)
                )
            record = record_evaluation(
                evaluation_id=args.evaluation_id,
                case_id=args.case_id,
                agent=args.agent,
                model=args.model,
                evaluated_on=args.date,
                scores=parse_score_arguments(args.score),
                notes=args.notes,
            )
            if any(item.get("evaluation_id") == record["evaluation_id"] for item in records):
                raise ValueError(f"evaluation ID '{record['evaluation_id']}' already exists")
            records.append(record)

            def write_records(stream: TextIO) -> None:
                json.dump(records, stream, indent=2, ensure_ascii=False)
                stream.write("\n")

            _write_output(args.output, write_records)
            print(f"Recorded evaluation '{args.evaluation_id}' in {args.output}.")
            return 0

        with Path(args.input).open(encoding="utf-8") as stream:
            records = json.load(stream)
        record_errors = validate_evaluation_records(records)
        if record_errors:
            raise ValueError(
                f"{args.input}: invalid evaluation records:\n"
                + "\n".join(record_errors)
            )
        _write_output(
            args.output,
            lambda stream: export_records(records, args.format, stream),
        )
        return 0
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
