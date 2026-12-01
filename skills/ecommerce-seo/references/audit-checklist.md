# Ecommerce SEO audit checklist

Mark each item pass/fail/unknown with evidence (URL, date).

## Crawl and index
- [ ] robots.txt allows product, category and image paths; blocks cart, checkout, account, internal search, filter and sort parameters as intended.
- [ ] Sitemap lists only canonical, indexable, 200 URLs; products and categories included; no filtered/search URLs.
- [ ] Every product reachable via category links (not only search); no orphan products.
- [ ] Index coverage matches expectations; no large soft-404 or duplicate-without-canonical groups.

## URLs and canonicals
- [ ] One canonical URL per product and category; duplicates (category-scoped, variant, tracking, case, slash, host, protocol) resolve to it.
- [ ] Canonicals self-referencing on indexable pages, consistent with internal links and sitemap.
- [ ] Facets/filters/sorts handled; curated landing pages identified.
- [ ] Pagination: unique URLs, self-canonicals, crawlable links.
- [ ] Empty categories and no-result filters return 404 or noindex.

## Status and lifecycle
- [ ] Out-of-stock pages stay live with correct availability; discontinued handled per policy; seasonal URLs persistent.
- [ ] Redirects are single-hop and relevant; no chains or loops; map documented.
- [ ] Removed pages return 404/410, not 200 with error text.

## Page quality
- [ ] Unique titles/meta/H1 on products and categories; no templated duplicates at scale.
- [ ] Product pages have substantive unique details, specs, shipping/returns summary.
- [ ] Category pages have useful intro and navigation without keyword stuffing.
- [ ] Breadcrumbs present and mirror hierarchy.

## Structured data and feeds
- [ ] Valid Product/Offer markup on product pages; matches page; no duplicate conflicting blocks.
- [ ] ProductGroup for variants with distinct URLs; BreadcrumbList; Organization/policies as relevant.
- [ ] Feed data matches page and checkout (price, availability, identifiers, images); diagnostics clean.

## Reviews, images, search
- [ ] Reviews genuine, visible, and consistent with markup.
- [ ] Images crawlable, optimized, with useful alt text.
- [ ] Internal search results not indexed; zero-result handling good.

## Internal links
- [ ] Navigation, categories, related products, editorial links use descriptive crawlable anchors; important products linked prominently; no broken links.

## International (if applicable)
- [ ] Separate URLs per language/region with reciprocal hreflang, localized currency/prices/policies, localized feeds.

## Performance and UX
- [ ] Core Web Vitals reviewed on key templates using field data where available; mobile layout usable; no intrusive interstitials.

## Governance
- [ ] Change process for theme/app/plugin updates includes SEO regression checks; duplicate-URL and markup checks re-run after changes.
