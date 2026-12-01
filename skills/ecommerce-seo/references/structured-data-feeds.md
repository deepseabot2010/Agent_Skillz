# Product structured data, merchant listings and feeds

Facts follow Google Search Central structured data docs (product snippet, merchant listing, product variant, shipping and return policy, ecommerce structured data) and Merchant Center help, checked 2026-12-01; recheck before relying. Structured data is not required for ranking, only for eligibility for enhanced results; validation passing does not guarantee display.

## Choose the right markup
| Goal | Markup |
|---|---|
| Product rich results (reviews/ratings, price range) on editorial or review-style pages | Product snippet (Product, Review, AggregateRating, Offer or AggregateOffer) |
| Merchant listing experiences (price, availability, shipping, returns) for a page where the shopper can buy | Merchant listing: Product with a single Offer (seller is the merchant) |
| Variants of one product | ProductGroup with variant Products; each variant has a distinct URL that preselects it; unique identifier per variant |
| Site hierarchy | BreadcrumbList |
| Business details and policies | Organization (returns, contact), LocalBusiness for physical stores |
| Shipping and return policies | Markup or Merchant Center / Search Console settings (precedence rules exist; check current docs) |
Product markup applies to a page about a single product (or its variants), not category listings.

## Merchant listing essentials (verify current requirements)
Required: name, image(s) with crawlable URLs, and an Offer with a price greater than zero and currency. Recommended: availability, itemCondition, brand, GTIN/MPN/SKU, description, color/size/material, shipping details, return policy, review/aggregateRating (genuine), priceValidUntil, sale dates. Use standard availability values and only one per offer. Provide multiple high-resolution images in varied aspect ratios.

## Rules
- Markup must match visible content and checkout: price, currency, availability, rating counts, variant data. Do not mark up content users cannot see. Do not use review/rating markup for self-serving or fabricated reviews.
- Prefer server-rendered or initial-HTML markup; heavy client-side generation can make crawling less frequent or reliable.
- Keep markup updated when stock, price or policies change (including temporary closures).
- Use identifiers (GTIN, MPN, SKU, brand) consistently across page, markup and feed.
- Validate with the search engine's rich result testing tool and the schema validator; review enhancements and merchant reports for errors.
- Plugin or theme markup can be partial, duplicated or outdated; inspect actual output and remove duplicate conflicting blocks.

## Feeds (Merchant Center basics)
- A product feed (file or API) supplies product data to shopping surfaces and can also help discovery; it is separate from, and must agree with, on-page data and markup. Use an automatic crawl of markup only where appropriate, or a structured feed; do not submit conflicting sources unintentionally.
- Required attributes vary by country and category (id, title, description, link, image link, price, availability, brand/GTIN/MPN as applicable, condition, shipping/tax settings). Check the current product data specification.
- Availability values include in stock, out of stock, preorder (date required) and backorder (date required); data must match the landing page and checkout. For maintenance or holiday closures use the documented exclusion or pause mechanisms rather than mislabeling stock. Remove discontinued products from the feed rather than keeping them marked out of stock.
- The link attribute and canonical rules: submit the canonical product URL; for variants, provide the canonical via the supported property.
- Feed titles should be accurate and descriptive without promotional text; images must follow policies (no watermarks, promotional overlays) as per current rules.
- Monitor diagnostics for disapprovals (price/availability mismatch, missing identifiers, policy issues) and fix at the source data.
- Free listings and paid ads are separate programs with separate policies; do not create accounts or submit feeds without authorization.

## Reviews markup
Only for reviews actually displayed on the page, from real customers or genuine editorial testing; aggregate values must be computed from visible reviews; keep consistent with the review platform. Do not copy reviews from other sites.

## Audit checks
- Duplicate or conflicting Product blocks; missing offer; invalid price formats; currency missing; availability mismatch; ratings without visible reviews; variants without distinct URLs; image URLs blocked or low quality; feed vs page mismatch; identifier gaps.
