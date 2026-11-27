# Video Production

Create, animate, review, composite and hand off video.

[All categories](../README.md) · [Setup guide](../../README.md#for-people-setup-from-start-to-finish)

| Skill | What it does |
| --- | --- |
| [Character Animation & Performance](../../skills/character-animation-performance/SKILL.md) | Animate a supplied character with purposeful gestures, gaze, expressions and visual beats while preserving identity. Use for character performances and motion review, not automatic rig creation. |
| [Reference-to-Video Production](../../skills/reference-to-video-production/SKILL.md) | Analyze reference videos and create original productions with comparable design language, pacing, typography, transitions and sound treatment. Use for reference-led briefs, edits and renders. |
| [Video Background Removal](../../skills/video-background-removal/SKILL.md) | Remove or replace backgrounds in recorded human video using a local matting workflow, preserving sources and reviewing moving edges. Use for interview cleanup and compositing, not face generation. |
| [Video Quality & Accessibility Review](../../skills/video-quality-accessibility-review/SKILL.md) | Review exported videos for technical defects, visual and audio quality, captions and accessibility. Use for timestamped findings, bounded repairs and final delivery checks. |
| [Video Release & Delivery Kits](../../skills/video-release-delivery-kits/SKILL.md) | Prepare versioned video handoff packages with media, captions, cover artwork, metadata, rights checks and release receipts. Use for delivery readiness and authorized release preparation, not implicit publishing. |

List this category:

```sh
python3 scripts/manage_skills.py list --category video-production
```

Install only this category (preview first; replace the platform as needed):

```sh
python3 scripts/manage_skills.py install --platform claude-code --category video-production --dry-run
```

Commands run from the repository root. Remove --dry-run to copy the current selection after review. New skills added later are not silently installed into existing copies.
