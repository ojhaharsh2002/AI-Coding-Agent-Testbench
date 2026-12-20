# Community reports

This directory is intended for reviewed community evaluation reports. It currently contains the report format only; no real comparison reports or agent results have been published.

## Organization

When reports are accepted, use a clear filename such as `YYYY-MM-DD-topic.md` and include the evaluation scope, test case references, conditions, and evidence. Avoid implying that a report is a universal ranking. Reports should remain reproducible and versioned with the case definitions they use.

## Minimum requirements for comparison reports

- Identify each agent and model/version when available, and explain unknown values.
- Use the same or materially equivalent task, starting state, prompts, tool permissions, and verification for each agent; disclose differences.
- State the number of runs and report individual outcomes where variability matters.
- Link to test cases, exact prompts, environment details, and safe-to-share evidence.
- Apply criteria consistently and explain scores; distinguish measured facts from subjective observations.
- Disclose missing data, limitations, evaluator interventions, and possible conflicts of interest.
- Do not publish private code, credentials, personal data, or unsupported performance claims.

## Template and submission

Use the [report template](report-template.md). Propose a report through the [evaluation submission issue template](../.github/ISSUE_TEMPLATE/evaluation-submission.md) or submit a pull request. Reports are community contributions, not vendor certifications or endorsements.
