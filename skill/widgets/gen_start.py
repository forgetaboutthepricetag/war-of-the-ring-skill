"""M1/M1b: Erzeugt Stepper-Widgets, die mehrere Startfragen ohne Modell-Durchlauf nacheinander zeigen.
- start_2p.html: Seite -> Menü -> (bei Aktionswürfel) Symbol. Nur für 2 Spieler.
- menu_F.html / menu_S.html: Menü -> Symbol (3/4 Spieler, nach Seite-Widget und Rollen-Overlay).
Es wird immer nur eine Frage gezeigt. Am Ende sendet das Widget die Auswahl als Nachricht, z. B.
"Schatten · Aktionswürfel einsetzen · Rekrutierung". Texte und Reihenfolge kommen aus dem Katalog."""
import json, re, sys
sys.path.insert(0, "/home/claude/skill")
import catalog

W = "/home/claude/skill/widgets"
COL = {"F": "#185FA5", "S": "#A32D2D"}
SIDE = {"F": "Freie Völker", "S": "Schatten"}

def imgs(side):
    html = open(f"{W}/symbol_{'fp' if side == 'F' else 'schatten'}.html", encoding="utf8").read()
    d = {m.group(1): m.group(2) for m in re.finditer(r"sendPrompt\('([^']+)'\)\"><span><img src=\"(data:image/png;base64,[^\"]+)\"", html)}
    if side == "F":  # Armee kommt bei den Freien Völkern nur in Rekrutierung/Armee vor (S. 18); Bild für die Unterfrage
        import base64
        d["Armee"] = "data:image/png;base64," + base64.b64encode(open(f"{W}/img/fp_armee.png", "rb").read()).decode()
    return d

def side_data(side):
    N, _ = catalog.build(catalog.Ctx(side, 2))
    menu = [x["l"] for x in N["MENU"]["opts"]]
    die = [x["l"] for x in N["MENU"]["opts"] if x["to"] == "SYMBOL"][0]
    sym = [x["l"] for x in N["SYMBOL"]["opts"]]
    im = imgs(side)
    missing = [s for s in sym if s not in im]
    assert not missing, f"Symbolbild fehlt: {missing}"
    return dict(c=COL[side], n=SIDE[side], mq=N["MENU"]["q"], m=menu, die=die, sq=N["SYMBOL"]["q"], s=[[s, im[s]] for s in sym])

CSS = ("<style>body{padding-top:40px}p{font-size:16px;font-weight:500;margin:0 0 14px}button{display:flex;align-items:center;gap:14px;width:100%;"
       "min-height:56px;text-align:left;margin:0 0 14px;padding:10px 16px;font-size:15px;border-radius:8px;"
       "background:var(--surface-2);color:var(--text-primary);border-width:2px;border-style:solid}"
       "span{background:#fff;padding:2px 4px;border-radius:4px;display:flex}img{height:32px}</style>")

JS = """<script>
const D=%s;let P=[],S=null;const q=document.getElementById('q'),b=document.getElementById('b');
function show(t,items,col,fn){q.textContent=t;b.replaceChildren();for(const it of items){const l=Array.isArray(it)?it[0]:it,e=document.createElement('button');e.style.borderColor=col;if(Array.isArray(it)){const s=document.createElement('span'),i=document.createElement('img');i.src=it[1];i.alt='';s.append(i);e.append(s)}e.append(l);e.onclick=()=>fn(l);b.append(e)}}
function done(){sendPrompt(P.join(' · '))}
function menu(k){S=D[k];show(S.mq,S.m,S.c,l=>{P.push(l);if(l===S.die)show(S.sq,S.s,S.c,x=>{P.push(x);done()});else done()})}
%s
</script>"""

NEUTRAL = "#888780"

def start():
    """Startwidget: Spielaufbau | Regelfragen | Spielhilfe | Zug durchspielen (keine Bilder, alles clientseitig bis zum Senden)."""
    mo = [s for s in catalog.START if s["id"] == "ST_MODUS"][0]
    H = [l for l, _ in catalog.SPIELHILFE]
    js = ("<script>let P=[];const q=document.getElementById('q'),b=document.getElementById('b'),N='" + NEUTRAL + "';\n"
          "function show(t,items,fn){q.textContent=t;b.replaceChildren();for(const l of items){const e=document.createElement('button');e.style.borderColor=N;e.append(l);e.onclick=()=>fn(l);b.append(e)}}\n"
          "function done(){sendPrompt(P.join(' · '))}\n"
          f"const MQ={json.dumps(mo['q'], ensure_ascii=False)},ML={json.dumps([o['l'] for o in mo['opts']], ensure_ascii=False)},H={json.dumps(H, ensure_ascii=False)};\n"
          "const SZ=['2 Spieler','3 Spieler','4 Spieler'],ST={'3 Spieler':['Hexenkönig','Saruman'],'4 Spieler':['Gondor und Hexenkönig','Rohan und Saruman']};\n"
          "show(MQ,ML,m=>{P.push(m);if(m==='Regelfragen')return done();if(m==='Spielhilfe')return show('Spielhilfe: Welches Thema?',H,x=>{P.push(x);done()});"
          "show('Mit wie vielen Spielern spielt ihr?',SZ,n=>{P.push(n);if(m==='Spielaufbau'||n==='2 Spieler')return done();"
          "show('Wer hat in dieser Runde die Startspielermarker?',ST[n],x=>{P.push('Startspieler: '+x);done()})})});\n</script>")
    return CSS + '<p id="q"></p><div id="b"></div>' + js

def menu_only(side):
    d = side_data(side)
    body = '<p id="q"></p><div id="b"></div>'
    js = JS % (json.dumps({side: d}, ensure_ascii=False, separators=(",", ":")),
               f"P.push('{SIDE[side]}');menu('{side}');")
    return CSS + body + js

if __name__ == "__main__":
    out = {"start.html": start(), "menu_F.html": menu_only("F"), "menu_S.html": menu_only("S")}
    for f, h in out.items():
        open(f"{W}/{f}", "w", encoding="utf8").write(h)
        print(f, len(h), "Zeichen")
