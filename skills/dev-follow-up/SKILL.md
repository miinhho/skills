---
name: dev-follow-up
description: Triage outstanding work on open PRs, CI failures, conflicts and pending reviews. Coordinate requested fixes and replies across a PR queue. Use dev-review for a single technical review.
---

# Find the next action on each PR

For a status request, inspect the available PRs without making changes. Identify the viewer's role, base, head, checks, open threads and approvals. Mark gaps in a partial listing.

Check shared causes first. A failing base job or pending prerequisite PR can block several branches. Identify the next action and who can take it for each PR, including any independent blockers.

- **Feedback.** Use [review](../dev-review/SKILL.md) to verify prior feedback against the current caller path. A moved line, resolved thread or author reply is insufficient on its own. Keep unanswered questions visible.
- **CI.** Match the job, revision, failure and environment against the base and prior attempts. A failure outside changed files can still be a caller regression. Use [test analysis](../dev-test/SKILL.md) if the signal is ambiguous. Distinguish cancellation, pending work and failure. A local pass cannot satisfy required CI. Avoid duplicate reruns. A green retry leaves the cause open.
- **Integration.** Distinguish an actual conflict, a required update and a merely newer base. Check dependent PRs when the order matters. Pending review may need no author action.

Return the actionable items first, with evidence and the smallest next step. Keep waiting items brief. Do not suggest a push, rerun or merge just to make progress.

Only when requested, route a specific fix to [change](../dev-change/SKILL.md), recheck the affected head and prepare the requested thread reply. Use [pr](../dev-pr/SKILL.md) only if a requested description needs updating. Distinguish local edits from remote results. Before any authorized remote action re-read its target and stop that action if the target or prerequisite changed. After an ambiguous response inspect remote state before retrying. Never treat a draft or green checks as publication or merge permission.
