---
name: github-release
description: Cut a GitHub release with gh release create, including tag scheme detection, release-note generation, and approval gates on content and release type. Use when asked to publish, tag, or cut a release. Do not use for routine commits, PR merges, or version bumps without cutting a tag/release.
---

# GitHub Release

Two approval gates: content review, then release type. Do not create the release until both are cleared.

1. **Collect content** - check recent tags with `git tag --sort=-v:refname` (semver, calver, etc.); if no tags exist yet, default to Semantic Versioning (`vMAJOR.MINOR.PATCH`: `fix` -> patch, `feat` -> minor, `!` / `BREAKING CHANGE` -> major, starting at `v0.1.0` for pre-1.0 releases). Gather commits with `git log --oneline <prev_tag>..HEAD` (or preview GitHub's generated notes via `gh api repos/{owner}/{repo}/releases/generate-notes -f tag_name=<tag>`). Follow `templates/release-notes-template.md` (relative to this skill) for section structure and formatting.
2. **Update `CHANGELOG.md` (if present)** - move items under `## [Unreleased]` into a new `## [vX.Y.Z] - YYYY-MM-DD` section (leaving a fresh empty `## [Unreleased]` heading at the top) before tagging.
3. **Display and confirm** - show the full tag, title, changelog diff (if any), and release notes, and ask for explicit approval.
4. **Choose type** - ask whether this is `--draft`, `--prerelease`, or latest (no flag).
5. **Create** - only after approval. Write the approved release notes to a file (so backtick-wrapped commit SHAs are not shell-expanded), pass `--notes-file`, and remove the file afterward if temporary. For local-only or non-GitHub repos, create an annotated git tag (`git tag -a <tag> -F <notes-file>`) instead of `gh release create`:

```bash
gh release create <tag> --title "<title>" --notes-file <notes-file> [--draft | --prerelease]
rm -f <notes-file>
```
