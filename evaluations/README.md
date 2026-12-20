# Evaluations

This directory contains formats for documenting a test run and summarizing an evaluation. An evaluation may include one or more run records, but the number of runs and their conditions must be explicit.

## Templates

- [Evaluation template](evaluation-template.md): summary of task, setup, results, criteria, evidence, and limitations.
- [Test-run template](test-run-template.md): record for one individual execution.
- [Sample evaluation](sample-evaluation.md): fictional demonstration only; not benchmark data.

The local utility can append reviewer-entered scores to `records.json` and export records as JSON or CSV. See [getting started](../docs/getting-started.md) for commands. Omitted criteria remain unassessed; use `N/A` only when a criterion does not apply. Records are not verified findings, and no agent output is generated or checked by the utility.

## Submission and review

Use the [evaluation submission issue template](../.github/ISSUE_TEMPLATE/evaluation-submission.md) to propose a report. A report should link to its test case and supporting evidence where possible, disclose missing information, and distinguish measured facts from subjective observations. See [report requirements](../reports/README.md) and [reproducibility guidance](../docs/reproducibility.md).

Do not publish secrets, private code, personal data, or other material you are not authorized to share. No evaluation is implied by a completed template until the run actually occurred.
