---
name: gitscout
description: Scout GitHub and GitLab for existing open-source code, tools, and conventions before building anything from scratch. Use before designing a new feature, skill, module, or standard; skip for trivial local helpers or edits to existing codebase files.
---

# gitscout — scout existing code & conventions before building

One stdlib-only command that answers "has someone already built this, and how is it done elsewhere?" across **GitHub** and **GitLab** before designing a new feature, skill, or standard. Run `python3 scripts/gitscout.py ...` from this skill directory (or `gitscout ...` if shimmed on `PATH`). No login and no `gh` CLI required.

## When to use

- Starting a new feature, skill, or module -> run `search "<keywords>"` first.
- Looking for coding conventions or standards to adopt (naming, layout, licensing) -> search for real examples, then `peek` a few files.

## Commands

Run `python3 scripts/gitscout.py --help` (or `<subcmd> --help`) for all flags (`--github-only`, `--gitlab-only`, `--no-gitlab`, `--ref`, `--max`, `--json`, `--debug`, `--version`). Common invocations:

```bash
python3 scripts/gitscout.py search 'alpine dashboard' -n 5
python3 scripts/gitscout.py peek owner/repo README.md src/config.py --max 16000
python3 scripts/gitscout.py tree owner/repo
```

## Decision & fairness rules

- **Decision order:** adopt as-is -> vendor & adapt (keeping license and credit) -> build new only when nothing fits.
- **License & safety:** always report repo URL and license (prefer permissive licenses such as MIT/Apache-2.0 when vendoring). Never clone-and-run unreviewed third-party code — inspect via `peek` first.
- **Scoring:** GitHub and GitLab rows are ranked by `score = 10 * term_hits + 2 * log10(1 + stars) + log10(1 + forks) + freshness - archived` (freshness: `+2` ≤180d, `+1` ≤365d, `0` ≤730d, `-2` >730d; archived: `-5`).
- **GitLab search note:** GitLab's `api/v4/projects?search=` matches multi-word queries strictly — use fewer, distinct keywords if GitLab returns empty.

## Rate limits & etiquette

- Unauthenticated GitHub search allows ~10 req/min; keep `--limit` small (default 10).
- On HTTP 403/429, the tool skips that forge with a stderr note — do not hammer retries.
- Never clone a repo just to evaluate it; use `peek` and `tree`.
- **Query hygiene & offline fallback:** search with generic capability keywords only (never proprietary codenames or snippets containing secrets); when offline or sandboxed with no network access, skip scouting with a brief note rather than blocking the workflow.
