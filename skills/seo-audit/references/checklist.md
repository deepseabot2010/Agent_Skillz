# Audit checklist

Work area by area. For each check record: status (Pass / Fail / Warn / Not checked), evidence (URL, file, header, tool and date) and severity per [scoring-and-reporting.md](scoring-and-reporting.md). Depth for crawl/index/performance items lives in the technical-seo skill's checklist; measurement setup in search-measurement.

## 1. Crawl access and discovery

- robots.txt returns 200, is not blocking important pages or the CSS/JS/images needed to render them, and has no accidental site-wide disallow (for example left over from staging).
- XML sitemap exists, is referenced from robots.txt and/or submitted in webmaster tools, lists only canonical, indexable, 200 URLs, and is accurate about last-modified dates.
- Important pages are reachable by crawlable links (`<a href>`), within a few clicks of the homepage; no orphan pages among revenue or lead pages.
- No login walls, interstitials or bot blocks on content meant to be indexed; CDN/firewall rules are not challenging legitimate crawlers.

## 2. Indexation and canonicalization

- Index coverage: indexed vs submitted; reasons for exclusion reviewed (noindex, duplicate, canonical elsewhere, soft 404, crawled-not-indexed).
- Each indexable page has exactly one canonical signal, self-referencing unless deliberately consolidated; canonicals agree with sitemap, internal links and redirects.
- noindex is used only where intended; no page is both blocked in robots.txt and expected to be deindexed (a blocked page cannot show its noindex).
- Duplicate paths (www/non-www, http/https, trailing slash, case, parameters, session or tracking IDs, print or filtered views) resolve to one URL.

## 3. Status codes and redirects

- Key pages return 200; removed pages return 404/410 (not a 200 "not found" page); server errors are absent.
- Permanent moves use 301/308; no chains longer than one hop, no loops, no redirects to irrelevant pages (for example everything to the homepage).
- Internal links point at final URLs, not redirecting ones.

## 4. HTTPS and security

- Whole site on HTTPS with a valid certificate; http redirects to https in one hop; no mixed content; consistent host choice.
- No exposed sensitive files or directories (environment files, repository folders, backups, admin panels indexed).

## 5. Rendering and performance

- Primary content, links and metadata are present in rendered HTML; check raw HTML vs rendered DOM for JavaScript-dependent sites.
- Field Core Web Vitals (LCP, INP, CLS) from real-user data for key templates, mobile first; lab diagnosis for causes. Thresholds and method: technical-seo skill.
- Images sized, compressed, modern format, lazy-loaded below the fold, with width/height; third-party scripts audited.

## 6. On-page signals

- Title: present, unique, describes the page and matches search intent; avoid truncation (roughly 50-60 characters is a heuristic, not a rule); search engines may rewrite it.
- Meta description: unique, accurate, written for the click; not a ranking factor, may be rewritten.
- One clear H1 matching page topic; logical heading outline; headings not used purely for styling.
- Image alt text describes the image where it carries meaning; decorative images use empty alt; descriptive filenames help.
- Internal links use descriptive anchor text; hub pages link to children and back; no excessive or boilerplate link blocks hiding the main path.
- Viewport meta present; text readable and tap targets usable on mobile; no content missing on mobile that exists on desktop.

## 7. Content quality and intent fit

- Each target query has one best page; no cannibalization between near-duplicate pages.
- Pages are original, complete for the intent, current, and show real expertise or first-hand experience; authorship and business identity are clear where trust matters.
- Thin, doorway, auto-generated or heavily duplicated pages are consolidated, improved or removed.
- Content gaps: missing topics or formats that the audience clearly searches for, based on query data you actually have (Search Console, site search, support questions). Do not invent volumes.

## 8. Structured data

- Markup matches visible content and uses types that fit the page (organization, breadcrumb, article, product, local business, video, and so on); required properties filled; no invented ratings or reviews.
- Test with Google's Rich Results Test and the Schema Markup Validator; confirm eligibility in current documentation: some formerly common types are no longer shown (FAQ rich results were deprecated in Google Search in 2026; verified 2026-12-01, recheck before relying).
- No personal data in markup that is not already public on the page.

## 9. International and local (if applicable)

- hreflang: self-reference, reciprocal return links, valid language-region codes, x-default for selectors; one implementation method.
- Language versions are real translations on crawlable URLs, not cookie- or IP-gated.
- Local: consistent name/address/phone across site and profiles, location pages with unique content, claimed business profiles (owner action).

## 10. AEO (answer-engine visibility)

- Decide policy first: which AI crawlers and fetchers the owner wants to allow. Crawler tokens are separate controls and change; verified 2026-12-01, recheck before relying:
  - OpenAI: OAI-SearchBot (search features), GPTBot (training), ChatGPT-User (user-initiated fetches). Source: https://developers.openai.com/api/docs/bots
  - Anthropic: ClaudeBot (training), Claude-User (user-initiated), Claude-SearchBot (search quality). Source: https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler
  - Google: Google-Extended is a robots.txt control token for Gemini training and grounding; Google says it does not affect Search inclusion or ranking. Source: https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers
- Check robots.txt, CDN and firewall do not block bots the owner wants to allow (and do block those they chose to opt out of). Do not block by IP alone.
- Key facts (who, what, where, prices, policies, dates) appear in plain, server-rendered text, not only in images, PDFs or script-injected widgets.
- Pages answer likely questions directly near the top, with a clear heading and supporting detail, and cite or link primary sources.
- Entity consistency: same business name, description and key facts across the site, profiles and structured data.
- Measure honestly: AI referral traffic appears in analytics referrers only partly; citation tracking by sampled prompts is anecdotal. Label such data Unverified-sample and never imply guaranteed inclusion.

## 11. Measurement readiness

- Search Console (and Bing Webmaster Tools) verified; sitemaps submitted; analytics installed once (no duplicates); conversions defined; consent handling matches the user's legal basis. Details: search-measurement skill.
