# Diagnosis tables

Use the symptom to pick checks in order; stop when evidence confirms a cause. Status names are those commonly shown in Google Search Console's indexing report; other tools use different labels.

## Symptom triage

| Symptom | First checks | Likely causes | Fix direction |
| --- | --- | --- | --- |
| Page not indexed, "Discovered - not indexed" | Is it in sitemap and internally linked? Server speed? Site-wide quality? | Few/no internal links, weak or duplicate content, crawl demand low, slow/erroring server | Add crawlable links from relevant hubs, improve or consolidate content, fix server errors |
| "Crawled - not indexed" | Content uniqueness, usefulness, duplicate/near-duplicate, soft 404 | Thin or templated pages, duplicates, low value | Improve or merge pages; do not mass-request indexing |
| "Blocked by robots.txt" | Fetch robots.txt; test the URL against rules | Over-broad disallow, staging file shipped | Narrow the rule; if the page must be deindexed, allow crawl and use noindex |
| "Excluded by noindex" | Meta tag and X-Robots-Tag in served HTML/headers | Platform visibility toggle, plugin, template conditional, header on whole path | Remove from intended pages; check CDN/server header rules |
| "Duplicate, Google chose different canonical" | Compare declared canonical, redirects, sitemap, internal links | Conflicting signals, parameters, near-identical pages | Align signals or differentiate content |
| "Page with redirect" in index reports | Hop count, 301 vs 302 | Normal for old URLs; problem if internal links/sitemap still list them | Update links and sitemap to final URLs |
| Soft 404 | Status code and visible body | 200 on empty/out-of-stock/error pages, SPA fallbacks | Return correct code, or give real content |
| Server error (5xx) / timeouts | Logs, uptime, rate limits, WAF | Overload, firewall blocking crawler, deployment issues | Fix capacity/rules; 503 for planned downtime |
| Wrong URL variant indexed | Canonical, redirects, hreflang | www/http variants, parameter URLs, collection-scoped duplicates | Normalize host/protocol, canonical, internal link to preferred URL |
| Traffic drop after a release or migration | Date match; robots, noindex, redirects, canonicals, sitemap, rendering, URL changes | Blocking rule, lost redirects, template regression | Roll back or patch fastest-reaching cause; see [migrations.md](migrations.md) |
| Rankings fine, clicks down | Titles/snippets, SERP features, query mix | Rewritten titles, new SERP elements, seasonality | On-page and snippet work (not a technical fault) |
| Slow pages / failing CWV | Field data by template; waterfall | Large images, render-blocking scripts, third parties, slow server | See [performance-measurement.md](performance-measurement.md) |
| Wrong country/language shown | Hreflang validity and reciprocity, geotargeting, content duplication | Missing return links, bad codes, auto-redirects | Fix annotations; keep versions crawlable |
| Content missing from index but visible in browser | Raw vs rendered HTML | Client-side rendering, blocked scripts, content after interaction | Server-render or pre-render; ensure links and content in rendered DOM |

## Redirect vs canonical vs noindex vs robots

| Goal | Use | Do not use |
| --- | --- | --- |
| Old URL permanently replaced | 301/308 to equivalent page | Canonical alone, JS redirect, meta refresh when server-side is possible |
| Both URLs must stay reachable (sorting, tracking variants) | `rel=canonical` to preferred | noindex (can drop the preferred page if copied), robots.txt block |
| Keep page accessible to users but out of search | noindex (crawlable) or authentication | robots.txt disallow alone |
| Remove sensitive content | Authentication or removal (404/410) plus removal tool for speed | noindex only (still public) |
| Save crawl effort on infinite low-value space | Fewer internal links, robots.txt disallow on pattern after review | Disallow of pages you want deindexed |
| Content permanently gone, no replacement | 404 or 410 | Redirect to homepage or irrelevant page |
| Temporary change (maintenance) | 503 with retry, short duration | 200 maintenance page, 301 |

## Status code reference

| Code | Meaning for search | Notes |
| --- | --- | --- |
| 200 | Indexable if content is useful | Error text on a 200 becomes soft 404 |
| 301 / 308 | Permanent redirect, strong signal | Keep one hop |
| 302 / 307 | Temporary, weak signal | Avoid for permanent moves |
| 304 | Not modified | Supports caching |
| 401 / 403 | Content ignored; treated like other 4xx | Do not use to throttle crawlers |
| 404 / 410 | Gone; dropped over time | Treated alike by Google |
| 429 / 5xx | Server problem; crawl slows | Persistent errors can drop URLs |
| 503 | Temporary unavailability | Keep short |

(Google status-handling doc, verified 2026-12-01: https://developers.google.com/search/docs/crawling-indexing/http-network-errors; recheck before relying.)

## Duplicate URL sources to check

Protocol and host variants; trailing slash and case; index file names; tracking, session and sort parameters; filter combinations; internal-search pages; print and AMP-like variants; paginated and "view all" pairs; product reachable under several category paths; language versions without hreflang; staging or CDN hostnames left indexable.
