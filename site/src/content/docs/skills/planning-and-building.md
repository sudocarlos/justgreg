---
title: Research, Planning & Building
description: Open-source scouting, CLI design, plan-and-worktree workflows, isolated implementation subagents, specs, and handoffs.
---

Use these six skills to avoid reinventing existing open-source tools, build clean CLI tools and skill scripts, plan changes safely, execute in isolation, and keep context crisp across sessions.

## gitscout

Stdlib-only Python CLI (`skills/gitscout/scripts/gitscout.py`) that searches **GitHub** and **GitLab** before you approve a plan that adds or replaces something — no login and no `gh` CLI required.

- `search "<keywords>"` — ranks repositories by term hits, stars, and forks, surfacing license and recent activity.
- `tree owner/repo` — inspects a repository's file structure without cloning.
- `peek owner/repo path/to/file` — reads specific source files safely via unauthenticated REST/raw endpoints.

The plan gets an **Existing projects searched** line with the terms, closest matches, and decision, or "Not searched" and why. Bug fixes, docs and small edits skip the search.

Decision order: **adopt as-is** -> **vendor & adapt** (keeping license and credit) -> **build new** only when nothing fits.

## cli-design

Conventions for designing, building, or refactoring Python/shell CLIs and bundled skill scripts for both humans and AI agents (`gitscout.py` is the reference implementation):

- **Structure & deps:** one root entry point with clean subcommands (`<verb>` or `<noun> <verb>`), Python 3 stdlib by default (or approved PEP 723 inline scripts).
- **Flags & help:** `-n`/`--limit`, `--json`, `--dry-run` on mutations, `-V`/`--version`, `--debug`, non-interactive errors, and `RawDescriptionHelpFormatter` `--help` examples.
- **Streams, state & safety:** pure data on `stdout`, diagnostics on `stderr`, exit codes `0`/`1`/`2`, user state under home/XDG directories, TLS + timeouts, and offline unit tests.

## plan-workflow

End-to-end discipline for non-trivial features, fixes, or refactors (default unless you ask to work directly on the default branch):

1. Draft a plan, search for existing projects with `gitscout` when it adds or replaces something, and obtain explicit user approval before editing code.
2. Isolate changes in a dedicated `git worktree`; PR mode adds a GitHub issue and draft PR.
3. Implement with tests and per-feature spec updates (`spec-docs`).
4. Run `code-review`, verify CI checks, and wait for explicit approval before merging.

Two modes (default recorded in `CONTRIBUTING.md`): **PR mode** for public/shared repos, branch protection, or PR-triggered CI; **local-branch mode** — default for local-only repos, optional for private/personal repos, and always selectable per branch when working offline or locally — skips GitHub issues/PRs and records *what* and *why* via native `git` commits and squash merges.

## implement

Confirms the desired implementation model tier with the user via native structured choice UI, then delegates execution of an approved plan to the isolated `implementer` subagent so the parent context stays clean.

## spec-docs

Maintains lightweight per-feature behavioral specifications in `docs/specs/` paired with expectations-named tests under `./tests`. Captures **what** a feature does and **why** (contracts and invariants) without duplicating implementation code, so humans and agents can verify spec–code–test alignment during review.

## handoff

Creates or resumes a compact `<40`-line `.agent-handoff.md` snapshot when switching coding harnesses (e.g., Antigravity, Claude Code, Codex, OpenCode) or starting a fresh session near context limits.
