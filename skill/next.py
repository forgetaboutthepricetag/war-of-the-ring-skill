"""Gibt für einen Kontext und einen Knoten die fertige Frage aus.
Aufruf: python3 next.py S2 MENU      (Kontext z. B. F2, S3Saruman, F4Gondor)
        python3 next.py runde4_GH R5_0   (Zug durchspielen; Rücksprung „ret“ nach Ende eines „lauf“)
Ausgabe: JSON mit Frage, UI-Art (widget/overlay), Optionen mit Ziel; bei Ende/⛔ Text und Quelle."""
import json, sys

DATA = "/home/claude/skill/data"

def runde(rkey, node):
    """Zug durchspielen: Knoten einer Runde (Datei data/<rkey>.json, z. B. runde4_GH)."""
    N = json.load(open(f"{DATA}/{rkey}.json", encoding="utf8"))
    print(json.dumps(dict(typ="runde", id=node, **N[node]), ensure_ascii=False, indent=1))

def main(ctx, node):
    if ctx.startswith("runde"): return runde(ctx, node)
    kat = json.load(open(f"{DATA}/katalog_{ctx}.json", encoding="utf8"))
    if node.startswith(("K_LIST_", "K_C_", "K_A_", "K_E_", "K_F3_", "E:KE_", "E:KKE_")):   # Kartendaten liegen in eigener Datei (nur bei Bedarf laden)
        k = json.load(open(f"{DATA}/karten_{ctx}.json", encoding="utf8"))
        kat["nodes"].update(k["nodes"]); kat["ends"].update(k["ends"])
    if node.startswith(("KA", "KV", "KF_")):   # Kampfrunde liegt in eigener Datei
        kat["nodes"].update(json.load(open(f"{DATA}/kampf_{ctx}.json", encoding="utf8"))["nodes"])
    if node.startswith("X:"):
        R = json.load(open(f"{DATA}/regeln.json", encoding="utf8"))
        rid = node[2:]
        out = dict(typ="unmoeglich", regel=rid, **R[rid])
        try: out["auszug"] = open(f"{DATA}/auszug/{rid}.html", encoding="utf8").read()
        except FileNotFoundError: pass
    elif node.startswith("E:"):
        out = dict(typ="ende", id=node[2:], hinweise=kat["ends"].get(node[2:], []))
    else:
        n = kat["nodes"][node]
        out = dict(typ="frage", id=node, frage=n["q"], ui=n["ui"],
                   optionen=[dict(label=o[0], ziel=o[1], **({"hinweis": o[2]} if len(o) > 2 else {})) for o in n["o"]])
    print(json.dumps(out, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
