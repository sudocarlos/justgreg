# Changelog

All notable changes to justgreg will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.1] - 2026-12-13

### Changed
- Renamed the `dogfood` skill to `webapp-qa` (including `templates/qa-report-template.md`, default output directory `./qa-output`, and docs/site links).

### Fixed
- Removed the `update_focus` phase-transition nudge from Antigravity's `SessionStart` tool mapping (`harnesses/antigravity/AGENTS.md`) to reduce unnecessary tool-call noise.

## [0.1.0] - 2026-12-12

### Added
- Multi-harness `justgreg` plugin packaging for Antigravity (`.antigravity-plugin/plugin.json`), Claude Code (`.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`), Codex (`.codex-plugin/plugin.json`, `.agents/plugins/marketplace.json`), and OpenCode (`.opencode/plugins/justgreg.js`, `index.js`, `package.json`), published under `justgreg-marketplace` (`https://justgreg.dev`).
- Harness-neutral core coding and safety rules (`rules/AGENTS.md`) paired with symmetrical per-harness tool-mapping files with explicit two-tier native approval UI (`harnesses/antigravity/AGENTS.md`, `harnesses/claude-code/AGENTS.md`, `harnesses/codex/AGENTS.md`, `harnesses/opencode/AGENTS.md`).
- Automatic top-level rule injection via `SessionStart` hooks (`hooks/session-start.mjs`, `hooks.json`, `hooks/claude-code-hooks.json`, `hooks/codex-hooks.json`) and V1/V2 OpenCode system-prompt hooks with child-session gating (`.opencode/plugins/justgreg.js`).
- Native `implementer` subagent definitions for Antigravity (`agents/implementer.md`), Claude Code (`harnesses/claude-code/agents/implementer.md`), Codex (`harnesses/codex/agents/implementer.toml`), and OpenCode (`harnesses/opencode/agents/implementer.md`).
- 14 platform-neutral bundled skills in `skills/`: `rapid-prototype`, `ui-design`, `dogfood`, `gitscout` (GitHub + GitLab), `plan-workflow`, `implement`, `code-review`, `conventional-commits`, `contributing-doc`, `github-pages`, `github-release`, `spec-docs`, `skill-authoring`, and `handoff`.
- `justgreg.dev` GitHub Pages website and documentation (`site/` using Astro Starlight with a custom Builder's Workbench homepage, logo integration, and `.github/workflows/deploy-pages.yml`).
- Automated verification suite (`tests/verify.mjs`), GitHub Actions CI workflow (`.github/workflows/ci.yml`), and beginner-friendly README with starter prompts, per-harness install instructions, and optional Ponytail companion setup.
