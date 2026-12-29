import json, os, sys
sys.path.insert(0, "/home/claude/skill")
import catalog
from rules import R

OUT = "/home/claude/skill/data"
CTX = [("F", 2, None), ("F", 3, None), ("F", 4, "Gondor"), ("F", 4, "Rohan"), ("S", 2, None),
       ("S", 3, "Hexenkoenig"), ("S", 3, "Saruman"), ("S", 4, "Hexenkoenig"), ("S", 4, "Saruman")]

KARTEN_NODES = ("K_LIST_", "K_C_", "K_A_", "K_E_", "K_F3_")
KAMPF_NODES = ("KA", "KV", "KF_")

def key(s, p, r): return f"{s}{p}" + (r or "")

def compact(c):
    N, _ = catalog.build(c); E = catalog.ends(c)   # Ergebnistexte (Hinweise mit Quelle) stammen aus ends()
    nodes = {}
    for i, n in N.items():
        opts = []
        for x in n["opts"]:
            o = [x["l"], x["to"]]
            if x.get("note"): o.append(x["note"])
            opts.append(o)
        nodes[i] = dict(q=n["q"], ui=catalog.ui_of(i, n), o=opts)
    kn = {i: v for i, v in nodes.items() if i.startswith(KARTEN_NODES)}
    ke = {i: v for i, v in E.items() if i.startswith(("KE_", "KKE_"))}
    kk = {i: v for i, v in nodes.items() if i.startswith(KAMPF_NODES)}
    main = dict(nodes={i: v for i, v in nodes.items() if i not in kn and i not in kk}, ends={i: v for i, v in E.items() if i not in ke})
    return main, dict(nodes=kn, ends=ke), dict(nodes=kk, ends={})

def main():
    os.makedirs(OUT, exist_ok=True)
    for s, p, r in CTX:
        d, k, kk = compact(catalog.Ctx(s, p, r))
        with open(f"{OUT}/kampf_{key(s, p, r)}.json", "w", encoding="utf8") as f:
            json.dump(kk, f, ensure_ascii=False, separators=(",", ":"))
        with open(f"{OUT}/katalog_{key(s, p, r)}.json", "w", encoding="utf8") as f:
            json.dump(d, f, ensure_ascii=False, separators=(",", ":"))
        with open(f"{OUT}/karten_{key(s, p, r)}.json", "w", encoding="utf8") as f:
            json.dump(k, f, ensure_ascii=False, separators=(",", ":"))
    with open(f"{OUT}/regeln.json", "w", encoding="utf8") as f:
        json.dump(R, f, ensure_ascii=False, separators=(",", ":"))
    with open(f"{OUT}/start.json", "w", encoding="utf8") as f:
        json.dump(catalog.START, f, ensure_ascii=False, separators=(",", ":"))
    print("Export ok:", ", ".join(key(*c) for c in CTX))

if __name__ == "__main__":
    main()

def export_runden():
    import runde
    for n, cfgs in runde.CFG.items():
        for cfg in cfgs:
            with open(f"{OUT}/{runde.key(n, cfg)}.json", "w", encoding="utf8") as f:
                json.dump(runde.build(n, cfg), f, ensure_ascii=False, separators=(",", ":"))

export_runden()
