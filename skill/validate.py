import sys, re, itertools, collections
sys.path.insert(0,'/home/claude/skill')
import catalog, rules, pages
R=rules.R
CTX=[catalog.Ctx("F",2),catalog.Ctx("F",3),catalog.Ctx("F",4,"Gondor"),catalog.Ctx("F",4,"Rohan"),
     catalog.Ctx("S",2),catalog.Ctx("S",3,"Hexenkoenig"),catalog.Ctx("S",3,"Saruman"),catalog.Ctx("S",4,"Hexenkoenig"),catalog.Ctx("S",4,"Saruman")]
FORBID=["Zielregion","Startregion","Würfelergebnis","Ausgangsregion","Zielfeld"]
issues=collections.defaultdict(list)
def bad(k,msg): issues[k].append(msg)
stats={}
allnotes=[]
layouts={}
for c in CTX:
    N,E0=catalog.build(c); E=catalog.ends(c)
    tag=c.key
    # Ziele prüfen
    used_rules=set(); reach=set(); 
    def tgt_ok(t,src):
        if t.startswith("X:"):
            if t[2:] not in R: bad("Ziel",f"{tag}: {src} -> unbekannte Regel {t}")
            else: used_rules.add(t[2:])
            return
        if t.startswith("E:"):
            if t[2:] not in E: bad("Ziel",f"{tag}: {src} -> unbekanntes Ende {t}")
            return
        if t=="FIN": return
        if t not in N: bad("Ziel",f"{tag}: {src} -> unbekannter Knoten {t}")
    for i,n in N.items():
        labs=[x['l'] for x in n['opts']]
        if len(labs)<2: bad("Optionen",f"{tag}:{i} weniger als 2 Optionen")
        if len(set(labs))!=len(labs): bad("Optionen",f"{tag}:{i} doppelte Labels")
        if not n['q'].rstrip().endswith("?") and not n['q'].rstrip().endswith("Wie weiter?"): bad("Frage",f"{tag}:{i} endet nicht mit ?: {n['q']}")
        if n['q'].count("?")>1: bad("Frage",f"{tag}:{i} zweistufig: {n['q']}")
        for x in n['opts']:
            tgt_ok(x['to'],f"{i}[{x['l']}]")
            if "(" in x['l'] and x['l']!="Normale Grenze (weiße Linie/Fluss)": bad("Label",f"{tag}:{i} Klammer in Label: {x['l']}")
            for _n in (x['note'] if isinstance(x['note'],list) else [x['note']] if x['note'] else []): allnotes.append((tag,i,_n))
        txt=n['q']+" "+" ".join(labs)
        for w in FORBID:
            if w.lower() in txt.lower(): bad("Begriffe",f"{tag}:{i} verbotener Begriff {w}")
        free=i.startswith(("J","PO","K","PH","FO","EL","PA","VF","WG","FJ","FM","P1","PV"))
        if c.F and (not free) and re.search(r"Nazgûl|Schergen?\b",txt) : bad("Begriffe",f"{tag}:{i} Schatten-Begriff bei Freien Völkern: {txt[:90]}")
        if (not c.F) and (not free) and re.search(r"Gefährte",txt): bad("Begriffe",f"{tag}:{i} FV-Begriff beim Schatten: {txt[:90]}")
        if (not c.F) and (not free) and re.search(r"Anführer",txt.replace("Armee mit Anführer bewegt sich/greift an","")): bad("Begriffe",f"{tag}:{i} 'Anführer' beim Schatten: {txt[:90]}")
    # Erreichbarkeit/Zyklen
    seen=set(); stack=[]
    sys.setrecursionlimit(10000)
    def dfs(i,path):
        if i in path: bad("Zyklus",f"{tag}: Zyklus bei {i}"); return
        if i in seen: return
        seen.add(i)
        n=N[i]
        for x in n['opts']:
            t=x['to']
            if x.get('back'):
                if t not in path+[i]: bad("Zyklus",f"{tag}: back-Kante {i}->{t} führt nicht zu Vorfahr")
                continue
            if t in N: dfs(t,path+[i])
    dfs("MENU",[])
    un=[i for i in N if i not in seen]
    for i in un: bad("Unerreichbar",f"{tag}: {i}")
    # Pfade zählen (DP)
    memo={}
    def cnt(i):
        if i in memo: return memo[i]
        s=0
        for x in N[i]['opts']:
            if x.get('back'): continue
            s+= cnt(x['to']) if x['to'] in N else 1
        memo[i]=s; return s
    depth={}
    def dep(i):
        if i in depth: return depth[i]
        m=0
        for x in N[i]['opts']:
            if x.get('back'): continue
            m=max(m,1+(dep(x['to']) if x['to'] in N else 0))
        depth[i]=m; return m
    stats[tag]=dict(knoten=len(N),pfade=cnt("MENU"),tiefe=dep("MENU"),
        widget=sum(1 for i,n in N.items() if catalog.ui_of(i,n)=='widget'),overlay=sum(1 for i,n in N.items() if catalog.ui_of(i,n)=='overlay'),regeln=len(used_rules))
    layouts[tag]={i:[x['l'] for x in n['opts']] for i,n in N.items()}
    for k,v in E.items():
        for nt in v: allnotes.append((tag,"END:"+k,nt))
# Kartenregeln: Markierung muss im Kartentext stehen
for k,v in R.items():
    if v.get('karte') and not any(v['karte']['mark'] in l for l in v['karte']['lines']): bad("Karte",f"Regel {k}: Markierung nicht im Kartentext")
import cards
for p in cards.check(): bad("Karten",p)
# Regelanker
for k,v in R.items():
    for a in v['anchors']:
        if not pages.find(v['page'],a): bad("Anker",f"Regel {k} S.{v['page']}: {a[:60]}")
seen_notes=set()
for tag,i,nt in allnotes:
    if nt.get('p') is None: continue
    key=(nt['p'],nt['a'])
    if key in seen_notes: continue
    seen_notes.add(key)
    if not pages.find(nt['p'],nt['a']): bad("Anker",f"Hinweis {tag}:{i} S.{nt['p']}: {nt['a'][:60]}")
# Konsistenz Reihenfolge über Kontexte
cons=collections.defaultdict(set)
for tag,l in layouts.items():
    for i,labs in l.items(): cons[i].add(tuple(labs))
for i,v in cons.items():
    if False: 
        # nur Unterschiede melden, die nicht nur Teilmengen sind
        bad("Konsistenz",f"{i}: {len(v)} Varianten")
used_all=set()
for c in CTX:
    N,_=catalog.build(c)
    for n in N.values():
        for x in n['opts']:
            if x['to'].startswith("X:"): used_all.add(x['to'][2:])
for k in R:
    if k not in used_all: bad("Ungenutzt",f"Regel {k}")
print("STATS"); 
for k,v in stats.items(): print(k,v)
print("ISSUES")
for k,v in issues.items():
    print(f"[{k}] {len(v)}")
    for m in v[:12]: print("  ",m)

# Startfragen: jede braucht ui; Seitenfrage muss Widget mit Rahmenfarben sein
for s in catalog.START:
    assert s["ui"] in ("widget","overlay"), s["id"]
    if s["ui"]=="overlay": assert len(s["opts"])<=4, s["id"]
seite=[s for s in catalog.START if s["id"]=="ST_SEITE"][0]
assert seite["ui"]=="widget" and all("border" in o for o in seite["opts"])
print("START ok")

SYMS=catalog.SYMBOLE
for c in CTXS if 'CTXS' in globals() else []:
    pass
