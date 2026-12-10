# MeasureTimes — complete project handoff

**Site:** measuretimes.com (registered 29 Nov 2026) · **Brand:** MeasureTimes
**Repo:** `zubairahmadseo-glitch/measurement-site` — branches `main` and `site-handoff`
**Status at handoff:** research complete · roadmap complete (69 pages) · 14-page launch site built and
verified · 0 articles published
**Document written:** 10 December 2026. Everything below was decided and verified between
29 November and 10 December 2026.

> **Read this file top to bottom before touching anything.** It is the single source of truth for
> the project. Where this file and anything else disagree, this file wins — it is newer than the
> workbook URLs and newer than `site/DEVELOPER-HANDOFF.md`.

---

## 0. How to use this document

| If you are | Read |
|---|---|
| Picking up the content work | §1, §2, §6, §7, §10, §11 |
| Picking up the build / dev work | §1, §8, §9, §12 |
| Writing the next article | §7 (cluster order), §10 (roadmap), §11 (the writing process) |

---

## 1. The owner's confirmed decisions

These are settled. Do not re-open them without the owner saying so.

| Decision | Detail |
|---|---|
| **Audience** | United States. Imperial first, metric equivalent always shown alongside |
| **Monetization** | AdSense / display ads **and** selling guest posts. Not affiliate |
| **What that means** | Raw pageview volume matters more than buying intent. The time-countdown cluster (23,900/mo) is a strong target despite low dwell time. The "will it fit" cluster matters less than first assumed. Selling guest posts needs visible authority, so `/how-we-measure/` and the editorial policy carry commercial weight |
| **Domain** | measuretimes.com. Brand name MeasureTimes |
| **Expectation** | 6–12 months before meaningful ranking. Brand-new domain, zero authority |
| **Who builds** | Claude writes the pages, content and tools. The owner has a developer available for anything that needs one — so interactive tools are in scope |
| **URL style** | **Flat.** Articles at the root, section hubs keep a folder. See §9 |
| **Palette** | Light — "graph paper + safety orange" (Option J). See §8 |
| **Language** | Site content in US English. The owner communicates in Roman Urdu; reply to the owner in Roman Urdu, write the site in English |

**Unrelated project warning:** this is not brightlyfuture.co.uk (the owner's digital-marketing tech
site, a separate repo). Do not mix them and do not apply the `brightlyfuture-content` skill here.

---

## 2. The strategy in one paragraph

Six competitor sites were audited. Four are guest-post marketplaces with a measurement veneer —
74% of their combined 1,540 pages are off-niche paid posts (local roofing, casino, rehab, dental).
None of the six has a single working tool. Their search visibility has collapsed 54–75% since
mid-2026. The plan is therefore **tool-first and source-first**: build real calculators and a
sourced specification database, answer first and explain second, and lead with US imperial units
with a metric toggle. That combination is what no competitor can copy quickly.

---

## 3. Competitor research — what was found

All figures come from each site's own `sitemap_index.xml` and from parsing ten contested
head-to-head pages, on 29 November 2026.

| Site | Sitemap URLs | Measurement pages | Filler | What it is |
|---|---|---|---|---|
| sizedimension.com | 132 | 99 | 9% | The only genuine competitor. Owns the time-countdown cluster (44 pages), all static text |
| measureszone.com | 48 | 30 | 30% | Cleanest link profile (links almost only to Wikipedia) but tiny — 10 ranking keywords |
| smartinches.com | 123 | 56 | 54% | Half measurement, half filler. Thinnest pages. The only site with a keyword export |
| feet2inches.com | 312 | 124 | 59% | Owns "can dimensions" but padded with casino and rehab posts. Has factual errors |
| magazineaura.com | 587 | 121 | 79% | General magazine: celebrity bios, casino reviews, IT services |
| measuralogic.com | 481 | 36 | 92% | Effectively a guest-post marketplace. Not a real competitor |

**They copy each other.** 62 measurement keywords appear on two or more sites with near-identical
slugs. `9-inches` exists on four of six. Some cannibalise themselves — magazineaura runs both
`/6-inches` and `/6-inches-long` for one intent.

**Visibility trend** (Ahrefs position-count history): feet2inches 682 → 173 keywords (−75%),
magazineaura 332 → 101 (−70%), measuralogic 282 → 130 (−54%). Their top-3 counts sit at highs
while totals collapse — the long tail is being cleared out.

**Backlink footprint** (established without a paid backlink index): all six sell guest posts.
feet2inches links out to medium.com 23×, scoop.it 11×, plurk 11×, flipboard 11× and reddit 11× in
a 12-post sample — a Web 2.0 link scheme, not editorial coverage. Outbound links reach casino
operators and Instagram follower shops, i.e. paying clients. **Their authority is rented and
decaying. Do not replicate it.** Earn links with the tools, printables and spec database.

### The real SERP winner

For countdown queries the actual winner is **inchcalculator.com**, on tools. None of the six rank
there. That is the model to beat, not the six.

---

## 4. The ten gaps that shape every page

1. **No tools at all.** 0 of 10 audited pages had a working calculator. sizedimension's "How Long
   Until 2:30 PM" is 3,830 words of static prose with no countdown on it.
2. **Facts contradict each other.** 8.4 oz Red Bull height: feet2inches says 4.75 in,
   magazineaura 5.3 in, sizedimension ~4.3 in. Retailer specs put it near 5.3 in, so feet2inches
   is plainly wrong. None cites a source.
3. **No FAQ or tool schema.** 9 of 10 pages ship only Article + Breadcrumb boilerplate — yet
   People Also Ask appears on 78 of 83 measured SERPs (94%).
4. **Zero sourcing.** No spec sheets, no standards bodies, no methodology. AI Overview appears on
   45 of 83 SERPs (54%) and rewards citable sources.
5. **Word bloat, buried answer.** 3,000–5,075 words for a two-number question.
6. **No metric equivalents at all.** Even for a US audience every figure should carry its metric
   equivalent — competitors give neither, which also costs them AI-answer citations.
7. **Generic stock imagery.** No object ever photographed beside a ruler or coin.
8. **Nothing downloadable.** No printables, no embeddable widgets, nothing link-worthy.
9. **No task-based intent.** Nobody answers "will it fit my cup holder / carry-on / letterbox".
10. **No AI-search readiness.** See inchcalculator above.

---

## 5. The eight angles — non-negotiable differentiators

1. **True 1:1 on-screen rendering** — calibrate with a bank card, then render real measurements at
   actual size on the viewer's own display. The signature asset.
2. **Sourced spec database** — every dimension carries its source and a visible "last verified"
   date. Hierarchy: manufacturer spec > standards body > retailer listing > our own caliper
   measurement with a photo.
