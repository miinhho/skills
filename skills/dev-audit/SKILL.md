---
name: dev-audit
description: Diagnose existing code, inspect a module or start, resume and refresh a repository-wide audit. For changes between versions use dev-review.
---

# Audit existing code

Audit existing behavior without editing it. For regressions introduced by a change use [review](../dev-review/SKILL.md).

For a local question, trace the affected path using [diagnosis](../dev-common/diagnosis.md). For a repository audit, [map responsibilities and track coverage](references/repository.md). Start with shared policies and high-impact boundaries. Use [module checks](../dev-common/module-checklist.md) to cover each area. Mark sampled and uninspected paths explicitly. A sample cannot complete an exhaustive review.

For a layer that appears redundant, identify its consumers and what would fail without it. Compare its maintenance cost with the simpler path. Check whether complexity disappeared or moved into callers, configuration or tooling. Use [test review](../dev-test/references/review.md) if a passing test could hide a broken path.

If fixes are requested, use [change](../dev-change/SKILL.md) on supported findings. Revisit the original trigger and affected consumers. For duplicated policy, check how many paths still decide it independently.
