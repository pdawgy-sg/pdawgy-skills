# Explicit app maintenance

Use only the requested activities. Read scoped guidance, existing checks and
known failures. Identify the target revision, working directory, environment
and expected behavior. Keep disposable runs and redacted evidence separate
from user data. If the target or permission is unclear, resolve it before
acting. A planning-only request stops at the reviewed plan.

For fixes or refactors, follow [dawg-plan](../../dawg-plan/SKILL.md) once.
Use its mapped project, reviewed scope, readiness and implementation authority
before changing code or tests. Reuse a matching worktree, plan and verification
ledger. A worker returns material scope or design changes to the coordinator
for renewed planning and review. Never start nested planning or delivery.

## Fuzz a local workflow

- Choose a [supported path](../../dawg-plan/references/runtime-verification.md)
  through the app using existing project tools. Establish a known-good case,
  a documented rejection where applicable and observable expectations including persistent
  state. Use synthetic inputs, isolated local dependencies and a disposable
  fixture. If safe setup or reset is unavailable, report the gap. Never fall
  back to production, live services or destructive actions.
- Set a seed, case count, input size limits, per-case timeout and total time
  budget including replay. Reset to the same starting state for each case.
  Vary valid examples around boundaries, missing values, formats or action
  order. Run the cases and compare outputs and state with the contract.
  Expected validation failures are normal. Stop at the budget, unsafe effects
  or an unexpected result such as a crash, timeout or wrong answer.
- Save the seed, case index, sanitized concrete input or action sequence,
  command, setup/reset steps, limits, expected result, actual output and exit
  or timeout. Replay the same case from clean state within the safety limits.
  Preserve the original if reducing it. Report unreproduced anomalies or
  incomplete coverage explicitly. Restore the fixture after checking.
- Hand confirmed product defects and their reproducer to the coordinator for
  [dawg-bug-fix](../../dawg-bug-fix/SKILL.md). Reuse a matching fix plan and
  evidence where valid. Discovery alone grants no repair authority. Keep
  findings open until the original symptom and regression checks pass.

## Remove proven dead code

Trace candidates from entry points and callers. Check exports and external
consumers, configuration, registration, dynamic lookup, generated references,
build variants and import-time side effects. A search miss or a coverage gap
alone proves nothing. Keep live or uncertain code and state why. If the scan
finds no candidate, report that result without proposing a deletion.

Show the exact paths, symbols and proposed diff with reachability evidence,
risks and checks. Require user approval covering that exact removal. A general
cleanup request is insufficient. Once approved and ready, remove only the
proven unused code. Recheck references, applicable build/static checks and
affected workflows, including surviving dynamic callers. A failed check holds
completion. Investigate and repair or safely restore only your change, then
recheck.

## Diagnose flaky tests

1. Set a bounded repeat count. Keep each attempt's command, seed, order,
   timing, concurrency, fixture state and outcome. Compare passing and failing
   runs, varying one condition at a time, including isolated and suite runs.
   If healthy, run the focused suite and report the observed bounds without
   changing tests. An unreproduced reported failure remains unresolved.
2. Trace the difference to test setup or product behavior. Route product
   defects through the same bug workflow. For an authorized test repair,
   correct the demonstrated cause, such as leaked state or a missing readiness
   signal. Preserve assertions and coverage. Never hide failures with skips,
   retries, arbitrary sleeps or looser expectations.
3. Repeat the affected conditions including the formerly failing order for
   multiple consecutive passes, then run the focused suite. A single success
   cannot close the issue. Reopen on recurrence or a failing suite.

Return to the [documentation and reporting steps](../SKILL.md) within the
original scope. Follow [recovery](../../dawg-plan/references/recovery-loop.md)
for failed required checks. Preserve attempts, repair within authority and
rerun affected checks. Continue independent safe work while blocked and name
the missing prerequisite. Keep inspection findings separate from repairs.
