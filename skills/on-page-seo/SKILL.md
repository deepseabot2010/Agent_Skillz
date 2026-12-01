---
name: on-page-seo
description: Audit and draft page-level SEO on any CMS or custom site - titles, meta descriptions (including platform auto-generated descriptions and PII leakage), headings, content quality and duplication, image alt text, Open Graph/Twitter cards, URL slugs, E-E-A-T signals. Use for single-page checks, quick SEO checks, and proposed-copy tables.
---

# On-Page SEO

Improve what a single page says about itself to people and crawlers, without promising rankings. Search engines rewrite titles and snippets freely; treat lengths as display heuristics, not rules.

## Inputs
- Page URL, rendered HTML, or source file; target audience and primary topic/intent (informational, commercial, transactional, navigational). Ask for the target query only if it changes the advice.
- Platform/CMS (see [platform-notes.md](references/platform-notes.md)) and whether the user can edit or only advise.
- Sibling pages when judging uniqueness (a sitemap or URL list is enough).

## Modes
1. **Quick check** (default for "check this page"): run [quick-check.md](references/quick-check.md); report pass/warn/fail with the 3 highest-impact fixes. No score theatre; if a number is requested, state the rubric.
2. **Full page review**: quick check plus [checklist.md](references/checklist.md) (titles, descriptions, headings, content, links, images, slug, E-E-A-T).
3. **Draft copy**: produce proposals in the table from [drafting-table.md](references/drafting-table.md).

## Decision rules
- Read the rendered `<head>` and body, not just the CMS field. Compare what the editor shows with what is served.
- Title and H1 describe the page truthfully and differ from sibling pages; the title may lead with the topic, brand last. Do not stuff keywords or repeat boilerplate.
- Meta descriptions are unique, accurate summaries. Google may ignore them and build snippets from page text; there is no stated length limit. Details, auto-generation and privacy risks: [meta-descriptions.md](references/meta-descriptions.md).
- One clear H1 matching the visible main title; headings outline the content, skipping levels is a usability issue not a penalty.
- Content must serve the intent: original, complete, accurate, and not near-duplicate of other pages. Thin or duplicate pages: consolidate, canonicalize, improve, or noindex - recommend, do not apply.
- Alt text describes the image's role on the page; decorative images get empty alt. Social cards and share images: [social-and-images.md](references/social-and-images.md).
- E-E-A-T is not a single ranking factor; show real authorship, sources, dates, contact/about details and first-hand experience where the topic needs it. Never invent credentials, reviews or statistics.
- Structured data belongs to the companion topic of JSON-LD; mention only whether it exists and matches visible content.

## Workflow
1. Fetch/read the page (rendered view if JS builds content; note if only raw HTML was seen).
2. Run the chosen mode; record evidence (exact current strings, counts).
3. Mark every proposed string **sourced** (taken from page content/user-provided facts) or **suggested** (drafted by you). Do not invent facts, prices, awards, locations or claims.
4. Output findings ordered by impact and effort, plus the drafting table when copy is proposed.
5. State what you could not verify (rendering, competitor SERPs, analytics).

## Outputs
Findings list with evidence; drafting table (page | current | proposed | chars | sourced/suggested); optional implementation notes per platform.

## Authorization boundaries
Read-only by default. Do not edit pages, CMS fields, themes, redirects, robots rules or settings, sign in, or publish unless the user explicitly authorizes that action and scope. Keep PII out of titles, descriptions, alt text and share images; flag any found. Ranking and traffic outcomes are not guaranteed; do not claim measured results without data.
