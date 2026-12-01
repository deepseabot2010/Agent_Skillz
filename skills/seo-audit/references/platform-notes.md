# Platform notes for audits

Purpose: before recommending a fix, know whether the platform lets you control it. Facts marked **verified 2026-12-01** were read from the cited page that day; "recheck before relying" applies to all of them, because platforms change menus and limits often. Items marked **unverified** come from general knowledge or a source that could not be fetched; confirm in the vendor's current documentation before telling anyone to act. Deeper per-topic notes: technical-seo and search-measurement skills.

| Platform | Audit-relevant facts | Source / status |
| --- | --- | --- |
| Shopify | robots.txt can be customized by adding a `robots.txt.liquid` template in the theme's `templates` folder; adding it replaces the generated file, so compare against the current `/robots.txt` before publishing. | https://shopify.dev/docs/storefronts/themes/architecture/templates/robots-txt-liquid (verified 2026-12-01) |
| Shopify | Page title and meta description are edited per page in the admin SEO section; title is output from the theme layout file via the page-title Liquid tag; view source to confirm output. | https://help.shopify.com/en/manual/promoting-marketing/seo/adding-keywords (verified 2026-12-01) |
| Shopify | Automatic sitemap and automatic canonical tags, collection-scoped product URLs, fixed URL path prefixes, URL redirect tool. | Unverified in this pass; check https://help.shopify.com and https://shopify.dev |
| WordPress | Core generates a sitemap index at `/wp-sitemap.xml` (since 5.5); an SEO plugin may replace it with its own; "discourage search engines" visibility setting and plugin settings can emit noindex. | https://make.wordpress.org/core/2020/07/22/new-xml-sitemaps-functionality-in-wordpress-5-5/ (secondary coverage read 2026-12-01; recheck) |
| WordPress | Official guidance on robots.txt and permalinks. | https://wordpress.org/documentation/article/search-engine-optimization/ (verified 2026-12-01) |
| Webflow | Redirect rules and sitemap options live in site settings; wildcard redirects are recommended; CSV import/export exists. Menu paths vary between articles and the docs say the UI is being updated. | https://help.webflow.com/hc/en-us/articles/33961294898835 and https://university.webflow.com/course-lesson/set-301-redirects-to-maintain-seo-ranking (search snippet only, recheck) |
| Wix | A robots.txt editor exists in the SEO tools area; Wix warns support cannot help with edits and mistakes can remove a site from search. | https://support.wix.com/en/article/editing-your-sites-robotstxt-file (search snippet, recheck) |
| Squarespace | Page-level setting to hide a page from search results; automatic sitemap; code injection available on some plans (header, footer, per page; not checkout). | Code injection: https://support.squarespace.com/hc/en-us/articles/205815908 (fetched 2026-12-01; the page returned code-injection content, not an SEO checklist). Other items unverified; check https://support.squarespace.com |
| Custom / headless | You own everything: server-rendered or prerendered HTML, status codes, sitemap generation, canonicals, redirects, hreflang, structured data. Audit the deployed output, not only the repository; verify that preview/staging settings (noindex, auth, disallow) are not shipped to production. | General practice |

## Audit habits that apply to every platform

- Test the live URL's raw HTML, headers and rendered DOM; theme settings and plugin toggles do not prove what is served.
- Check what apps/plugins inject (duplicate canonicals, extra schema, scripts) by viewing source, not by trusting the settings screen.
- Hosted builders may block certain controls (for example server-level redirects or headers). Report the limit and propose the nearest allowed alternative; do not recommend workarounds that break platform terms.
- Separate platform-level defects (report to vendor/owner) from content-level fixes the site owner can make.
