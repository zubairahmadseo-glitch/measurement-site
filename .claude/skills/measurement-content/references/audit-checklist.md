# Self-audit checklist

Run every check before delivering. A failed check is fixed, not noted.

---

## 1. Accuracy — the ones that matter most

- [ ] Every dimension has a source recorded, following the hierarchy in `CLAUDE.md`
- [ ] Every source link was fetched and actually supports the claim
- [ ] Every figure carries a verification date
- [ ] Every conversion recalculated from the source value, not from another conversion
- [ ] Every figure tagged VERIFIED FACT, INTERPRETATION or ESTIMATE — no ASSUMPTIONs shipped
- [ ] Where sources disagree, both are shown and named
- [ ] No invented statistic, testimonial, credential or traffic figure anywhere

Spot-check the arithmetic:
```bash
python3 -c "print(6*2.54, 12*2.54, 500*0.3048, 2*28.349523125, 500/28.349523125)"
```

## 2. Intent and SERP

- [ ] Intent classified and confirmed against the live top 10
- [ ] Page format matches what Google is actually ranking
- [ ] Featured snippet format identified and a section written to win it
- [ ] Every PAA question from the live SERP is answered somewhere on the page

## 3. Keywords

- [ ] All three tiers researched and tabled
- [ ] Short-tail SERP checked for commercial intent before being targeted
- [ ] Primary keyword in title, H1 and first sentence of the Quick Answer
- [ ] Mid-tail variants in H2s, long-tail in H3s and FAQ
- [ ] One primary keyword only — no second head term hiding in an H2
- [ ] No keyword stuffing. Read it aloud; if it sounds placed, rewrite it

```bash
grep -oin "PRIMARY KEYWORD" path/to/page.html | head
```

## 4. Competitors

- [ ] 8 or more researched completely; any unreachable one replaced
- [ ] Entity map built, `[MUST INCLUDE]` entities all present
- [ ] Source audit done, contradictions recorded
- [ ] Gap analysis done; at least one thing no competitor has
- [ ] Structure analysis done, including words-before-the-answer for each

## 5. Structure

- [ ] Quick Answer directly under H1 — **under 60 words AND under 320 characters**
- [ ] Nothing appears before the Quick Answer
- [ ] Quick Answer is the only summary block — no Key Takeaways, TL;DR or "what you'll learn"
- [ ] The blocks present match the page type in the Step 6 matrix
- [ ] 2–3 sections carry an `[AEO BLOCK]` opening paragraph, 40–60 words, self-contained
- [ ] Every `[GEO CITE]` flag resolved with a named, linked, verified source
- [ ] Conclusion present only if the page is actionable; absent otherwise
- [ ] Safety note present only where a reader could act and be harmed
- [ ] Author attribution present at the end
- [ ] Section is correct: a child of its hub, or STANDALONE in /guides/ — apply the test in
      Step 1D
- [ ] Nothing on the DO NOT COVER list appears on this page
- [ ] The tool appears above the fold on tool-bearing page types
- [ ] First table, tool or visual inside the first 25%
- [ ] Every H2 answers one specific question
- [ ] No H2 with more than 4 H3s
- [ ] Heading order is sequential — no H2 followed by H4
- [ ] Exactly one H1

## 6. Internal linking

- [ ] 6–8 body links, no more
- [ ] Every link target exists in `site/`; everything else bolded, not linked
- [ ] Required links present: `/specs/` pages → how-we-measure, `/length/` pages → ruler
- [ ] Hub link and sequential neighbour links present
- [ ] Anchor text is the term itself
- [ ] Each sentence still reads correctly without its link

Check every link resolves:
```bash
grep -o 'href="/[^"]*"' site/PATH/index.html | sed 's|href="||; s|"||' \
 | grep -v '^/assets/' | sort -u \
 | while read u; do [ -f "site${u}index.html" ] || echo "NOT BUILT (must be bolded, not linked): $u"; done
```

## 7. Cannibalisation

- [ ] No existing or planned page targets the same intent
- [ ] No section duplicates a section on another page
- [ ] The anti-cannibalisation rules in `CLAUDE.md` all hold

## 8. Technical

- [ ] Title under 60 characters; meta description under 155
- [ ] Meta title differs from H1
- [ ] Canonical set
- [ ] Schema present and valid for the page type — FAQPage on nearly every page
- [ ] Every image has alt text and explicit dimensions
- [ ] No horizontal scroll at 390px
- [ ] No console errors

```bash
python3 -c "
import re,sys,json
h=open(sys.argv[1],encoding='utf-8').read()
t=re.search(r'<title>(.*?)</title>',h,re.S).group(1)
d=re.search(r'name=\"description\" content=\"(.*?)\"',h,re.S).group(1)
print('title',len(t),repr(t)); print('desc',len(d))
print('h1',len(re.findall(r'<h1[ >]',h)))
for m in re.finditer(r'application/ld\+json\">(.*?)</script>',h,re.S): json.loads(m.group(1))
print('schema ok')
" site/PATH/index.html
```

## 9. Writing

- [ ] Cut pass done, 10–15% removed
- [ ] No banned filler words (see voice-and-tone.md)
- [ ] Imperial first with metric alongside, every figure
- [ ] Fractions given where a trade reader wants them
- [ ] FAQ answers self-contained and quotable on their own
- [ ] Passive voice under 10%
- [ ] Every section bridges into the next — no abrupt jumps
- [ ] FAQ answers are genuinely new, not restating the body
- [ ] No fragmented two-word emphasis sentences
- [ ] Read the whole page aloud once. Anything that sounds padded is padded

---

## Delivery

1. The finished page
2. Keyword and entity placement report — tier, section, natural Y/N
3. Unplaced keywords and entities, with reasons
4. Competitor report — the 8+, gaps, words-before-the-answer per competitor
5. Source list — figure, source, primary/secondary, link verified, date
6. Internal links used — anchor, URL, section, live or placeholder
7. External links used — source, URL, section, why cited
8. **Missed instructions check** — anything missed or compromised, or
   "All instructions followed"
9. This checklist, with each item marked

Then mark the roadmap row Published.
