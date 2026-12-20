import csv
import json
import subprocess
import sys
import tempfile
import unittest
from io import StringIO
from pathlib import Path

from scripts.testbench import (
    export_records,
    parse_score_arguments,
    record_evaluation,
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
            [{"evaluation_id": "eval-1", "scores": {"efficiency": "N/A"}}],
            "csv",
            stream,
        )
        row = next(csv.DictReader(StringIO(stream.getvalue())))
        self.assertIn("score_functional_correctness", row)
        self.assertEqual(row["score_functional_correctness"], "")
        self.assertEqual(row["score_efficiency"], "N/A")

    def test_json_export_is_valid_json(self):
        stream = StringIO()
        records = [{"evaluation_id": "eval-1", "scores": {}}]
        export_records(records, "json", stream)
        self.assertEqual(json.loads(stream.getvalue()), records)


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


if __name__ == "__main__":
    unittest.main()
