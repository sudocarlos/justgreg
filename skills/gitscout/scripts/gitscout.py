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
import datetime
import json
import math
import ssl
import sys
import traceback
import urllib.error
import urllib.parse
import urllib.request

VERSION = "1.3.0"
UA = f"gitscout/{VERSION} (open-source-first lookup; stdlib-only)"
GITHUB_API = "https://api.github.com"
GITLAB_API = "https://gitlab.com/api/v4"
MAX_RESPONSE_BYTES = 5_000_000
SSL_CONTEXT = ssl.create_default_context()
DEBUG = False


# ---------- tiny HTTP (stdlib only) ----------


def _debug(msg):
    if DEBUG:
        print(f"[debug] {msg}", file=sys.stderr)


def http_get(url, timeout=20, headers=None, max_bytes=MAX_RESPONSE_BYTES):
    _debug(f"GET {url}")
    req = urllib.request.Request(url, headers={"User-Agent": UA,
                                               **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout, context=SSL_CONTEXT) as r:
        data = r.read(max_bytes + 1)
    if len(data) > max_bytes:
        raise ValueError(f"response exceeded {max_bytes} byte limit")
    return data


def http_json(url, timeout=20):
    return json.loads(http_get(url, timeout=timeout).decode("utf-8"))


def api_json(base_url, path, timeout=20):
    url = path if path.startswith("http") else base_url + path
    try:
        return http_json(url, timeout=timeout), None
    except urllib.error.HTTPError as e:
        if DEBUG:
            traceback.print_exc(file=sys.stderr)
        retry = e.headers.get("Retry-After") if e.headers else None
        return None, f"HTTP {e.code}" + (f" (Retry-After {retry}s)" if retry else "")
    except Exception as e:
        if DEBUG:
            traceback.print_exc(file=sys.stderr)
        return None, f"{e.__class__.__name__}: {e}" if str(e) else e.__class__.__name__


def github_json(path, timeout=20):
    return api_json(GITHUB_API, path, timeout=timeout)


def gitlab_json(path, timeout=20):
    return api_json(GITLAB_API, path, timeout=timeout)


def terms(kw):
    return [t.lower() for t in kw.split() if t.strip()]


def hits_in(text, kw_list):
    tl = text.lower()
    return sum(1 for t in kw_list if t in tl)


def freshness_adjustment(updated, today=None):
    if not updated:
        return 0.0
    try:
        dt = datetime.date.fromisoformat(str(updated)[:10])
    except ValueError:
        return 0.0
    age_days = ((today or datetime.date.today()) - dt).days
    if age_days <= 180:
        return 2.0
    if age_days <= 365:
        return 1.0
    if age_days <= 730:
        return 0.0
    return -2.0


def forge_score(hits, stars, forks, updated="", archived=False, today=None):
    base = hits * 10 + 2 * math.log10(1 + max(0, stars)) + math.log10(1 + max(0, forks))
    return round(base + freshness_adjustment(updated, today=today) - (5.0 if archived else 0.0), 1)


# ---------- github ----------


def search_github(kw_list, per_page=10):
    q = urllib.parse.quote(" ".join(kw_list) + " in:name,description")
    rows, err = github_json(
        f"/search/repositories?q={q}&per_page={per_page}")
    if err or not isinstance(rows, dict):
        print(f"[github: search skipped — {err or 'unexpected response'}]", file=sys.stderr)
        return None
    out = []
    for it in rows.get("items", []):
        stars = it.get("stargazers_count", 0) or 0
        forks = it.get("forks_count", 0) or 0
        hits = hits_in(f"{it.get('full_name', '')} {it.get('description') or ''}",
                       kw_list)
        updated = (it.get("pushed_at") or "")[:10]
        archived = bool(it.get("archived"))
        out.append(dict(
            name=it.get("full_name", ""), desc=it.get("description") or "",
            url=it.get("html_url", ""),
            license=(it.get("license") or {}).get("spdx_id") or "",
            updated=updated, archived=archived,
            stars=stars, forks=forks, hits=hits,
            score=forge_score(hits, stars, forks, updated=updated, archived=archived),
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
        return None
    out = []
    for it in rows:
        stars = it.get("star_count", 0) or 0
        forks = it.get("forks_count", 0) or 0
        name = it.get("path_with_namespace", "")
        desc = it.get("description") or ""
        hits = hits_in(f"{name} {desc}", kw_list)
        updated = (it.get("last_activity_at") or "")[:10]
        archived = bool(it.get("archived"))
        out.append(dict(
            name=name, desc=desc,
            url=it.get("web_url", ""),
            license="",
            updated=updated, archived=archived,
            stars=stars, forks=forks, hits=hits,
            score=forge_score(hits, stars, forks, updated=updated, archived=archived),
            default_branch=it.get("default_branch") or "main"))
    out.sort(key=lambda r: -r["score"])
    return out


def print_forge_section(label, rows, max_rows=15):
    print(f"## {label} repos ({len(rows)} hits — ranked term hits + stars/forks + freshness)")
    if not rows:
        print(f"  (no {label} hits)")
        return
    hdr = (f"{'SCORE':<6} {'STARS':<7} {'FORKS':<6} {'UPDATED':<10} "
           f"{'LICENSE':<9} NAME — URL")
    print("  " + hdr)
    print("  " + "-" * len(hdr))
    for r in rows[:max_rows]:
        tag = " [archived]" if r.get("archived") else ""
        print(f"  {r['score']:<6} {r['stars']:<7} {r['forks']:<6} "
              f"{r['updated'] or '-':<10} {r['license'] or '-':<9} "
              f"{r['name']}{tag} — {r['url']}")
        if r["desc"]:
            print(f"  {'':<6} {'':<7} {'':<6} {'':<10} {'':<9}   "
                  f"{r['desc'][:110]}")
    if len(rows) > max_rows:
        print(f"[{label.lower()}: showing {max_rows} of {len(rows)} rows — pass --max-rows for more]",
              file=sys.stderr)


# ---------- peek / tree (GitHub file reading, no clone) ----------


def validate_repo(repo):
    parts = repo.split("/")
    if len(parts) != 2 or not parts[0] or not parts[1] or any(c.isspace() for c in repo):
        print(f"[gitscout: invalid repo {repo!r} — expected owner/name or https://github.com/owner/name]",
              file=sys.stderr)
        sys.exit(2)


def normalize_repo(repo):
    if any(c.isspace() for c in repo):
        validate_repo(repo)
    cleaned = repo
    for prefix in ("https://github.com/", "http://github.com/", "github.com/"):
        if cleaned.lower().startswith(prefix):
            cleaned = cleaned[len(prefix):]
            break
    cleaned = cleaned.rstrip("/")
    if cleaned.endswith(".git"):
        cleaned = cleaned[:-4]
    validate_repo(cleaned)
    return cleaned


def resolve_repo(repo):
    """owner/name -> (default_branch, repo_url) via the unauth REST API."""
    repo = normalize_repo(repo)
    data, err = github_json(f"/repos/{repo}")
    if err or not data:
        print(f"[github: cannot resolve {repo} — {err or 'empty response'}; check repo name or network]",
              file=sys.stderr)
        sys.exit(1)
    return data.get("default_branch") or "main", data.get("html_url", "")


def cmd_peek(repo, paths, ref=None, max_chars=16000, max_files=8, as_json=False):
    repo = normalize_repo(repo)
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
    json_files = []
    fetched = 0
    for p in paths:
        p = p.lstrip("/")
        enc = urllib.parse.quote(p)
        raw = f"https://raw.githubusercontent.com/{repo}/{enc_branch}/{enc}"
        try:
            blob = http_get(raw, timeout=20)
        except Exception as e:
            if DEBUG:
                traceback.print_exc(file=sys.stderr)
            err_msg = e.__class__.__name__
            print(f"[peek: {repo}@{branch}:{p} — fetch failed ({err_msg})]", file=sys.stderr)
            if as_json:
                json_files.append(dict(path=p, error=err_msg))
            continue
        fetched += 1
        binary = blob[:2048].find(b"\0") != -1
        text = "" if binary else blob.decode("utf-8", errors="replace")
        truncated = (not binary) and len(text) > max_chars
        shown = text[:max_chars] if truncated else text
        if as_json:
            json_files.append(dict(
                path=p,
                bytes=len(blob),
                binary=binary,
                truncated=truncated,
                content=None if binary else shown,
            ))
            continue
        print(f"### {repo}@{branch}:{p} ({len(blob)} bytes, {repo_url})")
        if binary:
            print("[binary file — skipped]")
            continue
        print(shown)
        if truncated:
            print(f"[peek: truncated {p} at {max_chars} of {len(text)} chars — "
                  f"re-run with --max to read more]", file=sys.stderr)
    if as_json:
        print(json.dumps(dict(
            repo=repo,
            ref=branch,
            url=repo_url,
            files=json_files,
        ), indent=1))
    if fetched == 0:
        sys.exit(1)


def cmd_tree(repo, ref=None, max_entries=400, as_json=False):
    repo = normalize_repo(repo)
    branch = ref
    if not branch:
        branch, _ = resolve_repo(repo)
    enc_branch = urllib.parse.quote(branch, safe="/")
    data, err = github_json(f"/repos/{repo}/git/trees/{enc_branch}?recursive=1")
    if err or not data:
        print(f"[github: tree fetch failed for {repo}@{branch} — {err or 'empty response'}]",
              file=sys.stderr)
        sys.exit(1)
    tree = data.get("tree", [])
    shown = tree[:max_entries]
    if as_json:
        print(json.dumps(dict(
            repo=repo,
            ref=branch,
            total=len(tree),
            truncated=bool(data.get("truncated")),
            entries=[
                dict(path=e.get("path", ""), type=e.get("type", ""), size=e.get("size"))
                for e in shown
            ],
        ), indent=1))
    else:
        print(f"### {repo}@{branch} — {len(tree)} entries"
              f"{' (TRUNCATED by GitHub)' if data.get('truncated') else ''}")
        for e in shown:
            kind = {"blob": "f", "tree": "d"}.get(e.get("type"), "?")
            size = e.get("size")
            print(f"{kind} {size or '':>9} {e.get('path', '')}")
    if len(tree) > max_entries:
        print(f"[tree: showing {max_entries} of {len(tree)} entries — "
              f"pass --max to see more]", file=sys.stderr)


# ---------- main ----------


ROOT_EXAMPLES = """Examples:
  gitscout search "alpine dashboard" -n 5
  gitscout search "sqlite backup" --github-only --json
  gitscout peek owner/repo README.md src/config.py
  gitscout tree https://github.com/owner/repo --max 200
"""

SEARCH_EXAMPLES = """Examples:
  gitscout search "markdown parser" --github-only -n 5
  gitscout search "container scanner" --gitlab-only
  gitscout search "sqlite backup" --json
"""

PEEK_EXAMPLES = """Examples:
  gitscout peek owner/repo README.md src/config.py --max 16000
  gitscout peek https://github.com/owner/repo docs/STANDARDS.md --ref develop
  gitscout peek owner/repo package.json --json
"""

TREE_EXAMPLES = """Examples:
  gitscout tree owner/repo
  gitscout tree https://github.com/owner/repo --ref main --max 200 --json
"""


def main(argv=None):
    global DEBUG
    ap = argparse.ArgumentParser(
        prog="gitscout",
        description=__doc__.split("\n")[0],
        epilog=ROOT_EXAMPLES,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    ap.add_argument("-V", "--version", action="version", version=f"%(prog)s {VERSION}")
    ap.add_argument("--debug", action="store_true",
                    help="log request URLs and tracebacks to stderr")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser(
        "search",
        help="search GitHub and GitLab repositories",
        epilog=SEARCH_EXAMPLES,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument("keywords")
    p.add_argument("-n", "--limit", type=int, default=10,
                   help="per-forge API page size (default 10; keep small)")
    p.add_argument("--max-rows", type=int, default=15,
                   help="rows shown per section (default 15)")
    p.add_argument("--json", action="store_true",
                   help="machine-readable JSON output")
    p.add_argument("--github-only", dest="github_only", action="store_true")
    p.add_argument("--gitlab-only", dest="gitlab_only", action="store_true")
    p.add_argument("--no-gitlab", dest="no_gitlab", action="store_true",
                   help="skip GitLab search")
    p.add_argument("--debug", action="store_true", default=argparse.SUPPRESS,
                   help="log request URLs and tracebacks to stderr")

    p = sub.add_parser(
        "peek",
        help="read a few GitHub repo files via the REST API",
        epilog=PEEK_EXAMPLES,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument("repo", help="owner/name or https://github.com/owner/name")
    p.add_argument("paths", nargs="+", help="repo-relative file paths")
    p.add_argument("--ref", help="branch/tag/sha (default: repo default)")
    p.add_argument("--max", type=int, default=16000,
                   help="max chars printed per file (default 16000)")
    p.add_argument("--json", action="store_true",
                   help="machine-readable JSON output")
    p.add_argument("--debug", action="store_true", default=argparse.SUPPRESS,
                   help="log request URLs and tracebacks to stderr")

    p = sub.add_parser(
        "tree",
        help="list a GitHub repo's file tree via the REST API",
        epilog=TREE_EXAMPLES,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p.add_argument("repo", help="owner/name or https://github.com/owner/name")
    p.add_argument("--ref", help="branch/tag/sha (default: repo default)")
    p.add_argument("--max", type=int, default=400, help="max entries printed")
    p.add_argument("--json", action="store_true",
                   help="machine-readable JSON output")
    p.add_argument("--debug", action="store_true", default=argparse.SUPPRESS,
                   help="log request URLs and tracebacks to stderr")

    args = ap.parse_args(argv)
    DEBUG = bool(getattr(args, "debug", False))

    if args.cmd == "peek":
        if args.max < 1:
            print("[gitscout: --max must be >= 1]", file=sys.stderr)
            sys.exit(2)
        cmd_peek(args.repo, args.paths, ref=args.ref, max_chars=args.max, as_json=args.json)
        return
    if args.cmd == "tree":
        if args.max < 1:
            print("[gitscout: --max must be >= 1]", file=sys.stderr)
            sys.exit(2)
        cmd_tree(args.repo, ref=args.ref, max_entries=args.max, as_json=args.json)
        return

    kw = terms(args.keywords)
    if not kw:
        print("[gitscout: search keywords must not be empty]", file=sys.stderr)
        sys.exit(2)
    if args.limit < 1:
        print("[gitscout: --limit must be >= 1]", file=sys.stderr)
        sys.exit(2)
    if args.max_rows < 1:
        print("[gitscout: --max-rows must be >= 1]", file=sys.stderr)
        sys.exit(2)
    exclusive = args.github_only or args.gitlab_only
    if exclusive:
        want_gh = args.github_only
        want_gl = args.gitlab_only
    else:
        want_gh = True
        want_gl = not args.no_gitlab

    requested = []
    gh_rows = []
    if want_gh:
        print("[github: searching …]", file=sys.stderr)
        gh_rows = search_github(kw, per_page=args.limit)
        requested.append(gh_rows)
    gl_rows = []
    if want_gl:
        print("[gitlab: searching …]", file=sys.stderr)
        gl_rows = search_gitlab(kw, per_page=args.limit)
        requested.append(gl_rows)
    if requested and all(r is None for r in requested):
        sys.exit(1)
    gh_rows = gh_rows or []
    gl_rows = gl_rows or []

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
