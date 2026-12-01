# Measuring AI visibility honestly

## Rules
- Only report outputs you actually observed from a named product, on a date, with the exact prompt. Quote or screenshot verbatim; never paraphrase into a made-up answer or invent a "typical" response.
- If you cannot access the AI product (login, region, cost), say so and deliver the prompt set and logging template instead.
- Results vary by model/version, location, personalization, retrieval and time. Run each prompt several times across days; report presence rate and range, not single results. Do not compute a precise "score" from small samples.
- Do not claim causality between a change and mentions without a before/after log and caveats.
- Keep logins, personal data and account details out of logs.

## Prompt set
Group prompts by intent: category discovery ("best ... for ..."), comparison, brand/entity lookups ("what is X"), problem-solving, local/service. Owner supplies or approves the set; include branded and unbranded prompts and the competitors the owner names.

## Log template
| Date | Product and mode (search on/off) | Location/language | Prompt (exact) | Entity mentioned? | Position/context | Cited URLs | Accurate? (vs entity facts) | Notes |
Keep raw output in a file outside the shared library.

## Other evidence (only with access the owner grants)
- Server/CDN logs: requests by AI bot user-agents (verify against vendor IP lists; user-agents can be spoofed), status codes, blocked requests; confirms access, not citation.
- Analytics: referral sessions from AI products' domains; incomplete because many answers produce no click and referrers may be stripped.
- Search Console/Bing Webmaster: indexing, impressions for related queries; Google does not report AI Mode/AI Overviews separately from Search totals in this skill's sources (recheck).
- Third-party tracking tools are optional; state their method and sample size before relying on their numbers.

## Reporting
Baseline table, changes made (dated), re-test results, variance, and a plain statement of what is unknown.
