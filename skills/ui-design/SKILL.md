---
name: ui-design
description: Design process, layout architecture, interactive HTML prototyping, and anti-AI-slop self-audit for web UIs and redesigns. Use when designing new product flows, prototypes, or UX overhauls before implementing production templates.
license: MIT
---

# UI/UX Design & Prototyping Process

*Adapted from BadTechBandit / Hermes Agent `claude-design` skill (MIT).*

## When to use

Use for UX overhauls, interactive product prototypes, visual option boards, dashboards, admin consoles, onboarding flows, and component explorations.

- **Process, layout, flows, static/single-file HTML prototypes** -> `ui-design` (this skill).
- **Clickable prototypes that need live CRUD data & REST persistence** -> pair with or hand off to `rapid-prototype`.

If the user asks for production implementation in an existing repo, build in the repo's actual stack (after prototyping/approval when doing a major UX rework).

## 1. Start from context, not vibes

Before inventing UI, inspect real source context when available:
- Existing domain model, APIs, routes, templates, CSS tokens, and copy.
- Ask focused questions only when genuinely ambiguous (audience, primary workflow, constraints, number of variations); skip questions when direction is clear. Label any assumptions briefly.

## 2. Surface-First: commit to a composition before touching tokens

Most AI design slop is **compositional, not cosmetic** — defaulting to a centered hero plus three equal-weight cards, then decorating it. Before picking colors or typography, state **one primary surface archetype** in a single line:

1. **Monitor** — watching state change (dashboards, status, observability). Density and glanceable hierarchy; no marketing framing.
2. **Operate** — taking action on objects (admin panels, consoles, queues, policy managers). Clear selection state, object hierarchy, and safe action affordances dominate.
3. **Compare** — weighing options (plans, spec matrices, diffs). Aligned columns, structural parity, one clear differentiator.
4. **Configure** — setting things up (settings, forms, wizards, onboarding). Progressive disclosure, clear validation/save states, low decoration.
5. **Decide / Learn** — convincing or teaching (landing pages, docs). One idea per section; the **only** surface where a hero usually belongs.
6. **Explore** — browsing open sets (catalogs, search-and-filter, lists). Filters, scan speed, and quick peek/drill-down.
7. **Command / Inspect** — keyboard-driven focus or drilling into one entity (inspectors, detail drawers, property editors). Speed and focus over breadth.

If a screen spans two surfaces (e.g., **Operate** primary + **Monitor** secondary), name the primary one and subordinate the other — never average them into mush.

## 3. Workflow

1. **Brief:** What user problem and primary mental model are we designing around? What constraints are locked (stack, no-CDN, accessibility, auth)?
2. **Context:** Read existing repo templates/styles/APIs so the prototype models real objects and actions.
3. **Commit to a surface:** State the primary surface archetype out loud.
4. **Define a tight visual system:** Small neutral scale, surface/card/border, ink/muted text, one primary accent, semantic status colors (WCAG AA `>= 4.5:1`), deliberate typography, spacing rhythm, and focus/hover states.
5. **Prototype:**
   - **When live CRUD data, filtering, or persistence is needed:** use the `rapid-prototype` skill (`json-server` v1 + Basecoat v1 + Alpine.js v3) so the user can test real create/update/delete flows.
   - **When exploring static UX or layout options with no backend needed:** build a self-contained single `.html` file with embedded `<style>` and `<script>`, openable directly in a browser with no external CDN required.
   - Model the **real primary flow** end-to-end (clickable states: default, empty, editing, confirmation/diff, error/success), not just a static first screen.
   - When exploring options, produce 2–3 genuinely distinct compositions (**Conservative**, **Strong-fit**, **Divergent**) rather than mere color swaps — or expose layout/theme/density controls via a small collapsible `Tweaks` toggle.
   - Consolidate once the user picks a direction.
6. **Run the Slop Diagnostic** (below) and fix structural tells before visual polish.
7. **Verify** in a browser (console errors, primary + mobile/360px viewport, keyboard focus, dark/light scheme) before reporting done. Never claim browser checks that did not run.

## 4. Content & craft discipline

- Every element must earn its place: no fake metrics, decorative stats, icon-topped feature grids, left-border accent rails, unearned glassmorphism, rainbow palettes, or filler copy.
- Use modern, resilient CSS: CSS variables, Grid/Flex, semantic HTML (`<nav>`, `<main>`, `<details>`, `<th scope>`, `<dialog>`), visible `:focus-visible` outlines, `prefers-reduced-motion`, and `>= 44px` touch targets on mobile.
- Prioritize typography, alignment, and spacing hierarchy before adding borders, boxes, or icons.
- Respect copyright: borrow general principles (density, hierarchy, keyboard affordances) rather than cloning branded UIs.
- Prevent mobile focus zoom by keeping form controls (`input`, `select`, `textarea`) at `>= 16px` on mobile/coarse-pointer viewports rather than disabling pinch-to-zoom.
- Keep transient confirmations and undo actions in dismissible floating flash toasts (auto-dismissing, current-session only)—never permanent in-flow banners. Ensure every alert and dynamic table cell wraps (`min-width: 0; overflow-wrap: anywhere`) and flattens nested objects instead of printing raw JSON.
- Match everyday copy to the human tone of the UI while keeping collapsed advanced disclosures genuinely technical (using inline `(i)` tooltips when helpful to bridge domain jargon).

## 5. Slop Diagnostic: score before you fix

Audit the artifact separately *before* polishing. Score how many of these 10 tells fire (lower is better):

1. **Tech gradient** — glossy blue/violet gradients by default.
2. **Generic tech hue** — unmotivated indigo/violet accent.
3. **Feature-tile grid** — equal-weight icon + heading + sentence cards with no priority.
4. **Accent rail** — decorative colored left stripe pretending to organize content.
5. **Unearned blur** — glassmorphism without a real elevation system.
6. **Monument stat** — giant vanity numbers crowding out actual workflow.
7. **Icon topper** — rounded-square icon above every heading.
8. **Center stack** — everything centered because no real composition was chosen.
9. **Default type** — unchosen default typography/scale with flat hierarchy.
10. **Wrong surface** — layout contradicts the surface archetype (e.g., marketing hero on an Operate/Monitor panel).

**Repair matched to diagnosis:**
- Tells **3, 8, 10** -> **re-layout / re-compose** (fix IA and surface choice; do not recolor).
- Tells **1, 2, 9** -> **recolor / re-typeset**.
- Tells **4, 5, 6, 7** -> **strip decoration** and replace with scale, weight, and spacing.

Do not declare done while compositional tells (3, 8, 10) still fire.

## 6. Final response format

Report concisely:
- Exact file path(s) created or modified
- Surface archetype, key flow/variants included, and Slop Diagnostic score
- Verification performed (and anything skipped)
- Next decision needed from the user
