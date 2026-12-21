# Test cases

This directory contains 18 curated JSON task specifications (three per category), alongside category guidance. They define agent tasks and expected outcomes; they are not an agent runner. Contributions should include a precise task and a way to verify outcomes.

The code-generation and debugging cases include selected starter fixtures and executable acceptance tests under each category's `fixtures/` directory. These tests are expected to fail against the original incomplete or defective starter; copy the fixture to an isolated workspace, apply the agent's changes, and run `python -m unittest -v` there.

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
