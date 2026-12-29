import re
"""Baut die englische Fassung von web/data als web/data/en (nach gen_web.py).
Quellen: i18n/en_strings.json (DE→EN je Skill-Text), i18n/anchors_en.json (DE-Anker→EN-Seite/Anker im offiziellen EN-Regelheft),
i18n/kartenzeilen_en.json (Kartentextzeilen), i18n/karten_de_en.json (offizielle EN-Karten- und Kampfkartennamen laut Almanach),
EN-Regelheft-Text sym/ocr_en/t<n>.txt. Übersetzte Kartentexte werden mit tr=1 gekennzeichnet (Hinweis „nicht offizieller Wortlaut“)."""
import copy, glob, html, json, os, re, shutil, sys
sys.path.insert(0, "/home/claude/skill")
import aufbau, cards, excerpts, pages, rules, spielhilfe

import i18n_conf
SK = "/home/claude/skill"; I = f"{SK}/i18n"; SRC = f"{SK}/web/data"
LANG = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else "en"
CF = i18n_conf.CONF[LANG]
OUT = f"{SK}/web/data/{LANG}"
ENTXT = CF["txt"]
T = json.load(open(f"{I}/{CF['strings']}", encoding="utf8"))
A = json.load(open(f"{I}/{CF['anchors']}", encoding="utf8"))
KZ = json.load(open(f"{I}/{CF['kartenzeilen']}", encoding="utf8"))
KN = json.load(open(f"{I}/{CF['karten']}", encoding="utf8"))
OFF = set(CF.get("official_lines", [])) | (set(json.load(open(f"{I}/{CF['official_file']}", encoding="utf8"))) if CF.get("official_file") else set())  # DE-Kartenzeilen mit offiziellem Wortlaut in dieser Sprache
MISS = []

def tr(s):
    if s is None or s == "": return s
    if s in T: return T[s]
    if s in KZ: return KZ[s]
    MISS.append(s); return s

CARD_SRC = CF["card_src"]
FAQ_RE = re.compile(r"^Offizielle FAQ v1\.2 \(Ares Games, 09\.09\.2014, Englisch\), S\. (\d+): „(.+)“$")
def hint(h):
    if isinstance(h, list): return [hint(x) for x in h]
    h0 = h; h = dict(h); de_p, de_a = h.get("p"), h.get("a")
    if h.get("q"):
        m = FAQ_RE.match(h["src"]); assert m, h["src"]
        if CF["faq_quote_only"]: return dict(t=h["q"], p=None, a=None, src=CF["faq_src"].format(n=m.group(1), s=m.group(2)))
        return dict(t=tr(h["t"]), p=None, a=None, q=h["q"], src=CF["faq_src"].format(n=m.group(1), s=m.group(2)))
    h["t"] = tr(h.get("t")); h["src"] = tr(h.get("src")) if h.get("src") else h.get("src")
    if de_p and de_a:
        x = A[f"{de_p}|{de_a}"]; h["p"], h["a"] = x["p"], x["a"]
    if h.get("src") and h["src"].startswith(CARD_SRC) and not (OFF and all(l in OFF for l in (h0.get("t") or "").split("\n"))): h["tr"] = 1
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
    for a, b in CF["ex_repl"]: h = h.replace(a, b)
    h = re.sub(CF["ex_sect_re"], CF["ex_sect_sub"], h)
    return h

SENT = re.compile(r"(?<=[.!?:])\s+(?=[A-ZÀ-ÝĄĆĘŁŃÓŚŹŻ“«¿¡(])")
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

def faq_en(f):
    f = dict(f); f["edition"] = CF["alm_ed"]; f["url"] = CF["alm_url"]
    t = f.get("text", "")
    t = t.replace(" (Karte „Through a Day and a Night“ A 12: eine belagerte Armee kann die Festung nicht verlassen)", CF["alm_note"])
    t = re.sub(r"„(.*?)“", CF["q_sub"], t)
    f["text"] = t
    return f

