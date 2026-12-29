"""Baut die englische Fassung von web/data als web/data/en (nach gen_web.py).
Quellen: i18n/en_strings.json (DE→EN je Skill-Text), i18n/anchors_en.json (DE-Anker→EN-Seite/Anker im offiziellen EN-Regelheft),
i18n/kartenzeilen_en.json (Kartentextzeilen), i18n/karten_de_en.json (offizielle EN-Karten- und Kampfkartennamen laut Almanach),
EN-Regelheft-Text sym/ocr_en/t<n>.txt. Übersetzte Kartentexte werden mit tr=1 gekennzeichnet (Hinweis „nicht offizieller Wortlaut“)."""
import copy, glob, html, json, os, re, shutil, sys
sys.path.insert(0, "/home/claude/skill")
import aufbau, cards, excerpts, pages, rules, spielhilfe

SK = "/home/claude/skill"; I = f"{SK}/i18n"; SRC = f"{SK}/web/data"; OUT = f"{SK}/web/data/en"
ENTXT = "/home/claude/sym/ocr_en"
T = json.load(open(f"{I}/en_strings.json", encoding="utf8"))
A = json.load(open(f"{I}/anchors_en.json", encoding="utf8"))
KZ = json.load(open(f"{I}/kartenzeilen_en.json", encoding="utf8"))
KN = json.load(open(f"{I}/karten_de_en.json", encoding="utf8"))
MISS = []

def tr(s):
    if s is None or s == "": return s
    if s in T: return T[s]
    if s in KZ: return KZ[s]
    MISS.append(s); return s

CARD_SRC = ("Event card", "Minion card", "Companion card", "Combat card")
def hint(h):
    h = dict(h); de_p, de_a = h.get("p"), h.get("a")
    h["t"] = tr(h.get("t")); h["src"] = tr(h.get("src")) if h.get("src") else h.get("src")
    if de_p and de_a:
        x = A[f"{de_p}|{de_a}"]; h["p"], h["a"] = x["p"], x["a"]
    if h.get("src") and h["src"].startswith(CARD_SRC): h["tr"] = 1
    return h

def node_tr(n):
    n = dict(n); n["q"] = tr(n["q"])
    n["o"] = [[tr(o[0]), o[1]] + ([hint(o[2])] if len(o) > 2 else []) for o in n["o"]]
    return n

KAP_EN = {}
def kap_en(p):
    k = rules.kap(p)
    return tr(k) if k else k

_orig_load = pages.load
def en_load(n): return open(f"{ENTXT}/t{n}.txt", encoding="utf8").read()

def en_excerpt(page, kap, anchors, karte=None, faq=None):
    pages.load = en_load
    try:
        r = dict(page=page, kap=kap, anchors=anchors, why="")
        if karte: r["karte"] = karte
        if faq: r["faq"] = faq
        h = excerpts.build("x", r)
    finally:
        pages.load = _orig_load
    if h is None: return None
    h = re.sub(r"<style>.*?</style>", "", h, flags=re.S)
    h = trim_ctx(h)
    h = h.replace("Regelheft, Seite ", "Rulebook, page ").replace(", S. ", ", p. ").replace("Zusatz: Almanach (Roy & Ivar), Abschnitt", "Addition: Card Almanac, section")
    h = re.sub(r"section „(.*?)“", r"section “\1”", h)
    return h

SENT = re.compile(r"(?<=[.!?:])\s+(?=[A-Z“(])")
def trim_ctx(h):
    """EN-Textfassung hat lange Absätze: vor und nach der Markierung nur je einen Satz zeigen."""
    def fix(m):
        pre, mark, post = m.group(1), m.group(2), m.group(3)
        head = ""
        hm = re.match(r"(<b>.*?</b><br>)(.*)", pre, re.S)
        if hm: head, pre = hm.group(1), hm.group(2)
        ps = [x for x in SENT.split(pre.strip()) if x]; qs = [x for x in SENT.split(post.strip()) if x]
        pre2 = ("… " if len(ps) > 1 else "") + (ps[-1] + " " if ps else "")
        post2 = (" " + qs[0] if qs else "") + (" …" if len(qs) > 1 else "")
        return "[…]<br>" + head + pre2 + mark + post2 + "<br>[…]"
    return re.sub(r"\[…\]<br>(.*?)(<mark[^>]*>.*?</mark>)(.*?)<br>\[…\]", fix, h, flags=re.S)

