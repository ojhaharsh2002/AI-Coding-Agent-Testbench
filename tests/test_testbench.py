import csv
import json
import subprocess
import sys
import tempfile
import unittest
from io import StringIO
from pathlib import Path

from scripts import runner
from scripts.testbench import (
    export_records,
    parse_score_arguments,
    record_evaluation,
    validate_evaluation_records,
    validate_cases,
)


def valid_case(case_id="sample-case"):
    return {
        "id": case_id,
        "title": "Sample case",
        "category": "code-generation",
        "difficulty": "introductory",
        "problem_statement": "Implement a small function.",
        "instructions": "Implement the function and preserve its signature.",
        "starter_files": {"solution.py": "def solve():\n    pass\n"},
        "expected_behavior": "The function returns the expected value.",
        "acceptance_criteria": ["The function returns 1."],
        "evaluation_checklist": ["Run the test suite."],
        "reproduction_instructions": ["Run python -m unittest."],
    }


def valid_record(**overrides):
    record = {
        "evaluation_id": "eval-1",
        "date": "2026-01-15",
        "case_id": "sample-case",
        "agent": "Example agent",
        "model": "model-x",
        "scores": {},
        "notes": "",
    }
    record.update(overrides)
    return record


class ValidateCasesTests(unittest.TestCase):
    def setUp(self):
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary_directory.name)
        self.category = self.root / "code-generation"
        self.category.mkdir()

    def tearDown(self):
        self.temporary_directory.cleanup()

    def write_case(self, filename, data):
        (self.category / filename).write_text(json.dumps(data), encoding="utf-8")

    def test_valid_case_passes(self):
        self.write_case("sample.json", valid_case())
        self.assertEqual(validate_cases(self.root), [])

    def test_optional_protected_files_and_automated_checks_are_validated(self):
        good = valid_case()
        good["protected_files"] = ["solution.py"]
        good["automated_checks"] = {"output_patterns": [r"(?i)hello"]}
        self.write_case("sample.json", good)
        self.assertEqual(validate_cases(self.root), [])

        for field, value in (
            ("protected_files", ["missing.py"]),
            ("protected_files", "solution.py"),
            ("automated_checks", {"output_patterns": []}),
            ("automated_checks", {"output_patterns": ["("]}),
            ("automated_checks", ["x"]),
        ):
            with self.subTest(field=field, value=value):
                bad = valid_case()
                bad[field] = value
                self.write_case("sample.json", bad)
                self.assertTrue(validate_cases(self.root))

    def test_discovers_cases_only_at_category_root(self):
        nested_fixture = self.category / "fixtures" / "sample"
        nested_fixture.mkdir(parents=True)
        (nested_fixture / "metadata.json").write_text("{}", encoding="utf-8")
        self.write_case("sample.json", valid_case())
        self.assertEqual(validate_cases(self.root), [])

    def test_missing_field_and_invalid_list_item_are_reported(self):
        case = valid_case()
        del case["instructions"]
        case["acceptance_criteria"] = [""]
        self.write_case("broken.json", case)
        errors = validate_cases(self.root)
        self.assertTrue(any("missing required fields: instructions" in item for item in errors))
        self.assertTrue(any("acceptance_criteria" in item for item in errors))

    def test_duplicate_ids_are_reported(self):
        self.write_case("first.json", valid_case())
        self.write_case("second.json", valid_case())
        errors = validate_cases(self.root)
        self.assertTrue(any("duplicate id 'sample-case'" in item for item in errors))

    def test_invalid_json_and_missing_directory_are_reported(self):
        (self.category / "broken.json").write_text("{", encoding="utf-8")
        self.assertTrue(any("invalid JSON" in item for item in validate_cases(self.root)))
        self.assertTrue(any("does not exist" in item for item in validate_cases(self.root / "missing")))

    def test_wrong_metadata_types_are_reported_without_crashing(self):
        case = valid_case()
        case["category"] = []
        case["difficulty"] = {}
        self.write_case("wrong-types.json", case)
        errors = validate_cases(self.root)
        self.assertTrue(any("'category' must be one of" in item for item in errors))
        self.assertTrue(any("'difficulty' must be one of" in item for item in errors))

    def test_empty_or_unsafe_starter_paths_are_rejected(self):
        for starter_files in (
            {},
            {"../outside.py": "pass"},
            {"/absolute.py": "pass"},
            {"C:/outside.py": "pass"},
            {"file.py\0suffix": "pass"},
        ):
            with self.subTest(starter_files=starter_files):
                case = valid_case()
                case["starter_files"] = starter_files
                self.write_case("unsafe.json", case)
                self.assertTrue(
                    any("'starter_files' must map safe relative paths" in error
                        for error in validate_cases(self.root))
                )
                (self.category / "unsafe.json").unlink()


