# Measurement readiness checklist

Mark each item Pass / Fail / Warn / Not checked with evidence (screen export, property name without IDs in shared output, date).

## Accounts and ownership

- [ ] Search Console property exists and verification is owner-level; at least two owners (avoid a single point of failure); ownership tied to a company account, not a departed individual.
- [ ] Domain property (DNS) exists, or each URL-prefix variant (http/https, www/non-www) is covered.
- [ ] Bing Webmaster Tools site added and verified (or imported from Search Console).
- [ ] Analytics property and stream exist, access reviewed, data retention set deliberately, internal traffic and known bots handled.
- [ ] Tag manager (if used) has controlled publish permissions and a change history.
- [ ] Verification tokens (DNS records, files, meta tags) documented so they are not removed in cleanups.

## Search engines

- [ ] Sitemap(s) submitted in Search Console and Bing, show Success, and match the canonical list (see technical-seo checklist).
- [ ] Indexing report reviewed; excluded reasons classified as intended or defects.
- [ ] Core Web Vitals, enhancements/structured-data and security/manual-action reports checked.
- [ ] Search appearance monitored for the main templates with URL Inspection (indexed vs live).
- [ ] Email notifications for issues reach someone who acts.

## Analytics and events

- [ ] One analytics tag per page (no duplicate loading through theme plus plugin plus tag manager).
- [ ] Key events defined and documented ([tracking-and-consent.md](tracking-and-consent.md)); each fires once per real outcome; values and currency correct.
- [ ] Organic search separable from other channels; campaign tagging convention for owned campaigns (UTM or equivalent); internal referrals excluded.
- [ ] Cross-domain or checkout hand-offs preserve the session (payment, booking and form providers).
- [ ] Search Console linked to analytics only if the owner wants it and understands the data differences.
- [ ] Spot-check: real user journey, then confirm in real-time or debug view; compare conversions to a source of truth (orders, CRM leads).

## Consent and privacy

- [ ] Consent mechanism matches the owner's legal basis and regions; defaults set before tags load; choices persisted and re-applied.
- [ ] Tags respect denied states; behavior verified in a clean browser profile for both accept and reject.
- [ ] No personal data in URLs, event parameters or page titles reaching analytics; form field values never sent.
- [ ] Privacy policy lists analytics tools; retention and deletion procedures exist.

## Reporting

- [ ] Reporting cadence, audience and metrics agreed ([cadence-and-attribution.md](cadence-and-attribution.md)).
- [ ] Change log (releases, migrations, campaigns, content pushes) exists for annotations.
- [ ] Baseline captured before major changes; exports stored since Search Console shows about 16 months in the performance report (verified 2026-12-01; use exports or bulk export to retain longer).
