# Competitor research protocol

The full method behind Step 4 of `SKILL.md`. **Minimum eight competitors, researched
completely, for every page.** Fewer than eight is not acceptable. If a page cannot be
fetched, say so and replace it so the total stays at eight or more.

---

## 4A — Building the list

Two groups, combined:

**Group 1 — whoever ranks for this keyword.** Take the top 10 from the live SERP in Step 3.
These are the real competitors for this page, whoever they are. A page about paper sizes
competes with print suppliers, not with can-dimension blogs.

**Group 2 — the standing set.** Include whichever are relevant:

| Site | Why it is on the list | What to look for |
|---|---|---|
| **inchcalculator.com** | The actual winner in this niche. Tool-led and programmatic | How the tool is built and where it sits on the page. Not the prose |
| **days.to** | Owns time countdown queries | Countdown UX, how time zones are handled |
| **sizedimension.com** | The only genuine measurement site of the six, 9% filler | Its depth. It is the one to beat on content |
| **measureszone.com** | Small, clean, 10 ranking keywords | Cites Wikipedia almost exclusively — easy to beat on sourcing |
| **smartinches.com** | Thin pages, lost 39 of its 83 keywords | Which keywords it dropped — those SERP slots are vacant |
| **feet2inches.com** | Publishes factual errors | Check every figure against a real source. Errors here are our angle |
| **magazineaura.com** | Cannibalises itself with duplicate URLs | Which intents it has split across two pages |
| **measuralogic.com** | 92% paid guest posts | Usually not a real competitor. Include only if it ranks |

---

## 4B — What to extract per competitor

For each URL, record:

- **Heading structure** — the full H1/H2/H3 tree, in order
- **Subtopics covered** — everything the page addresses
- **FAQs** — every question, verbatim
- **Every figure published** — and whether it is sourced
- **Word count**
- **Depth rating** — thin / adequate / thorough
- **Tables** — how many, what they contain
- **Images** — how many, and critically: does any image contain a scale reference
- **Internal link count**
- **Does it have a working tool?** In this niche the answer is almost always no, and that is
  the whole opportunity

A quick structural pull:
```bash
curl -sL -A "Mozilla/5.0" "URL" | python3 -c "
import sys,re,html
h=sys.stdin.read()
h=re.sub(r'(?is)<(script|style|nav|footer)[^>]*>.*?</\1>',' ',h)
for m in re.finditer(r'<(h[1-3])[^>]*>(.*?)</\1>',h,re.S|re.I):
    t=html.unescape(re.sub(r'<[^>]+>','',m.group(2))).strip()
    if t: print(m.group(1).upper(), '-', t[:90])
print('--- words:', len(re.sub(r'<[^>]+>',' ',h).split()))
print('--- tables:', len(re.findall(r'<table',h)))
print('--- inputs:', len(re.findall(r'<input',h)))
print('--- schema:', set(re.findall(r'\"@type\":\s*\"([A-Za-z]+)\"',h)))
"
```

---

## 4C — Entity map

List every entity any competitor mentions: objects used as comparisons, units, brands,
standards bodies, product variants, contexts.

Tag each one:
- `[MUST INCLUDE]` — covered by 3 or more competitors. Leaving it out looks like a gap
- `[DIFFERENTIATOR]` — covered by only 1 or 2. Worth including and doing better

Example, for a Coke can page: 12 oz US can `[MUST INCLUDE]`, 330 ml EU can
`[DIFFERENTIATOR]`, 202 lid standard `[DIFFERENTIATOR]`, circumference `[DIFFERENTIATOR]`,
six-pack footprint `[DIFFERENTIATOR]`.

---

## 4D — Source audit

This is the step that produces this site's advantage, so do it properly.

For **every numeric claim** across all competitors:

| Column | What to record |
|---|---|
| The figure | As published |
| Source cited | Or "none", which is the usual answer |
| Primary or secondary | Manufacturer spec is primary; another blog is not a source |
| Link live? | Fetch it |
| Does it support the claim? | Often it does not |

Then build the **Verified Source List** for our own page, following the hierarchy in
`CLAUDE.md`: manufacturer specification → standards body → retailer listing → our own
caliper measurement with a photograph.

### Contradictions are the best angle

Where competitors publish different figures for the same thing, **record it explicitly**.
The worked example: the 8.4 oz Red Bull can is published at 4.75 in by feet2inches, 5.3 in
by magazineaura and about 4.3 in by sizedimension. Retailer specifications put it near
5.3 in, so feet2inches is simply wrong — and none of the three cites anything.

Naming that contradiction, showing the sources and publishing a dated figure is worth more
than another thousand words of description.

---

## 4E — Gap analysis

Sort everything found into four buckets:

| Bucket | Meaning | What to do |
|---|---|---|
| Covered by all | Table stakes | Include, do it better and shorter |
| Covered by 1–2 | Opportunity | Include and go deeper |
| Covered by none | The biggest edge | This is the page's reason to exist |
| Depth / format / data gaps | Everyone is thin, or nobody has a table, a tool or real data | Usually the fastest win |

The standing gaps across this whole niche, already established: no tools at all, no sourcing,
no FAQ schema despite PAA on 94% of SERPs, the answer buried under thousands of words, no
metric equivalents, stock imagery with no scale reference, nothing downloadable.

---

## 4F — Competitor structure analysis

This feeds Step 5 directly. Per competitor:

- What does the page open with?
- **How many words before the answer appears?** Count them. This number is the gap
- Is it scannable, or a wall of text?
- Where are the tables and images placed?
- What is buried that should be near the top?
- What order did they put sections in, and does that order serve the reader?

We are not inventing a structure from nothing. We are taking the best competitor structure
and fixing what it got wrong — which in this niche is almost always that the answer is too
far down.

---

## 4G — Independent research

Beyond the competitors, find at least one sourced figure none of them has:

- Manufacturer specification pages and data sheets
- Standards bodies — ISO, ANSI, NATO, BIPM, a sport's governing body
- Retailer listings, where several agree and no spec exists
- Our own caliper measurement, photographed

---

## 4H — Deduplication and tagging

Merge duplicate keywords and questions. Drop entities irrelevant to the intent. Then tag
every number that will appear on our page:

- `VERIFIED FACT` — sourced, link checked, source supports it
- `INTERPRETATION` — our reading of sourced data, labelled as such on the page
- `ESTIMATE` — approximate, and said to be approximate on the page
- `ASSUMPTION` — does not ship

---

## Required output from Step 4

1. The 8+ competitors, with URL and why each is on the list
2. The per-competitor extraction table
3. The entity map with tags
4. The source audit table, with contradictions called out
5. The gap analysis in four buckets
6. The structure analysis, including words-before-the-answer for each
7. At least one sourced figure no competitor has
8. The Verified Source List for our page
