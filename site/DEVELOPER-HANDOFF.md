# MeasureTimes — developer handoff

**Domain:** measuretimes.com
**What this is:** a complete, working static front end — 23 pages, a design system, and three
working JavaScript tools. Nothing here is a mockup. Open `index.html` in a browser and it
runs.

**What is needed from you:** put it on WordPress (or whatever stack you prefer) without
losing the URL structure, the design system, or the tools.

---

## 1. What you are getting

```
index.html                       homepage
<section>/index.html             22 more pages, already at their final URLs
assets/css/main.css              the whole design system, ~600 lines, no framework
assets/js/site.js                converter, ruler, countdown, nav, theme — vanilla JS, no deps
robots.txt                       AI crawlers deliberately allowed
llms.txt                         structured site summary for LLM crawlers
sitemap.xml                      all 23 URLs
```

No build step, no npm, no bundler. Two external requests only: Google Fonts, and nothing else.

### Run it locally

```bash
cd site && python3 -m http.server 8080
```

Then open `http://localhost:8080`. Everything works offline except the webfont.

---

## 2. URLs are flat — and must not change

Articles sit at the root. Sections keep a folder. This was decided deliberately and changing it
after launch means 301s on every page, so please keep it.

| URL | Page | Type |
|---|---|---|
| `/` | Homepage | Page |
| `/tools/` | Tools hub | Page |
| `/actual-size-ruler/` | Ruler tool | Page (JS) |
| `/countdown-timer/` | Countdown tool | Page (JS) |
| `/convert/` | Converter | Page (JS) |
| `/how-we-measure/` | Methodology | Page |
| `/about/` `/contact/` `/editorial-policy/` `/corrections/` | Trust | Pages |
| `/privacy-policy/` `/cookie-policy/` `/terms/` `/disclaimer/` | Legal | Pages |

**Articles come later and go at the root**, not nested: `/6-inches/`, `/2mm/`,
`/coke-can-dimensions/`, `/how-long-until-2-pm/`.

**Section hubs come later too** and keep their folder: `/length/`, `/weight/`, `/specs/`,
`/time/`, `/home-sizes/`, `/area/`, `/fit/`.

### WordPress

Articles are posts; the permalink structure is `/%postname%/` — nothing else. Hubs are Pages.
Do **not** ship `/category/length/` or `/blog/6-inches/`.

Categories still get created (length, weight, specs, time, home-sizes, area, fit, convert)
because they drive the hub listings and the breadcrumbs — they just never appear in a URL.

## 3. The design system

Everything is CSS custom properties on `:root` in `assets/css/main.css`. No Tailwind, no
Bootstrap, no preprocessor.

### Palette

| Token | Light | Role |
|---|---|---|
| `--teal-900` | `#062d33` | Header, footer, hero gradient end |
| `--teal-800` | `#0a3e47` | Page headers, hero gradient start |
| `--teal-700` | `#0e525e` | Brand colour, footer CTA band |
| `--amber-400` | `#f2a71b` | Buttons, highlights, wordmark accent |
| `--amber-600` | `#a85f06` | Eyebrow text, verified badges |
| `--bg` | `#f7f5f1` | Page background — warm, not blue-grey |
| `--ink` | `#171310` | Body text |

Dark mode is fully built: `@media (prefers-color-scheme: dark)` plus a `[data-theme="dark"]`
override so the toggle wins either way. **Every colour is a token** — if you add a component,
take its colours from `:root`, never a literal hex, or dark mode breaks.

### Type

Three roles, all from Google Fonts:
- **Bricolage Grotesque** — headings
- **IBM Plex Sans** — body
- **IBM Plex Mono** — every number, with `tabular-nums` so figures align in columns

### Components already built

`.btn` (primary / ghost / onbrand / sm) · `.card` · `.chip` · `.tool-card` · `.cat-tabs` ·
`.field` · `.conv-out` · `.steps` · `.verified` · `.ad-slot` · `.pagehead` · `.crumbs` ·
`.dropdown` · `.tscroll` + `table` · `.prose` · `.callout` · `.cd-unit` · `.ruler-stage` ·
`.form-grid`

Use these rather than writing new ones. The site has 57 more pages coming; consistency matters
more than novelty.

---

## 4. The three tools — please keep these working

These are the site's entire competitive advantage. No competitor in this niche has a single
working tool. If they break, the site is just another blog.

