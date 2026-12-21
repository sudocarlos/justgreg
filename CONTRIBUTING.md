# Contributing to justgreg

Maintainer guide for developing `justgreg` itself. This file is **not** loaded as part of the installed plugin — end-user plugin rules live in `rules/AGENTS.md`.

> **Invariant:** Last verified `2026-12-15`. Harness CLIs and tool catalogs evolve quickly. Always check the **Official References** row first before changing harness tool mappings, and fall back to the harness's live tool list where a harness does not publish full App/CLI wire names (Antigravity App/CLI, Codex). Whenever an official reference or live tool list disagrees with the table below, update this file.

---

## Supported Harness Capability Matrix

| Capability | Antigravity | Claude Code | Codex (CLI / App) | OpenCode |
| :--- | :--- | :--- | :--- | :--- |
| **Official References** | [SDK Tools](https://antigravity.google/docs/sdk/tools/) (SDK wire names), [Hooks](https://antigravity.google/docs/hooks/), [SDK Lifecycle](https://antigravity.google/docs/sdk/lifecycle/) (+ live App/CLI tool list) | [Tools Reference](https://code.claude.com/docs/en/tools-reference) | [Config Reference](https://learn.chatgpt.com/docs/config-file/config-reference), [Subagents](https://learn.chatgpt.com/codex/agent-configuration/subagents) (+ live tool list; no single tool table) | [Tools](https://opencode.ai/docs/tools/) |
| **Read / Edit / Write** | `read_file`, `edit_file`, `write_file` | `Read`, `Edit`, `Write` | `shell`, `apply_patch` | `read`, `edit`, `write`, `patch` (GPT models) |
| **Search / Find** | `run_command` (`grep`/`find`) | `Glob`, `Grep` | `shell` | `glob`, `grep` |
| **Shell & Background** | `run_command` (`BypassSandbox`, `IsDaemon`, `NotificationTimeoutSeconds`), `manage_task` | `Bash` | `shell` (sandboxed: `read-only` / `workspace-write`) | `shell` (V2; V1 used `bash`) |
| **Plan & Progress** | `update_steps`, `update_focus`, plan artifact (`RequestFeedback: true`) | `EnterPlanMode`, `ExitPlanMode`, `TaskCreate`/`TaskGet`/`TaskList`/`TaskUpdate` (`TodoWrite` off by default unless `CLAUDE_CODE_ENABLE_TASKS=0`) | `update_plan` | Read-only plan mode (V1 had `todowrite`) |
| **Ask User** | `ask_question` (multi-choice / multi-select) | `AskUserQuestion` | `request_user_input` (or numbered choice prompt) | `question` |
| **Subagents** | `invoke_subagent` (`self`, `research`, `browser`, `image-generator`, custom `agents/*.md`; `Model`: `inherit`/`pro`/`flash`/`flash_lite`; `Workspace`: `inherit`/`share`/`branch`), `define_subagent`, `manage_subagents`, `send_message` | `Agent` (`model`: `inherit`/`opus`/`sonnet`/`haiku`; supports nested subagents up to 3 deep) | `spawn_agent` (`fork_turns: "none"`, explicit `model` + `reasoning_effort`, `agent_type` from `~/.codex/agents/`), `followup_task`, `wait_agent`, `list_agents` | `subagent` (V2 background + `sessionID`; V1 used `task`; agents use `mode: subagent` frontmatter) |
| **Multi-Agent / Workflow** | `run_workflow` (Python), `swarm` (only when user invokes `/swarm`) | Nested `Agent`, `Workflow`, `SendMessage`/`ListAgents` | `spawn_agent` fan-out + `wait_agent` | `subagent` fan-out, `execute` (Code Mode) |
| **Skills Loading** | Auto-discovered `skills/*/SKILL.md` | `Skill` tool + auto-discovery | Auto-discovered `./skills/` | `skill` tool + `.opencode/plugins/` |
| **Browser & Web** | `browser` subagent (host-verified via `BROWSER_HOST_FACTS`, staged under `browser_sandbox/`), `search_web` | `WebSearch`, `WebFetch`; Playwright or Chrome DevTools MCP | Playwright / Chrome DevTools MCP | `webfetch`, `websearch`, `browser` (desktop Code Mode) or configured MCP |
| **Worktrees** | `git worktree` via `run_command` or `invoke_subagent(Workspace: "share"\|"branch")` | `EnterWorktree` / `ExitWorktree` (or `git worktree` via `Bash`) | CLI `create_worktree` (`workspaceRoot`); App UI ("Create branch", "Hand off to local") | `worktree_create` / `worktree_list` / `worktree_remove` (plugin) + `session.move` (native), or `git worktree` via `shell` |
| **Scheduling / Timers** | `schedule` (one-shot / cron) | `CronCreate` / `CronDelete` / `CronList`, `RemoteTrigger` (cloud) | External | External |
| **Hooks & Lifecycle** | `hooks.json` runs the tool-mapping `SessionStart` script via a relative path with `node` | `hooks/claude-code-hooks.json` runs the `SessionStart` script with `node` from `CLAUDE_PLUGIN_ROOT` | `hooks/codex-hooks.json` runs the `SessionStart` script with `node` from `PLUGIN_ROOT` after the user trusts the hook. [Codex plugin hooks](https://learn.chatgpt.com/docs/hooks#plugin-bundled-hooks) | In-process JS/TS plugin (`index.js`, `.opencode/plugins/justgreg.js`) |
| **Manifests & Marketplaces** | `.antigravity-plugin/plugin.json` | `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` | `.codex-plugin/plugin.json`, `.agents/plugins/marketplace.json` | `package.json`, `index.js`, `.opencode/plugins/`, `.opencode/INSTALL.md` |
| **Native Install** | `agy plugin install https://github.com/sudocarlos/justgreg` | `/plugin marketplace add sudocarlos/justgreg` -> `/plugin install justgreg@justgreg-marketplace` | `codex plugin marketplace add sudocarlos/justgreg` -> `codex plugin add justgreg@justgreg-marketplace` (or `/plugins`) | `opencode.json` V1 `"plugin"` / V2 `"plugins"` with `justgreg@git+https://github.com/sudocarlos/justgreg.git` |

---

## Harness-Specific Gotchas

- **Antigravity**
  - `manage_task` manages background shell processes (`list`/`status`/`send_input`/`kill`) — it is **not** a todo list. Use `update_steps` for checklists.
  - `.antigravity-plugin/plugin.json` silently discards unknown top-level keys (there are no `rules` or `agents` path overrides). Stick to documented fields (`name`, `displayName`, `version`, `description`, `logo`, `author`, `homepage`, `repository`, `suggestedPrompts`, `disabled`), and keep Antigravity's `rules/AGENTS.md` and `agents/implementer.md` at repo root so `agy plugin install` works without symlinks or copy steps.
  - Never cite `browser` subagent outcomes or screenshots unless verified in `BROWSER_HOST_FACTS`.
  - Plugin UI links must key on the install directory (`customization://<dir>`), never `plugin://`.
- **Claude Code**
  - Strict shell permission parsers prompt on command substitutions (`$(...)`), heredocs (`<<`), pipes (`|`), and stdin redirection (`--body-file -`).
  - Use `EnterPlanMode` / `ExitPlanMode` for planning gates and `AskUserQuestion` for structured choices.
- **Codex (CLI & App)**
  - `spawn_agent` defaults to `fork_turns: "all"`, which copies the full transcript and rejects `model`, `reasoning_effort`, and `agent_type` overrides. Always pass `fork_turns: "none"` for clean isolated workers.
  - Always set **both** `model` and `reasoning_effort` on `spawn_agent`; setting `model` alone silently resets effort to that model's default.
  - `wait_agent` is event-driven — use bounded 5–10 minute stretches (`timeout_ms: 300000`–`600000`) instead of short polling.
  - In Codex App, manual `git worktree add` leaves the App UI bound to the parent checkout; prefer native `create_worktree` or App UI branch controls when sandboxed.
- **OpenCode**
  - OpenCode V1 reads `"plugin": [...]` in `opencode.json`; V2 (2.0.4+) reads `"plugins": [...]`.
  - Subagent definitions use `mode: subagent` frontmatter (see `harnesses/opencode/agents/implementer.md`), not Antigravity's `subagent: true` + `tools: [...]`.

---

## Vendoring & Authoring Rules

1. **Skills name actions; `rules/AGENTS.md` holds shared rules; `harnesses/<harness>/AGENTS.md` names tools.** Keep all 15 `skills/<name>/SKILL.md` files and `rules/AGENTS.md` 100% harness-neutral (no `harnesses/*/skills/` duplicates and no harness-specific sections in `rules/AGENTS.md`). Put harness-native approval UI, progress, subagent, and browser tool mappings symmetrically under `harnesses/<harness>/AGENTS.md`:
   - Antigravity: `rules/AGENTS.md` (auto-loaded at plugin root) + `harnesses/antigravity/AGENTS.md` (auto-injected by root `hooks.json` -> `hooks/session-start.mjs antigravity`)
   - Claude Code: `rules/AGENTS.md` + `harnesses/claude-code/AGENTS.md` (composed and auto-injected by `hooks/claude-code-hooks.json` -> `hooks/session-start.mjs claude-code`)
   - Codex: `rules/AGENTS.md` + `harnesses/codex/AGENTS.md` (composed and injected by the trusted `SessionStart` hook in `hooks/codex-hooks.json`)
   - OpenCode: `rules/AGENTS.md` + `harnesses/opencode/AGENTS.md` (composed and auto-injected on top-level sessions by `.opencode/plugins/justgreg.js`)
2. **Keep child subagents free of controller planning rules.** Never hook `SubagentStart` for planning/approval rules, and keep OpenCode's `parentID` child-session guard intact so `implementer` executes approved plans without re-planning.
3. **Ship everything inside the plugin.** Never add scripts or instructions that edit a user's personal harness config files (`config.json`, `settings.json`, etc.).
4. **Strict shell hygiene in skills and harnesses.** Inside `skills/` and `harnesses/`:
   - No `$(...)` command substitutions, heredocs (`<<`), or `--body-file -` stdin redirections (prefer plain single-quoted `--body '...'`, separate commands, or `--body-file <path>`).
   - No absolute or home paths (`/Users/...`, `/home/...`, `~/...`, `os.path.expanduser`); resolve bundled files relative to the skill or script directory.
5. **Keep `justgreg` standalone.** Do not bundle or require companion plugins like `ponytail` (optional delegation when a companion skill is already installed is fine).

---

## Versioning, Changelog & Verification Checklist

- **Versioning:** Semantic Versioning (`vMAJOR.MINOR.PATCH`). Pre-1.0 releases start at `0.1.0`.
- **Automatic version bumps:** Every user-facing plugin change (changes under `rules/`, `harnesses/`, `hooks/`, `hooks.json`, `skills/`, `agents/`, `.opencode/`, or `index.js`) **must** bump the version across all 5 manifests and add a matching entry in `CHANGELOG.md` as part of the change so plugin managers and users detect updates cleanly:
  - `fix` / behavior tweak -> **patch** (`0.1.0` -> `0.1.1`)
  - `feat` / new skill or capability -> **minor** (`0.1.1` -> `0.2.0`)
  - breaking change (`!`) -> **major** (or minor while pre-1.0 if explicitly decided)
  - Skip version bumps for docs/site-only (`site/`, `README.md`, `CONTRIBUTING.md`) or internal test/CI/chore changes that do not alter the shipped plugin.
- **Changelog:** Record user-facing changes in `CHANGELOG.md` (Keep a Changelog format) under the new `## [X.Y.Z] - YYYY-MM-DD` heading when bumping the version (or under `## [Unreleased]` for staged work not yet bumped).
- **Bump version in all 5 manifests together:**
  1. `.antigravity-plugin/plugin.json`
  2. `.claude-plugin/plugin.json`
  3. `.claude-plugin/marketplace.json` (`plugins[0].version`)
  4. `.codex-plugin/plugin.json`
  5. `package.json`
- **Verify before committing or releasing:**
  - Run `node --test tests/verify.mjs` (validates every JSON manifest, `SessionStart` hook output for Claude Code & Codex, OpenCode V1/V2 skill loading + child-session rule gating, `AGENTS.md` core parity, and shell hygiene).
  - Run bundled scripts end-to-end (e.g., `python3 skills/gitscout/scripts/gitscout.py search "alpine.js" --github-only --limit 3`).
