# Recording

Prepare capture routes and preserve recorded takes.

[All categories](../README.md) · [Setup guide](../../README.md#for-people-setup-from-start-to-finish)

| Skill | What it does |
| --- | --- |
| [Recording Setup & Media Ingest](../../skills/recording-setup-media-ingest/SKILL.md) | Set up microphones and cameras, troubleshoot capture routes, check test recordings and ingest takes with verified copies. Use for recording preparation and media organization, not synthetic voice generation. |

List this category:

```sh
python3 scripts/manage_skills.py list --category recording
```

Install only this category (preview first; replace the platform as needed):

```sh
python3 scripts/manage_skills.py install --platform claude-code --category recording --dry-run
```

Commands run from the repository root. Remove --dry-run to copy the current selection after review. New skills added later are not silently installed into existing copies.
