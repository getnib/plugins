# `autoresearch`

The generic improvement loop for any [`nib`](https://github.com/getnib/nib) effort: define the metric, propose one change, run the eval, keep it only if the metric improves, record the iteration, update the trend.

Built only from nib's existing primitives: Skills, Goal, Meter, Self-Wake and the editable transcript. No new primitive or command.

## Install

```sh
git clone https://github.com/getnib/plugins.git
cd plugins/autoresearch
./install.sh                 # into ~/.config/nib/skills/
./install.sh --project .     # or into ./.nib/skills/
```

## What you get
- `skills/autoresearch/SKILL.md` — the loop, the iteration record schema and the rules.
- `scripts/validate_iterations.py` — checks an `iterations.jsonl` file (fields, ordering, kept flags).
- `evals/test_validate_iterations.py` — a smoke eval for the validator.

## Iteration record
Each kept or discarded iteration appends one line: `ts, effort, skill, version, commit, what_changed, metric_before, metric_after, unit, n, cost_usd, wall_s, kept, evidence`.
Keep the file at `gs://<your-bucket>/kg/<effort>/iterations.jsonl` (append-only) so the metric-over-iterations graph and the effort's Iterations panel can read it.


## Optional benchmark / frozen-split / decision fields

Additive; records without them stay valid. Validated by `autoresearch/scripts/validate_iterations.py`:
`train_score, test_score, full_score (headline point), n_train, n_test, ci ([lo,hi] or {lo,hi}),
split_version, split_hash, cost_usd, reasoning, change_class (capability|cost|infra|qol),
benchmark_run (id or null for infra/qol)`. `train_score`/`test_score` require `full_score`; a
top-level `score` must equal `full_score`; `split_version` and `split_hash` come together;
`change_class=capability|cost` without `benchmark_run` warns (does not fail).

Frozen splits: a changed split = a NEW `split_version` = a NEW graph series; points of different
split versions never share a line. The iteration point-detail view shows train/test/full scores,
delta vs the previous kept point on each, n_train/n_test, CI, cost, split_version, split_hash,
reasoning, change_class and benchmark_run. Mirror: nib-orchestration `autoresearch/tools/bench_schema.py`.
