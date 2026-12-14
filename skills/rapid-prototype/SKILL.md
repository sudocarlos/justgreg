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
Webpack, React, or TypeScript). For static layouts or single-file mocks with no
REST API, hand off to `ui-design` instead.

## Standard Project Layout

Keep prototypes to 2–3 files:

```text
<project>/
├── db.json             # Realistic seed data (all IDs must be strings)
└── public/
    ├── index.html      # Basecoat v1 CDN + Tailwind v4 Play CDN + Alpine.js v3 CDN
    └── app.js          # Optional: add only when Alpine.data() logic grows large
```

## Starter Boilerplate (`public/index.html`)

Start from [templates/index.html](./templates/index.html) (relative to this
skill). Keep Tailwind Play CDN **after** Basecoat CSS with the `@theme inline`
variable mapping so utility classes (`bg-primary`, `text-muted-foreground`,
borders) resolve to Basecoat tokens.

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
4. **String IDs & synthetic data in `db.json`:** Every record's `id` must be a string (`"1"`,
   `"iss-1"`). `json-server` v1 auto-generates string IDs on `POST`. Use synthetic fixtures only — never put real PII or secrets in `db.json`.

## Privacy / Offline Mode (No-CDN)

Honor any no-CDN or privacy policy recorded in `CONTRIBUTING.md`:

- **Vendor locally (`public/vendor/`):** Download pinned `basecoat.cdn.min.css`, `all.min.js`, and `alpine.min.js` into `public/vendor/` with a `VERSIONS.txt` (version + license) and load via `./vendor/...`. Either vendor `@tailwindcss/browser@4` as well, or drop Tailwind Play CDN and rely on Basecoat classes plus plain CSS Grid/Flex.
- **CDN hardening (when CDN is allowed):** Pin exact versions (no floating `@3` tags) and prefer `integrity="sha384-..."`, `crossorigin="anonymous"`, and `referrerpolicy="no-referrer"`.
- **Enforce with CSP:** Add a restrictive `Content-Security-Policy` `<meta>` (`default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'self';`). Note that standard Alpine.js needs `'unsafe-eval'` in `script-src` (or use `@alpinejs/csp` for strict CSP without `'unsafe-eval'`).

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
2. Start the server from the project root bound to localhost (pass `--yes` so non-interactive agent terminals do not hang on `Ok to proceed? (y)`):
   ```bash
   npx --yes json-server --host 127.0.0.1 db.json
   ```
   `json-server` v1 serves both the REST API and `./public` at
   `http://127.0.0.1:3000` (use `--port <port>` if 3000 is busy). Do **not**
   pass v0 flags (`--watch`, `--delay`).
3. Verify `http://127.0.0.1:3000` in the browser (or via `webapp-qa` for full
   end-to-end checks) to confirm:
   - Initial records load from `db.json`.
   - Create, update, and delete persist across a full page reload.
   - Interactive Basecoat components (e.g., `<dialog class="dialog">`,
     `.dropdown-menu`, `.tabs`) open/close cleanly with zero console errors.
