# Severity, scorecard, findings and plan formats

## Severity rubric

| Level | Meaning | Examples | Typical SLA |
| --- | --- | --- | --- |
| Critical | Blocks crawling or indexing of important pages, or removes revenue pages from search | Site-wide disallow, accidental noindex, canonical to wrong site, 5xx on key templates, migration without redirects | Fix now |
| High | Large, broad loss of visibility or clicks | Redirect chains on top pages, duplicate URL families competing, key content rendered only by blocked scripts, failing field Core Web Vitals on money templates | This sprint |
| Medium | Real but bounded impact | Duplicate or missing titles on a template, missing alt text on informative images, orphan secondary pages, invalid structured data | Next 1-2 sprints |
| Low | Polish or marginal | Slightly long titles, minor heading skips, optional markup | Backlog |
| Opportunity | Not a defect; upside | New topic cluster, richer snippets, internal link hubs | Plan |

Add a **confidence** label to each finding: Verified, Inferred or Unverified. A Critical finding must be Verified before it is reported as Critical; otherwise report it as "suspected critical, needs confirmation" with the exact check required.

## Scorecard

Score each area 0-100 only when you examined enough evidence; otherwise write "Not assessed". Suggested areas and weights (adjust to the goal, state any change):

| Area | Default weight |
| --- | --- |
| Crawl access and discovery | 15 |
| Indexation and canonicalization | 20 |
| Status codes, redirects, HTTPS | 10 |
| Rendering and performance | 15 |
| On-page and content fit | 20 |
| Structured data and entities | 5 |
| Internal links and architecture | 10 |
| Measurement readiness | 5 |

Scoring guide per area: start at 100; subtract 40 per Critical, 20 per High, 8 per Medium, 2 per Low, floor 0 (de-duplicate by root cause, not by affected URL). Overall score is the weighted mean, **capped at 59 if any Critical is Verified** (a score cannot hide a blocker). The score is a communication aid for comparison over time with the same method, not a measure of expected rankings. Bands: 90-100 strong, 70-89 good with gaps, 50-69 needs work, below 50 serious problems.

AEO is reported as a separate checklist result (Pass/Warn/Fail per item), not folded into the numeric score, because evidence for it is thinner.

## Findings table

| ID | Area | Finding | Evidence (URL / file / tool, date) | Severity | Confidence | Affected scope | Recommended fix | Effort | Owner | Verify by |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

Rules: one row per root cause; scope as template or count (not an unbounded URL dump; attach long lists as an appendix); fix text is specific enough to implement; "Verify by" names the exact re-check (for example "fetch URL, expect 301 to X then 200, canonical self-referencing").

Effort: S under 2 hours, M half a day to 2 days, L more than 2 days or cross-team. Owner: Content, Developer, Platform admin, Marketing, Legal/privacy, Agency, or Site owner (account or business decisions).

## Prioritized plan

1. **Stop the bleeding** (Critical, High-Verified): fixes with the largest reach first.
2. **Quick wins** (S effort, Medium or higher): templated title/description fixes, redirect cleanup, sitemap hygiene, alt text on informative images.
3. **Structural work** (M/L): information architecture, canonical strategy, rendering changes, content consolidation, performance engineering.
4. **Opportunities**: new content, richer markup, AEO improvements, link-building plans (owner-run, policy compliant).

For each item: dependency, risk of the change (can it break indexing?), rollback note, and measurement (which Search Console or analytics view should move, and over what window; allow weeks, not days, for recrawl).

## Verification loop (after authorized fixes)

1. Re-run the original check for every fixed ID; paste before/after evidence.
2. Regression sweep: robots.txt, sitemap, canonicals, redirects and status codes for the affected templates plus five unrelated pages.
3. Ask Search Console to re-inspect a representative URL (an owner-authorized action); do not mass-request indexing.
4. Annotate the change date in the measurement log; compare same-length periods before and after, accounting for seasonality.
5. Close findings as Fixed-verified, Fixed-unverified (change made, evidence missing), Won't fix (reason) or Regressed. Schedule a re-audit (default: 4-6 weeks after structural change, quarterly otherwise).

## Report skeleton

1. Scope, sample, dates, data sources, gaps.
2. Executive summary.
3. Scorecard and AEO checklist result.
4. Findings table (Critical to Low), then Opportunities.
5. Prioritized plan.
6. What is working well.
7. Unverified items and access needed.
8. Re-audit date.
