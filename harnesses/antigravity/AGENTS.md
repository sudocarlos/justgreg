# Harness Tool Mapping (Antigravity)

- **Approval — small / 1-file changes:** Call `ask_question` with a concise summary and explicit options (`(Recommended) Proceed`, `Cancel`). This overrides `ask_question`'s default guidance against yes/no prompts — never ask plain-text `"Proceed?"`.
- **Approval — multi-file / non-trivial changes:** Write a plan artifact via `write_file` with `ArtifactMetadata: { UserFacing: true, RequestFeedback: true }` so the user gets the native **Proceed** button.
- **Progress & status:** Track multi-step execution with `update_steps` and phase transitions with `update_focus`. Do not use `manage_task` as a checklist (it only manages background shell processes).
- **Structured choices & model tier:** Use `ask_question` (for example, confirming `inherit` / `pro` / `flash` / `flash_lite` in the `implement` skill).
- **Subagents:** Call `invoke_subagent` with `TypeName: "implementer"` and the confirmed `Model` tier; never change the parent session's model.
- **Browser QA & live web:** Delegate live web navigation and `webapp-qa` runs to the built-in `browser` subagent via `invoke_subagent` (`TypeName: "browser"`, `Model: "flash"` by default). Verify every reported URL, outcome, and screenshot path against `BROWSER_HOST_FACTS` before citing it.
- **Worktrees:** Use `invoke_subagent` with `Workspace: "share"` (or `"branch"`) for isolated subagent implementation (`implementer`) when not already inside a feature worktree; for main-session worktrees, use `git worktree` via `run_command`.
