# Coding in Pdawgy Skills

## Workflow

- Read [ARCHITECTURE.md](ARCHITECTURE.md) for design context. Keep this file focused
  on how to change and verify the repository.
- Use the bundled [dawg-plan](plugins/pdawgy-skills/skills/dawg-plan/SKILL.md)
  workflow for features, fixes and refactors. Resolve material uncertainty,
  show state diagrams, and break work into small parts with reproducible verification.
  Record active execution host and size/risk rationale. Check dawg-plan's T3 binding before native providers.
  In T3 use GPT-6.3 Astra/high planning and Opus 5.6/high review alone
  for small work. Add independent Astra/high review for large, uncertain or
  escalated work. At either size require ready, authorized Astra/medium
  implementation followed by independent Astra and Opus 5.6 medium checks
  on the same source. In native Codex, plan with
  `gpt-6.3-astra`/high, review small work with `gpt-6.2-sol`/high only, and
  add a separate `gpt-6.3-astra`/high reviewer for large work. Use
  `gpt-6.3-astra`/medium for authorized implementation and verification after
  readiness. In Claude Code, use the pinned Opus 5.5/xhigh planner, Fable 5.2/high
  primary reviewer, separate Opus 5.5/high reviewer for large work and pinned
  Opus 5.5/xhigh implementer when ready and authorized. Follow dawg-plan's
  coordinator-scheduled sibling handoffs, host detection, model/effort evidence
  and escalation rules. Unknown host and missing required execution block
  readiness. Revoke readiness on host changes and use the new profile.
- Every plan includes a meaningful TLA+ model/configuration and actual completed
  TLC checks by the planner as author and by each independent required reviewer
  on identical final inputs. Review assumptions, finite bounds, properties,
  reachability and implementation mapping. Preserve logs, identities and
  counterexamples under the plan's `verifications/tla/`.
  Missing, incomplete, failed or stale checks block readiness. Rerun the author
  and all required reviewers after material requirement/model/config changes. Bounded model checking
  complements implementation verification and does not prove arbitrary code.
- Every feature/fix/refactor uses dawg-plan's dedicated Git worktree and task branch.
  Preserve the selected target-relative scope inside it; keep the source checkout
  and unrelated staged/dirty work intact. Outside Git, ask before initializing.
  After authorized implementation passes required checks, inspect the whole index
  and commit delta, create a task-only Conventional Commit, and push normally to
  its task branch with remote OID confirmation. Respect planning-only and
  explicit delivery limits; report blockers rather than bypassing checks.
- During implementation/verification, record every observed non-green result
  in the plan's `verifications/failures.md` with linked check IDs and preserved
  attempts. Diagnose, apply authorized corrections and rerun failed/affected
  checks until the phase's required results pass on current inputs and issues
  resolve. Reopen recurrences; retain old failed logs and invalidate stale passes.
  Request genuine external dependencies while continuing independent work. Do
  not stop at a failure report, weaken checks, or claim unresolved work complete.
- Use the installed skill-creator workflow when authoring skills. Keep guidance
  concise, scoped to its purpose, and supported by resources only when useful.
- Use [dawg-architecture-maintain](plugins/pdawgy-skills/skills/dawg-architecture-maintain/SKILL.md)
  in the same task when implemented changes affect components, interfaces,
  dependencies, or flows. Check architecture at task completion; preserve
  an accurate document rather than making cosmetic edits.

## Coding standards

- Keep code as simple as the behavior permits. Add complexity only for a concrete
  requirement. Prefer clear names and small, useful changes.
- Do not add explanatory code comments. Retain required license notices,
  interpreter/tool directives, and functional annotations. Existing comments are
  not an automatic cleanup target.
- Follow existing Markdown, JSON, YAML, and Python conventions where applicable.
  Do not add dependencies or a test framework merely to change documentation.
- Preserve user work and scoped instructions. Present exact redundancy-cleanup
  changes and their evidence for approval before deleting, moving, or
  consolidating existing material. An initialization request alone is not cleanup
  approval. Do not reset or clean uncommitted/untracked files.

## Editing skills and packaging

- Keep skill folder names and frontmatter `name` consistent, lowercase, and
  hyphenated. Write a precise `description` explaining when the skill applies.
- Keep UI metadata and `$skill-name` prompts consistent with the skill. Preserve
  automatic discovery unless the user requests otherwise.
- Keep Codex and Claude Code plugin names/versions aligned. Both catalogs point
  to one canonical `skills/` tree; do not duplicate skills for each client.
  Codex uses `$skill-name`; Claude Code uses `/pdawgy-skills:skill-name`.
- Resolve resource paths from their owning skill. Resolve manifest paths from
  the plugin root and marketplace paths from the repository root. Preserve the
  existing supported manifest layout and verify schema changes against current
  official documentation.
- Keep reusable templates inside skill assets and adapt their prompts when
  producing actual documents. Treat copied fixture instructions and sample
  projects as evaluation inputs, not evidence of this plugin's runtime behavior.
- Preserve historical plans, review records, and failed verification attempts.
  Snapshot checks in old plans are evidence for those revisions; do not rewrite
  or promote them into the current project test runner.
- Update README descriptions and relevant UI metadata when behavior changes.
  Update the plugin version when releasing packaged changes. Local cache/config
  changes are installation actions and require task authorization.

## Verification

Run commands from the repository root. This repo defines no application build,
lint, or test runner; choose checks appropriate to changed artifacts.

```sh
git status --short --branch
python -m json.tool .agents/plugins/marketplace.json > /dev/null
python -m json.tool plugins/pdawgy-skills/.codex-plugin/plugin.json > /dev/null
git diff --check
```

For changed skills, use the installed skill-creator validator. Set
`DAWG_SKILL_CREATOR_DIR` to that installed skill's directory and
`DAWG_SKILL_NAME` to the changed skill. Use a Python environment with PyYAML:

```sh
python "$DAWG_SKILL_CREATOR_DIR/scripts/quick_validate.py" "plugins/pdawgy-skills/skills/$DAWG_SKILL_NAME"
```

For Claude Code catalog/manifest changes, use native checks and a scoped install
smoke test with a fresh `CLAUDE_CONFIG_DIR` under `/tmp`, preserving real settings:

```sh
claude plugin validate --strict .
claude plugin validate --strict plugins/pdawgy-skills
```

Inspect installed component inventory as well as schema validity. Do not claim
an LLM/coding workflow ran merely because packaging loaded.

Inspect UI YAML, sibling/resource links, and changed behavior in addition to
frontmatter validation. `git diff --check` excludes untracked files; inspect new
files too, using `git diff --no-index --check /dev/null <new-file>` when useful.
Ordinary new-file differences can return 1; whitespace diagnostics indicate a
problem. Do not stage files just to run checks.

Keep verification proportionate: direct inspection for small document changes,
focused behavioral evaluation for workflow changes, and no tests that merely
mirror wording. Save plans and evidence at
`.dawgy/dwag-plan/<FIX|FEATURE>_<PLAN_NAME>/PLAN.md` and
`verifications/verification.md` beneath that plan. Mark checks passed only after
observing results; save relevant outputs and share any screenshot evidence.
