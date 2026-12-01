# Report templates

## Page inventory
| URL | Type | Topic | Status | Indexable | In sitemap | Depth | Inbound | Outbound | Notes |

## Findings (use for every issue)
| ID | Finding | Evidence (URLs, counts, date checked) | Impact | Fix | Priority | Authorized to change? | Status |

## Redirect map
| Old URL | New URL | Type (permanent/temporary) | Reason | Date | Owner | Verified (final status, hops) |

## Hub/cluster map
Hub: /topic/ -> /topic/sub-a/, /topic/sub-b/ ... each sibling links back and to 2+ relevant siblings.

## Monitoring checklist
- On deploy: internal link check on changed templates and content.
- Monthly: 404s and redirects from logs/search console; top-linked broken targets.
- Quarterly: external links on important pages; orphan and depth review.
- After migration or URL change: full crawl, redirect verification, sitemap diff.

## Verification
After authorized changes, recrawl affected sources, confirm targets return 200 in one hop, confirm removed pages return 404/410, and record the date and method.
