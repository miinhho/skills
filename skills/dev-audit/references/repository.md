# Full and incremental repository review

Review the requested tree with [diagnosis](../../dev-common/diagnosis.md) in Existing Code Audit mode. A full pass includes unchanged code. An incremental pass updates the same coverage record. Keep PR comparisons and their verdicts separate.

## Map the tree

Identify the repository, checkout, revision, applicable guidance, scope and local changes. For a fixed revision use its tree and blob IDs. For a working tree include tracked and nonignored untracked files (in Git, `git ls-files -z --cached --others --exclude-standard`, deduplicated). Record current content hashes, file kinds and relevant modes. Record symlink targets without following them. Account for missing tracked paths as deletions. With a supplied capture, state what its inventory can establish.

Group paths by responsibility using manifests, build targets, entry points, imports and runtime registration. Include shared configuration, scripts, documentation, examples, generated outputs and fixtures. Give each path a primary module and record other consumers. Track external boundaries and any unavailable artifacts explicitly.

Before diving into one module, list all modules, their paths, consumers and open questions. Use the module checklist in [module checks](../../dev-common/module-checklist.md) for each. Map user-visible flows across modules and assign each flow a separate check with its entry point, handoffs and expected outcome. Start with high-impact paths and continue through the remaining list.

Work through each module's list against its files, tests and consumers. Add newly discovered checks to the owning module, even if inspected earlier. Close a module only after reconciling its paths and answering each applicable question. Keep the individual answers in the checkpoint even when the report summarizes them.

## Track evidence

Keep a compact checkpoint in the review output or session. When persistence is authorized, use a designated local location outside tracked content, keep it out of the inventory and report where to resume. Otherwise provide a portable handoff for unfinished work. Never store source dumps or secrets. Record the snapshot and scope with these entries:

| Entry | Evidence to retain |
| --- | --- |
| Path | Module, identity, state, inspected symbols or relevant content, or exclusion reason |
| Module | Responsibility, dependencies, checklist items with individual outcomes and evidence |
| Flow | Participating modules, contract, concrete input, observed or source-traced result and gaps |
| Finding | Cause, supporting entries, impact, disposition and any known issue or PR |

Update after each module and before interruption. Use pending, in progress, reviewed, stale or excluded for coverage. Require a reason for each exclusion. Enumeration, test success and issue closure alone never establish inspection. A verified defect can coexist with completed coverage. Group findings by independently fixable cause. Reconcile known reports when available and distinguish existing work from new findings.

## Resume and finish

Resume a matching checkpoint unless a fresh pass was requested. If none exists, build the full inventory and disclose the missing baseline. If the user limited the task to a delta, report what comparison is possible within that limit.

Reconcile the inventory on resume and again before reporting. Compare content even at unchanged HEAD. Include additions, removals and both sides of renames. Check remaining references to deleted behavior. Reopen changed entries and mark affected checklist items, consumers and flows stale, following indirect dependencies while the effect propagates. Revisit exclusions and findings whose evidence changed. Keep unrelated evidence. If dependency information is incomplete, widen the affected scope or record the uncertainty.

Report reviewed and excluded counts against totals for paths, modules and flows, with remaining items, limitations and the next unfinished check. Summarize module conclusions and link or include the checklist evidence as needed. Claim completion only when every entry and applicable check is accounted for with current evidence or a justified exclusion. Identify exclusions in the verdict. Missing evidence, blocked checks and concurrent changes left unexamined keep the pass incomplete.