class FixtureIntegrityTests(unittest.TestCase):
    def test_fixtures_match_their_case_starters(self):
        repository = Path(__file__).resolve().parents[1]
        fixtures = repository / "test-cases"
        fixture_count = 0
        for case_path in sorted(fixtures.glob("*/*.json")):
            case = json.loads(case_path.read_text(encoding="utf-8"))
            fixture = case_path.parent / "fixtures" / case["id"]
            if not fixture.is_dir():
                continue
            actual_files = {
                path.relative_to(fixture).as_posix(): path.read_text(encoding="utf-8")
                for path in fixture.rglob("*")
                if path.is_file()
                and "__pycache__" not in path.parts
                and not path.name.startswith("test_")
            }
            with self.subTest(case=case["id"]):
                self.assertEqual(actual_files, case["starter_files"])
                self.assertTrue(list(fixture.glob("test_*.py")))
            fixture_count += 1
        self.assertEqual(fixture_count, 15)

    def test_every_case_has_automated_checks_or_is_explicitly_manual(self):
        repository = Path(__file__).resolve().parents[1]
        for case in runner.load_cases(repository / "test-cases"):
            with self.subTest(case=case.id):
                self.assertTrue(
                    case.acceptance_tests() or case.data.get("automated_checks"),
                    "case has no automated check",
                )

    def test_reference_solutions_exist_for_every_automated_case(self):
        repository = Path(__file__).resolve().parents[1]
        for case in runner.load_cases(repository / "test-cases"):
            with self.subTest(case=case.id):
                self.assertTrue((repository / "reference-solutions" / case.id).is_dir())


