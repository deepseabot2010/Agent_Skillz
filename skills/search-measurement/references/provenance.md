# Provenance and licensing

This skill is original restructured work. No long passages from any source are reproduced.

## Adapted sources

1. **SearchFit SEO plugin** (seo-audit and technical-seo skills, seo-auditor agent, seo-check command). License: MIT. Copyright (c) 2026 SearchFit.ai. https://github.com/searchfit/searchfit-seo. Used only for the idea of a measurement-readiness checkpoint inside an audit; MIT requires that the copyright and permission notice accompany substantial portions; see the upstream LICENSE and this library's third-party notices.
2. **Anthropic "marketing" plugin, seo-audit skill.** License: Apache-2.0. Copyright held by its authors (Anthropic). Modified: only the notion of connecting analytics to validate keyword and traffic findings was reused, rewritten as vendor-neutral measurement guidance; connector placeholders and tool-specific instructions were removed.
3. **Google Search Central and Search Console / Analytics help documentation.** Search Central pages are published under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/); facts were restated in original words, cited by URL, with changes made (summarized and reorganized); no endorsement by Google is implied. Help-center pages (support.google.com) and Google tag platform docs were read for facts only and are cited, not reproduced; their licensing differs from Search Central, so no text was copied. Pages read 2026-12-01:
   - https://support.google.com/webmasters/answer/9008080 (verification)
   - https://support.google.com/webmasters/answer/7451001 (sitemaps report)
   - https://support.google.com/webmasters/answer/9012289 (URL Inspection)
   - https://support.google.com/webmasters/answer/7576553 (performance report)
   - https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops
   - https://support.google.com/analytics/answer/9267568 (key events)
   - https://support.google.com/analytics/answer/7667196 (data retention)
   - https://developers.google.com/tag-platform/security/guides/consent (Consent Mode)
4. **Owner-authored e-commerce analytics notes**, generalized to platform-neutral principles (source-of-truth reconciliation, deduplication, consent-first tracking); platform-specific content is confined to platform-notes.md.
5. Bing Webmaster Tools verification options were taken from https://www.bing.com/webmasters/help/add-and-verify-site-12184f8b (overview level only). Platform vendor pages cited in platform-notes.md are referenced by URL only.

## Summary of changes from sources

Restructured into setup, tracking/consent, reporting and attribution references; removed vendor-specific tooling and promotional content; generalized platform-specific analytics to neutral rules; added authorization boundaries, confidence labels, privacy rules and date-stamped volatile facts.

## License texts

Full license texts for the adapted third-party material travel with this skill:

- MIT License, Copyright (c) 2026 SearchFit.ai (searchfit-seo plugin): [licenses/searchfit-seo-MIT.txt](licenses/searchfit-seo-MIT.txt)
- Apache License 2.0 (Anthropic "marketing" plugin, seo-audit skill): [licenses/anthropic-marketing-plugin-Apache-2.0.txt](licenses/anthropic-marketing-plugin-Apache-2.0.txt). The adapted material was modified as described above.

Google Search Central documentation is cited as a fact source under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/); no Google documentation text is reproduced.
