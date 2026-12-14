---
name: contributing-doc
description: Write or update a repository's CONTRIBUTING.md so it captures the project's actual layout, commands, coding style, and (when applicable) UX/UI guidelines. Use before starting substantial work in a repo that lacks one, or when a review corrects a convention that should be recorded. For per-feature behavior specs, use spec-docs instead.
---

# CONTRIBUTING.md

Derive every rule from what the codebase already does, not from aspiration. Document the actual pattern first; note intended improvements separately so they are not mistaken for current convention.

Cover:

- **Repo layout & commands** - directory structure and exact install, build, lint, and test commands
- **Coding style** - naming, layout, idioms, error handling, testing expectations
- **UX patterns** *(when the repo has a UI)* - interaction flows, messaging and copy tone, accessibility
- **UI guidelines** *(when the repo has a UI)* - components, spacing, color and typography tokens, responsive rules
- **Privacy, visibility & workflow defaults** - repository visibility/host (`private` default, `local-only`, or `public`), default `plan-workflow` mode (`PR` vs. `local-branch`), and privacy/offline/CDN policy (no-CDN/vendored vs. pinned CDN) so agents do not re-ask every session
- **Versioning & changelog** - whether the repo follows Semantic Versioning (`vMAJOR.MINOR.PATCH`) and expects PRs to add an entry under `CHANGELOG.md`'s `[Unreleased]` section

Keep it living: when a review or the user corrects a convention, update `CONTRIBUTING.md` so the next contributor - human or agent - inherits the fix.
