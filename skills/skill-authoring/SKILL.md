---
name: skill-authoring
description: Conventions for authoring and editing skills — self-contained relative paths, pinned binary dependencies, security hygiene, and end-to-end verification. Use when creating or editing a skill's SKILL.md, scripts, references, or templates.
---

# Skill Authoring

Standing preferences for skills you create or edit. Apply them at creation time, not as a retrofit pass.

## Self-containment (always-on)

- Never mention, reference, or rely on system or home paths (`~/...`, `/home/<user>/...`) for files a skill owns. Place supporting files inside the skill directory (`data/`, `references/`, `scripts/`, `templates/`) and reference them by **relative path** everywhere: `SKILL.md` prose, script code, error messages, and docstrings.
- Do not bootstrap skill data from scratch or temp directories that may be pruned; snapshot persistent datasets into the skill's `data/` directory so the skill owns them.
- Write-side outputs (append logs, crawl results) also go under the skill's `data/` directory.
- Tool shims on `PATH` may legitimately point at an absolute install path, but skill docs should describe them portably (e.g., "run `python3 scripts/<tool>.py ...`, or `<tool>` if shimmed on `PATH`").

## Scripts that read bundled files

Resolve bundled paths from the script's own location, never `os.path.expanduser`:

```python
SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_GLOBS = [os.path.join(SKILL_DIR, "data", "*.jsonl")]
CONFIG_FILE = os.path.join(SKILL_DIR, "references", "config.txt")
```

Error messages for missing bundled files name the relative path (e.g., `references/config.txt (relative to the skill)`), never a resolved personal home path.

## Bundled binary dependencies

- Check what upstream actually publishes before promising verification: if a release ships no checksum file, signature, or attestation, never present a plain TLS download as verified. Instead, pin SHA-256 digests in a local checksums file whose header records provenance (release URL, source commit, date) and the update checklist.
- Resolution order in code: explicit env override -> `PATH` -> cached pinned binary (digest re-checked on every run) -> download the pinned release asset. Never execute a download whose digest mismatches the pin; refuse and discard it.
- Pin the tool version in the bootstrap code and bump it together with the checksum file. Never auto-follow "latest".
- Cache downloaded binaries under `$XDG_CACHE_HOME/<skill>/` — derived, re-downloadable state, never under the skill's `data/`. Document the cache location, safe reset procedure, and env override.
- Verify any checksum pin against a fresh upstream download before shipping it.

## Frontmatter & metadata

- Every `SKILL.md` must have YAML frontmatter with `name` matching the skill's folder name (lowercase kebab-case) and a clear, non-empty `description` stating both **what** the skill does and **when** to use it.
- Keep skill bodies harness-agnostic where possible: describe intent (e.g., "ask the user to confirm") unless the skill is explicitly harness-specific.

## Security & shell hygiene

- Describe credential locations and sensitive paths in prose rather than pasting literal secrets, private keys, or verbatim personal tokens into skill files.
- Never embed personal tokens or host-specific credentials in skill scripts or references.
- **Strict shell hygiene:** Avoid `$(...)` command substitutions, heredocs (`<<`), and stdin body flags (passing `-` to `--body-file`) in skill snippets and scripts. Prefer plain single-quoted arguments (`--body '...'`), separate commands, or `--body-file <path>` so strict harness permission parsers do not reject or prompt on commands.

## Verify before finishing

- Search the skill directory for unintended home/system path references (`~/`, `expanduser`, personal usernames) and disallowed shell constructs (`$(...)`, `<<`, stdin body flags) in instructions and code.
- Run every bundled script end-to-end once to verify relative paths resolve cleanly and tests/self-checks pass.
- If a script bootstraps an external binary, test its resolution path with the binary absent from `PATH`.
