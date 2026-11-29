import json,re,sys
sys.path.insert(0,'.')
from topics import T
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.utils import get_column_letter

AH=json.load(open('smartinches.json'))
ATP=json.load(open('atp.json'))
iv=lambda s:int(s) if s and str(s).isdigit() else 0
AKW={o['kw'].lower():o for o in AH}

QW=re.compile(r'^(what|how|why|when|where|which|who|is|are|does|do|can|will|should|would|has|have)\b')
def clean(seed,lst):
    out=[]
    for x in lst:
        x=x.strip()
        if not x or len(x)<6: continue
        if x.startswith('='): continue
        if 'how many how much' in x: continue
        if x==seed.lower(): continue
        out.append(x)
    return out
def paa(seed):
    v=clean(seed,ATP.get(seed,[]))
    return [x for x in v if QW.match(x)]
def mods(seed):
    v=clean(seed,ATP.get(seed,[]))
    return [x for x in v if not QW.match(x)]

# ---- fonts / fills ----
F='Arial'
H1=Font(name=F,size=16,bold=True,color='FFFFFF')
H2=Font(name=F,size=12,bold=True,color='1F3864')
TH=Font(name=F,size=9,bold=True,color='FFFFFF')
TB=Font(name=F,size=9)
TBB=Font(name=F,size=9,bold=True)
SM=Font(name=F,size=8,color='595959')
NAVY=PatternFill('solid',fgColor='1F3864')
BLUE=PatternFill('solid',fgColor='2E5C8A')
LGREY=PatternFill('solid',fgColor='F2F2F2')
YEL=PatternFill('solid',fgColor='FFF2CC')
GRN=PatternFill('solid',fgColor='E2EFDA')
RED=PatternFill('solid',fgColor='FBE5E5')
ORG=PatternFill('solid',fgColor='FCE4D6')
PH={1:PatternFill('solid',fgColor='DDEBF7'),2:PatternFill('solid',fgColor='E2EFDA'),
    3:PatternFill('solid',fgColor='FFF2CC'),4:PatternFill('solid',fgColor='FCE4D6'),
    5:PatternFill('solid',fgColor='EDEDF7'),6:PatternFill('solid',fgColor='F2F2F2')}
thin=Side(style='thin',color='BFBFBF')
BD=Border(left=thin,right=thin,top=thin,bottom=thin)
TOP=Alignment(vertical='top',wrap_text=True)
TOPL=Alignment(vertical='top',wrap_text=True,horizontal='left')
CTR=Alignment(vertical='center',horizontal='center',wrap_text=True)

wb=Workbook(); wb.remove(wb.active)

def hdr(ws,row,cols,widths,fill=BLUE):
    for i,(c,w) in enumerate(zip(cols,widths),1):
        cell=ws.cell(row,i,c); cell.font=TH; cell.fill=fill; cell.alignment=CTR; cell.border=BD
        ws.column_dimensions[get_column_letter(i)].width=w
    ws.row_dimensions[row].height=30

def title_block(ws,t,sub,span):
    ws.merge_cells(start_row=1,start_column=1,end_row=1,end_column=span)
    c=ws.cell(1,1,t); c.font=H1; c.fill=NAVY; c.alignment=Alignment(vertical='center',horizontal='left',indent=1)
    ws.row_dimensions[1].height=30
    ws.merge_cells(start_row=2,start_column=1,end_row=2,end_column=span)
    c=ws.cell(2,1,sub); c.font=Font(name=F,size=9,italic=True,color='595959'); c.alignment=Alignment(vertical='center',indent=1)
    ws.row_dimensions[2].height=22

# ================= 1. START HERE =================
ws=wb.create_sheet('START HERE')
title_block(ws,'Measurement Site — Competitor Research & Content Roadmap','Built 29 Nov 2026 from 1,540 competitor URLs, Ahrefs exports for 5 sites, 2,093 Google autocomplete suggestions and live SERP checks.',6)
ws.column_dimensions['A'].width=3
for col,w in zip('BCDEF',[34,52,16,16,30]): ws.column_dimensions[col].width=w
r=4
def line(txt,font=TB,fill=None,h=None,merge=True):
    global r
    if merge: ws.merge_cells(start_row=r,start_column=2,end_row=r,end_column=6)
    c=ws.cell(r,2,txt); c.font=font; c.alignment=TOPL
    if fill: 
        for cc in range(2,7): ws.cell(r,cc).fill=fill
    if h: ws.row_dimensions[r].height=h
    r+=1
