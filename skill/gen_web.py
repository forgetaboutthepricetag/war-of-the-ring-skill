"""M3/M7: Baut web/ für die clientseitige Fragenkette (Laufzeit web/app.js, Daten web/data, Symbole web/img).
Das Widget lädt app.js über jsDelivr aus dem öffentlichen Repo; das Modell wird nur für Regelfragen gebraucht.
Aufruf: python3 gen_web.py   (nach export.py, excerpts.py, gen_hilfe.py)"""
import base64, glob, json, os, re, shutil, sys
sys.path.insert(0, "/home/claude/skill")
sys.path.insert(0, "/home/claude/skill/widgets")
import aufbau, catalog, excerpts, rules, runde, spielhilfe
import gen_start

SK = "/home/claude/skill"
WEB = f"{SK}/web"
D = f"{WEB}/data"
CFG_BY_LABEL = {"Gondor und Hexenkönig": "GH", "Rohan und Saruman": "RS", "Hexenkönig": "H", "Saruman": "S"}

def strip_style(h): return re.sub(r"<style>.*?</style>", "", h, flags=re.S)

def slug(s): return re.sub(r"[^A-Za-z0-9]+", "_", s.replace("ä", "ae").replace("ö", "oe").replace("ü", "ue")).strip("_")

def main():
    shutil.rmtree(D, ignore_errors=True)
    os.makedirs(f"{D}/auszug"); os.makedirs(f"{D}/spielhilfe"); os.makedirs(f"{WEB}/img", exist_ok=True)
    for f in glob.glob(f"{SK}/data/katalog_*.json") + glob.glob(f"{SK}/data/karten_*.json") + glob.glob(f"{SK}/data/kampf_*.json") + glob.glob(f"{SK}/data/runde*.json"):
        shutil.copy(f, D)
    shutil.copy(f"{SK}/data/regeln.json", D)
    for f in glob.glob(f"{SK}/data/auszug/*.html"):
        open(f"{D}/auszug/{os.path.basename(f)}", "w", encoding="utf8").write(strip_style(open(f, encoding="utf8").read()))
    for f in glob.glob(f"{SK}/data/spielhilfe/*.html"):
        open(f"{D}/spielhilfe/{os.path.basename(f)}", "w", encoding="utf8").write(strip_style(open(f, encoding="utf8").read()))
    # Seitenauszüge für Enden (je Seite + Anker einmal)
    enden = {}
    for f in glob.glob(f"{SK}/data/katalog_*.json") + glob.glob(f"{SK}/data/karten_*.json") + glob.glob(f"{SK}/data/kampf_*.json"):
        d = json.load(open(f, encoding="utf8"))
        hints = [h for n in d["nodes"].values() for o in n["o"] if len(o) > 2 for h in (o[2] if isinstance(o[2], list) else [o[2]])]
        for hs in list(d.get("ends", {}).values()) + [hints]:
            for h in hs:
                if h.get("p") and h.get("a"):
                    k = f"{h['p']}|{h['a']}"
                    if k not in enden:
                        x = excerpts.build("x", dict(page=h["p"], kap=rules.kap(h["p"]), anchors=[h["a"]], why=""))
                        assert x, k
                        enden[k] = strip_style(x)
    json.dump(enden, open(f"{D}/enden.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
    # Symbole (M7): dieselben Bilder wie in den bisherigen Widgets, als Dateien
    img = {}
    for side in "FS":
        img[side] = {}
        for label, uri in gen_start.imgs(side).items():
            fn = f"{side}_{slug(label)}.png"
            open(f"{WEB}/img/{fn}", "wb").write(base64.b64decode(uri.split(",", 1)[1]))
            img[side][label] = fn
    start = {s["id"]: s for s in catalog.START}
    man = dict(
        modus=dict(q=start["ST_MODUS"]["q"], o=[o["l"] for o in start["ST_MODUS"]["opts"]]),
        spieler=dict(q=start["ST_SPIELER"]["q"], o=[o["l"] for o in start["ST_SPIELER"]["opts"]]),
        startq=start["ST_START"]["q"],
        start={n: [[o["l"], runde.key(int(n), CFG_BY_LABEL[o["l"]])] for o in start["ST_START"]["opts"] if o["when"] == n] for n in ("3", "4")},
        runde2=runde.key(2, None),
        hilfe=[[spielhilfe.label(k), k] for k in spielhilfe.REIHENFOLGE],
        aufbau={str(n): aufbau.fuer(n) for n in (2, 3, 4)},
        img=img,
        hinweis_spielhilfe="Spielhilfe: Welches Thema?",
    )
    json.dump(man, open(f"{D}/manifest.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
    n = sum(len(fs) for _, _, fs in os.walk(WEB))
    print(f"Web: {n} Dateien, Enden-Auszüge {len(enden)}, Symbole {sum(len(v) for v in img.values())}")

if __name__ == "__main__":
    main()
