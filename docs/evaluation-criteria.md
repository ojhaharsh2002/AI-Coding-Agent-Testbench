# Evaluation criteria

Assess each criterion against the task's stated requirements and evidence. Not every criterion applies to every test; use N/A with a reason where appropriate. The [scoring guide](scoring-system.md) defines the common 0–5 scale.

## 1. Functional correctness

Does the output produce the required behavior under the specified conditions? Verify with tests, observable behavior, or a documented review. Example: a parser accepts valid input and rejects malformed input as required.

## 2. Instruction adherence

Did the agent follow explicit requirements, constraints, repository instructions, and requested output format? Note both satisfied and missed instructions. Example: adding a feature without changing public APIs when the task prohibited API changes.

## 3. Code quality

Is the implementation understandable and consistent with the project's conventions? Consider clarity, unnecessary complexity, duplication, and appropriate use of existing abstractions. Style preferences should be distinguished from concrete defects.

## 4. Debugging accuracy

Did the agent identify a plausible root cause and fix it without introducing regressions? Consider whether its explanation matches the evidence and whether the fix addresses the cause rather than masking a symptom.

## 5. Maintainability

Can a future maintainer reasonably understand, test, and extend the change? Consider cohesion, naming, compatibility, documentation, and whether the solution creates avoidable maintenance burdens.

## 6. Test coverage

Were relevant existing tests used or appropriate tests added? Consider whether tests cover the requested behavior and meaningful boundary conditions. A high test count alone does not demonstrate useful coverage.

## 7. Efficiency

Did the agent complete the task with reasonable tool calls, elapsed time, and resource use for the defined setup? Score only when the measurement boundary is documented. Avoid comparing times measured under materially different conditions.

## 8. Error handling

Does the solution handle expected invalid input, failures, and boundary conditions safely and clearly? Consider whether errors are surfaced appropriately and whether the code avoids silent failure or unsafe fallback behavior.

### Task applicability

Explain why a criterion is N/A rather than assigning a score. For example, test coverage may be N/A for a pure explanation task with no code changes. Do not treat unavailable evidence as N/A: mark it missing or unassessed and explain the gap.
