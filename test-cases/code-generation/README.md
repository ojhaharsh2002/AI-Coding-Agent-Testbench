# Code generation

## Purpose

Assess whether an agent can turn clear requirements into functional, readable, maintainable code that fits the existing project.

## What is tested

Requirement interpretation, integration with existing conventions, correctness, validation, useful tests, and handling of constraints may all be relevant. Define which dimensions matter for each case.

## Example tasks

- Add a small utility function with specified input/output behavior.
- Implement a bounded feature in a starter project with stated API constraints.
- Extend a data format parser and preserve compatibility with existing fixtures.

These are illustrative task shapes. The JSON files in this category are the current benchmark cases.

## Expected outputs

Specify required behavior, files or interfaces that must remain stable, expected error handling, and any tests or documentation that should accompany the change. Allow implementation variation when multiple designs satisfy the requirements.

## Verification

Run documented tests and acceptance checks from the recorded starting revision. Review the change for unintended edits, hidden assumptions, and appropriate handling of valid and invalid inputs.

## Common failure patterns to watch for

Missing requirements, overengineering, incompatible APIs, untested boundary conditions, incomplete error handling, and changes outside the requested scope. Treat these as things to inspect, not assumed agent defects.

## Submit a case

Include a minimal starter state, exact prompt, objective acceptance criteria, dependencies, and reproducible verification steps. Use the [test case proposal form](../../.github/ISSUE_TEMPLATE/test-case-proposal.md).

## Executable fixtures

The published tasks include a starting implementation and observable acceptance criteria.

Three tasks have starter fixtures and executable tests under [`fixtures/`](fixtures/). Copy an individual fixture into a disposable workspace and run `python -m unittest -v` after applying a solution. The starter implementations are intentionally incomplete, so the tests are expected to fail before the task is completed.

## Current cases

- [Implement deterministic ASCII slug generation](implement-ascii-slug.json)
- [Summarize sales rows by product](summarize-sales-rows.json)
- [Merge overlapping integer ranges](merge-time-ranges.json)
