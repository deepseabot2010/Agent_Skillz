# Browse Skills

Choose a category, or search the [catalog](../catalog.json) with the CLI. Each skill is installed independently; category pages are navigation, not duplicate packages.

| Category | Skills | Purpose |
| --- | ---: | --- |
| [Video Production](video-production/README.md) | 5 | Create, animate, review, composite and hand off video. |
| [Audio Production](audio-production/README.md) | 3 | Create music, choose voices and develop sonic identity. |
| [Recording](recording/README.md) | 1 | Prepare capture routes and preserve recorded takes. |
| [Brand & Content](brand-content/README.md) | 1 | Maintain truthful messaging and supplied identity. |
| [Channel Growth](channel-growth/README.md) | 1 | Plan, package and learn from channel performance. |
| [SEO & Search Visibility](seo/README.md) | 9 | Audit, fix and measure how sites are found in search engines and AI assistants. |
| [Software Engineering](software-engineering/README.md) | 1 | Rewrite and modernize implementations or artifacts with measured compatibility and fidelity. |

```sh
python3 scripts/manage_skills.py list --search captions
python3 scripts/manage_skills.py list --category audio-production
```

Canonical packages stay in skills/<skill-id>/ for stable installations across hosts. Categories and tags are defined in catalog.json; adding a new category does not require moving existing skill folders. Do not add empty categories or duplicate skill copies.
