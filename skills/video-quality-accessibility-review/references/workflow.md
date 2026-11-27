# Review and repair workflow

## Evidence
Record duration, dimensions/aspect, frame rate/timestamps, audio streams/language, actual caption file, expected output specification and current file hash. Use `python3 scripts/inspect_media.py <file> --out <new-report.json> --decode` from this skill folder; FFmpeg/ffprobe must already be installed or passed via --ffmpeg/--ffprobe. Default timeout is bounded; increase intentionally for longer exports. No automatic installation or cloud upload occurs.

Review each scene and transition with sufficient temporal coverage. Sample denser intervals around fast movement, redactions, edit seams and text changes. Inspect captions against the actual final speech for wording, timing, dwell, line breaks and missing glyphs. Distinguish embedded/sidecar caption availability from accuracy. Include spoken descriptions or other suitable alternatives for essential purely visual information; do not fabricate narration for music-only media.

For audio, listen to representative dialogue/music/cue intervals and every suspected problem when possible. Measure clipping/peaks/loudness against the requested delivery target, not an invented universal number. Check sync and channels with actual audiovisual evidence. Label unsupported modalities unassessed; a successful technical report never overrides that gap.

## Repairs
Group defects by impact: blocking broken export/privacy/caption errors, material comprehension issues, then cosmetic preferences. Save a new revision. Re-review adjacent transitions, captions and audio affected by any trim/re-time. Bind old and new receipts to their own hashes. Never hide a technical failure by changing the intended soundtrack or calling the deliverable silent. Preserve useful original timing/approved art unless changes are requested.

Technical references checked 2026-11-26: [ffprobe](https://ffmpeg.org/ffprobe.html), [FFmpeg](https://ffmpeg.org/ffmpeg.html). Check installed tool capabilities and current destination specs. This skill supplies review logic, not a certification or universal platform acceptance guarantee.
