---
name: "measurement-content"
description: "Use this skill for ANY content task on the measurement / unit-conversion reference site (MeasureBase) — writing an article, building a content brief, keyword research, competitor research, SERP and intent analysis, internal linking, or auditing a published page. Trigger whenever the user asks for the next topic, the next article, a blog post, a page from the roadmap, or content for any of the site's sections: length, weight, convert, specs, time, home-sizes, area, fit, tools or guides. Also trigger on any reference to the roadmap workbook, to a planned URL such as /length/6-inches/ or /specs/coke-can/, or to competitors sizedimension.com, measureszone.com, smartinches.com, feet2inches.com, magazineaura.com, measuralogic.com or inchcalculator.com. Trigger on: \"write the next article\", \"next topic\", \"write a page\", \"content brief\", \"audit this page\"."
---

# Measurement site — article writing skill

**Version 1.0 — locked 29 November 2026.**
The process is settled. Follow every step in order; no skipping, no improvising a shortcut.
Change it only when the owner asks, and say in the commit what changed and why.

The complete process for every page on this site.

Read these before writing:
- `references/keyword-research.md` — short-tail, mid-tail and long-tail method
- `references/competitor-research.md` — the 8-competitor protocol
- `references/voice-and-tone.md` — writing rules and banned patterns
- `references/audit-checklist.md` — the checks that must pass before delivery

---

## SITE IDENTITY

- **Site:** MeasureBase (working name — check `site/index.html` for the current brand)
- **Domain:** not registered yet. Every absolute URL in the repo is `example.com`
- **Audience:** United States. Imperial first, metric equivalent always shown alongside
- **Monetization:** AdSense display + sold guest posts in `/guides/` only
- **Tone:** reference work, not magazine. Answer first, explanation second
- **The one promise:** every figure names its source and the date it was last checked
- **Competitor to beat:** inchcalculator.com — it wins on tools, not words

The site's strategy, cluster architecture and anti-cannibalisation rules live in the repo
root `CLAUDE.md`. Read it before anything else. This skill is how a single page gets made;
`CLAUDE.md` is why.

---

## STEP 0 — LOAD THE BRIEF

1. Open `roadmap/Measurement-Site-Roadmap.xlsx`. Find the topic's row on the **ROADMAP** sheet.
2. Read its matching rows on **TOPIC BRIEFS** and **PAA + QUESTIONS** — same ID number.
3. Note: section, planned URL, primary keyword, verified volume and KD, the gap it closes,
   the unique angle, planned visuals, schema, and its internal links.

That row is the starting hypothesis, not the final plan. Steps 2–5 can overrule it, and when
they do, say so and update the roadmap afterwards.

---

## STEP 1 — CONFIRM THE URL AND CHECK FOR CANNIBALISATION

**1A — Which URLs already exist.** The site is not live, so there is no sitemap yet. The
source of truth is the repo:

```bash
find site -name 'index.html' | sed 's|^site||; s|/index.html|/|' | sort
```

Once the site is live, fetch the real sitemap instead and treat that as the only source.

**1B — Linking rule.** Link only to URLs confirmed to exist. For a planned page that is not
built, **bold the anchor text** instead of linking. Never ship a broken link.

**1C — Cannibalisation check (mandatory).** Before writing, confirm no existing or planned
page targets the same intent:

- Search the repo for the primary keyword and its close variants
- Check the ROADMAP sheet for another row with an overlapping primary keyword
- Apply the rules in `CLAUDE.md`: one URL per measurement value, intent owns the page type,
  one primary keyword per page

If two planned pages would answer the same question, stop and merge them before writing.
This niche's competitors lose rankings to exactly this problem — magazineaura runs both
`/6-inches` and `/6-inches-long` for one intent.

**1D — Section child or standalone?** A section is one hub plus its genuine children. A
broad subject bucket is not the same thing.

> **The test:** does this page need its section's subject as context to exist at all? Would
> it be meaningless without it?

`/length/6-inches/` needs the length section — it is a child. "How to read a tape measure"
stands on its own and merely relates to length — it is a standalone and belongs in
`/guides/`, cross-linking into the sections rather than nested under one.

Never inflate a section by dumping standalone articles under the nearest hub.

**1E — Write the DO NOT COVER list.** Before structuring, list what the hub and the sibling
pages already handle, so this page does not repeat them. This list goes in the brief and is
checked again at audit.

---

## STEP 2 — KEYWORD RESEARCH: SHORT, MID AND LONG TAIL

Read `references/keyword-research.md` for the full method. The short version:

