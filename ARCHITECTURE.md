# Pdawgy Skills architecture

## Purpose and scope

Pdawgy Skills distributes one tree of six skill workflows through separate native
Codex and Claude Code catalogs and a buildable OpenBot pack. The native Claude
Code plugin also supplies four phase-agent definitions.
There is no application service, bundled MCP server, lifecycle hook, or declared
project build/test framework in the current source package.

## Package boundaries

- [.agents/plugins/marketplace.json](.agents/plugins/marketplace.json) defines the
  `pdawgy-skills` marketplace and one local plugin entry. Its source path,
  `./plugins/pdawgy-skills`, resolves from the repository root. Installation is
  available to the user; the catalog declares an on-install authentication
  policy, while the package itself contains no connected service.
- [.claude-plugin/marketplace.json](.claude-plugin/marketplace.json) is the
  native Claude Code catalog, with marketplace name/owner and the same plugin
  source `./plugins/pdawgy-skills` relative to the repository root.
- [plugins/pdawgy-skills/.claude-plugin/plugin.json](plugins/pdawgy-skills/.claude-plugin/plugin.json)
  provides Claude Code's package name/version/author/description. Its standard
  `skills/` and `agents/` directories are discovered automatically; no skill copies
  or host adapter scripts are maintained. Both host manifests use the same name and version.
- [plugins/pdawgy-skills/.codex-plugin/plugin.json](plugins/pdawgy-skills/.codex-plugin/plugin.json)
  is the Codex compatibility manifest. It owns the plugin identity, version,
  listing metadata, and `./skills/` discovery path relative to the plugin root.
- [scripts/build_openbot_pack.py](scripts/build_openbot_pack.py) stages the
  [dawg root](packaging/openbot/SKILL.md) and the canonical skill tree for OpenBot.
  It reads the version from both native manifests, checks that they agree, and
  writes a staged folder and deterministic ZIP to the requested output directory.
- Each directory beneath `plugins/pdawgy-skills/skills/` contains a `SKILL.md`
  entrypoint and `agents/openai.yaml` Codex UI metadata. Supporting assets belong to
  the skill that uses them. Only dawg-video-property-motion-edit bundles
  executable scripts: standard-library Python that drives the host's
  filmcraft-cli, ffmpeg and ImageMagick, copied into and run from the target
  project.
- `plugins/pdawgy-skills/agents/` contains Claude Code's native dawg-planner,
  dawg-review-fable, dawg-review-opus and dawg-implementer definitions. Their YAML
  pins full model IDs/effort; bodies reference the canonical dawg-plan workflow
  and limit each worker to its assigned phase. They inherit permissions and use
  the caller's mapped worktree; there is no extra worktree-isolation setting.
- [README.md](README.md) describes the package and installation entry points.
  [AGENTS.md](AGENTS.md) defines repository development rules; [CLAUDE.md](CLAUDE.md)
  delegates to that coding guide.

## Workflow composition

[dawg-plan](plugins/pdawgy-skills/skills/dawg-plan/SKILL.md) investigates a feature,
fix or refactor, resolves material ambiguity, models its state transitions, and defines
small verifiable tasks. Its plan and verification templates capture project lint
and static checks discovered from applicable guidance, tooling and CI. The
planner records each command and its worktree working directory or explains
why no checks apply. The authorized implementer runs applicable checks and
records results against the tested inputs.

The [runtime verification guide](plugins/pdawgy-skills/skills/dawg-plan/references/runtime-verification.md)
connects scoped project instructions and end-to-end coverage to the same
checklist. Runtime changes use a real UI, API or CLI path with normal and
applicable failure or recovery outcomes. Each performance claim also needs
comparable baseline and changed measurements against an agreed target.
Changes without runtime impact can use direct inspection.

Every plan requires a concrete TLA+ model/configuration and author TLC run, followed
by independent TLC execution and semantic review selected by host and size.
The coordinator schedules distinct phase workers in one mapped task worktree.
Native Codex dispatches a GPT-6.3 Astra/high planner, a GPT-6.2 Sol/high independent
reviewer, an additional distinct GPT-6.3 Astra/high reviewer for large work,
and an authorized GPT-6.3 Astra/medium implementer/verifier. Each dispatch uses
`collaboration.spawn_agent` with explicit model and reasoning effort and
`fork_turns: "none"`. Claude Code dispatches its native pinned Opus 5.5/xhigh
planner, Fable 5.2/high reviewer, an additional distinct Opus 5.5/high reviewer
for large work, and an authorized Opus 5.5/xhigh implementer/verifier. Native
definitions hold Claude Code model/effort pins and invocation omits overrides.

