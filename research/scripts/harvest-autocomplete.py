import json,time,urllib.parse,subprocess,sys
SEEDS=json.load(open('seeds.json'))
PREF=["","what ","how ","why ","is ","does ","can ","which ","when "]
SUF=[""," vs"," in cm"," compared to"," example"]
def q(s):
    u="https://suggestqueries.google.com/complete/search?client=firefox&hl=en&gl=us&q="+urllib.parse.quote(s)
    try:
        r=subprocess.run(["curl","-sS","--max-time","12","-A","Mozilla/5.0",u],capture_output=True,text=True,timeout=15)
        d=json.loads(r.stdout)
        return d[1] if isinstance(d,list) and len(d)>1 else []
    except Exception: return []
out={}
for i,s in enumerate(SEEDS):
    got=set()
    for p in PREF:
        for sfx in ([""] if p else SUF):
            for r in q(p+s+sfx): got.add(r.lower().strip())
            time.sleep(0.12)
    out[s]=sorted(got)
    print(f"[{i+1}/{len(SEEDS)}] {s} -> {len(got)}",flush=True)
json.dump(out,open('atp.json','w'),indent=0)
print("DONE total suggestions:",sum(len(v) for v in out.values()))
