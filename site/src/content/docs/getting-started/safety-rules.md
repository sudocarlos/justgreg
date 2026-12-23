---
title: Safety Rules & Ponytail
description: Core safety guardrails shipped in rules/AGENTS.md and how justgreg pairs with Ponytail.
---

Every harness loads `rules/AGENTS.md` on top-level sessions (while keeping child subagents free of controller planning rules). These rules prevent the most common AI coding mistakes by default.

## Hard rules

- **Approve before editing:** Your agent must get explicit user approval on a plan using the harness's native approval UI before modifying code.
- **No surprise merges or history rewrites:** Never merges a PR or feature branch into the default branch without explicit approval, and never force-pushes or amends on `main`.
- **Approve new dependencies:** Must ask before installing any new package or dependency.
- **Green commits only:** Every commit must build and pass tests.
- **No remote SSH execution:** Prepares commands and files for you to run rather than running commands over `ssh`.
- **Secret hygiene:** Never echoes raw secrets, reads `.env` files, or dumps filtered environment variables.

## Verification, privacy, and open source first

- **Don't trust, verify:** Every factual claim must be grounded in a tool check (file read, command output, or search result) with a citation.
- **Privacy by default:** Prefer local/self-hosted tools, apply least privilege, and keep personal harness configs out of online git repositories.
- **Ask before publishing (private by default):** Default to **private** and confirm whether a new project should be **private**, **local-only**, or **public** (and on which host) before creating a remote or pushing, then record the choice (along with default workflow mode and privacy/CDN preferences) in `CONTRIBUTING.md` so future sessions do not re-ask.
- **Open source first:** Run `gitscout` before asking for approval of a plan that adds or replaces a feature, skill, script, tool or module, and record the result in the plan as **Existing projects searched**; keep licenses and credit when adapting permissive open-source code.

## Optional companion: Ponytail

Every skill in `justgreg` works completely standalone. If you want an extra guardrail against AI over-engineering, pair `justgreg` with [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail):

> **Division of labor:** Ponytail prevents over-engineering; `justgreg` provides the end-to-end build, design, and workflow toolkit.

Install Ponytail separately for your harness:

- **Claude Code:** `/plugin marketplace add DietrichGebert/ponytail` then `/plugin install ponytail@ponytail`
- **Codex:** `codex plugin marketplace add DietrichGebert/ponytail` then `codex plugin add ponytail@ponytail`
- **Antigravity / OpenCode / other harnesses:** Follow the per-agent steps in Ponytail's `INSTALL.md`.
