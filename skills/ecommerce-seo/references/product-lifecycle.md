# Out-of-stock, discontinued, seasonal and closed-store handling

Sources: Google Search Central (temporarily pause an online business; soft 404 guidance; redirects; ecommerce URL structure) and Merchant Center availability help, checked 2026-12-01; recheck before relying.

## Decision table
| Situation | Page | Markup / feed | Notes |
|---|---|---|---|
| Out of stock, expected back | Keep 200; show clear status, restock info, back-in-stock signup, alternatives; keep in category (optionally lower in sort) | Availability = out of stock (markup) and out_of_stock (feed) | Do not noindex, redirect or remove. Do not use the search-removal tool for out-of-stock products. |
| Out of stock variant only | Keep page; disable or label that variant | Variant-level availability | Keep other variants purchasable |
| Backorder / preorder | Keep; show expected date | Back order / pre order availability with date | Date must match the page |
| Seasonal, off-season | Keep same URL; update copy/availability; avoid creating a new URL each year | Out of stock or limited availability; use feed expiration only for truly time-limited offers | Reuse accrued links and history |
| Discontinued, close successor exists | 301 to the successor product (or keep a short archive page linking to it if the old page has demand or support value) | Remove from feed (do not mark out of stock indefinitely) | Redirect only to a genuinely equivalent item |
| Discontinued, no successor, page still useful (manuals, parts, compatibility, reviews) | Keep 200 as archive: clearly labeled discontinued, alternatives, support links; consider noindex only if it has no search value | Remove from feed; markup Discontinued availability if offer shown, or remove offer | Revisit periodically |
| Discontinued, no value, no substitute | 404 or 410 and remove internal links | Remove | Custom helpful error page with category links |
| Empty category | 404 or noindex | n/a | Re-enable when populated |
| Duplicate/merged products | 301 to surviving product | Update ids | |
| Temporary store closure | Keep site online, disable cart, banner on all pages (mark banner as not for snippets with the nosnippet-attribute method), update markup and feed, request recrawl for key pages or use sitemaps | Out-of-stock or feed exclusion/pause by destination per Merchant Center guidance | Avoid disabling the whole site; if unavoidable for a day or two, serve 503 with retry-after and keep robots.txt reachable; never use 403/404/410, noindex or robots disallow-all for a closure; do not use the removals tool for closures |

## Redirect hygiene for lifecycle
- Redirect to the closest relevant equivalent, not to home. Mass redirects to unrelated pages may be treated as soft 404s.
- Update internal links and sitemaps to the new target; keep permanent redirects for at least a year (Google site-move guidance), longer if links persist.
- Keep a map: old URL, outcome, date, reason, owner.
- Avoid redirect chains when products are replaced repeatedly (update older redirects to the newest target).

## Policy to document
For each lifecycle state: page behavior, status code, markup, feed, sitemap inclusion, internal link treatment, review period. Automate rules where the platform allows (for example, status-based templates), but test on staging first.

## Measurement
Watch for soft-404 reports, index-coverage changes, crawl errors, feed disapprovals for availability mismatch, and traffic to redirected or removed URLs.
