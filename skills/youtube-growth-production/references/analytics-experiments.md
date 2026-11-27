# Metrics and experiments

Use `performance-review.json` and `metric-observations.json`. Capture timestamp/time zone, actual and requested windows, source/export, video age, format, traffic surface/filter, units, reporting state and current metric definition/denominator/effective date. Keep the raw evidence/field mapping. Navigation changes; use visible controls, not an assumed old Analytics layout.

Missing is not zero. 0.0% CTR with zero processed impressions is not evidence of a failed thumbnail. Realtime estimates, processed reports and public counters may differ because of lag, filtering and definitions. Preserve each observation; don't invent a reconciled total. Record suppressed/Not enough data explicitly.

Consult current official sources before comparing public starts, engaged views, co-view estimates, AVD/APV and Shorts stayed-to-watch. Preserve the effective date and separate incompatible series. Check UI/API parity before joining them.

- Impressions/CTR: only eligible registered exposures. Don't reconstruct CTR as total views/impressions. External/end-screen views can be outside that denominator. Use the scoped platform metric or actual matching click numerator.
- Retention/AVD: identify view basis, absolute duration, percentage and video length. Compare similar format/intent/age and traffic sources, not a universal retention target. A spike can be replay, sharing, seeking or confusion; a dip can be skip/exit.
- Audience: total subscribers, gains, net change, monthly audience, returning and regular/casual viewers are distinct. Views aren't unique people.
- Conversion: subscriber gains per specified view basis is descriptive, not causal. End-screen rates need eligible element impressions. Sign-ups need verified web events/analytics and matching attribution/window; outbound clicks aren't sign-ups.

`scripts/analyze_metrics.py` validates normalized observations and computes explicitly scoped descriptive rates. It never fetches data, fills missing values, ranks videos or declares winners. Realtime/insufficient/unavailable records aren't turned into rates. Agent-supplied common-scope assertions are provenance, not independent proof. Never overwrite an earlier analysis.

Use `experiment-log.csv`. Before an authorized experiment, record hypothesis, one variable, asset/version, cohort/format/surface, baseline, primary metric, appropriate sample requirement, window, stopping/decision rule, guardrails and authority. Choose sample requirements based on traffic/variance; no fabricated statistical threshold for a new channel.

Use native concurrent title/thumbnail tests only when available and authorized. Read current tool eligibility, outcome metric and confidence label. Don't substitute CTR for watch-time share. Inconclusive is valid; tool absent means proposal. Sequential before/after changes confound audience/traffic/time/video age; label exploratory rather than causal. Don't keep changing variants while chasing sparse noise, or test an approved cover without permission.

Review after processing and at useful content ages (roughly a week/month can be proposed), not automatic schedules. If samples stay sparse, extend/defer or use qualitative review and the next focused video; don't repeatedly poll an empty report. Report what happened→reliability→possible meaning→one justified action, separating completed/recommended/owner decision. Operational failure isn't zero creative performance.

## Helper input and output

From the skill folder, run `python3 scripts/analyze_metrics.py <input.json> --out <new-output.json>`. Python 3.10+ and the standard library suffice. Start from metric-observations.json; fill real records before running. Exact ISO endpoints are required for processed observations. For other states, unknown endpoints may be null with a source period_label such as "Last 28 days"; do not invent dates. Partial or reversed windows are errors.

Metrics are finite nonnegative numbers or null; count fields are integers. Record definitions for each matching numerator/denominator and explicitly verify common scope before deriving rates. The helper preserves context, raw file SHA-256, semantic SHA-256 and source path; local paths in output can be sensitive. Keep outputs private. It refuses existing output files and never fetches data or performs external actions. Scope flags assert provenance; the helper cannot independently verify the source. Inspect platform-reported rates directly when matching click numerators are unavailable; never reverse-engineer clicks from rounded CTR.
