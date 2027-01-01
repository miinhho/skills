# Contributing skills

Start with a task the agent handles poorly. Describe the failure and the observable outcome that would resolve it. Check whether an existing skill already owns the decision.

## Writing a skill

- Put the skill in `skills/<name>/SKILL.md` with matching `name` and a description that helps an agent recognize when to use it.
- Explain which evidence changes the decision and where to stop. Keep the common path short. Put substantial optional detail in linked references.
- Link directly to a related method when a specific question needs it. Respect the original request and permissions across those links.
- Keep development links relative to sibling directories. Standalone skills keep their own resources. Check links from a copy without evals and update the [catalog](README.md) when discovery changes.

## Checking a change

Use [independent examples](evals/README.md) that exercise the failure and a nearby case that should keep working. Put single-skill cases with their owner and combined tasks in `evals/workflows/`. Keep real contribution histories and private data out of fixtures.

Compare behavior with the previous version. Include relevant observations and limitations in the contribution description. Keep run outputs and temporary projects outside the repository.
