---
name: dev-design
description: Design module responsibilities, state ownership, interfaces, dependencies, and acceptance evidence before implementation planning, then validate the design in an independent reviewer context. Also use for review-only requests about a supplied design; do not regenerate it or implement code.
---

# Design and review

Start with the user's outcome and settled choices. What would fail for a real consumer if the current design stayed in place? Prefer the simplest option that meets the contract, including during migration. For a new layer, weigh the coordination it removes against what callers inherit. If a disputed fact would change the choice, identify a [focused experiment](../dev-probe/SKILL.md). Design alone does not authorize execution.

Decide what should change, where it belongs, and how to judge it. This skill owns design and design validation, not implementation, cleanup, or merge-readiness review. Scale the artifact to the decisions: a small existing-module change does not need new modules or an elaborate document.

## Select the mode

- **Design and review:** derive a proposal using [the design method](references/design-method.md), then obtain independent review using [the review method](references/review-method.md).
- **Supplied-design review only:** review the supplied proposal with the review method. Do not first replace it with your own design. If you did not author the proposal and are in a fresh reviewer context, perform that review directly.
- **Explicit design-only request:** produce the design artifact and identify independent review as not performed. Do not claim the design is independently validated.

Read the relevant local method before that phase. Both methods are local references. A supplied design can be reviewed offline.

## Keep review independent

When independent review is authorized and available, give a fresh reviewer the original request, corrections, explicit choices and exclusions, project rules, source locations and permission limits. Keep the author's preferred verdict out of the request.

For a costly or disputed choice that is still open, let that reviewer first identify the simplest viable option and where it would fail, using the original sources before seeing the proposal. Then compare the proposal on the same user path. Use the same review for both judgments. If the proposal is already visible or the request is to review a supplied design, assess it directly.

If independent review was requested but unavailable, say so. A same-context check is self-review. Never claim a proposal was withheld after seeing it.

## Resolve the review

The reviewer classifies findings as `blocking`, `advisory`, or `none`, with requirement/evidence, impact, and the smallest correction. A missing implementation or unexecuted planned check is not by itself a blocking design defect. Unsupported high-risk assumptions and evidence that cannot establish the promised outcome can be blocking.

When revision is in scope, correct blocking issues and have the reviewer recheck affected claims. If a premise changes, revisit only decisions and acceptance cases that depend on it. Ask about material choices the available evidence cannot settle. Advisory findings alone do not require another round.

## Deliver

Connect the goal and preserved contracts to source-grounded responsibility/interface decisions, material alternatives, acceptance evidence, and remaining uncertainty. Distinguish observed implementation, supplied contracts, hypotheses, and proposals. Include the review mode and actual independence status, findings/verdict, and any unresolved blocking decisions. Planned observations are not executed results. Do not edit production code, produce implementation task lists, or claim code quality, coverage, performance gains, or E2E success from a design review.
