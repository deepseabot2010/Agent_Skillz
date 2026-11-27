# Audio Production

Create music, choose voices and develop sonic identity.

[All categories](../README.md) · [Setup guide](../../README.md#for-people-setup-from-start-to-finish)

| Skill | What it does |
| --- | --- |
| [Brand Music & Sonic Identity](../../skills/brand-music-sonic-identity/SKILL.md) | Develop original brand intros, outros, background beds and audio signatures from supplied brand context. Use for sonic identity briefs and production recipes, not fixed brand music or album archives. |
| [Suno Music Production](../../skills/suno-music-production/SKILL.md) | Create and revise original music in Suno, prepare lyrics and style prompts, manage versions and verify exports. Use for authorized Suno workflows, not automatic publication or guaranteed musical results. |
| [Voice Casting & Auditions](../../skills/voice-casting-auditions/SKILL.md) | Analyze reference vocal delivery, select suitable voices and prepare reviewed auditions with speaker-specific consent and usage scope. Use for speaking voices, not music imitation or visual-only styling. |

List this category:

```sh
python3 scripts/manage_skills.py list --category audio-production
```

Install only this category (preview first; replace the platform as needed):

```sh
python3 scripts/manage_skills.py install --platform claude-code --category audio-production --dry-run
```

Commands run from the repository root. Remove --dry-run to copy the current selection after review. New skills added later are not silently installed into existing copies.
