---
name: skill-authoring
description: Conventions for authoring and editing portable, multi-harness skills — triggerable frontmatter, progressive disclosure, bundled-vs-user data boundaries, strict shell hygiene, and verification. Use when creating or editing a skill's SKILL.md, references, templates, or scripts; for CLI script design details, pair with cli-design.
---

# Skill Authoring

Standing rules for skills you create or edit. Apply them at creation time, not as a retrofit pass.

## Frontmatter & triggering

- Every `SKILL.md` must have YAML frontmatter with `name` matching the skill's folder name (lowercase kebab-case).
- Write a crisp `description` stating **what** the skill does, **when** to use it, and (when easily confused with adjacent work) **when not** to use it.

## Progressive disclosure

- Keep `SKILL.md` concise and scannable — put the core rules and decision order in `SKILL.md`, and push bulky reference tables, templates, or detailed CLI examples into `references/`, `templates/`, or a bundled script's `--help`.
- Never pad a skill with boilerplate nobody needs.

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
