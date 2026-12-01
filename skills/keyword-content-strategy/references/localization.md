# Localization and translation planning

Localization adapts meaning, examples, units, currency, dates, legal text and tone for a market; translation is only one step. Plan per market, not per language, when markets differ (for example regional spelling, pricing, shipping, regulations).

## Decide scope
Inventory what needs adaptation: body, titles/meta, headings, image text and alt text, structured data values, URL slugs, navigation/UI strings, forms, error and legal pages. Decide which pages are worth localizing; thin machine output on every page is worse than fewer good pages.

## Research per market
Do not translate keywords literally. Find the terms people use (own search exports per country, autocomplete in that language, local sources, customer/support vocabulary). Note different intents and competitors per market. Label volume data by source or "unknown".

## Translation workflow
Source-of-truth page -> glossary (brand, product, technical terms; do-not-translate list) -> translation (human or machine) -> native review for important pages -> localized QA (links go to same-language pages, formats, currency, units, RTL layout where needed). Machine translation without review is a quality and trust risk for key pages. Do not mix languages on a page except where content genuinely requires it.

## URL and technical structure (Google Search Central, multi-regional and multilingual sites; verified 2026-12-01, recheck before relying)
- Use separate URLs per language/region version rather than cookies, browser settings or IP-based switching alone; Google may not see variants that depend on those signals.
- Common patterns: country-code domains, subdomains, subdirectories. Choose by operational capacity and targeting need; subdirectories are simplest to maintain, ccTLDs are the strongest geo signal but costliest.
- Link versions with hreflang (HTML link elements, HTTP headers or sitemap): each version lists all versions including itself, annotations must be reciprocal, use valid language (and optional region) codes, and an x-default for fallback is optional but useful.
- Each localized page should canonicalize to itself, not to the source language.
- Do not auto-redirect users or crawlers by location without leaving a crawlable path to every version.
- Reference: https://developers.google.com/search/docs/specialty/international/localized-versions and https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites

## Checklist per localized page
Term researched locally; title/meta/H1 written natively; slug localized (or consciously kept); body reads naturally; examples, units, currency, dates localized; alt text and schema values translated; internal links same-language; hreflang reciprocal and self-referencing; reviewed by a fluent reader; legal/claims checked for the market.