line('THE HEADLINE',H2); 
line('Four of your six "competitors" are not really measurement sites. 74% of their 1,540 pages are off-niche paid guest posts '
     '(local roofing, casino, rehab, dental). And not one of the six has a single working tool — 0 of 10 audited pages had a calculator. '
     'Meanwhile their Ahrefs visibility has collapsed 54–75% since mid-2026. This niche is wide open to a tool-first, source-first site.',TB,None,62)
r+=1
line('WHAT IS IN THIS WORKBOOK',H2)
tabs=[('FINDINGS','Competitor audit, Ahrefs visibility trends, the 10 content gaps, backlink footprint, and the 8 unique angles.'),
      ('KEYWORD BANK','All 83 real Ahrefs keywords with volume, KD, current/previous position and which roadmap page targets each one.'),
      ('ROADMAP','The plan: 67 pages across 6 phases. Title (under 60 chars), URL, type, primary keyword, real volume, KD, priority, status.'),
      ('TOPIC BRIEFS','Per page: secondary keywords, what to cover, the gap it closes, unique angle, visuals needed and schema.'),
      ('PAA + QUESTIONS','Per page: real People-Also-Ask style questions and long-tail modifiers harvested from Google autocomplete.'),
      ('LINKING MAP','Every internal link: same-cluster links and cross-cluster links, with the reason for each.'),
      ('CLUSTER SUMMARY','The 9 clusters, what each owns, what it must never target, and the anti-cannibalisation rules.')]
for n,d in tabs:
    ws.cell(r,2,n).font=TBB; ws.cell(r,2).alignment=TOPL
    ws.merge_cells(start_row=r,start_column=3,end_row=r,end_column=6)
    ws.cell(r,3,d).font=TB; ws.cell(r,3).alignment=TOPL
    ws.row_dimensions[r].height=26; r+=1
r+=1
line('HOW TO USE IT',H2)
for t in ['1. Work top to bottom through the ROADMAP tab. Phases are ordered by real search volume and by how weak the competition is.',
          '2. Phase 1 must be built first. Every later page links to those tools and to the methodology page — they are what make the site different.',
          '3. For each page, open TOPIC BRIEFS and PAA + QUESTIONS for the same ID number. That is your full brief.',
          '4. Fill in the Status and Published URL columns on ROADMAP as you go.',
          '5. Never create a second URL for a phrasing variant. One measurement value = one page. See CLUSTER SUMMARY for the rules.']:
    line(t,TB,None,16)
r+=1
line('LEGEND — COLUMNS YOU FILL IN',H2)
line('Yellow cells are for you to complete (Status, Published URL, Notes). Everything else is research output.',TB,YEL,16)
r+=1
line('DATA HONESTY — PLEASE READ',H2)
line('• Volume and KD are REAL Ahrefs figures, but they come only from the smartinches.com export — 83 keywords, 64,000 searches/mo, all of which are now mapped to a page. '
     'Just 22 of the 69 pages have verified volume; the other 47 show "n/a" and are prioritised on competitor coverage and autocomplete demand instead. Pull a full keyword export for the other 5 sites to fill those gaps.\n'
     '• The 4 other Ahrefs files you sent are position-count history only — they contain no keyword names, so they tell us the visibility trend but not which keywords.\n'
     '• No sizedimension.com Ahrefs file was provided, so its keyword data is missing. It is the strongest genuine competitor, so that export is the biggest remaining gap.\n'
     '• PAA/question data is harvested from live Google autocomplete (the same source AnswerThePublic uses). It is real, but it is autocomplete, not a scrape of the PAA box itself.\n'
     '• Backlinks: referring-domain counts, DR and anchor text are NOT included — those need a paid backlink index. What is included is outbound-link footprint evidence.',TB,RED,92)

# ================= 2. FINDINGS =================
ws=wb.create_sheet('FINDINGS')
title_block(ws,'Competitor Audit & Gap Analysis','Page counts from each site\'s own sitemap_index.xml. Content depth from parsing 10 head-to-head pages. Trends from your Ahrefs history exports.',8)
r=4
ws.cell(r,1,'A. WHAT THESE SIX SITES ACTUALLY ARE').font=H2; r+=2
cols=['Site','Sitemap URLs','Measurement pages','Off-niche filler','Filler %','Ahrefs peak (total kw)','Ahrefs now (total kw)','Change since peak']
hdr(ws,r,cols,[24,13,17,15,10,20,19,16]); hr=r; r+=1
sites=[('sizedimension.com',132,99,10,'9%','no file provided','no file provided','n/a'),
       ('measureszone.com',48,30,13,'30%','12 (14 Nov 26)','10','-17%'),
       ('smartinches.com',123,56,66,'54%','83 kw export','44 still ranking','39 kw LOST'),
       ('feet2inches.com',312,124,183,'59%','682 (10 Jun 26)','173','-75%'),
       ('magazineaura.com',587,121,456,'79%','332 (22 Sep 26)','101','-70%'),
       ('measuralogic.com',481,36,436,'92%','282 (04 Sep 26)','130','-54%')]
