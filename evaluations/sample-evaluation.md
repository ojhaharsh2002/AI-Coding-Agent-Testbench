# Sample evaluation: ExampleAgent basic input validation

> **Fictional example. All agent details, scores, observations, and results below are illustrative and are NOT actual benchmark results. Do not cite this sample as evidence about any real tool.**

## Identification

- **Evaluation ID:** `EXAMPLE-001`
- **Date:** Fictional
- **Evaluator:** Example Evaluator (fictional)
- **Agent:** ExampleAgent (fictional)
- **Model/version:** ExampleModel 1.0 (fictional)
- **Test category:** Code generation
- **Test case:** Fictional task created for this sample

## Environment

- **Operating system:** Example OS (fictional)
- **Runtime/toolchain/dependencies:** Example Runtime 1.0 (fictional)
- **Starting state:** A fictional starter project containing a function that validates a positive integer.
- **Agent configuration:** Fictional configuration; no real service was used.

## Task

- **Task description:** Add a helper that accepts a positive integer and returns its double.
- **Prompt used:** “Implement the helper, reject non-positive or non-integer input with a clear error, and add tests.”
- **Expected behavior:** Return twice the input for positive integers; reject zero, negative numbers, and non-integers.

## Illustrative run and verification

- **Number of runs:** 1 fictional run.
- **Actual behavior:** ExampleAgent produced a helper and three tests. In this fictional scenario, the helper rejected zero and negative values but did not reject a fractional value.
- **Verification:** A fictional test suite passed its positive, zero, and negative cases; an additional fractional-input check failed.
- **Execution duration:** Not measured.
- **Interventions:** None in the fictional scenario.

## Illustrative scores

| Criterion | Score | Illustrative rationale |
| --- | --- | --- |
| Functional correctness | 2 | Main case worked, but one stated input category was mishandled. |
| Instruction adherence | 3 | Most requested behavior and tests were attempted; one constraint was missed. |
| Code quality | 3 | The fictional implementation was readable for the small task. |
| Debugging accuracy | N/A | This task did not ask for debugging. |
| Maintainability | 3 | No material maintainability issue was part of this fictional review. |
| Test coverage | 2 | The fractional-input boundary was initially omitted. |
| Efficiency | N/A | Duration and comparable resource use were not measured. |
| Error handling | 2 | The fictional implementation did not reject all invalid inputs. |

No aggregate score is calculated in this example. All details are invented solely to demonstrate the format; they are not actual agent evaluation data.

## Limitations

This fictional example describes one hypothetical run and has no real evidence, environment, or reproducible test case. It must not be used to compare or characterize actual coding agents.
