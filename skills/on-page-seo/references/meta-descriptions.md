# Meta descriptions, snippets and auto-generation

## What the engines say (Google Search Central, verified 2026-12-01, recheck before relying)
- Snippets are generated automatically, mainly from page content; Google sometimes uses the meta description when it summarizes the page better. Different queries can show different snippets.
- No maximum length is documented; snippets are truncated to fit the device width.
- Write a unique description per page; include concrete details (author, date, price, location); avoid keyword lists and vague text.
- Controls: `nosnippet` (no snippet), `max-snippet:N`, and the `data-nosnippet` attribute for parts of a page.
- Title links are built from `<title>`, headings, `og:title`, prominent text and other signals; they are rewritten when the title is inaccurate, obsolete, half-empty, or shared boilerplate.

## Drafting rules
- 1-2 sentences, written for the person deciding to click; lead with the page's distinct value.
- Only facts present on the page. No invented prices, ratings, guarantees or awards.
- Distinct from every sibling page; templated pages need a per-item variable (name, attribute, place).
- Omitting a description is acceptable when the page text snippet is better; blank-by-default platform behavior should be checked, not assumed.

## How platforms and plugins auto-generate descriptions
Many CMSs, themes and SEO plugins fill a missing description from page content (first N characters of the body or excerpt) or from a template (title + site name). Behavior differs by product and version, so inspect the served `<head>` of the live page rather than assuming.

Risks of auto-derived descriptions:
- **Body-text leakage**: the first words of the body, comments, specs tables, or hidden/collapsed blocks may be copied into `<meta name="description">` and `og:description`, exposing text the owner did not intend as marketing copy.
- **PII**: user-generated or account-related content (names, emails, phone numbers, addresses, order or ticket references, member lists) can be pulled into descriptions on profile, forum, form-confirmation or directory pages. Treat as a privacy incident to flag to the owner.
- **Markup and shortcodes**: raw HTML entities, shortcodes, menu text or cookie-banner copy appearing as the description.
- **Duplication**: identical descriptions across template pages, or the same text as the title.
- **Stale facts**: dates, prices or stock statements frozen in a generated string.

Mitigation checklist (recommend, do not apply without authorization):
1. Search the rendered pages and sitemap sample for description/OG strings containing `@`, phone-like digit runs, or personal names.
2. Prefer explicit per-page descriptions on high-value templates; set a safe site-level fallback that contains no body text.
3. For sensitive sections use `noindex` (and access control), `nosnippet`, or `data-nosnippet`; robots.txt alone does not prevent indexing of a URL.
4. After changes, allow days to weeks for recrawl; use the engine's inspection tool to confirm what was seen.