for s in sites:
    for i,v in enumerate(s,1):
        c=ws.cell(r,i,v); c.font=TBB if i==1 else TB; c.alignment=TOP if i==1 else CTR; c.border=BD
        if i==5:
            p=int(str(v).rstrip('%')) if str(v).rstrip('%').isdigit() else 0
            c.fill=GRN if p<35 else (YEL if p<60 else RED)
    ws.row_dimensions[r].height=16; r+=1
ws.auto_filter.ref=f"A{hr}:H{r-1}"
r+=1
ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=8)
ws.cell(r,1,'READ: measuralogic (92% filler) and magazineaura (79%) are guest-post marketplaces with a measurement veneer — not real competitors. '
       'Only sizedimension (9% filler) is a genuine measurement site, and it has no Ahrefs file here. Every site with data has lost 54–75% of its visible '
       'keywords since mid-2026, while their top-3 counts hit new highs — the long tail is being wiped out and a small core is consolidating.').font=TB
ws.cell(r,1).alignment=TOPL; ws.row_dimensions[r].height=46; [ws.cell(r,c).fill.__class__ for c in range(1,9)]
for c in range(1,9): ws.cell(r,c).fill=YEL
r+=3
ws.cell(r,1,'B. THEY COPY EACH OTHER').font=H2; r+=2
ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=8)
ws.cell(r,1,'62 measurement keywords appear on two or more of these sites with near-identical slugs. "9-inches" exists on five of six. '
       '"pringles-can-dimensions" on four. Several sites cannibalise themselves — magazineaura runs both /6-inches and /6-inches-long for one intent. '
       'There is no differentiated competitor to beat, only a template to beat.').font=TB
ws.cell(r,1).alignment=TOPL; ws.row_dimensions[r].height=36; r+=2
cols=['Contested keyword','Sites with a page','Most contested cluster']
hdr(ws,r,cols,[34,18,30]); r+=1
cont=[('9-inches',5,'C1 Length'),('pringles-can-dimensions',4,'C3 Specs'),('6-inches / 10-inches / 12-inches',4,'C1 Length'),
      ('3-inches / 5-inches / 7-inches',4,'C1 Length'),('coke-can-dimensions',3,'C3 Specs'),('red-bull-can-dimensions',3,'C3 Specs'),
      ('pokemon-card-dimensions',3,'C3 Specs'),('dollar-bill-dimensions',3,'C3 Specs'),('how-long-until-2-pm',3,'C5 Time'),
      ('king-size-bed-dimensions',3,'C4 Home')]
for s in cont:
    for i,v in enumerate(s,1):
        c=ws.cell(r,i,v); c.font=TB; c.alignment=TOP if i!=2 else CTR; c.border=BD
    r+=1
