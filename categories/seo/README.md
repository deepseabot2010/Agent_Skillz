# SEO & Search Visibility

Audit, fix and measure how sites are found in search engines and AI assistants.

[All categories](../README.md) · [Setup guide](../../README.md#for-people-setup-from-start-to-finish)

| Skill | What it does |
| --- | --- |
| [AI Search Visibility (AEO/GEO)](../../skills/ai-search-visibility/SKILL.md) | Improve and honestly measure how a site and brand appear in AI search and assistants (AEO/GEO) - AI crawler robots.txt decisions (GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot, Claude-User, PerplexityBot, Google-Extended, Applebot-Extended, CCBot, Bingbot), llms.txt, answerable page structure, entity consistency, and measurement without fabricated AI answers. |
| [E-commerce SEO](../../skills/ecommerce-seo/SKILL.md) | Platform-neutral SEO for online stores. Use for product and category or collection pages, variants, faceted or filtered navigation, canonicals, noindex and parameter handling, pagination, out-of-stock, discontinued and seasonal products (keep, redirect, 404 or 410), product structured data and merchant listings, product feeds, genuine reviews, image SEO, catalog internal linking, site search pages, temporarily closed stores, and platform-generated duplicate URLs, with notes for common store platforms. |
| [Internal Linking & Link Hygiene](../../skills/site-links/SKILL.md) | Audit and plan internal linking and link hygiene for any website. Use for site architecture, hubs and clusters, orphan pages, anchor text, crawl depth, navigation and breadcrumbs, link equity, finding broken internal or external links, redirect chains and redirect mapping, fixing links at the source, link-rot monitoring, and ethical external link or citation opportunity research. Read-only analysis; no outreach. |
| [Keyword & Content Strategy](../../skills/keyword-content-strategy/SKILL.md) | Plan organic content from keyword and topic research. Use for keyword research with or without paid tools, clustering keywords into topics mapped to pages, search intent, content gaps, peer/competitor content analysis, content roadmaps, content briefs, localization or translation planning, and refresh, merge or prune decisions. Research and planning only; never invents volumes or rankings. |
| [On-Page SEO](../../skills/on-page-seo/SKILL.md) | Audit and draft page-level SEO on any CMS or custom site - titles, meta descriptions (including platform auto-generated descriptions and PII leakage), headings, content quality and duplication, image alt text, Open Graph/Twitter cards, URL slugs, E-E-A-T signals. Use for single-page checks, quick SEO checks, and proposed-copy tables. |
| [SEO & AEO Audit](../../skills/seo-audit/SKILL.md) | Run an evidence-based, read-only SEO and answer-engine (AEO) audit of a website or codebase. Use for site health checks, "why is organic traffic down", pre-launch or post-migration reviews, scorecards, severity-ranked findings tables, prioritized fix plans with effort and owner, and re-verification after fixes. |
| [Search Measurement](../../skills/search-measurement/SKILL.md) | Set up and read search measurement, covering Search Console and Bing Webmaster verification (DNS vs HTML tag), sitemap submission, URL inspection, analytics (GA4 or privacy-friendly), consent and Consent Mode, conversion and event definitions for search-driven goals, reporting cadence and change attribution. Use for "set up tracking", "is organic working", traffic-drop or reporting questions. Read-only by default. |
| [Structured Data (Schema.org)](../../skills/structured-data/SKILL.md) | Plan, generate, audit and validate schema.org JSON-LD for any website - Organization/LocalBusiness/NGO, WebSite, BreadcrumbList, Article, Event, Product/Offer/AggregateRating, Person, VideoObject, FAQPage/HowTo status. Use for adding or fixing structured data, rich-result eligibility, validation errors, duplicate or conflicting theme/app markup, and per-platform injection. |
| [Technical SEO](../../skills/technical-seo/SKILL.md) | Diagnose and plan fixes for crawlability, indexability and rendering, including robots.txt, meta robots and X-Robots-Tag, sitemaps, canonicals, redirects, status codes and soft 404s, duplicate and parameter URLs, pagination, hreflang, HTTPS, JavaScript rendering, Core Web Vitals and page speed, and site migrations. Use for "pages not indexed", crawl or speed problems, and URL-change planning. |

List this category:

```sh
python3 scripts/manage_skills.py list --category seo
```

Install only this category (preview first; replace the platform as needed):

```sh
python3 scripts/manage_skills.py install --platform claude-code --category seo --dry-run
```

Commands run from the repository root. Remove --dry-run to copy the current selection after review. New skills added later are not silently installed into existing copies.
