---
name: github-pages
description: Create, edit, and deploy GitHub Pages sites and project documentation with Astro Starlight. Use when setting up project docs, landing pages, custom domains, or GitHub Pages deployments.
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

1. **Confirm dependencies first:** Ask for explicit user approval before running `npm create` or installing Node packages.
2. **Scaffold Starlight:**

```bash
npm create astro@latest site -- --template starlight --no-git
```

3. **Configure `site` and `base` in `site/astro.config.mjs`:**
   - **Project repo (`https://<user>.github.io/<repo>/`):** set both `site: 'https://<user>.github.io'` and `base: '/<repo>'`.
   - **User/org root repo (`https://<user>.github.io/`) or custom domain (`site/public/CNAME`):** set `site: 'https://<domain>'` and omit `base` (defaults to `'/'`).
   - Add sidebar groups in `starlight({ title, sidebar: [...] })` rather than leaving an unorganized flat list.
4. **Author the default splash landing page (`site/src/content/docs/index.mdx`):**
   - Use `template: splash` frontmatter with a concise hero (`tagline`, 1–2 primary/secondary `actions`), followed by structured links or a compact directory — avoid generic equal-weight icon-topped feature grids (run the `ui-design` Slop Diagnostic if adding custom layout).
5. **Wire GitHub Actions deployment:**
   - Copy `templates/deploy-pages.yml` (relative to this skill directory) to `.github/workflows/deploy-pages.yml`.
   - Keep `path: site` matching your site folder (change to `.` for a root-level docs repo).
   - Confirm the trigger branch matches the repo's default branch (`main` vs `master`).
6. **Enable GitHub Pages in repository settings:**
   - Direct the user to **Settings -> Pages -> Build and deployment -> Source -> GitHub Actions** (or check current status via `gh api repos/<owner>/<repo>/pages`).
   - Note that GitHub Pages on **private** repositories requires a GitHub Pro, Team, or Enterprise plan.
7. **Custom domain (optional):**
   - Put the bare domain (no `https://`, no trailing slash) in `site/public/CNAME`.
   - Configure DNS records (`A`/`AAAA` for apex domains or `CNAME` for subdomains) at the DNS provider, then enable **Enforce HTTPS** in repository Pages settings once DNS propagates.
8. **Trim `README.md`:** Keep a concise pitch, quickstart/install snippet, and prominent link to the live Pages site so docs do not drift across two places.

## 2. Edit & Maintain Existing Docs

- **Adding pages:** Create `.md` or `.mdx` files under `site/src/content/docs/` with required `title` and `description` frontmatter, then wire them into `sidebar` in `site/astro.config.mjs` (or use `autogenerate: { directory: '...' }`).
- **Use Starlight built-ins first:** Reach for built-in components from `@astrojs/starlight/components` (`<Tabs syncKey="...">`, `<TabItem>`, `<Steps>`, `<Aside>`, `<CardGrid>`, `<Card>`, `<FileTree>`) instead of installing extra UI libraries. Use `syncKey` on install/platform tabs so a reader's choice persists across pages.
- **Upgrading to a custom landing page (Option 2):** When the user wants a custom interactive or editorial homepage, design it with `ui-design`, create `site/src/pages/index.astro`, remove `site/src/content/docs/index.mdx` so routes do not collide, and keep all `/docs/*` pages in Starlight.
- **Link & asset hygiene:** Verify internal links account for `base` when deployed under `/<repo>/`. Put static files (logos, favicons, `CNAME`) in `site/public/`.
- **Avoid plugin/package bloat:** If the repo is also distributed as a plugin or package, ensure packaging/test scripts do not accidentally bundle `site/node_modules/` or `site/dist/`.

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

2. Preview locally (`npm --prefix site run preview`) and verify desktop + mobile (`360px`), search, tabs, and zero console errors using `webapp-qa` (or browser verification). Never claim browser or deploy checks that did not run.
