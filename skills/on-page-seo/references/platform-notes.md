# Platform notes (on-page)

Facts marked "verified 2026-12-01, recheck before relying" were read from the cited page on that date; others are general guidance to confirm in the product UI. Menu labels change often.

| Platform | Titles/descriptions | Notes |
| --- | --- | --- |
| Shopify | Admin "Search engine listing" fields per product, collection, page, blog post. Help center guidance: titles up to 70 characters in admin, 60 recommended; descriptions about 160 recommended; blank title falls back to shop name plus content title (verified 2026-12-01, recheck). Source: https://help.shopify.com/en/manual/promoting-marketing/seo/adding-keywords | Theme Liquid controls `<head>` output; inspect the rendered page. Image alt is set per media item in admin. |
| WordPress | Core themes output the document title via `wp_get_document_title`/title-tag support; meta descriptions and social tags usually come from an SEO plugin or the theme. Robots meta via the `wp_robots` filter (https://developer.wordpress.org/reference/hooks/wp_robots/, verified 2026-12-01). | Check plugin settings for auto-generated descriptions and templates. |
| Webflow | Per-page and CMS-template SEO fields (title, description, OG) in Designer/Page settings; CMS templates bind fields to collection items. | Verify bound fields cannot output empty or private-field values. |
| Wix | SEO panel per page and "SEO patterns" for dynamic pages; Wix generates some defaults. | Confirm patterns do not expose members-only text. |
| Squarespace | Page settings > SEO for title and description; site-level SEO defaults; image alt via image settings. | Some tags are controlled by templates; use code injection only where plan allows. |
| Custom/headless | Set tags in server-rendered `<head>` (framework metadata API); ensure the same values render without client JS. | Add tests for presence, uniqueness and length of title/description per route. |

For all platforms: render the live page, view source, and confirm what is actually served after caches and apps modify the head. Duplicate or conflicting tags injected by themes and apps are common; there should be one title, one description, one canonical.
