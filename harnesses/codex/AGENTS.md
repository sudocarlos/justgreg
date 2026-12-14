# Harness Tool Mapping (Codex)

- **Approval — small / 1-file changes:** Call `request_user_input` when available, or present a concise numbered choice prompt (`1. Proceed (Recommended)`, `2. Cancel`) — never a bare plain-text `"Proceed?"`.
- **Approval — multi-file / non-trivial changes:** Publish the step-by-step plan via `update_plan` and get explicit user approval before editing code.
- **Progress:** Track multi-step execution with `update_plan`.
- **Structured choices & model tier:** Use `request_user_input` (when available) or a concise numbered option prompt to confirm both `model` and `reasoning_effort` (`low`, `medium`, `high`) before spawning an `implementer`.
- **Subagents:** Call `spawn_agent` with `fork_turns: "none"`, explicit `model` and `reasoning_effort`, and `agent_type: "implementer"` (when `implementer.toml` is installed in the Codex agents directory) or inline `implementer` instructions. Wait with `wait_agent` using bounded 5–10 minute timeouts (`timeout_ms: 300000`–`600000`).
- **Browser QA & live web:** Use a configured Playwright or Chrome DevTools MCP server for `webapp-qa` runs and live UI checks. Never claim a flow, console check, or viewport was verified unless actually observed in a real browser.
- **Worktrees:** Prefer native `create_worktree` (`workspaceRoot`) in Codex CLI or App UI branch controls ("Create branch" / "Hand off to local"); avoid manual `git worktree add` in Codex App (leaves UI bound to the parent checkout).
