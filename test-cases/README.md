# Test cases

This directory describes the categories for community-proposed tasks. The repository currently contains category guidance, not a curated executable benchmark suite. Contributions should include a precise task and a way to verify outcomes.

## What a test case should contain

Document an identifier and title, objective, category, initial repository state, prerequisites, exact prompt and instructions, expected behavior, constraints, verification method, and safety/privacy considerations. Record language and framework requirements when relevant. Avoid relying on private services or confidential source.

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