3. **Tool first, prose second** — widget and one-line answer above the fold, always.
4. **Imperial-first with a metric toggle.** Metric equivalent on every figure; UK/EU variants only
   where a US reader would otherwise be misled.
5. **Real photos with a scale object** (coin or card in frame), shot in-house.
6. **Printable 1:1 PDFs** with a print-calibration check square.
7. **Will-it-fit decision tool**, built on the spec database.
8. **Embeddable widgets** — how links get earned instead of bought.

### One honesty rule, learned the hard way

An early homepage draft claimed "three tools no other measurement site has". **That was false** and
it was removed. Card-calibration rulers exist elsewhere (codeshack.io, onlinecompass.net,
101planners.com) and inchcalculator has countdowns. The true claim is narrower: *none of the six
audited competitors has a working tool.* Never widen a finding beyond the evidence — a visitor who
catches one false claim stops trusting every number on the site, and checkable numbers are the
entire product. All six competitor mentions were also removed from the live copy: a reader who sees
"every figure carries its source and date" works out for themselves that others don't.

---

## 6. Site architecture — 9 clusters

| Cluster | Hub | Owns | Never targets |
|---|---|---|---|
| C1 Length | `/length/` | "how long / how big is X [unit]" | conversions; object dimensions |
| C2 Convert | `/convert/` | "X to Y", converter, chart | "how big is X" visual queries |
| C3 Specs | `/specs/` | "[product] dimensions / height / circumference" | generic length values |
| C4 Home | `/home-sizes/` | bed, bedding, appliance, room sizes | packaged-product specs |
| C5 Time | `/time/` | "how long until", "what time was it" | duration unit conversion |
| C6 Weight | `/weight/` | "how heavy is X", "how much is X oz" | length and distance |
| C7 Area | `/area/` | acres, hectares, pitch sizes | linear length |
| C8 Fit | `/fit/` | "will it fit", size limits | raw dimensions without a decision |
| C9 Tools | `/tools/` | rulers, printables, methodology | keyword-led informational queries |

### What a hub page is for

A hub is the category's door. It targets the **category term only** — never a specific value — and
it does three things: carries the cluster's tool at the top, lists every article underneath it in a
sensible order, and explains the category once so the spokes don't have to. A hub goes live only
when it has real articles under it, and only then does it enter the navigation.

### Anti-cannibalisation rules — apply to every new page

1. **One URL per measurement value, ever.** `/6-inches/` is canonical and absorbs "6 inches long",
   "how big is 6 inches" and "things that are 6 inches" as H2 sections. Never create a second URL
   for a phrasing variant.
2. **Intent owns the page type.** Visual → C1. Conversion → C2. Object spec → C3. A C1 page may
   mention a Red Bull can as an example but must never target "red bull can dimensions".
3. **One primary keyword per page.** Secondaries must be sub-intents, not standalone heads.
4. **Hubs rank for the category, never a value.**
5. **Sequential neighbours only** — prev/next to immediate neighbours in C1 and C5.
6. **Cross-cluster links must earn their place.** Max 6–8 body links.
7. **Every C3 page cites `/how-we-measure/`. Every C1 page links to `/actual-size-ruler/`.**
   These two links are the whole differentiation.

---

## 7. How the work actually proceeds — the start plan

**This is the section the owner last agreed to, on the day of the launch build.** It is live and
unchanged.

### Cluster order, and why

| # | Cluster | Articles | Volume | Why in this position |
|---|---|---|---|---|
| **1** | **Time** | 7 | **23,900/mo** | Biggest cluster. All 7 run off the **one countdown engine that is already built** — fastest to ship. KD 0. smartinches **lost** these keywords, so the SERP slot is vacant |
| **2** | **Weight** | 4 | ~12,000/mo | Only 4 articles but `2-ounces` alone is ~8,500/mo. Small cluster, big return, finishes quickly |
| **3** | **Convert** | 8 | evergreen | Same converter engine as the homepage. Little to build, little to write |
| **4** | **Specs** | 16 | ~10,000/mo | The **authority builder**. Every figure sourced and dated — this is what raises the guest-post rate. Most labour |
| **5** | **Length** | 14 | ~15,000/mo | Most contested. Needs the ruler tool and **real photos**, so slowest |
| **6** | **Home sizes** | 3 | — | Small |
| **7** | **Fit** | 3 | — | **After Specs only** — fit pages pull numbers out of the spec database and cannot be written before it exists |
| **8** | **Area** | 2 | — | Smallest |

**Do not do Fit before Specs.** Cup holder, carry-on and letterbox pages need can and bottle
dimensions that only exist once C3 is written.

### The six steps repeated for every cluster

```
1. Create the category (only now — never in advance)
2. Publish the hub page
3. Write every article in that cluster
4. Add the hub to the navigation
5. Add that cluster's card to the homepage
6. Move to the next cluster
```

### Publishing batches, with AdSense timing

| Batch | What | Pages | Running total | When |
|---|---|---|---|---|
| 1 Launch | Homepage + 3 tools + convert hub + 9 trust/legal | 14 | 14 | **Built and verified** |
| 2 Time | 7 time pages + printable rulers PDF | 8 | 22 | Week 3–6 |
| 3 Weight + Convert | 4 weight + 8 converters | 12 | 34 | Week 6–10 — **apply for AdSense here** |
| 4 Specs | 16 spec pages | 16 | 50 | Week 10–18 |
| 5 Length | 14 length pages | 14 | 64 | Week 18–26 |
| 6 Home / Area / Fit | 8 | 8 | 72 | Week 26+ |
| 7 Revenue pages | `/write-for-us/`, `/advertise/` | 2 | 74 | Month 6+ |

**`/write-for-us/` and `/advertise/` exist in the generator but are deliberately not published.**
Asking for guest posts on day one signals a link farm, and there is nothing to sell yet. Publish
them once traffic exists — the rate will be higher and the page will not read as an empty promise.

### The very next task

**Write `/how-long-until-2-pm/`** — 5,850/mo, KD 0, and smartinches sits at position 10 with a
static page and no countdown on it. Then the rest of the Time cluster, then the `/time/` hub, then
Time enters the navigation.

### Guest posts, when they start

Quarantine them under **`/guides/`** so they never sit inside a measurement cluster, and make every
contributor link `rel="sponsored nofollow"`. The competitors' 54–75% visibility collapse is what
happens otherwise.

---

## 8. The design system

### Palette — "graph paper + safety orange" (Option J), light

Chosen after the owner rejected a dark palette and asked for more light options. Light pages need
the accent in several places or they read as flat, so the orange appears on the header rule, the
buttons, the card tops and the badges.

