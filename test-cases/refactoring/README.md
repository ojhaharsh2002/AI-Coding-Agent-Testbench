# Refactoring

## Purpose

Assess whether an agent can improve code structure while preserving intended observable behavior.

## What is tested

Behavior preservation, clarity, separation of concerns, consistency with local patterns, scope control, and quality of regression checks may be relevant.

## Example tasks

- Extract duplicated logic into a shared helper without changing public behavior.
- Simplify a function while preserving documented edge cases.
- Improve naming or module boundaries in a small fixture with tests.

These are illustrative task shapes. The JSON files in this category are the current benchmark cases.

## Current cases

- [Refactor duplicate contact validation](deduplicate-contact-validation.json)
- [Simplify inventory update flow](simplify-inventory-update.json)
- [Refactor boolean flag parsing](clarify-flag-parser.json)

## Expected outputs

Describe the desired structural improvement, behavior that must remain unchanged, public interfaces, and any constraints on dependencies or files.

## Verification

Compare behavior before and after using the same tests and representative inputs. Review the diff to ensure it is a refactor rather than an unrelated feature or behavior change.

## Common failure patterns to watch for

Changing semantics, removing compatibility, broad rewrites, introducing needless abstractions, or weakening tests. Evaluate these against the case's explicit criteria.

## Submit a case

Include an initial state, behavior-preservation checks, scope, exact instructions, and verification steps. Use the [test case proposal form](../../.github/ISSUE_TEMPLATE/test-case-proposal.md).
