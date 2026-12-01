# Broken links and redirect hygiene

Facts below follow Google Search Central (redirects, soft 404, link and URL guidance) verified 2026-12-01; recheck before relying: https://developers.google.com/search/docs/crawling-indexing/301-redirects and https://developers.google.com/search/docs/crawling-indexing/http-network-errors.

## Status interpretation
| Observed | Meaning | Action |
|---|---|---|
| 200 | OK (verify content is real, not an error page) | none |
| 200 with "not found" content, empty template or empty search/category | Soft 404 | Return real 404/410, or restore/redirect appropriately |
| 301/308 | Permanent redirect; target becomes preferred URL | Update internal links to the target; keep redirect for outside traffic |
| 302/303/307 | Temporary redirect; source stays preferred | Use only for temporary changes |
| Meta refresh, script redirect | Weaker, less reliable | Prefer server-side |
| 404 | Not found | Fix link, restore page, redirect if a relevant equivalent exists, or leave 404 |
| 410 | Intentionally gone | Fine for removed content with no substitute |
| 401/403 | Access restricted | Check if public pages are wrongly blocked; for external, may block bots |
| 429 | Rate limited | Slow down and retry later; not proof of breakage |
| 5xx / timeout / DNS/TLS failure | Server problem | Recheck over days before declaring dead; investigate if internal |

## Types of broken links
Internal (moved/deleted/mistyped, wrong case, slash or host variants, fragment targets missing), external outbound (site gone, page removed, domain changed, paywall or bot blocking), backlinks pointing at your 404s (third parties link to a URL that no longer exists), and resource links (images, scripts, files, canonical or hreflang targets, sitemap entries).

## Process
1. Gather link targets from crawl export, content/database/source scan (anchors, buttons, images, markdown, templates, menus, sitemaps, canonical/hreflang), and any provided backlink/404 report.
2. Check each unique target with a low-rate request; follow redirects and record each hop and final status; retry transient failures on another day.
3. Group by source template vs single page: one broken menu link may fix thousands of occurrences.
4. Decide per target using the table below. Prioritize by inbound link count, page importance, and external backlinks.
5. Output a change list; implement only when authorized; recrawl to verify.

## Decision table
| Situation | Preferred fix |
|---|---|
| Typo or outdated internal link | Edit the link to the final URL |
| Page moved or renamed | Permanent redirect old -> new, and update internal links |
| Several old pages merged | Redirect each to the merged page that satisfies the same need |
| Product/page removed, close substitute exists | Redirect to that substitute |
| Removed, no substitute | 404 or 410, remove internal links; custom helpful error page; do not redirect all to home |
| External dead link | Replace with a current equivalent source, link a web archive copy if appropriate, or remove the link and adjust the sentence |
| External link now redirects elsewhere | Verify it is still the same resource; update to the final URL |
| Backlinks to a dead URL | Redirect to the closest relevant live page if one exists |
| Fragment link broken | Fix id or remove fragment |
| Redirect loop | Fix rules immediately |

## Redirect hygiene
- Avoid chains. Googlebot can follow multiple hops (documented as up to 10 per chain in crawler docs), but guidance is to redirect straight to the final destination; keep unavoidable chains very short.
- Normalize one canonical form: protocol, host (www or not), trailing slash, case, index files; redirect variants to it once.
- Keep a redirect map (old URL, new URL, type, date, reason, owner). Keep permanent redirects long term where there are links or traffic; Google's site-move guidance suggests keeping them at least a year (check the current site-move docs).
- Redirect by relevance, not volume. Redirecting many unrelated URLs to one page can be treated as a soft 404.
- Do not redirect users and search engines to different places (sneaky redirects violate spam policies).
- Regex or wildcard rules need testing against sample URLs; stage before production.
- Check that redirects preserve necessary parameters only where intended; avoid redirecting to URLs with tracking/session parameters.

## Monitoring (link rot)
Schedule recurring checks: internal links on each publish/deploy (automated check in the build if available), external links quarterly or by importance, 404 and redirect reports monthly from the site's own logs or search console, review after migrations/URL-structure changes. Keep a history so repeats are detected. Report counts by cause (template, content, external).

## Report format
| Source page | Link text | Target | Status chain | Cause | Proposed fix | Priority | Owner | Verified date |