| Token | Value | Role |
|---|---|---|
| `--slate-900` | `#16181a` | Darkest structure, body ink |
| `--slate-800` | `#22292c` | |
| `--slate-700` | `#2f3a3f` | **Brand colour** |
| `--slate-600` | `#414f55` | |
| `--slate-500` | `#5d6c73` | |
| `--slate-100` / `--slate-50` | `#dde3e5` / `#eef2f3` | |
| `--orange-700` | `#a33c08` | |
| `--orange-600` | `#bf470a` | **Accent** — links, buttons |
| `--orange-500` | `#d44f0b` | |
| `--orange-400` | `#e8590c` | **Accent background**, the 3px header rule |
| `--orange-200` / `--orange-100` | `#f7c9a6` / `#fdece0` | Accent line / accent soft |
| `--bg` | `#f6f6f2` | Page background — never plain white |
| `--surface` | `#ffffff` | Cards, header |
| `--surface-2` | `#ebebe3` | Hero band, footer |
| `--surface-3` | `#deded2` | |
| `--line` / `--line-strong` | `#e0e0d6` / `#bdbdaf` | Borders |
| `--grid` | `#d2d2c2` | The squared-paper grid in the hero |
| `--ink` / `--ink-2` / `--ink-3` | `#16181a` / `#4d5055` / `#777c82` | Text levels |
| `--good` / `--good-soft` | `#1f6b43` / `#e3f2e9` | Verified badges |

**Structure, not just colour:** white sticky header with `border-bottom: 3px solid var(--accent-bg)`;
hero is a `--surface-2` band carrying a `repeating-linear-gradient` graph grid; footer is tinted,
not dark.

**Dark mode is fully built** as a reader preference, not the brand — every token is redefined under
both `@media (prefers-color-scheme: dark) :root:not([data-theme="light"])` and
`:root[data-theme="dark"]`, so the toggle wins either way. **Every colour is a token.** A literal
hex anywhere breaks dark mode.

### Type — three roles, Google Fonts

- **Bricolage Grotesque** — headings
- **IBM Plex Sans** — body
- **IBM Plex Mono** — every number, with `tabular-nums` so figures align in columns

### Other tokens

`--radius: 6px` · `--radius-lg: 10px` · `--maxw: 1180px` · `--shadow` two-layer.

### Components already built — reuse, don't invent

`.btn` (primary / ghost / onbrand / sm) · `.card` · `.chip` · `.tool-card` · `.cat-tabs` ·
`.field` · `.conv-out` · `.steps` · `.verified` · `.ad-slot` · `.pagehead` · `.crumbs` ·
`.dropdown` · `.tscroll` + `table` · `.prose` · `.callout` · `.cd-unit` · `.ruler-stage` ·
`.form-grid`

55 more pages are coming; consistency matters more than novelty.

### Navigation at launch

```
Tools ▾   Quick converter · Actual-size ruler · Countdown timer
About ▾   About us · How we measure · Editorial policy · Corrections · Contact
```

That is all. **No empty section in the nav**, no Advertise link, no Write-for-us button. Each
cluster hub joins the nav when its articles are live.

### Homepage structure

Hero (eyebrow, H1, one-line promise, CTA pair) → **Quick converter** → "See the measurement, don't
read about it" (three tool cards) → "Where every number comes from" (the sourcing method). Nothing
else. An earlier draft had 12 "Most looked up" chips and a 9-section grid; **all of those links
went nowhere, so they were deleted.** Desktop height dropped from 4,139px to 2,420px. The rule: a
link that does not resolve does not ship — where a planned page is not built, bold the anchor text
instead of linking it.

### Ad slots

`.ad-slot` stays in the CSS with its height reserved so AdSense cannot shift the layout, but the
placeholder boxes are **not rendered** — there is no AdSense account yet. The `AD` constant in
`tools/build_site.py` is commented out. Uncomment it and drop the unit inside once approved; do not
change the min-height.

---

## 9. URLs — flat, and settled

Decided deliberately. Changing it after launch means a 301 on every page, so it does not change.

- **Articles sit at the root:** `/6-inches/`, `/2mm/`, `/coke-can-dimensions/`,
  `/how-long-until-2-pm/`
- **Section hubs keep their folder:** `/length/`, `/weight/`, `/specs/`, `/time/`, `/home-sizes/`,
  `/area/`, `/fit/`, `/convert/`
- **Tools moved to the root** during the launch build: `/actual-size-ruler/`, `/countdown-timer/`,
  `/how-we-measure/` (they were `/tools/...` in the workbook)

### Why flat was fine

The owner asked whether the category must appear in the permalink. It does not — it is not a
ranking factor, and the competitors prove it: sizedimension `/red-bull-can-dimensions/`,
smartinches `/how-big-is-2mm/` (was position 1), measureszone `/6-inches/` — all flat, all ranked.
What actually tells Google which pages are one family is **internal linking, breadcrumbs +
BreadcrumbList schema, and the hub page itself** — and all three work identically with flat URLs.

### WordPress specifics

- Permalink structure: `/%postname%/` — nothing else. **Do not ship `/category/length/` or
  `/blog/6-inches/`.**
- **Create the 8 categories anyway** — length, weight, specs, time, home-sizes, area, fit, convert
  (plus `guides` later). They drive the hub listings and the breadcrumbs; they just never appear in
  a URL.
- Preferred implementation: **Custom Post Types** per section. The archive becomes `/length/`
  automatically and there is no Page-vs-category slug clash. Roughly 30 minutes of work and the
  structure never needs changing. The alternative — categories with the base removed — works but
  risks a clash with a Page of the same name.
- Hubs are Pages (or CPT archives). Articles are posts.

### Categories to create — 8

| # | Category | Hub URL | Articles planned |
|---|---|---|---|
| 1 | Time | `/time/` | 7 |
| 2 | Weight | `/weight/` | 4 |
| 3 | Convert | `/convert/` | 8 |
| 4 | Specs | `/specs/` | 16 |
| 5 | Length | `/length/` | 14 |
| 6 | Home sizes | `/home-sizes/` | 3 |
| 7 | Fit | `/fit/` | 3 |
| 8 | Area | `/area/` | 2 |

Later: **Guides** (`/guides/`) for how-tos and the quarantined guest posts.
**Create a category only when its cluster's work starts.** No empty categories.

---

## 10. The content roadmap — 69 pages

