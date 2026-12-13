# getnib/plugins

Plugins for [nib](https://github.com/getnib/nib). nib itself ships only primitives (one `bash` tool, an editable transcript, a meter, processes and an inbox). Anything domain-specific lives here as a folder of `SKILL.md` skills plus an installer.

| Plugin | What it does |
| --- | --- |
| [`bug-bounty`](bug-bounty/README.md) | Core security validation, history-check, caller-tracing, gating, and output-proof skills |
| [`forecasting`](forecasting/README.md) | Probabilistic forecasting distribution tools, failure lessons, and calibrated veto recipes |

## Install

```sh
git clone https://github.com/getnib/plugins.git
./plugins/bug-bounty/install.sh            # into ~/.config/nib/skills/
./plugins/bug-bounty/install.sh --project . # or into ./.nib/skills/
ls -1 ~/.config/nib/skills                  # verify installed skills
```
