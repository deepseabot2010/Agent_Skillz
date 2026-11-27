# Brand & Content

Maintain truthful messaging and supplied identity.

[All categories](../README.md) · [Setup guide](../../README.md#for-people-setup-from-start-to-finish)

| Skill | What it does |
| --- | --- |
| [Brand Content & Claims](../../skills/brand-content-claims/SKILL.md) | Write and design content from a supplied brand identity and evidence-backed capabilities. Use for brand messaging, scripts, visual rules and current-versus-planned feature claims. |

List this category:

```sh
python3 scripts/manage_skills.py list --category brand-content
```

Install only this category (preview first; replace the platform as needed):

```sh
python3 scripts/manage_skills.py install --platform claude-code --category brand-content --dry-run
```

Commands run from the repository root. Remove --dry-run to copy the current selection after review. New skills added later are not silently installed into existing copies.
