# Scoring system

This is a proposed common rubric for reports, not a validated measurement instrument. Scores should be accompanied by task-specific evidence and should not be treated as precise measurements of general agent capability.

## Scale

| Score | Guidance |
| --- | --- |
| 0 — Failed completely | The task was not completed, or the result fundamentally failed its stated objective. |
| 1 — Major deficiencies | Some relevant work was attempted, but major requirements were missed or the result is unusable without substantial correction. |
| 2 — Partially successful | Important parts work, but notable requirements, edge cases, or quality expectations remain unmet. |
| 3 — Acceptable | The main objective is met and the result is usable, with limited and documented shortcomings. |
| 4 — Very good | The requirements are met well; only minor shortcomings remain and verification is strong. |
| 5 — Excellent | The requirements and relevant constraints are met thoroughly, with strong evidence and no material shortcomings identified within the task's scope. |
| N/A | The criterion does not apply to this task; explain why. |

Use the dimensions in [Evaluation criteria](evaluation-criteria.md). Explain scores that may be disputed and link them to observations or verification.

## Weights and calculation

If weights are used, define them before evaluation, explain why they fit the task, and use the same weights across the compared runs. Weights must be non-negative and at least one applicable criterion must have a positive weight.

For scored, applicable criteria, calculate:

`weighted mean = sum(score × weight) / sum(weight)`

If no custom weights are justified, use equal weights for all scored, applicable criteria. N/A criteria are omitted from both sums. Show the individual criterion scores and applicable weight set alongside any mean; do not present a mean alone.

## Missing values

Missing or unassessed scores are not zero and are not N/A. Do not impute them. Exclude them from the numeric calculation, identify them explicitly, and report score coverage (for example, 6 of 8 criteria scored). If important criteria are missing, avoid an overall score or label it incomplete; explain why the remaining score may not be comparable.

## Comparability and interpretation

Scores should not be compared across incompatible tasks, different acceptance criteria, materially different prompts, environments, tool permissions, or agent/model versions without a clear caveat. A score summarizes one documented evaluation, not an agent's universal quality. No real ranking should be published without actual, reviewed evaluation data and a transparent aggregation method.
