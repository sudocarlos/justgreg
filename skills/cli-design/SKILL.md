---
name: cli-design
description: Design, build, or refactor Python or shell CLI tools and skill scripts for both humans and AI agents — single root command, subcommand grammar, standard flags (-n/--limit, --json, --dry-run, -V/--version, --debug), self-documenting --help, stdout/stderr separation, semantic exit codes, XDG/home user state, TLS/timeout safety, and offline unit tests. Use whenever creating, extending, or reviewing a CLI or bundled skill script; skip for one-off throwaway shell commands.
---

# CLI design

Apply these rules whenever creating, extending, or refactoring a CLI tool or skill script. Every CLI should feel effortless to a human at a terminal **and** predictable, token-efficient, and auto-approvable to an AI agent. `skills/gitscout/scripts/gitscout.py` is the reference implementation in this plugin.

## 1. Single root entry point & portable invocation

- **Expose one root script per tool or skill** (`scripts/<tool>.py`), never a loose folder of standalone `*.py` scripts. Put shared helpers in non-executable `_*.py` modules imported by the root script.
- **Keep skill invocations portable**: document skill scripts as `python3 scripts/<tool>.py <subcmd>` (or `<tool> <subcmd>` if shimmed on `$PATH`) so they work inside installed plugin caches without editing user `$PATH`. For standalone user CLIs, make `<tool>` executable (`chmod +x`) and install it onto `$PATH`.
- **Why this matters for agents**: harnesses generalize command approvals by `<binary> <subcommand>` prefix, keeping read-only subcommands auto-approvable while mutating subcommands stay gated. Never wrap call sites in `uvx --with ...` or inline heredocs.

## 2. Two-tier dependency policy

| Tier | When to use | Shebang & packaging |
| :--- | :--- | :--- |
| **Tier 1: Python 3 stdlib (Default)** | HTTP/REST JSON APIs, CSV/JSON transforms, file/archive inspection, SQLite | `#!/usr/bin/env python3` (`argparse`, `urllib.request`, `json`, `ssl`, `csv`, `sqlite3`, `pathlib`). Fast cold start, works offline and inside sandboxes. |
| **Tier 2: PEP 723 inline script** | Complex parsing or vendor SDKs genuinely needing third-party packages (get explicit user approval before adding dependencies) | `#!/usr/bin/env -S uv run --script` with a `# /// script` block pinning `dependencies = [...]`. Callers still run `<tool> <subcmd>` directly. |

## 3. Command grammar & subcommands

- **Single-resource tools** use `<tool> <verb>`:
  ```bash
  gitscout search "rate limiter" --github-only -n 5
  gitscout peek owner/repo README.md --max 16000
  ```
- **Multi-resource tools** use `<tool> <noun> <verb>` (nest at most 2 levels):
  ```bash
  mytool job list --status failed -n 20
  mytool job retry 42 --dry-run
  ```
- **Reuse standard verbs before inventing synonyms:**
  - Read: `search`, `list`, `get` / `inspect` / `peek`, `tree`, `grep`, `file`
  - Write: `create`, `update`, `delete`, `submit`
  - Diagnostics: `validate`, `doctor` (checks config, auth, and connectivity in one command)

## 4. Standard flags & non-interactive ergonomics

| Flag | Purpose |
| :--- | :--- |
| `-n, --limit N` | Cap list/search output with a sensible default (`10`–`50`) so unbounded queries never flood a terminal or agent context window |
| `--json` | Emit pure, valid JSON to `stdout` on every subcommand |
| `--dry-run` | **Mandatory on every mutating subcommand** — prints the planned request/diff without changing disk or remote state |
| `-V, --version` | Print `<tool> <semver>` on the root parser |
| `--debug` | Print request URLs and full tracebacks to `stderr` when diagnosing failures (redact `Authorization` headers, tokens, and secret query parameters) |
| `--save` *(optional)* | When raw capture helps, write JSON under user data (`$XDG_DATA_HOME/<tool>/`, mode `0o600` if sensitive) and log `Saved: <path>` to `stderr` |

