# Platform notes for measurement setup

Where verification tags, tracking code and consent hooks go on common platforms. "Verified 2026-12-01, recheck before relying" means the cited page was read that day; **unverified** means not confirmed from a primary page in this pass; check the vendor's current documentation before instructing the owner. Menus and plan limits change often.

| Platform | Verification tag / file | Analytics and tags | Sitemap | Consent / limits |
| --- | --- | --- | --- | --- |
| Shopify | Add meta tag in the theme layout head, or use DNS (preferred). Title/description fields documented at https://help.shopify.com/en/manual/promoting-marketing/seo/adding-keywords (verified) | Checkout is sandboxed; Shopify's customer-events/pixel feature is the supported way to observe checkout events (unverified in this pass; read https://shopify.dev and https://help.shopify.com before advising) | Platform-generated sitemap (unverified) | Platform customer-privacy settings and a consent tool; verify how pixels respect them (unverified) |
| WordPress | Meta tag via theme/plugin, file upload, or DNS | Tag via plugin, theme header or tag manager; avoid loading twice | Core `/wp-sitemap.xml` since 5.5; SEO plugins may replace it (https://make.wordpress.org/core/2020/07/22/new-xml-sitemaps-functionality-in-wordpress-5-5/, secondary coverage, recheck) | Consent plugin integration; test that tags obey it |
| Webflow | Meta tag in site/page custom code, or DNS (unverified; https://help.webflow.com) | Custom code in site settings or tag manager (plan-dependent; unverified) | Automatic/custom sitemap option (search snippet; recheck) | Consent tool via custom code (unverified) |
| Wix | Built-in connection flow or meta tag (unverified); robots.txt editor exists (https://support.wix.com/en/article/editing-your-sites-robotstxt-file, search snippet) | Marketing integrations or custom code (plan-dependent; unverified) | Automatic (search snippet) | Built-in cookie banner or third-party (unverified) |
| Squarespace | Code injection can add header/footer code, including per page; not available on checkout pages; availability by plan (https://support.squarespace.com/hc/en-us/articles/205815908, read 2026-12-01; recheck) | Code injection or built-in analytics; custom code may break layout and support will not debug it (same page) | Automatic (third-party reports; unverified) | Built-in cookie banner can condition third-party integrations (same page) |
| Custom / headless | DNS preferred; or static file/meta | Tag in app shell or tag manager; SPAs need page-view events on route change; server-side event collection possible | Generate and serve; reference in robots.txt | Implement consent before tags load; verify per environment (staging should not send production data) |

## Habits for every platform

- Prefer DNS verification where the owner controls DNS; document where every token lives.
- After any theme change, plugin update or migration, re-verify that tags, tokens, events and consent still work; compare event counts before and after.
- Keep staging and preview environments out of analytics (separate property or filters) and out of search indexes.
- When a platform blocks a control (checkout scripts, headers, file uploads), give the nearest supported alternative and say what data is lost.
