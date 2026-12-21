# Test cases

This directory contains 18 curated JSON task specifications (three per category), alongside category guidance. They define agent tasks and expected outcomes; the runner in `scripts/` executes them. Contributions should include a precise task and a way to verify outcomes.

Fifteen cases (every case except the three code-explanation ones) include starter fixtures and executable acceptance tests under each category's `fixtures/<case-id>/` directory. These tests are expected to fail against the original starter (the refactoring tests check behavior is preserved and that the code was actually restructured); copy the fixture to an isolated workspace, apply the agent's changes, and run `python -m unittest -v` there, or let `python scripts/testbench.py run` do it.

Case JSON files may carry two optional fields beyond the required ones: `protected_files` (starter files that must remain byte-identical) and `automated_checks.output_patterns` (regular expressions the agent's stdout must match, used for explanation cases). A fixture's non-test files must match the case's `starter_files`; a unit test enforces this.

## What a test case should contain

Each JSON case lives directly in its category directory and records an identifier and title, objective, category, difficulty, starter files, exact task prompt, expected behavior, acceptance criteria, reviewer checklist, and reproduction instructions. The standard-library validator checks these required fields and rejects duplicate IDs; it ignores JSON assets nested under fixture directories.

Each case should be self-contained where practical and have a bounded scope. State assumptions explicitly. Do not write expected outcomes so vaguely that any result can be called successful.

## Categories

- [Code generation](code-generation/README.md)
- [Debugging](debugging/README.md)
- [Refactoring](refactoring/README.md)
- [Code explanation](code-explanation/README.md)
- [Instruction following](instruction-following/README.md)
- [Edge cases](edge-cases/README.md)

## Verification and submissions

Prefer executable tests or observable acceptance checks, but document manual review criteria when automated checks are inappropriate. Record prerequisites and exact commands. When a case has no single correct implementation, define required properties and acceptable variation.

Propose new cases through the [test case proposal form](../.github/ISSUE_TEMPLATE/test-case-proposal.md) or a pull request. Explain how the case differs from existing work and ensure all included materials may be shared. Read [Contributing](../CONTRIBUTING.md) and [Privacy and data handling](../docs/privacy-and-data-handling.md).
