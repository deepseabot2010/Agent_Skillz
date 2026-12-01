# Product, category and catalog page guidance

## Product pages
- Unique title naming the product (brand, model, key attribute) in plain language; meta description summarizing real value; one H1 matching the product; descriptive URL slug that stays stable.
- Content that helps decide: specs, dimensions, materials, compatibility, sizing, care, what is included, delivery and returns summary, honest limitations, FAQs from real customer questions, comparison to alternatives.
- Real, high-quality images from multiple angles with alt text; video where useful.
- Price, availability and variant choice visible without interaction trickery; main content, price and links present in initial HTML or reliably rendered.
- Genuine reviews and Q&A on the page (see [reviews-images-search.md](reviews-images-search.md)).
- Related products and accessories linked with real anchors; breadcrumbs reflect hierarchy.
- Variants: see [facets-pagination-urls.md](facets-pagination-urls.md).

## Category / collection pages
- Role: target category-level commercial intent. Include an introduction or buying guidance written for shoppers (kept near the top, useful rather than a keyword block at the bottom), clear subcategory navigation, curated top products, and links to all products via pagination.
- Unique title and description per category; avoid templated duplicates.
- Do not index empty or near-empty categories: noindex, or 404 if removed automatically (Google ecommerce URL guidance, checked 2026-12-01).
- Keep products reachable by links from categories to products; a search box alone is not a crawl path.
- Sort and layout controls must not create indexable duplicate URLs.

## Hierarchy and URLs
Home > category > subcategory > product with breadcrumbs. Descriptive, stable, lowercase URLs; use key=value parameters when needed; avoid fragment-based content states, session or timestamp parameters, duplicated parameters. Choose one URL form and use it in links, canonicals and sitemaps. If a product belongs to several categories, link to one canonical product URL and let the category context appear in breadcrumbs without creating separate indexable duplicates.

## Internal linking for catalogs
- Home and top navigation link to main categories; categories link to subcategories and top products; products link back to their categories and to related/complementary products.
- Surface best sellers, new arrivals and seasonal items from prominent pages; importance follows links.
- Editorial content (guides, comparisons, care) links to relevant categories and products with descriptive anchors, and back.
- Avoid link spam in mega-menus; keep navigation useful.
- Use the site-links skill for orphan, depth and broken-link audits.

## Content for scale
For large catalogs, template the structure, not the substance: pull real attributes into consistent sections, then add unique content to the highest-value products and categories first. Do not mass-generate near-duplicate text.

## Brand, vendor, tag and attribute pages
Treat as categories only if curated with unique value; otherwise noindex or consolidate. Avoid tag pages that duplicate categories.

## Images and media
Covered in [reviews-images-search.md](reviews-images-search.md).
