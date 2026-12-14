---
name: plan-workflow
description: End-to-end workflow for non-trivial feature, bug fix, or refactor work - plan and get approval, set up a git worktree, open a GitHub issue and draft PR, implement, review, and merge. Default for all non-trivial code changes unless the user explicitly asks to work directly on the default branch (including when a review or design discussion shifts into implementation).
---

# Plan Workflow

Phases run in one session. Explore the codebase with your harness's read/search tools, draft the plan using the planning and approval workflow in your active `AGENTS.md`, and get **explicit approval before editing code**. Track multi-step execution with your harness's native progress/checklist tool.

## Step 1. Worktree & branch

Create or reuse the feature worktree and branch before opening a draft PR. Prefer your harness's native worktree tool from the active `AGENTS.md` (**Worktrees** bullet), falling back to `git worktree`:

```bash
git worktree list                                        # reuse if one exists
git worktree add -b <branch> ../<dir> <default-branch>   # new branch (usually main)
git worktree add ../<dir> <existing-branch>              # existing branch
```

Continuing an existing PR? Get the branch first with `gh pr view <ID> --json headRefName`.

If the branch has no commits ahead of `<default-branch>` yet, push an initial commit so GitHub accepts the draft PR:

```bash
git commit --allow-empty -m "chore: start <branch>"
git push -u origin <branch>
```

## Step 2. Issue + draft PR

Reuse an existing issue/PR if one matches, otherwise create them from the worktree branch.

```bash
gh issue list --search '...'
gh issue create --title '<plan title>' --body '<what & why only>'
gh pr list --head <branch>
gh pr create --draft --base <default-branch> --head <branch> --title '...' --body-file <plan-file>
# update existing: gh issue edit <ID> / gh pr edit <ID>
```

Use plain single-quoted `--body '...'` or `--body-file <path>` for multi-line plans (no `$(...)` or heredocs). Issue body = what and why only, no steps or acceptance criteria. PR body = the full plan, linked to the issue.

## Step 3. Implementation

Implement the approved plan, working only in the worktree directory on its branch (optionally delegate execution to the `implement` skill). Re-read the plan from the PR body before the first edit. Make the smallest complete change, update per-feature specs via the `spec-docs` skill when applicable, and run the build or the relevant tests to verify before committing. Commit each logical unit of work; push when the step is complete.

## Step 4. Review

After the push succeeds, follow the `code-review` skill to review the full diff and post findings to the PR. Address **Must fix** and **Should fix** findings as new commits on the same branch, then re-review the updated diff.

Report the implementation summary and review outcome to the user only after the push succeeds.

## Step 5. Wait for checks

Before requesting merge approval, wait for CI to finish and pass:

```bash
gh pr checks <ID> --watch
```

If a check fails, fix it with a new commit, push, and re-run `gh pr checks <ID> --watch`.

## Step 6. Merge & cleanup

Requires explicit user approval. Follow the `conventional-commits` skill for the squash subject and body. After the PR merges, remove the worktree:

```bash
git worktree remove ../<dir>
```
