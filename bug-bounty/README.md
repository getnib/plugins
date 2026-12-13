# `bug-bounty`

Minimal defensive security research and validation skills for [`nib`](https://github.com/getnib/nib) and any `SKILL.md`-compatible agent harness.

Each skill stays out of the context window until needed: `nib` discovers installed skills under `~/.config/nib/skills/` (or `.nib/skills/`), injects only the skill name and one-line description into the initial prompt, and the agent reads `SKILL.md` via `bash` on demand when the task calls for it.

## Install

Install globally into `~/.config/nib/skills/`:

```sh
git clone https://github.com/getnib/plugins.git
cd plugins/bug-bounty
./install.sh
```

Or install into a single repository's `.nib/skills/` (project skills override global skills of the same name):

```sh
./install.sh --project /path/to/repo
```

Verify installed skills:

```sh
ls -1 ~/.config/nib/skills
```

## Included Skills

| Skill | Purpose |
| --- | --- |
| [`prove-before-claim`](skills/prove-before-claim/SKILL.md) | Require a runnable reproducing test against real code and a clean control before reporting any bug |
| [`check-design-history`](skills/check-design-history/SKILL.md) | Read git history, tests, docs, and known-issues lists to distinguish intended design from real bugs |
| [`trace-impact-through-callers`](skills/trace-impact-through-callers/SKILL.md) | Trace attacker-controlled inputs from public entry points to downstream sink invariants |
| [`claim-validation-gate`](skills/claim-validation-gate/SKILL.md) | Four mandatory checks every finding must pass before writeup or disclosure |
| [`read-the-run-not-the-gate`](skills/read-the-run-not-the-gate/SKILL.md) | Inspect raw test, build, and capture outputs rather than trusting a wrapper gate |

## Validation

```sh
python3 scripts/validate_skills.py
```

## Responsible Use

These skills are designed for authorized code auditing, defensive triage, regression testing, and coordinated vulnerability disclosure. Always operate within authorized scope and never target live production systems.

## License

[MIT](LICENSE)