**2A — Build the keyword set in three tiers.**

| Tier | Shape | Example | Where it goes on the page |
|---|---|---|---|
| **Short-tail** | 1–2 words, highest volume, often ambiguous or commercial | `2 oz`, `4cm`, `coke can size` | H1 and title — **only if Step 3 proves the intent is informational** |
| **Mid-tail** | 3–5 words, clear intent, the real target | `how much is 2 oz`, `how tall is a coke can` | H1 if the short-tail is commercial; otherwise H2s |
| **Long-tail** | 6+ words, usually a question, low volume, high conversion | `how much is 2 oz in cups`, `what does 2 oz of pasta look like` | H3s and the FAQ block |

**2B — Sources, in order:**
1. `research/data/ahrefs-smartinches-keywords.json` — real volume and KD where we have it
2. `research/data/autocomplete-questions.json` — 2,093 harvested suggestions, keyed by seed
3. Live Google autocomplete for any seed not already harvested:
   ```bash
   curl -s "https://suggestqueries.google.com/complete/search?client=firefox&hl=en&gl=us&q=SEED"
   ```
   Run it with the question prefixes too: what / how / why / is / does / can / which / when
4. The PAA questions already recorded on the **PAA + QUESTIONS** sheet

**2C — Mandatory short-tail intent check.** A high-volume short-tail keyword is worthless if
the SERP is commercial. `2 oz` has 5,300 searches a month and returns Target, Walmart and
packaging suppliers — people buying 2 oz containers, not learning what 2 oz is. Never make a
short-tail term the primary target until Step 3 confirms the SERP is informational.

**2D — Output before moving on.** A table of every keyword with tier, volume, KD, and the
heading it will live under. Mark each one VERIFIED (Ahrefs data) or UNVERIFIED (autocomplete
only).

---

## STEP 3 — USER INTENT + LIVE SERP VERIFICATION

**3A — Classify the intent.** This niche's patterns:

| Query shape | What they actually want | How the page must open |
|---|---|---|
| "how big / how long is X" | To *see* the size | 1:1 ruler embed, then the number, then objects |
| "X to Y", "X in Y" | One number | Working converter, then the chart |
| "[product] dimensions" | A specification | Sourced spec table with verification date |
| "how long until [time]" | A live countdown | Ticking clock. Prose comes after |
| "what weighs X", "how heavy is X" | Objects they can picture | Objects weighed on a scale, with photos |
| "will X fit Y" | A yes or no | Verdict first, then clearance in millimetres |
| "X vs Y" | The difference | Comparison table above the fold |
| "how to measure X" | Steps | Steps immediately, no theory first |

**3B — Verify against the live SERP (mandatory).** Search the primary keyword and read the
top 10. Record:
- The dominant page format — tool, listicle, spec table, article
- Who owns the featured snippet and in what format
- **Every** People Also Ask question
- Related searches at the foot of the page
- Whether AI Overview appears, and which sources it cites

If the SERP format contradicts the classification in 3A, the SERP wins. Change the structure.

**3C — Record the SERP competitors.** Whoever ranks top 10 for this keyword is the real
competitor set for this page, regardless of who the site's overall competitors are.

---

## STEP 4 — COMPETITOR RESEARCH (MINIMUM 8, NO EXCEPTIONS)

Read `references/competitor-research.md` for the full protocol.

**4A — Build the list.** Always include the ones that rank for this keyword, plus whichever
of these are relevant:

| Site | What it is |
|---|---|
| inchcalculator.com | The real winner. Tool-led, programmatic. Study its tools, not its prose |
| days.to | Owns time countdowns |
| sizedimension.com | The only genuine competitor of the six. 9% filler |
| measureszone.com | Small and clean, 10 ranking keywords |
| smartinches.com | Thin pages, lost 39 of 83 keywords |
| feet2inches.com | Has factual errors. Check its figures against sources |
| magazineaura.com | Cannibalises itself |
| measuralogic.com | 92% guest posts. Rarely a real competitor |

Eight minimum. If a page cannot be fetched, say so and replace it so the total stays at 8+.

**4B — Extract per competitor:** full heading structure, subtopics covered, FAQs, every figure
published and whether it is sourced, word count, depth rating, tables, images and whether any
image has a scale reference, internal link count, and whether there is a working tool.

**4C — Entity map.** Every entity, object, unit, brand and standard any competitor mentions.
Tag `[MUST INCLUDE]` when 3+ competitors cover it, `[DIFFERENTIATOR]` when only 1–2 do.

