# Release Notes Template

Release notes are organized into three sections, each a bullet list. Items are
written for users, not maintainers. Keep the tone neutral and non-sensational.

## Sections

### What's New
The most important user-facing changes in this release.

- Describe the impact on the user experience ("more reliable connections",
  "streamlined XYZ selection").
- Omit items with no meaningful user-facing impact; move them to **More**.

### Fixed
Smaller bug fixes, error corrections, and regressions worth surfacing without
elevating to **What's New**.

### More
CI, build, tooling, dependency, documentation, and internal refactors with no
user-facing impact.

## Formatting rules

- Every item leads with a bold lead-in of 1-4 words naming the feature or area.
- If a description follows, separate it from the lead-in with a dash
  (" **lead-in** - description").
- If the bold lead-in is the entire item (a complete thought with no
  description), add no separator.
- Prefer brevity over verbosity; 1-2 sentences per item.
- End every item with a reference to its source, placed before the final
  period: `(#NN)` for a pull request, or the short commit SHA in backticks
  (`a1b2c3d`) for a change committed without a PR. GitHub autolinks both.
- Find references with `git log --oneline <prev_tag>..HEAD` (squash and merge
  commit messages usually include the PR number) or `gh pr list --state merged`.
- If no PR or commit can be identified for an item, omit the reference rather
  than guessing.
- One blank line between sections.
- If a section has no items, omit the section entirely rather than leaving it
  empty.
- Match the existing tag scheme (semver/calver) for the version title; notes
  content does not include the version number.

## Example

### What's New

- **Connection handling** - retries are now more reliable under poor network
  conditions (#42).
- **XYZ selection** - the picker is streamlined to fewer steps (#38).
- **Version bump to 2.1** (`a1b2c3d`)

### Fixed

- **Null date parsing** - rare timestamps no longer crash the importer (#41).

### More

- **CI cache** - build dependencies are cached between runs (`d4e5f6a`).
- **Dependency update** (#45)