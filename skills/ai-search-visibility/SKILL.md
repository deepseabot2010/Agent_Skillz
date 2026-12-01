---
name: ai-search-visibility
description: Improve and honestly measure how a site and brand appear in AI search and assistants (AEO/GEO) - AI crawler robots.txt decisions (GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot, Claude-User, PerplexityBot, Google-Extended, Applebot-Extended, CCBot, Bingbot), llms.txt, answerable page structure, entity consistency, and measurement without fabricated AI answers.
---

# AI Search Visibility (AEO / GEO)

Goal: let the right AI systems access accurate, quotable, server-rendered facts about the site and entity, while respecting the owner's policy on training use. No tactic guarantees citations or recommendations; AI answers vary by prompt, model, location and time.

## Inputs
- Site URL(s), the entity (organization, product, person) and its canonical facts; competitors or categories only if the owner supplies them.
- Owner policy: allow/deny AI training, allow/deny AI search and user-triggered retrieval, any licensing or privacy constraints.
- Access: public site only by default; server logs, analytics or robots access only if provided.
- Platform/CMS ([platform-notes.md](references/platform-notes.md)).

## Decision rules
1. **Separate three bot purposes**: training/model improvement, search indexing/citation, and user-triggered fetches. Allowing one does not allow another; vendors document them separately. Use [bot-decision-table.md](references/bot-decision-table.md). Training opt-out signals future use only; it does not remove past data.
2. **Policy before robots.txt.** Ask the owner which purposes to allow. Common stances: allow search + user fetchers, decide training separately. Blocking search/user bots reduces visibility in those products.
3. **robots.txt is advisory.** Compliant crawlers follow it; some user-triggered fetchers may not (vendors say so). Use authentication or server rules for content that must be private. Verify claimed bots by published IP ranges where vendors provide them, since user-agents can be spoofed.
4. **Ordinary search first.** Google states AI features in Search need no special files, schema or AI text files; pages must be indexed and snippet-eligible. Fundamentals (crawlable, indexable, fast, helpful content, accurate structured data) come before anything AI-specific.
5. **llms.txt is optional and unproven.** It is a community proposal, not a standard; Google's AI-features guidance says new machine-readable or AI text files are unnecessary. Create one only if the owner wants it, keep it factual and aligned with visible pages, and never use it to hide or contradict site content. See [llms-txt.md](references/llms-txt.md).
6. **Answerability**: lead pages with a concise, quotable answer; use descriptive headings that mirror real questions, tables/lists for comparisons, dated facts, named authors and sources, and content present in server-rendered HTML. See [answerability-and-entities.md](references/answerability-and-entities.md).
7. **Entity consistency**: the same name, description, address, founding facts, logo and official profile links across the site, structured data and third-party profiles the owner controls. Do not create fake profiles, reviews or mentions.
8. **Measure honestly** ([measurement.md](references/measurement.md)): record real prompts, products, dates and verbatim outputs; repeat runs; report variance. Never write an imagined AI answer as an observation. If you cannot query a system, say so and supply a test plan instead.

## Workflow
1. Clarify owner policy and scope. 2. Read current robots.txt, sitemap, llms.txt (if any), rendered key pages; note what bots can reach. 3. Build the per-bot recommendation from the decision table, citing documentation dates. 4. Audit answerability/entity items with [checklist.md](references/checklist.md). 5. Propose changes ordered by impact and effort; give exact robots.txt text for review only. 6. Provide a measurement plan and baseline using real, logged observations.

## Outputs
Bot policy table (bot, purpose, recommended action, rationale, evidence date); llms.txt recommendation; page-level answerability fixes; entity-consistency gaps; measurement plan or logged baseline; list of unknowns.

## Authorization boundaries
Read-only by default. Do not edit robots.txt, llms.txt, server/CDN/firewall rules, theme or CMS content, profiles, or listings; do not sign in to analytics, Search Console, platforms or AI products' accounts; and do not publish or submit anything without explicit authorization and scope. Public-page fetches and public AI queries the user asks for are fine; record them accurately. Use only verified page facts, never invent reviews, mentions, statistics or AI outputs, and protect PII. Do not attempt to evade a site's robots or access controls.