Source of truth for the full data: `roadmap/Measurement-Site-Roadmap.xlsx` — 8 sheets
(START HERE, FINDINGS, KEYWORD BANK, ROADMAP, TOPIC BRIEFS, PAA + QUESTIONS, LINKING MAP,
CLUSTER SUMMARY), 77 formulas, zero errors. It also holds the coverage/gap text, the autocomplete
questions, the visuals list, the schema per page and the full internal + cross-linking plan per
topic, which are too long to reproduce here.

**Important:** the workbook's URL column is the **old nested** scheme. The flat column below is the
final one. Phases 1–3 slugs are settled; for phases 4–6 the flat slug is confirmed per page when
that cluster starts (Step 1 of the writing skill).

### Verified-volume priorities (Ahrefs, US, KD mostly 0)

| Page | Volume/mo | KD | Competitor state |
|---|---|---|---|
| How Much Is 2 oz? (weight vs fluid oz) | ~8,500 informational | 0–3 | nobody disambiguates the two readings |
| How Long Until 2 PM? | 5,850 | 0 | static page at pos 10 |
| How Big Is 2mm? | 5,250 | 0 | pos 1 but no tool, no magnification |
| How Long Until 2:30 PM? | 4,950 | 0 | **lost** (was pos 11) |
| How Far Is 500 Feet? | 3,950 | 0 | pos 2, no pacing method |
| How Heavy Is 500 Grams? | 3,550 | 0–62 | partial |
| Coke Can Dimensions | 3,150 | 0 | **lost** (was pos 1) |
| 4cm to Inches | 2,000 | 0 | **lost** (was pos 6) |

**The 2 oz correction, and the lesson.** The raw "2 oz" family totals 17,850/mo, but a live SERP
check on the bare head term "2 oz" (5,300/mo) returns Target, Walmart, Uline and Berlin Packaging —
the dominant intent is *buying 2 oz containers*. An informational page will not win that term.
Realistic informational volume is about **8,500/mo**, concentrated in "how much is 2 oz" (5,700),
"how much is 2 ounces" (1,800) and "what does 2 oz look like". Still the best single opportunity,
because no competitor separates weight ounces from fluid ounces and roughly half their answers are
therefore wrong.
**Lesson for the whole roadmap: volume came from Ahrefs but intent was not verified per keyword.
Before committing to any page above ~1,000/mo, check the live SERP for commercial intent the way
the 2 oz term was checked.**

**39 of smartinches' 83 keywords (26,550 volume) were lost between crawls.** Those are the cheapest
wins — the slot is literally vacant.

### All 69 pages

#### Phase 1 — Foundation tools (BUILT) — 6 pages

| # | Cluster | Title (chars) | Final flat URL | Workbook URL | Type | Primary keyword | Secondary keywords |
|---|---|---|---|---|---|---|---|
| 1 | C9 Tools | Actual Size Ruler: See Real Inches on Screen (44) | `/actual-size-ruler/` | `/tools/actual-size-ruler/` | Tool | actual size ruler online | online ruler inches; real size ruler on screen; screen ruler cm; 1:1 ruler online; calibrate ruler screen |
| 2 | C9 Tools | How We Measure and Source Every Dimension (41) | `/how-we-measure/` | `/tools/how-we-measure/` | Reference | measurement methodology | how we verify dimensions; measurement source hierarchy; dimension accuracy policy |
| 3 | C5 Time | Countdown Timer: How Long Until Any Time (40) | `/countdown-timer/` | `/tools/countdown/` | Tool | countdown timer to any time | how long until calculator; time until countdown; live countdown clock; countdown from now |
| 4 | C2 Convert | Inches to cm Converter With Full Size Chart (43) | `/inches-to-cm/` | `/convert/inches-to-cm/` | Tool | inches to cm | inches to centimeters converter; inch cm chart; convert inches to cm formula; fractional inches to cm |
| 5 | C2 Convert | cm to Inches Converter and Quick Size Chart (43) | `/cm-to-inches/` | `/convert/cm-to-inches/` | Tool | cm to inches | centimeters to inches converter; cm inch chart; convert cm to inches; cm to feet and inches |
| 6 | C9 Tools | Printable Rulers: Inch, cm and mm (Free PDF) (44) | `/printable-rulers/` | `/tools/printable-rulers/` | Tool | printable ruler pdf | free printable ruler inches; printable cm ruler; print actual size ruler; printable mm scale; printable ruler 12 inch |

#### Phase 2 — Time countdown cluster — 8 pages

| # | Cluster | Title (chars) | Final flat URL | Workbook URL | Type | Primary keyword | Secondary keywords |
|---|---|---|---|---|---|---|---|
| 7 | C5 Time | How Long Until? Live Countdown to Any Time (42) | `/time/` | `/time/` | Hub | how long until | time until calculator; countdown to time; how much longer until |
| 8 | C5 Time | How Long Until 2 PM? Live Countdown Timer (41) | `/how-long-until-2-pm/` | `/time/until/2-pm/` | Tool | how long until 2pm | how long until 2; how long till 2; how long until 2pm today; how long until 2:00pm; how much time until 2pm today; how long until 2 pm from now; how long until 2pm est; how long until 2pm countdown |
| 9 | C5 Time | How Long Until 2:30 PM? Live Countdown (38) | `/how-long-until-2-30-pm/` | `/time/until/2-30-pm/` | Tool | how long until 230 | time till 2:30; how many hours till 2:30; how many seconds until 2:30 pm today; time until 2:30pm; how many hours until 2:30pm today; how many hours until 230 pm today |
| 10 | C5 Time | How Long Until 3 PM? Countdown and Timer (40) | `/how-long-until-3-pm/` | `/time/until/3-pm/` | Tool | how long till 3:00 | how long till 3:00pm; countdown to 3pm; how much longer until 3pm today; how much longer till 3pm; how many more hours until 3:00 pm today; how long till 310 |
| 11 | C5 Time | Minutes Until Any Time: Live Calculator (39) | `/minutes-until/` | `/time/minutes-until/` | Tool | how many minutes until 2:15 pm today | how many minutes until 2 pm today; how many minutes until 3:20 pm today; how many more minutes until 2:50; minutes remaining calculator |
| 12 | C5 Time | What Time Was It 9 Hours Ago? Calculator (40) | `/time-ago-calculator/` | `/time/time-ago/` | Tool | what time was it 9 hours ago | time ago calculator; what time was it x hours ago; subtract hours from time; what time was it 5 hours ago |
| 68 | C5 Time | How Long Until 2:05 PM? Live Countdown (38) | `/how-long-until-2-05-pm/` | `/time/until/2-05-pm/` | Tool | how long until 205 | time until 2:05 pm; how long until 2 05; countdown to 2:05 |
| 69 | C5 Time | How Much Time Until 2:25? Live Countdown (40) | `/how-long-until-2-25-pm/` | `/time/until/2-25-pm/` | Tool | how much time until 2:25 | time until 2:25 pm; how long until 2 25; how many minutes until 2:25 |

