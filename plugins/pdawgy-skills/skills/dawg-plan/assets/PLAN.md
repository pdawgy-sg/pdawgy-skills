# <FIX|FEATURE>: <Plan name>

Status: DRAFT | BLOCKED | READY | IMPLEMENTING | VERIFIED
Project root: <mapped project path inside task worktree>
Plan revision: <revision/date; update after material changes>
Execution host and evidence: <T3 (direct delegation and current parentThreadId), native Codex or Claude Code; trusted runtime context, ask if unknown>
Review tier and rationale: <small or large; impact/complexity/risk, not file count>
Planner and implementer: <T3 gpt-6.3-astra/high author and gpt-6.3-astra/medium implementer; Codex gpt-6.3-astra/high planner and gpt-6.3-astra/medium implementer; Claude Code pinned Opus 5.5/xhigh planner and Opus 5.5/xhigh implementer; distinct contexts; dispatch implementer only after ready and authorized>
Required reviewers: <Codex gpt-6.2-sol/high only for small; add separate gpt-6.3-astra/high for large; Claude Code Fable 5.2/high only for small; add separate Opus 5.5/high for large; T3 claude-opus-5-6/high only for small, add separate gpt-6.3-astra/high for large, uncertain or escalated work>
Phase identity evidence: <requested model/effort, worker context and dispatch evidence; available effective model/effort evidence, overrides and any metadata limits>
T3 only: <link permanent child/slot history and exact effective targets in checklist. Require independent gpt-6.3-astra/medium and claude-opus-5-6/medium tests on the same authorized implementation at either size>
Source repository root: <original checkout>
Selected target-relative path: <scope inside repository, or .>
Worktree repository root: <linked task worktree>
Base commit and task branch: <revision; codex/feature/... or codex/fix/...>
Remote and task destination branch: <chosen remote; same task branch name>
Delivery snapshot: PLANNING ONLY | PENDING | COMMITTED | PUSHED | BLOCKED
Final delivery receipt: <chat handoff; not a self-referential tracked receipt>

## Intent and scope

- User outcome and confirmed decisions: <concrete goal>
- Current behavior: <observed baseline; reproduction for a fix>
- Desired behavior: <observable change>
- Scope, constraints, and exclusions: <boundaries>
- Assumptions: <low-impact choices and their rationale>
- Open questions or blockers: <unresolved material decisions; none when ready>

## Acceptance criteria

| ID | Observable success condition | Verification IDs |
| --- | --- | --- |
| AC1 | <specific result> | V1 |

## State machine

Replace the illustrative states with the feature's actual behavior. Include
relevant failure and recovery transitions. Show the completed diagram in chat.

```mermaid
stateDiagram-v2
    [*] --> Input: TR1 receive input
    Input --> Accepted: TR2 valid input / apply effect
    Input --> Rejected: TR3 invalid input / explain error
    Accepted --> [*]: TR4 finish
    Rejected --> [*]: TR5 finish
```

| Transition | From → to | Trigger / guard / effect | Verification IDs |
| --- | --- | --- | --- |
| TR1 | <states> | <observable behavior> | V1 |

Invariants: <properties that must hold across transitions and how they are checked>

## TLA+ specification and results

- Module/configuration/imported dependencies: <paths under verifications/tla/>
- Current model identity: <revision and content hashes of every effective input>
- Abstraction, finite domains/constants and assumptions: <explicit checked scope>
- Safety and applicable temporal properties: <names; fairness; deadlock settings;
  state explicitly when no liveness property is checked>
- Omissions and implementation correspondence: <what the model excludes and
  concrete checks that still cover those requirements>

| Acceptance / transition IDs | TLA action / property | Configuration / verification |
| --- | --- | --- |
| AC1 / TR1 | <actual behavior, not a generic planning process> | <config; check ID> |

