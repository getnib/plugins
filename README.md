# getnib/plugins

Plugins for [nib](https://github.com/getnib/nib). nib itself ships only primitives (one `bash` tool, an editable transcript, a meter, processes and an inbox). Anything domain-specific lives here as a folder of `SKILL.md` skills plus an installer.

| Plugin | What it does |
| --- | --- |
| [`bug-bounty`](bug-bounty/README.md) | Scope, hunt, refute, prove with a runnable PoC, and write the disclosure report |

## Install

```sh
git clone https://github.com/getnib/plugins.git
./plugins/bug-bounty/install.sh            # into ~/.config/nib/skills/
./plugins/bug-bounty/install.sh --project . # or into ./.nib/skills/
nib skills                                  # check discovery
```
