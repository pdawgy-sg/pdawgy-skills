---
name: dawg-architecture-maintain
description: Sync ARCHITECTURE.md when checking architecture drift or after changes to components, interfaces, dependencies, data flows or deployment. Also use for explicit app maintenance requests involving local functional fuzzing, dead code removal, flaky test repair or related docs.
---

# Dawg Architecture Maintain

Keep `ARCHITECTURE.md` accurate as code evolves. Document what exists and why;
leave coding instructions in `AGENTS.md`.

## Choose the scope

- By default, including calls from `dawg-init` and coding-task follow-ups,
  inspect and synchronize only the scoped architecture document. Reuse the
  caller's scope, plan and evidence. Do not launch the app, invoke init or
  start a fresh plan for routine sync.
- For an explicit request like “maintain this app”, follow
  [app maintenance](references/app-maintenance.md) for bounded local fuzzing,
  approved dead code removal and flaky test repair, then sync affected docs.
  If the user names a subset, skip unrelated steps, including docs outside
  that scope. The skill name alone does not authorize app work.
- Honor read-only limits throughout. For “only check flaky tests”, observe
  those tests and report findings without changing code, tests or docs, even
  if the docs are stale. Resolve material target ambiguity before proceeding.

## Establish the current architecture

Resolve the requested repository/directory scope and read applicable instructions,
existing architecture/design documentation, and relevant source. Inspect Git
changes when available, including staged, unstaged, and untracked code; do not
discard user work. In a directory without Git, inspect files directly. A diff
can guide investigation but is not a substitute for tracing actual boundaries.

Follow entry points, imports and calls, public interfaces, storage, external
dependencies, configuration, and deployment where relevant. Verify paths and
claims against code/configuration. Separate implemented facts, supported design
rationale, inferences, and future proposals. Existing documentation is evidence
of stated intent, not proof that the implementation still matches it.

Ask about material design ambiguity or conflicting intent before presenting it
as settled. Do not ask the user to resolve facts already visible in code. A
missing stack or empty directory is not permission to invent a product design.
Record the verified baseline and open decisions; ask what is needed for further
specificity.

## Sync in-scope documentation

When architecture sync is in scope, create `ARCHITECTURE.md` if absent.
Include useful details about current purpose,
major components with source paths, boundaries/interfaces, significant control
and data flows, dependencies/runtime context, constraints, and supported design
decisions. Omit unsupported or irrelevant sections. Add a diagram only when it
clarifies a real flow. Keep the document useful to the next coding agent rather
than turning it into an exhaustive file inventory.

When updating an existing document, preserve accurate rationale and intentional
scope. Correct stale descriptions using observed implementation. If code and a
documented design conflict materially, surface the discrepancy; describe current
code without inventing intent, and ask before declaring the old decision obsolete.
Keep unresolved intent visible. Keep plans and proposed architecture separate
from implemented descriptions. Do not rewrite code to make it match the document.

For full maintenance or explicit related docs work, check affected usage,
setup, test and operations guides against final behavior. Correct only stale
claims and examples. Verify commands safely and preserve unrelated content.
Moving, deleting or consolidating documents requires a concrete proposal and
user approval. Route new features and refactors through
[dawg-plan](../dawg-plan/SKILL.md) before implementation.

## Verify and keep it current

Read the completed document against source. Check referenced paths, important
interfaces and flows, and any diagrams. Explain which claims changed and what
supports them. Do not run broad application tests solely for a documentation
edit; use source inspection and relevant existing doc checks when sufficient.

If the document is already accurate, preserve its bytes and report a verified
no-op. Avoid timestamps or cosmetic rewrites just to show activity. Repeated runs
against unchanged evidence should not produce churn. Ask about genuine new
uncertainty instead of guessing to force completion.

For app maintenance, distinguish checks run and their bounds, findings,
approved changes, rechecks, omitted work and unresolved gaps. Link replay
evidence and mention any pending approval. Never claim an unrun check passed.

Use a calling task's verification ledger when one exists; record inspected
source, changed claims, checks, and remaining questions there. For a standalone
sync, report those observations directly in chat without creating a planning
ceremony. Link the architecture document and any saved evidence. Save/share
screenshots under the calling plan's `verifications/` when applicable.

Architecture stays current through this skill's use in relevant coding tasks and
the maintenance rule in generated `AGENTS.md`. Do not claim an unattended process
was installed or that future documentation updates happen without agent work.
