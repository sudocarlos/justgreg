---
name: dogfood
description: Systematic exploratory browser QA of web applications to find functional, visual, accessibility, and console bugs with screenshot evidence and structured reports. Use when testing a live web app or admin UI end-to-end.
license: MIT
---

# Dogfood: Exploratory Web App QA

*Adapted from Teknium / Hermes Agent `dogfood` skill (MIT).*

## When to use

Load when verifying a running web app or admin UI end-to-end (after major implementation or UX rework) to uncover broken flows, JS console errors, layout/responsive regressions, and accessibility issues.

## Browser tooling

Use your harness's native browser automation tool or browser subagent as mapped in your active `AGENTS.md`. Never claim a flow, console check, or viewport was verified unless actually observed in a real browser.

## 5-Phase Workflow

### Phase 1: Plan
1. Confirm target URL, scope (specific flows or full app), and output directory (default `./dogfood-output` with `screenshots/` and `report.md`).
2. List the sitemap and core flows to exercise: primary navigation, key CRUD/admin flows, forms (valid, invalid, empty), destructive confirmations, empty states, error/404 handling, and responsive widths (including `360px`).

### Phase 2: Explore
For each page and flow:
1. **Capture JS/console errors from load onward:** Check console output and uncaught page errors on initial load and after every interaction — silent JS errors are high-value findings.
2. **Inspect rendered structure & visuals:** Read interactive elements/accessibility roles and capture a screenshot at primary desktop and mobile (`360px`) viewports (check both dark and light schemes if supported).
3. **Exercise interactions systematically:**
   - Click navigation, buttons, disclosures, and modals; verify expected state changes and URL/history behavior.
   - Test form validation with valid, invalid, boundary, and empty inputs.
   - Test keyboard navigation (`Tab`, `Shift+Tab`, `Enter`, `Escape`) and verify visible focus indicators with no keyboard traps.
   - Scroll below the fold and check horizontal overflow (`scrollWidth <= innerWidth`).
   - Check CSP/network behavior where privacy or no-CDN rules apply (no unexpected external requests).

### Phase 3: Collect evidence
For every bug found:
- Save or link a descriptive screenshot under `{output_dir}/screenshots/` (e.g., `issue-01-broken-save.png`).
- Record URL, reproduction steps, expected vs. actual behavior, and exact console/network errors.
- Classify severity (`Critical` / `High` / `Medium` / `Low`) and category (`Functional` / `Visual` / `Accessibility` / `Console` / `UX` / `Content`) using `references/issue-taxonomy.md` (relative to this skill).

### Phase 4: Categorize
De-duplicate repeated manifestations of the same root cause, assign final severity/category, and sort Critical -> Low.

### Phase 5: Report
Write `{output_dir}/report.md` using `templates/dogfood-report-template.md` (relative to this skill), including:
- Executive summary (counts by severity + scope)
- Per-issue sections with reproduction steps, expected vs. actual, console errors, and markdown screenshot links
- Summary table and testing notes (what was tested, skipped, or blocked)

## Guardrails

- Never claim a flow, console check, or viewport was verified unless actually observed in the browser.
- Avoid destructive actions against production data unless using a disposable test instance or explicit user approval.
