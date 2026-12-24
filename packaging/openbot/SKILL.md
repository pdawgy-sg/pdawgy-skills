---
name: dawg
description: Find the Dawg skill for repository planning, bug fixes, project guidance, architecture maintenance, merge request drafts, or property motion video edits when you know the pack name and need to choose a workflow.
metadata:
  version: "@PACKAGE_VERSION@"
---

# Dawg

Choose the installed skill that matches the request:

- `dawg-plan` for planning a feature, fix, or refactor.
- `dawg-bug-fix` for fixing a reported bug and checking for recurrence with project lint and regression tests.
- `dawg-init` for setting up coding-agent guidance in a repository.
- `dawg-architecture-maintain` for routine architecture sync or explicit app
  maintenance (local fuzzing, approved dead code removal, flaky test repair
  and affected docs). Respect named subsets and inspection-only requests.
- `dawg-mr` for drafting a merge or pull request description from committed changes.
- `dawg-video-property-motion-edit` for producing a property motion reel.

Open the selected skill and follow its instructions. For planning, initialization,
fixes and refactors, resolve the active provider and the selected phases' pinned
delegation, Git, Java, and TLC prerequisites. On Claude Code, verify that the
session loads the separately installed native `pdawgy-skills` plugin and exposes
the required `pdawgy-skills:dawg-*` agent types. If a required capability is
missing, name it and stop the affected phase.