r+=2
ws.cell(r,1,'C. THE TEN CONTENT GAPS (measured, not guessed)').font=H2; r+=2
cols=['#','Gap','Evidence','Severity']
hdr(ws,r,cols,[5,36,74,12]); r+=1
gaps=[(1,'No tools. None.','0 of 10 audited pages had a working calculator, converter or countdown. sizedimension\'s "How Long Until 2:30 PM" is 3,830 words of static prose with no countdown on it. The only form field on any page was the site search box.','CRITICAL'),
(2,'Facts contradict each other','8.4 oz Red Bull height: feet2inches says 4.75 in (121 mm), magazineaura 5.3 in, sizedimension ~4.3 in. Retailer specs put it near 5.3 in, so feet2inches is plainly wrong. None cites a source.','CRITICAL'),
(3,'No FAQ or tool schema','9 of 10 pages ship only boilerplate Article + Breadcrumb + WebSite markup. One page had FAQPage. Nobody has HowTo, SoftwareApplication, WebApplication, Dataset or QAPage — yet People Also Ask appears on 78 of 83 SERPs (94%).','CRITICAL'),
(4,'Zero sourcing','No manufacturer spec sheets, no standards bodies, no retailer citations, no methodology. In a niche entirely about factual precision, nobody shows their work. AI Overview appears on 45 of 83 SERPs (54%) and rewards citable sources.','CRITICAL'),
(5,'Word bloat, buried answer','3,000–5,075 words to say "6 inches is 15.24 cm". No answer-first block, no summary table above the fold. sizedimension\'s Red Bull page runs 5,075 words and 9 tables for a two-number question.','HIGH'),
(6,'US-only, imperial-first','Every site leads with inches and US products. No metric-first presentation, no UK/EU/AU paper, bedding or packaging sizes. An entire Commonwealth and European audience is unserved.','HIGH'),
(7,'Generic stock imagery','10–21 images per page, none showing a real object beside a ruler or coin. No scale reference anywhere, so the images prove nothing. Image pack shows on 8 SERPs and Thumbnail on 28 — winnable with real photography.','HIGH'),
(8,'Nothing downloadable','No printable rulers, no PDF size charts, no embeddable widgets. Nothing another site would want to link to on merit — which is exactly why they all buy links instead.','HIGH'),
(9,'No task-based intent','Everything is "how big is a number". Nobody covers the actual job: will this fit my cup holder, my carry-on, my shelf, my letterbox. A whole commercial-intent cluster is empty.','OPEN LANE'),
(10,'No AI-search readiness','No llms.txt, no answer-first extractable blocks, no cited claims. The real SERP winner for countdown queries is inchcalculator.com (live tools) — and none of your six rank there at all.','OPEN LANE')]
for g in gaps:
    for i,v in enumerate(g,1):
        c=ws.cell(r,i,v); c.font=TB; c.alignment=CTR if i in(1,4) else TOP; c.border=BD
        if i==4: c.fill=RED if v=='CRITICAL' else (ORG if v=='HIGH' else GRN)
    ws.row_dimensions[r].height=48; r+=1
r+=2
ws.cell(r,1,'D. BACKLINK FOOTPRINT').font=H2; r+=2
cols=['Finding','Evidence','What it means for you']
hdr(ws,r,cols,[26,62,44]); r+=1
bl=[('All six sell guest posts','sizedimension\'s Write For Us page openly invites business, technology, education, health, lifestyle and travel submissions on a measurement site.','That is a paid-link marketplace. It explains the 74% filler and it is why their authority is rented, not earned.'),
('Self-built Web 2.0 links','feet2inches links out to medium.com 23x, scoop.it 11x, plurk 11x, flipboard 11x, quora 11x and reddit 11x in a 12-post sample. magazineaura shows the same pattern.','A social-bookmarking link scheme, not editorial coverage. Do not replicate it — it is what is decaying.'),
('Spam adjacency','Outbound links go to casino operators (shbet800.com) and Instagram follower shops (buzzoid.com, twicsy.com) — paying clients.','Being linked from that neighbourhood is a liability. Their link equity is fragile.'),
('Network footprint','measureszone links to measurescrafted.com. The six share slug patterns, titles and structure closely enough to suggest shared ownership or a shared content supplier.','You are competing with one template, not six strategies. Beat the template once.'),
('measureszone is cleanest','24 of 25 outbound links in its sample go to Wikipedia. Low-risk profile — but only 48 pages and 10 ranking keywords.','No authority to defend its cluster. Easiest to outrank.'),
('Your link strategy','Earn links with assets they structurally cannot make: the 1:1 on-screen ruler, embeddable converter widgets, printable PDF rulers, the sourced spec database.','One genuinely useful tool out-earns a hundred bought posts, and it compounds while their bought links decay.')]
for b in bl:
    for i,v in enumerate(b,1):
        c=ws.cell(r,i,v); c.font=TBB if i==1 else TB; c.alignment=TOP; c.border=BD
    ws.row_dimensions[r].height=44; r+=1
