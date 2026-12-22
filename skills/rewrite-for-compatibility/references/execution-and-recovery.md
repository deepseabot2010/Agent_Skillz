# Execution and recovery

## Keep one accountable lead

The lead owns scope, contract, integration, review closure, and the final decision. Split work only when independent tasks can make useful progress at the same time or a separate verification pass materially improves confidence. Typical assignments are read-only baseline discovery, a scoped implementation slice, and independent acceptance checking. Avoid parallel writes to the same files, shared fixtures, or live state. Give each writer an isolated branch, worktree, or clearly disjoint paths. Use a single writer for shared integration and checkpoint updates.

Check the current host's agent capabilities, limits, and applicable model-selection rules. Use the least expensive suitable option the user and runtime already allow when choice is available. Routine inventory or bounded tests suit a fast model. Integration and subtle compatibility decisions merit a stronger model or deeper reasoning when available and warranted. Inherit the default where selection is restricted. Keep agent count proportional to ready independent work and available budget. Use native tools and avoid extra providers, paid capacity, or persistent workers without authority.

Give each worker its goal, allowed input and write scope, dependency versions, required checks, expected evidence, and stop conditions. Share the minimum data, especially for independent verification. Ask for changed files or revision, commands and outcomes, discrepancies, and remaining blockers. Treat results as claims to reconcile. Inspect diffs and evidence and rerun critical checks at integration. Resume or reassign a blocked worker when useful. Lead workers should coordinate through the available native mechanisms, and parallel writers should have no overlapping ownership. Any nested delegation requires a concrete need and explicit authorization.

## Work while there is a safe next step

1. Find the smallest outstanding unit whose prerequisites are met. Start independent authorized work in parallel when beneficial.
2. Execute and observe actual results. Compare against the relevant criterion. Record the evidence, discrepancy, and action taken.
3. Repair and verify the affected scope. A repeated failure without new evidence calls for diagnosis, a different safe approach, or a narrower controlled reproduction. Back off for transient failures and respect native rate, retry, and resource limits.
4. Checkpoint at material changes, before expected interruption, and before and after effectful steps that could duplicate on retry. Reconcile observed state and stable IDs before reissuing any ambiguous effectful operation. Preserve completed work and continue independent units when a dependency blocks one.
5. Repeat until required checks pass, the user stops, or remaining requirements cannot advance within the present authority or runtime. Record the actual blocker and exact resumable next action. Treat progress updates, launch success, and worker completion as intermediate signals.

## Checkpoint and resume

Prefer the workspace's existing task state. If none exists and work spans sessions, keep a single small file outside deliverables or under the project's established work-state location. Exclude credentials, sensitive raw data, and clearance-dependent content. Record only what is necessary.

- Objective and completion condition
- Pinned reference, target revision, and work location
- Contract and evidence locations
- Done, ready, in-flight, and blocked items with stable identifiers and dependencies
- Integration owner and scoped agent assignments
- Owned job IDs or process identity, expected outputs, observed state, and cleanup dispositions when relevant
- Material assumptions, permissions or unresolved requests, and the exact next action
- Last update and latest checks on the integrated revision

Use the host's native goal, task, or job tools when they can preserve the authorized objective or long-running job. Monitor through completion when requested and supported, using event-driven waits or sensible polling with short interruptible periods. An active job is distinct from completed work. If the host cannot keep running after the turn ends, retain a checkpoint and state whether anything is genuinely running. Avoid duplicate schedulers, detached agent loops, or claims of background operation based solely on a skill file.

On resume, re-read the latest user direction, then verify the checkpoint against the current working tree, reference, and jobs. Reconnect to valid work and reconcile uncertain effects before retrying. Revalidate affected conclusions if the reference or deliverable changed. Resume the next ready unit and use the original completion conditions unless the user changed them.

## Close out processes and workers

Apply this to background commands, test servers, subprocess trees, native subagents, and external jobs the task starts. Ordinary foreground commands need no separate inventory if the runner confirms exit and no descendants were expected.

1. **Track ownership at launch.** Prefer a scoped runner that can list and stop the full job, such as a native job handle, isolated process group, container, or test-service fixture. Record the handle, intended lifetime, expected outputs, and how to stop it. Where only OS process inspection is available, capture a PID plus start time and enough parent, group, or executable context to distinguish it after a restart. Account for children that can outlive their launcher. Keep temporary resources specific to the run.
2. **Inspect before cleanup.** At resumption and closeout, compare the tracked work with current native status and expected outputs. Look for lingering descendants and task-owned listeners, locks, or temporary resources when applicable. Determine whether the job exited, is progressing, is stuck, or must stay active under the user's instructions. An unchanged log or a stale checkpoint alone cannot establish ownership or justify stopping a process.
3. **Stop only confirmed task-owned work that should end.** Let necessary jobs finish, collect their result and logs, and use graceful shutdown or native cancellation for unneeded jobs. Wait for exit or a terminal response within a reasonable bound. If it stalls, revalidate ownership and escalate only within scope to the confirmed job or its isolated group. Leave unknown, pre-existing, shared, production, and intentionally retained work alone. Avoid broad process-name matches or machine-wide cleanup. Remove run-owned temporary locks or state only after confirming no active owner requires them.
4. **Verify and record the result.** Confirm the terminal status and, where applicable, that owned children and temporary listeners are gone, results are collected, and all scoped writers are finished before removing their workspaces. Reap local child processes when the runner supports it. A finished parent or agent response alone does not prove a child job stopped. Report confirmed shutdown, intentionally retained jobs with a resume or stop route, and any unresolved remnant or missing visibility. Keep the checkpoint and logs needed to investigate unresolved items.
