---
name: code-review
description: Review a branch diff or pull request for correctness, edge cases, and consistency with surrounding code, then post categorized findings to the PR. Use when reviewing your own PR before merge (plan-workflow Step 4) or when asked to review someone else's PR or branch.
---

# Code Review

Review the full diff for **correctness**, **edge cases**, and **consistency** with surrounding code and project patterns. Ignore pedantic formatting, missing docstrings (unless project rules require them), and anything a linter or typechecker already flags.

## Before you start

Check your session's available skills for `ponytail-review`. If installed, **load and use `ponytail-review` for Steps 1–2** (do not run both passes), still checking privacy/leak rules (Pillar 3) and spec-code-test alignment when `docs/specs/` exists, then report findings in Steps 3–4. If `ponytail-review` is not installed, run Steps 1–2 below unchanged.

## Step 1. Gather context and scope

```bash
git diff --name-only <base>...HEAD      # every touched file (replace <base> with default branch, e.g. main)
gh pr diff <ID> --name-only             # or list touched files via the PR
gh pr diff <ID>                         # full PR diff
```

Review every touched file: tests for real assertions, config/YAML for syntax and safety, `.md` files for doc accuracy. For source files, read the **full file**, not just the diff — local conventions, available imports, and existing helpers only show up in context. Check for `AGENTS.md` or `CONTRIBUTING.md` in the touched directories and hold the diff to those rules.

## Step 2. Review against the three pillars

1. **Correctness & edge cases** — logical bugs, off-by-one errors, null/undefined handling, unhandled promise/async states, missing boundary checks, improper resource cleanup, unhandled errors, breaking changes to signatures or API contracts used elsewhere.
2. **Consistency & idioms** — blends with surrounding style; does not reinvent an existing helper, constant, or utility; error messages, log levels, and type definitions match adjacent code.
3. **Test coverage, safety & privacy** — new edge cases and changed paths are covered by tests; no race conditions or side effects on shared state; flag unexpected outbound network calls, new telemetry/analytics/CDN links, leaked secrets or PII in logs/fixtures, and accidentally staged local harness configs (`.env`, `.agent-handoff.md`, `.claude/`, `.gemini/`).

- **Spec-code-test alignment (when `docs/specs/` exists)** — behavior changes update the matching per-feature spec and behavioral tests stay in sync with it (see the `spec-docs` skill).

## Step 3. Post findings

Group numbered findings into **Must fix** (bugs, security/data-loss risks, broken contracts), **Should fix** (missing tests on risky logic, real consistency or edge-case flaws, unnecessary code), and **Nice to have** (small improvements), skipping empty groups, each with a `file:line` reference. Check existing feedback first and skip anything already raised:

```bash
gh pr view <ID> --json reviews,comments
gh pr review <ID> --comment --body '...'    # consolidated review (plain single-quoted, no heredoc/pipe)
```

When there is no PR (e.g., reviewing a local branch in `plan-workflow` local-branch mode), skip `gh pr view` / `gh pr review` and report findings in chat only.

## Step 4. Output summary

Report in chat before finishing:

- Files reviewed, and any deliberately skipped with the reason
- Findings by group — **Must fix** and **Should fix** first, numbered with `file:line` references
- An explicit "looks good to merge" when the diff is clean, otherwise the fixes needed before merge
