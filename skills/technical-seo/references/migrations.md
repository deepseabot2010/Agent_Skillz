# Site migrations and URL changes

Guidance adapted from Google's site-move documentation (https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes), verified 2026-12-01; recheck before relying. Scope: domain change, protocol change, replatform, URL restructure, merge/split, CMS or theme redesign that alters URLs. All execution steps are owner-authorized actions; this skill specifies and verifies.

## Decide the type

| Change | Redirects | Special tools |
| --- | --- | --- |
| URLs change on same domain | URL-to-URL 301/308 map | None |
| http to https, www to non-www | Host/protocol redirect rules; update canonicals | Change of Address tool is not for these |
| New domain or subdomain | Full map old to new | Verify old and new properties; Change of Address tool for domain/subdomain moves, for every verified variant of the old site |
| Replatform, same URLs | None if URLs identical; verify parity | Staging crawl compare |
| Merge/split content | Map each old URL to the best matching new URL | Update sitemaps and internal links |

## Pre-migration

1. **Inventory old URLs** from sitemaps, crawl, server logs, analytics, Search Console, backlink exports and CMS (include images, PDFs, scripts if they had traffic).
2. **Benchmark**: record indexed counts, top landing pages, rankings for key queries, Core Web Vitals, organic conversions, crawl errors. Keep an offline copy.
3. **Map** each old URL to the closest equivalent; no mass redirects to the homepage or an unrelated page (can be treated as soft 404). Deleted content with no equivalent returns 404/410.
4. **Parity checklist for the new site**: titles, headings, body content, canonicals (self-referencing to the new URL), meta robots, hreflang, structured data, internal links, images/alt, navigation, mobile, speed.
5. **Staging**: block access by authentication (not only robots.txt); crawl it; test redirects as rules; confirm no staging noindex/disallow will ship (and no staging canonical).
6. **Plan timing**: avoid peak season; freeze unrelated changes; keep old hosting/DNS reachable until redirects are proven.

## Launch

- Deploy redirects server-side in one hop; remove migration-only noindex/robots blocks; confirm canonicals point to new URLs; submit new sitemap (and keep old one briefly so redirected URLs are rediscovered); verify new properties in Search Console and Bing Webmaster Tools before launch if possible.
- Small or medium sites usually move all at once; large sites may move in sections.
- Immediately test: a sample of old URLs per template (expect one 301 hop to a 200), robots.txt, sitemap, key pages' rendered HTML, HTTPS, forms/checkout, analytics firing once.

## Post-migration monitoring

| When | Check |
| --- | --- |
| Day 0-1 | 5xx and 404 spikes, redirect loops, robots.txt, analytics/consent working, indexation of homepage |
| Week 1 | Crawl errors, sitemap processing, redirect sample audits, server logs for crawler hits on old URLs |
| Weeks 2-6 | Indexed counts old vs new, impressions/clicks by template, rankings for benchmark queries, backlink redirect coverage |
| Months 2-3 | Residual old URLs in index, CWV field data, conversions vs benchmark |

Expect fluctuation: for small and medium sites a few weeks or more before most pages move; larger sites take longer. A temporary dip is normal; a persistent dip needs root-cause diagnosis with [diagnosis-tables.md](diagnosis-tables.md).

## Redirect retention

Google's guidance is to keep redirects at least one year; keeping them indefinitely is better for users. Update internal links and high-value external links (profiles, partners, citations you control) to final URLs. Keep redirect chains to a single hop where possible.

## Rollback plan

Define in advance: trigger (for example indexed pages collapse, widespread 5xx, tracking broken), who decides, how to restore (DNS/redirect revert), and what stays (do not flip-flop redirects repeatedly; unstable signals slow recovery).