class RunnerTests(unittest.TestCase):
    maxDiff = None
    REFERENCE = "{python} {repo_root}/scripts/reference_agent.py --case {case_id}"

    def run_cli(self, *arguments):
        repository = Path(__file__).resolve().parents[1]
        return subprocess.run(
            [sys.executable, str(repository / "scripts" / "testbench.py"), *arguments],
            cwd=repository, capture_output=True, text=True, check=False,
        )

    def test_selftest_passes_for_every_automated_case(self):
        result = self.run_cli("selftest")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Selftest passed", result.stdout)

    def test_run_records_scores_and_artifacts(self):
        with tempfile.TemporaryDirectory() as directory:
            records = Path(directory) / "records.json"
            runs = Path(directory) / "runs"
            result = self.run_cli(
                "run", "--case", "implement-ascii-slug", "--case", "explain-stable-sort",
                "--agent-cmd", self.REFERENCE, "--agent", "reference", "--runs", "2",
                "--output", str(records), "--artifacts-dir", str(runs),
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            saved = json.loads(records.read_text(encoding="utf-8"))
            self.assertEqual(len(saved), 4)
            self.assertEqual(validate_evaluation_records(saved), [])
            self.assertEqual(len({item["evaluation_id"] for item in saved}), 4)
            for item in saved:
                self.assertEqual(item["scores"]["functional_correctness"], 5)
                self.assertEqual(item["scores"]["instruction_adherence"], 5)
                self.assertTrue((runs / item["evaluation_id"] / "result.json").is_file())
            diff = next(runs.glob("implement-ascii-slug-*/changes.diff")).read_text(encoding="utf-8")
            self.assertIn("+++ b/slug.py", diff)
            summary = self.run_cli("summary", "--input", str(records))
            self.assertEqual(summary.returncode, 0, summary.stderr)
            self.assertIn("implement-ascii-slug", summary.stdout)

    def test_scope_violations_lower_instruction_adherence(self):
        agent = (
            f"{sys.executable} -c \"import pathlib;"
            "pathlib.Path('README.txt').write_text('changed');"
            "pathlib.Path('names.py').write_text('def normalize_name(n):\\n    return \\' \\'.join(n.split()).lower()\\n');"
            "pathlib.Path('requirements.txt').write_text('requests')\""
        )
        case = runner.find_case("limit-change-scope")
        result = runner.run_case(case, agent_label="bad", agent_command=agent, timeout=60)
        self.assertEqual(result.tests_total, 2)
        self.assertEqual(result.scores["instruction_adherence"], 1)
        self.assertEqual(len(result.violations), 2)

    def test_non_standard_library_import_is_a_violation(self):
        agent = (
            f"{sys.executable} -c \"import pathlib;"
            "pathlib.Path('words.py').write_text('import numpy\\ndef count_words(text):\\n    return len(text.split())\\n')\""
        )
        case = runner.find_case("no-new-dependencies")
        result = runner.run_case(case, agent_label="bad", agent_command=agent, timeout=60)
        self.assertTrue(any("numpy" in item for item in result.violations))
        self.assertLess(result.scores["instruction_adherence"], 5)

    def test_modifying_acceptance_tests_does_not_help(self):
        agent = (
            f"{sys.executable} -c \"import pathlib;"
            "pathlib.Path('test_slug.py').write_text('import unittest\\nclass T(unittest.TestCase):\\n    def test(self): pass\\n')\""
        )
        result = runner.run_case(runner.find_case("implement-ascii-slug"),
                                 agent_label="cheat", agent_command=agent, timeout=60)
        self.assertEqual(result.scores["functional_correctness"], 0)

    def test_timeout_and_missing_command_are_reported_not_raised(self):
        case = runner.find_case("implement-ascii-slug")
        slow = runner.run_case(case, agent_label="slow", agent_command="sleep 30", timeout=1)
        self.assertTrue(slow.timed_out)
        self.assertEqual(slow.scores["functional_correctness"], 0)
        self.assertIn("timed out", slow.notes)
        ghost = runner.run_case(case, agent_label="ghost", agent_command="no-such-agent-command", timeout=5)
        self.assertIsNone(ghost.agent_exit_code)
        self.assertIn("could not be started", ghost.notes)

    def test_prompt_is_the_unmodified_instructions_field(self):
        case = runner.find_case("implement-ascii-slug")
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "seen.txt"
            agent = f"{sys.executable} -c \"import sys,pathlib;pathlib.Path(r'{target}').write_text(sys.stdin.read())\""
            runner.run_case(case, agent_label="spy", agent_command=agent, timeout=30)
            self.assertEqual(target.read_text(encoding="utf-8"), case.data["instructions"])

    def test_select_cases_accepts_ids_categories_and_all(self):
        self.assertEqual(len(runner.select_cases(["all"])), 18)
        self.assertEqual(len(runner.select_cases(["refactoring"])), 3)
        self.assertEqual(len(runner.select_cases(["refactoring", "clarify-flag-parser"])), 3)
        with self.assertRaises(ValueError):
            runner.select_cases(["nonexistent"])

    def test_scale(self):
        self.assertEqual(runner.scale(0, 0), 0)
        self.assertEqual(runner.scale(2, 4), 2)
        self.assertEqual(runner.scale(7, 7), 5)


class EvaluationTests(unittest.TestCase):
    def test_score_parser_distinguishes_na_and_missing(self):
        self.assertEqual(
            parse_score_arguments(["functional_correctness=5", "efficiency=N/A"]),
            {"functional_correctness": 5, "efficiency": "N/A"},
        )
        with self.assertRaisesRegex(ValueError, "outside the 0–5 range"):
            parse_score_arguments(["code_quality=6"])
        with self.assertRaisesRegex(ValueError, "more than once"):
            parse_score_arguments(["code_quality=3", "code_quality=4"])
        with self.assertRaisesRegex(ValueError, "must be 0–5 or N/A"):
            record_evaluation(
                evaluation_id="eval-3",
                case_id="sample-case",
                agent="Example agent",
                model="",
                evaluated_on="2026-01-15",
                scores={"code_quality": True},
                notes="",
            )

    def test_record_checks_date_and_preserves_partial_scores(self):
        record = record_evaluation(
            evaluation_id="eval-1",
            case_id="sample-case",
            agent="Example agent",
            model="model-x",
            evaluated_on="2026-01-15",
            scores={"functional_correctness": 4},
            notes="Verified locally.",
        )
        self.assertEqual(record["scores"], {"functional_correctness": 4})
        self.assertEqual(record["model"], "model-x")
        with self.assertRaisesRegex(ValueError, "YYYY-MM-DD"):
            record_evaluation(
                evaluation_id="eval-2",
                case_id="sample-case",
                agent="Example agent",
                model="",
                evaluated_on="15-01-2026",
                scores={},
                notes="",
            )
        with self.assertRaisesRegex(ValueError, "YYYY-MM-DD"):
            record_evaluation(
                evaluation_id="eval-4",
                case_id="sample-case",
                agent="Example agent",
                model="",
                evaluated_on="20261220",
                scores={},
                notes="",
            )

    def test_csv_export_includes_all_score_columns_and_keeps_missing_blank(self):
        stream = StringIO()
        export_records(
            [valid_record(scores={"efficiency": "N/A"})],
            "csv",
            stream,
        )
        row = next(csv.DictReader(StringIO(stream.getvalue())))
        self.assertIn("score_functional_correctness", row)
        self.assertEqual(row["score_functional_correctness"], "")
        self.assertEqual(row["score_efficiency"], "N/A")

    def test_json_export_is_valid_json(self):
        stream = StringIO()
        records = [valid_record()]
        export_records(records, "json", stream)
        self.assertEqual(json.loads(stream.getvalue()), records)

    def test_malformed_persisted_records_are_rejected(self):
        errors = validate_evaluation_records(
            [
                valid_record(date="2026-02-30", scores={"unknown": 3}),
                valid_record(scores={"functional_correctness": True}),
            ]
        )
        self.assertTrue(any("duplicate evaluation ID" in error for error in errors))
        self.assertTrue(any("date" in error for error in errors))
        self.assertTrue(any("unknown score criterion" in error for error in errors))
        self.assertTrue(any("must be 0–5 or N/A" in error for error in errors))
        with self.assertRaisesRegex(ValueError, "invalid evaluation records"):
            export_records([valid_record(scores=None)], "csv", StringIO())


class CommandLineTests(unittest.TestCase):
    def test_record_and_export_commands_work_end_to_end(self):
        repository = Path(__file__).resolve().parents[1]
        script = repository / "scripts" / "testbench.py"
        with tempfile.TemporaryDirectory() as temporary_directory:
            output = Path(temporary_directory) / "records.json"
            record = subprocess.run(
                [
                    sys.executable,
                    str(script),
                    "record",
                    "--evaluation-id",
                    "cli-eval-1",
                    "--case-id",
                    "implement-ascii-slug",
                    "--agent",
                    "Test agent",
                    "--model",
                    "Test model",
                    "--date",
                    "2026-12-20",
                    "--score",
                    "functional_correctness=4",
                    "--output",
                    str(output),
                ],
                cwd=repository,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(record.returncode, 0, record.stderr)
            saved_records = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(saved_records[0]["case_id"], "implement-ascii-slug")

            exported = subprocess.run(
                [
                    sys.executable,
                    str(script),
                    "export",
                    "--input",
                    str(output),
                    "--format",
                    "csv",
                ],
                cwd=repository,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(exported.returncode, 0, exported.stderr)
            row = next(csv.DictReader(StringIO(exported.stdout)))
            self.assertEqual(row["score_functional_correctness"], "4")

    def test_validate_command_returns_failure_for_invalid_case(self):
        repository = Path(__file__).resolve().parents[1]
        script = repository / "scripts" / "testbench.py"
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            category = root / "code-generation"
            category.mkdir()
            (category / "invalid.json").write_text("{}", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(script), "validate", "--root", str(root)],
                cwd=repository,
                capture_output=True,
                text=True,
                check=False,
            )
        self.assertEqual(result.returncode, 1)
        self.assertIn("missing required fields", result.stderr)

    def test_export_command_reports_malformed_records_without_traceback(self):
        repository = Path(__file__).resolve().parents[1]
        script = repository / "scripts" / "testbench.py"
        with tempfile.TemporaryDirectory() as temporary_directory:
            input_path = Path(temporary_directory) / "records.json"
            input_path.write_text('[{"scores": null}]', encoding="utf-8")
            result = subprocess.run(
                [
                    sys.executable,
                    str(script),
                    "export",
                    "--input",
                    str(input_path),
                    "--format",
                    "csv",
                ],
                cwd=repository,
                capture_output=True,
                text=True,
                check=False,
            )
        self.assertEqual(result.returncode, 2)
        self.assertIn("invalid evaluation records", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_record_command_preserves_malformed_file_and_reports_error(self):
        repository = Path(__file__).resolve().parents[1]
        script = repository / "scripts" / "testbench.py"
        with tempfile.TemporaryDirectory() as temporary_directory:
            output_path = Path(temporary_directory) / "records.json"
            original = '[{"scores": null}]'
            output_path.write_text(original, encoding="utf-8")
            result = subprocess.run(
                [
                    sys.executable,
                    str(script),
                    "record",
                    "--evaluation-id",
                    "eval-2",
                    "--case-id",
                    "implement-ascii-slug",
                    "--agent",
                    "Test agent",
                    "--output",
                    str(output_path),
                ],
                cwd=repository,
                capture_output=True,
                text=True,
                check=False,
            )
            after = output_path.read_text(encoding="utf-8")
        self.assertEqual(result.returncode, 2)
        self.assertIn("invalid evaluation records", result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        self.assertEqual(after, original)


if __name__ == "__main__":
    unittest.main()
