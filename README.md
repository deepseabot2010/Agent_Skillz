# Agent Skillz

A small, public, owner-maintained library of reusable agent skills by [deepseabot2010](https://github.com/deepseabot2010). Read, clone, adapt and share under [MIT](LICENSE). This repository contains one generic skill; no personal channel data or private production assets are included.

| Skill | Use it for |
| --- | --- |
| [youtube-growth-production](skills/youtube-growth-production/SKILL.md) | Evidence-based channel strategy, research, truthful packaging, production/accessibility review, publishing preparation and scoped analytics |

## Install in Codex

Requires Git for cloning; Python 3.10+ only for optional helpers and local validation. Research needs current web access; private analytics or channel writes need your own authorized access. No API keys, paid provider, other skills or Python packages are required by the shipped runtime.

Clone into a new directory, review the files, then link the skill into your personal Codex skill directory:

```sh
git clone https://github.com/deepseabot2010/Agent_Skillz.git
cd Agent_Skillz
mkdir -p "$HOME/.agents/skills"
test ! -e "$HOME/.agents/skills/youtube-growth-production" && \
  test ! -L "$HOME/.agents/skills/youtube-growth-production" && \
  ln -s "$PWD/skills/youtube-growth-production" "$HOME/.agents/skills/youtube-growth-production"
```

The guard checks refuse an existing destination (including a broken symlink): inspect it instead of overwriting another installation. Current Codex supports [user and repository skill folders and symlinks](https://learn.chatgpt.com/docs/build-skills). For one project only, create the same link under that project's `.agents/skills` instead. Older installations may use a host-configured skill directory; follow that host's instructions. Restart/refresh Codex if discovery has not updated. Do not install the same skill twice.

Alternatively ask your installed `$skill-installer`: “Install `skills/youtube-growth-production` from `https://github.com/deepseabot2010/Agent_Skillz`.” Use that installer's update/removal workflow for copied installations. Other agents may read SKILL.md and its relative resources manually; automatic discovery and agents/openai.yaml are host-specific and are only documented/tested here for Codex. No universal installer is claimed.

## Use

```text
Use $youtube-growth-production to audit my cooking channel from these links and prioritize three improvements. Do not change the account.
Use $youtube-growth-production to brief a bicycle-repair tutorial with title, hook, thumbnail and one CTA. Do not publish.
Use $youtube-growth-production to interpret this Studio export by format, traffic source and video age, and propose one experiment.
```

Provide your channel/brand context when relevant. Copy [the synthetic example config](skills/youtube-growth-production/assets/channel-context.example.json) to a private working directory; no credentials belong in it. Helpers run from the skill directory:

```sh
python3 scripts/new_run.py --out /path/to/new-private-run
python3 scripts/analyze_metrics.py /path/to/filled-observations.json --out /path/to/new-analysis.json
```

Use new paths: helpers refuse overwrite. Templates are blank working records, not sample analytics. See [metrics guidance](skills/youtube-growth-production/references/analytics-experiments.md). Outputs retain provenance and may contain local paths; keep them out of public commits.

## Update and uninstall

For the symlink installation, run `git pull --ff-only` in your clone, review changes and run `python3 scripts/validate_library.py` and `python3 -m unittest discover -s tests -v`. A pull conflict is a reason to inspect local changes, not force-reset. To pin a version, inspect a release/commit and check it out in your clone. No automatic background updater is installed.

To uninstall the symlink, first confirm `test -L "$HOME/.agents/skills/youtube-growth-production"`, then run `unlink "$HOME/.agents/skills/youtube-growth-production"`. Remove a project link at its actual path if that was your choice. Your clone and private run outputs remain available. Do not recursively delete a directory you have not identified.

## Limits and maintenance

No guaranteed growth, rankings, statistically meaningful winner from sparse data, or autonomous publishing. Current YouTube policy/specs and account eligibility must be verified when used. Analysis helpers validate normalized input; they do not independently prove source authenticity, scope or attribution. Review coverage must name missing visual/audio modalities. Live releases, private-content republication, communications and paid actions need applicable explicit authority.

Only the owner maintains upstream. GitHub access settings enforce write access; CODEOWNERS and [CONTRIBUTING.md](CONTRIBUTING.md) document policy, not permissions. Public readers can clone/copy and may fork; a public license permits reuse but gives no upstream push/merge/admin rights. See [maintenance guidance](docs/MAINTAINING.md), [security policy](SECURITY.md) and [changelog](CHANGELOG.md).
