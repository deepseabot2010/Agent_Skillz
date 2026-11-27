# Platforms and portability

Integration paths checked against primary documentation on 2026-11-26. Recheck host documentation if discovery changes. The common [Agent Skills format](https://agentskills.io/specification) is a folder with SKILL.md metadata/instructions and optional resources. Tools, secrets, authentication and model access belong to the host. Setup does not grant new permissions or buy a subscription.

| Host | User discovery root | Project discovery root | Explicit invocation |
| --- | --- | --- | --- |
| Claude Code | `~/.claude/skills` | `<project>/.claude/skills` | `/youtube-growth-production` |
| Codex | `~/.agents/skills` | `<project>/.agents/skills` | `$youtube-growth-production` |
| Grok Build | `~/.grok/skills` | `<project>/.grok/skills` | `/youtube-growth-production` |
| Grok Bot | Host-managed saved skills | Host/account-specific | Ask for the saved skill by name |
| Other agents | Host-specific | Host-specific | Name the skill and load its files explicitly |

The setup script uses Python's home-directory lookup, copies complete selected folders and does not edit host settings, tool permissions, hooks, routines or accounts. An explicit `--dest` supports an administrator-approved custom discovery root. Use `--dry-run` first. Native discovery paths containing symlinks are refused to prevent user/project installs from being redirected; inspect and choose an explicit `--dest` only when that alternate root is intended. Do not install the same skill into several overlapping discovery paths.

## Claude Code

[Official skills guide](https://code.claude.com/docs/en/skills). Run the README install command with `--platform claude-code`. For a manual install, copy the complete skill folder under one discovery root and retain the repository LICENSE/THIRD_PARTY_NOTICES.md with the copy. Restart/refresh if needed; confirm the command appears and run the draft-only smoke test. Local personal folders do not automatically configure cloud sessions; follow the host's account/project instructions for those sessions. Respect workspace trust and managed policies.

## Codex

[Official skills guide](https://learn.chatgpt.com/docs/build-skills). Use `--platform codex`, or manually copy the complete folder to a listed root with license notices. The Markdown body/resources are the skill; agents/openai.yaml is supplemental UI metadata. Normal implicit discovery remains enabled. Host-configured legacy directories may differ; select an actual supported destination rather than installing duplicate copies.

## Grok Build

[Official skills guide](https://docs.x.ai/build/features/skills-plugins-marketplaces). Use `--platform grok-build`, refresh the CLI, verify discovery and run a draft-only request. This is the terminal product's documented filesystem integration; do not assume every Grok product uses the same local folders.

## Grok Bot

[Official skills/routines guide](https://docs.x.ai/grok-bot/skills-routines-and-automations). This host describes saving task procedures as skills and enabling private skills for a Bot. It does not establish that this repository is an automatically installable packaged app.

1. Give the Bot this repository URL and the README agent-setup prompt. With file/terminal access, have it clone/review the repository on its own computer; otherwise provide the complete selected skill folder through the supported file interface.
2. Have it read SKILL.md, keep relevant reference/template/script paths available, and perform one draft-only request with your supplied context. Do not run paid media or change a channel.
3. Ask it to save the reviewed procedure as a private skill named **YouTube Growth & Production**, retaining resource locations, version and authorization boundaries. Confirm those resources remain accessible in a later session; an instruction-only saved summary is not proof the scripts were preserved.
4. If needed, use Connect apps → connected count → Private skills to enable it for the intended Bot, then ask for it by name. Follow actual account controls; stop at missing access rather than inventing a successful import. Do not publish the skill to a team or create a routine unless requested.

## Any other agent or API runtime

Export using `--platform portable --dest <chosen-root>`, or download the complete folder and license notices. If the host supports Agent Skills, register that folder using its documented mechanism. Otherwise explicitly load SKILL.md as task guidance, resolve references relative to that folder and read only relevant resources. A custom runtime can index catalog descriptions, select a skill for the user task, and load its instructions/resources on demand. Do not implement arbitrary command execution merely because a Markdown file names a script. Host policy and the user's instruction remain authoritative.

A chat-only model can use instructions and supplied evidence; helpers require a Python execution tool, current research needs browsing, audiovisual checks need the corresponding modalities, and live writes need authorized service access. Ask for missing evidence or disclose unavailable coverage. No $/slash-command syntax is required for manual use.

## What was actually tested

Automated tests exercise selection, copying, resource/notice preservation, user/project path resolution, collision refusal, modified-install refusal, backup-based update/removal and multiple independent skills. Draft skill behavior was exercised with synthetic channel, brand, audio, recording and production requests. Technical helpers were exercised with synthetic local artifacts; the matting adapter also processed a synthetic picture pattern using a separately installed model. Neither test establishes human edge quality, subjective listening or provider account integration. These are local filesystem/behavior tests, not authenticated Claude Code, Grok Build, Grok Bot or every-platform end-to-end tests. Verify actual discovery in your host after setup; report it separately from a copied folder or documented compatibility path.
