# Project context

A new measurement / unit-conversion reference site. Not yet built — no domain, no pages
live. Everything here is the research and plan that the build follows.

## Decisions the owner has confirmed (29 Nov 2026)

These override anything in the research that contradicts them.

- **Audience: United States.** Imperial-first, metric secondary. All Ahrefs volume we hold is
  US, so this is also the only audience our data supports.
- **Monetization: AdSense/display ads + selling guest posts.** Not affiliate. This changes
  priority: raw pageview volume matters more than buying intent, so the time-countdown
  cluster (23,900/mo) is a *strong* target despite its low dwell time, and the fit-check
  cluster matters less than first assumed. Selling guest posts needs visible authority, so
  the methodology page and a real editorial policy carry commercial weight.
- **Domain: measuretimes.com**, registered 29 Nov 2026. Brand name **MeasureTimes**. Expect
  6–12 months before meaningful ranking.
  Build the tools and link magnets first — they are what earn the links a new domain lacks.
- **Build resource: Claude writes the pages, content and tools. The owner has a developer
  available** for anything that needs one. So interactive tools are in scope.

This file is the handoff. Read it before doing anything else in this repo, then open
`roadmap/Measurement-Site-Roadmap.xlsx`.

**This project is unrelated to brightlyfuture.co.uk** (that is the owner's digital-marketing
tech site, a separate repo). Do not mix the two, and do not apply the `brightlyfuture-content`
skill here.

---

## The strategy in one paragraph

Six competitor sites were audited. Four of them are guest-post marketplaces with a
measurement veneer — 74% of their combined 1,540 pages are off-niche paid posts (local
roofing, casino, rehab, dental). None of the six has a single working tool. Their search
visibility has collapsed 54–75% since mid-2026. The plan is therefore **tool-first and
source-first**: build real calculators and a sourced specification database, answer first and
explain second, and lead with US imperial units with a metric toggle. That combination is
what no competitor can copy quickly.

## Competitors

| Site | Sitemap URLs | Measurement pages | Filler | What it is |
|---|---|---|---|---|
| sizedimension.com | 132 | 99 | 9% | The only genuine competitor. Owns the time-countdown cluster (44 pages), all static text |
| measureszone.com | 48 | 30 | 30% | Cleanest link profile (links almost only to Wikipedia) but tiny — 10 ranking keywords |
| smartinches.com | 123 | 56 | 54% | Half measurement, half filler. Thinnest pages. The only site with a keyword export |
| feet2inches.com | 312 | 124 | 59% | Owns "can dimensions" but padded with casino and rehab posts. Has factual errors |
| magazineaura.com | 587 | 121 | 79% | General magazine: celebrity bios, casino reviews, IT services |
| measuralogic.com | 481 | 36 | 92% | Effectively a guest-post marketplace. Not a real competitor |

They copy each other: 62 measurement keywords appear on two or more sites with near-identical
slugs. `9-inches` exists on five of six. Some cannibalise themselves — magazineaura runs both
`/6-inches` and `/6-inches-long` for one intent.

**Visibility trend (from the supplied Ahrefs history):** feet2inches 682 → 173 keywords
(−75%), magazineaura 332 → 101 (−70%), measuralogic 282 → 130 (−54%). Their top-3 counts are
at highs while totals collapse — the long tail is being cleared out.

## The ten gaps that shape every page

1. **No tools at all.** 0 of 10 audited pages had a working calculator. sizedimension's "How
   Long Until 2:30 PM" is 3,830 words of static prose with no countdown on it.
2. **Facts contradict each other.** 8.4 oz Red Bull height: feet2inches says 4.75 in,
   magazineaura 5.3 in, sizedimension ~4.3 in. Retailer specs put it near 5.3 in, so
   feet2inches is plainly wrong. None cites a source.
3. **No FAQ or tool schema.** 9 of 10 pages ship only Article + Breadcrumb boilerplate — yet
   People Also Ask appears on 78 of 83 measured SERPs (94%).
4. **Zero sourcing.** No spec sheets, no standards bodies, no methodology. AI Overview appears
   on 45 of 83 SERPs (54%) and rewards citable sources.
