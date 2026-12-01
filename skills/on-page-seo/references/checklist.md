# On-page checklist

Lengths below are practical display heuristics (truncation depends on pixel width and device). Google documents no character limit for titles or descriptions. Sources in [provenance.md](provenance.md).

| Element | Check | Heuristic / rule |
| --- | --- | --- |
| `<title>` | present, unique, describes the page, brand concise at start or end | about 50-60 characters shown on desktop; may be rewritten if inaccurate, half-empty, obsolete, or boilerplate-identical across pages |
| Meta description | unique, accurate summary with useful specifics (price, date, place) | about 120-160 characters; may be ignored in favor of page text |
| H1 | one visible main title, consistent with title | not a hard limit; avoid several equally prominent headings |
| H2-H3 | outline of sections in reading order | no keyword lists; do not use headings only for styling |
| URL slug | short, readable, lowercase, hyphens, stable | avoid parameters, session IDs, dates that go stale; change only with redirects |
| Body | answers the intent early, original, complete, current | no hidden text, doorway or scaled low-value pages |
| Internal links | descriptive anchor text to related pages | avoid "click here"; a handful of relevant links beats a quota |
| Images | descriptive filename, alt text, sensible size, modern format | decorative: `alt=""`; no keyword-stuffed alt |
| Canonical | self-referencing or intentional | duplicates point to one preferred URL |
| Robots meta | indexable pages are not `noindex`/blocked by accident | `nosnippet`, `max-snippet`, `data-nosnippet` only when intended |
| Social tags | `og:title`, `og:description`, `og:image`, `og:url`, `twitter:card` | see [social-and-images.md](social-and-images.md) |
| E-E-A-T | author/byline, about/contact, sources, dates, first-hand evidence | topic-dependent; stricter for health, finance, safety |

## Thin and duplicate content
- Thin: little unique value (stubs, auto-generated filler, empty category/tag pages, doorway pages). Options: expand with real information, merge, redirect, or noindex.
- Duplicate/near-duplicate: parameter variants, print pages, product variants with copied descriptions. Prefer one canonical URL, differentiated copy, and consistent internal links. There is no duplicate-content "penalty" for ordinary duplication; the cost is dilution and the wrong URL being chosen.
- Check sibling pages for identical titles/descriptions before drafting new ones.

## Intent match
Informational: define, explain, steps, examples. Commercial: comparison, criteria, evidence. Transactional: price, availability, shipping/returns, clear action. Navigational: brand name, official links. Do not force one page to serve all four.
