"""Spielaufbau Schritt für Schritt (Regelheft Kapitel III, S. 14–17; Mehrspieler S. 45–46).
Jeder Schritt: dict(t=Anweisung, p=Seite, a=Anker oder None, n=Spielerzahlen, wer=Nation für Zuordnung).
Startarmeen geprüft am Diagramm „Armeeaufbau“ S. 16/17 (OCR dort teils unleserlich, daher ohne Anker)."""

ALLE = (2, 3, 4)

def s(t, p, a=None, n=ALLE, wer=None, k=""):
    return dict(t=t, p=p, a=a, n=list(n), wer=wer, k=k)

# Nation -> Spieler bei 3/4 Spielern (S. 45)
BESITZER = {
    3: {"Gondor": "Spieler der Freien Völker", "Elben": "Spieler der Freien Völker", "Rohan": "Spieler der Freien Völker",
        "Der Norden": "Spieler der Freien Völker", "Zwerge": "Spieler der Freien Völker",
        "Sauron": "Hexenkönig-Spieler", "Isengart": "Saruman-Spieler", "Südländer & Ostlinge": "Saruman-Spieler"},
    4: {"Gondor": "Gondor-Spieler", "Elben": "Gondor-Spieler", "Rohan": "Rohan-Spieler", "Der Norden": "Rohan-Spieler",
        "Zwerge": "Rohan-Spieler", "Sauron": "Hexenkönig-Spieler", "Isengart": "Saruman-Spieler", "Südländer & Ostlinge": "Saruman-Spieler"},
}
SEITE_N = {"Zwerge": "F", "Elben": "F", "Gondor": "F", "Der Norden": "F", "Rohan": "F", "Isengart": "S", "Sauron": "S", "Südländer & Ostlinge": "S"}

ARMEEN = [  # (Nation, Region, Figuren) – Regelheft S. 16/17
    ("Zwerge", "Erebor", "1 Reguläre, 2 Elite, 1 Anführer"), ("Zwerge", "Ered Luin", "1 Reguläre"), ("Zwerge", "Eisenberge", "1 Reguläre"),
    ("Elben", "Graue Anfurten", "1 Reguläre, 1 Elite, 1 Anführer"), ("Elben", "Bruchtal", "2 Elite, 1 Anführer"),
    ("Elben", "Waldlandreich", "1 Reguläre, 1 Elite, 1 Anführer"), ("Elben", "Lórien", "1 Reguläre, 2 Elite, 1 Anführer"),
    ("Gondor", "Minas Tirith", "3 Reguläre, 1 Elite, 1 Anführer"), ("Gondor", "Dol Amroth", "3 Reguläre"),
    ("Gondor", "Osgiliath", "2 Reguläre"), ("Gondor", "Pelargir", "1 Reguläre"),
    ("Der Norden", "Bree", "1 Reguläre"), ("Der Norden", "Carrock", "1 Reguläre"), ("Der Norden", "Thal", "1 Reguläre, 1 Anführer"),
    ("Der Norden", "Nordhöhen", "1 Elite"), ("Der Norden", "Auenland", "1 Reguläre"),
    ("Rohan", "Edoras", "1 Reguläre, 1 Elite"), ("Rohan", "Furten des Isen", "2 Reguläre, 1 Anführer"), ("Rohan", "Helms Klamm", "1 Reguläre"),
    ("Isengart", "Orthanc", "4 Reguläre, 1 Elite"), ("Isengart", "Nördliches Dunland", "1 Reguläre"), ("Isengart", "Südliches Dunland", "1 Reguläre"),
    ("Sauron", "Barad-Dûr", "4 Reguläre, 1 Elite, 1 Nazgûl"), ("Sauron", "Dol Guldur", "5 Reguläre, 1 Elite, 1 Nazgûl"),
    ("Sauron", "Gorgoroth", "3 Reguläre"), ("Sauron", "Minas Morgul", "5 Reguläre, 1 Nazgûl"), ("Sauron", "Moria", "2 Reguläre"),
    ("Sauron", "Gundabadberg", "2 Reguläre"), ("Sauron", "Nurn", "2 Reguläre"), ("Sauron", "Morannon", "5 Reguläre, 1 Nazgûl"),
    ("Südländer & Ostlinge", "Weit-Harad", "3 Reguläre, 1 Elite"), ("Südländer & Ostlinge", "Nah-Harad", "3 Reguläre, 1 Elite"),
    ("Südländer & Ostlinge", "Nördliches Rhûn", "2 Reguläre"), ("Südländer & Ostlinge", "Südliches Rhûn", "3 Reguläre, 1 Elite"),
    ("Südländer & Ostlinge", "Umbar", "3 Reguläre"),
]
VERST = [  # Verstärkungen – S. 16/17
    ("Zwerge", "2 Reguläre, 3 Elite, 3 Anführer"), ("Elben", "2 Reguläre, 4 Elite"), ("Gondor", "6 Reguläre, 4 Elite, 3 Anführer"),
    ("Der Norden", "6 Reguläre, 4 Elite, 3 Anführer"), ("Rohan", "6 Reguläre, 4 Elite, 3 Anführer"), ("Isengart", "6 Reguläre, 5 Elite"),
    ("Sauron", "8 Reguläre, 4 Elite, 4 Nazgûl"), ("Südländer & Ostlinge", "10 Reguläre, 3 Elite"),
]
POLITIK = [  # Schritt 11, S. 14
    ("Elben", "oberste Feld", "aktiv"), ("Zwerge", "oberste Feld", "passiv"), ("Der Norden", "oberste Feld", "passiv"),
    ("Rohan", "oberste Feld", "passiv"), ("Gondor", "zweite Feld von oben", "passiv"),
    ("Südländer & Ostlinge", "zweite Feld von oben", "aktiv"), ("Sauron", "dritte Feld (direkt über „Im Krieg“)", "aktiv"),
    ("Isengart", "dritte Feld (direkt über „Im Krieg“)", "aktiv"),
]

