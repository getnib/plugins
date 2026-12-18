---
name: autoresearch
description: Improve any effort by one measured iteration at a time: define the metric, propose one change, run the eval, keep it only if the metric improves, record the iteration and update the trend. Use on every wake and in the nightly dream.
---

# autoresearch

A skill is how an effort iterates. One iteration = one versioned change to a skill, prompt, harness or process, measured against the same metric before and after.

The loop uses nib's built-in primitives only: Skills (this file), Goal (the metric and rules), Meter (cost), Self-Wake (the next loop) and an editable transcript.

## The loop (one iteration per wake or dream)

1. **Define the metric and the guardrails first.** Read the effort's goal and measure. State the single number that must move (higher or lower), the floor or target, the eval set, and the budget (wall time, $, turns). Compare only within one measure ID: if the task set, grader or budget changes, bump the ID and re-score.
2. **Propose exactly one change.** Pick a skill, prompt, tool, harness setting or process tweak. Write the hypothesis in one line: "If we <change>, <metric> will move by <amount> because <reason>."
3. **Run the eval the same way as the baseline.** Same tasks, same model, same budget. Prefer paired runs on reserved/held-out cases. Record: pass/fail per case, wall seconds, tokens and $, turns.
4. **Keep only if the metric improves** (and quality, cost and wall time did not regress beyond the stated guardrail). A quick gain must hold on reserved cases before a new minor version; only a change that passes the full suite reaches production. Otherwise discard it and record the negative result too.
5. **Version and record the iteration.** Commit the change. Append one line to `gs://cindersec-durable/kg/<effort>/iterations.jsonl` (or the effort's local mirror) with:
   ```json
   {"ts":"2026-01-01T00:00:00Z","effort":"<effort>","optimizer":"<chat or null>","skip_reason":null,
    "skill":{"name":"<skill>","version":"0.1.1","repo":"getnib/private-plugins","commit":"<sha>"},
    "code":[{"repo":"getnib/nib","version":"0.2.15","commit":"<sha>"},{"repo":"<other repo>","commit":"<sha>"}],
    "orchestration":{"repo":"getnib/nib-orchestration","commit":"<sha>"},
    "eval_harness":{"repo":"<repo>","commit":"<sha>"},
    "model":"<model id>","served_model":"<served model id>","advisors":[{"name":"<advisor>","calls":0}],
    "config":{"flags":"","max_turns":40,"temperature":0,"box_size":""},
    "prompt":{"version":"<goal/prompt version>","goal":"<goal version or link>"},
    "inputs":{"dataset":"<benchmark or eval set>","version":"<version>","trajectory_set":"<id>","lora":"<version>"},
    "metric_before":0.0,"metric_after":0.0,"unit":"<unit>","n":0,
    "cost_usd":0.0,"wall_s":0,"transcript":"gs://<bucket>/<transcript.jsonl>",
    "what_changed":"<one line>","kept":true,"evidence":"gs://..."}
   ```
   Every field that contributed to the result is recorded with a link so any result can be reproduced and diffed: the code commit SHA and link for every repo involved (nib version, plugin/skill version+commit, orchestration commit, eval harness commit), model and served model, advisors used, config flags, prompt/goal version, inputs (dataset/benchmark version, trajectory set, LoRA version), metric before/after, cost, time and the transcript link.
6. **Update the trend and the dashboard.** The metric-over-iterations graph and the effort's Iterations panel read that file: version, what changed, the commit link and the metric trend.
7. **Arm the next wake.** The loop stops only when the goal is met or the work is cancelled: mark a finite goal `<!-- GOAL_COMPLETE -->` or `<!-- GOAL_CANCELLED -->`; an ongoing goal keeps iterating.

## Rules
- One change per iteration; if you cannot attribute the delta, split the change.
- Never edit the eval or the metric to make a change look good. Fail closed: a blocked or missing eval is not a pass.
- Keep each iteration's evidence (command, output, file paths) so a later reviewer can rerun it.
- Nightly dream: run one autoresearch iteration on each skill of the effort, then rewrite the skill or process for tomorrow with what you learned.
- The loop is generic: keep effort-specific details, secrets and internal hosts out of the plugin.

## Record every change
Append only. One JSON object per line, one new file or one append per iteration; never rewrite history. `scripts/validate_iterations.py` checks the schema.
