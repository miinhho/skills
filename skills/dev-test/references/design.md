# Design a discriminating test

Start with a plausible wrong answer and a valid alternative implementation. The test should reject the former and accept the latter.

## Choose the observation

- Test a rule directly when its inputs and result establish the guarantee. If the defect depends on two components agreeing, exercise their interaction or verify each side against an independent contract.
- Check where a fake obtains its answer. A fake that supplies a predetermined success regardless of the request cannot establish that the request was correct. Capture what crossed the boundary. A local dispatch check may end there.
- Observe the promised effect. To establish resource release, show that a waiting consumer can proceed or observe release of the actual resource. A retry should be distinguishable from replaying a cached failure.
- Assert exact order, counts, bytes, or time only when the boundary promises them. Preserve meaningful constraints when relaxing incidental ones. Comparing sets can hide forbidden duplicates.

## Choose inputs that isolate the cause

Inspect fixture defaults, inherited settings, and prior state for alternate ways to satisfy the check. Remove setup that obscures the trigger. Vary one cause at a time and include combinations when precedence matters. For validation errors, satisfy earlier checks and observe the intended rejection.

Use fixed examples or an independently justified invariant for expected results. A round trip can hide matching mistakes in both directions. Include important endpoints explicitly when sampling generated inputs. Use distinguishable values for phases or records that could be confused.

For conditional behavior, hold the input fixed where the condition changes the expected result. Separate boundary checks can miss a caller that drops the condition.

## Show the regression

When feasible, run the focused case on the broken and corrected versions. Check that the intended assertion fails for the expected reason. If only source is available, explain the counterexample and label the prediction. Expand checks according to affected consumers and repository guidance.

Treat coverage gaps and surviving mutants as leads. Ask whether the changed outcome violates a current guarantee, whether the input reaches it, and whether the observation distinguishes it. Leave permitted behavior unconstrained. Use a controlled fault only when it adds evidence worth the setup.
