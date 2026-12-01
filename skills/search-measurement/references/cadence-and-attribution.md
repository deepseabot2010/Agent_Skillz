# Reporting cadence and change attribution

## Cadence

| Cadence | Purpose | Content |
| --- | --- | --- |
| Weekly (light, 15 min) | Catch breakage | Indexing/security/manual-action alerts, sitemap status, 5xx/404 spikes, key events firing, anything released |
| Monthly | Performance and actions | Clicks, impressions, CTR, average position for key pages and query groups; organic sessions and key events; top gainers/losers; actions taken and next |
| Quarterly | Strategy | Trend vs same period last year, content and technical roadmap review, competitor/SERP changes, re-audit |
| Event-driven | Releases, migrations, campaigns | Before/after snapshots at +1 day, +1 week, +4-6 weeks |

## Standard monthly summary layout

1. **Summary** (3-5 sentences): what changed, why (with confidence), what to do.
2. **Visibility**: impressions and average position by query group (branded / non-branded / by topic) and top pages (Search Console). Note data preliminary for latest days.
3. **Engagement**: clicks and CTR; snippets with high impressions and low CTR as candidates for title/description work.
4. **Outcomes**: key events and revenue/leads from organic, with the source-of-truth reconciliation.
5. **Health**: indexed vs submitted pages, new exclusions, Core Web Vitals status by template, errors and warnings, security and manual-action status.
6. **Actions**: shipped, planned, blocked, each with owner and date.
7. **Data caveats**: consent loss, thresholds, sampling, tracking gaps, anomalies.

Keep definitions stable. If a definition changes, restate prior periods or mark a break.

## Attribution of changes (what moved the metric?)

1. Confirm the data first: check for tracking changes, data anomalies notes, consent banner changes, bot/spam spikes.
2. Compare equal-length windows (same weekdays) and year-over-year for seasonality; use the same filters (country, device, search type).
3. Locate the scope: site-wide, template, folder, query group, device or country. Site-wide drops with matching error spikes suggest technical causes; query-specific drops suggest relevance, competition or SERP changes; impressions flat but clicks down suggests snippet or SERP-feature change (guidance: https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops, verified 2026-12-01).
4. Line up annotations: releases, redirects, content updates, campaigns, platform or search-engine updates. Correlation is not proof; state "consistent with" unless a controlled comparison exists.
5. Where possible use a control group: untouched similar pages vs changed pages.
6. Allow time: crawl and ranking effects take weeks; avoid conclusions from a few days.
7. Report confidence: High (controlled or unambiguous), Medium (timing and scope match, alternatives plausible), Low (coincident only).

## Pitfalls

- Average position is not a rank; compare like for like.
- Query-level data is partial (some queries are anonymized); totals by query will not sum to totals by page.
- Do not report estimated traffic or keyword volumes from third-party tools as measured data.
- Do not celebrate impressions without clicks and outcomes; do not penalize brand-first sites for low non-brand share without context.
- Never share exports containing personal data outside the people who need them.
