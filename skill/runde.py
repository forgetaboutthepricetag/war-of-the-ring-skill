"""Zug durchspielen: eine ganze Runde (Phase 1–6) für alle Spieler, Regelheft S. 18–21, 45–46.
Knoten: dict(q, opts) mit opts: dict(l, to) oder dict(l, lauf=(Kontext, Startknoten), ret=Rücksprung).
Ein „lauf“ führt durch den bestehenden Prüfpfad im Kontext und springt nach dessen Ende zu ret."""
import catalog

def spieler(n, cfg):
    """Liefert (Phase-1-Reihenfolge, Phase-5-Reihenfolge, FV-Startspieler, Schatten-Startspieler); Spieler = (Name, Kontext)."""
    if n == 2:
        F, S = ("Freie Völker", "F2"), ("Schatten", "S2")
        return [F, S], [F, S], F, S
    if n == 3:
        F, H, Sa = ("Spieler der Freien Völker", "F3"), ("Hexenkönig-Spieler", "S3Hexenkoenig"), ("Saruman-Spieler", "S3Saruman")
        s_st, s_ns = (H, Sa) if cfg == "H" else (Sa, H)
        return [F, H, Sa], [F, s_ns, F, s_st], F, s_st          # S. 45/46: FV, Nicht-Startspieler, FV, Startspieler
    G, R = ("Gondor-Spieler", "F4Gondor"), ("Rohan-Spieler", "F4Rohan")
    H, Sa = ("Hexenkönig-Spieler", "S4Hexenkoenig"), ("Saruman-Spieler", "S4Saruman")
    f_st, f_ns, s_st, s_ns = (G, R, H, Sa) if cfg == "GH" else (R, G, Sa, H)
    return [G, R, H, Sa], [f_ns, s_ns, f_st, s_st], f_st, s_st   # S. 45: Reihenfolge in Phase 5

CFG = {2: [None], 3: ["H", "S"], 4: ["GH", "RS"]}
WECHSEL = {"H": "S", "S": "H", "GH": "RS", "RS": "GH", None: None}
CFG_LABEL = {"H": "Startspieler Schatten: Hexenkönig", "S": "Startspieler Schatten: Saruman",
             "GH": "Startspieler: Gondor und Hexenkönig", "RS": "Startspieler: Rohan und Saruman"}

def ctx_of(k):
    side, n, role = k[0], int(k[1]), (k[2:] or None)
    return catalog.Ctx(side, n, role)

def key(n, cfg): return f"runde{n}" + (f"_{cfg}" if cfg else "")

def build(n, cfg):
    p1, p5, fst, sst = spieler(n, cfg)
    N = {}
    def q(i, t, opts): N[i] = dict(q=t, opts=opts)
    def lauf(l, sp, start, ret): return dict(l=l, lauf=[sp[1], start], ret=ret, wer=sp[0])
    # Phase 1
    for i, sp in enumerate(p1):
        nxt = f"R1_{i+1}" if i + 1 < len(p1) else ("R1_T" if n == 4 else "R2")
        q(f"R1_{i}", f"Phase 1 · {sp[0]}: Würfel bereitlegen und Ereigniskarten ziehen.", [lauf("Weiter", sp, "P1_L", nxt)])
    if n == 4:
        q("R1_T", "Phase 1: Die zwei Spieler einer Seite dürfen eine Handkarte tauschen, ohne sie zu zeigen oder zu kommentieren; getauscht wird nur, wenn beide zustimmen (S. 45).", [dict(l="Weiter", to="R2")])
    # Phase 2 (Freie Völker, Startspieler entscheidet)
    q("R2", f"Phase 2 · {fst[0]}: Was passiert in Phase 2?", [
        lauf("Die Gemeinschaft zeigt sich", fst, "PH_2c", "R2"),
        lauf("Mordor betreten", fst, "PH_MO", "R2"),
        lauf("Ratgeber wechseln", fst, "PH_RG", "R3"),
        dict(l="Nichts davon, weiter zu Phase 3", to="R3")])
    # Phase 3 (Schatten, Startspieler entscheidet)
    q("R3", f"Phase 3 · {sst[0]}: Würfel der Jagd zuweisen.", [lauf("Weiter", sst, "J_ZA", "R4")])
    # Phase 4
    wer4 = "Beide Spieler werfen" if n == 2 else "Die beiden Startspieler werfen"
    q("R4", f"Phase 4: {wer4} alle übrigen Aktionswürfel; der Schatten legt alle gewürfelten Augen sofort auf das Jagdfeld (S. 19, 45).", [dict(l="Weiter", to="R5_0")])
    # Phase 5
    for k, sp in enumerate(p5):
        nxt = f"R5_{(k + 1) % len(p5)}"
        q(f"R5_{k}", f"Phase 5 · {sp[0]} ist dran. Was tut er?", [
            lauf("Aktionswürfel einsetzen", sp, "SYMBOL", nxt),
            lauf("Elbenring einsetzen", sp, "EL_1", f"R5_{k}"),
            lauf("Passen", sp, "PA_0", nxt),
            lauf("Aktion verfallen lassen", sp, "VF_0", nxt),
            dict(l="Hat keine Aktionswürfel mehr", to=nxt),
            dict(l="Keine Seite hat noch Aktionswürfel", to="R6")])
    # Phase 6
    q("R6", "Phase 6: Siegbedingung prüfen.", [lauf("Weiter", fst, "PH_6M", "R7")])
    folge = key(n, WECHSEL[cfg])
    hin = "" if n == 2 else " Die Startspielermarker gehen an den Mitspieler derselben Seite (S. 45)."
    q("R7", "Die Runde ist beendet." + hin + " Wie geht es weiter?", [dict(l="Nächste Runde durchspielen", to=f"RUNDE:{folge}"), dict(l="Beenden", to="ENDE")])
    return N

def check():
    bad = []
    for n, cfgs in CFG.items():
        for cfg in cfgs:
            N = build(n, cfg)
            cat = {}
            for i, v in N.items():
                for o in v["opts"]:
                    if "lauf" in o:
                        ctx, start = o["lauf"]
                        if ctx not in cat:
                            cat[ctx] = catalog.build(ctx_of(ctx))[0]
                        if start not in cat[ctx]: bad.append(f"{key(n,cfg)} {i}: {start} fehlt in {ctx}")
                        if o["ret"] not in N: bad.append(f"{key(n,cfg)} {i}: Rücksprung {o['ret']}")
                    elif o["to"] not in N and not o["to"].startswith(("RUNDE:", "ENDE")): bad.append(f"{key(n,cfg)} {i}: {o['to']}")
            seen, st = set(), ["R1_0"]
            while st:
                x = st.pop()
                if x in seen or x not in N: continue
                seen.add(x)
                for o in N[x]["opts"]: st.append(o.get("ret") or o.get("to"))
            if seen != set(N): bad.append(f"{key(n,cfg)} unerreichbar: {set(N) - seen}")
    return bad

if __name__ == "__main__":
    print("Probleme:", check())
