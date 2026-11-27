---
name: video-quality-accessibility-review
description: Review exported videos for technical defects, visual and audio quality, captions and accessibility. Use for timestamped findings, bounded repairs and final delivery checks.
---

# Video Quality & Accessibility Review

Start with the actual export, requested delivery spec, captions and source-preservation constraints. Use [workflow.md](references/workflow.md) for review/repair decisions and [review.json](assets/review.json) for evidence. The optional `scripts/inspect_media.py` records file hashes, stream metadata and a bounded full decode using user-installed FFmpeg/ffprobe; it does not watch/listen or judge creative quality.

Review framing, first frame/opening, pacing, transitions, promise/payoff, readable graphics, captions, meaningful sound and ending with the modalities actually available. Record exact intervals and limitations. Full decoding is not full viewing; waveforms, loudness or ASR are not listening. Never mark an unavailable modality passed. Distinguish confirmed defects, heuristic warnings and user preferences.

Tie findings to the export SHA-256, severity, time range, evidence and a practical fix. Repair requested defects in a new revision; preserve sources and approved masters. Do not reinterpret one preference as a universal brand rule. Recheck impacted intervals and technical checks after edits; invalidate evidence for changed media. Stop when acceptance criteria are met or the bounded repair budget is exhausted and report unresolved items.

Deliver the verified file, captions and concise findings/coverage. Local preparation does not authorize uploads, private-data sharing, paid review or publication. Use another delivery/publishing tool only if available and authorized. The skill works as a review procedure without any other skill; media tools and model modalities determine executable coverage.
