"""Erzeugt je ⛔-Regel einen fertigen Seitenauszug (HTML, gelbe Markierung) in data/auszug/<regel>.html.
Regeln mit Regelheft-Anker: Absatz der OCR-Seite, der den Anker enthält, wird markiert.
Regeln ohne Anker (Almanach): englisches Zitat mit Quelle."""
import os, re, sys
sys.path.insert(0, "/home/claude/skill")
import pages
from rules import R

OUT = "/home/claude/skill/data/auszug"
MARK = '<mark style="background:#ffe600;color:#000">'
STYLE = ('<style>body{padding-top:40px}div{font-size:14px;line-height:1.6;padding:14px 16px;border:1px solid var(--border);border-radius:8px;'
         'background:var(--surface-2);color:var(--text-primary)}h4{margin:0 0 8px;font-size:12px;font-weight:500;'
         'color:var(--text-secondary)}div+div{margin-top:8px}</style>')

def esc(s): return s.replace("Nazgül", "Nazgûl").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def paragraphs(text):
    out = []
    for block in re.split(r"\n\s*\n", text):
        lines = [l.strip() for l in block.split("\n") if l.strip()]
        if not lines: continue
        joined = ""
        for l in lines:
            if joined.endswith("-") and l[:1].islower(): joined = joined[:-1] + l
            else: joined = (joined + " " + l).strip()
        out.append(joined)
    return out

def is_heading(p): return len(p) < 60 and p.upper() == p and any(c.isalpha() for c in p)

def build(rid, r):
    if r["anchors"]:
        ps = paragraphs(pages.load(r["page"]))
        hits = [i for i, p in enumerate(ps) if all(pages.fold(a) in pages.fold(p) for a in r["anchors"][:1])]
        if not hits:
            # Anker über Absatzgrenze: zwei Absätze verbinden
            for i in range(len(ps) - 1):
                if pages.fold(r["anchors"][0]) in pages.fold(ps[i] + " " + ps[i + 1]):
                    ps[i] = ps[i] + " " + ps[i + 1]; del ps[i + 1]; hits = [i]; break
        if not hits: return None
        i = hits[0]
        head = ps[i - 1] if i > 0 and is_heading(ps[i - 1]) else None
        sents = re.split(r"(?<=[.!?:])\s+(?=[A-ZÄÖÜ„—(])", ps[i])
        fa = pages.fold(r["anchors"][0]); a = b = None
        for x in range(len(sents)):
            for y in range(x, len(sents)):
                if fa in pages.fold(" ".join(sents[x:y + 1])):
                    if a is None or (y - x) < (b - a): a, b = x, y
                    break
        pre = " ".join(sents[:a]); mid = " ".join(sents[a:b + 1]); post = " ".join(sents[b + 1:])
        body = ("[…]<br>" + (f"<b>{esc(head)}</b><br>" if head else "") + (esc(pre) + " " if pre else "")
                + MARK + esc(mid) + "</mark>" + (" " + esc(post) if post else "") + "<br>[…]")
        title = f"Regelheft, Seite {r['page']} ({r['kap']})"
        blocks = [(title, body)]
    else:
        blocks = []
    if r.get("karte"):
        k = r["karte"]
        rows = []
        for l in k["lines"]:
            e = esc(l); m = esc(k["mark"])
            rows.append(e.replace(m, MARK + m + "</mark>", 1) if m in e else e)
        blocks.append((k["quelle"], "<br>".join(rows)))
    if r.get("faq"):
        f = r["faq"]
        t = f"{r['kap']}, S. {r['page']} – {f.get('edition', '')}" if not r.get("karte") else f"Zusatz: Almanach (Roy & Ivar), Abschnitt „{f.get('sect', '')}“, S. {f.get('page', '')} – {f.get('edition', '')}"
        blocks.append((t, MARK + esc(f.get("text", "")) + "</mark>"))
    if not blocks: return None
    return STYLE + "".join(f"<div><h4>{esc(t)}</h4>{b}</div>" for t, b in blocks)

def main():
    os.makedirs(OUT, exist_ok=True)
    missing = []
    for rid, r in R.items():
        h = build(rid, r)
        if h is None: missing.append(rid); continue
        open(f"{OUT}/{rid}.html", "w", encoding="utf8").write(h)
    print("Auszüge:", len(R) - len(missing), "von", len(R), "| fehlend:", missing)

if __name__ == "__main__":
    main()
