# Feature status (Google Search), verified 2026-12-01, recheck before relying

| Item | Status | Source |
| --- | --- | --- |
| FAQ rich results | The documentation page states the feature no longer appears in Google Search from 2026-05-07 and the guide was later removed; treat FAQPage markup as not producing a Google rich result. Existing markup may stay valid schema.org for other consumers. | https://developers.google.com/search/docs/appearance/structured-data/faqpage (page content as fetched on the verification date) |
| HowTo rich results | Retired: reduced to desktop-only in August 2023 and then removed; HowTo does not appear in the current features gallery. | https://developers.google.com/search/blog/2023/08/howto-faq-changes and https://developers.google.com/search/docs/appearance/structured-data/search-gallery |
| Sitelinks search box (WebSite + SearchAction) | Retired in 2024; markup is harmless but unused by that feature. WebSite markup for site names remains supported (required: `name`, `url`). | https://developers.google.com/search/blog/2024/10/sitelinks-search-box and https://developers.google.com/search/docs/appearance/site-names |
| Q&A, Education Q&A | Listed in the features gallery (for forum-style content with user answers), not for site-authored FAQs. | gallery URL above |
| Generative AI features in Google Search | No special schema is required; pages must be indexed and snippet-eligible; markup should match visible text. | https://developers.google.com/search/docs/appearance/ai-features |

Gallery features currently listed (24, per the fetch): Article, Breadcrumb, Carousel, Course list, Dataset, Discussion forum, Education Q&A, Employer aggregate rating, Event, Image metadata, Job posting, Local business, Math solver, Movie, Organization, Product, Profile page, Q&A, Recipe, Review snippet, Software app, Speakable, Subscription and paywalled content, Vacation rental, Video. The list changes; reread the gallery (https://developers.google.com/search/docs/appearance/structured-data/search-gallery) before advising.

Practical advice
- Do not add FAQPage/HowTo expecting Google rich results. Keep the visible Q&A or steps on the page for users; markup is optional.
- Do not remove working valid markup in a rush; Google has said unsupported markup does not cause problems for Search, but removal is a reasonable cleanup when it adds weight or conflicts.
- Other search engines and tools may read schema.org types differently; treat them as secondary and verify per consumer.
