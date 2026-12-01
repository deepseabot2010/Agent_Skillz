# Variants, facets, pagination, parameters and duplicate URLs

Facts follow Google Search Central (faceted navigation, ecommerce URL structure, pagination, product variants), checked 2026-12-01; recheck before relying. Other search engines may differ.

## Decision table: which URL patterns to index
| Pattern | Typical handling |
|---|---|
| Canonical product URL | Index; self-canonical; in sitemap |
| Same product via another path (category-scoped, tracking, language-less duplicate) | Canonical to the clean product URL; link only to the clean URL |
| Variant by parameter or path (color, size) | If variants share a page, canonical to the base product URL; if each variant needs its own findable page (distinct images, price, demand), give each a distinct URL and consistent canonical rule; markup must match (see ProductGroup in [structured-data-feeds.md](structured-data-feeds.md)) |
| Category | Index when useful and populated |
| Curated filtered landing page (e.g. brand + type with demand) | Index as its own page with clean URL, unique title/copy, internal links, sitemap |
| Arbitrary filter combinations, multi-select, price sliders, sort orders, view modes | Do not index; prevent crawling or consolidate |
| Paginated category pages | Each indexable with its own URL and self-canonical, linked sequentially |
| Internal search result pages | Usually do not index; block or noindex; ensure empty searches do not return soft 404s |
| Session, tracking, referral parameters | Strip from internal links; canonical to clean URL |
| Empty category or no-result filter | 404 or noindex; do not return 200 with "no results" |

## Faceted navigation (Google guidance)
- If filtered URLs do not need to be in search, prevent crawling: disallow filter parameters in robots.txt for crawlers, or keep filters after a URL fragment (fragments are generally ignored for crawling and indexing). Allow product pages and one unfiltered listing.
- Canonical to the unfiltered page and nofollow on filter links are weaker, slower signals; nofollow must be on every link to the URL.
- If filtered URLs should be crawlable: use standard `&`-separated parameters; keep path-filter order consistent and prevent duplicates; return a real 404 for combinations with no results, nonsensical or duplicate filters, and nonexistent pagination.
- noindex requires the crawler to fetch the page and see the tag, so do not combine it with a robots.txt disallow for the same URLs. (Google's faceted-navigation page does not discuss noindex; this follows from the robots meta tag documentation.)
- Site search and filters implemented purely with script clicks produce no crawlable URLs; fine for non-indexable states, harmful for pages you want found.

## Pagination
- Unique URL per page (`?page=2` or path); not fragments.
- Link sequentially with `<a href>`; consider linking back to the first page.
- Each page canonicalizes to itself, not page 1.
- Do not index sort or filter variations of the list.
- "Load more"/infinite scroll: crawlers do not click buttons or scroll; provide paginated URLs or link all products another way.
- Make the first page the strongest landing page; avoid duplicating the intro text on every page.

## Variants
- Google recommends each variant be identifiable by a separate URL when you present variants as distinct (path segment such as `/shirt/green` or parameter such as `?color=green`); when using parameters, the canonical is the URL without the optional parameter (verify against current docs).
- Variant data (price, availability, images) in markup and feed must match what the page shows for that variant.
- Give each variant a unique identifier (SKU/GTIN); group with a parent identifier.
- Do not let selecting a variant swap content with no URL change if you want variants found separately.

## Parameter hygiene
Use `key=value`; do not repeat the same key; avoid user-relative or temporal values (`nearby`, current time); keep order stable; lowercase paths if the server treats case as equal; one trailing-slash convention; same URL form in links, canonicals and sitemaps; HTTPS and one host.

## Platform-generated duplicates (look for)
Collection/category-scoped product URLs, tag and vendor archives, pagination archives, attachment/media pages, search pages, print/AMP/mobile variants, uppercase variants, `index` file variants, language-parameter duplicates, "sort by" URLs, tracking parameters. See [platform-notes.md](platform-notes.md).

## Verification
Fetch each pattern: status, canonical, robots meta/header, whether linked internally, in sitemap, indexed state in search-console-style reports. Check the canonical Google selects vs your declared canonical; mismatches indicate conflicting signals.
