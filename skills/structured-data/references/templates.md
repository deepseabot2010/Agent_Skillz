# JSON-LD templates (placeholders only)

Replace every `PLACEHOLDER` with a fact visible on the page. Delete optional properties you cannot support; never leave empty strings or placeholders in live markup. All URLs absolute; dates ISO 8601. Wrap in `<script type="application/ld+json">...</script>`. Examples use example.com.

## Organization / LocalBusiness / NGO (home or about page)
```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "@id": "https://example.com/#organization",
  "name": "PLACEHOLDER organization name",
  "url": "https://example.com/",
  "logo": "https://example.com/logo.png",
  "description": "PLACEHOLDER one-sentence description from the about page",
  "sameAs": ["https://example.com/PLACEHOLDER-public-profile-url"],
  "contactPoint": {"@type": "ContactPoint", "contactType": "customer support", "email": "PLACEHOLDER public contact shown on page"}
}
```
Swap `@type` for `NGO` (nonprofit), `OnlineStore`, or a specific `LocalBusiness` subtype. LocalBusiness adds required `address` (PostalAddress with `streetAddress`, `addressLocality`, `addressRegion`, `postalCode`, `addressCountry`) and recommended `telephone`, `geo`, `openingHoursSpecification`, `priceRange`.

## WebSite (home page)
```json
{
  "@context": "https://schema.org",
  "@type": "WebSite",
  "@id": "https://example.com/#website",
  "name": "PLACEHOLDER site name",
  "url": "https://example.com/",
  "publisher": {"@id": "https://example.com/#organization"}
}
```
Do not add `SearchAction` expecting a Google sitelinks search box (retired).

## BreadcrumbList
```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://example.com/"},
    {"@type": "ListItem", "position": 2, "name": "PLACEHOLDER section", "item": "https://example.com/section/"},
    {"@type": "ListItem", "position": 3, "name": "PLACEHOLDER current page"}
  ]
}
```
Must mirror the visible breadcrumb trail.

## Article / BlogPosting
```json
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "PLACEHOLDER visible title",
  "image": ["https://example.com/images/PLACEHOLDER-16x9.jpg"],
  "datePublished": "2026-01-01T08:00:00+00:00",
  "dateModified": "2026-01-02T08:00:00+00:00",
  "author": [{"@type": "Person", "name": "PLACEHOLDER visible byline", "url": "https://example.com/authors/PLACEHOLDER/"}],
  "publisher": {"@id": "https://example.com/#organization"},
  "mainEntityOfPage": "https://example.com/blog/PLACEHOLDER/"
}
```

## Event
```json
{
  "@context": "https://schema.org",
  "@type": "Event",
  "name": "PLACEHOLDER event name",
  "startDate": "2026-01-01T19:00:00-05:00",
  "endDate": "2026-01-01T21:00:00-05:00",
  "eventStatus": "https://schema.org/EventScheduled",
  "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
  "location": {"@type": "Place", "name": "PLACEHOLDER venue", "address": {"@type": "PostalAddress", "streetAddress": "PLACEHOLDER", "addressLocality": "PLACEHOLDER", "addressRegion": "PLACEHOLDER", "postalCode": "PLACEHOLDER", "addressCountry": "PLACEHOLDER"}},
  "image": ["https://example.com/images/PLACEHOLDER.jpg"],
  "description": "PLACEHOLDER",
  "organizer": {"@id": "https://example.com/#organization"},
  "offers": {"@type": "Offer", "url": "https://example.com/tickets/PLACEHOLDER", "price": "0", "priceCurrency": "USD", "availability": "https://schema.org/InStock"}
}
```
Online events use `OnlineEventAttendanceMode` and a `VirtualLocation`. Update `eventStatus` when cancelled/postponed.

## Product / Offer / AggregateRating
```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "PLACEHOLDER product name",
  "image": ["https://example.com/images/PLACEHOLDER.jpg"],
  "description": "PLACEHOLDER",
  "sku": "PLACEHOLDER",
  "brand": {"@type": "Brand", "name": "PLACEHOLDER"},
  "offers": {
    "@type": "Offer",
    "url": "https://example.com/products/PLACEHOLDER",
    "price": "0.00",
    "priceCurrency": "USD",
    "availability": "https://schema.org/InStock"
  },
  "aggregateRating": {"@type": "AggregateRating", "ratingValue": "PLACEHOLDER", "reviewCount": "PLACEHOLDER"}
}
```
Delete `aggregateRating` unless real, visible customer reviews support those exact numbers. Generate price and availability from the same data as the page.

## Person
```json
{
  "@context": "https://schema.org",
  "@type": "Person",
  "@id": "https://example.com/authors/PLACEHOLDER/#person",
  "name": "PLACEHOLDER public name",
  "url": "https://example.com/authors/PLACEHOLDER/",
  "jobTitle": "PLACEHOLDER",
  "sameAs": ["https://example.com/PLACEHOLDER-public-profile"]
}
```
Include only information the person has published and consents to; no private contact details.

## VideoObject
```json
{
  "@context": "https://schema.org",
  "@type": "VideoObject",
  "name": "PLACEHOLDER video title",
  "description": "PLACEHOLDER",
  "thumbnailUrl": ["https://example.com/images/PLACEHOLDER-thumb.jpg"],
  "uploadDate": "2026-01-01T08:00:00+00:00",
  "duration": "PT1M54S",
  "contentUrl": "https://example.com/video/PLACEHOLDER.mp4",
  "embedUrl": "https://example.com/embed/PLACEHOLDER"
}
```

## FAQPage and HowTo (no Google rich result; see [feature-status.md](feature-status.md))
```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [{
    "@type": "Question",
    "name": "PLACEHOLDER question exactly as visible",
    "acceptedAnswer": {"@type": "Answer", "text": "PLACEHOLDER answer exactly as visible"}
  }]
}
```
`HowTo` follows the same pattern with `step` entries (`HowToStep` with `name`, `text`). Use only when the Q&A or steps are visible and a non-Google consumer benefits; otherwise skip.
