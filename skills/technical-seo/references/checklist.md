# Technical SEO checklist

Facts below were read from primary documentation on **2026-12-01**; recheck before relying. Primary docs: https://developers.google.com/search/docs/crawling-indexing

## robots.txt

- Located at the host root, per protocol/host/port (each subdomain has its own). Returns 200 and plain text.
- Google reads only `user-agent`, `allow`, `disallow` and `sitemap`; other fields (including `noindex`) are ignored. `*` and `$` wildcards work in paths. Size limit 500 KiB; content beyond it is ignored.
- Caching is up to about 24 hours (can be longer after errors). 5xx on robots.txt: crawling pauses for the first ~12 hours, then the last good copy is used for up to 30 days; 4xx (except 429) is treated as no robots.txt. Do not let robots.txt error out. (https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt)
- Does not block CSS/JS/images needed to render. Staging disallow rules not shipped to production. Sitemap line present. A disallowed URL can still be indexed without content.

## Meta robots, X-Robots-Tag

- `noindex`, `nofollow`, `nosnippet`, `max-snippet` and similar via meta tag or HTTP header (header also works for PDFs and other non-HTML files).
- No conflicting directives (noindex plus canonical to another URL; noindex plus sitemap inclusion). Verify the rendered/served output, not the template.
- If JavaScript changes robots meta, remember Google may skip rendering a page that already shows noindex. (https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)

## Sitemaps

- Limits per file: 50,000 URLs or 50 MB uncompressed; use a sitemap index beyond that. Formats: XML, RSS/Atom, text. Google ignores `priority` and `changefreq`; `lastmod` is used only if consistently accurate. (https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)
- Contains only canonical, indexable, 200, same-host URLs; no redirects, noindex, 404s, or parameter duplicates. Referenced in robots.txt and/or submitted in webmaster tools. Image/video/news and hreflang extensions where relevant.
- A sitemap helps discovery; it does not guarantee crawling or indexing.

## Canonicals and duplicates

- Signals from strongest: redirects, `rel="canonical"` (HTML or HTTP header), sitemap inclusion (weak). One canonical method per page; absolute URLs; self-referencing on canonical pages; do not use noindex or robots.txt to pick a canonical. (https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)
- Canonical targets return 200, are indexable and not themselves canonicalized elsewhere (no chains).
- Normalize host (www vs non-www), protocol, trailing slash, case, index files, and tracking/session parameters.
- Faceted/filter/sort/search URLs: decide which combinations deserve indexing; keep the rest crawl-light (no internal links to infinite combinations, canonical or noindex as appropriate, robots.txt only to save crawl budget on genuinely low-value spaces).

## Status codes and redirects

- 200 for live pages; 404/410 for gone pages (Google treats 4xx alike, including 410, and drops them over time); 5xx and 429 slow crawling; 503 is the right signal for a short planned outage. Soft 404 = 200 with empty/error content.
- Google follows up to 10 redirect hops; 301/308 are strong signals; 302/303/307 weak. Meta refresh and JavaScript redirects work less reliably than server-side. (https://developers.google.com/search/docs/crawling-indexing/http-network-errors and .../301-redirects)
- No loops or chains; redirect to the closest equivalent page, not the homepage by default; update internal links, canonicals and sitemaps to final URLs.

## Pagination and infinite scroll

- Google no longer uses `rel=next/prev`. Each page in a series gets its own URL and its own canonical (do not canonicalize all pages to page 1); link pages with real `<a href>`; do not use `#fragment` page numbers. Content loaded only on scroll or button click may not be discovered; provide crawlable paginated URLs or sitemaps. (https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading)

## Hreflang and international

- Implementation by HTML link elements, HTTP headers, or sitemap `xhtml:link`; one method is enough. Every version lists itself and all alternates; return links must match; `x-default` for selectors or fallback; language (ISO 639-1) optionally plus region (ISO 3166-1 alpha 2) such as `en-GB`; region alone is invalid. (https://developers.google.com/search/docs/specialty/international/localized-versions)
- Do not auto-redirect crawlers by IP or Accept-Language without keeping every version reachable by URL. Separate URLs per language/region.

## HTTPS

- Valid certificate and chain, renewal automated; http redirects to https in one hop; one canonical host; no mixed content (check subresources, canonicals, sitemap, hreflang and structured data URLs). HSTS only after everything works on HTTPS.

## JavaScript rendering

- Google queues 200 pages for rendering; important content, links, canonical and structured data should be in rendered HTML (server-side or pre-rendering is more robust and helps other bots that do not run scripts).
- Links must be `<a href>`; do not use URL fragments to route content; give SPA error states a real 404 (or redirect to a 404 URL, or noindex). Do not block script and style files in robots.txt. (https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)
- Compare raw HTML with rendered DOM (browser dev tools, URL inspection live test) for key templates.

## Page speed and Core Web Vitals

See [performance-measurement.md](performance-measurement.md).

## Mobile and page-level basics

- Same primary content, links, structured data and metadata on mobile as desktop; viewport meta present; no intrusive interstitials over content; tap targets and text legible.

## Logs and crawl stats (if available)

- Googlebot and other crawler hits by status code and template; share of crawl spent on parameters/redirects/4xx; server response time trend. Verify crawler identity by documented reverse-DNS or published IP lists, not by user-agent string alone.
