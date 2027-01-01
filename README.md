# Skills for coding agents

Use these skills to investigate bugs, change code, review pull requests and follow up on feedback. You can ask for several related tasks in one request.

> Fix the bug that prevents customers from reserving the last item. Add a regression test and draft a PR description using the test results.

## Installation

Copy the folders you need from [skills/](skills/) into your agent's skills directory. For example, Codex discovers personal skills in `~/.agents/skills/`.

- **Development** — Copy all `dev-*` folders together, including [dev-common](skills/dev-common/). The skills share reference material through relative links.
- **Standalone** — Copy any individual skill folder with its references.

## Development skills

| Task | Skill |
| --- | --- |
| Compare issue reports or draft an issue | [dev-issue](skills/dev-issue/SKILL.md) |
| Reproduce a bug or test a hypothesis | [dev-probe](skills/dev-probe/SKILL.md) |
| Design or review interfaces and component responsibilities | [dev-design](skills/dev-design/SKILL.md) |
| Fix a bug, add a feature or refactor code | [dev-change](skills/dev-change/SKILL.md) |
| Write tests or investigate why a check missed a bug | [dev-test](skills/dev-test/SKILL.md) |
| Audit an existing module or repository | [dev-audit](skills/dev-audit/SKILL.md) |
| Review a diff, a PR or several related PRs | [dev-review](skills/dev-review/SKILL.md) |
| Draft or update a PR title and description | [dev-pr](skills/dev-pr/SKILL.md) |
| Find which open PRs need your attention and why | [dev-follow-up](skills/dev-follow-up/SKILL.md) |

## Standalone skills

| Task | Skill |
| --- | --- |
| Simplify React components and Hooks | [react-cleaner](skills/react-cleaner/SKILL.md) |
| Diagnose browser and WebView bugs | [frontend-debugging](skills/frontend-debugging/SKILL.md) |
| Check keyboard navigation, focus and semantics | [frontend-accessibility](skills/frontend-accessibility/SKILL.md) |
| Troubleshoot builds and verify bundles in consuming apps | [frontend-bundling](skills/frontend-bundling/SKILL.md) |
| Resume interrupted work in OMP | [context-memo](skills/context-memo/SKILL.md) |
| Write or revise prose for a specific audience | [writing](skills/writing/SKILL.md) |
