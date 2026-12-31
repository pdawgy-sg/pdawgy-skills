---
name: dawg-init
description: Initialize or improve a repository's coding-agent guidance using dawg-plan, shared Dawg coding standards, AGENTS.md, CLAUDE.md delegation, source-grounded architecture documentation, and local Dawg artifact ignore rules. Use when preparing an existing repository or new directory for coding agents.
---

# Dawg Init

Make the current project easier for coding agents to work in. Learn the project
first, preserve its valid standards, and make Dawg the shared workflow.

## Inspect before prescribing

Resolve the user's intended target directory. Inspect Git state when Git exists,
including staged, unstaged, and untracked work. Outside Git, ask the user to
initialize and wait before proceeding to planning or guidance writes, following
dawg-plan's Git prerequisite. Do not silently expand a subdirectory request to an entire
monorepo. Read applicable ancestor and nested instructions before proposing edits.

Inspect existing `AGENTS.md`, `CLAUDE.md`, `ARCHITECTURE.md`, README, manifests,
scripts, CI, representative source, and relevant tests. Look for scoped verification
guides and end-to-end tests to reuse in the plan. Identify actual language,
entry points, module boundaries, build/test commands, and established conventions.
Inspect enough code to understand the project; do not infer its architecture
from directory names alone. Preserve local work and nested instruction scope.

Ask focused questions about material missing intent, conflicting standards, or
unclear target boundaries. Resolve repository facts yourself. For an empty
directory, ask about the intended project when needed; do not choose a stack or
invent commands/components. Established facts do not need repeated confirmation.

## Run dawg-plan before initialization writes

Read and execute the bundled [dawg-plan workflow](../dawg-plan/SKILL.md) for the
initialization. Reuse a matching current plan when continuing the same task;
update it instead of creating a nested or duplicate plan. Include the intended
instruction changes, architecture work, local artifact ignore rules, and any
separately gated cleanup in its scope. Adopt its task worktree and mapped project
directory for all subsequent guidance/architecture changes and evidence. Preserve the selected target-relative
path: a subdirectory request maps into that same subdirectory inside the worktree,
not the worktree repository root. Re-read applicable scoped instructions there.
Save the plan, diagrams, checklist and evidence in that mapped project's
`.dawgy/dwag-plan/FEATURE_<PLAN_NAME>/` directory. Do not write back to the source
checkout. Handle unborn baselines and unrelated work through dawg-plan's workflow.

Use dawg-plan's host phase routing for this same initialization task. The
coordinator handles Git preflight, scoped worktree setup, clarifications, worker
handoffs, readiness and audited delivery. Check [T3](../dawg-plan/references/t3.md)
before native providers. In T3 use the Astra author and Opus 5.6/high review alone
for small work. Add independent Astra/high review for large, uncertain or
escalated work. In native Codex, assign planning and author
TLC to `gpt-6.3-astra`/high, independent review to `gpt-6.2-sol`/high only for
small work and add a separate `gpt-6.3-astra`/high reviewer for large work.
In Claude Code, use the pinned Opus 5.5/xhigh planner, Fable 5.2/high primary
reviewer and separate Opus 5.5/high reviewer for large work. Record host, tier
and rationale and apply dawg-plan's dispatch, identity and evidence rules.

After current author and reviewer TLC and semantic approvals establish readiness,
the authorized implementer makes and verifies guidance changes in the mapped
project. This is `gpt-6.3-astra`/medium in Codex and the pinned Opus 5.5/xhigh
worker in Claude Code. In T3 use the Astra/medium implementer and require
both independent medium test passes on the final guidance. Reuse this plan
and implementer through the remaining sections.
If a required phase or skill is unavailable, report the blocker and continue
independent inspection. An initialization request authorizes the requested
guidance changes. The cleanup below requires separate approval. Preserve the
user's planning-only limit.

## Establish shared, repository-specific guidance

Use the [AGENTS starting point](assets/AGENTS.md),
[CLAUDE delegation](assets/CLAUDE.md), and
[architecture starting point](assets/ARCHITECTURE.md). Adapt them to observed
facts; remove template prompts and unsupported sections from finished documents.

- **AGENTS.md:** The canonical coding guide for its scope. Include verified
  setup/check commands, code conventions, relevant scope-specific rules, small
  verifiable changes, and the Dawg workflow below. Keep architecture descriptions,
  feature inventories, plans, and historical evidence in their own documents.
  Preserve valid existing requirements; ask about conflicts instead of silently
  choosing a winner. Keep nested instructions scoped rather than copying local
  exceptions into a universal root rule. Preserve and link useful project
  verification guidance. Where a repeatable workflow lacks instructions,
  adapt a short
  [runtime check](../dawg-plan/references/runtime-verification.md) in the
  project's own terms. Omit it when no supported path exists.
- **CLAUDE.md:** When absent, create the small delegation file referring to the
  applicable `AGENTS.md`. When present, inspect and preserve its unique rules and
  workflow. Add a useful relative reference where compatible. Propose migration
  or deduplication separately; do not replace an existing file with a pointer and
  discard its content. Resolve contradictory instructions with the user first.
- **ARCHITECTURE.md:** Run the bundled
  [architecture maintenance workflow](../dawg-architecture-maintain/SKILL.md)
  against the chosen project, using the starting point where helpful. Document
  implemented structure and flows with source paths and supported rationale.
  Preserve unresolved decisions explicitly. Architecture maintenance must not
  recursively run initialization or restart the same plan.

Encode these Dawg coding standards in `AGENTS.md`:

- Use `dawg-plan` for features, fixes and refactors; clarify material uncertainty
  and keep tasks small with enough verification/evidence to prove they work. Require TLA+
  modeling and completed TLC runs by the author and all required reviewers on
  matching inputs. Use coordinator-scheduled siblings in the same worktree.
  Check T3 before native providers. In T3 require Astra/high planning,
  Opus 5.6/high review alone for small work and additional Astra/high review
  for large, uncertain or escalated work. Require authorized Astra/medium
  implementation and separate Astra and Opus 5.6 medium tests at both sizes.
  Native Codex uses `gpt-6.3-astra`/high for planning and author TLC, `gpt-6.2-sol`/high
  for independent review and adds a separate `gpt-6.3-astra`/high review only for
  large work. Claude Code uses the pinned Opus 5.5/xhigh planner, Fable 5.2/high
  primary reviewer and a separate Opus 5.5/high reviewer only for large work.
  After readiness and authorization, Codex uses `gpt-6.3-astra`/medium to
  implement and verify, and Claude Code uses its pinned Opus 5.5/xhigh implementer.
  Record host, tier and rationale and follow dawg-plan's dispatch, identity and
  escalation rules. Clarify unknown hosts and refresh readiness when scope or host
  changes. Missing required reviewers block readiness. State bounded formal
  claims and retain implementation checks. Require its task worktree/branch, ask before Git initialization when needed, and automatically
  conventionally commit/push authorized implementation only after required checks
  pass. Preserve planning-only and explicit delivery limits.
- Keep code as simple as the behavior permits. Add complexity only for a concrete
  requirement. Do not add explanatory code comments; use clear names and code.
  Retain required license notices, interpreter/tool directives, and functional
  annotations. Existing comments are not an automatic deletion target.
- Use the repository's established tools and conventions. Do not invent commands
  or add frameworks merely to initialize agent guidance.
- Read `ARCHITECTURE.md` for design context. Use `dawg-architecture-maintain` in
  the same task whenever implemented changes affect components, interfaces,
  dependencies, data flow, or deployment. Check for relevance at task
  completion; an unchanged architecture needs no cosmetic edit. Report missing
  required skills rather than claiming their workflows ran.

## Ignore local Dawg artifacts

After the initialization plan is ready, ensure `.dawgy/` is effectively ignored
for the mapped project. Create its `.gitignore` if absent, or append `.dawgy/`
while preserving existing rules, content and formatting. An existing equivalent
repository rule that already covers this directory needs no duplicate or rewrite.
Keep a subdirectory request scoped to its mapped project; do not edit a parent
`.gitignore` or global excludes to accomplish it.

Inspect negations and scoped instructions first. If an intentional inclusion rule
or instruction conflicts, ask before overriding it and keep this step blocked
until resolved. From the worktree Git root, verify the effective result with
`git check-ignore --no-index -q -- <probe-path>`, where `<probe-path>` is
`<project-relative-path>/.dawgy/dwag-plan/ignore-check` (omit the project prefix
for a root project). Exit 0 confirms ignoring; exit 1 means it is not ignored. Other errors remain verification blockers.
Record the rule source with verbose output when useful. Confirm a second run
preserves the `.gitignore` bytes.

Use `git ls-files` scoped to that project's `.dawgy` to identify already tracked
artifacts. Report them: `.gitignore` does not untrack existing files. Do not delete
or untrack them without separately approved cleanup. Keep new ignored plans and
evidence local; do not force-add them during delivery. Include the ignore rule,
effective check, idempotence and tracked-file findings in the initialization ledger.

## Identify cleanup automatically; apply it only after approval

During investigation, identify possible redundant files, instructions, code,
comments, or configuration. Check references, exports, dynamic loading, scripts,
tests, and user work before calling something redundant. A search with no matches
does not prove an item is unused.

In the plan, show a bounded cleanup proposal with exact paths/edits, supporting
evidence, expected impact, checks, and a recovery method. Present a concrete diff
where feasible, then ask the user to approve that list. Do not delete, move,
consolidate away, or mass-strip existing material on the strength of the initial
init request. Already approved exact changes do not need another approval.
Declined or unanswered cleanup remains pending; continue independent authorized
documentation work. Reassess changed candidates before applying approved edits.
Never use blanket reset/clean commands or remove dirty/untracked work as cleanup.

## Verify and hand off

Use the initialization plan's verification ledger. Inspect document diffs and
relative links; confirm project commands exist in source/configuration and label
anything not run. Check that useful original rules and nested scope survived,
CLAUDE delegation reaches AGENTS, architecture claims match source, and the
mapped `.dawgy/` is effectively ignored without changing tracked artifacts.
Rerunning init should make no cosmetic changes to already accurate guidance. If approved
cleanup changes code, run only relevant focused checks and preserve results.
Follow dawg-plan's persistent failure register and recovery loop: record any
observed non-green result, diagnose/correct within authorization, and rerun failed
and affected checks until the current phase is green. Keep real blockers explicit,
continue independent work and request missing input. Preserve failed history and
do not hand off initialization as complete while required issues remain open.

Save evidence under that plan's `verifications/`; follow dawg-plan's screenshot
save/share rules when screenshots are relevant. Link the plan, checklist, and
changed documents in chat. Report initialization, verification, and cleanup
approval/execution statuses separately so pending cleanup is visible.
After authorized initialization and verification, let dawg-plan perform its
task-only Conventional Commit and confirmed task-branch push. Preserve unrelated
index entries and scoped work, and report delivery blockers separately. Do not
start a duplicate planning or delivery cycle.
