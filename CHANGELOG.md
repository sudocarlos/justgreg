# Changelog

All notable changes to justgreg will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.3.4] - 2026-12-22

### Fixed

- Agents now search for existing projects with `gitscout` before asking for approval of a plan that adds or replaces a feature, skill, script, tool or module, including plans written elsewhere, and record the result in an **Existing projects searched** line. `rules/AGENTS.md`, `plan-workflow`, `implement` and `gitscout` share the same trigger.

## [0.3.3] - 2026-12-21

### Fixed

- Fixed the Codex `SessionStart` hook to resolve its script from the installed plugin using `PLUGIN_ROOT`.

## [0.3.2] - 2026-12-16

### Changed
- Added a **Skill vs. bundled script vs. tool** decision boundary, common-path-first ordering, and prompt-level trigger verification to `skill-authoring`.

## [0.3.1] - 2026-12-15

### Changed
- Updated Claude Code progress tool mapping in `harnesses/claude-code/AGENTS.md` and site docs from `TodoWrite` to `TaskCreate` / `TaskUpdate` / `TaskList` / `TaskGet`.
- Updated OpenCode tool mapping in `harnesses/opencode/AGENTS.md`, `CONTRIBUTING.md`, and site docs to V2 names (`shell` with V1 `bash`, `subagent` with V1 `task`, conditional `todowrite`), and clarified that `worktree_create`/`worktree_list`/`worktree_remove` come from worktree plugins while `session.move` is native.
- Extended `tests/verify.mjs` to assert `TaskCreate` in `harnesses/claude-code/AGENTS.md` and `subagent` in `harnesses/opencode/AGENTS.md`.

## [0.3.0] - 2026-12-14