r+=1
ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=3)
ws.cell(r,1,'NOT VERIFIED: referring domain counts, Domain Rating, anchor-text distribution, link velocity and lost links. Those need Ahrefs/Semrush/DataForSEO backlink data, which was not in the files provided.').font=TB
ws.cell(r,1).alignment=TOPL; ws.row_dimensions[r].height=28
for c in range(1,4): ws.cell(r,c).fill=RED
r+=3
ws.cell(r,1,'E. YOUR EIGHT UNIQUE ANGLES').font=H2; r+=2
cols=['#','Angle','What it is','Why they cannot copy it quickly']
hdr(ws,r,cols,[5,30,62,44]); r+=1
ang=[(1,'True 1:1 on-screen rendering','A calibration step (lay a bank card on screen, drag to match) stores the viewer\'s pixel density, then every length page renders the real measurement at actual size on their own display.','Requires engineering none of them do. It answers "how big is X" better than any object list, and it is the natural link magnet.'),
(2,'Sourced spec database','Every dimension carries its source: manufacturer spec, standards body, retailer listing, or our own caliper measurement with a photo. Published source hierarchy and a visible "last verified" date.','They would have to re-measure and re-source 30+ existing posts. It directly exploits their Red Bull contradiction.'),
(3,'Tool first, prose second','Every countdown and conversion page opens with the working widget and a one-line answer, then supporting detail.','Their whole content model is word count. Reversing it means rewriting everything.'),
(4,'Metric-first, imperial toggle','Default to cm/mm/metres with a persistent unit switch, and cover UK/EU/AU sizes for bedding, paper and packaging.','Six US-centric sites have left the entire metric world open. Changing default units means rebuilding every page.'),
(5,'Real photos with scale object','Every comparison photo includes a coin or card in frame as scale reference, shot in-house.','Requires actually owning and photographing the objects. Their stock imagery proves nothing.'),
(6,'Printable 1:1 PDF assets','Printable inch/cm/mm rulers, bolt and drill gauges, card-sleeve templates, with a print-calibration check square.','Needs real print-scale testing. These are the natural link and share magnets this niche has never produced.'),
(7,'Will-it-fit decision tool','Pick an object, pick a space (cup holder, carry-on, letterbox, shelf), get a verdict with clearance in mm.','Only possible on top of a consistent spec database. Task intent, commercial adjacency, and an empty SERP.'),
(8,'Embeddable widgets','Converter and countdown widgets other sites can embed with attribution.','This is how you earn editorial links on merit instead of buying guest posts.')]
for a in ang:
    for i,v in enumerate(a,1):
        c=ws.cell(r,i,v); c.font=TBB if i==2 else TB; c.alignment=CTR if i==1 else TOP; c.border=BD
    ws.row_dimensions[r].height=46; r+=1
ws.freeze_panes='A4'

# ================= 3. KEYWORD BANK =================
ws=wb.create_sheet('KEYWORD BANK')
title_block(ws,'Keyword Bank — Real Ahrefs Data','All 83 keywords from the smartinches.com export. Volume and KD are Ahrefs figures. "LOST" means it ranked at the previous crawl and no longer does — those are the easiest wins.',10)
cols=['Keyword','Volume','KD','Status','Current pos','Previous pos','In AI Overview','PAA on SERP','Competitor URL','Targeted by roadmap page']
hdr(ws,4,cols,[40,9,7,10,11,12,13,11,44,42]); 
# map keyword -> topic
kmap={}
for t in T:
    allk=[t[6]]+list(t[8])
    for k in allk: kmap.setdefault(k.lower(),f"#{t[0]} {t[3]}")
r=5
for o in sorted(AH,key=lambda x:-iv(x['vol'])):
    st='LOST' if (not o['cur'] and o['prev']) else ('RANKING' if o['cur'] else 'n/a')
    vals=[o['kw'],iv(o['vol']),iv(o['kd']),st,o['cur'] or '—',o['prev'] or '—',
          'Yes' if 'AI Over' in (o['kind'] or o['pkind'] or '') else '',
          'Yes' if 'People also ask' in (o['serp'] or '') else '',
          (o['url'] or '').replace('https://smartinches.com','') or '—',
          kmap.get(o['kw'].lower(),'— not targeted —')]
    for i,v in enumerate(vals,1):
        c=ws.cell(r,i,v); c.font=TB; c.alignment=TOP if i in(1,9,10) else CTR; c.border=BD
        if i==2: c.number_format='#,##0'
        if i==4: c.fill=RED if v=='LOST' else GRN
        if i==10 and v=='— not targeted —': c.fill=YEL
    r+=1
last=r-1
r+=1
ws.cell(r,1,'TOTALS').font=TBB
ws.cell(r,2,f'=SUM(B5:B{last})').font=TBB; ws.cell(r,2).number_format='#,##0'
ws.cell(r,4,f'=COUNTIF(D5:D{last},"LOST")&" lost"').font=TBB
ws.cell(r,10,f'=COUNTIF(J5:J{last},"— not targeted —")&" keywords not yet covered"').font=TBB
ws.auto_filter.ref=f"A4:J{last}"
ws.freeze_panes='B5'

