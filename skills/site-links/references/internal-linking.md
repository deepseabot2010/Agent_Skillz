# Internal linking audit and plan

## Why it matters
Links let crawlers discover pages, convey which pages matter (many links and short paths suggest importance), and give readers routes to related content. Google states that every page you care about should be linked from at least one other page and that anchor text helps people and Google understand the target (Link best practices for Google, https://developers.google.com/search/docs/crawling-indexing/links-crawlable; checked 2026-12-01, recheck).

## Metrics per page
Inbound internal links (unique linking pages), outbound internal links, click depth from home, anchor texts received, indexable yes/no, in sitemap yes/no, template vs contextual links. Outliers matter more than absolute numbers.

## Issues and fixes
| Issue | Definition | Fix |
|---|---|---|
| Orphan | No internal links in | Add contextual links from related pages and place in hierarchy; or retire if unneeded |
| Sitemap-only | In sitemap but unlinked | Link it; sitemap is a backstop |
| Dead end | No useful onward links | Add related links, next steps, breadcrumbs |
| Deep page | Important page many clicks from home | Link from a hub, category or home module; shorten path |
| Weak anchors | "click here", "read more", URL text, empty links, image links without alt | Rewrite descriptive, concise and natural |
| Over-optimized anchors | Same exact-match anchor everywhere | Vary naturally; write for the reader |
| Link bloat | Huge template menus or footers | Keep essentials; prioritize |
| Broken/redirected targets | Link points at 4xx/5xx/3xx | Update to final URL ([link-hygiene.md](link-hygiene.md)) |
| Script-only links | No anchor/href | Use real anchors |
| Internal nofollow | Page links with nofollow internally | Remove unless a deliberate reason exists |
| Canonical conflicts | Links point at non-canonical variants | Link to canonical URL consistently (host, protocol, slash, case, parameters) |

## Architecture
Hub and cluster: hub page for each major topic links to all its cluster pages; each cluster page links back to the hub and to relevant siblings; link from high-traffic or authoritative pages to pages that need support. Keep the hierarchy logical (home > section > subsection > page) with breadcrumbs that mirror it. For catalogs see the ecommerce-seo skill.

## Link placement priority
In-content contextual links (surrounded by relevant text) are strongest for relevance; navigation and breadcrumbs provide structure; related-content modules help discovery; footers for evergreen essentials. Do not stack links back to back; keep context around each link.

## Finding opportunities
For each target page: list pages that discuss related entities or questions, check whether they already link, propose the specific sentence and anchor. Prefer updating existing high-value pages when launching new content. Only link where it helps the reader.

## Output table
| From URL | To URL | Suggested anchor | Placement | Reason | Priority | Verified present? |
