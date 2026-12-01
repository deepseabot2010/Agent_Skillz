# Analytics, events, consent

Vendor facts verified 2026-12-01 against the cited pages; recheck before relying.

## Choosing an analytics approach

| Option | Pros | Cons |
| --- | --- | --- |
| GA4 (Google Analytics) | Free tier, integrates with Search Console and Google Ads, flexible events | Consent-dependent, sampled/thresholded in places, learning curve, data retention limits |
| Privacy-friendly hosted analytics | Often cookieless, simpler consent posture, light scripts | Fewer integrations, limited attribution, check each vendor's legal position |
| Self-hosted or server-log analytics | Control and no client tag | Bot noise, no behavior detail, engineering work |
| Platform-native analytics (store, builder) | Reliable for platform events like orders | Not comparable across platforms |

Pick by goals, regions, consent posture and team skill; no specific product is required. Whatever the choice, define a source of truth for outcomes (orders, CRM leads, bookings) and reconcile analytics against it. Expect differences; investigate only large unexplained gaps.

## Key events for search-driven goals

GA4 calls an event that measures an important action a **key event**; any collected event can be marked as one, and key events appear in acquisition and landing-page reports and can feed ad conversions (https://support.google.com/analytics/answer/9267568). Keep the set small.

| Business type | Candidate key events | Notes |
| --- | --- | --- |
| Ecommerce | purchase (with transaction id, value, currency), begin_checkout, add_to_cart | Count each order once; dedupe by order ID; refunds recorded separately if supported |
| Lead generation | generate_lead or form_submit (success only), click to call/email, booking_complete | Fire on confirmed success, not on button click; never send form field contents |
| Content / publisher | newsletter_signup, sign_up, key engaged-read events | Avoid inflating with scroll events alone |
| Local / service | call click, directions click, booking | Distinguish tracked calls from missed calls |

Definition sheet per event: name, trigger, parameters, value, owner, test method, consent category, source of truth. Use consistent, documented naming (recommended event names exist for GA4 ecommerce; check current docs).

Search-specific analyses (do not require extra tags): landing-page-level organic sessions and key events; organic vs branded vs non-branded query groups from Search Console exports (grouping is a judgment; record the rule); new vs returning; device split.

## Duplicate and double counting

- Load one measurement tag per page; check theme, plugin, tag manager and platform integrations for overlap.
- Use unique IDs on outcomes; exclude internal traffic; watch for conversion events on page reload or thank-you page revisits.

## Consent and Consent Mode (Google tags)

Source: https://developers.google.com/tag-platform/security/guides/consent

- Four consent types: `ad_storage`, `analytics_storage`, `ad_user_data`, `ad_personalization`, each granted or denied. The last two were added in consent mode v2.
- Set the default consent state on every page before any command that sends measurement data (before the tag configuration), otherwise defaults do not work. With asynchronous consent tools, `wait_for_update` allows time for the banner to update state. After the user chooses, send an update. Consent mode does not store the choice; your consent tool must persist and re-apply it.
- Regional defaults are possible. Which implementation mode (basic vs advanced) to use, and what defaults are lawful, depends on the owner's legal advice; do not decide it for them.
- Practical checks: clean browser profile; reject-all path sends no restricted storage; accept path works; tag fires once; test after every banner or tag change. If consent denies analytics, modeled or missing data will make totals lower than reality; report accordingly.
- Privacy-friendly analytics may reduce consent needs; confirm with the owner's counsel. Never block essential site functions behind consent.

## Data retention and quality (GA4)

Event-data retention choices in standard properties are 2 or 14 months (user-level data limited to those too); changing it has a delay and reducing it deletes older data (https://support.google.com/analytics/answer/7667196). Choose deliberately and export history that must be kept.

## Attribution realities

- Organic search often shows as last non-direct click; dark-social, privacy settings, and stripped referrers move traffic into "direct".
- Search Console clicks will not equal analytics organic sessions (different definitions, consent, bots, redirects, blocked scripts).
- Branded vs non-branded split changes the story: report both. Assisted conversions and view-through effects are modeled; state model and window.
- AI assistant referrals: count what has identifiable referrers or tagged links; label as lower bound.
