# Taqwa Architecture & Development Limited: website

Static site (HTML, CSS, JS). No build step.

## Deploy on Vercel
1. Put this folder in a GitHub repo (or use `npx vercel` from this folder).
2. Vercel: Add New > Project > import the repo. Framework Preset: Other. Build command: none. Output directory: leave empty (root).
3. Deploy. Then add your domain under Project > Settings > Domains.

## Still to fill
- Founded year, process steps and client testimonial in `index.html` (search for `[`).
- Real photos: set `style="--photo:url(img/name.jpg)"` on each `.prow` (see comment in index.html).
- Logo: replace the "taqwa" text in the nav and `favicon.svg`.
- Once the domain is live, add a canonical link and `og:image` in `<head>`.
