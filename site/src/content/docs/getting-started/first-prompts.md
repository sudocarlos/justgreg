---
title: First 3 Prompts
description: Try three everyday prompts to see how justgreg routes tasks to the right skills automatically.
---

Once `justgreg` is installed, you do not need to memorize slash commands. Describe what you want in plain language and your agent will load the matching skill automatically.

## 1. Build something clickable fast

> *"Build a clickable prototype for a personal habit tracker where I can add, edit, and filter habits."*

- **Triggers:** `rapid-prototype` (paired with `ui-design` and `webapp-qa`)
- **What happens:** Skips Vite, Webpack, React, and TypeScript build steps; creates `db.json` and `public/index.html` using `json-server` v1, Basecoat v1, and Alpine.js v3; verifies the live app in a browser at desktop and mobile (`360px`) sizes.

## 2. Check if someone already built it

> *"Scout open-source projects before we build a markdown invoice generator."*

- **Triggers:** `gitscout`
- **What happens:** Runs a stdlib-only Python search across GitHub and GitLab (no login required), checks licenses (preferring MIT / Apache-2.0), and peeks at key files without cloning unreviewed third-party code.

## 3. Make a real change safely

> *"Plan and implement dark mode toggle with a review and tests."*

- **Triggers:** `plan-workflow` + `implement` + `code-review` + `conventional-commits`
- **What happens:** Drafts a plan and waits for your explicit approval before editing code, sets up an isolated git worktree, runs tests before committing, reviews the full diff for edge cases, and prepares clean Conventional Commit messages.
