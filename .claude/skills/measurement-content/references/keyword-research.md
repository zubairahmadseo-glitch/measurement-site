# Keyword research — short-tail, mid-tail, long-tail

The full method behind Step 2 of `SKILL.md`. Every page gets all three tiers before a
single heading is written.

---

## Why three tiers

A measurement page lives or dies on matching one intent exactly. Splitting the keyword set
into tiers is what stops a page drifting: the short-tail decides whether the page should
exist at all, the mid-tail decides what the H1 says, and the long-tail fills the headings
and the FAQ.

| Tier | Words | Volume | Competition | Intent clarity | Job on the page |
|---|---|---|---|---|---|
| Short-tail | 1–2 | Highest | Highest | **Ambiguous** | Title and H1 — only if the SERP is informational |
| Mid-tail | 3–5 | Medium | Medium | Clear | H1 if short-tail is commercial, else H2s |
| Long-tail | 6+ | Low each, large in total | Low | Very clear | H3s and FAQ |

---

## Tier 1 — short-tail

Shape: `2 oz` · `4cm` · `2mm` · `coke can size` · `500 grams`

These carry the volume and they are the trap. In this niche a bare measurement term is very
often a **shopping** query, not a question.

**The 2 oz lesson.** `2 oz` has 5,300 searches a month at KD 0, which looks like the best
keyword on the whole roadmap. A live SERP check returns Target, Walmart, Uline and Berlin
Packaging. People searching `2 oz` are buying 2 oz bottles and jars. An informational page
cannot win that, and chasing it would have wasted the site's best page.

**Rule:** never set a short-tail keyword as the primary target until the live SERP has been
checked. If the top 10 is retailers, demote it to a secondary mention and promote the
mid-tail instead.

**When a short-tail is safe:** the top 10 is reference pages, calculators or Wikipedia, and
the SERP shows a knowledge card, a featured snippet or an AI Overview rather than Shopping.

---

## Tier 2 — mid-tail

Shape: `how much is 2 oz` · `how tall is a coke can` · `how far is 500 feet` ·
`4cm to inches` · `what weighs 10 grams`

This is where this site actually competes. Intent is unambiguous, volume is still real, and
competitors answer these badly — they bury the number under a thousand words.

In practice the mid-tail becomes the H1 on most pages, because the short-tail is either
commercial or too ambiguous to own.

**Grouping rule:** several mid-tails that ask the same question in different words belong on
**one** page, as H2 sections. `how much is 2 oz`, `how much is 2 ounces`, `what is 2 oz` and
`two ounces` are one page, not four. Competitors split them and cannibalise themselves.

---

## Tier 3 — long-tail

Shape: `how much is 2 oz in cups` · `how much does 2 oz of dry pasta weigh when cooked` ·
`how big is 2mm compared to a dime` · `how far is 500 feet in blocks` ·
`how long until 2pm from 9am`

Individually tiny, collectively most of the traffic, and almost entirely uncovered by
competitors. These are real questions people type, which is why they make good H3s and good
FAQ entries — and why they get cited in AI answers.

**These must be harvested, never invented.** An invented question is a guess dressed as
research, and it shows.

---

## Where to get them

### 1. Ahrefs data we already hold — the only verified volumes
```bash
python3 -c "
import json
d=json.load(open('research/data/ahrefs-smartinches-keywords.json'))
for o in sorted(d,key=lambda x:-int(x['vol'] or 0)):
    if 'SEED' in o['kw']: print(o['vol'], o['kd'], o['cur'] or 'LOST', o['kw'])
"
```
83 keywords, 64,000 searches a month, with volume, KD, current position and SERP features.
Anything in here is **VERIFIED**. Everything else is not.

### 2. The harvested autocomplete set
```bash
python3 -c "
import json
d=json.load(open('research/data/autocomplete-questions.json'))
for s,v in d.items():
    if 'SEED' in s:
        print(s); [print('  ',x) for x in v]
"
```
2,093 suggestions across 65 seeds, harvested 29 Nov 2026.

### 3. Live autocomplete for anything not already harvested
```bash
curl -s "https://suggestqueries.google.com/complete/search?client=firefox&hl=en&gl=us&q=how%20big%20is%20X"
```
Run the seed bare, then with each question prefix: what, how, why, when, where, which, is,
does, can. This is the same source AnswerThePublic uses.

### 4. People Also Ask
The **PAA + QUESTIONS** sheet of the roadmap workbook already holds these per topic. PAA
appears on 78 of the 83 measured SERPs in this niche — 94% — so the FAQ block is not
optional. Add anything new seen on the live SERP in Step 3.

---

## Mapping keywords onto the page

| Where | What goes there |
|---|---|
| Title tag | Primary keyword, under 60 characters |
| H1 | Primary keyword, worded naturally |
| Quick Answer | Primary keyword in the first sentence, with the number |
| H2s | Mid-tail variants and the `[MUST INCLUDE]` entities |
| H3s | Long-tail questions |
| FAQ | Long-tail questions, 4–6, straight from PAA and autocomplete |
| Image alt | Descriptive, with the measurement. Never keyword-stuffed |

**One primary keyword per page.** Secondaries must be sub-intents of it. If a secondary could
carry its own page, it gets one — in a different section. See the anti-cannibalisation rules
in `CLAUDE.md`.

---

## Required output from Step 2

A table, before any structure work begins:

| Keyword | Tier | Volume | KD | Verified? | Lands on |
|---|---|---|---|---|---|
| how much is 2 oz | mid | 5,700 | 3 | Ahrefs | H1 |
| 2 oz | short | 5,300 | 0 | Ahrefs — **commercial SERP, not targeted** | mentioned only |
| 2 ounces | short | 3,300 | 0 | Ahrefs | H2 |
| what does 2 oz look like | long | 300 | 0 | Ahrefs | H2 + image block |
| how much is 2 oz in cups | long | — | — | autocomplete | H3 + link to converter |
| 2 oz of dry pasta cooked weight | long | — | — | autocomplete | FAQ |

Mark every unverified keyword plainly. Only 22 of the 69 planned pages have verified volume;
pretending otherwise is how a roadmap drifts away from reality.