[T3 dispatch](plugins/pdawgy-skills/skills/dawg-plan/references/t3.md) takes
precedence over either provider when direct in-thread delegation and a trusted
current non-null parentThreadId establish T3. The coordinator resolves provider
instances from live capabilities and schedules asynchronous shared-worktree
tasks. It correlates status with child thread evidence, preserves slot ownership
across retries and checks effective identities and inputs. Small T3 plans
use Opus 5.6/high review alone. Large, uncertain or escalated work adds
independent Astra/high review. Both tests apply at either size. Source repairs invalidate implementation
checks and both independent test receipts.

The coordinator handles worktree setup, user clarifications, readiness and Git
delivery. Plans record trusted host evidence, size/risk rationale and distinct
worker contexts with dispatch and model/effort evidence. Native Codex checks any
available trusted effective metadata and records its limits. Claude Code checks
effective metadata and applicable overrides. Unknown host and unavailable or
known mismatched required execution block the applicable phase. Scope growth
reassesses the required reviewer set, and host changes revoke readiness and
select the new profile.

The required
[TLA+ guide](plugins/pdawgy-skills/skills/dawg-plan/references/tla-verification.md)
defines domain/requirement mapping, enabled properties and assumptions, finite
bounds, actual completion evidence, reachability checks, and shared final input
identities. Missing, failed, incomplete or stale executions block readiness.
Material formal-input or requirement changes invalidate the author and every
required reviewer receipt. Bounded model checking and implementation verification
remain separate checks. Planning-only requests stop at the reviewed plan.
Material design gaps return through the coordinator to the planner and required
reviewers before implementation resumes.

The required [recovery loop](plugins/pdawgy-skills/skills/dawg-plan/references/recovery-loop.md)
turns observed non-green results into persistent, check-linked issues. The
failure-register asset supplies `verifications/failures.md`; immutable attempts
record diagnosis, correction, current input identity and rerun evidence. Agents
repair and recheck until each phase's required results are green with no unresolved
issues, reopen regressions and preserve historical failures. Genuine external
dependencies stay explicitly blocked while independent work continues. Planned
later phases and exact expected negative probes are kept separate from actual
unresolved product failures.

The required [Git workflow](plugins/pdawgy-skills/skills/dawg-plan/references/git-workflow.md)
gates every feature/fix/refactor on Git initialization consent and a committed base, then
creates or resumes a dedicated task worktree. It records original repository and
selected relative scope, mapping the project into that worktree. Plans, evidence,
implementation and caller changes stay in the mapped target. After authorized
implementation passes checks, it audits the entire index and commit delta,
creates a Conventional Commit, and normally pushes the task branch
with remote OID confirmation. Before both commit and push, the coordinator
checks that required lint and static results match the current inputs, or
verifies the documented reason none apply, alongside other required evidence.
Unrelated staging, failed checks and delivery errors remain explicit blockers.
Planning-only requests stop before implementation and delivery. Final delivery
receipts are reported in chat to avoid self-referential tracked receipts.

[dawg-bug-fix](plugins/pdawgy-skills/skills/dawg-bug-fix/SKILL.md) uses one
new or matching dawg-plan fix plan in the mapped worktree. The planner traces
the cause and selects applicable static rules and runtime regression tests
independently. The implementer records the symptom and each selected check
before patching and repeats the same runtime symptom flow after the fix.
A reviewed limitation applies only to the specific infeasible
before-fix probe. Verification requires current success for the symptom,
selected checks and applicable project checks. Material diagnosis changes
return to planning and review in the same plan.

[dawg-init](plugins/pdawgy-skills/skills/dawg-init/SKILL.md) inspects an existing
project or new directory and runs dawg-plan before guidance writes. It establishes
coding instructions and compatible CLAUDE delegation, and delegates architecture
work to dawg-architecture-maintain. Its assets contain reusable starting points
for the three documents. The coding guide links scoped verification instructions
or describes a supported workflow where useful. Cleanup is identified during
inspection and applied only after approval of concrete changes. It adopts
dawg-plan's mapped worktree project, preserves selected subdirectory scope,
and delegates verified delivery back to that same workflow. A new directory
requires Git initialization consent before its planning/guidance phase.
After planning, initialization ensures the mapped project's `.dawgy/` is
effectively ignored, creating/updating its scoped `.gitignore` only as needed.
Existing rules and tracked artifacts are preserved;
conflicting inclusion rules need user input. Effective Git checks and byte-stable
reruns verify this step. New ignored plans/evidence remain local during delivery.

