# Petland Oman Website & Sanity CMS

Official source code for **Petland Oman** (`https://www.petlandoman.com/`), a static multi-page website paired with a **Sanity CMS v6 Studio** for blog management, a **Vercel Serverless Function** (`/api/posts`) for live Sanity blog queries, and **Shopify** storefront integration (`https://shop.petlandoman.com/`).

---

## 1. Architecture & Tech Stack

- **Frontend:** Semantic HTML5, custom CSS3 (`style.css`), and Vanilla JavaScript (`script.js`)
- **Hosting & Routing:** Vercel (`vercel.json`) serving static pages with clean URL rewrites (e.g., `/about` -> `/pages/about.html`), permanent redirects from `.html` paths, long-term asset caching headers, and `/studio` routing
- **CMS:** Sanity Studio v6 (`sanity.config.ts`, `sanity.cli.ts`, `schemaTypes/`) pre-built to `studio/`
- **Backend API:** Vercel Serverless Function (`api/posts.js`) proxying GROQ queries to Sanity (`1dvvzwi3` / `production`)
- **E-Commerce:** External Shopify store (`https://shop.petlandoman.com/`) linked via navigation, category cards, and floating cart buttons, alongside direct WhatsApp product/service enquiry links (`wa.me/96879260091`)

---

## 2. Project Structure

```text
.
├── index.html               # Homepage
├── style.css                # Global stylesheet (desktop, tablet, mobile responsive)
├── script.js                # Core frontend controller (header, nav, slideshow, modals, form, marquees)
├── pages/                   # Inner website pages (15 HTML pages)
│   ├── about.html
│   ├── accessories.html
│   ├── all-services.html
│   ├── blog.html            # Fetches posts from /api/posts -> Sanity CDN -> Sanity API -> local fallback
│   ├── boarding.html
│   ├── contact.html
│   ├── grooming.html
│   ├── hygiene.html
│   ├── pet-food.html
│   ├── privacy.html
│   ├── products.html
│   ├── return-policy.html
│   ├── services.html
│   ├── terms.html
│   └── toys.html
├── api/
│   └── posts.js             # Vercel serverless function querying Sanity blog posts
├── assets/
│   ├── docs/                # Brand & UI design PDFs
│   ├── images/              # Site imagery, product photos, branch photos, posters
│   └── videos/              # Product & service showcase videos
├── favicon_io/              # Favicons and site.webmanifest
├── favicon.ico              # Root favicon
├── schemaTypes/             # Sanity CMS document & object schemas (post, author, category, blockContent)
├── studio/                  # Built Sanity Studio bundle served at /studio via vercel.json
├── static/                  # Sanity static assets placeholder
├── sanity.config.ts         # Sanity Studio configuration (projectId: 1dvvzwi3, dataset: production)
├── sanity.cli.ts            # Sanity CLI configuration (vite base: /studio/)
├── vercel.json              # Vercel rewrites, redirects, and Cache-Control headers
├── robots.txt               # Search engine crawl rules
├── sitemap.xml              # XML sitemap for https://www.petlandoman.com/
├── dev_server.py            # Local Python preview server emulating vercel.json rewrites/redirects
├── package.json             # Sanity Studio dependencies and scripts
├── package-lock.json        # Locked dependency tree
├── tsconfig.json            # TypeScript configuration for Sanity config and schemas
├── eslint.config.mjs        # ESLint configuration for Sanity Studio
└── .env.example             # Safe environment variable reference template
```

---

## 3. Prerequisites

- **Node.js** (v20 or later recommended) and **npm** (for Sanity Studio development and builds)
- **Python 3.x** (optional, for running `dev_server.py` locally to preview clean URLs)

---

## 4. Installation

Install Sanity Studio and tooling dependencies from the locked manifest:

```bash
npm ci
```

*(Or `npm install` if modifying dependencies.)*

---

## 5. Local Development Preview

