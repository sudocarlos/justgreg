#!/usr/bin/env python3
"""gitscout — find existing code, conventions and standards before building.

Open-source-first lookup for coding agents:

  gitscout search "<terms>"        GitHub + GitLab repos
  gitscout peek    owner/repo <path> [path ...]   read files via GitHub
                                    REST/raw API — no clone, no gh, no auth
  gitscout tree    owner/repo      list the file tree via the GitHub API

Design rules:
- python3 stdlib only; no external dependencies.
- Unauthenticated GitHub & GitLab REST endpoints — no login, no gh CLI.
- Never clone a repo to evaluate it: peek reads a handful of files over HTTP.
"""
import argparse
import json
import math
import sys
import urllib.error
import urllib.parse
import urllib.request

UA = "gitscout/1.2 (open-source-first lookup; stdlib-only)"
GITHUB_API = "https://api.github.com"
GITLAB_API = "https://gitlab.com/api/v4"


# ---------- tiny HTTP (stdlib only) ----------


def http_get(url, timeout=20, headers=None):
    req = urllib.request.Request(url, headers={"User-Agent": UA,
                                               **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def http_json(url, timeout=20):
    return json.loads(http_get(url, timeout=timeout).decode("utf-8"))


def api_json(base_url, path, timeout=20):
    url = path if path.startswith("http") else base_url + path
    try:
        return http_json(url, timeout=timeout), None
    except urllib.error.HTTPError as e:
        retry = e.headers.get("Retry-After") if e.headers else None
        return None, f"HTTP {e.code}" + (f" (Retry-After {retry}s)" if retry else "")
    except Exception as e:
        return None, e.__class__.__name__


def github_json(path, timeout=20):
    return api_json(GITHUB_API, path, timeout=timeout)


def gitlab_json(path, timeout=20):
    return api_json(GITLAB_API, path, timeout=timeout)


def terms(kw):
    return [t.lower() for t in kw.split() if t.strip()]


def hits_in(text, kw_list):
    tl = text.lower()
    return sum(1 for t in kw_list if t in tl)


def forge_score(hits, stars, forks):
    return round(hits * 10 + 2 * math.log10(1 + max(0, stars)) + math.log10(1 + max(0, forks)), 1)


# ---------- github ----------


def search_github(kw_list, per_page=10):
    q = urllib.parse.quote(" ".join(kw_list) + " in:name,description")
    rows, err = github_json(
        f"/search/repositories?q={q}&per_page={per_page}")
    if err or not isinstance(rows, dict):
        print(f"[github: search skipped — {err or 'unexpected response'}]", file=sys.stderr)
        return []
    out = []
    for it in rows.get("items", []):
        stars = it.get("stargazers_count", 0) or 0
        forks = it.get("forks_count", 0) or 0
        hits = hits_in(f"{it.get('full_name', '')} {it.get('description') or ''}",
                       kw_list)
        out.append(dict(
            name=it.get("full_name", ""), desc=it.get("description") or "",
            url=it.get("html_url", ""),
            license=(it.get("license") or {}).get("spdx_id") or "",
            updated=(it.get("pushed_at") or "")[:10],
            stars=stars, forks=forks, hits=hits, score=forge_score(hits, stars, forks),
            default_branch=it.get("default_branch") or "main"))
    out.sort(key=lambda r: -r["score"])
    return out


# ---------- gitlab ----------


def search_gitlab(kw_list, per_page=10):
    q = urllib.parse.quote(" ".join(kw_list))
    rows, err = gitlab_json(
        f"/projects?search={q}&per_page={per_page}&order_by=last_activity_at")
    if err or not isinstance(rows, list):
        print(f"[gitlab: search skipped — {err or 'unexpected response'}]", file=sys.stderr)
        return []
    out = []
    for it in rows:
        stars = it.get("star_count", 0) or 0
        forks = it.get("forks_count", 0) or 0
        name = it.get("path_with_namespace", "")
        desc = it.get("description") or ""
        hits = hits_in(f"{name} {desc}", kw_list)
        out.append(dict(
            name=name, desc=desc,
            url=it.get("web_url", ""),
            license="",
            updated=(it.get("last_activity_at") or "")[:10],
            stars=stars, forks=forks, hits=hits, score=forge_score(hits, stars, forks),
            default_branch=it.get("default_branch") or "main"))
    out.sort(key=lambda r: -r["score"])
    return out


def print_forge_section(label, rows, max_rows=15):
    print(f"## {label} repos ({len(rows)} hits — ranked term hits + stars/forks)")
    if not rows:
        print(f"  (no {label} hits)")
        return
    hdr = (f"{'SCORE':<6} {'STARS':<7} {'FORKS':<6} {'UPDATED':<10} "
           f"{'LICENSE':<9} NAME — URL")
    print("  " + hdr)
    print("  " + "-" * len(hdr))
    for r in rows[:max_rows]:
        print(f"  {r['score']:<6} {r['stars']:<7} {r['forks']:<6} "
              f"{r['updated'] or '-':<10} {r['license'] or '-':<9} "
              f"{r['name']} — {r['url']}")
        if r["desc"]:
            print(f"  {'':<6} {'':<7} {'':<6} {'':<10} {'':<9}   "
                  f"{r['desc'][:110]}")


# ---------- peek / tree (GitHub file reading, no clone) ----------


def validate_repo(repo):
    parts = repo.split("/")
    if len(parts) != 2 or not parts[0] or not parts[1] or any(c.isspace() for c in repo):
        print(f"[gitscout: invalid repo {repo!r} — expected owner/name]", file=sys.stderr)
        sys.exit(2)


def resolve_repo(repo):
    """owner/name -> (default_branch, repo_url) via the unauth REST API."""
    validate_repo(repo)
    data, err = github_json(f"/repos/{repo}")
    if err or not data:
        print(f"[github: cannot resolve {repo} — {err or 'empty response'}]",
              file=sys.stderr)
        sys.exit(2)
    return data.get("default_branch") or "main", data.get("html_url", "")


def cmd_peek(repo, paths, ref=None, max_chars=16000, max_files=8):
    validate_repo(repo)
    branch = ref
    if not branch:
        branch, repo_url = resolve_repo(repo)
    else:
        repo_url = f"https://github.com/{repo}"
    enc_branch = urllib.parse.quote(branch, safe="/")
    if len(paths) > max_files:
        print(f"[peek: {len(paths)} paths > max {max_files}; "
              f"read the rest in a second call]", file=sys.stderr)
        paths = paths[:max_files]
    for p in paths:
        p = p.lstrip("/")
        enc = urllib.parse.quote(p)
        raw = f"https://raw.githubusercontent.com/{repo}/{enc_branch}/{enc}"
        try:
            blob = http_get(raw, timeout=20)
        except Exception as e:
            print(f"### {repo}@{branch}:{p} — FETCH FAILED ({e.__class__.__name__})")
            continue
        text = blob.decode("utf-8", errors="replace")
        binary = blob[:2048].find(b"\0") != -1
        print(f"### {repo}@{branch}:{p} ({len(blob)} bytes, {repo_url})")
        if binary:
            print("[binary file — skipped]")
            continue
        if len(text) > max_chars:
            print(text[:max_chars])
            print(f"[…truncated at {max_chars} of {len(text)} chars — "
                  f"re-run with --max to read more]")
        else:
            print(text)


def cmd_tree(repo, ref=None, max_entries=400):
    validate_repo(repo)
    branch = ref
    if not branch:
        branch, _ = resolve_repo(repo)
    enc_branch = urllib.parse.quote(branch, safe="/")
    data, err = github_json(f"/repos/{repo}/git/trees/{enc_branch}?recursive=1")
    if err or not data:
        print(f"[github: tree fetch failed — {err or 'empty response'}]",
              file=sys.stderr)
        sys.exit(2)
    tree = data.get("tree", [])
    print(f"### {repo}@{branch} — {len(tree)} entries"
          f"{' (TRUNCATED by GitHub)' if data.get('truncated') else ''}")
    for e in tree[:max_entries]:
        kind = {"blob": "f", "tree": "d"}.get(e.get("type"), "?")
        size = e.get("size")
        print(f"{kind} {size or '':>9} {e.get('path', '')}")
    if len(tree) > max_entries:
        print(f"[…{len(tree) - max_entries} more entries — "
              f"pipe through grep to find specific files]")


# ---------- main ----------


def main(argv=None):
    ap = argparse.ArgumentParser(prog="gitscout",
                                 description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("search", help="search GitHub and GitLab repositories")
    p.add_argument("keywords")
    p.add_argument("--limit", type=int, default=10,
                   help="per-forge API page size (default 10; keep small)")
    p.add_argument("--max-rows", type=int, default=15,
                   help="rows shown per section (default 15)")
    p.add_argument("--json", action="store_true",
                   help="machine-readable output")
    p.add_argument("--github-only", dest="github_only", action="store_true")
    p.add_argument("--gitlab-only", dest="gitlab_only", action="store_true")
    p.add_argument("--no-gitlab", dest="no_gitlab", action="store_true",
                   help="skip GitLab search")

    p = sub.add_parser("peek", help="read a few GitHub repo files via the REST API")
    p.add_argument("repo", help="owner/name")
    p.add_argument("paths", nargs="+", help="repo-relative file paths")
    p.add_argument("--ref", help="branch/tag/sha (default: repo default)")
    p.add_argument("--max", type=int, default=16000,
                   help="max chars printed per file (default 16000)")

    p = sub.add_parser("tree", help="list a GitHub repo's file tree via the REST API")
    p.add_argument("repo", help="owner/name")
    p.add_argument("--ref", help="branch/tag/sha (default: repo default)")
    p.add_argument("--max", type=int, default=400, help="max entries printed")

    args = ap.parse_args(argv)

    if args.cmd == "peek":
        cmd_peek(args.repo, args.paths, ref=args.ref, max_chars=args.max)
        return
    if args.cmd == "tree":
        cmd_tree(args.repo, ref=args.ref, max_entries=args.max)
        return

    kw = terms(args.keywords)
    if not kw:
        print("[gitscout: search keywords must not be empty]", file=sys.stderr)
        sys.exit(2)
    if args.limit < 1:
        print("[gitscout: --limit must be >= 1]", file=sys.stderr)
        sys.exit(2)
    exclusive = args.github_only or args.gitlab_only
    if exclusive:
        want_gh = args.github_only
        want_gl = args.gitlab_only
    else:
        want_gh = True
        want_gl = not args.no_gitlab

    gh_rows = []
    if want_gh:
        print("[github: searching …]", file=sys.stderr)
        gh_rows = search_github(kw, per_page=args.limit)
    gl_rows = []
    if want_gl:
        print("[gitlab: searching …]", file=sys.stderr)
        gl_rows = search_gitlab(kw, per_page=args.limit)

    if args.json:
        print(json.dumps(dict(
            keywords=args.keywords,
            github=gh_rows,
            gitlab=gl_rows), indent=1))
        return

    print(f"# gitscout: {args.keywords!r} "
          f"({len(gh_rows)} github hits, {len(gl_rows)} gitlab hits)")
    print()
    if want_gh:
        print_forge_section("GitHub", gh_rows, max_rows=args.max_rows)
        print()
    if want_gl:
        print_forge_section("GitLab", gl_rows, max_rows=args.max_rows)


if __name__ == "__main__":
    main()
