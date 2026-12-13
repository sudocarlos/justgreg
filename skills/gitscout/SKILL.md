---
name: gitscout
description: Scout GitHub and GitLab for existing open-source code, tools, and conventions before building anything from scratch. Use before designing a new feature, skill, module, or standard.
---

# gitscout — scout existing code & conventions before building

One stdlib-only command that answers "has someone already built this, and how is it done elsewhere?" across **GitHub** and **GitLab** before designing a new feature, skill, or standard. Run `python3 scripts/gitscout.py ...` from this skill directory (or `gitscout ...` if shimmed on `PATH`). No login and no `gh` CLI required.

## When to use

- Starting a new feature, skill, or module -> run `search "<keywords>"` first.
- Looking for coding conventions or standards to adopt (naming, layout, licensing) -> search for real examples, then `peek` a few files.

## Commands

```bash
# full sweep: GitHub + GitLab
python3 scripts/gitscout.py search "alpine dashboard" -n 5

# single-forge sweeps
python3 scripts/gitscout.py search "markdown parser" --github-only
python3 scripts/gitscout.py search "container scanner" --gitlab-only
python3 scripts/gitscout.py search "json server" --no-gitlab

# read a few GitHub files via unauthenticated REST/raw API — no clone (accepts owner/repo or GitHub URL)
python3 scripts/gitscout.py peek owner/repo README.md src/config.py --max 16000
python3 scripts/gitscout.py peek https://github.com/owner/repo docs/STANDARDS.md --ref develop

# list a GitHub repo's file tree
python3 scripts/gitscout.py tree owner/repo

# machine-readable JSON output (supported on search, peek, and tree), version, and debug logs
python3 scripts/gitscout.py search "sqlite backup" --json
python3 scripts/gitscout.py --version
python3 scripts/gitscout.py search "sqlite backup" --debug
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