Input ergonomics:
- **Never block on interactive TTY prompts (`input()`, `getpass()`) by default**: agents run non-interactively; blocking on stdin hangs the turn. Fail immediately with exit `2` naming the missing flag or environment variable.
- **Normalize obvious input variants**: accept both `owner/repo` and `https://github.com/owner/repo` instead of failing on formatting trivia.
- **Accept `--file <path>` for multi-line or bulk payloads**: avoid requiring shell heredocs (`<<`) in agent-facing workflows so strict harness permission parsers do not reject commands.

## 5. Self-documenting `--help`

- Pass `formatter_class=argparse.RawDescriptionHelpFormatter` and an `epilog` containing copy-pasteable `Examples:` on both the root parser and every subparser.
- Document recognized environment variables (`Environment:`) in the root `--help` epilog when the tool reads env vars.
- Keep `SKILL.md` short (progressive disclosure): let `--help` carry flags, defaults, choices, and concrete examples.

## 6. Stream discipline, errors & exit codes

- **Strict `stdout` vs `stderr` separation:**
  - `stdout`: primary data only (human summary/table by default; valid JSON when `--json` is set).
  - `stderr`: progress notes, warnings, `Saved: <path>`, truncation footers, and errors.
- **Actionable errors without tracebacks:** catch HTTP, network, validation, and missing-config errors; print *what failed + why + how to fix it*. Reserve full tracebacks for `--debug`.
- **Semantic exit codes:**
  - `0` — Success (including empty `search`/`list` returning `[]`)
  - `1` — Runtime, API, or network error
  - `2` — Usage, input validation, or missing configuration/credential error

## 7. User state, credentials & network safety

- **Store user state under user home/XDG, never inside a skill directory** (plugin upgrades overwrite skill directories):
  - Config & credentials: `$XDG_CONFIG_HOME/<tool>/` (fallback `Path.home() / ".config" / tool`)
  - Persistent user data: `$XDG_DATA_HOME/<tool>/` (fallback `Path.home() / ".local" / "share" / tool`)
  - Re-downloadable caches: `$XDG_CACHE_HOME/<tool>/` (fallback `Path.home() / ".cache" / tool`)
- **Safe `.env` loader (only when needed; no shell `eval` or `$VAR` interpolation, and never echo raw secrets):**
  1. `./.env` in `Path.cwd()` wins so workspace credentials override stale shell exports.
  2. Existing process environment (`os.environ`) applies next.
  3. `$XDG_CONFIG_HOME/<tool>/.env` (if present) fills remaining unset variables.
- **Keep TLS verification enabled:** use `ssl.create_default_context()` and keep certificate and hostname verification on.
- **Bound every network & archive read:** always pass `timeout=` (e.g. `20`–`25`s) and enforce response/decompression byte caps.
- **Scope auth headers by host:** only attach bearer/API tokens to the intended API origin — never leak credentials when following redirects or fetching from auxiliary CDN/raw hosts.
- **No phone-home by default:** omit telemetry, analytics, and background update checks unless explicitly requested and opt-in.

## 8. Pre-ship checklist

- [ ] Single root script (`prog="<tool>"`) with clean subcommands; stdlib-only unless third-party deps are approved and pinned via PEP 723
- [ ] Root `--help` and every `<subcmd> --help` render copy-pasteable `Examples:` via `RawDescriptionHelpFormatter`
- [ ] Standard flags wired where applicable (`-V/--version`, `--debug`, `--json`, `-n/--limit` on lists/searches, `--dry-run` on mutations)
- [ ] `stdout` emits pure data; progress, warnings, truncation notes, and errors go to `stderr`
- [ ] Non-interactive by default; exit `0` success, `1` runtime/API error, `2` validation/missing-config error
- [ ] User state under home/XDG (not skill dir); TLS verification on, `timeout=` and byte caps set; offline unit tests pass without hitting the network or real `.env`
