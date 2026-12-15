# Harness Tool Mapping (Claude Code)

- **Approval — small / 1-file changes:** Call `AskUserQuestion` with a concise summary and explicit options (`(Recommended) Proceed`, `Cancel`). Never ask plain-text `"Proceed?"`.
- **Approval — multi-file / non-trivial changes:** Call `EnterPlanMode`, explore with `Read`/`Grep`/`Glob`/`Bash`, draft the plan, and call `ExitPlanMode` for explicit user approval before editing code.
- **Progress:** Track multi-step execution with `TaskCreate` / `TaskUpdate` / `TaskList` / `TaskGet`.
- **Structured choices & model tier:** Use `AskUserQuestion` (for example, confirming `inherit` / `opus` / `sonnet` / `haiku` in the `implement` skill).
- **Subagents:** Call the `Agent` tool (`subagent_type: "justgreg:implementer"` or `"implementer"`) with the confirmed `model`; never change the parent session's model.
- **Browser QA & live web:** Use a configured Playwright or Chrome DevTools MCP server for `webapp-qa` runs and live UI checks. Never claim a flow, console check, or viewport was verified unless actually observed in a real browser.
- **Worktrees:** Prefer native `EnterWorktree` / `ExitWorktree` (or `Agent` worktree isolation) when available; otherwise use `git worktree` via `Bash`.
