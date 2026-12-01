# AI search visibility checklist

Access
- [ ] robots.txt reachable (HTTP 200, plain text) and intentionally reflects policy per bot purpose
- [ ] No unintended WAF/CDN/firewall blocks of allowed bots (check logs if available)
- [ ] XML sitemap listed in robots.txt; key pages indexable (no stray `noindex`) and not behind login
- [ ] Key facts present in initial server-rendered HTML

Content
- [ ] Top pages open with a direct, quotable answer; headings mirror questions
- [ ] Comparison/spec data in tables; steps in lists; dates and units explicit
- [ ] Authors, sources and last-updated shown; claims cited
- [ ] No duplicate/thin pages competing for the same question

Entity
- [ ] Canonical entity facts page; consistent name/description across site and owned profiles
- [ ] Structured data matches visible facts (see the structured-data skill)
- [ ] Official profile links reciprocal where possible

Optional
- [ ] llms.txt decision recorded (create / skip) with reason

Measurement
- [ ] Prompt set approved; baseline logged with dates and exact outputs
- [ ] Re-test schedule and variance noted
