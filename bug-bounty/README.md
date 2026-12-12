# `bug-bounty`

Five skills for critical bug hunting and claim validation for [`nib`](https://github.com/getnib/nib) (`nib skills`) and any `SKILL.md`-compatible agent harness.

Each skill stays out of the context window until needed: `nib` injects only the skill name and one-line description into the initial prompt, and the agent reads `SKILL.md` on demand when the task calls for it.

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

Verify discovery with `nib`:

```sh
nib skills
```

## Included Skills

| Skill | Purpose |
| --- | --- |
| [`adversarial-challenge`](skills/adversarial-challenge/SKILL.md) | Independently refute candidate bugs across reachability, defaults, and mitigations before PoC work |
| [`check-design-history`](skills/check-design-history/SKILL.md) | Read git history, tests, docs, and known-issues lists to distinguish intended design from real bugs |
| [`prove-before-claim`](skills/prove-before-claim/SKILL.md) | Require a runnable reproducing test against real code and a clean control before reporting any bug |
| [`claim-validation-gate`](skills/claim-validation-gate/SKILL.md) | Four mandatory checks every finding must pass before writeup or disclosure |
| [`critical-hunt-fork-poc`](skills/critical-hunt-fork-poc/SKILL.md) | Verify critical findings on live-state forks against deployed source and real entry points with an honest control |

## Validation

```sh
python3 scripts/validate_skills.py
```

## Responsible Use

These skills are designed for authorized code auditing, defensive triage, regression testing, and coordinated vulnerability disclosure. Always operate within authorized scope and never target live production systems.

## License

[MIT](LICENSE)