# ================= 4. ROADMAP =================
ws=wb.create_sheet('ROADMAP')
title_block(ws,'Content Roadmap — 67 Pages, 6 Phases, Zero Overlap','Phases are ordered by real search volume and competitor weakness. Title length is a live formula — it must stay under 60. Yellow columns are for you to fill in.',14)
cols=['ID','Phase','Cluster','Page type','Topic / Title (under 60 chars)','Chars','URL slug','Primary keyword','Volume','KD','Competitor position','Priority','Status','Published URL']
hdr(ws,4,cols,[5,7,12,10,52,7,34,30,9,7,34,9,13,26])
r=5
PRI={}
for t in T:
    tid,ph,cl,ti,slug,typ,pk,seed,sec,cover,gap,angle,vis,schema,lc,lx=t
    o=AKW.get(pk.lower())
    matched=[AKW[k.lower()] for k in [pk]+list(sec) if k.lower() in AKW]
    if not o and matched: o=max(matched,key=lambda x:iv(x['vol']))
    kd=iv(o['kd']) if o else None
    allv=sum(iv(m['vol']) for m in matched)
    if o:
        if not o['cur'] and o['prev']: comp=f"smartinches LOST it (was #{o['prev']})"
        elif o['cur']: comp=f"smartinches ranks #{o['cur']}"
        else: comp='—'
    else: comp='No Ahrefs data — scored on coverage'
    pri='P1' if (ph==1 or allv>=1500) else ('P2' if allv>=400 else 'P3')
    PRI[tid]=pri
    vals=[tid,f'P{ph}',cl,typ,ti,f'=LEN(E{r})',slug,pk,
          allv if allv else 'n/a',kd if kd is not None else 'n/a',comp,pri,'Not started','']
    for i,v in enumerate(vals,1):
        c=ws.cell(r,i,v); c.font=TB
        c.alignment=TOP if i in(5,7,8,11) else CTR; c.border=BD
        if i==2: c.fill=PH[ph]; c.font=TBB
        if i==9 and isinstance(v,int): c.number_format='#,##0'
        if i==9 and v=='n/a': c.font=SM
        if i==12: c.fill=RED if v=='P1' else (ORG if v=='P2' else LGREY); c.font=TBB
        if i in(13,14): c.fill=YEL
        if i==6: c.number_format='0'
    ws.row_dimensions[r].height=28; r+=1
last=r-1
r+=1
ws.cell(r,5,'Longest title (must be < 60):').font=TBB
ws.cell(r,6,f'=MAX(F5:F{last})').font=TBB
ws.cell(r,8,'Total verified volume targeted:').font=TBB; ws.cell(r,8).alignment=TOPL
ws.cell(r,9,f'=SUMIF(I5:I{last},">0")').font=TBB; ws.cell(r,9).number_format='#,##0'
ws.cell(r,13,f'=COUNTIF(M5:M{last},"Published")&" of {len(T)} published"').font=TBB
ws.auto_filter.ref=f"A4:N{last}"
ws.freeze_panes='E5'

# ================= 5. TOPIC BRIEFS =================
ws=wb.create_sheet('TOPIC BRIEFS')
title_block(ws,'Topic Briefs — Full Brief Per Page','One row per page. Match the ID to the ROADMAP tab. Secondary keywords marked (vol) have verified Ahrefs volume.',9)
cols=['ID','Title','Secondary keywords','What the page must cover','Gap it closes','Unique angle','Visuals needed','Schema','Word count guide']
hdr(ws,4,cols,[5,40,38,60,52,52,38,22,13])
r=5
for t in T:
    tid,ph,cl,ti,slug,typ,pk,seed,sec,cover,gap,angle,vis,schema,lc,lx=t
    secs=[]
    for k in sec:
        o=AKW.get(k.lower())
        secs.append(f"{k}  ({iv(o['vol']):,}/mo, KD {iv(o['kd'])})" if o else k)
    wc='800–1,200 (tool page: widget first)' if typ=='Tool' else ('600–900 (hub, mostly links)' if typ=='Hub' else '1,200–1,800 answer-first')
    vals=[tid,ti,'\n'.join('• '+s for s in secs),'\n'.join(f'{i}. {c}' for i,c in enumerate(cover,1)),
          gap,angle,'\n'.join('• '+v for v in vis),schema,wc]
    for i,v in enumerate(vals,1):
        c=ws.cell(r,i,v); c.font=TB; c.alignment=CTR if i==1 else TOP; c.border=BD
        if i==2: c.font=TBB
        if i==6: c.fill=GRN
        if i==5: c.fill=RED
    ws.row_dimensions[r].height=118; r+=1
ws.auto_filter.ref=f"A4:I{r-1}"
ws.freeze_panes='C5'

