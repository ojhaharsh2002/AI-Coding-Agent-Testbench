# Code explanation

## Purpose

Assess whether an agent can accurately explain unfamiliar code, its dependencies, and execution flow using evidence from the supplied repository.

## What is tested

Factual accuracy, source-grounding, completeness relative to the question, clarity, and appropriate uncertainty may be assessed. No code change is necessary for every case.

## Example tasks

- Trace the path from a CLI entry point to a particular operation.
- Explain a function's inputs, outputs, side effects, and error paths.
- Identify how two modules depend on one another and cite the relevant files.

These are illustrative task shapes. The JSON files in this category are the current benchmark cases.

## Current cases

- [Explain least-recently-used eviction](explain-lru-cache.json)
- [Trace a fixed-window rate limiter](trace-rate-limit.json)
- [Explain stable sorting with a tie-breaker](explain-stable-sort.json)

## Expected outputs

State which behaviors or relationships must be explained and what evidence is expected, such as file paths, symbols, or a call sequence. Distinguish facts visible in the repository from inferences.

## Verification

Check each claim against the pinned source revision. Follow the described execution path or use tests and documentation to corroborate behavior. Mark unsupported claims explicitly.

## Common failure patterns to watch for

Invented APIs, incorrect call order, missing side effects, treating assumptions as facts, and plausible explanations that are not grounded in the source.

## Submit a case

Provide a fixed source revision or self-contained public fixture, precise questions, answer criteria, and a verification guide. Use the [test case proposal form](../../.github/ISSUE_TEMPLATE/test-case-proposal.md).
