"""Erzeugt data/spielhilfe/<Thema>.html: fertiger Inhalt je Spielhilfe-Thema (Kurzfassung + markierte Regelheft-Auszüge oder Übersichtstabelle)."""
import os, re, html, spielhilfe, excerpts, rules
OUT = os.path.join(os.path.dirname(__file__), "data", "spielhilfe")
STYLE = ('<style>body{padding-top:40px}.x{font-size:14px;line-height:1.6;padding:14px 16px;border:1px solid var(--border);border-radius:8px;'
         'background:var(--surface-2);color:var(--text-primary);margin:0 0 18px}.x h3{margin:0 0 10px;font-size:16px;font-weight:500}'
         '.x h4{margin:14px 0 6px;font-size:12px;font-weight:500;color:var(--text-secondary)}.x ul{margin:0 0 8px;padding-left:20px}'
         '.x table{border-collapse:collapse;width:100%;font-size:13px}.x td,.x th{border-bottom:1px solid var(--border);padding:4px 6px;text-align:left;vertical-align:top}'
         '.x th{font-weight:500;color:var(--text-secondary)}.x small{color:var(--text-secondary)}.x .q{font-size:12px;color:var(--text-secondary);margin-top:10px}</style>')

def text_thema(k):
    label, notes = spielhilfe.THEMEN[k]
    li = "".join(f"<li>{_link(t)}</li>" for t, p, a in notes)
    seiten = {}
    for t, p, a in notes:
        if p and a: seiten.setdefault(p, []).append(a)
    ausz = ""
    for p, anchors in seiten.items():
        h = excerpts.build("x", dict(page=p, kap=rules.kap(p), anchors=anchors, why=""))
        ausz += re.search(r"<div>(.*)</div>", h, re.S).group(1)
    quelle = ", ".join(f"S. {p}" for p in seiten) or "–"
    return f'<div class="x"><h3>{html.escape(label)}</h3><ul>{li}</ul>{ausz}<div class="q">Quelle: Regelheft {quelle}</div></div>'

def _link(t):
    m = re.search(r"https://\S+", t)
    if not m: return html.escape(t)
    return html.escape(t[:m.start()]) + f'<a href="{m.group(0)}">{html.escape(m.group(0))}</a>' + html.escape(t[m.end():])

def main():
    os.makedirs(OUT, exist_ok=True)
    n = 0
    for k in spielhilfe.REIHENFOLGE:
        if k in spielhilfe.UEBERSICHTEN:
            titel, inhalt, quelle = spielhilfe.uebersicht(k)
            body = f'<div class="x"><h3>{html.escape(titel)}</h3>{inhalt}<div class="q">Quelle: {html.escape(quelle)}</div></div>'
        else:
            body = text_thema(k)
        open(f"{OUT}/{k}.html", "w", encoding="utf8").write(STYLE + body); n += 1
    print("Spielhilfe:", n, "Themen")

if __name__ == "__main__":
    main()