# ================= 6. PAA + QUESTIONS =================
ws=wb.create_sheet('PAA + QUESTIONS')
title_block(ws,'People Also Ask & AnswerThePublic Research','Harvested live from Google autocomplete (the same source AnswerThePublic uses) on 29 Nov 2026 — 2,093 suggestions across 65 seeds. "PAA on SERP" from the Ahrefs export.',8)
cols=['ID','Title','Seed queried','PAA on SERP?','Question-form queries to answer as H2/FAQ','Long-tail modifiers to work in','Qs found','Mods found']
hdr(ws,4,cols,[5,40,28,11,72,54,9,9])
r=5
for t in T:
    tid,ph,cl,ti,slug,typ,pk,seed,sec,cover,gap,angle,vis,schema,lc,lx=t
    qs=paa(seed); ms=mods(seed)
    o=AKW.get(pk.lower())
    onserp='Yes' if (o and 'People also ask' in (o['serp'] or '')) else ('—' if o else 'no data')
    vals=[tid,ti,seed,onserp,
          '\n'.join('? '+q for q in qs[:16]) or '(no question-form suggestions returned)',
          '\n'.join('• '+m for m in ms[:12]) or '(none)',len(qs),len(ms)]
    for i,v in enumerate(vals,1):
        c=ws.cell(r,i,v); c.font=TB; c.alignment=CTR if i in(1,4,7,8) else TOP; c.border=BD
        if i==2: c.font=TBB
        if i==4 and v=='Yes': c.fill=GRN
        if i==5: c.fill=LGREY
    ws.row_dimensions[r].height=130; r+=1
ws.auto_filter.ref=f"A4:H{r-1}"
ws.freeze_panes='C5'

# ================= 7. LINKING MAP =================
ws=wb.create_sheet('LINKING MAP')
title_block(ws,'Internal & Cross-Cluster Linking Plan','Hub-and-spoke within each cluster, plus editorially justified cross-cluster links. Max 6–8 body links per page.',7)
cols=['From ID','From page','From cluster','Link type','Links to','Why this link earns its place','Anchor guidance']
hdr(ws,4,cols,[8,42,12,16,52,50,30])
r=5
for t in T:
    tid,ph,cl,ti,slug,typ,pk,seed,sec,cover,gap,angle,vis,schema,lc,lx=t
    rows=[('Same cluster',lc,'Hub and sequential neighbours — builds a crawlable chain without link spam.','Exact page name or the measurement value'),
          ('Cross cluster',lx,'Answers the reader\'s next question: the tool they need, the spec you cited, or the decision it feeds.','Descriptive, never "click here"')]
    for lt,tgt,why,anc in rows:
        vals=[tid,ti,cl,lt,tgt,why,anc]
        for i,v in enumerate(vals,1):
            c=ws.cell(r,i,v); c.font=TB; c.alignment=CTR if i in(1,) else TOP; c.border=BD
            if i==2: c.font=TBB
            if i==4: c.fill=GRN if lt=='Same cluster' else ORG
        ws.row_dimensions[r].height=34; r+=1
last=r-1
r+=1
ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=7)
ws.cell(r,1,'REQUIRED EVERYWHERE: every /specs/ page must link to /tools/how-we-measure/ (that is what makes a number a sourced claim), and every '
       '/length/ page must link to /tools/actual-size-ruler/ (the "see this at actual size" call). Those two links are what make the site different from the six competitors.').font=TBB
ws.cell(r,1).alignment=TOPL; ws.row_dimensions[r].height=34
for c in range(1,8): ws.cell(r,c).fill=YEL
ws.auto_filter.ref=f"A4:G{last}"
ws.freeze_panes='B5'

# ================= 8. CLUSTER SUMMARY =================
ws=wb.create_sheet('CLUSTER SUMMARY')
title_block(ws,'Cluster Architecture & Anti-Cannibalisation Rules','Nine clusters. The "never targets" column is what keeps pages from competing with each other.',7)
r=4
cols=['Cluster','Hub URL','Owns this intent','Never targets','Pages','Verified volume','Why this cluster matters']
hdr(ws,r,cols,[16,20,38,38,8,14,54]); hr=r; r+=1
import collections
cv=collections.defaultdict(int); cc=collections.Counter()
for t in T:
    cc[t[2]]+=1
    cv[t[2]]+=sum(iv(AKW[k.lower()]["vol"]) for k in [t[6]]+list(t[8]) if k.lower() in AKW)