### Added
- Optional **local-branch (no-PR) mode** in `plan-workflow` (selectable per branch even in PR-mode repos, with the repo's default mode read from `CONTRIBUTING.md`): skips GitHub issues/PRs and records *what* and *why* via native `git` commits and squash merges, with explicit user approval still required before merging in both modes.
- **Project visibility gate** in `rules/AGENTS.md`: defaults to **private** (with **local-only** and **public** as explicit options) before initializing a remote or publishing a new project, and records visibility, default workflow mode, and privacy/CDN preferences in the project's `CONTRIBUTING.md` (`contributing-doc`) so future sessions do not re-ask.
- **Offline, privacy, and CDN hygiene** across skills: `rapid-prototype` (no-CDN `public/vendor/` mode, pinned CDN + SRI hardening, CSP `<meta>` guidance, `127.0.0.1` binding, synthetic `db.json`), `github-pages` (`ASTRO_TELEMETRY_DISABLED=1` in `deploy-pages.yml` and scaffolding, public-exposure warning, self-hosted/system fonts & no trackers), `webapp-qa` (gitignored `qa-output/`, synthetic inputs, PII/token redaction), `code-review` (privacy/telemetry/CDN/secret-leak checks), `cli-design` (`--debug` secret redaction, no phone-home), `github-release` (local annotated-tag fallback), `spec-docs` (offline-by-default tests), `ui-design` (system/local fonts, inline SVGs, synthetic copy), `gitscout` (generic query hygiene & offline skip), and `handoff` (keep local paths out of public PR comments).

### Changed
- Broadened the merge hard rule in `rules/AGENTS.md` from `gh pr merge`-only to any merge of a PR or feature branch into the default branch.
- Aligned `code-review` (chat-only findings when there is no PR, stronger `ponytail-review` trigger) and `conventional-commits` (native `git merge --squash` example; PR-only footers noted) with local-branch mode.
- Synced `README.md` and site docs (safety rules, plan-workflow overview) with the broadened merge rule, the project visibility gate, and local-branch mode.

## [0.2.4] - 2026-12-14

### Added
- Symmetrical **`Worktrees`** bullet in all 4 `harnesses/*/AGENTS.md` files, preferring each harness's native worktree mechanism (Antigravity subagent `Workspace`, Claude Code `EnterWorktree`/`ExitWorktree`, Codex `create_worktree`, OpenCode `worktree_create`/`worktree_list`/`worktree_remove` + `session.move`) with `git worktree` fallback; `tests/verify.mjs` now asserts the bullet across all harness files.

### Changed
- Updated `plan-workflow` Step 1 to prefer the active harness's native worktree tool before falling back to `git worktree`.
- Added a no-nested-worktrees guard in `implement` Step 3 so subagents inherit an existing feature worktree when called from `plan-workflow`.

## [0.2.3] - 2026-12-13

### Changed
- Audited and pruned bundled skills against `rules/AGENTS.md`, `harnesses/*/AGENTS.md`, and `skill-authoring`: removed inherited project scar tissue and duplicated rules across `ui-design`, `rapid-prototype`, `spec-docs`, `conventional-commits`, `webapp-qa`, `github-pages`, `handoff`, and `gitscout`.
- Added explicit negative trigger boundaries (`when not`) across 9 skill frontmatter descriptions and aligned cross-skill handoffs (`ui-design` <-> `rapid-prototype` <-> `webapp-qa`, `spec-docs` <-> `contributing-doc`, `implement` reasoning-effort alignment, and `plan-workflow` `--body-file` shell hygiene).
- Standardized bundled templates under `templates/` (`rapid-prototype/templates/index.html`, `spec-docs/templates/spec-template.md`, `github-release/templates/release-notes-template.md`).

## [0.2.2] - 2026-12-13

### Changed
- Updated `skill-authoring` and `rules/AGENTS.md` to support auditing existing skills, adding the deletion/scar-tissue test (`git log -p` check before cutting guardrails), anti-hedge trigger precision, and cross-skill scope/handoff alignment rules.

## [0.2.1] - 2026-12-13

### Changed
- Updated `code-review` and `plan-workflow` to use unified **Must fix / Should fix / Nice to have** review categories and optionally delegate analysis (Steps 1–2) to `ponytail-review` when that companion skill is installed, keeping standalone behavior unchanged.

## [0.2.0] - 2026-12-13

### Added
- `cli-design` skill (15th bundled skill) for designing human- and agent-ergonomic Python/shell CLIs and skill scripts (single root command, stdlib-first / optional PEP 723, `-n/--limit`, `--json`, `--dry-run`, `-V/--version`, `--debug`, self-documenting `--help`, `stdout`/`stderr` discipline, exit codes `0`/`1`/`2`, XDG/home user state, TLS/timeout safety, and offline unit tests).

### Changed
- Rewrote `skill-authoring` to focus on triggerable frontmatter, progressive disclosure, strict bundled-assets vs. user-home/XDG data boundaries, shell hygiene, and `cli-design` alignment (removed unused binary-bootstrap boilerplate and inverted `<skill>/data/` write rule).
- Tightened `plan-workflow` triggers in `rules/AGENTS.md` and `skills/plan-workflow/SKILL.md` so non-trivial features, fixes, and refactors default to worktree + PR workflow unless the user asks to work directly on the default branch.
- Aligned `gitscout` (`v1.3.0`) as the reference CLI script: added `-V/--version`, `--debug`, `-n` alias for `--limit`, `--json` on `peek` and `tree`, GitHub URL normalization, `RawDescriptionHelpFormatter` help examples, exit `1` for API/network errors, `stderr` truncation/fetch notices, explicit TLS + response byte cap, and freshness/archived scoring adjustments.

## [0.1.1] - 2026-12-13

### Changed
- Renamed the `dogfood` skill to `webapp-qa` (including `templates/qa-report-template.md`, default output directory `./qa-output`, and docs/site links).

## [0.1.0] - 2026-12-12

### Added
- Multi-harness `justgreg` plugin packaging for Antigravity (`.antigravity-plugin/plugin.json`), Claude Code (`.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`), Codex (`.codex-plugin/plugin.json`, `.agents/plugins/marketplace.json`), and OpenCode (`.opencode/plugins/justgreg.js`, `index.js`, `package.json`), published under `justgreg-marketplace` (`https://justgreg.dev`).
- Harness-neutral core coding and safety rules (`rules/AGENTS.md`) paired with symmetrical per-harness tool-mapping files with explicit two-tier native approval UI (`harnesses/antigravity/AGENTS.md`, `harnesses/claude-code/AGENTS.md`, `harnesses/codex/AGENTS.md`, `harnesses/opencode/AGENTS.md`).
- Automatic top-level rule injection via `SessionStart` hooks (`hooks/session-start.mjs`, `hooks.json`, `hooks/claude-code-hooks.json`, `hooks/codex-hooks.json`) and V1/V2 OpenCode system-prompt hooks with child-session gating (`.opencode/plugins/justgreg.js`).
- Native `implementer` subagent definitions for Antigravity (`agents/implementer.md`), Claude Code (`harnesses/claude-code/agents/implementer.md`), Codex (`harnesses/codex/agents/implementer.toml`), and OpenCode (`harnesses/opencode/agents/implementer.md`).
- 14 platform-neutral bundled skills in `skills/`: `rapid-prototype`, `ui-design`, `dogfood`, `gitscout` (GitHub + GitLab), `plan-workflow`, `implement`, `code-review`, `conventional-commits`, `contributing-doc`, `github-pages`, `github-release`, `spec-docs`, `skill-authoring`, and `handoff`.
- `justgreg.dev` GitHub Pages website and documentation (`site/` using Astro Starlight with a custom Builder's Workbench homepage, logo integration, and `.github/workflows/deploy-pages.yml`).
- Automated verification suite (`tests/verify.mjs`), GitHub Actions CI workflow (`.github/workflows/ci.yml`), and beginner-friendly README with starter prompts, per-harness install instructions, and optional Ponytail companion setup.
