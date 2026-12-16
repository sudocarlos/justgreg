---
name: skill-authoring
description: Conventions for authoring, editing, and auditing portable, multi-harness skills — triggerable frontmatter, progressive disclosure, signal density, scope boundaries, bundled-vs-user data splits, strict shell hygiene, and verification. Use when creating, editing, or auditing a skill's SKILL.md, references, templates, or scripts; for CLI script design details, pair with cli-design.
---

# Skill Authoring

Standing rules for skills you create, edit, or audit.

## Skill vs. bundled script vs. tool

- **Prose skill:** workflows, judgment, conventions, or orchestrating existing CLIs and tools.
- **Skill + bundled script (`scripts/`):** deterministic parsing/transforms, REST/API wrappers, or recurring multi-step logic the model should not re-derive inline every time.
- **MCP server or native tool (not a skill):** binary data, streaming/real-time events, stateful sessions, or end-to-end OAuth and multi-component auth flows.

## Frontmatter & triggering

- Every `SKILL.md` must have YAML frontmatter with `name` matching the skill's folder name (lowercase kebab-case).
- Write a crisp `description` stating **what** the skill does, **when** to use it, and (when easily confused with adjacent work) **when not** to use it. Avoid soft hedge qualifiers that let an agent rationalize skipping a default workflow.

## Progressive disclosure & signal density

- Keep `SKILL.md` concise and scannable — put the common path, core rules, and decision order first; push edge cases/pitfalls lower, and move bulky reference tables, templates, or detailed CLI examples into `references/`, `templates/`, or a bundled script's `--help`.
- Apply the deletion test to every section and bullet: if removing a line would not cause an agent to make a worse decision, cut it.
- Cut niche scar tissue left over from one-off projects that does not serve the plugin's users, but check `git log -p` before removing an unusual guardrail so you do not drop a real harness or regression fix.

## Scope boundaries & handoffs

- Keep one clear job per skill. Cross-link instead of duplicating rules already enforced by `AGENTS.md` or another skill.
- Keep vocabulary, file paths, and status/severity labels aligned across skills that chain together so handoffs need no translation layer.

## Bundled assets vs. user data

- **Skill-owned bundled assets** (`references/`, `scripts/`, `templates/`, read-only `data/`) live inside the skill directory. Reference them by relative path in prose and resolve them from the script's own location in code — never hardcode personal or absolute paths (`/home/<user>/...`, hardcoded usernames):

```python
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
CONFIG_FILE = SKILL_DIR / "references" / "config.txt"
```

- Error messages for missing bundled files name the relative path (e.g. `references/config.txt (relative to the skill)`), never a resolved personal home path.
- **User-generated data, config, and caches** (saved outputs, logs, `.env`, downloaded caches) live under the user's home/XDG directories (`$XDG_DATA_HOME`, `$XDG_CONFIG_HOME`, `$XDG_CACHE_HOME`, or `Path.home()` in Python) — **never** inside the skill directory, because plugin installs and upgrades overwrite skill directories.

## Bundled scripts

- Follow the `cli-design` skill for any bundled script: one root `scripts/<skill>.py` with subcommands, Python 3 stdlib by default, self-documenting `--help`, clean `stdout`/`stderr` separation, and offline unit tests.
- Document invocations portably (e.g. `python3 scripts/<tool>.py ...`, or `<tool> ...` if shimmed on `$PATH`).

## Harness-neutrality & strict shell hygiene

- Keep skill bodies harness-agnostic where possible: describe intent (e.g. "ask the user to confirm") rather than hardcoding harness-specific tool names unless the skill is explicitly harness-specific.
- Describe credential locations in prose rather than embedding literal secrets, private keys, or personal tokens in skill files.
- **Strict shell hygiene:** avoid `$(...)` command substitutions, heredocs (`<<`), and stdin body flags (passing `-` to `--body-file`) in skill snippets and scripts. Prefer plain single-quoted arguments, separate commands, or `--file <path>` / `--body-file <path>` so strict harness permission parsers do not reject or prompt on commands.

## Verify before finishing

- Search the skill directory for hardcoded personal paths and disallowed shell constructs (`$(...)`, `<<`, literal `~/` in code blocks, stdin body flags).
- Run every bundled script end-to-end and confirm its offline unit tests pass.
- Test with a real prompt (plus an adjacent non-matching prompt when triggering is subtle) to confirm the skill loads and the agent follows it cleanly.
