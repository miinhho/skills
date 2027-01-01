# Module checklist

Build a separate list for each module from its actual responsibilities. Identify its entry points, supported consumers, dependencies and sources of requirements. Turn applicable questions below into concrete checks naming the operation, condition and expected result. Add domain-specific invariants discovered during inspection.

| Area | Questions to resolve |
| --- | --- |
| Responsibility | Which decisions does this module own? Where do callers repeat, bypass or reinterpret them? |
| Public behavior | What must callers observe for defaults, boundary values, errors and supported older inputs? Which promises have a source? |
| Dependencies | What assumptions about units, ordering, optional values, versions or configuration cross a boundary? Do both sides agree? |
| State and lifetime | Who owns changes and cleanup? What survives partial failure, cancellation, concurrent use or retry? |
| Cost | How do work, memory, I/O or retained resources grow with realistic input? What bounds them and why? |
| Simplification | Which constraints still have a consumer? What can be removed or delegated while preserving supported behavior? |
| Verification | Which assertions observe the consumer result? Which plausible wrong result could pass? What independent example distinguishes them? |

Adapt the list to the module. For a configuration loader, check precedence when a value is explicitly empty. For a queue, check what a retry delivers after a partial write. For a documentation example, trace the documented call against the supported public interface.

Record each check as a question, evidence (path and symbol, contract, or observed result), outcome and any remaining gap. Distinguish a finding, no issue found, blocked and inapplicable. Give reasons for skipped areas, grouping related ones. If a requirement is unavailable, keep Spec unassessed and state what source inspection established. Do not turn uncertainty into a pass.

For example, a local check might show that a scheduler accepts a delay in seconds. A separate flow check should trace whether the client converts its millisecond input before scheduling. Record the flow once and reference it from both modules. Neither module's unit tests alone establish that handoff.
