# Search Console and Bing Webmaster Tools: setup, verification, sitemaps, inspection

Facts verified 2026-12-01 from the cited pages; recheck before relying, since menu names change. All steps below are for the site owner to perform or explicitly authorize.

## Google Search Console verification options

Source: https://support.google.com/webmasters/answer/9008080

| Method | Property type | Needs | Notes |
| --- | --- | --- | --- |
| DNS record (TXT or CNAME at the domain provider) | Domain property (all protocols and subdomains); also works for URL-prefix | Access to DNS | Only method that verifies a Domain property; keep the record; may take time to propagate |
| HTML file upload | URL-prefix | Ability to put a file at the site root | Redirects are not followed; removing the file loses verification |
| HTML meta tag | URL-prefix | Edit the homepage head | Must be on the public homepage; theme changes can drop it |
| Analytics tracking code | URL-prefix | Edit access to the analytics property, same Google account, supported snippet in head | Snippet must be unmodified |
| Tag manager container | URL-prefix | Publish or admin permission on the container | Noscript snippet placement required |

Choice rule: use DNS if the owner controls the registrar/DNS (survives redesigns, covers subdomains). Use the HTML tag or file when DNS is unavailable (some site builders). Whatever you use, document it and keep it in place; multiple owners can verify the same property.

## Bing Webmaster Tools

Verification options: XML file, meta tag, or DNS CNAME record (https://www.bing.com/webmasters/help/add-and-verify-site-12184f8b, overview only; recheck). Bing also offers import of sites from Search Console after the owner connects both accounts; owner-authorized action. Submit the sitemap in Bing as well, and check its crawl and index reports. Facts on other Bing features (for example instant-notification protocols) were not verified in this pass; read Bing's current docs before advising.

## Sitemap submission (Search Console)

Source: https://support.google.com/webmasters/answer/7451001

1. Confirm the sitemap URL loads, is allowed in robots.txt and is fetchable (live test).
2. Sitemaps report, enter the sitemap URL, submit. Owner permission needed; otherwise list the sitemap in robots.txt.
3. Read the status: Success, Has errors (parseable URLs still queued), Couldn't fetch (often robots block, 404 or server error). Resubmit after significant changes or fixes.
4. Submission does not guarantee crawling or indexing; removing a sitemap from the report does not make Google forget its URLs.

## URL Inspection

Source: https://support.google.com/webmasters/answer/9012289

- Shows the last indexed version (not live) and canonical selection, plus a live test that fetches in real time. A live test does not check every indexing condition (for example manual actions or duplicate status), and "URL is on Google" does not guarantee appearing in results.
- Request indexing has per-property daily limits and no guarantee; for many pages, use a sitemap with accurate lastmod. Use it sparingly for specific new or fixed key pages, as an owner-authorized action.
- Use inspection to compare indexed vs live HTML, canonical, robots status, rendered screenshot and structured data on a sample URL.

## Performance report basics

Source: https://support.google.com/webmasters/answer/7576553; retention and anomaly guidance: https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops

- Clicks = clicks from Google Search results; impressions = appearances in results; CTR = clicks/impressions; average position = average of the site's topmost position, so compare it for the same query/page/filters.
- The newest data can be preliminary. The report offers up to the last 16 months; keep exports for longer history.
- Filter by search type, query, page, country, device; sort pages by clicks change when diagnosing a drop; check the Data Anomalies note first.

## Verification troubleshooting

| Symptom | Likely cause | Action for owner |
| --- | --- | --- |
| DNS check fails | Record added to wrong host, propagation delay, conflicting TXT | Re-check host/value, wait, retry later |
| File/tag not found | Redirect, cache, login wall, builder strips tags | Test the exact URL in a clean browser, purge cache |
| Verified earlier, now lost | Token removed in a redesign or migration | Restore token; verify before any migration |
| Wrong property type | URL-prefix chosen where Domain needed | Add a Domain property via DNS |
