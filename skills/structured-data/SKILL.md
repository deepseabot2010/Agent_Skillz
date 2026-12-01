---
name: structured-data
description: Plan, generate, audit and validate schema.org JSON-LD for any website - Organization/LocalBusiness/NGO, WebSite, BreadcrumbList, Article, Event, Product/Offer/AggregateRating, Person, VideoObject, FAQPage/HowTo status. Use for adding or fixing structured data, rich-result eligibility, validation errors, duplicate or conflicting theme/app markup, and per-platform injection.
---

# Structured Data (JSON-LD)

Structured data labels facts that are already on the page so machines can interpret them. It does not create rich results by itself, boost rankings, or substitute for visible content. Prefer JSON-LD; Microdata and RDFa are alternatives.

## Inputs
- Page URL(s) or HTML, page purpose, and the visible facts on it (names, dates, prices, addresses, authors).
- Platform/CMS and what injects markup today (theme, app/plugin, hand-coded) - see [platform-notes.md](references/platform-notes.md).
- Goal: rich-result eligibility, entity clarity, or fixing validator errors.

## Decision rules
1. **Only page-visible facts.** Every value in markup must appear on that page (or be a stable identifier such as the canonical URL). Never invent reviews, ratings, prices, awards, dates, addresses, or profile links. Ratings/reviews must come from real users and be visible. Pages whose own organization controls its reviews are ineligible for review stars under Organization/LocalBusiness types.
2. **Match type to the page**, using the most specific subtype that is true. Map in [type-selection.md](references/type-selection.md): one main entity per page, related entities nested or linked by `@id`.
3. **Required vs recommended.** Include all required properties for a target Google feature; add recommended ones that apply; omit empty or unknown properties instead of writing placeholders into live markup. Several types (Organization, Article) have no required properties; completeness still helps.
4. **Check feature status before promising a result.** FAQ rich results stopped appearing in Google Search (documented deprecation, May 2026), HowTo rich results were retired earlier, and the sitelinks search box (WebSite `SearchAction`) was retired in 2024. Markup can remain valid schema.org vocabulary for other consumers, but do not sell it as a Google result. Details and dates: [feature-status.md](references/feature-status.md). Recheck before relying.
5. **One source of truth.** Detect duplicate or conflicting blocks from the theme, apps/plugins and hand-coded JSON-LD (two Product blocks with different prices, two Organizations). Keep one authoritative block per entity; disable or extend the others. See [audit-and-validation.md](references/audit-and-validation.md).
6. **Keep markup in sync.** Dynamic values (price, availability, dates) should be generated from the same data as the visible text, not hard-coded.
7. Markup injected by JavaScript is supported by Google but should render reliably; prefer server-rendered output.

## Workflow
1. Fetch the rendered page; list existing markup (view source and rendered DOM).
2. Inventory visible facts; choose types ([type-selection.md](references/type-selection.md)).
3. Draft JSON-LD from [templates.md](references/templates.md), replacing placeholders only with page-visible facts; unknown optional fields are removed.
4. Validate with Google's Rich Results Test (feature eligibility) and the Schema Markup Validator (schema.org syntax); fix errors, review warnings, record the result honestly (a pass is eligibility, not appearance).
5. Provide injection instructions for the platform; list conflicts to remove.
6. After authorized deployment, recheck via URL inspection/Search Console reports; allow days for recrawl.

## Outputs
Per page: chosen types with reasons, ready-to-review JSON-LD, validation status (tool, date, result, warnings), conflicts found, injection location, and facts still needed from the owner.

## Authorization boundaries
Read-only by default. Do not edit themes, templates, tags, apps, CMS fields or live pages, deploy markup, change robots or settings, sign in to accounts or Search Console, or publish unless the user explicitly authorizes the action and scope. Use only facts visible on the page or supplied by the user; label anything else as a question. Protect PII: no personal emails, phones, home addresses or private customer data in markup unless already public on the page for that purpose and the person consents. Templates contain placeholders only (example.com); never ship placeholders.
