# Refresh, merge, redirect and prune decisions

Review pages with evidence: purpose, intent match, own performance data (if supplied), accuracy, freshness, links in, backlinks (if known), conversion contribution, overlap with other pages.

| Situation | Action |
|---|---|
| Right topic, outdated facts/images, declining or flat | Refresh: update facts, add original value, fix links, update date only when content truly changed |
| Two or more pages serve the same intent | Merge into the stronger URL; 301 the others (needs authorization; see site-links skill) |
| Wrong format for intent | Rebuild in the right format or retarget the page |
| Thin page, no unique value, no links, no traffic, no purpose | Remove or noindex; return 404/410 if no replacement; do not mass-redirect to unrelated pages |
| Has value for users but not for search (utility, policy, login) | Keep; consider noindex |
| Has backlinks or steady referral use, topic gone | Redirect to the closest relevant page, else keep or 410 |
| Seasonal or event page | Keep and update annually on the same URL where possible |
| Brand-new page <months old | Wait; judge after a meaningful window |

## Rules
- Decide per page, not by a blanket rule (age or word count alone is not a reason).
- Do not delete content just because it lacks traffic if it serves customers or support.
- A changed date without changed content misleads readers.
- Record the decision, evidence, owner, date and how to revert. Implementation is separate and needs explicit authorization.