CL=[('C1 Length','/length/','"how long / how big is X [unit]"','"X to Y" conversions; "[object] dimensions"','The most contested cluster. 2mm alone is 4,300/mo at KD 0 and 4cm (2,000/mo) was just dropped by smartinches.'),
('C2 Convert','/convert/','"X to Y", converter, conversion chart','"how big is X" visual queries','Two competitors have converter slugs with no converter behind them. Pure tool play.'),
('C3 Specs','/specs/','"[product] dimensions / size / height / circumference"','Generic length values','Where the factual contradictions are. Coke can alone is 2,350/mo across 9 keywords, all KD 0–2.'),
('C4 Home','/home-sizes/','Bed, bedding, appliance and room sizes','Packaged-product specs (that is C3)','UK vs US King confusion is a real, costly error no competitor fixes.'),
('C5 Time','/time/','"how long until", "what time was it"','Duration unit conversion','23,900/mo at KD 0. sizedimension has 44 static pages and no countdown; smartinches ranked 32 keywords and lost most.'),
('C6 Weight','/weight/','"how heavy is X", "how much is X oz"','Length and distance','The single biggest find: the 2 oz family is 16,100/mo at KD 0–3 and nobody disambiguates weight from fluid ounces.'),
('C7 Area','/area/','Acres, hectares, pitch and field sizes','Linear length','"A football field" is the most-repeated unit in the niche and every competitor gets it wrong.'),
('C8 Fit','/fit/','"will it fit", size limits, allowances','Raw dimensions without a decision','Completely empty SERPs. Task intent and commercial adjacency, built on top of C3.'),
('C9 Tools','/tools/','Rulers, printables, methodology','Keyword-led informational queries','These are the differentiators and the link magnets. Build them first.')]
for c0,hub,owns,never,why in CL:
    vals=[c0,hub,owns,never,cc.get(c0,0),cv.get(c0,0) or 'n/a',why]
    for i,v in enumerate(vals,1):
        c=ws.cell(r,i,v); c.font=TBB if i==1 else TB; c.alignment=CTR if i in(5,6) else TOP; c.border=BD
        if i==6 and isinstance(v,int): c.number_format='#,##0'
    ws.row_dimensions[r].height=42; r+=1
tr=r
ws.cell(r,1,'TOTAL').font=TBB
ws.cell(r,5,f'=SUM(E{hr+1}:E{r-1})').font=TBB
ws.cell(r,6,f'=SUMIF(F{hr+1}:F{r-1},">0")').font=TBB; ws.cell(r,6).number_format='#,##0'
r+=3
ws.cell(r,1,'THE SEVEN ANTI-CANNIBALISATION RULES').font=H2; r+=2
rules=[('RULE 1','One URL per measurement value, ever. /length/6-inches/ is canonical and absorbs "6 inches long", "how big is 6 inches" and "things that are 6 inches" as H2 sections. Never create a second URL for a phrasing variant.'),
('RULE 2','Intent owns the page type. A visual query goes to C1. A conversion goes to C2. An object spec goes to C3. A C1 page may mention a Red Bull can as an example but must never target "red bull can dimensions".'),
('RULE 3','One primary keyword per page. Secondaries must be sub-intents of the primary, not standalone head terms. If a secondary could carry its own page, it gets one — in a different cluster.'),
('RULE 4','Hubs rank for the category, never a value. /length/ targets "visual length guide", not "6 inches". Hubs link to every spoke; spokes link back via breadcrumb.'),
('RULE 5','Sequential neighbours only. Each C1 and C5 page carries prev/next to its immediate neighbours (6 inches to 5 and 7 inches). Crawlable chain, no link spam.'),
('RULE 6','Cross-cluster links must earn their place. Maximum 6–8 body links. Each must answer the next real question, not list siblings.'),
('RULE 7','Every C3 page cites /tools/how-we-measure/. One methodology page linked from every spec page is what turns a number into a sourced claim — and it is the single thing no competitor has.')]
for k,v in rules:
    ws.cell(r,1,k).font=Font(name=F,size=9,bold=True,color='2E5C8A'); ws.cell(r,1).alignment=TOP
    ws.merge_cells(start_row=r,start_column=2,end_row=r,end_column=7)
    ws.cell(r,2,v).font=TB; ws.cell(r,2).alignment=TOPL
    ws.row_dimensions[r].height=32
    for cc2 in range(1,8): ws.cell(r,cc2).border=BD
    r+=1
ws.freeze_panes='A4'

for s in wb: s.sheet_view.showGridLines=False
wb.save('Measurement-Site-Roadmap.xlsx')
print('saved. sheets:',wb.sheetnames)