**4D — Source audit.** For every numeric claim across all competitors: what source is cited,
is it primary or secondary, is the link live, does it support the claim. Build a Verified
Source List for our own page. **Record contradictions explicitly** — where competitors
publish different figures for the same thing, that contradiction is the page's best angle.

**4E — Gap analysis.**
- Covered by all → table stakes, must include
- Covered by 1–2 → opportunity
- Covered by none → the biggest edge
- Also note depth gaps, format gaps, data gaps, and missing tools

**4F — Competitor structure analysis.** Per competitor: what does the page open with? How many
words before the answer appears? Is it scannable? Where are the tables? What is buried? This
directly feeds Step 5 — we are not inventing a structure, we are improving on the best one.

**4G — Independent research.** Manufacturer specifications, standards bodies, retailer
listings, studies. Find at least one sourced figure no competitor has.

**4H — Deduplicate.** Merge duplicate keywords and questions. Tag every number
VERIFIED FACT / INTERPRETATION / ESTIMATE. Anything that stays an estimate does not ship as
a fact.

---

## STEP 5 — BUILD THE STRUCTURE FROM DATA

Structure is decided **after** Steps 2–4, from two inputs together:

1. **User intent** (Step 3A/3B) decides what must come first
2. **Competitor structures** (Step 4F) decide what the page must contain and beat

### Principles
- Open with what the searcher came for. No history, no definitions they did not ask for
- The answer appears above the fold, always. Competitors bury it at 800 words; that is the gap
- Every H2 answers one specific question. If it does not, cut it
- No H2 carries more than 3–4 H3s
- First table, tool or visual inside the first 25% of the page
- Flat hierarchy — most of this traffic is mobile
- Tag every section `[MUST HAVE]` or `[DIFFERENTIATOR]`

### Per-section spec
For each H2 record:
- **Format** — paragraph / table / tool / step-by-step / list. Whichever communicates fastest
- **Word range** — what that section needs to answer its question, not a fixed target
- **Keyword tier** it serves
- **`[AEO BLOCK]`** — mark 2–3 sections that open with a 40–60 word direct-answer paragraph,
  self-contained and snippet-ready. AI Overview appears on 54% of SERPs in this niche and
  lifts these blocks whole
- **`[GEO CITE]`** — flag where a specification, standard or named source must be cited.
  Generative engines extract cited claims and ignore unsourced ones
- **`[SOURCE]`** — any figure needing a verification badge
- **`[INTERNAL LINK]`** spots with suggested anchor direction
- **`[IMAGE]`** placeholders — see the image rules in `references/voice-and-tone.md`

### Decide these two before writing
- **Conclusion** — include only when the page is actionable (how-to, fit check, printable).
  Skip on pure reference pages where the Quick Answer and body already close the loop.
  Adding one there is padding
- **Safety note** — include where a reader might act on the figure and be harmed or lose
  money: medical-context sizes (kidney stone, wound, dose), tyre tread minimums, load or
  clearance figures, postal and airline limits. One or two lines, plain tone, not a legal
  wall. Skip on pure concept pages

### Output before writing
- 2–3 title options, all **under 60 characters**
- Meta title (different from H1, under 60) and meta description (under 155)
- The section hub this page belongs to, or STANDALONE
- **The unique angle for this page only**
- **The DO NOT COVER list** from Step 1E
- Full H2/H3 outline with per-section specs and `[AEO BLOCK]` / `[GEO CITE]` markers
- The keyword table from Step 2D mapped onto the headings
- FAQ questions — 4–6, taken from real PAA and autocomplete, never invented
- Estimated word count
- The 3 differentiator sections
- Any competitor section deliberately excluded, and why

---

## STEP 6 — WRITE

Read `references/voice-and-tone.md` first.

### Page template

```
H1 — primary keyword, natural phrasing

Quick Answer (AEO)
  Under 60 words AND under 320 characters — both limits at once.
  The number, both units, one useful qualifier. Self-contained and snippet-ready.
  Nothing appears before it. No intro, no scene-setting.
  This is the page's ONLY summary block. No Key Takeaways, no TL;DR, no
  "what you'll learn" list — they duplicate the Quick Answer and push the
  real content further down.

The tool  [where the page type has one]
  Ruler on length pages, countdown on time pages, converter on conversion pages.

Intro  [2 paragraphs maximum]
  The reader clicked a title with one question. The first two or three sentences
  must make clear this page answers it. No history, no "why this matters".

Spec table + source badge  [specification pages]
  SOURCE: ... · VERIFIED yyyy-mm-dd

H2 sections
  First sentence after each H2 is the direct answer.
  Sections marked [AEO BLOCK] open with a 40-60 word snippet-ready paragraph.
  Every H2 delivers new information.

FAQ
  4-6 questions from real PAA and autocomplete.
  1-2 lines each, self-contained, genuinely new — never restating the body.
  FAQPage JSON-LD.

Conclusion  [only if actionable — see Step 5]
  2-3 lines. The core takeaway and one concrete next step. Never "In conclusion".

Safety note  [only where a reader could act and be harmed — see Step 5]

Author attribution
  End of page.

Schema
  FAQPage + the page-type schema from the TOPIC BRIEFS sheet.
```

