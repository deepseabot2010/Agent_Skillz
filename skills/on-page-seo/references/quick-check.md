# Quick single-page check

A fast mode adapted from a "quick SEO check" command pattern. Aim for under a page of output. Read-only.

1. Retrieve the page (URL or file). Note whether you saw raw HTML or the rendered DOM.
2. Run the checks; mark each Pass / Warn / Fail / Not verifiable:

| Area | Check |
| --- | --- |
| Title | exists, unique vs siblings, describes the page, not truncated-looking, no duplicated brand |
| Description | exists or intentionally absent, unique, accurate, no body text/PII leaked, not boilerplate |
| Headings | exactly one H1, matches visible title, sensible outline |
| Images | every content image has an `alt` (empty only if decorative), meaningful filenames, dimensions set |
| Structured data | present or absent; type matches the page; values match visible content (details elsewhere) |
| Links | internal links with descriptive anchors; no obvious broken or placeholder links |
| Canonical and robots | canonical present and correct; page not accidentally `noindex` |
| Social | `og:title/description/image/url`, `twitter:card`; image URL absolute and reachable |
| Language and mobile | `lang` attribute, viewport meta |

3. Report: pass/warn/fail list, then the top three fixes in impact order, each with the exact current string and a proposed replacement (label sourced vs suggested).
4. If asked for a score, define the rubric (for example one point per passed row) and show the arithmetic; never present a score as a ranking prediction.
5. Escalate to the full checklist only when the user asks or the quick check finds systemic issues.