[dawg-architecture-maintain](plugins/pdawgy-skills/skills/dawg-architecture-maintain/SKILL.md)
creates or synchronizes architecture documentation against source. Routine
synchronization reuses a calling task's context and evidence without recursively
invoking init or restarting its plan. Accurate documents remain byte-identical.
Explicit [app maintenance](plugins/pdawgy-skills/skills/dawg-architecture-maintain/references/app-maintenance.md)
uses existing project tools for bounded local fuzzing, removal of proven dead
code after specific approval, flaky test diagnosis and repair, and affected
documentation updates. Named subsets limit the work and inspection leaves
project files untouched. Confirmed product defects go to dawg-bug-fix.
Features, fixes and refactors follow dawg-plan, reusing matching task context.

[dawg-mr](plugins/pdawgy-skills/skills/dawg-mr/SKILL.md) is a read-only drafting
workflow. It pins a committed comparison range, inspects changed behavior and
relevant consumers, and classifies verification evidence by revision and source.
Its MR/PR message covers problem, fix, blast radius and verified/tested outcomes,
including failures or missing evidence. Drafting does not invoke dawg-plan,
launch tests, alter Git state or publish an MR. It adds no scripts or services.

[dawg-video-property-motion-edit](plugins/pdawgy-skills/skills/dawg-video-property-motion-edit/SKILL.md)
is a media workflow independent of dawg-plan. Its scripts are copied into the
target project's `edits/<name>/tools/`, configured through one `project.py`, and
write proxies, transcripts, map data and renders under that project's
`edits/<name>/work/`. Transcription uses faster-whisper through `uv` only with
user consent; map data comes from OpenStreetMap Nominatim at a polite rate.
Planning uses the host's web search and question tools to write a sourced
`work/brief/research.md` and a client-approved `work/brief/creative-brief.md`
before any render. The main build drives the host's FilmCraft headlessly
through `filmcraft-cli` and outputs an editable `.fcproj` with its H.264
export; an ffmpeg-only builder is the fallback when FilmCraft is absent.

```mermaid
flowchart TD
    CodexCatalog[Codex marketplace catalog] --> CodexManifest[Codex manifest]
    ClaudeCatalog[Claude Code marketplace catalog] --> ClaudeManifest[Claude manifest]
    CodexManifest --> Skills[Shared skill entrypoints]
    ClaudeManifest --> Skills
    CodexManifest --> PackBuilder[OpenBot pack builder]
    ClaudeManifest --> PackBuilder
    Skills --> PackBuilder
    PackBuilder --> OpenBot[OpenBot local library and per-agent install]
    Skills --> Fix[dawg-bug-fix]
    Fix --> Plan
    Skills --> Init[dawg-init]
    Skills --> Plan[dawg-plan]
    Skills --> Maintain[dawg-architecture-maintain]
    Skills --> MR[dawg-mr]
    Skills --> Video[dawg-video-property-motion-edit]
    Video --> Reel[Editable FilmCraft project and vertical reel export in the target project]
    MR --> Message[Committed-change MR draft in chat]
    Init --> Plan
    Init --> Maintain
    Maintain -->|Confirmed product defect| Fix
    Maintain -->|Requested code or test changes| Plan
    Plan --> Coordinator[Coordinator sets up scoped task worktree]
    Coordinator --> Host[Select trusted execution host]
    Host --> T3Planner[T3 GPT-6.3 Astra high planner and author TLC]
    T3Planner --> T3Reviews[Opus 5.6 high review plus Astra high if large]
    T3Reviews --> Ready
    Host --> CodexPlanner[Codex GPT-6.3 Astra high planner and author TLC]
    Host --> ClaudePlanner[Claude Code Opus 5.5 xhigh planner and author TLC]
    CodexPlanner --> CodexReviews[GPT-6.2 Sol high review plus separate GPT-6.3 Astra high if large]
    ClaudePlanner --> ClaudeReviews[Fable 5.2 high review plus separate Opus 5.5 high if large]
    CodexReviews --> Ready[Coordinator audits readiness]
    ClaudeReviews --> Ready
    Ready --> Handoff[Reviewed plan for planning-only requests]
    Ready --> CodexImplementer[Authorized GPT-6.3 Astra medium implementation and verification]
    Ready --> ClaudeImplementer[Authorized Opus 5.5 xhigh implementation and verification]
    Ready --> T3Implementer[T3 authorized GPT-6.3 Astra medium implementation and checks]
    T3Implementer --> T3Tests[Separate Astra and Opus 5.6 medium tests on same source]
    T3Tests -->|Repair| T3Implementer
    T3Tests -->|Both pass| Delivery
    CodexImplementer --> Delivery[Coordinator audits evidence and delivers]
    ClaudeImplementer --> Delivery
    Init --> Guidance[Target-project AGENTS.md and CLAUDE.md]
    Maintain --> Architecture[Target-project ARCHITECTURE.md]
```