5. **Word bloat, buried answer.** 3,000–5,075 words for a two-number question.
6. **No metric equivalents at all.** Even for a US audience, every figure should carry its
   metric equivalent — competitors give neither, which also costs them AI-answer citations.
7. **Generic stock imagery.** No object ever photographed beside a ruler or coin.
8. **Nothing downloadable.** No printables, no embeddable widgets, nothing link-worthy.
9. **No task-based intent.** Nobody answers "will it fit my cup holder / carry-on / letterbox".
10. **No AI-search readiness.** The actual SERP winner for countdown queries is
    inchcalculator.com, on tools. None of the six rank there.

## The eight angles (non-negotiable differentiators)

1. **True 1:1 on-screen rendering** — calibrate with a bank card, then render real
   measurements at actual size on the viewer's own display. The signature asset.
2. **Sourced spec database** — every dimension carries its source and a visible
   "last verified" date. Source hierarchy: manufacturer spec > standards body > retailer
   listing > our own caliper measurement with a photo.
3. **Tool first, prose second** — widget and one-line answer above the fold, always.
4. **Imperial-first with a metric toggle** (US audience). Cover metric equivalents on every
   figure, and UK/EU variants only where a US reader would otherwise be misled.
5. **Real photos with a scale object** (coin or card in frame), shot in-house.
6. **Printable 1:1 PDFs** with a print-calibration check square.
7. **Will-it-fit decision tool**, built on the spec database.
8. **Embeddable widgets** — how links get earned instead of bought.

## Site architecture — 9 clusters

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

### Anti-cannibalisation rules — apply these to every new page

1. **One URL per measurement value, ever.** `/length/6-inches/` is canonical and absorbs
   "6 inches long", "how big is 6 inches" and "things that are 6 inches" as H2 sections.
   Never create a second URL for a phrasing variant.
2. **Intent owns the page type.** Visual → C1. Conversion → C2. Object spec → C3. A C1 page
   may mention a Red Bull can as an example but must never target "red bull can dimensions".
3. **One primary keyword per page.** Secondaries must be sub-intents, not standalone heads.
4. **Hubs rank for the category, never a value.**
5. **Sequential neighbours only** — prev/next to immediate neighbours in C1 and C5.
6. **Cross-cluster links must earn their place.** Max 6–8 body links.
7. **Every C3 page cites `/tools/how-we-measure/`.** Every C1 page links to
   `/tools/actual-size-ruler/`. These two links are the whole differentiation.

## Priorities (from real Ahrefs volume, KD mostly 0)

Build **Phase 1 (tools + methodology) first** — every later page links to it.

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

The "2 oz" family is the biggest find, but **the headline figure was corrected down**. The
raw family totals 17,850/mo, yet a live SERP check on the bare head term "2 oz" (5,300/mo)
returns Target, Walmart, Uline and Berlin Packaging — the dominant intent there is *buying
2 oz containers*, not learning what 2 oz is. An informational page will not win that term.
Realistic informational volume for this cluster is about 8,500/mo, concentrated in
"how much is 2 oz" (5,700), "how much is 2 ounces" (1,800) and "what does 2 oz look like".
Still the best single opportunity, because no competitor separates weight ounces from fluid
ounces and roughly half their answers are therefore wrong.

**Lesson for the rest of the roadmap: volume was taken from Ahrefs but intent was not
verified per keyword.** Before committing to any page above ~1,000/mo, check the live SERP
for commercial intent the way the 2 oz term was checked.

39 of smartinches' 83 keywords (26,550 volume) were **lost** between crawls. Those are the
cheapest wins — the SERP slot is literally vacant.

## How a page gets written

Every content task goes through the `measurement-content` skill in
`.claude/skills/measurement-content/`. It is the nine-step process — brief, cannibalisation
check, three-tier keyword research, intent plus live SERP verification, eight-competitor
research, structure built from intent and competitor structures, writing, cut pass, audit.
Do not write a page without it.