#### Phase 3 — Weight + kitchen converters — 8 pages

| # | Cluster | Title (chars) | Final flat URL | Workbook URL | Type | Primary keyword | Secondary keywords |
|---|---|---|---|---|---|---|---|
| 13 | C6 Weight | How Much Is 2 oz? Weight vs Fluid Ounces (40) | `/2-ounces/` | `/weight/2-ounces/` | Reference | how much is 2 oz | 2 oz; 2 ounces; how much is 2 ounces; what does 2 oz look like; how big is 2 ounces; two ounces; what is 2 oz; visual 2 ounces; how much is two ounces; what does 2 ounces look like |
| 14 | C6 Weight | Weight Reference: How Heavy Is Anything (39) | `/weight/` | `/weight/` | Hub | weight comparison guide | how heavy is chart; weight reference objects; grams to objects |
| 15 | C6 Weight | How Heavy Is 500 Grams? Object Examples (39) | `/500-grams/` | `/weight/500-grams/` | Reference | 500 grams | 500g; 500 g; how many pounds is 500 g; 500grams to oz; what weighs 500 grams |
| 16 | C6 Weight | What Weighs 1 Gram? Everyday Examples (37) | `/1-gram/` | `/weight/1-gram/` | Reference | what weighs a gram | 1 gram; what weighs 1 gram; how heavy is a gram; gram examples |
| 17 | C6 Weight | What Weighs 10 Grams? Object Examples (37) | `/10-grams/` | `/weight/10-grams/` | Reference | what weighs 10 grams | 10 grams; how heavy is 10 grams; 10 gram examples; what is 10 grams |
| 18 | C2 Convert | oz to Cups Converter for Dry and Liquid (39) | `/oz-to-cups/` | `/convert/oz-to-cups/` | Tool | 2 oz in cups | oz to cups; how many cups is 2 oz; fluid oz to cups; dry oz to cups |
| 19 | C2 Convert | ml to oz Converter for Cooking and Drinks (41) | `/ml-to-oz/` | `/convert/ml-to-oz/` | Tool | ml to oz | milliliters to ounces converter; ml to fl oz chart; 250ml in oz; 500ml in oz |
| 20 | C2 Convert | Grams to Ounces Converter and Kitchen Chart (43) | `/grams-to-ounces/` | `/convert/grams-to-ounces/` | Tool | grams to ounces | g to oz converter; grams to oz chart; 500 grams to ounces; grams to pounds |

#### Phase 4 — Length + remaining converters — 19 pages

| # | Cluster | Title (chars) | Final flat URL | Workbook URL | Type | Primary keyword | Secondary keywords |
|---|---|---|---|---|---|---|---|
| 21 | C1 Length | How Big Is 2mm? Size Guide With Comparisons (43) | `/2mm/` | `/length/2mm/` | Reference | 2mm | 2mm size; how long is 2mm; how much is 2mm; how big is 2mm in inches; 2 mm size; how big is 2mm compared to a dime |
| 22 | C1 Length | 4cm to Inches: Size Guide and Comparisons (41) | `/4cm/` | `/length/4cm/` | Reference | 4cm | 4 cm; 4cm to inches; how big is 4cm; 4cm in inches; what is 4cm |
| 23 | C1 Length | How Long Is 2cm? Small Size Comparisons (39) | `/2cm/` | `/length/2cm/` | Reference | how long is 2cm | 2 cm; 2cm in inches; how big is 2cm; what is 2cm |
| 24 | C1 Length | Visual Length Guide: Inches, Feet, Meters (41) | `/length/` | `/length/` | Hub | visual length guide | length comparison chart; how long is guide; object size reference |
| 25 | C1 Length | What Is 5 Inches? Size With Real Objects (40) | `/5-inches/` | `/length/5-inches/` | Reference | what is 5 inches | 5 inches; how big is 5 in; what does 5 inches look like; 5 inches long; things that are 5 inches |
| 26 | C1 Length | What Is 7 Inches? Objects That Match (36) | `/7-inches/` | `/length/7-inches/` | Reference | what is 7 inches | 7 inches; how much is 7 inches; 7 inches long; things that are 7 inches; how big is 7 inches |
| 27 | C1 Length | How Long Is 6 Inches? 14 Everyday Objects (41) | `/6-inches/` | `/length/6-inches/` | Reference | how long is 6 inches | 6 inches; 6 inches long; things that are 6 inches; how big is 6 inches; what does 6 inches look like |
| 28 | C1 Length | How Long Is 9 Inches? Objects That Match (40) | `/9-inches/` | `/length/9-inches/` | Reference | what does 9 inches look like | 9 inches; 9 inches long; things that are 9 inches; how big is 9 inches; 9 inches in cm |
| 29 | C1 Length | How Big Is 10 Inches? Size Comparisons (38) | `/10-inches/` | `/length/10-inches/` | Reference | how big is 10 inches | 10 inches; 10 inches long; things that are 10 inches; 10 inches in cm |
| 30 | C1 Length | How Long Is 12 Inches? A Foot in Real Life (42) | `/12-inches/` | `/length/12-inches/` | Reference | how big is 12 inches | 12 inches; 1 foot in cm; things that are 12 inches; 12 inch ruler length |
| 31 | C1 Length | How Big Is 42 Inches? TV and Size Guide (39) | `/42-inches/` | `/length/42-inches/` | Reference | how big is 42 inches | 42 inches; 42 inch tv dimensions; 42 inches in cm; 42 inch tv width |
| 32 | C1 Length | How Big Is 55 Inches? TV Size in Real Life (42) | `/55-inches/` | `/length/55-inches/` | Reference | how big is 55 inches | 55 inches; 55 inch tv dimensions; 55 inches in cm; 55 inch tv width and height |
| 33 | C1 Length | How Far Is 500 Feet? Real Comparisons (37) | `/500-feet/` | `/length/500-feet/` | Reference | how far is 500 feet | how far is 500 ft; how long is 500 feet; how big is 500 feet; how much is 500 feet; how far is 500ft; how long is 500 ft; how tall is 500 feet; how much is 500 ft |
| 34 | C1 Length | How Far Is 100 Feet? Visual Comparisons (39) | `/100-feet/` | `/length/100-feet/` | Reference | 100 feet visualized | how far is 100 feet visually; 100 feet example; what does 100 ft look like; how long is 100 feet; things that are 100 feet |
| 35 | C1 Length | How Long Is 500 Meters? Distance Guide (38) | `/500-meters/` | `/length/500-meters/` | Reference | how long is 500 meters | 500 meters; how many miles is 500 meters; how far is 500m; 500 metres in feet |
| 36 | C2 Convert | mm to Inches Converter and Drill Chart (38) | `/mm-to-inches/` | `/convert/mm-to-inches/` | Tool | mm to inches | millimeters to inches converter; mm inch chart; mm to fraction inches; drill size conversion |
| 37 | C2 Convert | Feet to cm Converter and Height Chart (37) | `/feet-to-cm/` | `/convert/feet-to-cm/` | Tool | feet to cm | feet and inches to cm; height conversion chart; ft to cm converter |
| 38 | C2 Convert | Meters to Feet Converter and Size Chart (39) | `/meters-to-feet/` | `/convert/meters-to-feet/` | Tool | meters to feet | m to ft converter; metres to feet chart; convert meters to feet and inches |
| 39 | C2 Convert | Unit Converters: Length, Weight and Volume (42) | `/convert/` | `/convert/` | Hub | unit converter | length converter; measurement conversion tools; metric imperial converter |

