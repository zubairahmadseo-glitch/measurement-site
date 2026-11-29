# Site

The deployable front end for **measuretimes.com**. No build tooling to install — these are
the files as they ship.

```
index.html              homepage
<section>/index.html    the other 22 pages, pretty URLs
assets/css/main.css     the design system — every colour is a token on :root
assets/js/site.js       converter, ruler, countdown, nav, theme (progressive enhancement)
robots.txt              AI answer-engine crawlers are deliberately allowed
llms.txt                structured summary for LLM crawlers
sitemap.xml             generated, all 23 pages
```

## Do not edit these files by hand

Every page is generated from one template so the header, footer and internal linking stay
identical across the site. Edit the generator, then rebuild:

```bash
python3 tools/build_site.py
```

That writes `site/` (the real site) and `preview/` (a flat-file copy with links rewritten,
used for the clickable artifact preview). The brand name and domain are set once at the top
of `tools/build_site.py` — `BRAND` and `DOMAIN`.

The two files you *can* edit directly are `assets/css/main.css` and `assets/js/site.js`.

## Still to do before launch

1. **Ad slots** — `.ad-slot` elements are empty boxes that hold their height so inserting
   AdSense cannot shift the layout. Drop the ad unit inside them.
2. **`/search/`** — referenced in the homepage JSON-LD `SearchAction` and disallowed in
   `robots.txt`. Either build it or remove the `potentialAction` block.
3. **Contact email** — the contact page says the address is still to be added. AdSense
   approval needs one.
4. **Author** — the about page and the author attribution block are deliberately empty.
   They will carry a real name, not invented credentials.
5. **Forms** — the pitch, advertise, contact and correction forms are marked `data-demo` and
   do nothing on submit. Wire them to a form handler or a mailbox.
6. **Legal pages** — plain-English drafts. Have them reviewed against your jurisdiction and
   your actual ad and analytics stack.

## Verified

Crawled all 23 pages: no broken internal links, no console errors, no horizontal overflow at
1280px or 390px, exactly one `<h1>` per page, valid JSON-LD. The converter was exercised
across all four categories, the ruler canvas draws against its calibration, and the countdown
ticks.

## Conventions

Full rules are in the repo root `CLAUDE.md` and in
`.claude/skills/measurement-content/`. The short version:

- One `<h1>` per page, headings in order, answer before explanation
- Imperial first with the metric equivalent alongside — US audience
- Every dimension carries a source and a verification date, or it does not ship
- Maximum 6–8 internal links in body copy
- Pages that are planned but not built are **bolded**, never linked