### Converter (`#converter`, on `/` and `/convert/`)
Length, weight, volume, temperature. Imperial listed first. Gives the nearest 64th of an inch
alongside the decimal, because that is the marking on a real rule.
**Verified:** 12 in → 30.48 cm · 2 oz → 56.699 g · 212 °F → 100 °C · 10 cm → 3 15/16″

### Actual-size ruler (`#ruler-canvas`, on `/tools/actual-size-ruler/`)
The signature feature. The viewer drags a slider until an on-screen block matches a real bank
card (85.60 mm, ISO/IEC 7810 ID-1), which gives us their screen's true pixels-per-inch. The
canvas then draws a ruler at genuine 1:1. Calibration is stored in `localStorage` only — it
never leaves the browser, and every read is wrapped in try/catch.

### Countdown (`#countdown`, on `/tools/countdown/`)
Ticks every second, handles the local timezone, and rolls over to tomorrow once the target
time has passed.

All three are progressive enhancement: every link and all copy is in the HTML. If the JS
fails, nothing is lost but the interactivity.

---

## 5. What still needs doing

| # | Task | Notes |
|---|---|---|
| 1 | **Ad units** | `.ad-slot` divs already reserve their height so AdSense cannot shift the layout. Drop the unit inside; do not change the min-height |
| 2 | **Contact email** | The contact page says the address is still to be added. AdSense approval needs a real one |
| 3 | **Forms** | Contact and correction forms are marked `data-demo` and do nothing on submit. Wire them to a handler or a mailbox |
| 4 | **Author** | The about page and the author slot are intentionally empty. They will carry a real name — do not fill them with placeholder credentials |
| 5 | **Cookie banner** | The cookie policy describes the consent categories. The banner itself is not built |
| 6 | **Favicon / OG image** | Not created yet |
| 7 | **Analytics + Search Console** | Nothing installed. Search Console on day one |
| 8 | **Legal review** | The four legal pages are plain-English drafts, not advice |

### Deliberately not in this build

`/write-for-us/` and `/advertise/` exist in the generator but are **not** published. Guest
contributions and ad sales start once the site has traffic and authority, around month six.
Inviting them on day one signals a link farm and there is nothing to sell yet.

The seven section hubs and the 48 articles are also not in this build. They ship cluster by
cluster — Time first, then Weight, then Convert, then Specs, then Length. Each hub goes live
only when it has real articles under it, and only then does it enter the navigation.

## 6. Hard requirements

Please do not regress any of these. They were built deliberately and they were verified.

- **One `<h1>` per page**, headings in sequence, no skipped levels
- **No horizontal scroll at 390px.** Checked on every page
- **Valid JSON-LD** on every page. The homepage carries WebSite + SearchAction, Organization,
  WebPage and an ItemList of the sections
- **Zero console errors**
- **Keyboard accessible** — skip link, visible focus rings, `aria-expanded` on the dropdowns,
  labels tied to every input
- **`prefers-reduced-motion`** respected
- **No layout shift.** Ad slots and the ruler canvas have reserved dimensions
- **Internal links only to pages that exist.** Where a planned page is not built, the anchor
  text is bolded instead of linked. Keep that convention — there are 57 pages still to come

Quick check after your build:

```bash
# one h1 per page
for f in $(find . -name index.html); do printf "%s %s\n" "$(grep -c '<h1' $f)" "$f"; done

# every internal link resolves
grep -rho 'href="/[^"]*"' --include=index.html . | sed 's|href="||;s|"||' \
  | grep -v '^/assets/' | sort -u \
  | while read u; do [ -f ".${u}index.html" ] || echo "NOT BUILT: $u"; done
```

---

## 7. If you would rather not use WordPress

The site is already static and already fast. Netlify, Cloudflare Pages or Vercel would serve
`site/` as-is with no changes at all. The only reason to use WordPress is if the owner wants to
publish articles without a developer — which is a fair reason, but it is the only one.

If you do go static, articles can be generated the same way these 23 pages were: one template,
one data file, one Python script. Ask for `tools/build_site.py`.

---

## 8. Questions

The design decisions, the colour reasoning and the content plan behind all of this are in the
project's `CLAUDE.md`. The full content roadmap — 69 planned pages with keywords, search
volume and internal linking — is in `roadmap/Measurement-Site-Roadmap.xlsx`.
