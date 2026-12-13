---
title: Research, Planning & Building
description: Open-source scouting, plan-and-worktree workflows, isolated implementation subagents, specs, and handoffs.
---

Use these five skills to avoid reinventing existing open-source tools, plan changes cleanly, execute in isolation, and keep context crisp across sessions.

## gitscout

Stdlib-only Python CLI (`skills/gitscout/scripts/gitscout.py`) that searches **GitHub** and **GitLab** before you build anything from scratch — no login and no `gh` CLI required.

- `search "<keywords>"` — ranks repositories by term hits, stars, and forks, surfacing license and recent activity.
- `tree owner/repo` — inspects a repository's file structure without cloning.
- `peek owner/repo path/to/file` — reads specific source files safely via unauthenticated REST/raw endpoints.

Decision order: **adopt as-is** -> **vendor & adapt** (keeping license and credit) -> **build new** only when nothing fits.

## plan-workflow

End-to-end discipline for non-trivial features, fixes, or refactors that end in a pull request:

1. Draft a plan and obtain explicit user approval before editing code.
2. Open a GitHub issue and draft PR, then isolate changes in a dedicated `git worktree`.
3. Implement with tests and per-feature spec updates (`spec-docs`).
4. Run `code-review`, verify CI checks, and wait for explicit approval before merging.

## implement

Confirms the desired implementation model tier with the user via native structured choice UI, then delegates execution of an approved plan to the isolated `implementer` subagent so the parent context stays clean.

## spec-docs

Maintains lightweight per-feature behavioral specifications in `docs/specs/` paired with expectations-named tests under `./tests`. Captures **what** a feature does and **why** (contracts and invariants) without duplicating implementation code, so humans and agents can verify spec–code–test alignment during review.

## handoff

Creates or resumes a compact `<40`-line `.agent-handoff.md` snapshot when switching coding harnesses (e.g., Antigravity, Claude Code, Codex, OpenCode) or starting a fresh session near context limits.
