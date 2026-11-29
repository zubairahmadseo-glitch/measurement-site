# Measurement site — research and content roadmap

Research and build plan for a new measurement / unit-conversion reference site.
The site is not built yet; this repo holds the competitor research and the page-by-page plan.

**Start with [`roadmap/Measurement-Site-Roadmap.xlsx`](roadmap/Measurement-Site-Roadmap.xlsx).**
Its first sheet explains the rest.

## The short version

Six competitor sites were audited at page level. Four are guest-post marketplaces with a
measurement veneer — 74% of their combined 1,540 pages are off-niche paid posts. None of the
six has a single working calculator, their published dimensions contradict each other, and
their search visibility has fallen 54–75% since mid-2026.

The plan is tool-first and source-first: real calculators, a specification database where
every figure cites its source, answers before explanations, and metric by default. 69 pages
across 6 phases, built so no two pages compete for the same query.

## Workbook contents

| Sheet | What it holds |
|---|---|
| START HERE | How to use the workbook, and what is and is not verified |
| FINDINGS | Competitor audit, visibility trends, the 10 gaps, backlink footprint, the 8 angles |
| KEYWORD BANK | 83 real Ahrefs keywords — volume, KD, position, SERP features, target page |
| ROADMAP | The plan: 69 pages, phase, cluster, title, URL, primary keyword, volume, priority |
| TOPIC BRIEFS | Per page: secondary keywords, outline, gap closed, angle, visuals, schema |
| PAA + QUESTIONS | Per page: real question queries and long-tail modifiers from Google autocomplete |
| LINKING MAP | Every internal and cross-cluster link, with the reason for each |
| CLUSTER SUMMARY | The 9 clusters and the 7 anti-cannibalisation rules |

## Repo layout

```
roadmap/      the workbook
research/
  data/       competitor URL inventories, Ahrefs exports, autocomplete harvest
  scripts/    the topic definitions and the workbook generator
```

`CLAUDE.md` carries the full project context, the architecture rules and the known data gaps.

## Regenerating the workbook

Edit `research/scripts/roadmap-topics.py` — never the spreadsheet directly — then run
`build-roadmap.py` from that directory and recalculate the formulas.

## Scope of the evidence

Page counts come from each site's own `sitemap_index.xml`. Content depth comes from parsing
ten contested head-to-head pages. Volume and KD are Ahrefs figures, available for 22 of the 69
planned pages; the rest are prioritised on competitor coverage and autocomplete demand and are
marked `n/a`. Question data is live Google autocomplete. Backlink referring-domain data is not
included — that needs a paid backlink index. All research dated 29 November 2026.
