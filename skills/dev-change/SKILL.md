---
name: dev-change
description: Implement a feature, fix a bug, or refactor existing code while preserving behavior. Use for changes to the product, including a fix followed by a PR draft.
---

# Make the requested change

Inspect the requested target, local instructions, existing edits and affected callers. Use [issue analysis](../dev-issue/SKILL.md) for unresolved scope. For a small mechanical edit, check the diff and applicable formatting or lint rules. Skip unrelated investigation and finish any requested deliverables.

## Choose the success condition

- **Fix.** Start from the reported failure or reviewer's example. Verify it still applies to the current caller. Find where the behavior first diverges from the contract. Use [probe](../dev-probe/SKILL.md) only when competing explanations would lead to different fixes.
- **Feature.** Trace the public entry through configuration, persistence and error handling where applicable. Exercise it as a consumer would. Preserve existing behavior when the feature is absent or disabled.
- **Preserve.** Follow [cleanup](references/preserve.md) for real before/after evidence. Confirm the cleanup goal separately by tracing the remaining policy owners, dependencies or complexity. When an existing behavior is itself wrong, separate that decision from the cleanup.

Before committing to a material change in ownership, lifetime, interface or compatibility, use [design](../dev-design/SKILL.md) if the decision is unresolved. Reuse a justified supplied design that still covers the callers. A local fix restoring an explicit contract rarely needs a design round.

## Implement and check

Change the smallest coherent path that delivers the outcome. Respect unrelated edits. Keep migrations compatible with the supported intermediate states. Keep behavior changes distinguishable from incidental cleanup.

Reuse a failing example as a [regression test](../dev-test/references/design.md) when practical. If it passes before the fix, check the trigger and assertion before relying on it. Compare the same case after the change and check the nearest unaffected behavior. Diagnose new failures before stacking edits. For a review fix, explain whether the original example is resolved.

Report the change, relevant checks and remaining risks. If a [PR draft](../dev-pr/SKILL.md) was requested, base it on the resulting diff and actual observations. A draft does not authorize publication.
