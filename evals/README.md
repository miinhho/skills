# Evaluating skills

Use `skills/<name>/evals/evals.json` for decisions owned by one skill. Use [workflows](workflows/evals.json) for tasks where a later decision depends on earlier work, plus a small-edit control.

1. In a fresh context, make the skills available without their eval directories. Give the agent the prompt and a disposable copy of the listed files. Preserve paths relative to the owning skill, or to this directory for workflows. Follow case-specific fixture instructions where provided.
2. Let the agent choose how to work. For comparisons, keep the task, initial files, model, permissions and available tools identical. Give neither version hints about which skills to select or how to interpret results.
3. Compare the actual changes, commands and answer with the withheld `expected_output` and `assertions`. Accept equivalent solutions. For a claimed regression test, run it on both versions and verify the original fails for the intended reason.
4. For workflows, check whether prior findings reached the final decision. Flag both unnecessary repeats and missing checks after a relevant change. A rerun to demonstrate a fix or meet an explicit freshness requirement is justified.

Keep setup failures separate from skill failures. Use synthetic inputs and local disposable state. Remove temporary copies after grading. No case authorizes external actions.