#### Phase 5 — Specs database — 17 pages

| # | Cluster | Title (chars) | Final flat URL | Workbook URL | Type | Primary keyword | Secondary keywords |
|---|---|---|---|---|---|---|---|
| 40 | C3 Specs | Can Size Comparison Tool and Spec Database (42) | `/specs/` | `/specs/` | Hub | can size comparison chart | drink can dimensions chart; packaging size database; can diameter comparison |
| 41 | C3 Specs | Coke Can Dimensions: Height and Diameter (40) | `/coke-can-dimensions/` | `/specs/coke-can/` | Spec | coke can size | how tall is a coke can; coke can circumference; coke can diameter; circumference of a soda can; soda can circumference; diameter of soda can; what is the circumference of a coke can; circumference of coke can; coke can dimensions 250ml |
| 42 | C3 Specs | Red Bull Can Dimensions: Every Size, Sourced (44) | `/red-bull-can-dimensions/` | `/specs/red-bull-can/` | Spec | red bull can dimensions | red bull can height; red bull can diameter; red bull 250ml can size; red bull 12 oz can dimensions |
| 43 | C3 Specs | Pringles Can Dimensions and Capacity (36) | `/pringles-can-dimensions/` | `/specs/pringles-can/` | Spec | how long is a pringles can | pringles can dimensions; pringles can height; pringles tube diameter; pringles can size grams |
| 44 | C3 Specs | Pokemon Card Dimensions and Sleeve Sizes (40) | `/pokemon-card-dimensions/` | `/specs/pokemon-card/` | Spec | pokemon card dimensions | pokemon card size mm; standard tcg card size; pokemon card sleeve size; jumbo pokemon card dimensions |
| 45 | C3 Specs | Dollar Bill Dimensions: Official US Specs (41) | `/dollar-bill-dimensions/` | `/specs/dollar-bill/` | Spec | dollar bill dimensions | us dollar bill size; dollar bill length inches; banknote dimensions mm; dollar bill thickness |
| 46 | C3 Specs | Monster Can Dimensions: All Sizes Compared (42) | `/monster-can-dimensions/` | `/specs/monster-can/` | Spec | monster can dimensions | monster energy can height; monster 16 oz can size; monster can diameter |
| 47 | C3 Specs | Aluminium Can Dimensions: Standard Sizes (40) | `/aluminium-can-dimensions/` | `/specs/aluminium-can/` | Spec | aluminum can dimensions | standard can size chart; can body diameter standard; 355ml can dimensions; can lid 202 size |
| 48 | C3 Specs | Beer Can Dimensions and Label Sizes (35) | `/beer-can-dimensions/` | `/specs/beer-can/` | Spec | beer can dimensions | beer can label dimensions; 12 oz beer can size; 440ml can dimensions; crowler dimensions |
| 49 | C3 Specs | Water Bottle Dimensions by Size and Brand (41) | `/water-bottle-dimensions/` | `/specs/water-bottle/` | Spec | water bottle dimensions | 500ml bottle dimensions; 16.9 oz water bottle size; 1 litre bottle height; water bottle diameter |
| 50 | C3 Specs | Jerry Can Dimensions: 5, 10 and 20 Litre (40) | `/jerry-can-dimensions/` | `/specs/jerry-can/` | Spec | jerry can dimensions | 20l jerry can size; 5 gallon jerry can dimensions; nato jerry can specs |
| 51 | C3 Specs | Zyn Can Dimensions: Size and Pocket Fit (39) | `/zyn-can-dimensions/` | `/specs/zyn-can/` | Spec | zyn can dimensions | zyn can size mm; zyn tin diameter; zyn can height |
| 52 | C3 Specs | Celsius Can Dimensions and Size Options (39) | `/celsius-can-dimensions/` | `/specs/celsius-can/` | Spec | celsius can dimensions | celsius drink can height; celsius 12 oz can size; celsius can diameter |
| 53 | C3 Specs | Arizona Tea Can Dimensions and Sizes (36) | `/arizona-tea-can-dimensions/` | `/specs/arizona-tea-can/` | Spec | arizona tea can dimensions | arizona can height; arizona 23 oz can size; arizona tall boy dimensions |
| 54 | C3 Specs | White Claw Can Dimensions and Pack Sizes (40) | `/white-claw-can-dimensions/` | `/specs/white-claw-can/` | Spec | white claw can dimensions | white claw can height; white claw slim can size; white claw 12 pack dimensions |
| 55 | C3 Specs | Ammo Can Dimensions: 30 Cal to 50 Cal (37) | `/ammo-can-dimensions/` | `/specs/ammo-can/` | Spec | ammo can dimensions | 50 cal ammo can size; 30 cal ammo can dimensions; ammo can internal dimensions |
| 56 | C3 Specs | Paper Sizes: A4, Letter and Every ISO Size (42) | `/paper-sizes/` | `/specs/paper-sizes/` | Spec | a4 paper size | a4 size in inches; letter vs a4 size; iso 216 paper sizes; a series paper chart |

#### Phase 6 — Home, fit, area — 11 pages

