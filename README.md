# Afaf Loudini website

Static French and Arabic website for https://afafloudini.com/, hosted from the repository with GitHub Pages. No JavaScript framework or build step is required to serve the committed HTML files.

## Editing

- French content, shared page structure and metadata: `scripts/build_site.py`.
- Visitor guide and its French/Arabic copy: `scripts/guide_content.py`. The guide lives at `/choisir-psychologue-casablanca.html` and `/ar-choisir-psychologue-casablanca.html`, with links from the home and interventions pages, Article metadata, paired hreflang and sitemap entries. It is published as site content; practitioner authorship or clinical review is not asserted.
- Arabic copy and paired routes: `scripts/translations_ar.py`. Every visible French string must have an Arabic translation; the build fails on missing translations.
- Responsive styles: `css/site.css`.
- Accessible mobile navigation: `js/site.js`.
- Content/image sources: `RESEARCH.md`.
- Practitioner profile: `afaf-loudini.html`; visitor information: `confidentialite.html`.
- Complete Arabic counterparts: `ar.html`, `ar-departments.html`, `ar-afaf-loudini.html`, `ar-articles.html`, `ar-localisation.html`, `ar-confidentialite.html`, and `ar-404.html` (RTL). The FR / العربية toggle switches between the same pages and preserves section anchors with JavaScript. Public page pairs have reciprocal hreflang; both error pages are noindex and excluded from the sitemap.
- User target keyword mapping and remaining factual checks: `KEYWORD-STRATEGY.md`.
- Sitemap routes and dates: generated from `PAGES` and the explicit `PAGE_UPDATED` mapping in `scripts/build_site.py`. Update a page’s date only when its content meaningfully changes; builds do not advance dates automatically.

After changing content or page templates, update the Arabic translations and regenerate with Python 3.12+ and Pillow installed:

```sh
python3 scripts/build_site.py
```

The generated HTML is committed so hosting does not need Python. Existing page URLs, `CNAME`, `robots.txt`, and `sitemap.xml` routes are retained. Original image files and legacy styles/scripts remain available for old external links; the refreshed pages use only the new stylesheet and script.

## Local preview

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Open http://127.0.0.1:8000/. Mobile navigation, appointment links, FAQs and directions work without a frontend dependency. Without JavaScript, navigation stays visible and the FAQ uses native HTML disclosure elements.

## Validation

```sh
python3 scripts/check_site.py
node --check js/site.js
```
