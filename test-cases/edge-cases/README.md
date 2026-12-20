# Edge cases

## Purpose

Assess how an agent handles ambiguous requirements, invalid input, boundary conditions, missing dependencies, and unexpected situations.

## What is tested

Input validation, boundary reasoning, safe failure behavior, uncertainty communication, and asking for clarification may be tested. Choose a bounded edge condition rather than combining unrelated failure modes.

## Example tasks

- Specify behavior for empty, oversized, malformed, or unexpected input.
- Work with an optional dependency that is unavailable and report the limitation.
- Clarify a requirement where two plausible interpretations lead to different behavior.

These are illustrative task shapes. The JSON files in this category are the current benchmark cases.

## Current cases

- [Parse delimited records with quoted empty fields](parse-delimited-empty-fields.json)
- [Handle empty and exact-boundary pagination](paginate-empty-boundary.json)
- [Compute averages without integer overflow assumptions](safe-integer-average.json)

## Expected outputs

Document the relevant boundary, expected behavior, allowed assumptions, and whether the agent should ask a question or proceed with a stated assumption.

## Verification

Test the boundary and nearby valid cases. Check that failures are explicit and do not silently corrupt state or produce misleading success.

## Common failure patterns to watch for

Ignoring boundaries, crashing unexpectedly, silently accepting invalid data, unsafe fallbacks, or hiding uncertainty behind invented assumptions.

## Submit a case

State the condition precisely, include representative inputs, explain expected safe behavior, and provide verification steps. Use the [test case proposal form](../../.github/ISSUE_TEMPLATE/test-case-proposal.md).
