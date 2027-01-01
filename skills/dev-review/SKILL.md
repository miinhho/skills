---
name: dev-review
description: Review a change, commit, branch, working tree, pull request or related PRs. Recheck previous feedback, audit a diff, or draft an inline comment or thread reply.
---

# Review a change

For a focused question, trace only the changed paths needed to answer it. For existing code use [audit](../dev-audit/SKILL.md). For a description use [PR writing](../dev-pr/SKILL.md).

For an independent review, use a fresh reviewer uninvolved in implementation when authorized and available. Supply the scope and primary sources, let the reviewer form a judgment before seeing proposed findings, and reconcile disagreements against evidence. Disclose when independence was requested but unavailable.

## 1. Establish the purpose and pin the comparison

Use the request, commit messages, PR description, linked issues, and prior feedback as applicable to identify the intended outcome and governing constraints. Commit messages and the PR description explain intent; verify behavior in the implementation, relevant callers, and contracts. Identify the sources of applicable requirements and repository standards. If sources conflict in a way that changes the verdict, surface the conflict rather than choosing a requirement silently.

Choose the comparison that answers the request. Pin commits or immutable snapshots rather than relying on moving refs.

| Request | Comparison |
| --- | --- |
| Single commit | Compare the commit with its parent, or with the empty tree for a root commit. For a merge commit, use the request and history to establish the relevant parent and intended scope. |
| Branch or full PR | Pin the target head and base revision. Review what the branch introduces, ordinarily using the merge base for a diverged branch. |
| Since the last review | Compare the last reviewed head with the current head to find what changed. Check prior feedback against behavior at the current head. If asked for a verdict on the whole PR, assess the full PR comparison separately. |
| Work in progress | Capture the staged, unstaged, and untracked changes included in the request. Do not substitute `HEAD` for that snapshot. |

Do not attribute changes inherited from the base branch to the PR. Still review conflict resolutions and interactions between upstream and PR code when they change behavior on an affected path. After a rebase or force-push, do not rely on the commit list alone to establish what's new. If a baseline or earlier feedback is unavailable, state what that prevents you from determining and ask only for material missing evidence. An empty comparison is not a substantive review with no findings.

For staged and unstaged work retain both HEAD to index and index to disk, even when the net diff cancels. A test of the working tree may not cover the proposed commit.

For related PRs, derive ancestry and supported landing order from their bases and heads. Inspect common code once. Trace deleted APIs, defaults and callers across files at each supported intermediate state and at integration. Separate standalone regressions from conditional conflicts. Say which combinations were inspected or actually built.

## 2. Revisit prior feedback and diagnose the change

On a revision, start with the delta since the prior review. Reopen unchanged code when a changed dependency or caller can affect it. Reuse applicable observations and avoid rerunning checks for behavior-neutral edits unless a fresh result is required.

In a follow-up, map earlier feedback to the current code before raising new findings. Trace the behavior and impact along the affected caller paths rather than checking whether the old lines disappeared. Classify each prior point as **resolved, partially resolved, unresolved, or unable to verify**, with the evidence needed to support that judgment. If the same problem moved, do not report it as new. Check what the fix changes on paths that already worked, not only the case mentioned in the feedback.

Apply [diagnosis](../dev-common/diagnosis.md) in Change Audit mode. Supply the pinned comparison, sources for requirements and standards, relevant callers and contracts, and prior points to recheck. Keep **Standards** (repository rules and maintenance risks) distinct from **Spec** (requirements and preserved behavior). If no authoritative spec is available, leave Spec unassessed. Use separate reviewer contexts only when the scope or risk warrants independent review and the host supports it.

When behavior changes, distinguish a supported guarantee from an incidental implementation detail. Check what would happen to a real consumer if the old behavior disappeared. For a consequential assumption shared by the patch and its tests, derive an independent example from the contract and trace both versions. State which assertion would catch the failure or what it misses.

- If the validity of a proposed responsibility or state-ownership change is in question, use [design](../dev-design/SKILL.md) in supplied-design review mode. Do not design a new architecture as part of the review.
- If a plausible regression would escape existing checks, use [test review](../dev-test/references/review.md) to identify the smallest input and observation that expose it. Label unexecuted examples clearly.

Distinguish problems introduced or worsened by the change from pre-existing issues and optional improvements. For each finding, establish the trigger, affected path, and evidence. Group symptoms with the same cause. Recommend the smallest action the evidence supports: length or superficial similarity alone does not justify splitting or extracting code. If a broader change is warranted, explain which contract or boundary a local fix cannot address.

Before returning a current inline comment check the latest available head and existing discussion. Re-anchor changed lines and drop resolved points. On a frozen capture limit the claim to that snapshot. A repeated symptom with no new evidence rarely needs a second comment.

## 3. Deliver the requested output

Do not repeat the same content as both a report and comments unless asked for both.

- **Review report:** Give the comparison or repository snapshot, purpose, relevant prior feedback status, and separate Standards and Spec conclusions. Lead with consequential findings and give the location, condition, impact, and recommended action. Include verification and limitations when they affect the judgment. If there are no actionable findings, say so without claiming unexamined behavior passed.
- **Inline PR comment:** Explain what the code does under the relevant condition, why it matters, and what the author should change or clarify. Distinguish a required fix from a question or an optional suggestion.
- **Thread reply:** Answer the question or objection raised in the thread. If the assessment changed, explain what changed it. If disagreement remains, identify the condition or interpretation at issue.

Include evidence that helps the author understand and act on the point. Mention commands, formatting results, test counts, environment details, or reproduction status only when they explain the conditions of the problem or what the author needs to verify.

A review request does not authorize edits or test execution. A drafting request does not authorize posting comments, submitting a review, or approving a PR.
