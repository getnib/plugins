# getnib/plugins

General plugins for [nib](https://github.com/getnib/nib). nib itself ships only primitives (one `bash` tool, an editable transcript, a meter, processes and an inbox). Plugins here are useful to any nib user; effort-specific plugins live in a private repo.

| Plugin | What it does |
| --- | --- |
| [`autoresearch`](autoresearch/README.md) | The generic improvement loop: define the metric, propose one change, run the eval, keep it only if the metric improves, record the iteration, update the trend |
| [`unblock`](unblock/README.md) | Keep-moving supervisor: stuck detection, specific fixes, wake re-arming, plus speed / cost / context checks on every wake |

## Install

```sh
git clone https://github.com/getnib/plugins.git
./plugins/autoresearch/install.sh            # into ~/.config/nib/skills/
./plugins/autoresearch/install.sh --project . # or into ./.nib/skills/
ls -1 ~/.config/nib/skills                    # verify installed skills
```
