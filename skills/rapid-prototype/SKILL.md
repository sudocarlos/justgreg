---
name: rapid-prototype
description: >-
  Builds clickable, data-backed web prototypes with zero build step using
  json-server v1, Basecoat v1 (CDN), and Alpine.js v3 (CDN). Use when the user
  asks for a clickable mockup, CRUD prototype, interactive UI demo, or local
  data-driven app preview. Do not use for production apps requiring
  authentication or real databases, single-file throwaway static mocks with no
  CRUD, or existing React, Next.js, or Vue codebases.
---

# Rapid Prototype (json-server v1 + Basecoat v1 + Alpine.js v3)

Build working, CRUD-backed web prototypes with zero npm build tools (no Vite,
Webpack, React, or TypeScript).

## Decision Tree

- Needs persistent CRUD, filtering, sorting, or realistic API calls → use this stack (`json-server` v1 + Basecoat v1 + Alpine.js v3).
- Needs only static layout or tiny client-only state with no REST API → use a single `index.html` with `localStorage` instead.
- Existing React/Next.js/Vue/Svelte repo or production backend/auth requirement → stop; do not use this skill.

## Standard Project Layout

Keep prototypes to 2–3 files:

```text
<project>/
├── db.json             # Realistic seed data (all IDs must be strings)
└── public/
    ├── index.html      # Basecoat v1 CDN + Tailwind v4 Play CDN + Alpine.js v3 CDN
    └── app.js          # Optional: add only when Alpine.data() logic grows large
```

## Exact CDN Boilerplate (`public/index.html`)

Load Tailwind Play CDN **after** Basecoat CSS and map Basecoat's CSS variables
so utility classes (`bg-primary`, `text-muted-foreground`, borders) work:

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Prototype</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/basecoat-css@1.4.5/dist/basecoat.cdn.min.css" />
  <script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
  <style type="text/tailwindcss">
    @theme inline {
      --color-background: var(--background);
      --color-foreground: var(--foreground);
      --color-primary: var(--primary);
      --color-primary-foreground: var(--primary-foreground);
      --color-muted: var(--muted);
      --color-muted-foreground: var(--muted-foreground);
      --color-accent: var(--accent);
      --color-accent-foreground: var(--accent-foreground);
      --color-destructive: var(--destructive);
      --color-border: var(--border);
    }
    @layer base {
      *, ::before, ::after { border-color: var(--border); }
    }
  </style>
  <script defer src="https://cdn.jsdelivr.net/npm/basecoat-css@1.4.5/dist/js/all.min.js"></script>
  <!-- Optional: load ./app.js (with defer) before Alpine when using Alpine.data() -->
  <script defer src="https://cdn.jsdelivr.net/npm/alpinejs@3/dist/cdn.min.js"></script>
</head>
```

## UI & Data Rules

1. **Read Basecoat docs on demand:** Before generating UI markup, read
   [references/basecoat.md](./references/basecoat.md) for Basecoat's official
   skill rules and component index (`llms.txt`), and fetch specific component
   pages (`https://basecoatui.com/components/<name>.md`) when needed.
2. **Basecoat v1 API only:** Use root classes (`.btn`, `.badge`, `.field`,
   `.fieldset`, `.dialog`, `.dropdown-menu`, `.card`, `.table`) with
   `data-variant`, `data-size`, and `data-invalid` attributes. Never use legacy
   v0 classes (`btn-outline`, `btn-sm`, `badge-secondary`).
3. **Read json-server v1 rules on demand:** For query operators, sorting,
   pagination, relations, and v0→v1 breaking changes, read
   [references/json-server-v1.md](./references/json-server-v1.md).
4. **String IDs in `db.json`:** Every record's `id` must be a string (`"1"`,
   `"iss-1"`). `json-server` v1 auto-generates string IDs on `POST`.

## Alpine.js + Basecoat JS Lifecycle

Basecoat's `MutationObserver` starts on `DOMContentLoaded` and auto-initializes
newly added DOM nodes. Apply these rules when mixing Alpine.js with Basecoat:

- **Script order:** Keep `defer` on Basecoat `all.min.js`, optional `app.js`
  (registering `Alpine.data(...)` inside `alpine:init`), and `alpinejs` in that
  order.
- **Dynamic children inside an existing component:** When `x-for` updates items
  inside an already-initialized `.dropdown-menu`, `.select`, `.combobox`, or
  `.tabs`, refresh that root element after Alpine flushes:
  ```js
  this.$nextTick(() => window.basecoat?.refresh(el));
  ```
- **Manual HTML injection or late mounts:** Call
  `this.$nextTick(() => window.basecoat?.initAll())` (pass `{ force: true }`
  only if resetting cached/stale component instances).
- **Multi-step DOM swaps:** Hold a deferral lease so Basecoat reconciles once
  Alpine finishes mutating:
  ```js
  const release = window.basecoat?.deferMutations();
  try {
    // mutate reactive state
    await this.$nextTick();
  } finally {
    release?.();
  }
  ```
- **Unique IDs in `x-for`:** Bind `:id`, `:for`, `:aria-controls`, and
  `:aria-labelledby` using the record's `id` so repeated dropdowns, dialogs,
  and `.field` controls never collide.
- **Inline popovers inside `.card`:** Basecoat `.dropdown-menu` and `.popover`
  are inline-positioned (not portalled); add `overflow-visible` on enclosing
  `.card` containers so menus on bottom rows are not clipped.

## Run & Verify Workflow

1. Write `db.json` and `public/index.html` (plus `public/app.js` if needed).
2. Start the server from the project root (confirm with the user before first-time package download per `rules/AGENTS.md`, then pass `--yes` so non-interactive agent terminals do not hang on `Ok to proceed? (y)`):
   ```bash
   npx --yes json-server db.json
   ```
   `json-server` v1 serves both the REST API and `./public` at
   `http://localhost:3000` (use `--port <port>` if 3000 is busy). Do **not**
   pass v0 flags (`--watch`, `--delay`).
3. Verify the API with `curl` (`GET`, `POST`, `PATCH`/`DELETE`) and open
   `http://localhost:3000` in the browser to confirm:
   - Initial records load from `db.json`.
   - Create, update, and delete persist across a full page reload.
   - Interactive Basecoat components (e.g., `<dialog class="dialog">`,
     `.dropdown-menu`, `.tabs`) open/close cleanly with zero console errors.