```
.claude/skills/measurement-content/
  SKILL.md                          the nine steps
  references/keyword-research.md    short-tail / mid-tail / long-tail method
  references/competitor-research.md the 8-competitor protocol
  references/voice-and-tone.md      writing rules and banned patterns
  references/audit-checklist.md     what must pass before delivery
```

## What is in this repo

```
roadmap/Measurement-Site-Roadmap.xlsx   8 sheets — the working plan, start here
research/data/
  competitor-urls/*.urls.txt            1,683 URLs from each site's own sitemap
  competitor-slug-inventory.json        same, normalised to slugs for overlap analysis
  ahrefs-smartinches-keywords.json      83 keywords, parsed (volume, KD, position, SERP features)
  ahrefs-smartinches-keywords-RAW.csv   the original upload (mangled UTF-16 — see note below)
  ahrefs-history/*.csv                  position-count history for 4 sites (no keyword names)
  autocomplete-questions.json           2,093 Google autocomplete suggestions across 65 seeds
  autocomplete-seeds.json               the seed list used
research/scripts/
  harvest-autocomplete.py               re-run the question harvest
  roadmap-topics.py                     the 69 topics as structured data — EDIT THIS, not the xlsx
  build-roadmap.py                      regenerates the workbook from the topics file
```

### Regenerating the workbook

Edit `research/scripts/roadmap-topics.py`, then from `research/scripts/`:

```bash
python3 build-roadmap.py
```

It needs `ahrefs-smartinches-keywords.json` (as `smartinches.json`) and
`autocomplete-questions.json` (as `atp.json`) alongside it, and `openpyxl`. Always recalculate
afterwards so the formulas carry values, and confirm zero errors.

## Known gaps — fill these when the data arrives

- **sizedimension.com keyword export is missing.** It is the strongest genuine competitor
  (9% filler, owns the 44-page time cluster) and no Ahrefs file was supplied for it. This is
  the biggest remaining hole.
- **Only 22 of 69 pages have verified volume.** The other 47 show `n/a` on the ROADMAP sheet
  and are prioritised on competitor coverage and autocomplete demand instead. Re-sort the
  phases once full keyword exports exist for the other five sites.
- **No backlink data.** Referring domains, DR, anchor text and link velocity need a paid
  backlink index. What exists is outbound-footprint evidence only (see below).
- **Four of the five supplied Ahrefs files are position-count history only** — they contain no
  keyword names, so they establish the decline trend but not which keywords moved.

### Backlink footprint (what was established without a backlink index)

All six sell guest posts — sizedimension's Write For Us page openly invites business, tech,
health and travel submissions on a measurement site. feet2inches links out to medium.com 23×,
scoop.it 11×, plurk 11×, flipboard 11× and reddit 11× in a 12-post sample: a Web 2.0 link
scheme, not editorial coverage. Outbound links reach casino operators and Instagram follower
shops — paying clients. **Their authority is rented and decaying. Do not replicate it.** Earn
links with the tools, printables and spec database instead.

## Conventions

- Every page title must be **under 60 characters**. The ROADMAP sheet checks this with a live
  `LEN()` formula; keep it green.
- Answer-first: the number, then the explanation. Never bury the answer.
- Every factual dimension needs a source and a verification date, or it does not ship.
- Imperial first (US audience), with the metric equivalent always shown alongside.
- Schema per page type is specified in the TOPIC BRIEFS sheet — FAQPage is near-universal
  because PAA appears on 94% of these SERPs.

## Data note

The supplied smartinches Ahrefs CSV has a mangled encoding: UTF-16LE content with interleaved
NUL bytes behind a UTF-8 replacement-character prefix. `iconv` misreads it. To parse it, strip
the NUL bytes and decode as UTF-8:

```python
d = open(path, 'rb').read().replace(b'\x00', b'')
text = d.decode('utf-8', errors='ignore').lstrip('"�')
```

## Provenance

All competitor figures come from the sites' own `sitemap_index.xml` files and from parsing ten
contested head-to-head pages, on 29 November 2026. Volume and KD are Ahrefs figures from the
owner's export. Question data is live Google autocomplete — real, and the same source
AnswerThePublic uses, but it is autocomplete rather than a scrape of the PAA box itself.
