# Agent Skillz

An owner-maintained library of reusable AI agent skills by [deepseabot2010](https://github.com/deepseabot2010). Skills use portable Markdown instructions and supporting files, with no fixed channel, company, audience, character, voice, production provider or agent vendor. Read, adapt and share under [MIT](LICENSE).

The library supports many independently installable skills under `skills/<skill-id>/`. The catalog currently starts with:

| Skill | Use it for | Requirements |
| --- | --- | --- |
| [YouTube Growth & Production](skills/youtube-growth-production/SKILL.md) | Channel strategy, audience research, truthful titles/hooks/thumbnails, production/accessibility review, release preparation and scoped analytics | Markdown-capable agent; web access for current research; optional Python helpers |

[Machine-readable catalog](catalog.json) · [Platform setup details](docs/PLATFORMS.md) · [AI agent setup guide](docs/AGENT_SETUP.md) · [Add a skill](docs/ADDING_SKILLS.md)

## For people: setup from start to finish

1. Install Git and Python 3.10+ if you want the setup script/helpers. The Python code uses only the standard library. Your agent platform must already be installed and authenticated; this library does not create accounts or supply model access. Alternatively download/extract the source ZIP from [Releases](https://github.com/deepseabot2010/Agent_Skillz/releases) and manually copy the selected complete skill folder as described in the platform guide.
2. Clone into a new directory, inspect the instructions and scripts, and run the checks below. Windows users can substitute `py -3` for `python3` when that is their Python launcher.

```sh
git clone https://github.com/deepseabot2010/Agent_Skillz.git
cd Agent_Skillz
python3 scripts/validate_library.py
python3 -m unittest discover -s tests -v
python3 scripts/manage_skills.py list
```

3. Choose your host and install only the skills you want. Commands run from the repository root. Each command copies the whole selected skill, its resources and license notices; it refuses an existing installation.

| Host | Install one skill for your user account | Load/use |
| --- | --- | --- |
| Claude Code | `python3 scripts/manage_skills.py install --platform claude-code --skill youtube-growth-production` | `/youtube-growth-production`, or ask for the task naturally |
| Codex | `python3 scripts/manage_skills.py install --platform codex --skill youtube-growth-production` | `$youtube-growth-production`, or ask for the task naturally |
| Grok Build CLI | `python3 scripts/manage_skills.py install --platform grok-build --skill youtube-growth-production` | `/youtube-growth-production`, or ask for the task naturally |
| Grok Bot | Follow the [Grok Bot instructions](docs/PLATFORMS.md#grok-bot) with the complete skill folder | Ask the Bot to use the saved skill by name |
| Other AI agents or custom runtimes | `python3 scripts/manage_skills.py install --platform portable --dest ./exports --skill youtube-growth-production` | Register the exported folder with the host, or explicitly load SKILL.md and relevant relative resources |

Use `--dry-run` to preview paths without writing. For one project, add `--scope project --project-dir /path/to/project` to a native-host command. Repeat `--skill <id>` for several skills, or explicitly use `--all` for every skill currently in the catalog. Nothing is installed by merely cloning. Host paths, manual setup and compatibility limits are in [PLATFORMS.md](docs/PLATFORMS.md).

4. Refresh/restart the host if needed, confirm that the selected skill appears, and run a draft-only smoke test:

```text
Use YouTube Growth & Production to plan a four-minute tutorial for my channel.
Give title, opening, thumbnail and one CTA option, plus an accessibility checklist.
Use the channel context I provide; identify missing evidence. Do not publish or spend money.
```

Provide your actual channel, audience, goals, approved assets, capacity and available analytics when relevant. Copy [channel-context.example.json](skills/youtube-growth-production/assets/channel-context.example.json) into your private work folder and replace the synthetic example values; there is no preset brand. No credentials belong in it. The skill remains useful for drafts without account access, Python or media tools; disclose any research/review limitations.

5. If using the optional helpers, run these from the installed skill folder, using fresh private output paths:

```sh
python3 scripts/new_run.py --out /path/to/new-private-run
python3 scripts/analyze_metrics.py /path/to/filled-observations.json --out /path/to/new-analysis.json
```

Templates are blank working records, not analytics. See [metrics guidance](skills/youtube-growth-production/references/analytics-experiments.md). Outputs retain provenance and may contain local paths; keep them outside this public library.

## For AI agents: authorized setup

Read [AGENTS.md](AGENTS.md) and follow [docs/AGENT_SETUP.md](docs/AGENT_SETUP.md). A person can give any capable agent this request:

```text
Set up selected skills from https://github.com/deepseabot2010/Agent_Skillz for my agent platform.
Read README.md, AGENTS.md and docs/AGENT_SETUP.md first. Inspect the catalog and scripts.
Determine the host, skill selection and user/project scope from my request or ask if missing.
Preview the destination, install the selected skills, verify resources and a draft-only smoke test,
and report the version, installed paths, actual coverage, update and removal commands.
Preserve existing installs and private data. Do not buy services, change permissions,
create routines, publish content or contact anyone as part of setup.
```

An agent needs file/terminal access for scripted setup. A chat-only host can use uploaded/readable instructions, but cannot truthfully claim to have installed files or run helpers. No special Codex installer is required.

## Update and remove

Run `git pull --ff-only` in your clone, review changes, then validate/test again. For a copy created by the setup script, use the same platform, selection and scope with `update` instead of `install`:

```sh
python3 scripts/manage_skills.py update --platform claude-code --skill youtube-growth-production
python3 scripts/manage_skills.py uninstall --platform claude-code --skill youtube-growth-production
```

Change the host flag to match your install. Portable exports must repeat their actual `--dest`; project installs must repeat their project scope/path. Updates and removal accept only unchanged managed copies. Local edits, extra files, unmanaged directories and symlinks are preserved and cause a refusal. Updates/removal move the previous copy to the reported backup folder outside the discovery root; inspect it before manual cleanup. A failed multi-skill operation reports an error; inspect receipts/destinations before retrying. Future catalog additions are not installed by an update unless selected.

Earlier symlink/manual installs are unmanaged: inspect the destination, preserve custom edits, then unlink only a confirmed symlink or move the old folder out of discovery before installing a managed copy. Removing a link leaves its source clone intact. No force-reset or background updater is installed. To pin a release, inspect and check out its tag before setup. Do not alter an older release tag to update it.

## Compatibility, permissions and maintenance

The common skill format is vendor-neutral; native discovery, slash commands, UI metadata, execution and tools are host-specific. `agents/openai.yaml` is optional Codex UI metadata; other agents can ignore it. [PLATFORMS.md](docs/PLATFORMS.md) separates source-verified integration paths from actual tests. The setup script copies files; it does not grant missing capabilities or bypass account/admin controls. No universal execution or outcome guarantee is implied.

Only the owner maintains upstream. Zero collaborators and disabled PRs/issues/discussions/wiki/projects/commit comments were verified at initial publication; [CONTRIBUTING.md](CONTRIBUTING.md) and CODEOWNERS describe policy, while GitHub settings enforce permissions. Public readers can clone/copy/fork without upstream write, merge or admin rights. Existing owner-authorized apps may act on the owner's behalf.

No promised growth, rankings or statistical winner from sparse data. YouTube rules and account eligibility must be refreshed when used. Live releases, republication of private content, communications and paid actions require applicable explicit authority. This library creates no autonomous publisher or routine. See [security policy](SECURITY.md), [maintenance](docs/MAINTAINING.md), [adding skills](docs/ADDING_SKILLS.md), [third-party notices](THIRD_PARTY_NOTICES.md) and [changelog](CHANGELOG.md).
