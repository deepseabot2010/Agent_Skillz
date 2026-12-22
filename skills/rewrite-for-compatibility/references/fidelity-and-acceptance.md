# Fidelity and acceptance

## Reference and contract

Use the smallest set of checks that can credibly cover the requested outcome. A small change may need an in-session contract and existing tests. A complex replacement benefits from durable case IDs and a short table with these columns.

| ID | Surface and supported context | Policy | Baseline or authority | Pass criterion | Result and evidence |
| --- | --- | --- | --- | --- | --- |

Order evidence by the question being answered. The pinned original demonstrates observed behavior in the observed environment. A standard, approved design, labeled truth data, or explicit owner decision may define intended behavior. When evidence conflicts, record the decision and test the intended result. Track exact source, build, data, configuration, rendering, and target version when a comparison depends on them. Use sanitized representative fixtures, generated test users, or isolated test systems for repeatable observations.

Establish a meaningful control. Run baseline checks against the original where practical, show that comparators detect a known discrepancy, and use some fresh or held-out cases for final verification. Pin or record clocks, set random seeds, or repeat measurements as warranted. Normalize only documented noise, such as volatile session IDs, while retaining meaningful metadata and field presence. Distinguish test failures, known baseline failures, environmental failures, and checks that were skipped. Update a baseline when the contract intentionally changes and retain the old evidence.

## Choose applicable checks

- **Behavior and interfaces** — Exercise the ordinary public paths with supported inputs and boundary cases. Check state transitions, defaults, errors, ordering, version negotiation, serialization, output and side effects, and retry behavior where callers depend on it. Run integrations or representative consumers against the replacement. Include any quirks explicitly relied on by users.
- **Appearance and interaction** — Match the allowed reference at useful sizes and states. Compare layout, assets, typography, colors, interactions, responsive behavior, timing, focus, and keyboard/accessibility behavior as applicable. Capture screenshots or video under comparable conditions and inspect actual differences at the intended viewing size. One screenshot or an aggregate pixel score cannot verify a workflow. For generated or rendered materials, check the actual exported artifact, required dimensions or formats, and intended playback or presentation.
- **Data and migration** — Test representative old versions and malformed or partial inputs. Use disposable copies to verify upgrades, consistency checks or round trips, restart/retry, and recovery. For stateful work, test relevant concurrent or partial-failure scenarios and validate the cutover and rollback path before authorized production execution.
- **Correctness and quality improvements** — Use an expectation independent of the legacy output, such as labeled fixtures or a documented requirement. Measure improvements under repeatable comparable conditions. For performance, choose relevant workloads and resource metrics, record the environment, and separate cold and warm runs if meaningful. Keep claims proportional to coverage, input populations, and measurement variability.
- **Delivery and interoperability** — Verify the real distribution or export from a clean consumer environment when practical. Inspect what it actually contains and confirm install, launch, integration, or playback through the intended path. Record restricted or unavailable targets as unverified.

For a consequential change, a small evidence bundle should identify the reference and delivered versions, relevant comparison and regression results, intentional divergences, migration or rollback when applicable, and remaining gaps. A critical mismatch is open until repaired, demonstrated to be expected under the contract, or resolved by the user.
