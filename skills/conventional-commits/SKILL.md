---
name: conventional-commits
description: Write Conventional Commit messages and squash-merge subjects/bodies. Use whenever creating a git commit, amending a message, or squash-merging a PR with gh pr merge.
---

# Conventional Commits

Format: `<type>[scope]: <description>` in imperative mood.

- **Types**: `feat`, `fix`, `refactor`, `perf`, `test`, `docs`, `style`, `build`, `ci`, `chore`
- **Scope**: lowercase module or directory name; omit if app-wide
- **Header**: max 50 chars, no period, focus on why not how
- **Body**: one sentence explaining the motivation, then a bulleted summary of the change (one bullet per logical sub-change, up to 5), each wrapped at 72 chars; omit the whole body if the header suffices
- **Breaking**: append `!` after the type and add a `BREAKING CHANGE:` footer
- **Atomic**: one logical change per commit; squash fixups with `git rebase -i` before opening a PR

## Regular commit body

Single motivation sentence, then a bulleted summary:

```
feat(auth): support API token expiration

Allow callers to set an optional expiry on generated API tokens.

- add optional expires_at column and validation in token creation
- reject expired tokens with 401 in auth middleware
- add unit and integration tests for expired and non-expiring tokens
```

## Squash merges

A squash merge needs an explicit conventional-commit `--subject` and a `--body` of up to 5 bullets summarizing the change — get both right on the first try because protected `main` cannot be amended. Never accept the default `Merge branch '...' into 'main'`, and never rely on the PR title or description.

```bash
gh pr merge 45 --repo owner/repo --squash --delete-branch \
  --subject 'chore(deps): bump runtime versions' \
  --body '- update Node to 24.x in Dockerfile and CI workflows
- add CHANGELOG entry under [Unreleased]

closes #44

see pull request #45'
```

Use a plain single-quoted `--body '...'` (no `$(...)` command substitution or heredoc) to avoid triggering subshell permission prompts. Avoid apostrophes inside the body, or pass `--body-file <file>` if needed.

Without a PR (e.g., `plan-workflow` local-branch mode), merge natively and give the commit the same subject and body:

```bash
git checkout <default-branch>
git merge --squash <branch>
git commit -m 'chore(deps): bump runtime versions' -m '- update Node to 24.x in Dockerfile and CI workflows
- add CHANGELOG entry under [Unreleased]'
```

The `closes #N` and `see pull request #N` footers are PR-only.