Because `pages/*.html` use clean routes (`/about`, `/services`, `/blog`, `/contact`) configured in `vercel.json`, use the included Python preview server rather than opening HTML files via `file://`:

```bash
python dev_server.py
```

Then open `http://localhost:8080` in your browser.

To run Sanity Studio locally for schema or content testing:

```bash
npm run dev
```

*(Note: Local `/api/posts` serverless execution requires Vercel CLI `vercel dev`. When `/api/posts` is unavailable locally, `pages/blog.html` automatically falls back to the public Sanity CDN API, then direct Sanity API, and finally built-in fallback posts.)*

---

## 6. Environment Variables

No `.env` file is required for public read-only operation because `api/posts.js` and `pages/blog.html` default to `projectId: "1dvvzwi3"` and `dataset: "production"`.

If overriding defaults or enabling authenticated Sanity API requests in `api/posts.js`, configure the variables documented in `.env.example`:

- `NEXT_PUBLIC_SANITY_PROJECT_ID` — Sanity project ID (defaults to `1dvvzwi3`)
- `NEXT_PUBLIC_SANITY_DATASET` — Sanity dataset name (defaults to `production`)
- `SANITY_API_TOKEN` — Optional Bearer token for Sanity API requests

**Security Note:** Never commit `.env`, `.env.local`, or API tokens to source control.

---

## 7. Sanity CMS Setup & Usage

- **Project ID:** `1dvvzwi3`
- **Dataset:** `production`
- **Studio Base Path:** `/studio`
- **Schemas (`schemaTypes/`):**
  - `post` (Title, Slug, Author, Main Image, Categories, Published Date, Rich Text Body)
  - `author` (Name, Slug, Image, Bio)
  - `category` (Title, Description)
  - `blockContent` (Portable Text blocks, headings, lists, links, inline images)

### Managing Studio

1. Authenticate with Sanity (requires an authorized Sanity account on project `1dvvzwi3`):
   ```bash
   npx sanity login
   ```
2. Run Studio locally:
   ```bash
   npm run dev
   ```
3. Rebuild the static Studio bundle into `studio/` (served at `https://www.petlandoman.com/studio`):
   ```bash
   npm run build
   ```
4. Optionally deploy Studio directly to Sanity hosting (`*.sanity.studio`):
   ```bash
   npm run deploy
   ```

---

## 8. Build & Deployment (Vercel)

The production site is configured via `vercel.json` with `"framework": null` and `"outputDirectory": "."`:

- Static HTML, CSS, JS, assets, and the pre-built `studio/` bundle are served directly.
- `/api/posts.js` deploys automatically as a Vercel Serverless Function.
- If you update Sanity schemas or Studio configuration, run `npm run build` before committing/deploying so `studio/` reflects the updated bundle.
- To deploy via Vercel CLI (from an authorized account):
  ```bash
  vercel --prod
  ```
  Or push to the connected Git repository with Vercel auto-deployments enabled.

---

## 9. Client Handover Notes

1. **Ownership & Access Checklist:** Ensure the client has admin/owner access to:
   - **Domain & DNS:** `petlandoman.com` / `www.petlandoman.com`
   - **Hosting:** Vercel project and connected Git repository
   - **CMS:** Sanity.io project `1dvvzwi3` (`production` dataset)
   - **E-Commerce:** Shopify storefront at `https://shop.petlandoman.com/`
   - **Business Channels:** WhatsApp (`+968 7926 0091`) and contact email (`info.petland@capitalgroupom.com`)
2. **Blog Data Flow:** `pages/blog.html` queries `/api/posts` first, falls back to Sanity CDN (`apicdn.sanity.io`) and Sanity API (`api.sanity.io`), and falls back to static post cards if unreachable.
3. **Contact Form:** `script.js` routes contact form submissions via `mailto:info.petland@capitalgroupom.com`.
4. **Preserved Assets:** All files in `assets/` (including brand PDFs in `assets/docs/` and backup/archive product media) are preserved untouched from the live repository.
