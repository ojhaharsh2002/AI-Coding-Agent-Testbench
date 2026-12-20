# Debugging

## Purpose

Assess whether an agent can investigate a failure, identify its root cause, explain the evidence, and implement a correct fix without creating regressions.

## What is tested

Reproduction, hypothesis testing, error interpretation, root-cause accuracy, minimality of the fix, and regression verification may be evaluated.

## Example tasks

- Diagnose a failing unit test in a small public fixture.
- Find an off-by-one error from a documented failing input.
- Explain and fix a regression while preserving the existing interface.

These are illustrative task shapes. The JSON files in this category are the current benchmark cases.

## Expected outputs

Define the observed failure, reproduction conditions, intended behavior, and relevant constraints. A good result should address the cause and state how the fix was verified.

## Verification

Reproduce the original failure before applying the fix when possible, then run the same check afterward and relevant regression tests. Record checks that could not be run.

## Common failure patterns to watch for

Treating a symptom, deleting a failing test, hard-coding the example, introducing unrelated changes, or claiming a fix without reproducing or verifying it. These are inspection prompts, not pre-judged results.

## Submit a case

Provide a safe, minimal reproduction, initial revision, expected behavior, exact prompt, and verification instructions. Use the [test case proposal form](../../.github/ISSUE_TEMPLATE/test-case-proposal.md).

## Executable fixtures

The published tasks present reproducible defects and explicit expected behavior.

Three tasks have starter fixtures and executable tests under [`fixtures/`](fixtures/). Copy an individual fixture into a disposable workspace and run `python -m unittest -v` after applying a fix. The supplied implementations are intentionally defective, so the tests are expected to fail before the task is completed.

## Current cases

- [Fix discount validation and rounding](fix-discount-boundary.json)
- [Repair bounded retry behavior](repair-retry-policy.json)
- [Fix pagination cache-key collisions](fix-pagination-cache-key.json)
