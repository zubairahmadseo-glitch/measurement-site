# Site

Static front end for the measurement reference site. No build step — these are the
deployable files as they stand.

```
index.html            homepage
assets/css/main.css   the design system (all tokens live in :root)
assets/js/site.js     converter, theme toggle, mobile nav (progressive enhancement only)
robots.txt            AI answer-engine crawlers are deliberately allowed
llms.txt              structured summary for LLM crawlers
```

## Before launch — replace the placeholders

1. **`example.com`** appears in `index.html` (canonical, Open Graph, JSON-LD),
   `robots.txt` and `llms.txt`. Replace every occurrence with the real domain.
2. **`MeasureBase`** is a working placeholder brand name. It appears in the `<title>`,
   the meta tags, the JSON-LD, the header wordmark and the footer. Replace all of them.
3. **Ad slots** are empty reserved boxes (`.ad-slot`). They hold their height so that
   inserting AdSense cannot shift the layout. Drop the ad unit inside them.
4. **`/search/`** is referenced in the JSON-LD `SearchAction` and disallowed in
   `robots.txt`. Either build that endpoint or remove the `potentialAction` block.

## Checked

Rendered at 1280px and 390px in both light and dark: no horizontal overflow, no
console errors, one `<h1>`, valid JSON-LD, all `aria-*` and `label for` references
resolve, no duplicate IDs. The converter was exercised in the browser:
12 in → 30.48 cm, 12 in → 304.8 mm, 2 oz → 56.699 g, 212 °F → 100 °C,
10 cm → 3.937 in (nearest 64th 3 15/16").

## Conventions for the pages that follow

- One `<h1>` per page, headings in order, answer before explanation.
- Imperial first with the metric equivalent alongside — US audience.
- Every dimension carries a source and a verification date, or it does not ship.
- Max 6–8 internal links in body copy; see the linking rules in the root `CLAUDE.md`.

## Design preview

`.preview.html` at the repository root is a generated single-file copy of this
homepage, published as a Claude Artifact for live review. Regenerate it with:

```bash
python3 tools/build-preview.py
```

It is tracked in git rather than ignored because the artifact is published from
that exact path — publishing from a different path would create a second
artifact under a new URL. Edit `site/index.html`, then rebuild the preview.
