---
name: youtube-growth-production
description: Research, plan, package, audit, and improve YouTube channels and videos using current sources, brand context, and scoped analytics. Use for channel strategy, titles, hooks, thumbnails, production review, publishing preparation, and experiments.
---

# YouTube Growth & Production

Optimize for useful viewing, trust, returning viewers, and the user's stated outcome. Views alone do not establish conversion or causation. No promised views, rankings, or subscribers.

## Start with the assignment

Identify the mode: research, channel audit, video brief, production/packaging, authorized channel change, or performance review. Scale the work to the request. Use the user's brand/channel context; [channel-context.md](references/channel-context.md) explains what to capture. Ask only for missing information that affects the work. Do not invent identity, feature access, analytics, preferences, production capacity, or rights.

These instructions apply to any channel or brand and any capable agent host. The human title is **YouTube Growth & Production**; invocation syntax and discovery belong to the host. Optional agents/openai.yaml is UI metadata, not a runtime dependency.

Discover available capabilities. Browsing current primary sources supports research; private analytics need an authorized export or read-only account access. The skill works without a YouTube connector, paid service, or other production skill. If access is missing, finish useful preparation and state the limitation. For substantial work, run `python3 scripts/new_run.py --out <new-run-directory>` from this skill folder. Store filled templates and raw evidence outside this public library.

Read only the relevant reference:
- [strategy-research.md](references/strategy-research.md): audience/competitor research, strategy, content plans, titles/hooks and CTA.
- [analytics-experiments.md](references/analytics-experiments.md): metrics, provenance, comparison and experiments; helper input guidance.
- [production-publishing.md](references/production-publishing.md): production, accessibility, release checks and write recovery.
- [platform-sources.md](references/platform-sources.md): dated primary-source baseline and refresh triggers. Refresh volatile rules/specs/definitions before relying on them; verify availability on the actual account/device.

## Evidence and decisions

Separate observed fact, user instruction, inference, proposed experiment and measured result. Record URL/file, access time, publication/effective dates when known, scope and coverage in the source ledger. Verify product claims against current releases and actual behavior; a website proves its wording, not independent validity. Domain claims need appropriate primary sources.

Do not call a creator a current leader or a format a growing trend without a defined sample and time series. Public views do not reveal private retention, conversions, budget or causation. Suggestions/questions are demand proxies, not search-volume estimates. Avoid universal posting hours, durations, CTR or retention targets.

Keep title, thumbnail, opening, payoff and destination aligned. Prefer one clear primary CTA with a useful next step. Preserve approved assets and masters unless changes are in scope. Report actual visual/audio coverage: a transcript is not listening, and sampled frames are not continuous viewing. Use available production tools optionally and document modality gaps.

## Authorization and verification

Research, drafts, local preparation and read-only audits can proceed within the request. Live publishing/scheduling or republishing private content needs explicit user instruction for that release; prior permission for a different release is not standing authority. Comments, community posts and outreach remain drafts until sending is authorized. Paid generation, ads, subscriptions, new paid calls, identity verification and expanded access need applicable authorization; selecting a provider in config does not grant a budget.

Before an authorized write, bind account/video, action, asset hash/version, metadata, visibility, destination and user instruction. Read back saved state. Accepted upload, processing, checks complete, scheduled and published are distinct. On failed/ambiguous writes, record failed/unknown and reconcile the existing object before retrying; avoid duplicate uploads or blind paid/public retries. Never log secrets or expose private footage/records without separately scoped authorization and review.

## Deliver and learn

Deliver results, sources, actual validation/coverage, limitations and prioritized next actions. Distinguish completed work, recommendations and user decisions. Use the ten templates in `assets/templates/` as working records, not mandatory busywork for every edit. Save to the user's chosen destination, preserve sharing and verify readback when using connected storage.

Append dated preferences and outcomes to the learning log, distinguishing durable approved preferences, temporary trials, hypotheses and measured results. Link superseded decisions and recheck conditions; do not rewrite preferences from sparse fluctuations. This skill installs no scheduler or autonomous publisher.
