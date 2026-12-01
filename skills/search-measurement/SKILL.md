---
name: search-measurement
description: Set up and read search measurement, covering Search Console and Bing Webmaster verification (DNS vs HTML tag), sitemap submission, URL inspection, analytics (GA4 or privacy-friendly), consent and Consent Mode, conversion and event definitions for search-driven goals, reporting cadence and change attribution. Use for "set up tracking", "is organic working", traffic-drop or reporting questions. Read-only by default.
---

# Search Measurement

Make search performance observable and honest: the right accounts verified, the right events defined, consent respected, and reports that separate what is measured from what is guessed. Search data is directional and laggy; never present estimates as facts.

## Authorization boundaries

- Read-only by default: explain steps, review supplied exports and dashboards, and inspect public pages. Do not sign in to accounts, create properties or tags, add DNS records, upload verification files, change site code or tag managers, submit sitemaps, request indexing, link accounts, create audiences or conversions, or enable data sharing without the user's explicit authorization for that action. Give the exact steps for the owner to run instead.
- Never type or request passwords, verification codes or API secrets in chat; the owner completes sign-in and approvals. Do not paste property, account, measurement or tag identifiers into public places.
- Never fabricate metrics, rankings or attribution. Label figures Verified (read from a report, with property, date range and filters), Inferred, or Unverified. Say when data is sampled, thresholded, delayed, consent-reduced or anonymized.
- Protect personal data: no personal data in URLs, event parameters, query strings or custom dimensions; do not export or publish user-level data; follow the owner's privacy policy and local law (get legal review for consent questions; this skill is not legal advice).
- Volatile product facts below are date-stamped (verified 2026-12-01, recheck before relying); vendor menus change often.

## Required inputs

Site and platform; who owns the domain registrar/DNS and the website code; existing accounts (Search Console, Bing Webmaster Tools, analytics, tag manager, consent tool); business goals and conversion actions (purchase, lead, booking, call, signup); markets and privacy regime; reporting audience and cadence; known changes to annotate.

## Workflow

1. **Inventory** what exists and who has owner access ([checklist.md](references/checklist.md)). Prefer the Domain property in Search Console if DNS is available; otherwise URL-prefix properties ([setup-and-verification.md](references/setup-and-verification.md)).
2. **Plan setup** (as instructions for the owner): verification method choice, sitemap submission, Bing import or setup, analytics install, key-event definitions, consent integration ([tracking-and-consent.md](references/tracking-and-consent.md)).
3. **Validate** after the owner applies changes: verification status, sitemap status, tag fires once, events appear with correct parameters, consent states behave, no duplicate tags.
4. **Report** on a fixed cadence with consistent definitions ([cadence-and-attribution.md](references/cadence-and-attribution.md)): visibility (impressions, positions), engagement (clicks, CTR), outcomes (key events, revenue where tracked), health (indexing, errors). Annotate changes.
5. **Attribute carefully**: compare equal-length periods, control for seasonality and campaigns, check data anomalies, and state confidence. Hand technical causes to technical-seo and page-level fixes to the audit plan if those skills are installed.

## Decision rules

- DNS verification (Domain property) covers all protocols and subdomains and survives site rebuilds; HTML file or meta tag is quickest when DNS is out of reach but is tied to a URL-prefix property and to the file/tag staying live. Keep verification tokens in place.
- Search Console shows Google Search only; Bing Webmaster Tools covers Bing and some partner results. Analytics shows on-site behavior and is consent-dependent; they will not match, and should not be forced to.
- Define a small set of search-driven key events tied to business value (not every click). Count each outcome once (for example dedupe transactions by an order or lead ID).
- Consent first: do not fire non-essential tags before the required consent; default states must be set before measurement tags load; consent mode adjusts tag behavior but does not store choices.
- Choose analytics by need and privacy: GA4 for ecosystem integration; privacy-friendly or server-log based tools can be sufficient and simpler for consent. Do not require any specific vendor.
- Do not use the Search Console "request indexing" tool or sitemap resubmission as a routine lever; both have limits and no guarantees.
- Treat AI-assistant referrals as partially measurable: some arrive with identifiable referrers, many do not. Report as a lower bound.

## Output

Deliver: current-state inventory; gaps; owner-run setup steps (ordered, with expected result of each); definitions sheet (key events, parameters, sources of truth); validation results with evidence; a reporting template and cadence; and an Unverified list. See [platform-notes.md](references/platform-notes.md) for where tags and files go on common platforms and [provenance.md](references/provenance.md) for sources and licensing.
