# Harness Tool Mapping (OpenCode)

- **Approval — small / 1-file changes:** Call the `question` tool with a concise summary and explicit options (`(Recommended) Proceed`, `Cancel`). Never ask plain-text `"Proceed?"`.
- **Approval — multi-file / non-trivial changes:** Stay in or switch to read-only plan mode, explore with `read`/`grep`/`glob`/`shell` (V1: `bash`), present the concise plan, and confirm approval with the `question` tool before editing code.
- **Progress:** Track multi-step execution with `todowrite` when enabled (V1 default; V2 experimental behind `experimental.todo: true`), or keep a concise step list in chat when unavailable.
- **Structured choices & model tier:** Use the `question` tool (for example, selecting the `implementer` model in the `implement` skill; never change the parent session's model).
- **Subagents:** Invoke the `implementer` subagent (`harnesses/opencode/agents/implementer.md`) via the `subagent` tool (V1: `task`) with a self-contained prompt.
- **Browser QA & live web:** Use a configured browser MCP / Playwright tool for `webapp-qa` runs and live UI checks. Never claim a flow, console check, or viewport was verified unless actually observed in a real browser.
- **Worktrees:** Use worktree plugin tools (`worktree_create`, `worktree_list`, `worktree_remove`) when installed along with OpenCode's native `session.move` to adopt the worktree as the session's working directory; otherwise use `git worktree` via `shell` (V1: `bash`).
