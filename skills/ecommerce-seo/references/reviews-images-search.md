# Reviews, images and site search

## Reviews (genuine only)
- Collect from real purchasers via neutral requests; do not filter to positives, edit content, or hide verified negative reviews while showing only favorable ones. Incentives must be disclosed and not conditioned on positive sentiment; follow local advertising law and platform policies.
- Show reviews on the product page crawlably (server-side or reliably rendered). Moderate for spam, abuse and personal data only; publish rules.
- Aggregate ratings and counts in markup must derive from reviews shown on that page; do not mark up site-wide ratings on product pages, or syndicated reviews you cannot display.
- Editorial/expert review content: document testing method, evidence (photos, measurements), pros and cons, comparison; see Google's guidance on high quality reviews (https://developers.google.com/search/docs/specialty/ecommerce/write-high-quality-reviews, checked 2026-12-01).
- Handle PII: remove emails, phone numbers and order identifiers from public text; do not expose reviewer details beyond what they agreed to.
- Never write, buy or generate reviews or testimonials.

## Product images
- Original, sharp photos showing product from several angles and in use; consistent aspect ratios; zoom without blur.
- Descriptive file names and alt text stating what the image shows (variant, angle), not stuffed keywords; decorative images get empty alt.
- Place images near relevant text; use standard image elements with real URLs (not only CSS backgrounds); allow crawling of image files and CDN paths.
- Modern efficient formats, responsive sizes, width/height attributes, lazy-load below the fold but not the main image; watch Core Web Vitals on product and category templates.
- Image sitemap optional when images are hard to discover; keep image URLs stable (changing CDN paths breaks discovery); redirect old image URLs only if they carried traffic.
- Variant images should match the variant URL and markup.
- Feed images follow merchant policies (no promotional overlays).

## Site search (internal search pages)
- Usually keep result pages out of the index (block crawl or noindex) to avoid thin, infinite combinations; ensure zero-result queries return a helpful page and do not appear as soft 404 with 200 where they are indexable.
- Use search logs as research: failed queries reveal missing products, vocabulary and category gaps (aggregate and anonymize).
- Offer typo tolerance, synonyms and suggestions; link popular searches to curated category pages instead of indexing raw searches.
- Autocomplete and search UI should not generate links with session parameters.

## Merchandising content
Buying guides, size charts, comparison pages and care content can attract informational queries and support categories; link them with descriptive anchors. Plan them with the keyword-content-strategy skill if available.