def main():
    shutil.rmtree(OUT, ignore_errors=True); os.makedirs(f"{OUT}/auszug"); os.makedirs(f"{OUT}/spielhilfe")
    # Kataloge, Karten, Kampf
    for f in glob.glob(f"{SRC}/katalog_*.json") + glob.glob(f"{SRC}/karten_*.json") + glob.glob(f"{SRC}/kampf_*.json"):
        d = json.load(open(f, encoding="utf8"))
        d["nodes"] = {k: node_tr(v) for k, v in d["nodes"].items()}
        if "ends" in d: d["ends"] = {k: [hint(h) for h in v] for k, v in d["ends"].items()}
        for ec in CF.get("extra_cond", []):   # Spielbedingung, die nur die offizielle Karte dieser Sprache trägt
            name = KN["kampf"][ec["de"]]
            for nid, n in list(d["nodes"].items()):
                if not nid.endswith(("_KA", "_KV")): continue
                for o in n["o"]:
                    if o[0] == name and not o[1].startswith(nid + "_"):
                        new = f"{nid}_{cards.slug(ec['de'])}_{LANG}"
                        role = ec["roles"][nid[-2:]]
                        d["nodes"][new] = dict(q=f"{role}: {ec['q'].format(n=name)}", ui="overlay", o=[[ec["yes"], o[1]] + o[2:], [ec["no"], "X:" + ec["rid"]]])
                        o[1] = new; del o[2:]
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
        if karte and not (OFF and all(l in OFF for l in r["karte"]["lines"])): x["tr"] = 1
        if faq: x["faq"] = faq
        RE[rid] = x
    for ec in CF.get("extra_cond", []):
        RE[ec["rid"]] = dict(page=29, kap=ec["src"], anchors=[], why=ec["why"])
        open(f"{OUT}/auszug/{ec['rid']}.html", "w", encoding="utf8").write(
            f'<div><h4>{html.escape(ec["src"])}</h4>{excerpts.MARK}{html.escape(ec["cond"])}</mark> {html.escape(ec["rest"])}</div>')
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
    M["lang"] = LANG
    json.dump(M, open(f"{OUT}/manifest.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
    miss = sorted(set(MISS))
    n = sum(len(fs) for _, _, fs in os.walk(OUT))
    print(f"{LANG.upper()}: {n} Dateien | fehlende Übersetzungen {len(miss)} | Auszüge ohne Anker {len(nofx)} {nofx[:5]}")
    for s in miss[:10]: print("  FEHLT:", s[:100])
    return not miss and not nofx

REG_EN={'Erebor':'Erebor','Ered Luin':'Ered Luin','Eisenberge':'Iron Hills','Graue Anfurten':'Grey Havens','Bruchtal':'Rivendell','Waldlandreich':'Woodland Realm','Lórien':'Lórien','Minas Tirith':'Minas Tirith','Dol Amroth':'Dol Amroth','Osgiliath':'Osgiliath','Pelargir':'Pelargir','Bree':'Bree','Carrock':'Carrock','Thal':'Dale','Nordhöhen':'North Downs','Auenland':'The Shire','Edoras':'Edoras','Furten des Isen':'Fords of Isen','Helms Klamm':'Helm’s Deep','Orthanc':'Orthanc','Nördliches Dunland':'North Dunland','Südliches Dunland':'South Dunland','Barad-Dûr':'Barad-Dûr','Dol Guldur':'Dol Guldur','Gorgoroth':'Gorgoroth','Minas Morgul':'Minas Morgul','Moria':'Moria','Gundabadberg':'Mount Gundabad','Nurn':'Nurn','Morannon':'Morannon','Weit-Harad':'Far Harad','Nah-Harad':'Near Harad','Nördliches Rhûn':'North Rhûn','Südliches Rhûn':'South Rhûn','Umbar':'Umbar'}
REG = CF.get("reg") or REG_EN
H = CF["hilfe"]
TYP = H["typ"]
SP_EN = H["sp"]
STYLE_CLASS = "x"
def hilfe_en(k):
    e = html.escape
    if k in spielhilfe.UEBERSICHTEN:
        titel = tr(spielhilfe.label(k))
        if k.startswith("karten_"):
            side = k[-1]; out = []
            for d, info in cards.DECKINFO.items():
                if info["side"] != side: continue
                stapel = H["strat"] if any(c["typ"] != "Charakter" for c in cards.DECKS[d]) else H["char"]
                rows = "".join(f"<tr><td>{c['n']}</td><td>{e(KN['karten'][c['title']])}{H['mark'] if c['title'] in KN.get('inoff_karten', []) else ''}<br><small>{H['combat']}{e(KN['kampf'][c['kname']])}{H['mark'] if c['kname'] in KN.get('inoff_kampf', []) else ''}</small></td><td>{TYP[c['typ']]}<br><small>{SP_EN.get(c['sp'], c['sp'])}</small></td></tr>" for c in cards.DECKS[d])
                out.append(f"<h4>{stapel} ({len(cards.DECKS[d])})</h4><table><tr><th>{H['no']}</th><th>{H['title']}</th><th>{H['type']}</th></tr>{rows}</table>")
            inhalt, quelle = "".join(out) + H.get("names_note", ""), H["names_src"]
        elif k == "kampfeffekte":
            out = []
            for side in "FS":
                rows = ""
                for name, ef in cards.KAMPF[side].items():
                    n = sum(1 for c in cards.alle(side) if c["kname"] == name)
                    cond = (KN.get("conds", {}).get(name) or KZ.get(ef["cond"]) or tr(ef["cond"])) if ef["cond"] else (KN.get("conds", {}).get(name) or H["none"])
                    rows += f"<tr><td>{e(KN['kampf'][name])}{H['mark'] if name in KN.get('inoff_kampf', []) else ''}</td><td>{e(cond)}</td><td>{n}</td></tr>"
                out.append(f"<h4>{H['fv'] if side == 'F' else H['sh']}</h4><table><tr><th>{H['eff']}</th><th>{H['cond']}</th><th>{H['cards']}</th></tr>{rows}</table>")
            inhalt, quelle = "".join(out) + H["kampf_note"], H["kampf_src"]
        elif k == "startaufstellung":
            rows = {}
            NAT = H["nat"]
            def fix(s):
                for x, y in H.get("fix_re", []): s = re.sub(x, y, s)
                return s.replace("Reguläre", H["regular"]).replace("Elite", H["elite"]).replace("Anführer", H["leader"])
            for n_, reg, fig in aufbau.ARMEEN: rows.setdefault(n_, []).append(f"<tr><td>{e(REG[reg])}</td><td>{fix(fig)}</td></tr>")
            for n_, fig in aufbau.VERST: rows[n_].append(f"<tr><td><i>{H['reinf']}</i></td><td>{fix(fig)}</td></tr>")
            inhalt = "".join(f"<h4>{e(NAT[n_])}</h4><table>{''.join(r)}</table>" for n_, r in rows.items())
            quelle = H["setup_src"]
        return f'<div class="x"><h3>{e(titel)}</h3>{inhalt}<div class="q">{H["source"]}{e(quelle)}</div></div>'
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
    q = ", ".join(f"{H['p']}{p}" for p in seiten) or "–"
    return f'<div class="x"><h3>{e(tr(label))}</h3><ul>{li}</ul>{ausz}<div class="q">{H["source"]}{H["rulebook"]}{q}</div></div>'

def link(t):
    m = re.search(r"https://\S+", t)
    if not m: return html.escape(t)
    return html.escape(t[:m.start()]) + f'<a href="{m.group(0)}">{html.escape(m.group(0))}</a>' + html.escape(t[m.end():])

if __name__ == "__main__":
    sys.exit(0 if main() else 1)