### Which blocks apply to which page type

Nine sections, five page types. Use this instead of deciding block by block each time.

| Page type | Example | Tool embed | Spec + source badge | Safety note | Conclusion | Target words |
|---|---|---|---|---|---|---|
| **Tool** | `/convert/mm-to-inches/`, `/tools/countdown/` | The tool **is** the page | — | Only if a figure drives a decision | Yes — one next step | 600–900 |
| **Length / weight reference** | `/length/6-inches/`, `/weight/2-ounces/` | Ruler or scale, above the fold | Where an object's size is quoted | Medical-context sizes only | No | 900–1,400 |
| **Product spec** | `/specs/coke-can/` | — | **Required on every figure** | Only for load or capacity limits | No | 900–1,300 |
| **Fit check** | `/fit/cup-holder/` | Clearance table | Pulled from the spec pages | **Yes** — airline, postal, load limits | Yes — the verdict | 900–1,300 |
| **Hub** | `/length/`, `/specs/` | Small inline tool | — | — | No | 500–800 |
| **Guide** | `/guides/how-to-read-a-tape-measure/` | Where it helps the steps | Where a standard is quoted | Where a reader could act | Yes | 800–1,400 |

Hub pages are mostly links. A hub targets its category term and never a single measurement
value — see the anti-cannibalisation rules in `CLAUDE.md`.

### Word count
Quality over length. This site wins by being shorter than competitors, not longer.

### Non-negotiable
- Every dimension carries a source and a verification date, or it does not ship
- Imperial first, metric alongside, every time
- Where sources disagree, show both and name each. Never pick one silently
- No invented figures, no invented testimonials, no invented credentials

---

## STEP 7 — CUT PASS

Read the whole draft and remove:
- Any sentence that adds no new information
- Filler: very, really, actually, basically, essentially, incredibly, it's important to note
- Overlapping sections — merge them
- Anything restated from an earlier section

Target: cut 10–15% of the first draft.

---

## STEP 8 — INTERNAL LINKING AND DUPLICATE CHECK

**8A — Linking rules** (full rules in `CLAUDE.md`):
- Hub → every spoke. Spoke → hub via breadcrumb
- Sequential neighbours only: 6 inches links to 5 inches and 7 inches
- Every `/specs/` page must link to `/tools/how-we-measure/`
- Every `/length/` page must link to `/tools/actual-size-ruler/`
- Maximum 6–8 body links. First mention only. Anchor text is the term itself
- The sentence must still read correctly with the link removed
- Bold, do not link, any page that is not built yet

**8B — Duplicate check.** Compare against every published page in `site/`. Measurement pages
repeat easily — estimation methods, unit definitions, "how to measure without a ruler". If a
section already exists elsewhere, rewrite it from a different angle or link to it instead.

---

## STEP 9 — SELF-AUDIT AND DELIVERY

Run every check in `references/audit-checklist.md`. Fix before delivering.

Deliver in this order:

1. **The finished page** — clean, ready to publish

2. **Keyword and entity placement report**

   | Keyword / entity | Tier | Section placed | Natural (Y/N) |
   |---|---|---|---|

3. **Unplaced keywords and entities** — anything from the analysis that could not be placed
   naturally, with the reason. Never force one in to clear this list

4. **Competitor report** — the 8+ studied, the gaps found, what we did differently, and the
   words-before-the-answer count for each

5. **Source list**

   | Figure | Source | Primary/secondary | Link verified | Verification date |
   |---|---|---|---|---|

6. **Internal links used**

   | Anchor text | URL | Section | Live or bolded placeholder |
   |---|---|---|---|

7. **External links used**

   | Source | URL | Section | Why cited |
   |---|---|---|---|

8. **Missed instructions check** — review every instruction in this skill and in `CLAUDE.md`.
   If anything was missed or compromised, say so here. If nothing was, state
   "All instructions followed." Do not leave this out

Then update the roadmap: mark the row Published and note any change to the planned keyword
or URL.
