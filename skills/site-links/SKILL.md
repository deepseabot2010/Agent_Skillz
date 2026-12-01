---
name: site-links
description: Audit and plan internal linking and link hygiene for any website. Use for site architecture, hubs and clusters, orphan pages, anchor text, crawl depth, navigation and breadcrumbs, link equity, finding broken internal or external links, redirect chains and redirect mapping, fixing links at the source, link-rot monitoring, and ethical external link or citation opportunity research. Read-only analysis; no outreach.
---

# Site Links

Make every important page reachable by crawlable, descriptive links; keep links alive; and keep redirects as a short-lived safety net. Covers internal linking, broken-link and redirect hygiene, and ethical external-link research.

## Inputs

URL list, sitemap, crawl export or codebase/content export; priority pages (money, hubs, new); site type and platform; template/navigation constraints; any redirect rules and server or platform limits; whether you may browse live URLs. If you cannot fetch pages, work from supplied exports and say what was not verified.

## Decision rules

- **Fix links at the source first.** Update the link that points to a moved/removed URL; redirect only for external/backlink/bookmark traffic and as a safety net. Internal links should go straight to the final 200 URL.
- **Redirect only when a relevant destination exists.** Moved page: permanent redirect to its new equivalent. Removed with a close substitute: redirect there. Removed with no substitute: return 404/410 and remove inbound links; do not funnel to home or unrelated pages (soft-404 risk). Temporary moves use temporary redirects. See [link-hygiene.md](references/link-hygiene.md).
- **Crawlable links only.** Navigation and in-content links should be real anchors with an href and meaningful text; script-only navigation, fragment-only URLs and buttons are unreliable for discovery.
- **Every page you want indexed gets at least one contextual internal link** plus a place in the hierarchy; also appears in the sitemap (a backstop, not a substitute for links).
- **Prominence follows importance.** Pages with many internal links and short click paths signal priority; do not dilute with hundreds of low-value template links; footer/sidebar sitewide links for evergreen essentials only.
- **Anchor text is descriptive and natural**, not "click here" and not exact-match repeated everywhere. Image links need meaningful alt text.
- **No link schemes.** Buying/selling for ranking, automated link creation, excessive exchanges, or required links are spam; paid links must be qualified (sponsored/nofollow), user-generated ones (ugc/nofollow).
- **Quantity limits are heuristics.** Do not cite universal link counts or depth numbers as rules; use them to find outliers.

## Workflow

1. **Inventory** pages with type, topic, status, indexability, depth ([report-templates.md](references/report-templates.md)).
2. **Internal link graph**: inbound/outbound counts, anchors, depth, orphans, dead ends, redirected or broken targets, nofollowed internal links ([internal-linking.md](references/internal-linking.md)).
3. **Link health**: status codes for internal and external targets, redirect hops, loops, mixed protocol/host/slash/case variants, soft 404s ([link-hygiene.md](references/link-hygiene.md)).
4. **Plan**: hub/cluster structure, specific link additions (from, to, anchor, placement), navigation/breadcrumb fixes, source-link corrections, redirect map, removals.
5. **Opportunities** (optional): ethical citation and mention research ([external-opportunities.md](references/external-opportunities.md)).
6. **Prioritize** by impact on important pages and effort; give a verification plan and recurring monitoring cadence.

## Outputs

Prioritized findings with evidence (URL, status, source page, date checked), a change list ready for the site owner (link edits, redirect map, removals), a monitoring checklist, and clear "not verified" notes.

## Authorization boundaries

- Read-only by default. Requests to public URLs should be low-rate and respect robots rules and terms; do not run aggressive crawls against sites you do not own or manage.
- Do not edit content, navigation, redirect tables, robots or sitemaps, or deploy anything without explicit authorization; provide the change list instead.
- Never send outreach, comments, forum posts or emails, submit forms, create accounts or sign in, or purchase links. Opportunity research produces candidate lists and draft ideas for a human to review; the user decides whether and how to contact anyone.
- Do not fabricate link counts, authority scores, backlinks, rankings or traffic; label any tool-derived metric with source and date.
- Protect PII: do not publish names or emails found on pages or in logs; avoid including query strings with tokens or session identifiers in reports.

Provenance and licenses: [provenance.md](references/provenance.md).
