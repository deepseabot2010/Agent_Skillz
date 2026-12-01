# Clustering, intent and page mapping

## Clean first
Lowercase, dedupe, fix typos, merge singular/plural and word-order variants, drop off-topic terms, keep the source column.

## Cluster criteria (strongest first)
1. **Shared results/intent**: the same page type would satisfy the searcher. When browsing is available, compare what ranks for two terms; heavy overlap suggests one page.
2. **Semantic equivalence**: synonyms and rephrasings.
3. **Modifier pattern**: best, how to, vs, for [audience], near [place], price, alternatives, problems.
Guideline sizes: a cluster is usually a handful to a dozen terms; split if two intents are mixed, merge if a cluster is a single thin variant.

## Intent types and default formats
| Intent | Signals | Default page |
|---|---|---|
| Informational | what, how, why, guide, examples | Guide, tutorial, glossary, FAQ |
| Commercial investigation | best, vs, review, alternatives, top | Comparison, buyer's guide, category page with guidance |
| Transactional | buy, price, order, coupon, near me | Product, category, service or booking page |
| Navigational | brand, login, specific site | Brand/home/support page |
| Local | near me, city, open now | Location page with real local information |
Mixed results pages mean mixed intent: choose the dominant intent or split the cluster.

## Rules
- Each cluster has one primary term (best intent fit, then volume if known) and supporting terms.
- One cluster, one URL. Comparison clusters, branded clusters and different locations are separate clusters.
- Questions fold into the page that answers them unless they warrant their own page by intent.
- Do not create separate pages for near-identical variants (plural, synonym, minor modifier).

## Mapping table
| Cluster | Primary term | Intent | Mapped URL (existing/new) | Action (create/update/merge/leave) | Source and date of metrics | Notes |

List unclustered orphans with the reason (too broad, off-topic, needs research, wrong intent for the site).

## Hierarchy
Pillar (broad topic, one page) > subtopic cluster pages > long-tail supporting pages. Plan internal links along this hierarchy (see the site-links skill if available; the rules are repeated in [roadmap.md](roadmap.md)).
