---
name: test-guardian
description: Design, write, review, or simplify unit, integration, and end-to-end tests. Investigate false passes, flaky checks, coverage gaps, and surviving mutants, or verify a specific workflow. Skip routine test execution when no assessment is requested.
---

# Test guardian

Identify the regression that matters to a caller. Determine whether the proposed evidence distinguishes correct behavior from that regression and still accepts valid implementations.

## Establish the claim

Derive the required outcome from the request, acceptance criteria, current callers, and interface guarantees. Trace puzzling constraints to their original purpose and check whether it still applies. Existing assertions, implementation details, and coverage scores alone cannot establish a requirement. Surface uncertainty when it affects the decision.

Trace the relevant input from its preconditions through the components actually exercised to the completion point and observed result. Identify substituted dependencies and how the result belongs to this invocation. Choose the smallest boundary that can expose the defect. An internal guarantee such as releasing a resource can matter to another caller even when the public API hides it.

## Follow the requested task

- **Design or write tests.** Choose inputs and independent expected outcomes that distinguish the plausible defect. Use [test design](references/design.md) for fixtures, boundary selection, and regression cases.
- **Review or simplify tests.** Map current requirements to existing cases before deciding what to keep. Check for a skipped or ineffective assertion, an unstable verdict, the wrong target, or evidence of only an intermediate result. Use [test review](references/review.md) for exceptions, counterexamples, and removal decisions.
- **Verify a workflow.** Use [runtime verification](references/verification.md) to exercise the smallest scenario that answers the claim. Use it also for controlled faults or stateful experiments when warranted.

Keep reviews read-only. Use source and existing artifacts unless execution was requested or already authorized. A request to verify a workflow does not authorize changing the product, accessing unrelated services, or publishing results. If a tool or permission is missing, identify the specific gap and complete the available checks.

## Deliver the result

For new or changed tests, explain which failure the case detects and what was actually checked. Preserve the required outcome when fixing a check. Suppressing failures, loosening expectations, or increasing a timeout needs justification from the contract.

For review findings, give the location, required behavior, concrete condition causing a wrong verdict, impact, and smallest correction. Group symptoms of one cause. Distinguish confirmed defects from maintenance suggestions and unresolved questions. If no defect is confirmed, say so without inventing extra requirements.

For execution, report the observed outcome and any limit that changes its interpretation. Source review alone cannot establish a successful run.
