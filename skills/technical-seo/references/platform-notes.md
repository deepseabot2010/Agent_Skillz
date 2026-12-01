# Platform notes for technical SEO

How to apply the guidance where you may not control server files. "Verified 2026-12-01, recheck before relying" means the page was read that day; **unverified** means not confirmed from a primary page in this pass: confirm in current vendor documentation. Always confirm by fetching the live output (robots.txt, headers, source), not by reading a settings screen.

| Topic | Shopify | WordPress | Webflow | Wix | Squarespace | Custom / headless |
| --- | --- | --- | --- | --- | --- | --- |
| robots.txt | Customizable via a `robots.txt.liquid` theme template; it replaces the generated file, so diff against current output first (verified; https://shopify.dev/docs/storefronts/themes/architecture/templates/robots-txt-liquid) | Virtual file by default; a physical file or plugin overrides; WordPress docs advise against disallowing scripts/styles (verified; https://wordpress.org/documentation/article/search-engine-optimization/) | Editable in site settings (unverified; recheck https://help.webflow.com) | Robots.txt editor in the SEO tools; Wix warns edits are unsupported by support (search snippet 2026-12-01; https://support.wix.com/en/article/editing-your-sites-robotstxt-file) | Unverified; check https://support.squarespace.com | Static file or route; deploy-controlled |
| Sitemap | Platform-generated (unverified; recheck Shopify help) | Core `/wp-sitemap.xml` since 5.5, may be replaced by an SEO plugin (https://make.wordpress.org/core/2020/07/22/new-xml-sitemaps-functionality-in-wordpress-5-5/; secondary coverage, recheck) | Automatic or custom sitemap option (search snippet; recheck) | Automatic; declared in robots.txt for indexable sites (search snippet; recheck) | Automatic (third-party reports; unverified) | Generate at build/request time; keep lastmod truthful |
| noindex per page | Theme conditional or app (unverified); page SEO fields do not necessarily include noindex | Plugin or core visibility setting (site-wide discourage setting) | Page SEO settings (unverified) | SEO settings per page (unverified) | Per-page hide-from-search toggle reported by third-party guides (unverified) | Meta tag or X-Robots-Tag header in code |
| Redirects | Built-in URL redirect tool in admin (unverified; recheck) | Plugin, server rules or `.htaccess`/nginx | Site settings 301 redirects with wildcard and CSV (search snippet of https://help.webflow.com/hc/en-us/articles/33961294898835; recheck) | Built-in redirect manager (unverified) | URL mappings in settings (unverified) | Server/edge rules; keep in version control and test |
| Canonical | Auto-set by platform and theme; check the output on product/collection URL variants (unverified) | SEO plugin or core default; check output | Settings per page/site (unverified) | Auto with override (unverified) | Auto (unverified) | You emit it |
| Headers (X-Robots-Tag, Link) | Not available to themes (unverified) | Server or plugin | Limited (unverified) | Not available (unverified) | Not available (unverified) | Full control; also CDN rules |
| Rendering | Server-rendered theme output; apps may add client-rendered widgets | Server-rendered; builder plugins may defer | Server-rendered output | Server-rendered with client enhancement | Server-rendered | Choose SSR/SSG/prerender; SPA needs real status codes and `<a href>` links |

## Using the table

- If a control is "not available", propose the nearest supported alternative (for example canonical or noindex instead of a header) and say what is lost.
- Apps/plugins frequently emit duplicate canonicals, schema or meta robots: view source on a sample page after any change.
- Hosted builders cap rule counts, file access and server configuration. State platform limits in the finding instead of recommending impossible fixes.
- When the platform auto-generates duplicate URL patterns (collection-scoped product paths, tag archives, filter parameters, date archives), verify the canonical output and internal-link choices; do not assume.
- For headless sites, audit the production deployment (CDN, edge rules, build output), including that preview and staging deployments are not publicly indexable.