STEPS = [
    s("Entscheidet oder lost aus, wer die Freien Völker und wer den Schatten spielt.", 14, "wer die Freien Völker und wer den Schatten spielt", n=(2,), k="Seiten"),
    s("Verteilt die Rollen: Ein Spieler übernimmt die Freien Völker. Beim Schatten spielt einer den Hexenkönig (Sauron), der andere Saruman (Isengart, Südländer & Ostlinge).", 46, "es gibt nur einen Spieler der Freien Völker", n=(3,), k="Seiten"),
    s("Verteilt die Rollen: Gondor (mit Elben) und Rohan (mit Norden und Zwergen) bei den Freien Völkern; Hexenkönig (Sauron) und Saruman (Isengart, Südländer & Ostlinge) beim Schatten.", 45, "Im Spiel zu viert teilen sich die Spieler wie folgt auf", n=(4,), k="Seiten"),
    s("Legt den Spielplan so, dass daneben Platz für abgelegte Karten, vernichtete Einheiten und zum Würfeln bleibt.", 14, "Der Spielplan sollte so liegen", k="Schritt 1"),
    s("Stellt die Figur der Ringträger nach Bruchtal.", 14, "Die Figur der Ringträger wird nach Bruchtal gestellt", k="Schritt 2"),
    s("Legt den Gemeinschaftsmarker mit der „Versteckt“-Seite nach oben auf Feld 0 der Gemeinschaftsleiste.", 14, "Der Gemeinschaftsmarker kommt auf das Feld 0", k="Schritt 3"),
    s("Legt den „Macht des Rings“-Marker ebenfalls auf Feld 0 der Gemeinschaftsleiste.", 14, "Der „Macht des Rings“-Marker kommt ebenfalls auf die 0", k="Schritt 3"),
    s("Legt die Karten Aragorn, Gandalf der Weiße und Gollum beiseite.", 14, "Die Karten Aragorn", k="Schritt 4"),
    s("Legt alle übrigen Gefährtenkarten auf das Ratgeberfeld, Gandalf der Graue obenauf: Er ist zu Spielbeginn der Ratgeber.", 14, "Karte Gandalf der Graue obenauf", k="Schritt 4"),
    s("Legt die Figur von Gollum beiseite.", 14, "Die Figur für Gollum wird zunächst", k="Schritt 5"),
    s("Legt alle übrigen Gefährtenfiguren und ihre Marker auf das Gemeinschaftsfeld.", 14, "Alle Gefährtenfiguren und ihre Marker kommen auf das", k="Schritt 5"),
    s("Legt die drei Elbenringmarker mit der „Ring“-Seite nach oben auf das Elbenringfeld der Freien Völker.", 14, "Die drei Elbenringmarker kommen auf das Elbenringfeld", k="Schritt 6"),
    s("Legt Karten und Figuren der Schergen (Hexenkönig, Saruman, Saurons Mund) beiseite.", 14, "Alle Karten und Figuren der Schergen", k="Schritt 7"),
    s("Trennt die Ereigniskarten der Freien Völker nach Rückseite in Charakter- und Strategiekarten, mischt beide Stapel einzeln und legt sie auf ihre Felder.", 14, "werden jeweils in zwei Stapel getrennt", k="Schritt 8"),
    s("Macht dasselbe mit den Ereigniskarten des Schattens: in Charakter- und Strategiekarten trennen, einzeln mischen, auf ihre Felder legen.", 14, "werden jeweils in zwei Stapel getrennt", k="Schritt 8"),
    s("Legt die normalen (beigen) Jagdplättchen in einen Beutel: Das ist der Jagdvorrat.", 14, "Die normalen Jagdplättchen (beige) werden in einen", k="Schritt 9"),
    s("Legt die besonderen Jagdplättchen (blau und rot) beiseite.", 14, "Die besonderen Jagdplättchen", k="Schritt 9"),
    s("Der Schatten nimmt 7 rote Aktionswürfel.", 14, "Der Schatten-Spieler erhält 7 Aktionswürfel", k="Schritt 10"),
    s("Die Freien Völker nehmen 4 blaue Aktionswürfel.", 14, "Der Schatten-Spieler erhält 7 Aktionswürfel", k="Schritt 10"),
    s("Legt die übrigen Aktionswürfel beiseite und die fünf Kampfwürfel bereit.", 14, "Die fünf Kampfwürfel werden", k="Schritt 10"),
]
for nat, feld, seite in POLITIK:
    STEPS.append(s(f"Legt den Politikmarker „{nat}“ auf das {feld} der Politikleiste, „{seite}“-Seite nach oben.", 14, "Die Symbole auf der Politikleiste zeigen", wer=nat, k="Schritt 11"))
