---
title: Supported Harnesses
description: How justgreg maps one set of 15 skills onto native tools across Antigravity, Claude Code, Codex, and OpenCode.
---

`justgreg` keeps all 15 `skills/<name>/SKILL.md` files and `rules/AGENTS.md` 100% harness-neutral. Each harness gets a small, symmetrical tool-mapping file under `harnesses/<harness>/AGENTS.md` so approval prompts, subagents, and browser checks always use native capabilities.

## Capability matrix

| Capability | Antigravity | Claude Code | Codex (CLI / App) | OpenCode |
| :--- | :--- | :--- | :--- | :--- |
| **Plan & Approval UI** | `ask_question`, plan artifact (`RequestFeedback: true`), `update_steps` | `AskUserQuestion`, `EnterPlanMode` / `ExitPlanMode`, `TaskCreate` / `TaskUpdate` | `request_user_input`, `update_plan` | `question`, read-only plan mode (`todowrite` when enabled) |
| **Subagents** | `invoke_subagent` (`agents/implementer.md`) | `Agent` (`harnesses/claude-code/agents/implementer.md`) | `spawn_agent` (`harnesses/codex/agents/implementer.toml`) | `subagent` (V1: `task`) (`harnesses/opencode/agents/implementer.md`) |
| **Rule Injection** | Root `rules/AGENTS.md` + `hooks.json` (`SessionStart`) | `hooks/claude-code-hooks.json` (`SessionStart`, `CLAUDE_PLUGIN_ROOT`) | `hooks/codex-hooks.json` (`SessionStart`, `PLUGIN_ROOT`) | `.opencode/plugins/justgreg.js` (V1 & V2, child-session gated) |
| **Rule Injection Setup** | Put `node` on `PATH` for the tool-mapping hook | Put `node` on `PATH` | Put `node` on `PATH`, review and trust justgreg’s `SessionStart` hook in `/hooks` (CLI) or **Settings → Hooks** (desktop), then start a new session. Review the hook again when it changes. [Codex hook trust](https://learn.chatgpt.com/docs/hooks#review-and-trust-hooks) | Runs in the OpenCode plugin process |
| **Browser QA** | Built-in `browser` subagent | Playwright / Chrome DevTools MCP | Playwright / Chrome DevTools MCP | Configured browser MCP |
| **Plugin Manifest** | `.antigravity-plugin/plugin.json` | `.claude-plugin/plugin.json` + `marketplace.json` | `.codex-plugin/plugin.json` + `.agents/plugins/marketplace.json` | `package.json`, `index.js`, `.opencode/plugins/` |

## Child-session safety

Top-level sessions receive the planning and approval controller rules, while child subagents (such as `implementer`) are kept free of controller planning loops so they execute approved plans directly without re-planning.

## Verifying parity

Maintainers can run the bundled automated verification suite from the repository root:

```bash
node --test tests/verify.mjs
```

It validates every JSON manifest, `SessionStart` hook output for Antigravity, Claude Code, and Codex, OpenCode V1/V2 skill loading and child-session rule gating, `AGENTS.md` parity, and strict shell hygiene across all 15 skills.
