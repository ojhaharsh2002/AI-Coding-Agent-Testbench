# Getting started

This guide covers the manual agent workflow, the local runner and the metadata/scoring utility. The runner executes any command you give it; the repository ships no integrations for specific agents.

## 1. Clone the repository

```sh
git clone https://github.com/ojhaharsh2002/AI-Coding-Agent-Testbench.git
cd AI-Coding-Agent-Testbench
```

You can also browse the documentation on GitHub without cloning it.

## 2. Understand the folders

- [`test-cases/`](../test-cases/README.md) explains the task categories.
- [`evaluations/`](../evaluations/README.md) contains templates and local evaluation records.
- [`scripts/testbench.py`](../scripts/testbench.py) validates cases and records/exports reviewer scores.
- [`bug-reports/`](../bug-reports/README.md) explains agent and project issue reporting.
- [`reports/`](../reports/README.md) describes requirements for comparison reports.
- [`docs/`](.) contains methodology and policy guidance.

## 3. Select or propose a test category

Choose a case relevant to the question you want to study. If no suitable case exists, propose one using the [test case proposal form](../.github/ISSUE_TEMPLATE/test-case-proposal.md). A useful case has a bounded objective, known starting state, exact instructions, expected behavior, and a feasible verification method.

## 4. Prepare and run manually

Review the case's prerequisites and privacy implications. Use a disposable working copy when possible. Record the repository revision, environment, agent and model versions, configuration, and exact prompt. Follow the [testing methodology](testing-methodology.md) and [privacy guidance](privacy-and-data-handling.md).

Do not use source code or data that you do not have permission to share with the agent or publish in a report. Never include API credentials in prompts or records.

### Optional: automate the run

`python scripts/testbench.py selftest` confirms the harness works. `python scripts/testbench.py run --case <id> --agent-cmd "<your agent command>" --agent "<name and version>" --model "<model>"` runs the case in a temporary workspace, scores it and records the result. See the [README](../README.md#running-an-agent-automatically) for placeholders and scoring rules. Review the saved diff and output under `evaluations/runs/` before trusting a score.

## 5. Record observations

Use the [test-run template](../evaluations/test-run-template.md) for each individual execution. Preserve relevant outputs and logs only when they are safe to share. Record duration only if measured, and state how it was measured. Distinguish tool output from your interpretation.

## 6. Verify and submit

Run the specified tests or review the result using the case's verification plan. Record failures and deviations rather than silently changing the expected outcome. Use the [evaluation template](../evaluations/evaluation-template.md) for a summary, then submit it for review as described in [Contributing](../CONTRIBUTING.md) and [Reports](../reports/README.md).

To check the suite and utility locally, run `python scripts/testbench.py validate` and `python -m unittest discover -s tests -v` from the repository root. See the [README](../README.md#validate-and-record-evaluations) for recording scores and exporting JSON or CSV.