STEPS.append(s("Sortiert die Plastikfiguren nach Farbe und Art.", 14, "Die Plastikfiguren werden nach Farbe und Art sortiert", k="Schritt 12"))
for nat, reg, fig in ARMEEN:
    STEPS.append(s(f"{nat}: Region {reg}: {fig} aufstellen.", 16 if SEITE_N[nat] == "F" else 17, None, wer=nat, k="Armeeaufbau"))
for nat, fig in VERST:
    STEPS.append(s(f"{nat}: Legt als Verstärkungen beiseite: {fig}. Haltet sie getrennt von später vernichteten Figuren.", 16 if SEITE_N[nat] == "F" else 17, None, wer=nat, k="Verstärkungen"))
STEPS += [
    s("Legt die Armeemarker bereit. Das übrige Material bleibt in der Schachtel.", 14, "Die Armeemarker werden bereitgelegt", k="Schritt 12"),
    s("Der Gondor-Spieler und der Hexenkönig-Spieler bekommen je einen Startspielermarker.", 45, "Spieler und der Hexenkönig-Spieler den jeweiligen", n=(4,), k="Startspieler"),
    s("Der Hexenkönig-Spieler bekommt den Startspielermarker des Schattens.", 45, "Spieler und der Hexenkönig-Spieler den jeweiligen", n=(3,), k="Startspieler"),
    s("Fertig. Die erste Runde beginnt mit Phase 1: Würfel bereitlegen und Ereigniskarten ziehen.", 18, "Aktionswürfel bereitlegen und", k="Ende"),
]

def fuer(n):
    out = []
    for st in STEPS:
        if n not in st["n"]: continue
        t = st["t"]
        if n in (3, 4) and st["wer"] in BESITZER[n]:
            w = BESITZER[n][st["wer"]]
            t = f"{w} ({st['wer']}): {t[len(st['wer']) + 2:]}" if t.startswith(st["wer"] + ": ") else f"{w}: {t}"
        out.append(dict(t=t, q=f"S. {st['p']}" + (f", {st['k']}" if st['k'] else "")))
    return out

def check():
    import pages
    bad = [f"S.{x['p']}: {x['a']}" for x in STEPS if x["a"] and not pages.find(x["p"], x["a"])]
    assert len(ARMEEN) == 35 and len(VERST) == 8 and len(POLITIK) == 8
    return bad

if __name__ == "__main__":
    print("Anker fehlen:", check())
    for n in (2, 3, 4): print(n, "Spieler:", len(fuer(n)), "Schritte")

def widget(n):
    """Client-seitiger Schritt-für-Schritt-Ablauf: Spielerzahl wählen, dann je Schritt „Erledigt“/„Zurück“."""
    import json
    D = fuer(n)
    css = ("<style>body{padding-top:40px}#k{font-size:13px;color:var(--text-secondary);margin:0 0 6px}#t{font-size:17px;font-weight:500;line-height:1.5;margin:0 0 6px}"
           "#s{font-size:12px;color:var(--text-secondary);margin:0 0 16px}button{display:flex;align-items:center;width:100%;min-height:56px;text-align:left;"
           "margin:0 0 14px;padding:10px 16px;font-size:15px;border-radius:8px;background:var(--surface-2);color:var(--text-primary);border:2px solid #888780}"
           "#bar{height:6px;border-radius:3px;background:var(--border);margin:0 0 14px}#fill{height:6px;border-radius:3px;background:#888780;width:0}</style>")
    body = '<div id="bar"><div id="fill"></div></div><p id="k"></p><p id="t"></p><p id="s"></p><div id="b"></div>'
    js = ("<script>const D=" + json.dumps(D, ensure_ascii=False, separators=(",", ":")) + ";\n"
          "const L=D,n='" + str(n) + "';let i=0;const $=x=>document.getElementById(x);\n"
          "function btn(l,f){const e=document.createElement('button');e.textContent=l;e.onclick=f;$('b').append(e)}\n"
          "function zeige(){$('b').replaceChildren();$('fill').style.width=(100*i/L.length)+'%';$('k').textContent='Schritt '+(i+1)+' von '+L.length;"
          "$('t').textContent=L[i].t;$('s').textContent='Regelheft '+L[i].q;btn(i+1<L.length?'Erledigt':'Aufbau abschließen',()=>{if(i+1<L.length){i++;zeige()}else sendPrompt('Spielaufbau abgeschlossen · '+n+' Spieler')});"
          "if(i>0)btn('Zurück',()=>{i--;zeige()})}\n"
          "zeige();\n</script>")
    return css + body + js
