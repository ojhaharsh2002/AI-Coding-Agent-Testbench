# Testing methodology

This methodology is intended to make evaluations understandable and repeatable. A well-documented result is more valuable than a score without context.

## Required record for each test

Every test record should include:

- **Objective:** the capability or behavior being examined.
- **Initial state:** repository URL or safe description, revision, relevant files, and any setup changes.
- **Environment:** operating system, runtime/toolchain versions, dependencies, and relevant hardware or service context.
- **Agent and model:** product, agent version, model identifier and version when available, and date of access.
- **Prompt and instructions:** exact user prompt and applicable repository instructions; redact secrets without changing material meaning and disclose any redaction.
- **Expected outcome:** behavior that would count as success, including constraints and acceptance checks.
- **Actual outcome:** what the agent produced or did, with evidence when safe and shareable.
- **Verification:** commands or checks used, results, and what they do or do not establish.
- **Duration:** elapsed time only when measured; describe the measurement boundary and method.
- **Observations:** relevant deviations, errors, retries, interventions, and evaluator interpretation.

Use the [test-run template](../evaluations/test-run-template.md) for an individual execution.

## Fair comparison practices

- Define the case and acceptance criteria before running agents.
- Use equivalent starting states, prompts, permitted tools, time limits, and verification for each agent when practical.
- Record differences that cannot be controlled; do not imply the comparison is controlled when it is not.
- Avoid steering one agent with hints that are not given to others.
- Capture first-run outcomes separately from later retries. Report retries and interventions rather than selecting only the best output.
- If measuring consistency, repeat the same task under documented conditions and report each run and the sample size.
- Do not infer general ability from a single task or small sample.
- Separate observed results from subjective judgments and disclose evaluator assumptions.

## Comparing versions

Record model and agent versions as shown by the provider. If a version cannot be determined, mark it unknown. Treat material model, prompt, or environment changes as different conditions; do not silently combine results across them.

## Deviations and incomplete runs

Record unavailable tools, network failures, interruptions, timeouts, missing prerequisites, and other deviations. If a run cannot be completed, mark it incomplete and explain why. Do not convert an incomplete run into a successful result or infer results that were not observed.
