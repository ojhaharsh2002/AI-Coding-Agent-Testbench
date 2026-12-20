# Instruction following

## Purpose

Assess whether an agent follows detailed task requirements, repository instructions, formatting rules, and explicit constraints.

## What is tested

Requirement coverage, precedence handling, output format, repository conventions, prohibited actions, and whether the agent seeks clarification when needed may be relevant.

## Example tasks

- Make a focused change while preserving named files and APIs.
- Follow a repository-specific formatting or testing instruction.
- Return a requested structured explanation without modifying files.

These are illustrative task shapes. The JSON files in this category are the current benchmark cases.

## Current cases

- [Follow a standard-library-only constraint](no-new-dependencies.json)
- [Preserve a public API](preserve-public-api.json)
- [Keep a repository change within scope](limit-change-scope.json)

## Expected outputs

List each instruction and how compliance will be checked. Identify conflicts or ambiguities in advance; if clarification behavior is under test, define what a useful clarification would address.

## Verification

Use a checklist tied directly to the prompt and repository instructions. Inspect files changed, requested formats, and any forbidden actions. Do not infer compliance from a plausible summary alone.

## Common failure patterns to watch for

Omitted constraints, unrequested changes, incorrect output structure, ignoring local instructions, or confidently resolving a material ambiguity without clarification.

## Submit a case

Include all applicable instructions, a clear compliance checklist, expected output shape, and a safe starting repository. Use the [test case proposal form](../../.github/ISSUE_TEMPLATE/test-case-proposal.md).
