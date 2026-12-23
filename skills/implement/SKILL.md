---
name: implement
description: Plan a task, confirm the implementation model tier with the user, and execute the approved plan in the implementer subagent. Use when delegating implementation of an approved plan to a dedicated subagent; skip for quick 1-file edits handled directly in the main session.
---

# Implement

Apply this workflow to the task the user asked for. Run each gate in order and wait for the user before continuing. Use your harness's native approval, choice-prompt, and subagent tools from your active `AGENTS.md`.

1. **Scope and plan:** Read the relevant code, then present a concise plan covering the approach, exact files to touch, and verification commands. If the plan adds or replaces a feature, skill, script, tool or module, run the `gitscout` skill and add its **Existing projects searched** line before asking for approval, even if the plan came from elsewhere; skip only bug fixes, docs and small edits. Get explicit user approval on the plan. If a user-approved plan already exists in this session or PR body (e.g., from `plan-workflow`), skip directly to step 2 instead of re-planning. If that plan needs the **Existing projects searched** line but lacks it, search first, and return for approval only if the findings change the plan.
2. **Confirm implementation model tier:** Ask the user which model tier (and reasoning effort, if your harness separates it) should run the `implementer` subagent (mark the best fit for the task's complexity as `(Recommended)`):
   - Same as current session (`inherit`)
   - Larger/reasoning model for complex multi-file work
   - Faster/lighter model for straightforward tasks
   - Never change the parent session's own model; apply the chosen tier only to the subagent run.
3. **Launch `implementer`:** Spawn the `implementer` subagent once with a complete, self-contained prompt containing the approved plan, exact file paths with relevant context, constraints, and build/test verification commands. If the custom `implementer` agent is not installed in your harness, run a general subagent with inline implementer instructions (no re-planning, smallest complete change, run verification). Wait for the subagent to finish before continuing. Do not nest worktrees: when called from `plan-workflow`, the subagent inherits the existing feature worktree; use native subagent worktree isolation only when invoked standalone.
4. **Verify yourself:** Read the changed files and re-run the verification commands. Fix small issues directly; for major issues, report findings and let the user decide whether to re-run from step 2 with another model tier.
5. **Summarize:** Report at a glance what changed, the verification results, and the model tier that ran the implementation.
