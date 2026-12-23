<p align="center">
  <img src="assets/logo.png" width="160" alt="justgreg">
</p>

# justgreg

A lightweight, multi-harness starter plugin for **non-developers and builders** who want to vibe-code real tools without drowning in build steps, broken UIs, or messy git habits.

justgreg bundles 15 practical skills, core safety rules (`rules/AGENTS.md`), and an `implementer` subagent — packaged for **Antigravity**, **Claude Code**, **Codex**, and **OpenCode**. Visit [justgreg.dev](https://justgreg.dev).

---

## Start Here (3 Prompts to Try First)

Once justgreg is installed, you don't need to memorize slash commands. Just describe what you want:

1. **Build something clickable fast:**
   > *"Build a clickable prototype for a personal habit tracker where I can add, edit, and filter habits."*
   *(Triggers `rapid-prototype` — zero build tools, real local REST database, opens in your browser in minutes.)*
2. **Check if someone already built it:**
   > *"Scout open-source projects before we build a markdown invoice generator."*
   *(Triggers `gitscout` — searches GitHub and GitLab without cloning unreviewed code.)*
3. **Make a real change safely:**
   > *"Plan and implement dark mode toggle with a review and tests."*
   *(Triggers `plan-workflow` + `code-review` + `conventional-commits`.)*

---

## What's Inside

### Prototyping, Design & QA
| Skill | What it does |
|-------|--------------|
| `rapid-prototype` | Clickable, CRUD-backed web prototypes with zero build step (`json-server` v1 + Basecoat v1 + Alpine.js v3). |
| `ui-design` | Surface-first UI/UX design, layout options, and an anti-AI-slop self-audit. Hands off to `rapid-prototype` when live CRUD data is needed. |
| `webapp-qa` | Exploratory browser QA to catch broken flows, console errors, and mobile (`360px`) layout bugs with screenshots. |

### Research, Planning & Building
| Skill | What it does |
|-------|--------------|
| `gitscout` | Stdlib-only GitHub + GitLab scout (`search`, `peek`, `tree`) to find existing open-source projects before a plan to add or replace something is approved. |
| `cli-design` | Human- and agent-ergonomic conventions for Python/shell CLIs and skill scripts (subcommands, standard flags, `--help` examples, streams, exit codes, XDG state, offline tests). |
| `plan-workflow` | Plan & get approval -> git worktree -> GitHub issue & draft PR (PR mode) or native local-branch merge -> implement -> review -> checks -> merge. |
| `implement` | Confirm model tier with the user, then execute an approved plan in an isolated `implementer` subagent. |
| `spec-docs` | Write and update per-feature behavioral specs and tests. |
| `handoff` | Save or resume a compact `<40`-line snapshot when switching harnesses or starting a fresh session. |

### Shipping & Hygiene
| Skill | What it does |
|-------|--------------|
| `code-review` | Review full diffs for correctness, edge cases, and consistency, then post findings to the PR. |
| `conventional-commits` | Clean, consistent commit and squash-merge messages. |
| `contributing-doc` | Write or update a repo's `CONTRIBUTING.md`. |
| `github-release` | Tag, draft release notes, and publish GitHub releases. |
| `github-pages` | Create, edit, and deploy GitHub Pages sites and project docs with Astro Starlight. |
| `skill-authoring` | Conventions for adding portable, multi-harness skills (triggerable frontmatter, progressive disclosure, bundled-vs-user data split, shell hygiene). |

---

## Install

justgreg ships one platform-neutral `skills/` folder (all 15 skills), vendored per-harness `AGENTS.md` rules with native approval UI and tool mappings, and native `implementer` subagent definitions — no manual skill overlay copying required.

### Antigravity
Install directly from GitHub:

```bash
agy plugin install https://github.com/sudocarlos/justgreg
```

Or copy locally into `~/.gemini/config/plugins/justgreg`:

```bash
cp -R . ~/.gemini/config/plugins/justgreg
```

Antigravity auto-loads `.antigravity-plugin/plugin.json`, `rules/AGENTS.md`, `hooks.json` (injects `harnesses/antigravity/AGENTS.md` on `SessionStart`), `agents/implementer.md`, and `skills/`.

### Claude Code
Install directly via Claude Code's plugin marketplace (two prompts):

```text
/plugin marketplace add sudocarlos/justgreg
```
```text
/plugin install justgreg@justgreg-marketplace
```

The Claude Code plugin auto-loads all 15 skills, registers `harnesses/claude-code/agents/implementer.md`, and injects `rules/AGENTS.md` + `harnesses/claude-code/AGENTS.md` (`AskUserQuestion`, `EnterPlanMode`/`ExitPlanMode`, `Agent`) on top-level `SessionStart`.

### Codex
Register the marketplace, then install the plugin (`<plugin>@<marketplace>`):

```bash
codex plugin marketplace add sudocarlos/justgreg
codex plugin add justgreg@justgreg-marketplace
```

You can also launch `codex`, run `/plugins`, find the **justgreg** marketplace, and select **Install**. The plugin loads all 15 skills automatically.

See the **Rule Injection Setup** row for the Node.js and hook trust steps. [Harness capability matrix](site/src/content/docs/reference/harnesses.md#capability-matrix)

To also register the custom `implementer` agent type in Codex, copy `harnesses/codex/agents/implementer.toml` to `~/.codex/agents/implementer.toml`.

### OpenCode
Add justgreg to your `opencode.json` (auto-loads all 15 skills and injects `rules/AGENTS.md` + `harnesses/opencode/AGENTS.md` on top-level sessions):

- **OpenCode V1:**
  ```json
  { "plugin": ["justgreg@git+https://github.com/sudocarlos/justgreg.git"] }
  ```
- **OpenCode V2 (2.0.4+):**
  ```json
  { "plugins": ["justgreg@git+https://github.com/sudocarlos/justgreg.git"] }
  ```

See [.opencode/INSTALL.md](.opencode/INSTALL.md) for manual copy steps and installing `harnesses/opencode/agents/implementer.md`.

---

## Optional Companion: Ponytail

Every skill in justgreg works completely standalone. If you want an extra guardrail against AI over-engineering, pair justgreg with **[DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)**:

> **Division of labor:** Ponytail prevents over-engineering; `justgreg` provides the end-to-end build, design, and workflow toolkit.

Install Ponytail separately for your harness:

- **Claude Code** (two prompts):
  ```text
  /plugin marketplace add DietrichGebert/ponytail
  ```
  ```text
  /plugin install ponytail@ponytail
  ```
- **Codex:**
  ```bash
  codex plugin marketplace add DietrichGebert/ponytail
  codex plugin add ponytail@ponytail
  ```
- **Antigravity / OpenCode / other harnesses:** Follow the per-agent steps in [DietrichGebert/ponytail `INSTALL.md`](https://github.com/DietrichGebert/ponytail/blob/main/INSTALL.md) (or copy its `AGENTS.md` / `skills/ponytail/SKILL.md`).

---

## License

[MIT](LICENSE) — see [CHANGELOG.md](CHANGELOG.md) for release history.
