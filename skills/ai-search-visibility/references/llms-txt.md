# llms.txt

## What it is
A proposal (published 2024-09 by Jeremy Howard; site https://llmstxt.org/, read 2026-12-01) for a Markdown file at `/llms.txt` with an H1 name, optional blockquote summary, and H2 sections of annotated links, ideally to clean Markdown versions of pages. The proposal calls itself informal and open to community input; it is not a standard (IETF/W3C) and no major search engine is documented to require it.

## Limits and evidence
- Google's AI-features guidance for Search says no new machine-readable files, AI text files or special markup are needed for those features (https://developers.google.com/search/docs/appearance/ai-features, read 2026-12-01). Do not tell owners it affects Google AI Overviews/AI Mode.
- Other vendors' use is not established by this skill's sources. Treat any claimed benefit as unverified unless the vendor documents it. Webflow's own announcement and blog describe adoption as not yet wide and effects on AI-driven search as unclear (per search results read 2026-12-01; pages could not be fetched fully, recheck).
- Content must match visible pages; do not use it to present different claims to bots (cloaking-like risk) or to list private URLs.

## When to create one
Only if the owner wants it for developer docs or knowledge-base style sites, where a curated map of canonical docs helps tools and agents. Low cost, low expected impact elsewhere.

## Format checklist
- UTF-8 Markdown; H1 with site/project name; short factual summary; sections with a list item with the link title, its absolute URL, then a one-line description.
- Links point to canonical, publicly accessible, current pages (or Markdown renditions).
- Maintain with the content; remove dead links; no marketing claims not on the pages.

## How platforms serve it
- Webflow: upload under Site settings > SEO (UTF-8, size limit per Webflow docs; verify) and it is served at `/llms.txt` (https://help.webflow.com/hc/en-us/articles/43240104183315, found via search 2026-12-01, page not fetched; recheck).
- Shopify generates `/llms.txt` (and `/agents.md`, `/llms-full.txt`) automatically and lets a theme override them with `agents.md.liquid` or `llms.txt.liquid` templates (see [platform-notes.md](platform-notes.md)); check the generated default first, because it may describe the site wrongly (for example, offering shopping on a store that is closed).
- WordPress, Wix, Squarespace: root-file handling differs; Squarespace typically restricts arbitrary root files (verify; community threads exist), WordPress can serve a physical file or a plugin route, custom/headless sites place a static file at the web root. Confirm per platform before promising it can be done, and note redirects or app proxies as workarounds only with authorization.
- Some platforms or CDNs may override or generate AI-related files/rules (managed robots rules, bot toggles); check the served URL, not the editor.
