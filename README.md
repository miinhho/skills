# Skills for coding agents

Describe the outcome you need, or name a skill explicitly if your agent supports it. A request can span several skills. For example, a bug fix, regression test and PR draft can all use the same reproduction.

## Install

Copy the contents of [skills/](skills/) into a skills directory your agent discovers. For development work, keep all nine `dev-*` skills and `dev-common/` side by side so relative links resolve. The common directory contains reference material. Each standalone skill can also be copied individually with its references.

You can omit `evals/` directories and the contributor instructions in `skills/AGENTS.md`. Installing the skills requires no scripts. Before upgrading, preserve local edits and remove superseded entries from discovery.

## Choose a development entry

| Request | Start here |
| --- | --- |
| Determine what an issue covers, compare related reports or draft a GitHub or Jira issue | [dev-issue](skills/dev-issue/SKILL.md) |
| Reproduce a failure, compare alternatives or test an assumption | [dev-probe](skills/dev-probe/SKILL.md) |
| Decide responsibilities, state ownership and acceptance evidence, or review a design | [dev-design](skills/dev-design/SKILL.md) |
| Fix a bug, implement a feature or simplify code while preserving behavior | [dev-change](skills/dev-change/SKILL.md) |
| Write or assess tests, investigate false passes or verify a workflow | [dev-test](skills/dev-test/SKILL.md) |
| Diagnose existing code or resume a whole-repository audit | [dev-audit](skills/dev-audit/SKILL.md) |
| Review a commit, branch, working tree, PR or related set of changes | [dev-review](skills/dev-review/SKILL.md) |
| Draft or revise a PR description against what the branch actually delivers | [dev-pr](skills/dev-pr/SKILL.md) |
| Identify outstanding author actions across open PRs and handle requested follow-up | [dev-follow-up](skills/dev-follow-up/SKILL.md) |

### How work moves between skills

> Fix the reservation bug, add a regression test and draft the PR. Use only this local checkout.

`dev-change` establishes the boundary. If the cause is uncertain it can use `dev-probe`. `dev-test` checks whether the test distinguishes the faulty implementation. `dev-pr` uses the resulting diff and observed runs. The draft does not trigger publication.

> Review both PRs together. Which one needs a change before we land them?

`dev-review` checks ancestry and interactions. It can consult the test or design review methods without starting an implementation. If the same code is being audited in its current state, use `dev-audit` instead.

> Which of my PRs need me today?

`dev-follow-up` separates unresolved feedback, failed checks and approval waits. Ask for fixes or replies separately or include them in the original request.

## Standalone skills

| Skill | Purpose |
| --- | --- |
| [react-cleaner](skills/react-cleaner/SKILL.md) | Simplify React components and Hooks while preserving consumer behavior. |
| [frontend-debugging](skills/frontend-debugging/SKILL.md) | Isolate browser and WebView failures and verify focused fixes. |
| [frontend-accessibility](skills/frontend-accessibility/SKILL.md) | Implement or review semantics, keyboard behavior and focus. |
| [frontend-bundling](skills/frontend-bundling/SKILL.md) | Diagnose builds and verify artifacts in intended consumers. |
| [context-memo](skills/context-memo/SKILL.md) | Continue work across phases and interruptions using OMP notebook and context tools. |
| [writing](skills/writing/SKILL.md) | Compose and revise reader-facing prose. For regular use, link the installed skill from instructions your agent loads. |

## Moving from the previous collection

`code-cleaner` becomes the preserve mode of `dev-change`. `code-audit` goes to `dev-audit` for existing code and `dev-review` for changes. Repository-wide reviews move from `code-review` to `dev-audit`. Use `dev-review` for other code reviews. `code-designer`, `evidence-driven-poc`, `test-guardian`, `issue-authoring` and `pr-authoring` become `dev-design`, `dev-probe`, `dev-test`, `dev-issue` and `dev-pr` respectively.

The [Magpie issue workflows](https://github.com/apache/magpie/tree/main/plugins/magpie-issue/skills) informed the separation between reproducing an issue, using evidence and deciding what to do next. This collection has no Magpie runtime dependency.

See [contributing and evaluating skills](CONTRIBUTING.md) and [workflow evaluations](evals/README.md).
