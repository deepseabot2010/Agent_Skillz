# Platform notes (structured data)

"Verified 2026-12-01, recheck before relying" marks facts read on that date from the cited page; unverified items are labeled.

| Platform | Where markup comes from / where to inject | Watch for |
| --- | --- | --- |
| Shopify | Themes typically output Product (and sometimes Organization/WebSite/Article) JSON-LD in Liquid templates; custom blocks go in a theme snippet/section rendered in the template. Editing theme code is a change to the live storefront: authorize first and use a duplicate/unpublished theme. Shopify's robots template doc: https://shopify.dev/docs/storefronts/themes/architecture/templates/robots-txt-liquid (verified 2026-12-01). | Theme plus review/SEO apps often produce duplicate Product/AggregateRating; ratings must reflect real visible reviews. |
| WordPress | SEO plugins or the theme output JSON-LD; custom output via a hook on `wp_head` or a plugin; page-specific via custom fields. Core robots meta API: https://developer.wordpress.org/reference/hooks/wp_robots/ (verified 2026-12-01). | Two SEO plugins or plugin + theme both emitting Organization/Article graphs. |
| Webflow | Site-wide: Site settings > Custom code (head). Page-level: page custom code or embed element; CMS templates can bind collection fields into JSON-LD. Webflow help documents adding schema markup: https://help.webflow.com/hc/en-us/articles/45766917223955 (page returned HTTP 403 to automated fetch; confirm in browser). | Unescaped quotes in bound CMS text break JSON; empty bound fields produce invalid values. |
| Wix | Wix adds some structured data automatically; custom markup via the SEO settings/structured data panel per page or patterns for dynamic pages (per Wix SEO features page, https://wix.com/seo/features; unverified details, confirm in product). | Auto-generated and custom markup both present. |
| Squarespace | Auto-generates some markup; custom JSON-LD via Code Injection (site-wide header) or per-page header injection where the plan allows (third-party sources; confirm in the Squarespace help center). | Plan limits on code injection; site-wide blocks repeated on every page. |
| Custom/headless | Render JSON-LD server-side in the document head or body from the same data object as the visible content; generate with a serializer that escapes `<` as `<` to avoid script-injection. | Client-only injection delays or breaks detection; stale cached markup. |

General: never paste markup into a live site without authorization; test in the platform's preview, then validate the public URL.