| Agent | Tool/input identity | Actual command and run evidence | Result / states / scope |
| --- | --- | --- | --- |
| Author (Codex or T3 gpt-6.3-astra/high or Claude Code Opus 5.5/xhigh planner) | <current hashes/version> | <verifications/tla/runs/...> | <not run or actual> |
| Primary host reviewer | <same final inputs; requested/effective model+effort> | <own independent run> | <not run or actual> |
| Second reviewer (large only) | <same final inputs; actual identity if required> | <own run or not required for small> | <actual or not required> |

Reachability/sensitivity: <evidence nominal paths are reachable; focused negative
or regression probe when useful; expected violations separate from required runs>.
Any material behavior/model/config/bound/assumption/fairness change invalidates
the author and all required reviewer receipts and requires new executions plus
semantic review. Scope growth requires the large-tier set before readiness.

## Implementation tasks

### T1: <small deliverable>

- Deliverable and code locations: <specific change>
- Dependencies: <task IDs or none>
- Covers: <acceptance IDs, transition IDs, invariants>
- Verification: <verification IDs; exact command or concrete procedure>
- Expected result: <observable pass condition>
- Evidence: <relative path inside verifications/>
- Failure/recovery links: <F IDs and failed/affected checks; none if not observed>

Repeat for the smallest useful remaining tasks. Keep shared verification under
one ID when it proves multiple tasks or transitions.

## Verification scope

<Identify project guidance and reusable coverage. Map the smallest real path
and any relevant failure or recovery case to check IDs, or explain why direct
inspection suffices. For each performance claim include the agreed target,
metric, measurement boundaries and comparable baseline procedure.>

## Project lint and static checks

Summarize the applicable repository instructions, tooling/configuration and CI
inspected for this scope. Map each applicable check to its exact command and
worktree working directory in [the checklist](verifications/verification.md).
If none apply, explain why using the inspected sources. Record missing
prerequisites as blockers for the applicable checks.

## Independent design reviews

| Reviewer | Model / effort | Plan revision reviewed | Findings and disposition | Record |
| --- | --- | --- | --- | --- |
| Primary | <T3 claude-opus-5-6/high, Codex gpt-6.2-sol/high or Claude Fable 5.2/high; requested and available effective identity evidence> | <revision> | <pending or actual> | <verifications/t3/opus-review/... or verifications/design-review-sol.md or design-review-fable.md> |
| Second (large only) | <T3 gpt-6.3-astra/high, Codex gpt-6.3-astra/high or Claude Opus 5.5/high; requested and available effective identity evidence> | <revision if required> | <actual or not required for small> | <verifications/t3/astra-review/... or verifications/design-review-astra.md or design-review-opus.md when required> |

Readiness: <author and every tier-required reviewer independently completed TLC
on current inputs; all required semantic reviews approved; findings resolved;
additional host reviewer explicitly not required for small work; no fabricated run;
unknown/changed host or wrong-provider receipts cannot bypass readiness>

## Verification and handoff

Checklist: [verifications/verification.md](verifications/verification.md)
Failure register: [verifications/failures.md](verifications/failures.md)

- Implementation authorization: <planning only, or existing user authorization>
- Coordinator handoff: <ready revision and evidence delivered to the authorized
  implementer, or plan-only handoff. Return material design gaps to the planner
  and required independent reviewers through the coordinator.>
- Completion rule: all required checks passed with evidence; all tier-required design reviews
  and TLA+ runs cover the final design/inputs. Bounded model checking does not
  replace implementation tests. Authorized implementation also requires a scoped
  Conventional Commit and confirmed task-branch push unless the user limits
  delivery. Design approval alone does not prove implementation or delivery.
- Current result: <plan readiness, execution status, outstanding limitations>
- Green checkpoint: <phase; required passes on current inputs; unresolved F IDs;
  diagnose/repair/rerun until issue exit criteria pass; retain failed history>
- Delivery checks: <entire index/staged scope, complete created commit delta,
  tested source match, remote/task branch, required CI, and blockers>
- Keep committed evidence as a pre-delivery snapshot; report the final commit/OID
  receipt in chat without modifying the verified source or chasing its own hash.
