# `bug-bounty`

Defensive security research and bug-finding skills for [`nib`](https://github.com/getnib/nib) (`nib skills`) and any `SKILL.md`-compatible agent harness.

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
| [`scope-and-pin`](skills/scope-and-pin/SKILL.md) | Verify authorized scope, official release commit pin, defaults, and private output paths |
| [`attack-surface-map`](skills/attack-surface-map/SKILL.md) | Enumerate external entry points, trust boundaries, privilege transitions, and state invariants before auditing |
| [`hunt-with-swarm`](skills/hunt-with-swarm/SKILL.md) | Coordinate parallel `nib run -d` or `.nib/bin/swarm` workers with For-You feeds, refutations, and context curation |
| [`investigate-source-slice`](skills/investigate-source-slice/SKILL.md) | Trace one assigned source slice from input through callers, guards, and downstream impact |
| [`adversarial-challenge`](skills/adversarial-challenge/SKILL.md) | Independently refute candidate bugs across reachability, defaults, and mitigations before PoC work |
| [`check-design-history`](skills/check-design-history/SKILL.md) | Read git history, tests, docs, and known-issues lists to distinguish intended design from real bugs |
| [`prove-before-claim`](skills/prove-before-claim/SKILL.md) | Require a runnable reproducing test against real code and a clean control before reporting any bug |
| [`read-the-run-not-the-gate`](skills/read-the-run-not-the-gate/SKILL.md) | Inspect raw test, build, and capture outputs rather than trusting a wrapper gate |
| [`trace-impact-through-callers`](skills/trace-impact-through-callers/SKILL.md) | Trace attacker-controlled inputs from public entry points to downstream sink invariants |
| [`differential-fuzz-and-invariants`](skills/differential-fuzz-and-invariants/SKILL.md) | Write stateful invariant and differential tests to uncover multi-step edge cases |
| [`claim-validation-gate`](skills/claim-validation-gate/SKILL.md) | Four mandatory checks every finding must pass before writeup or disclosure |
| [`patch-and-regression-proof`](skills/patch-and-regression-proof/SKILL.md) | Verify minimal fixes fail the exploit PoC while keeping honest behavior intact |
| [`critical-hunt-fork-poc`](skills/critical-hunt-fork-poc/SKILL.md) | Verify critical findings on live-state forks against deployed source and real entry points with an honest control |
| [`disclosure-report-pack`](skills/disclosure-report-pack/SKILL.md) | Package verified reproduction steps, exact affected commits, impact bounds, and remediation guidance |
| [`bounty-packet-and-demo-video`](skills/bounty-packet-and-demo-video/SKILL.md) | Package submit-ready bounty packets with plain-English live terminal demo videos, individual PoC files, and ToS/leak checks |

## Validation

```sh
python3 scripts/validate_skills.py
```

## Responsible Use

These skills are designed for authorized code auditing, defensive triage, regression testing, and coordinated vulnerability disclosure. Always operate within authorized scope and never target live production systems.

## License

[MIT](LICENSE)
