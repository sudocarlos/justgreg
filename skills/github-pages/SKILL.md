---
name: github-pages
description: Create, edit, and deploy GitHub Pages sites and project documentation with Astro Starlight. Use when setting up project docs, landing pages, custom domains, or GitHub Pages deployments. Follow the repo's existing docs framework if already configured unless migrating; do not use for local CRUD prototypes.
---

# GitHub Pages (Astro Starlight Default)

Create, edit, and maintain clean project websites and documentation hosted on GitHub Pages. Keep `README.md` short as a front door (pitch, quick install, link to live docs) and put multi-page guides, install tabs, and references on GitHub Pages.

## Decision Tree

Take the simplest option that fits the project:

1. **Docs + product landing page (default):** Stock **Astro Starlight** (`template: splash` in `src/content/docs/index.mdx` + 3-column docs with built-in Pagefind search, `<Tabs>`, dark/light mode, and sidebar). Zero custom Astro pages; lowest maintenance.
2. **Custom product presentation + docs (progressive upgrade):** Keep Starlight for `/docs/*`, and add a custom `src/pages/index.astro` (designed via `ui-design` — e.g., an interactive prompt/demo workbench or editorial layout) only when the user asks for a bespoke landing page beyond `template: splash`.
3. **Simple showcase only (1–3 static pages, no docs):** Plain static HTML/CSS designed via `ui-design`, deployed directly from `/docs` or GitHub Actions with zero build step.

If the repo already uses another docs framework (VitePress, Docusaurus, Zensical/MkDocs, Jekyll), follow the existing framework unless the user explicitly asks to migrate.

## Standard Repo Layout

Keep the site in a `site/` subfolder so it does not clutter an app or plugin root (use repo root only for a dedicated docs-only repository):

```text
<repo>/
├── README.md                          # Short front door linking to the live Pages URL
├── .github/workflows/deploy-pages.yml # Copied from templates/deploy-pages.yml
└── site/
    ├── astro.config.mjs               # site, base, title, sidebar, social links
    ├── package.json
    ├── public/
    │   └── CNAME                      # Optional: bare custom domain (e.g. example.dev)
    └── src/
        ├── pages/index.astro          # Optional: only for bespoke landing pages (Option 2)
        └── content/docs/
            ├── index.mdx              # Default landing page (template: splash)
            └── guides/
                └── install.mdx        # Standard 3-column docs page
```

## 1. Create a New Site

1. **Scaffold Starlight** (after user approval for new npm dependencies; disable Astro telemetry):

```bash
npm create astro@latest site -- --template starlight --no-git
npx --prefix site astro telemetry disable
```

2. **Configure `site` and `base` in `site/astro.config.mjs`:**
   - **Project repo (`https://<user>.github.io/<repo>/`):** set both `site: 'https://<user>.github.io'` and `base: '/<repo>'`.
   - **User/org root repo or custom domain (`site/public/CNAME`):** set `site: 'https://<domain>'` and omit `base` (defaults to `'/'`).
   - Group pages in `starlight({ title, sidebar: [...] })` rather than leaving a flat list.
3. **Author the default splash page (`site/src/content/docs/index.mdx`):** Use `template: splash` with a concise hero (`tagline`, 1–2 `actions`) and structured links — avoid equal-weight icon-topped feature grids (run the `ui-design` Slop Diagnostic if adding custom layout).
4. **Wire GitHub Actions deployment:** Copy `templates/deploy-pages.yml` (relative to this skill) to `.github/workflows/deploy-pages.yml`, keeping `path: site` (or `.` for a root docs repo) and matching the repo's default branch.
5. **Enable Pages & optional custom domain:**
   - **Visibility warning:** GitHub Pages sites are publicly readable on the internet by default (even on private repos unless GitHub Enterprise access control is enabled). Confirm public visibility before enabling Pages.
   - Set **Settings -> Pages -> Source -> GitHub Actions** (check status via `gh api repos/<owner>/<repo>/pages`; private repos require GitHub Pro/Team/Enterprise).
   - For a custom domain, put the bare domain (no `https://`, no trailing slash) in `site/public/CNAME`, point DNS (`A`/`AAAA` or `CNAME`), and enable **Enforce HTTPS**.
6. **Trim `README.md`:** Keep a short pitch, quickstart/install snippet, and link to the live Pages site so docs do not drift.

## 2. Edit & Maintain Existing Docs

- **Adding pages:** Create `.md`/`.mdx` files under `site/src/content/docs/` with `title` and `description` frontmatter and wire them into `sidebar` (or `autogenerate`).
- **Use Starlight built-ins first:** Prefer `@astrojs/starlight/components` (`<Tabs syncKey="...">`, `<TabItem>`, `<Steps>`, `<Aside>`, `<CardGrid>`, `<Card>`, `<FileTree>`) over extra UI libraries; use `syncKey` on platform tabs so selections persist across pages.
- **Custom landing page (Option 2):** Design via `ui-design`, create `site/src/pages/index.astro`, remove `site/src/content/docs/index.mdx` to avoid route collisions, and keep `/docs/*` in Starlight.
- **Link & asset hygiene:** Account for `base` on internal links under `/<repo>/`, store static files (`CNAME`, favicons, logos, self-hosted fonts) in `site/public/`, prefer system or self-hosted fonts over external font CDNs, and omit third-party analytics/embeds by default.

## 3. Manage & Troubleshoot Deployments

Check recent workflow runs and failed build logs with `gh`:

```bash
gh run list --workflow deploy-pages.yml --limit 5
gh run view <run-id> --log-failed
```

Common pitfalls to check first:
- **404 on assets or links:** Missing or mismatched `base` in `site/astro.config.mjs` (forgot `/<repo>` on a project site, or kept `/<repo>` after adding a custom domain).
- **Deploy job rejected:** Repository Pages source is still set to *Deploy from a branch* instead of *GitHub Actions*, or workflow `permissions` lacks `pages: write` / `id-token: write`.
- **Custom domain reset after deploy:** Missing `site/public/CNAME` (Astro overwrites `dist/` on every build, so `CNAME` must live in `public/`).

## 4. Verify Before Finishing

1. Run a production build locally to catch invalid frontmatter, broken MDX, or bad imports:

```bash
npm --prefix site run build
```

2. Preview locally (`npm --prefix site run preview`) and verify desktop + mobile (`360px`), search, tabs, and zero console errors via `webapp-qa` (or browser verification).
