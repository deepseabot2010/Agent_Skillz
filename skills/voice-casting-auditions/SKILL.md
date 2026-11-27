---
name: voice-casting-auditions
description: Analyze reference vocal delivery, select suitable voices and prepare reviewed auditions with speaker-specific consent and usage scope. Use for speaking voices, not music imitation or visual-only styling.
---

# Voice Casting & Auditions

Identify whether the user wants vocal style, an existing approved voice or a specific person's identity. Read [workflow.md](references/workflow.md); use [voice-brief.json](assets/voice-brief.json) and [sample-plan.json](assets/sample-plan.json). There are no registered private voices, speaker defaults or provider credentials in this skill.

Collect permitted reference material and identify the intended speaker from actual media. Record source identity/hash, reviewed intervals, overlaps/noise and modality limits. Silence detection is not diarization or identity verification. Style similarity can use licensed library voices; describe them as similar, not clones.

Before uploading reference audio or creating an identity clone, establish actual speaker-specific permission/rights, usage scope and provider requirements. A public link or broad request to match a sound does not establish consent. Preserve/reuse applicable recorded consent without repeatedly asking; missing consent limits preparation to safe style-only work. Never bypass provider verification or protected-voice results.

Use an available authorized provider/browser with a bounded sample/audition budget. Reuse the exact approved voice ID/version when appropriate rather than creating duplicate clones. Log requests/results and reconcile ambiguous writes before retrying. Audition the same short neutral text for comparison, listen when supported, and distinguish acoustic similarity, delivery and intelligibility from identity. Return playable audio and source/permission/settings receipts, or a concrete casting brief if synthesis/access is unavailable. No paid call, publication or voice sharing is authorized by installation.