## Artifacts and execution context

The coordinator and assigned workers execute these workflows with their host's
file, shell and subagent tools. The plugin supplies instructions and templates
rather than a separate execution service. All three hosts use distinct worker contexts
for planning and author TLC, independent review, and authorized implementation
and verification. Skill validation uses an installed skill-creator validator
with Python/PyYAML. Formal planning
also needs external Java/TLC tooling. Those tools are used by the calling agents;
neither their binaries nor a separate model-checking service are bundled here.

Claude Code installation loads six skills and four phase agents through its
native marketplace commands. GitHub installation pins `#main` explicitly.
Local registration takes the checkout's absolute path and supports unpublished
changes. Claude invokes skills as `/pdawgy-skills:<name>`;
Codex uses `$<name>`. The shared instructions route to host-specific phase
workers using each host’s native delegation. Model access depends on the host.
Planning, bug fixes and initialization require the selected models, effort
levels and TLC. Missing capabilities block the affected phase. Native validation and isolated CLI
registration/install/inventory checks verify packaging without invoking an LLM
or changing the developer's real Claude settings.

The OpenBot local library records revisions of the pack separately from the
native package version. It installs the root and six children as sibling skill
folders under `.agents/skills/` and `.claude/skills/` in the selected workspace.
One entry in `.openbot/skills-lock.json` manages all seven folders. Revising the
library updates the calling agent's installed pack, and other agents select the
new revision explicitly. Outside T3 the agent uses the actual Codex or Claude Code
provider for delegation. Native Claude phase dispatch requires the four native types
from the separately installed plugin and the session's effective settings to
load that plugin. A public Marketplace listing follows approval of a submitted
version.

Plans are written in the mapped project inside the task worktree at
`.dawgy/dwag-plan/<FIX|FEATURE>_<PLAN_NAME>/`. Each has `PLAN.md` and a
`verifications/` directory containing `verification.md`, reviews, and applicable
logs/screenshots. `failures.md` is the durable issue/attempt register, linked to
the checklist. Its `tla/` subtree holds specifications/configs, tool/input
identities, author/reviewer runs and relevant counterexamples. Reviewers use their
own fresh metadata/log locations and preserve evidence without editing the model.
The `dwag-plan` spelling is intentional. This repository's own
`.dawgy/` tree preserves development plans, snapshot validation helpers, and
controlled evaluation projects. Those Python fixtures and copied guidance are
historical test inputs and evidence, not additional plugin components. Repository
`.gitignore` excludes new `.dawgy/` artifacts; previously tracked history remains
tracked.

Codex installations and Git-sourced Claude Code installations use cached package
copies. Repository edits do not change an already cached payload; releases update
the manifest versions and installed copies through the relevant host's update flow.
Claude Code marketplaces registered from a local directory instead read plugins
at relative source paths in place. Their inventory can expose `readFromFolder` as the active
source; a new session or `/reload-plugins` loads edits without copying a new release,
as described in Claude Code's
[in-place loading rules](https://code.claude.com/docs/en/plugins/host-marketplace#edit-plugins-in-place-on-a-shared-directory).
Development verification covered both cached and local-directory installations.
Installation records are historical evidence, not a guarantee of current account
state.

Architecture maintenance occurs during relevant coding tasks through the shared
AGENTS workflow. The current package contains no unattended maintenance process.