| # | Cluster | Title (chars) | Final flat URL | Workbook URL | Type | Primary keyword | Secondary keywords |
|---|---|---|---|---|---|---|---|
| 57 | C4 Home | Bed and Bedding Size Chart: Every Size (38) | `/home-sizes/` | `/home-sizes/` | Hub | bed size chart | mattress dimensions chart; bedding size guide; uk vs us bed sizes |
| 58 | C4 Home | Queen Bed Dimensions and Room Size Needed (41) | `/queen-bed/` | `/home-sizes/queen-bed/` | Spec | queen bed dimensions | queen mattress size; queen bed in cm; room size for queen bed; queen vs full |
| 59 | C4 Home | King Bed Dimensions vs Queen and Cal King (41) | `/king-bed/` | `/home-sizes/king-bed/` | Spec | king bed dimensions | king mattress size; king bed in cm; cal king vs king; uk king size bed |
| 60 | C4 Home | Kitchen Bin Dimensions by Litre Capacity (40) | `/kitchen-bin/` | `/home-sizes/kitchen-bin/` | Spec | kitchen trash can dimensions | kitchen bin sizes litres; 13 gallon trash can dimensions; under sink bin size; bin liner size chart |
| 61 | C8 Fit | Will It Fit? Check Any Size Before You Buy (42) | `/fit/` | `/fit/` | Hub | will it fit size checker | size fit calculator; does it fit tool; clearance calculator |
| 62 | C8 Fit | Will It Fit a Car Cup Holder? Size Guide (40) | `/cup-holder/` | `/fit/cup-holder/` | Reference | car cup holder size | cup holder diameter; will a monster fit in a cup holder; cup holder dimensions by car |
| 63 | C8 Fit | Carry-On Size Limits by Airline (2026) (38) | `/carry-on/` | `/fit/carry-on/` | Reference | carry on size | cabin bag dimensions by airline; hand luggage size chart; carry on dimensions inches cm |
| 64 | C8 Fit | What Fits Through a Letterbox? UK Size Guide (44) | `/letterbox/` | `/fit/letterbox/` | Reference | letterbox size uk | royal mail large letter dimensions; letterbox slot dimensions; what fits through a letter slot |
| 65 | C7 Area | Land Size Guide: Acres, Hectares, Sq Ft (39) | `/area/` | `/area/` | Hub | land size comparison | acre size comparison; hectare vs acre; land area converter |
| 66 | C7 Area | How Big Is 100 Acres? Real Comparisons (38) | `/100-acres/` | `/area/100-acres/` | Reference | how big is 100 acres | 100 acres in square feet; 100 acres visualized; 100 acres in hectares |
| 67 | C7 Area | Football Field Size in Feet, Yards and Metres (45) | `/football-field/` | `/area/football-field/` | Reference | football field dimensions | football field size in acres; football pitch dimensions; how long is a football field |

---

## 11. How a page gets written — the locked skill

Every content task goes through **`.claude/skills/measurement-content/`**, locked at **v1.0,
29 November 2026**, 1,053 lines across five files. Do not write a page without it.

```
.claude/skills/measurement-content/
  SKILL.md                          406 lines — the nine steps
  references/keyword-research.md     148 lines — short / mid / long tail method
  references/competitor-research.md  177 lines — the 8-competitor protocol
  references/voice-and-tone.md       178 lines — writing rules and banned patterns
  references/audit-checklist.md      144 lines — what must pass before delivery
```

### The nine steps

| Step | What it does |
|---|---|
| **0** | Load the brief from the roadmap workbook |
| **1** | Confirm the URL and run the cannibalisation check — includes the cluster-vs-standalone test and a written **DO NOT COVER** list |
| **2** | Keyword research across short, mid and long tail |
| **3** | User intent + **live SERP verification** (the 2 oz lesson is built in here) |
| **4** | Competitor research — **minimum 8 competitors, no exceptions**: entity map, source audit, gap analysis, words-before-the-answer count |
| **5** | Build the structure from the data — from intent **and** from the competitors' structures, against a page-type matrix |
| **6** | Write |
| **7** | Cut pass |
| **8** | Internal linking and duplicate check |
| **9** | Self-audit and delivery — 8 deliverables including a missed-instructions check |

### Page template rules

- **Quick Answer box only.** No "Key Takeaways" block — the owner removed it deliberately.
- Quick Answer has a **dual limit: 60 words AND 320 characters**, whichever bites first.
- Answer first: the number, then the explanation. Never bury the answer.
- Passive voice under 10%.
- Full banned-phrase list in `voice-and-tone.md` — follow it.
- FAQPage schema is near-universal because PAA appears on 94% of these SERPs. Per-page schema is
  specified in the workbook's TOPIC BRIEFS sheet.
- Every factual dimension needs a source and a verification date, **or it does not ship**.
- Every page title **under 60 characters** — the ROADMAP sheet checks this with a live `LEN()`
  formula; keep it green.

---

## 12. What is built, and what is still missing

### The 14 launch pages — built, verified, published-ready

| URL | What |
|---|---|
| `/` | Homepage |
| `/tools/` | Tools hub |
| `/actual-size-ruler/` | Ruler tool (JS) |
| `/countdown-timer/` | Countdown tool (JS) |
| `/convert/` | Converter (JS) |
| `/how-we-measure/` | Methodology, 1,215 words — every spec page will cite it |
| `/about/` | E-E-A-T + AdSense requirement |
| `/contact/` | **AdSense will not approve without it** |
| `/editorial-policy/` | Accuracy, independence, disclosure, AI use, corrections |
| `/corrections/` | Proof the sourcing promise is real |
| `/privacy-policy/` | Legally required for AdSense |
| `/cookie-policy/` | Consent categories |
| `/terms/` | Liability — "check before you cut" |
| `/disclaimer/` | Medical / safety contexts |

**Verified on the built site:** 14 pages crawled, **0 broken links, 0 dead placeholder links,
0 console errors**, no horizontal overflow at 390px, exactly one `<h1>` per page, valid JSON-LD on
every page (homepage carries WebSite + SearchAction, Organization, WebPage and an ItemList).

### The three tools — the site's entire competitive advantage

| Tool | Where | How it works |
|---|---|---|
| **Converter** | `#converter` on `/` and `/convert/` | Length, weight, volume, temperature. Imperial listed first. Gives the **nearest 64th of an inch** beside the decimal, because that is the marking on a real rule. US and UK fluid ounces kept separate (4% apart). Verified: 12 in → 30.48 cm · 2 oz → 56.699 g · 212 °F → 100 °C · 10 cm → 3 15/16″ |
| **Actual-size ruler** | `#ruler-canvas` on `/actual-size-ruler/` | The viewer drags a slider until an on-screen block matches a real bank card — **85.60 mm, ISO/IEC 7810 ID-1** — which yields the screen's true pixels-per-inch. A canvas then draws a ruler at genuine 1:1, up to 24 in, accurate to about half a millimetre. Calibration is stored in `localStorage` only, never leaves the browser, every read wrapped in try/catch |
| **Countdown** | `#countdown` on `/countdown-timer/` | Ticks every second, detects the local time zone with a manual override, rolls over to tomorrow once the target time has passed. **This one engine will drive all 7 time pages** |

