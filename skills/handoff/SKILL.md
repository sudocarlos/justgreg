---
name: handoff
description: Create or resume a concise cross-harness session handoff snapshot when switching between coding harnesses (e.g. Claude Code, Antigravity, Codex, OpenCode) or hitting token limits. Use before switching harnesses mid-task or when picking up an in-progress task in a new harness; not a substitute for committing finished work or opening a PR.
---

# Session Handoff

## Creating a handoff (before switching)

1. **Choose the handoff target:**
   - If an active draft PR exists for this branch (per `plan-workflow`), update a `## Handoff` section at the bottom of the PR body or post a handoff comment. On **public** repos, keep local paths or machine-specific context in untracked `.agent-handoff.md` instead of a public PR comment.
   - Otherwise, write a local, untracked `.agent-handoff.md` at the repo root (remind the user not to commit it, or check `.gitignore`).
2. **Write a compact snapshot (under 40 lines) with only verified facts:**
   - **Goal:** one-sentence summary of the user's objective.
   - **State:** current branch, worktree path (if any), and issue/PR link.
   - **Approved plan & decisions:** key choices already approved by the user (so the next harness does not re-ask or redesign).
   - **Done (verified):** files changed (`git status -s`) and exact tests/builds that already passed.
   - **In progress / blockers:** unfinished edits, failing checks, or open edge cases with `file:line` pointers.
   - **Exact next step:** the single concrete action the next harness should take first.
3. **Verify before stopping:** Confirm `git status -s` matches what you wrote and that no secrets or temporary credentials appear in the handoff file.

## Resuming from a handoff (in the new harness)

1. Read `.agent-handoff.md` (or the PR's `## Handoff` section) and run `git status -s` and `git diff --stat` to verify the workspace still matches the snapshot.
2. Re-read any files listed under **In progress / blockers** before editing.
3. Continue from **Exact next step** without re-planning already-approved decisions.
4. Once the task finishes and commits/PR are clean, delete `.agent-handoff.md` if one was created.
