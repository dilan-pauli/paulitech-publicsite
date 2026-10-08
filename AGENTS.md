# AGENTS.md

Instructions and repository guidelines for AI coding agents working on `paulitech-publicsite`.

---

## 1. Hard Rules & Permissions

1. **Git Commit Authorization:** 
   - **CRITICAL:** You do NOT commit changes on your own. Always ask the user for explicit permission before staging or committing changes to Git.
2. **Prefer Cached Sources & Avoid Building From Source:**
   - Always prefer binary caches and prebuilt binaries over building from source. Avoid triggering lengthy compilations or toolchain builds.
3. **Surgical Changes:**
   - Touch only what must be changed to satisfy the user request.
   - Do not refactor unrelated code or adjust whitespace/formatting of untouched code.
   - Remove imports or variables made obsolete by your changes, but do not delete existing unused code unless requested.
4. **Documentation Integrity:**
   - Preserve existing comments, docstrings, and documentation unless instructed otherwise.
5. **Library Documentation (`ctx7`):**
   - Use the `ctx7` CLI to fetch current documentation whenever inquiring about libraries or APIs (e.g., Astro, Tailwind CSS, Vite):
     1. `npx ctx7@latest library <name> "<query>"`
     2. `npx ctx7@latest docs <libraryId> "<query>"`

---

## 2. Project Overview & Architecture

PauliTech Public Site is a high-performance marketing and service website for PauliTech (Data Consolidation & IT Services based in Saskatoon, SK).

- **Framework:** [Astro](https://astro.build/) (v6) with static site generation (`output: "static"`).
- **Styling:** [Tailwind CSS](https://tailwindcss.com/) (v4) integrated via `@tailwindcss/vite` in [astro.config.mjs](file:///home/dpauli/paulitech-publicsite/astro.config.mjs).
- **Type Checking:** TypeScript with strict configuration ([tsconfig.json](file:///home/dpauli/paulitech-publicsite/tsconfig.json) extending `astro/tsconfigs/strict`).
- **Environment:** Managed via [devenv](https://devenv.sh/) and [direnv](https://direnv.net/).

### Directory Layout

| Path | Purpose |
|---|---|
| `src/pages/` | Astro file-based routes (`index.astro`, etc.). Routes match filenames. |
| `src/layouts/` | Page layout wrappers (e.g. `Layout.astro`), providing standard `<head>`, fonts, and global wrappers. |
| `src/styles/` | Global styles (`global.css`) containing Tailwind v4 `@theme` tokens and custom `@utility` classes. |
| `src/components/` | Reusable Astro/UI components. |
| `public/` | Static files (favicons, images, robots.txt) copied directly to `./dist/`. |
| `devenv.nix` | Development environment definition (Node 22 LTS, npm, scripts, processes). |
| `devenv.yaml` | Devenv inputs and package feeds. |
| `.envrc` | Direnv hook loading the devenv shell automatically. |

---

## 3. Development Environment (`devenv` & `direnv`)

The repository uses `devenv` (backed by Nix) to provide reproducible tooling without requiring manual global package installations.

- **Automatic Activation:** When using `direnv`, entering the project directory automatically activates the development environment.
- **Manual Shell:** To enter manually, run `devenv shell`.
- **Node & Package Manager:** Node.js 22 LTS with `npm`. Dependencies are installed automatically upon entering the devenv shell.

---

## 4. Development & Verification Commands

All commands can be run inside the devenv shell (`devenv shell`) or directly if direnv is active:

| Command | Action |
|---|---|
| `npm run dev` (or `dev`) | Starts local Astro dev server at `http://localhost:4321` |
| `npm run build` (or `build`) | Compiles static production build into `./dist/` |
| `npm run preview` (or `preview`) | Starts local preview server of the `./dist/` production build |
| `npm run astro check` (or `check`) | Runs Astro diagnostic & TypeScript type checker |
| `devenv test` | Runs automated environment verification and builds the project |
| `devenv up` | Runs background processes (dev server) managed by devenv |

### Verification Workflow for AI Agents

Before reporting any task complete, follow this verification sequence:
1. **Type & Diagnostics:** Run `npm run astro check` to verify there are 0 errors and 0 warnings.
2. **Build Verification:** Run `npm run build` (or `devenv test`) to guarantee that static assets and pages bundle cleanly into `./dist/`.
3. **Visual / Interaction Verification:** When altering layout, CSS, or interactive components, test in browser or verify DOM structure.

---

## 5. Code Conventions & Styling Guidelines

### Tailwind CSS v4 System
Tailwind v4 uses CSS-first configuration in [src/styles/global.css](file:///home/dpauli/paulitech-publicsite/src/styles/global.css):
- **Theme Tokens:** Custom color palettes (`primary-fixed`, `secondary-container`, `surface-container`, etc.) and typography variables are configured inside `@theme`.
- **Custom Utilities:** Specialized UI utilities (`text-display-lg`, `glass-panel`, `neon-glow-cyan`, `circuit-watermark`, `bg-grid-ambient`) are declared with `@utility`.
- **Fonts:** Space Grotesk (display/headlines/labels) and Inter (body copy), alongside Material Symbols Outlined.

### Astro Components
- Declare component script/props in the frontmatter block (`---`).
- Provide an explicit `interface Props` for component properties.
- Use semantic HTML tags (`<header>`, `<main>`, `<section>`, `<article>`, `<footer>`).
- Style using Tailwind utility classes or scoped `<style>` blocks when strictly necessary.
