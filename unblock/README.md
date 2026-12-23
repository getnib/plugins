# `unblock`

Keep every [`nib`](https://github.com/getnib/nib) agent doing useful work and never stuck: stuck detection from meter + transcript, specific fixes, wake re-arming, take-over after two stuck checks, plus speed / cost / context checks on every wake.

Built only from nib primitives: Ping, Goal, Meter, Self-Wake, editable transcript. No new primitive or command.

## Install
```sh
git clone https://github.com/getnib/plugins.git
./plugins/unblock/install.sh            # into ~/.config/nib/skills/
./plugins/unblock/install.sh --project . # or into ./.nib/skills/
```

## What you get
- `skills/unblock/SKILL.md` — the supervisor check, the stuck rules, the faster/cheaper/context questions and the graphs to track.
- `skills/unblock/scripts/children_health.py` — one-shot child health table from `.nib/agents.jsonl` + `meta.json`.
