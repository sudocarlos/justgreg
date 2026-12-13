---
title: Shipping & Hygiene
description: Code reviews, Conventional Commits, CONTRIBUTING guides, GitHub Releases, GitHub Pages, and skill authoring.
---

These six skills keep repository documentation, git history, public sites, and releases consistent over time.

## code-review

Reviews a full branch diff or pull request for correctness, edge cases, spec–code–test alignment, and consistency with surrounding code, then posts categorized findings to the PR before merge.

## conventional-commits

Enforces consistent Conventional Commit subjects and squash-merge bodies (`feat:`, `fix:`, `docs:`, `refactor:`, `chore:`, `test:`) whenever creating commits, amending messages, or merging PRs.

## contributing-doc

Writes or updates a repository's `CONTRIBUTING.md` so it captures real coding style, UX patterns, and UI guidelines rather than generic boilerplate. Once present, `CONTRIBUTING.md` serves as the project's source of truth.

## github-release

Guides safe GitHub releases with `gh release create` behind two explicit approval gates:

1. **Content review:** detects existing tag scheme (defaults to SemVer), rolls `CHANGELOG.md` `## [Unreleased]` items into a dated release heading, and drafts release notes for review.
2. **Release type:** confirms `--draft`, `--prerelease`, or latest before creating the release.

## github-pages

Creates, edits, and deploys GitHub Pages sites and project documentation using **Astro Starlight**:

- **Default:** stock Starlight `template: splash` landing page + 3-column docs deployed from `site/` via `.github/workflows/deploy-pages.yml` (`withastro/action@v6`).
- **Progressive upgrade:** custom `site/src/pages/index.astro` (designed with `ui-design`) alongside Starlight `/docs/*` pages — the exact pattern powering `justgreg.dev`.
- **Zero-build escape hatch:** plain static HTML/CSS for 1–3 page standalone showcases with no docs.

## skill-authoring

Standing conventions for adding portable, multi-harness skills to `justgreg` or another repo: valid kebab-case frontmatter with clear trigger descriptions, progressive disclosure, bundled-assets (`references/`, `scripts/`, `templates/`) vs. user-home/XDG data boundaries, strict shell hygiene (no `$(...)`, heredocs, or personal paths), `cli-design` alignment for bundled scripts, and end-to-end verification before shipping.
