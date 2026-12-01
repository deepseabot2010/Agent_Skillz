# AI crawler decision table

Verified 2026-12-01 from the vendor pages cited; recheck before relying (names, purposes and behaviors change). Each row is independent: choose per purpose. "Training" = used to develop/improve generative models. A Disallow only applies to compliant crawlers and to future access.

| Bot / token | Operator | Documented purpose | Obeys robots.txt (as documented) | Typical stance if owner wants AI discovery but not training | Source |
| --- | --- | --- | --- | --- | --- |
| GPTBot | OpenAI | Crawls content that may be used to train generative models | Yes | Disallow if training is not wanted | https://developers.openai.com/api/docs/bots |
| OAI-SearchBot | OpenAI | Surfaces sites in ChatGPT search features (not used for training per vendor page: confirm wording) | Yes; changes can take about 24 hours | Allow | same |
| ChatGPT-User | OpenAI | Fetches pages when a user or custom GPT action triggers it; not automatic crawling | Vendor notes user-initiated actions may not follow robots rules; does not determine Search eligibility | Allow (robots may not govern it) | same |
| ClaudeBot | Anthropic | Collects web content that may contribute to training | Yes (supports Crawl-delay extension) | Disallow if training is not wanted | https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler |
| Claude-SearchBot | Anthropic | Improves search result quality and relevance | Yes | Allow | same |
| Claude-User | Anthropic | Fetches when users ask Claude questions needing the web | Yes | Allow | same |
| PerplexityBot | Perplexity | Surfaces and links sites in Perplexity search; vendor says not used for foundation-model crawling | Yes | Allow | https://docs.perplexity.ai/guides/bots |
| Perplexity-User | Perplexity | Fetches pages during user requests | Vendor says generally ignores robots because user-requested | Allow (robots may not govern) | same |
| Google-Extended | Google | Control token for whether crawled content may train future Gemini models and be used for grounding in Gemini Apps / Vertex AI; no separate user agent; does not affect Google Search inclusion or ranking | Token in robots.txt | Disallow if training/grounding use is not wanted; Search unaffected | https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers |
| Googlebot | Google | Search crawling; AI features in Search rely on normal Search eligibility (indexed, snippet-eligible); no special files needed | Yes | Allow (do not block to opt out of AI features; use snippet controls such as `nosnippet` if needed, with search effects) | https://developers.google.com/search/docs/appearance/ai-features |
| Applebot | Apple | Powers Spotlight, Siri, Safari search features; data may also inform Apple AI answers/training per vendor | Yes (falls back to Googlebot rules if no Applebot rules) | Allow | https://support.apple.com/en-us/119829 |
| Applebot-Extended | Apple | Does not crawl; controls whether Applebot-collected data may be used to train Apple foundation models; pages can still appear in Apple search | Token | Disallow if training is not wanted | same |
| CCBot | Common Crawl | Builds an open public crawl repository widely used as AI training data | Yes; identifies as CCBot/2.0; verify IPs via the published list | Owner decision; Disallow if open-corpus inclusion is unwanted | https://commoncrawl.org/ccbot |
| Bingbot | Microsoft | Bing search crawler; Bing results feed Copilot and other assistants (not verified from a primary page in this session) | Yes | Allow for search visibility; check Bing Webmaster documentation for snippet/AI controls | https://www.bing.com/webmasters/ (primary crawler page returned no usable text; recheck) |

Notes
- Google announced intent to support an AIPREF training signal in early 2027 (per the Google-Extended documentation read on the verification date); not yet supported.
- OpenAI also documents OAI-AdsBot for checking ad landing pages; irrelevant unless the owner runs ChatGPT ads.
- Other AI crawlers exist (for example from other model or search vendors). Do not guess tokens; read the vendor's page first, and ask the owner if none is found.
- Cloudflare-style CDN or WAF bot rules can block bots before robots.txt is read; check those layers when a bot is reportedly absent.

## Example robots.txt (for review only; do not deploy without authorization)
```
# Allow search and user-triggered AI access, opt out of training
User-agent: OAI-SearchBot
User-agent: ChatGPT-User
User-agent: Claude-SearchBot
User-agent: Claude-User
User-agent: PerplexityBot
Allow: /

User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
User-agent: Applebot-Extended
User-agent: CCBot
Disallow: /
```
Group semantics: a blank line ends a group; compliant bots obey the most specific matching group. Never disallow `/` for Googlebot or Bingbot unless the owner wants to leave that search engine. Keep existing sitemap and other rules; merge rather than overwrite.
