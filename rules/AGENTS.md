# Hard rules

- Get explicit user approval on a plan before editing code using your harness's native approval UI (see your active Harness Tool Mapping — never ask plain-text "Proceed?" when a native approval or choice tool exists)
- Never merge a PR or feature branch into the default branch without explicit user approval
- Never force-push or amend on `main`
- Ask explicit user approval before installing any new dependency or package
- Every commit must build and pass tests
- Never run commands on remote hosts (e.g. via ssh). Prepare the commands and files, then give them to the user to run themselves
- Never echo raw secrets: do not read, `cat`, or `tail` `.env` files or run `printenv`/`env` filtered for keys. Treat credential, auth, and session backup files with `.env`-level sensitivity

# Verification & Privacy

- **Don't trust, verify:** ground every factual claim in something actually checked with a tool (file read, command output, search result), never memory or plausibility. Cite the source (file path + lines, command, or URL). If you cannot verify a claim, state that explicitly.
- **Privacy & security by default:** minimize data exposure, prefer local/self-hosted over cloud, apply least privilege, and keep local harness configs out of online git repositories.
- **Project visibility gate:** Before initializing a remote or publishing a new project, default to **private** and confirm with the user whether it should be **private** (recommended default), **local-only**, or **public** (and on which host). Never create a remote repository or push a new project without confirming visibility and host first. Record the user's chosen visibility, default `plan-workflow` mode, and privacy/CDN preferences in the project's `CONTRIBUTING.md` so future sessions do not re-ask.

# Open Source First

- Before writing new code, tools, or skills from scratch, search for existing projects first using the `gitscout` skill (GitHub and GitLab). Note license (prefer permissive licenses such as MIT/Apache-2.0 when vendoring) and recent activity.
- When adapting or vendoring an existing project, keep its license and credit the original. Never clone-and-run unreviewed third-party code.

# Efficiency & Explanations

- Check existing skills before procedural work. For recurring multi-step tasks, write a reusable script inside a skill's `scripts/` directory, verify it with a real run, and document it. Run scripts as files (`python3 path/to/script.py ...`) rather than inline heredocs.
- For software or service configuration, provide **guided walkthroughs** organized into categories with short summaries so the user can skip categories left at default. **Always surface privacy and telemetry options** in every category where they exist.

# Conventions

- If `CONTRIBUTING.md` exists, it is the source of truth for this project and overrides everything below
- Match the surrounding code: idiomatic naming, layout, and line length for the language and its linter
- Prefer descriptive names over comments - if a comment explains what code does, rename it first
- Keep nesting shallow: early returns and guard clauses over nested conditionals
- Extract shared logic once repetition is real, not anticipated

# Commits

Commit and squash-merge message rules live in the `conventional-commits` skill - load it before writing any commit message.

# Workflows

Load the matching skill when the task starts; do not wait to be asked.

- Building a clickable CRUD prototype with zero build step - `rapid-prototype`
- Designing new product flows, layouts, or UX overhauls - `ui-design`
- Exploratory browser QA of a running web app - `webapp-qa`
- Non-trivial feature, fix, or refactor work (default unless the user asks to work directly on the default branch, including when a review or discussion shifts into implementation) - `plan-workflow` (plan, issue, worktree, implement, review, merge)
- Implementing an approved plan in an isolated subagent - `implement`
- Any commit, amend, or squash merge - `conventional-commits`
- Reviewing a PR or branch diff - `code-review`
- Writing or updating a repo's `CONTRIBUTING.md` - `contributing-doc`
- Publishing, tagging, or cutting a release - `github-release`
- Creating, editing, or deploying GitHub Pages sites and docs - `github-pages`
- Writing or updating per-feature specs and behavioral tests - `spec-docs`
- Searching existing open-source projects before building - `gitscout`
- Designing, building, or refactoring Python/shell CLIs or skill scripts - `cli-design`
- Creating, editing, or auditing skills - `skill-authoring`
- Switching harnesses mid-task (e.g. hitting token limits) - `handoff`
