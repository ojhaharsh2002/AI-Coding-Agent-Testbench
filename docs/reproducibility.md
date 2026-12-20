# Reproducibility

Another evaluator should be able to understand the setup and repeat the task without needing private information. Perfectly identical outputs may not be possible, especially for nondeterministic hosted models; record that limitation rather than implying exact repeatability.

## Record these details

- Test case identifier and revision, plus the repository commit or initial-state description.
- Operating system, runtime and compiler versions, dependencies, relevant hardware, and required services.
- Agent product and version, model identifier/version when available, access date, and configured tools.
- Exact prompt, repository instructions, configuration, context supplied, and any permitted follow-up messages.
- Expected outcome, acceptance criteria, and verification commands or review procedure.
- Output artifacts, logs, errors, retries, manual interventions, and execution duration when measured.
- Any redactions or deviations that prevent an exact replay.

Never publish credentials, private source, confidential logs, or personal data merely to improve reproducibility. Describe the unavailable material and provide a safe substitute when possible.

## Repeat a run

1. Restore the documented starting revision and environment.
2. Confirm dependencies and configuration without exposing credentials.
3. Use the same prompt and tool permissions; record any unavoidable differences.
4. Capture each run independently, including failures and retries.
5. Apply the same verification process and report deviations.

Templates are available in [`../evaluations/`](../evaluations/README.md). Reproducibility means enough information is provided to repeat the procedure; it does not guarantee identical outputs from a changing or nondeterministic service.
