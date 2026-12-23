---
name: gitscout
description: Scout GitHub and GitLab for existing open-source code, tools, and conventions before building. Use when planning work that adds or replaces a feature, skill, script, tool or module, before asking for plan approval, even if the plan came from elsewhere, or when looking for conventions or standards to adopt; skip only bug fixes, docs and small edits.
---

# gitscout — scout existing code & conventions before building

One stdlib-only command that answers "has someone already built this, and how is it done elsewhere?" across **GitHub** and **GitLab** before you add or replace something. Run `python3 scripts/gitscout.py ...` from this skill directory (or `gitscout ...` if shimmed on `PATH`). No login and no `gh` CLI required.

## When to use

- Planning work that adds or replaces a feature, skill, script, tool or module -> run `search "<keywords>"` before asking for approval, even if the plan came from elsewhere. Skip only bug fixes, docs and small edits.
- Record the result in the plan as an **Existing projects searched** line: search terms, closest matches with URL, license and recent activity, and whether to adopt, adapt or build new.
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
- **Query hygiene & offline fallback:** search with generic capability keywords only (never proprietary codenames or snippets containing secrets); when offline or sandboxed with no network access, write "Not searched" and why in the plan's **Existing projects searched** line rather than blocking the workflow.