ALM_ED = "Card Almanac v98 (Roy & Ivar, English), additional rule, not in the rulebook"
def faq_en(f):
    f = dict(f); f["edition"] = ALM_ED; f["url"] = "War of the Ring Card Almanac v98 (project file)"
    t = f.get("text", "")
    t = t.replace(" (Karte „Through a Day and a Night“ A 12: eine belagerte Armee kann die Festung nicht verlassen)", " (card “Through a Day and a Night” A 12: a besieged Army cannot leave the Stronghold)")
    t = re.sub(r"„(.*?)“", r"“\1”", t)
    f["text"] = t.replace("(Karte „Through a Day and a Night“ A 12: eine belagerte Armee kann die Festung nicht verlassen)", "(card “Through a Day and a Night” A 12: a besieged Army cannot leave the Stronghold)")
    return f

def main():
    shutil.rmtree(OUT, ignore_errors=True); os.makedirs(f"{OUT}/auszug"); os.makedirs(f"{OUT}/spielhilfe")
    # Kataloge, Karten, Kampf
    for f in glob.glob(f"{SRC}/katalog_*.json") + glob.glob(f"{SRC}/karten_*.json") + glob.glob(f"{SRC}/kampf_*.json"):
        d = json.load(open(f, encoding="utf8"))
        d["nodes"] = {k: node_tr(v) for k, v in d["nodes"].items()}
        if "ends" in d: d["ends"] = {k: [hint(h) for h in v] for k, v in d["ends"].items()}
        json.dump(d, open(f"{OUT}/{os.path.basename(f)}", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
    for f in glob.glob(f"{SRC}/runde*.json"):
        d = json.load(open(f, encoding="utf8"))
        for n in d.values():
            n["q"] = tr(n["q"])
            for o in n["opts"]:
                o["l"] = tr(o["l"])
                if o.get("wer"): o["wer"] = tr(o["wer"])
        json.dump(d, open(f"{OUT}/{os.path.basename(f)}", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
    # Regeln und Auszüge
    RG = json.load(open(f"{SRC}/regeln.json", encoding="utf8")); RE = {}; nofx = []
    for rid, r in rules.R.items():
        x = dict(RG.get(rid, {})); x["why"] = tr(r["why"]); x["kap"] = tr(r["kap"]) if not r["kap"].startswith("Almanach") else tr(r["kap"])
        anchors = []; page = r["page"]
        if r["anchors"]:
            m = A[f"{r['page']}|{r['anchors'][0]}"]; page = m["p"]; anchors = [m["a"]]
        x["page"] = page; x["anchors"] = anchors
        for drop in ("karte", "faq"): x.pop(drop, None)
        karte = None
        if r.get("karte"):
            k = r["karte"]; lines = [KZ.get(l) or tr(l) for l in k["lines"]]
            mark = next((KZ.get(l) or tr(l) for l in k["lines"] if k["mark"] in l), lines[0])
            karte = dict(quelle=tr(k["quelle"]), lines=lines, mark=mark)
        faq = faq_en(r["faq"]) if r.get("faq") else None
        h = en_excerpt(page, kap_en(page) if anchors else x["kap"], anchors, karte, faq)
        if h is None: nofx.append(rid)
        else: open(f"{OUT}/auszug/{rid}.html", "w", encoding="utf8").write(h)
        if karte: x["tr"] = 1
        if faq: x["faq"] = faq
        RE[rid] = x
    json.dump(RE, open(f"{OUT}/regeln.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
    # Enden-Auszüge
    EX = {}
    for k, m in A.items():
        key = f"{m['p']}|{m['a']}"
        if key not in EX:
            h = en_excerpt(m["p"], kap_en(m["p"]), [m["a"]])
            if h is None: nofx.append(key)
            else: EX[key] = h
    json.dump(EX, open(f"{OUT}/enden.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
    # Spielhilfe
    for k in spielhilfe.REIHENFOLGE:
        open(f"{OUT}/spielhilfe/{k}.html", "w", encoding="utf8").write(hilfe_en(k))
    # Manifest
    M = json.load(open(f"{SRC}/manifest.json", encoding="utf8"))
    M["modus"] = dict(q=tr(M["modus"]["q"]), o=[tr(x) for x in M["modus"]["o"]])
    M["spieler"] = dict(q=tr(M["spieler"]["q"]), o=[tr(x) for x in M["spieler"]["o"]])
    M["startq"] = tr(M["startq"]); M["hinweis_spielhilfe"] = tr(M["hinweis_spielhilfe"])
    M["start"] = {n: [[tr(l), key] for l, key in v] for n, v in M["start"].items()}
    M["hilfe"] = [[tr(l), k] for l, k in M["hilfe"]]
    M["aufbau"] = {n: [dict(t=tr(s["t"]), q=tr(s["q"])) for s in st] for n, st in M["aufbau"].items()}
    M["img"] = {s: {tr(l): f for l, f in m.items()} for s, m in M["img"].items()}
    M["lang"] = "en"
    json.dump(M, open(f"{OUT}/manifest.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
    miss = sorted(set(MISS))
    n = sum(len(fs) for _, _, fs in os.walk(OUT))
    print(f"EN: {n} Dateien | fehlende Übersetzungen {len(miss)} | Auszüge ohne Anker {len(nofx)} {nofx[:5]}")
    for s in miss[:10]: print("  FEHLT:", s[:100])
    return not miss and not nofx

REG={'Erebor':'Erebor','Ered Luin':'Ered Luin','Eisenberge':'Iron Hills','Graue Anfurten':'Grey Havens','Bruchtal':'Rivendell','Waldlandreich':'Woodland Realm','Lórien':'Lórien','Minas Tirith':'Minas Tirith','Dol Amroth':'Dol Amroth','Osgiliath':'Osgiliath','Pelargir':'Pelargir','Bree':'Bree','Carrock':'Carrock','Thal':'Dale','Nordhöhen':'North Downs','Auenland':'The Shire','Edoras':'Edoras','Furten des Isen':'Fords of Isen','Helms Klamm':'Helm’s Deep','Orthanc':'Orthanc','Nördliches Dunland':'North Dunland','Südliches Dunland':'South Dunland','Barad-Dûr':'Barad-Dûr','Dol Guldur':'Dol Guldur','Gorgoroth':'Gorgoroth','Minas Morgul':'Minas Morgul','Moria':'Moria','Gundabadberg':'Mount Gundabad','Nurn':'Nurn','Morannon':'Morannon','Weit-Harad':'Far Harad','Nah-Harad':'Near Harad','Nördliches Rhûn':'North Rhûn','Südliches Rhûn':'South Rhûn','Umbar':'Umbar'}
TYP = {"Charakter": "Character", "Armee": "Army", "Rekrutierung": "Muster"}
SP_EN = {"B": "both", "G": "Gondor", "R": "Rohan", "H": "Witch-king", "Sa": "Saruman"}
STYLE_CLASS = "x"
def hilfe_en(k):
    e = html.escape
    if k in spielhilfe.UEBERSICHTEN:
        titel = tr(spielhilfe.label(k))
        if k.startswith("karten_"):
            side = k[-1]; out = []
            for d, info in cards.DECKINFO.items():
                if info["side"] != side: continue
                stapel = "Strategy cards" if any(c["typ"] != "Charakter" for c in cards.DECKS[d]) else "Character cards"
                rows = "".join(f"<tr><td>{c['n']}</td><td>{e(KN['karten'][c['title']])}<br><small>Combat: {e(KN['kampf'][c['kname']])}</small></td><td>{TYP[c['typ']]}<br><small>{SP_EN.get(c['sp'], c['sp'])}</small></td></tr>" for c in cards.DECKS[d])
                out.append(f"<h4>{stapel} ({len(cards.DECKS[d])})</h4><table><tr><th>No.</th><th>Title</th><th>Type<br><small>Player 3/4</small></th></tr>{rows}</table>")
            inhalt, quelle = "".join(out), "Card names: official English names (Card Almanac); card types: Rulebook p. 23"
        elif k == "kampfeffekte":
            out = []
            for side in "FS":
                rows = ""
                for name, ef in cards.KAMPF[side].items():
                    n = sum(1 for c in cards.alle(side) if c["kname"] == name)
                    cond = (KZ.get(ef["cond"]) or tr(ef["cond"])) if ef["cond"] else "none"
                    rows += f"<tr><td>{e(KN['kampf'][name])}</td><td>{e(cond)}</td><td>{n}</td></tr>"
                out.append(f"<h4>{'Free Peoples' if side == 'F' else 'Shadow'}</h4><table><tr><th>Effect</th><th>Play condition</th><th>Cards</th></tr>{rows}</table>")
            inhalt, quelle = "".join(out) + '<p><small>Play conditions translated from the German cards, not the official English wording.</small></p>', "Combat card effects of the Event cards; rules: Rulebook p. 29"
        elif k == "startaufstellung":
            rows = {}
            NAT = {"Zwerge": "Dwarves", "Elben": "Elves", "Gondor": "Gondor", "Der Norden": "The North", "Rohan": "Rohan", "Isengart": "Isengard", "Sauron": "Sauron", "Südländer & Ostlinge": "Southrons & Easterlings"}
            fix = lambda s: s.replace("Reguläre", "Regular").replace("Anführer", "Leader")
            for n_, reg, fig in aufbau.ARMEEN: rows.setdefault(n_, []).append(f"<tr><td>{e(REG[reg])}</td><td>{fix(fig)}</td></tr>")
            for n_, fig in aufbau.VERST: rows[n_].append(f"<tr><td><i>Reinforcements</i></td><td>{fix(fig)}</td></tr>")
            inhalt = "".join(f"<h4>{e(NAT[n_])}</h4><table>{''.join(r)}</table>" for n_, r in rows.items())
            quelle = "Rulebook Chapter III, Army Setup p. 16/17"
        return f'<div class="x"><h3>{e(titel)}</h3>{inhalt}<div class="q">Source: {e(quelle)}</div></div>'
    label, notes = spielhilfe.THEMEN[k]
    li = "".join(f"<li>{link(tr(t))}</li>" for t, p, a in notes)
    seiten = {}
    for t, p, a in notes:
        if p and a:
            m = A[f"{p}|{a}"]; seiten.setdefault(m["p"], []).append(m["a"])
    ausz = ""
    for p, anchors in seiten.items():
        h = en_excerpt(p, kap_en(p), anchors)
        ausz += re.search(r"<div>(.*)</div>", h, re.S).group(1) if h else ""
    q = ", ".join(f"p. {p}" for p in seiten) or "–"
    return f'<div class="x"><h3>{e(tr(label))}</h3><ul>{li}</ul>{ausz}<div class="q">Source: Rulebook {q}</div></div>'

def link(t):
    m = re.search(r"https://\S+", t)
    if not m: return html.escape(t)
    return html.escape(t[:m.start()]) + f'<a href="{m.group(0)}">{html.escape(m.group(0))}</a>' + html.escape(t[m.end():])

if __name__ == "__main__":
    sys.exit(0 if main() else 1)
