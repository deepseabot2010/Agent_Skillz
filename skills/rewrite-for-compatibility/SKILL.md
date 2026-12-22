---
name: rewrite-for-compatibility
description: Rebuild, port, replace, or modernize an existing product or artifact while matching the features, behavior, appearance, or interfaces people rely on. Use for source-informed rewrites, drop-in replacements, fidelity work, and deliberate improvements that need regression checks.
---

# Rewrite for Compatibility

Carry the requested rewrite through implementation and evidence-backed acceptance. A request for an explanation or plan alone calls for that deliverable. The original defines compatibility where applicable. A separate requirement or authoritative reference defines a requested correction. Prefer reversible local work and preserve originals, existing user changes, and recovery paths.

## Establish the target

1. Resolve the original, the replacement scope, the intended improvements, and the deliverables from the request and workspace. Pin reference revisions or fingerprints as appropriate. Inspect governing project instructions and source, asset, and distribution permissions. Use authorized reference material. Account for reused code and assets and carry applicable notices. Keep reference input and the replacement identifiable throughout.
2. Build a compatibility contract for the surfaces that matter. Mark each as **match exactly**, **match within a measured tolerance**, **change deliberately**, or **out of scope**. Define the evidence and pass criterion for each material deliverable. Preserve consequential undocumented behavior and old data. For ambiguous, reversible choices, use evidence and state the assumption. If the original contradicts authoritative facts or an explicit requirement, record and test the correction.
3. Exercise representative baseline behavior through the original's normal entry points when authorized and feasible. Capture relevant reference outputs, cases, contexts, and known defects before changing them. When the baseline is unavailable or unreliable, triangulate from authorized evidence, continue work that can be verified, and mark confidence limits. Use [fidelity and acceptance](references/fidelity-and-acceptance.md) to choose checks for the target.

## Build, compare, repair, repeat

- Work in isolated writable copies, branches, or worktrees where useful. Implement complete slices through normal entry points, reuse proven components when permitted and useful, and keep existing consumers working. Choose the architecture that meets the contract. Separate intended changes from accidental deviations.
- For each slice, implement, run targeted checks, compare against the baseline, classify discrepancies, repair and rerun. Record evidence and pick the next unfinished requirement. Keep unmodified reference fixtures or a trusted independent expectation for checking changes. Close actionable review findings and rerun affected checks on the integrated revision.
- For substantial, interrupted, or long-running work, or when starting background jobs or workers, follow [execution and recovery](references/execution-and-recovery.md). Keep the active goal, checkpoint, and acceptance criteria across waits, compaction, or handoffs. Use native subagents for independent planning, scoped implementation, verification, or review when available and useful under the same reference-access and execution limits. Continue directly when delegation is unavailable.
- Take routine, reversible, in-scope steps without a confirmation loop. Ask when an essential input or authorization is missing, a material scope decision cannot safely be inferred, or a step introduces unapproved spend, sensitive access, external sharing, production mutation, destructive effects, or comparable risk. Reuse applicable existing authorization and continue independent work while waiting. A skill invocation grants no new external or security-sensitive authority. Apply host safety and permissions to the whole task, including reference inspection, testing, and delegation.

## Finish

Close out task-owned jobs and workers and verify their terminal state before reporting completion. Confirm any intentionally retained jobs and record how to resume or stop them. Verify the actual deliverable and its intended use, including the required build, export, import, migration, or packaging path. Check the full contract on the integrated result. Establish each improvement with separate evidence and retain accurate uncertainty when a check cannot run. Share the delivered version and location, evidence of what matched, intentional differences and assumptions, and material residual gaps or a specific blocker. Keep working while an authorized next step can close a required gap.
