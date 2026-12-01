# Page speed and Core Web Vitals: measure, diagnose, fix

Thresholds and tool behavior verified 2026-12-01 against https://web.dev/articles/vitals and https://developers.google.com/speed/docs/insights/v5/about; recheck before relying (metrics and thresholds have changed before; INP replaced FID).

## Metrics (good thresholds, 75th percentile of page loads, mobile and desktop assessed separately)

| Metric | Measures | Good |
| --- | --- | --- |
| LCP, Largest Contentful Paint | Loading of main content | 2.5 s or less |
| INP, Interaction to Next Paint | Responsiveness to input | 200 ms or less |
| CLS, Cumulative Layout Shift | Visual stability | 0.1 or less |

A page passes when all three meet "good" at the 75th percentile. Supporting metrics for diagnosis (not pass/fail): TTFB, FCP, Total Blocking Time (lab proxy for INP problems).

## Field vs lab

| | Field (real users) | Lab (simulated) |
| --- | --- | --- |
| Source | Chrome UX Report (CrUX) via PageSpeed Insights, Search Console CWV report, CrUX API/dataset; or your own real-user monitoring | Lighthouse (in PageSpeed Insights, Chrome DevTools, CLI), WebPageTest-style tools |
| Window | Previous 28 days in PageSpeed Insights | One load under a throttled profile |
| Use for | Deciding whether there is a problem; tracking outcomes | Finding causes; testing fixes before release |
| Limits | Needs enough traffic; falls back from URL to origin level; lags fixes by weeks | May miss real devices, networks, logged-in or interactive states |

Rules: never report a Lighthouse score as "the site's Core Web Vitals"; report field data when it exists and say when it does not (low traffic: use origin-level data or your own RUM, label as such). Lighthouse category scores are a lab summary only. Test the templates that matter (home, listing, detail, checkout/lead form), mobile first.

## Measurement procedure

1. PageSpeed Insights (https://pagespeed.web.dev/) on each key template URL: record field metrics (URL or origin level), then the lab diagnostics; note date and the device profile.
2. Search Console Core Web Vitals report: groups of similar URLs by status; use it to find which templates fail.
3. Chrome DevTools Performance panel and Lighthouse for local repro: record trace for LCP element, long tasks and layout shifts.
4. Waterfall check (network panel): TTFB, render-blocking CSS/JS, late-discovered LCP image, third-party cost.
5. Re-measure after a fix in lab immediately, in field after the 28-day window rolls (about 4 weeks).

## Cause to fix map

| Symptom | Common cause | Fix direction |
| --- | --- | --- |
| Poor LCP, high TTFB | Slow server, no caching/CDN, heavy redirects, uncached HTML | Cache HTML, CDN, reduce redirects, optimize backend |
| Poor LCP, late LCP resource | Hero image lazy-loaded or discovered late, large file | Do not lazy-load the LCP image; preload/priority hint; right-size and compress; modern formats |
| Poor LCP, render blocking | Large CSS/JS in head, web fonts blocking | Inline critical CSS, defer non-critical JS, `font-display`, subset fonts |
| Poor INP | Long main-thread tasks, heavy event handlers, third-party scripts, big hydration | Break up tasks, defer/remove scripts, reduce DOM size, avoid expensive handlers |
| Poor CLS | Images/ads/embeds without reserved space, late-injected banners, font swap shifts | Set width/height or aspect-ratio, reserve slots, avoid inserting above content |
| Good lab, poor field | Real devices/networks slower, personalization, consent banners, logged-in states | Test on throttled mobile profile, review RUM segments |
| Good field, poor lab | Lab profile harsher than users | Treat field as truth; use lab only for diffs |

## Reporting

For each template: field LCP/INP/CLS (p75), data level (URL or origin), date window, pass/fail, top two causes, proposed fixes with effort, expected metric, verify-by date. Do not promise ranking changes: page experience is one signal among many, and relevance usually dominates.
