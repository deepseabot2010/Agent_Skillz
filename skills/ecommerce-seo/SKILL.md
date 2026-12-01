---
name: ecommerce-seo
description: Platform-neutral SEO for online stores. Use for product and category or collection pages, variants, faceted or filtered navigation, canonicals, noindex and parameter handling, pagination, out-of-stock, discontinued and seasonal products (keep, redirect, 404 or 410), product structured data and merchant listings, product feeds, genuine reviews, image SEO, catalog internal linking, site search pages, temporarily closed stores, and platform-generated duplicate URLs, with notes for common store platforms.
---

# Ecommerce SEO

Help search engines find, understand and fairly present each sellable product and each useful category, while helping shoppers decide. Works for any store platform; platform-specific mappings are in [platform-notes.md](references/platform-notes.md).

## Inputs

Store platform and theme/template access level, URL samples for product, category, filtered, paginated, search and variant pages, catalog size and churn, sitemap/feed status, search-performance and analytics exports if available, markets/languages, review source, current problems. If you cannot fetch live pages, work from supplied HTML, exports or screenshots and state what is unverified.

## Decision rules

- **One URL per indexable thing.** Each product and each worthwhile category has one canonical URL; every duplicate path (collection-scoped product URL, variant parameter, tracking, sort order, session) resolves to it by canonical, redirect or crawl control, and internal links point to the canonical URL.
- **Facets are for people first.** Index only filter combinations with real, recurring demand and unique value (for example a brand-and-type landing page) as curated pages with their own clean URL, title and copy. Block or consolidate the rest. Prefer preventing crawl of low-value combinations (robots rules or fragment-based filters), because canonical and nofollow are weaker signals and noindex needs crawling. Never both disallow a URL and rely on its noindex or canonical being seen. See [facets-pagination-urls.md](references/facets-pagination-urls.md).
- **Pagination.** Each page of a list has its own URL and a self-canonical, is linked with real anchors, and the first page is not used as the canonical for the rest. Filters/sorts on lists should not be indexed. Infinite scroll or "load more" needs crawlable paginated URLs behind it.
- **Product lifecycle by evidence.** Temporarily out of stock: keep the page, show availability and alternatives, update markup/feed. Permanently discontinued: choose keep-as-archive, redirect to the true successor/closest category, or 404/410 by [product-lifecycle.md](references/product-lifecycle.md); never mass-redirect to home or unrelated pages. Seasonal: keep the same URL year-round when possible.
- **Structured data mirrors visible truth.** Price, currency, availability, identifiers, ratings and policies in markup and feed must match the page and checkout. Mark up product pages (single product or its variants), not category listings, for product rich results. See [structured-data-feeds.md](references/structured-data-feeds.md).
- **Reviews must be genuine.** Only real customer or editorial reviews actually shown on the page; no fabricated, incentivized-without-disclosure, gated-to-positive, or copied reviews; ratings in markup must reflect on-page reviews. See [reviews-images-search.md](references/reviews-images-search.md).
- **Unique, useful copy.** Do not rely on manufacturer text alone; add specs, sizing/fit, compatibility, use cases, care, FAQs, comparison and real photos where they help buyers. Do not scale thin or templated copy that adds nothing.
- **Links are crawl paths.** Category pages should link to every product you want indexed; sitemap or feed supplement but do not replace this. See [catalog-pages.md](references/catalog-pages.md).
- **Temporarily closed stores:** keep the site online, disable purchase, show a clear notice, update availability markup and feeds; avoid taking the whole site down or returning errors for long. Details in [product-lifecycle.md](references/product-lifecycle.md).

## Workflow

1. **Map templates and URL patterns** (home, category, subcategory, product, variant, filtered, sorted, paginated, search, tag, vendor, cart/account/checkout, policy, blog). List which are indexable and which should not be.
2. **Detect duplicate and parameter URLs** the platform generates; define the canonical rule per pattern.
3. **Audit** with [audit-checklist.md](references/audit-checklist.md): crawl/index, canonicals, status codes, titles/meta, product and category content, structured data, feed consistency, images, internal links, performance basics, lifecycle handling, international.
4. **Decide fixes**, ordered by impact and effort, noting who must change what (theme, app, platform setting, feed, content team).
5. **Plan content**: category copy, buying guides, comparisons, product detail upgrades (with the keyword-content-strategy skill if available).
6. **Verify** after authorized changes: fetch representative URLs, check rendered HTML, status codes, markup validation, feed diagnostics, index coverage over time.

## Outputs

Template/URL map, prioritized findings with evidence and URL examples, canonical/index/crawl rule table, lifecycle policy, markup and feed gap list, platform-specific change instructions (from platform notes, with "verified date, recheck"), and a monitoring list.

## Authorization boundaries

- Read-only by default. Do not change products, collections, themes, apps, redirects, robots, sitemaps, feeds, prices, inventory or reviews, and do not sign in to admin, merchant or analytics accounts, without explicit authorization and a rollback plan. Prefer staging/preview.
- No fabricated reviews, ratings, stock statuses, prices, search volumes, rankings or competitor data. Do not recommend hiding real negative reviews, fake scarcity, or markup that differs from the page.
- Protect customer PII: orders, customer emails and review authors stay out of reports unless required and authorized.
- Product feed submissions, policy changes and bulk status changes are live commercial actions: prepare and review them, but let the owner execute or explicitly authorize execution.
- Verify volatile platform and search-engine rules against current documentation before relying; they change.

Provenance and licenses: [provenance.md](references/provenance.md).