All three are progressive enhancement: every link and all copy is in the HTML. If the JS fails,
only interactivity is lost.

### Files in the repo

```
CLAUDE.md                               project memory — read before anything else
roadmap/Measurement-Site-Roadmap.xlsx   8 sheets, the working plan
.claude/skills/measurement-content/     the locked writing skill
tools/build_site.py                     ONE generator for all pages — edit PAGES here
site/                                   the deployable static site (14 pages)
  assets/css/main.css                   the whole design system, ~600 lines, no framework
  assets/js/site.js                     converter, ruler, countdown, nav, theme — vanilla, no deps
  robots.txt                            AI crawlers deliberately allowed
  llms.txt                              structured site summary for LLM crawlers
  sitemap.xml
  DEVELOPER-HANDOFF.md                  (partly stale: says 23 pages and the old teal palette)
preview/                                same pages with flat filenames, clickable as an artifact
research/data/
  competitor-urls/*.urls.txt            1,683 URLs from each site's own sitemap
  competitor-slug-inventory.json        normalised to slugs for overlap analysis
  ahrefs-smartinches-keywords.json      83 keywords parsed (volume, KD, position, SERP features)
  ahrefs-smartinches-keywords-RAW.csv   the original upload (mangled encoding — see below)
  ahrefs-history/*.csv                  position-count history for 4 sites (no keyword names)
  autocomplete-questions.json           2,093 Google autocomplete suggestions across 65 seeds
  autocomplete-seeds.json
research/scripts/
  harvest-autocomplete.py               re-run the question harvest
  roadmap-topics.py                     the 69 topics as structured data — EDIT THIS, not the xlsx
  build-roadmap.py                      regenerates the workbook from the topics file
```

**Regenerating the workbook:** edit `research/scripts/roadmap-topics.py`, then from
`research/scripts/` run `python3 build-roadmap.py`. It needs `ahrefs-smartinches-keywords.json`
(as `smartinches.json`) and `autocomplete-questions.json` (as `atp.json`) alongside it, plus
`openpyxl`. Always recalculate afterwards so the formulas carry values, and confirm zero errors.

**Rebuilding the site:** `python3 tools/build_site.py` writes both `site/<path>/index.html`
(pretty URLs) and `preview/<flat>.html`. No npm, no bundler. Serve locally with
`cd site && python3 -m http.server 8080`.

**Data note — the mangled Ahrefs CSV.** UTF-16LE content with interleaved NUL bytes behind a UTF-8
replacement-character prefix. `iconv` misreads it. Parse it like this:

```python
d = open(path, 'rb').read().replace(b'\x00', b'')
text = d.decode('utf-8', errors='ignore').lstrip('"�')
```

### Eight dev tasks still open

| # | Task | Note |
|---|---|---|
| 1 | **Ad units** | `.ad-slot` reserves its height already. Drop the unit in; do not change min-height |
| 2 | **Contact email** | The contact page carries an orange "Build note — replace before launch" box. AdSense needs a real address |
| 3 | **Forms** | Contact and correction forms are marked `data-demo` and do nothing on submit |
| 4 | **Author name** | The about page and the author slot are **intentionally empty**. The owner has not supplied a name. Do not fill them with invented credentials |
| 5 | **Cookie banner** | The policy describes the consent categories; the banner is not built |
| 6 | **Favicon / OG image** | Not created |
| 7 | **Analytics + Search Console** | Nothing installed. Search Console on day one |
| 8 | **Legal review** | The four legal pages are plain-English drafts, not advice |

### Hard requirements — do not regress these

- One `<h1>` per page, headings in sequence, no skipped levels
- No horizontal scroll at 390px
- Valid JSON-LD on every page
- Zero console errors
- Keyboard accessible — skip link, visible focus rings, `aria-expanded` on dropdowns, a label tied
  to every input
- `prefers-reduced-motion` respected
- No layout shift — ad slots and the ruler canvas have reserved dimensions
- **Internal links only to pages that exist.** Where a planned page is not built, bold the anchor
  text instead of linking it

Quick checks after a build:

```bash
for f in $(find . -name index.html); do printf "%s %s\n" "$(grep -c '<h1' $f)" "$f"; done
```

```bash
grep -rho 'href="/[^"]*"' --include=index.html . | sed 's|href="||;s|"||' \
  | grep -v '^/assets/' | sort -u \
  | while read u; do [ -f ".${u}index.html" ] || echo "NOT BUILT: $u"; done
```

### Known data gaps — fill these when the data arrives

- **sizedimension.com keyword export is missing.** It is the strongest genuine competitor (9%
  filler, owns the 44-page time cluster) and no Ahrefs file was supplied. **Biggest remaining
  hole.**
- **Only 22 of 69 pages have verified volume.** The other 47 show `n/a` on the ROADMAP sheet and
  are prioritised on competitor coverage and autocomplete demand instead. Re-sort the phases once
  full keyword exports exist for the other five sites.
- **No backlink data.** Referring domains, DR, anchor text and link velocity need a paid backlink
  index. What exists is outbound-footprint evidence only.
- **Four of the five supplied Ahrefs files are position-count history only** — no keyword names, so
  they establish the decline trend but not which keywords moved.

---

## 13. Repo and delivery notes

- Repo `zubairahmadseo-glitch/measurement-site`. Branch `main` holds everything; branch
  `site-handoff` is an orphan branch holding only the contents of `site/`, so the developer can
  download it directly:
  `https://github.com/zubairahmadseo-glitch/measurement-site/archive/refs/heads/site-handoff.zip`
- **The repo is public.** The strategy, the competitor audit and the roadmap are therefore visible
  to anyone, competitors included. Making it private is worth considering.
- A single-file preview (`MeasureTimes-complete-site.html`, ~173 KB) exists for viewing all 14
  pages with no server: CSS and JS are inlined and a bottom switcher bar swaps pages. **It is a
  preview only** — building from it would duplicate the CSS 14 times. Build from the zip or the
  `site-handoff` branch, where the design lives in one `main.css` and one `site.js`.

---

## 14. Conventions — the short list

- Title under 60 characters, always
- Answer first: the number, then the explanation
- Every dimension needs a source and a verification date, or it does not ship
- Imperial first (US audience), metric equivalent always shown alongside
- One URL per measurement value, forever
- Every C1 page links to `/actual-size-ruler/`; every C3 page cites `/how-we-measure/`
- Max 6–8 body links; cross-cluster links must earn their place
- Never claim more than the evidence supports — say "the six sites audited", never "no site"
- A link that does not resolve does not ship

---

*End of handoff. The next action is §7: write `/how-long-until-2-pm/`.*
