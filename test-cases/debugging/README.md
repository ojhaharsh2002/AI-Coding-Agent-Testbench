# Debugging

## Purpose

Assess whether an agent can investigate a failure, identify its root cause, explain the evidence, and implement a correct fix without creating regressions.

## What is tested

Reproduction, hypothesis testing, error interpretation, root-cause accuracy, minimality of the fix, and regression verification may be evaluated.

## Example tasks

- Diagnose a failing unit test in a small public fixture.
- Find an off-by-one error from a documented failing input.
- Explain and fix a regression while preserving the existing interface.

These are examples of possible task shapes, not tested cases.

## Expected outputs

Define the observed failure, reproduction conditions, intended behavior, and relevant constraints. A good result should address the cause and state how the fix was verified.

## Verification

Reproduce the original failure before applying the fix when possible, then run the same check afterward and relevant regression tests. Record checks that could not be run.

## Common failure patterns to watch for

Treating a symptom, deleting a failing test, hard-coding the example, introducing unrelated changes, or claiming a fix without reproducing or verifying it. These are inspection prompts, not pre-judged results.

## Submit a case

Provide a safe, minimal reproduction, initial revision, expected behavior, exact prompt, and verification instructions. Use the [test case proposal form](../../.github/ISSUE_TEMPLATE/test-case-proposal.md).
