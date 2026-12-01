# Audit and validation

## Required vs recommended (Google features, verified 2026-12-01, recheck)
| Type | Required for the Google feature | Recommended highlights | Source |
| --- | --- | --- | --- |
| Organization | none | name, alternateName, address or telephone, url, logo (min 112x112, crawlable), sameAs, description, contactPoint, foundingDate | /structured-data/organization |
| LocalBusiness | name, address | telephone, url, geo (5+ decimals), openingHoursSpecification, priceRange, menu/servesCuisine | /structured-data/local-business |
| Article | none | author (name + url), datePublished, dateModified, headline, image (several ratios) | /structured-data/article |
| Product | name + at least one of review, aggregateRating, offers; Offer needs price | availability, priceCurrency (ISO 4217), priceValidUntil, brand, sku, image | /structured-data/product-snippet |
| Review / AggregateRating | author, itemReviewed.name, reviewRating.ratingValue / ratingValue + reviewCount or ratingCount | bestRating, worstRating, datePublished | /structured-data/review-snippet |
| Event | name, startDate, location (name, address) | endDate, description, image, offers, organizer, performer, eventStatus | /structured-data/event |
| VideoObject | name, thumbnailUrl, uploadDate | description, contentUrl/embedUrl, duration, hasPart | /structured-data/video |
| BreadcrumbList | itemListElement with at least two ListItems (position, name, item) | multiple trails if multiple paths | /structured-data/breadcrumb |
| WebSite (site name) | name, url | alternateName | /appearance/site-names |
All paths are under https://developers.google.com/search/docs/appearance/. General rules: https://developers.google.com/search/docs/appearance/structured-data/sd-policies (JSON-LD recommended; mark up only visible content; follow spam policies; fake or misleading markup can trigger a manual action).

## Validation steps
1. **Rich Results Test** (https://search.google.com/test/rich-results): tests Google feature eligibility for a URL or snippet. Record detected items, errors, warnings.
2. **Schema Markup Validator** (https://validator.schema.org/): checks schema.org syntax and types independent of Google.
3. Confirm with URL Inspection / Search Console enhancement reports after crawl (requires the owner's access; do not sign in without authorization).
4. Compare every value to the visible page. Validator success does not prove accuracy.

## Conflict and duplicate audit
- View rendered source and search for `application/ld+json`, `itemtype=`, `itemprop=`, `typeof=`. Count blocks per type.
- Common sources: theme output, SEO plugin/app, reviews app, breadcrumb widget, page builder, hand-added snippet.
- Red flags: two Products or Organizations with different names/prices; AggregateRating without visible reviews; mixed JSON-LD and Microdata describing the same entity; stale price/availability; relative URLs; empty strings; mismatched currency; `@id` collisions; markup on pages where the entity is not the main subject (for example the same Organization rating copied sitewide).
- Resolution order: remove or disable the lower-quality source, or extend one block with missing properties; avoid hacks that hide markup from some bots.
- Re-test after each change and record date and tool results.
