---
name: dawg-bug-fix
description: Use when asked to fix a reported bug or prevent a regression. Trace the cause in a dawg-plan FIX plan and verify the correction with project lint rules and focused behavior checks where supported.
---

# Dawg Bug Fix

Follow [dawg-plan](../dawg-plan/SKILL.md) once. Pass these instructions to its
planner, reviewers, implementer and any required independent test workers.
In T3, both test workers check the corrected candidate and report findings
without applying fixes or replaying destructive setup. Keep the
selected project scope in the mapped task worktree. Create or resume its
`.dawgy/dwag-plan/FIX_<PLAN_NAME>/PLAN.md` and `verifications/` only after Git
preflight. For a continuation, verify the bug, scope, branch, worktree and
current evidence match before reusing the plan.

## Plan the diagnosis and prevention

Record the smallest reproducer, inputs, expected behavior and actual symptom
or precise reproduction blocker. Trace the failing path to its cause with
evidence. Identify the smallest correction and a nearby valid case to protect.

For runtime symptoms, use the [real workflow](../dawg-plan/references/runtime-verification.md)
as the reproducer. Repeat the same steps from equivalent fixture state after
the fix. Keep both observations in the symptom entry.

Alongside dawg-plan's required project checks, assess both options independently.

- **Static pattern.** Identify the project lint or static rule that detects
  the cause. Reuse it where possible. If needed and authorized, plan a narrow
  rule change in existing tooling. Check the broken example and a valid
  neighbor for false positives. Avoid duplicate rules, broad rollouts and
  new lint frameworks.
- **Runtime behavior.** Reuse a test that exposes the specific failure or
  add a focused case in the existing suite. For example, assert the record
  count after a retry even when lint passes.

Verify that the project's usual lint or test command for the affected scope
runs each new rule or test.

For each unsupported option, explain why, choose the strongest available
alternative and record residual risk. Keep a repeatable manual symptom check
where possible even if neither option applies.

Give the symptom and each selected check separate entries in
`verifications/verification.md`. Specify the mapped working directory, inputs,
command or manual steps, exact broken outcome and corrected outcome for each.
If a particular before-fix probe is genuinely infeasible, have reviewers assess
the reason, alternative evidence, remaining risk and safe after-check for that
item alone. Keep the fix blocked if the cause or how to verify success is unclear.

## Establish the failure before correcting it

Require current dawg-plan readiness, including author and required independent
TLC runs and semantic review. Stop at the reviewed plan for planning-only work.

With implementation authority, prepare any planned rules or tests and run each
feasible probe against the broken behavior before patching it. Save inputs,
commands, outputs and manual observations in the same plan. One run can cover
multiple entries only when each expected outcome is visible. Credit only the
specified symptom, diagnostic or assertion. Record a reviewed limitation as
such, never as an observed failure.

A missing prerequisite, crash of the checking tool, wrong diagnostic or
unexpectedly passing test holds the fix. Preserve partial evidence and follow
[recovery](../dawg-plan/references/recovery-loop.md). Never convert a failed
required probe into a limitation. Apply the minimal fix only when every
before-fix entry has its expected evidence or reviewed limitation.

## Verify the correction

Repeat the symptom check and every selected check, including the safe
after-check for any limited probe. Run all applicable project checks, including
lint and static checks. Report exactly which checks caught the defect and
what remains uncovered.

At either stage log unexpected results in `verifications/failures.md`. Diagnose,
repair or restore prerequisites, and rerun failed and affected checks. Continue
independent work while blocked. Refresh stale evidence, including the broken
case if its inputs changed. If the diagnosis or design changes materially,
pause, revoke readiness and invalidate prior results. Reassess both options in
the same plan. Repeat author and reviewer TLC runs and obtain fresh independent
approval before resuming.

Require all current after-checks to pass and all issues to be resolved before
claiming verification. Return evidence to the dawg-plan coordinator for its
delivery audit, respecting any commit or push limits.
