---
name: plan-workflow
description: End-to-end workflow for non-trivial feature, bug fix, or refactor work - plan and get approval, set up a git worktree, open a GitHub issue and draft PR, implement, review, and merge. Default for all non-trivial code changes unless the user explicitly asks to work directly on the default branch (including when a review or design discussion shifts into implementation).
---

# Plan Workflow

Phases run in one session. Explore the codebase with your harness's read/search tools, draft the plan using the planning and approval workflow in your active `AGENTS.md`, and get **explicit approval before editing code**. Track multi-step execution with your harness's native progress/checklist tool.

If the plan adds or replaces a feature, skill, script, tool or module, run the `gitscout` skill and add its **Existing projects searched** line before asking for approval, even if the plan came from elsewhere. Skip only bug fixes, docs and small edits.

## Mode selection

Check the project's `CONTRIBUTING.md` first for its recorded default mode so you do not re-ask every session.

- **PR mode:** Public/shared repos, repos with branch protection or PR-triggered CI, or when configured/requested.
- **Local-branch mode:** Default for local-only repos, optional default for private/personal repos without PR/CI requirements, and **always selectable per branch** (even in PR-mode repos) when working offline or handling a branch locally — skips GitHub issues/PRs and communicates *what* and *why* via native `git` commits and squash/merge messages.

## Step 1. Worktree & branch

Create or reuse the feature worktree and branch. Prefer your harness's native worktree tool from the active `AGENTS.md` (**Worktrees** bullet), falling back to `git worktree`:

```bash
git worktree list                                        # reuse if one exists
git worktree add -b <branch> ../<dir> <default-branch>   # new branch (usually main)
git worktree add ../<dir> <existing-branch>              # existing branch
```

Continuing an existing PR? Get the branch first with `gh pr view <ID> --json headRefName`.

PR mode only — if the branch has no commits ahead of `<default-branch>` yet, push an initial commit so GitHub accepts the draft PR:

```bash
git commit --allow-empty -m "chore: start <branch>"
git push -u origin <branch>
```

## Step 2. Track the plan

- **Local-branch mode:** Keep the approved plan in the session/plan artifact (or an untracked `.agent-handoff.md` via the `handoff` skill if switching harnesses) and move to Step 3.
- **PR mode:** Reuse an existing issue/PR if one matches, otherwise create them from the worktree branch:

```bash
gh issue list --search '...'
gh issue create --title '<plan title>' --body '<what & why only>'
gh pr list --head <branch>
gh pr create --draft --base <default-branch> --head <branch> --title '...' --body-file <plan-file>
# update existing: gh issue edit <ID> / gh pr edit <ID>
```

Use plain single-quoted `--body '...'` or `--body-file <path>` for multi-line plans (no `$(...)` or heredocs). Issue body = what and why only, no steps or acceptance criteria. PR body = the full plan, linked to the issue.

## Step 3. Implementation

Implement the approved plan, working only in the worktree directory on its branch (optionally delegate execution to the `implement` skill). Re-read the plan from the PR body (or the plan artifact in local-branch mode) before the first edit. Make the smallest complete change, update per-feature specs via the `spec-docs` skill when applicable, and run the build or the relevant tests to verify before committing. Commit each logical unit of work; push when the step is complete (PR mode).

## Step 4. Review

Load and follow the `code-review` skill (delegating analysis to `ponytail-review` when installed) to review the full diff. In PR mode, review after the push succeeds and post findings to the PR; in local-branch mode, review `git diff <default-branch>...HEAD` and report findings in chat without posting to a PR. Address **Must fix** and **Should fix** findings as new commits on the same branch, then re-review the updated diff.

Report the implementation summary and review outcome to the user only after the push succeeds (PR mode) or the review is complete (local-branch mode).

## Step 5. Checks

Before requesting merge approval, make sure CI (PR mode) or the local build/tests (local-branch mode) pass.

PR mode — wait for CI to finish and pass:

```bash
gh pr checks <ID> --watch
```

If a check fails, fix it with a new commit, push, and re-run `gh pr checks <ID> --watch`. In local-branch mode, run the repo's local build/test commands instead and fix any failures the same way.

## Step 6. Merge & cleanup

Requires explicit user approval in both modes. Follow the `conventional-commits` skill for the squash subject and body.

PR mode — merge with `gh pr merge --squash`, then remove the worktree:

```bash
git worktree remove ../<dir>
```

Local-branch mode — from the default-branch checkout, run `git merge --squash <branch>` + `git commit` with a conventional subject and a bulleted *what & why* body (or `git merge --no-ff <branch>` to preserve branch commits), then clean up the worktree (native cleanup or `git worktree remove ../<dir>` + `git branch -D <branch>`). Push only if the repo has a remote and the user asks.
