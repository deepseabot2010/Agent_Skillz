# Platform notes

Maps the platform-neutral guidance to common store platforms. Platform behavior changes by plan, theme, region and version. Items marked "verified 2026-12-01, recheck before relying" come from the cited official page or search result on that date; items marked "community/anecdotal" are not official. Always inspect the actual store's HTML, robots.txt, sitemap and headers before trusting any default. These notes do not authorize changes; apply them only with owner approval.

Universal checks on any platform: view page source for canonical/robots meta/structured data; fetch `/robots.txt` and the sitemap; test a nonsense URL for a true 404; test a duplicate URL pattern for its canonical; confirm theme/app updates have not changed output.

## Shopify
| Topic | Note (verified 2026-12-01, recheck before relying) |
|---|---|
| Canonical, sitemap, robots | Canonical URLs, sitemap.xml and robots.txt are generated automatically (https://help.shopify.com/en/manual/promoting-marketing/seo/seo-overview). Markets versions get self-referencing canonicals and hreflang linking them (https://help.shopify.com/en/manual/markets/seo). |
| robots.txt control | A robots.txt.liquid template replaces the generated file; use the robots default-groups loop to keep defaults, then add or remove rules; compare output to the current /robots.txt before publishing (https://shopify.dev/docs/storefronts/themes/seo/robots-txt). |
| Default filter/sort blocking | Help-center content reports default rules disallowing filtered (`/collections/*+*`) and sorted (`*sort_by*`) collection URLs (https://help.shopify.com/en/manual/promoting-marketing/seo/editing-robots-txt); confirm in the live robots.txt. |
| Hiding from search | Unlisted product status adds noindex/nofollow meta and removes the product from the sitemap (https://shopify.dev/docs/apps/build/product-merchandising/unlisted-products); an `seo.hidden` metafield hides a resource in all markets; per-market hiding needs theme logic. |
| Redirects | URL redirects in admin (Content > Menus > URL redirects) with CSV import; API route uses the redirect import mutations (https://help.shopify.com/en/manual/online-store/menus-and-links/url-redirect, https://shopify.dev/docs/api/admin-graphql/latest/objects/UrlRedirectImport). Menu labels vary; check the current admin. |
| Duplicate product URLs | Products are reachable at a clean product path and a collection-scoped path; the canonical points at the clean one. Link internally to the clean URL. Redirecting collection-scoped paths is reported as not supported by native redirects (community/anecdotal: https://community.shopify.dev/t/how-to-properly-301-redirect-collections-products-to-products-in-shopify/27600); rely on canonicals and clean internal links. |
| Faceted filters | Storefront filtering generates parameterized collection URLs; keep them out of internal links except curated ones; consider dedicated collections or landing pages for demand-backed combinations. |
| Pagination | Collection pages paginate with a page parameter; ensure themes use real links and self-canonical. |
| Structured data | Theme-dependent; inspect output, remove duplicates from apps; add missing offer/availability/variant data in the theme templates. |
| Lifecycle | Draft/archived products return not found; use redirects (or unlisted/keep archive) deliberately. Feed channel sync follows product status. |
| Headless | Same store, custom front end: you own canonicals, sitemaps, redirects and markup (see Headless). |

## WooCommerce / WordPress
| Topic | Note |
|---|---|
| Out-of-stock visibility | Setting under WooCommerce > Settings > Products > Inventory hides out-of-stock items from the catalog; it is global, affects related products, can hide out-of-stock variations only when stock is managed per variation and backorders are off, and blocks back-in-stock signups (https://woocommerce.com/document/sort-hide-out-of-stock/; verified 2026-12-01, recheck). Hiding removes products from browse paths, so decide against the lifecycle table. |
| Sitemaps | WordPress core generates `/wp-sitemap.xml` (since 5.5) with filters to exclude post types; requires pretty permalinks; many stores use an SEO plugin sitemap instead (https://make.wordpress.org/core/2020/07/22/new-xml-sitemaps-functionality-in-wordpress-5-5/; verified 2026-12-01). Avoid running two sitemaps unintentionally. |
| Structured data | Core outputs basic product JSON-LD (title, price, availability, SKU, reviews) per WooCommerce statements; extensions and SEO plugins may add or duplicate it; inspect output (no authoritative current core reference located on 2026-12-01; check source/docs). |
| Canonical / noindex / redirects | Typically handled by the active SEO plugin or custom code; confirm which plugin owns canonicals, robots meta and redirects to avoid duplicates. |
| Duplicates | Watch product category/tag archives, attribute-filter query strings, `?add-to-cart=` and sorting parameters, shop pagination, and attachment pages; use plugin settings and robots rules; keep add-to-cart/cart/checkout/account out of the index. |
| Variations | Variable products usually share one URL with a variation selector; separate variation URLs need custom handling; ensure markup reflects variants. |
| Performance | Plugin/theme weight and caching strongly affect product and archive templates; test field data. |

## BigCommerce
| Topic | Note (verified 2026-12-01 from help-center articles of varying age; recheck) |
|---|---|
| Redirects | Automatic 301s are created when a product, category or page URL changes (can be turned off per item); manual redirects live under Settings > 301 Redirects with dynamic (object-linked) options; wildcard redirects are not native (https://support.bigcommerce.com/s/article/MSF-301-Redirects). |
| Sitemap | Served from an xmlsitemap path; products must be visible and assigned to the channel to appear (https://support.bigcommerce.com/s/article/Sitemaps). |
| URL structure | Store-level URL structure setting (short, long, category, custom) with an option to create redirects for changes; changing it is high risk (verify in the current admin). |
| Canonicalization | Platform guidance says it handles canonicalization; confirm output in source. |
| Faceted search | Product filtering can generate parameterized URLs; verify robots and canonical behavior (help-center content on this is dated). |
| Per-item SEO fields | Page title, meta description, search keywords and URL per product/category (https://support.bigcommerce.com/s/article/SEO-Fields). |

## Wix
| Topic | Note (verified 2026-12-01; recheck) |
|---|---|
| Redirects | URL Redirect Manager supports single, group (shared path) and bulk upload (documented up to 500 at once); redirects are created automatically when URL structure or page URLs are customized (https://support.wix.com/en/article/wix-stores-setting-up-a-301-redirect-to-a-specific-product-page). |
| Structured data | Default product markup includes availability (in stock / out of stock) based on product settings, and SKU if set (https://support.wix.com/en/article/understanding-your-sites-default-seo-settings-6447365). Custom markup is possible via SEO panel; avoid duplicating defaults. |
| SEO controls | Per-page SEO panel (titles, descriptions, indexing toggle, canonical) and URL structure settings (https://support.wix.com/en/article/customizing-your-pages-seo-settings-in-the-seo-panel). |
| Lifecycle | Deleted products eventually drop from search; Wix advises redirecting unavailable or seasonal products to a similar product or category. Check that redirected pages are not still linked internally. |
| Limits | Less control over robots.txt and server headers than self-hosted platforms; confirm what is editable on the current plan. |

## Squarespace
| Topic | Note (verified 2026-12-01; recheck) |
|---|---|
| Redirects | URL mappings panel: one rule per line (old, new, type), applied top-down; works only once the source page is deleted or disabled; wildcard patterns can map whole product paths (https://support.squarespace.com/hc/en-us/articles/205815308-URL-mappings). |
| Hiding from search | A page-level toggle exists for pages and collections (hiding a store page excludes its items); individual products lack a toggle, so a page-level noindex requires code injection (https://support.squarespace.com/hc/en-us/articles/21829426828045-Hiding-your-site-from-search-results). |
| Duplicates | Home and other duplicates are handled by marking the primary domain; duplicated products get a random URL suffix to edit (https://support.squarespace.com/hc/en-us/articles/206543627-Duplicating-pages-and-content). |
| Structured data | Product markup is generated by the platform; no authoritative detail confirmed on 2026-12-01; inspect output and use a validator. |
| Limits | Limited facet and robots control; keep filter counts modest and rely on curated collection pages. |

## Headless / custom front end
You own what platforms provide: canonical logic per route, one URL per entity, server-side or static rendering (or reliable prerender) of content, links as anchors, real HTTP status codes (true 404/410, not 200 error shells), redirects at the edge or server with a managed map, robots rules and sitemaps generated from the catalog (canonical, indexable URLs only), structured data in initial HTML from the same data source as visible price and stock, hreflang from the localization system, faceted URL policy, pagination routes, image delivery with stable URLs, and cache invalidation so availability and price in HTML and markup stay current. Add automated checks in CI for canonicals, status codes, markup validity, broken links and feed-vs-page consistency. Single-page apps need special care for status codes and soft 404s (see Google's JavaScript SEO docs).

## Mapping summary
| Need | Shopify | WooCommerce | BigCommerce | Wix | Squarespace | Headless |
|---|---|---|---|---|---|---|
| Edit robots rules | Template file | Plugin/file | Limited, per docs check | Limited | Limited | Yours |
| Redirect manager | Admin + import | Plugin/server | Admin (auto + manual) | Manager + bulk | URL mappings | Edge/server |
| Per-item noindex | Unlisted/metafield/theme | SEO plugin | Check admin | SEO panel | Page toggle or code | Yours |
| Auto sitemap | Yes | Core or plugin | Yes | Yes | Yes | Build |
| Product markup | Theme | Core + plugins | Theme/platform | Default + custom | Platform | Yours |
