"""Kartendaten aus karten_daten.txt (abgeschrieben aus den Projektdokumenten). DECKS, KAMPF, Prüfzählung."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
SEITE = {"F": "Freie Völker", "S": "Schatten"}
SP = {"F": {"B": None, "G": "Gondor", "R": "Rohan"}, "S": {"B": None, "Sa": "Saruman", "H": "Hexenkoenig"}}
DECKS, KAMPF, DECKINFO = {}, {"F": {}, "S": {}}, {}

def cond_of(lines):
    if not lines or not lines[0].startswith("Spielbar, wenn"): return None
    m = re.match(r"(.+?\.)(\s|$)", lines[0]); return m.group(1)

def load():
    cur = None; card = None; eff = None
    for raw in open(f"{HERE}/karten_daten.txt", encoding="utf8").read().split("\n"):
        if not raw.strip() or raw.startswith("# "): continue
        if raw.startswith("#DECK "):
            k, side, name = raw[6:].split("|"); DECKS[k] = []; DECKINFO[k] = dict(side=side, name=name); cur = ("D", k, side); card = eff = None
        elif raw.startswith("#KAMPF "):
            side = raw[7:].split("|")[0]; cur = ("K", side); card = eff = None
        elif raw.startswith("@"):
            n, title, init, typ, sp, kn = raw[1:].split("|")
            card = dict(id=f"{cur[1]}-{int(n):02d}", deck=cur[1], side=cur[2], n=int(n), title=title, init=init, typ=typ, sp=sp, kname=kn, lines=[])
            DECKS[cur[1]].append(card)
        elif raw.startswith("%"):
            eff = dict(name=raw[1:], lines=[]); KAMPF[cur[1]][eff["name"]] = eff
        else:
            (card if cur[0] == "D" else eff)["lines"].append(raw)
    for d in DECKS.values():
        for c in d: c["cond"] = cond_of(c["lines"])
    for s in KAMPF.values():
        for e in s.values(): e["cond"] = cond_of(e["lines"])
load()

def alle(side): return [c for k, d in DECKS.items() if DECKINFO[k]["side"] == side for c in d]
def slug(name): return re.sub(r"[^a-z0-9]", "", name.lower().replace("ü","ue").replace("ä","ae").replace("ö","oe").replace("û","u").replace("ú","u").replace("é","e").replace("ß","ss"))
def quelle(c): return f"{SEITE[c['side']]}, {DECKINFO[c['deck']]['name'].split(', ',1)[1]}, Karte {c['n']}/24"

def check():
    probs = []
    for k, d in DECKS.items():
        if [c["n"] for c in d] != list(range(1, 25)): probs.append(f"{k}: Nummern {[c['n'] for c in d]}")
        for c in d:
            if c["typ"] not in ("Charakter", "Armee", "Rekrutierung"): probs.append(f"{c['id']} Typ {c['typ']}")
            if c["sp"] not in SP[c["side"]]: probs.append(f"{c['id']} Spieler {c['sp']}")
            if c["kname"] not in KAMPF[c["side"]]: probs.append(f"{c['id']} Kampfeffekt {c['kname']} fehlt")
            if not c["lines"]: probs.append(f"{c['id']} ohne Text")
            if any(c["typ"] != "Charakter" for _ in [0]) and k.endswith("2") and c["typ"] != "Charakter": probs.append(f"{c['id']} Stapel 2 nicht Charakter")
    for s in "FS":
        used = {c["kname"] for c in alle(s)}
        for n in KAMPF[s]:
            if n not in used: probs.append(f"Kampfeffekt {s}/{n} ungenutzt")
        ts = [c["title"] for c in alle(s)]
        if len(set(ts)) != len(ts): probs.append(f"{s}: doppelte Titel")
        sl = [slug(n) for n in KAMPF[s]]
        if len(set(sl)) != len(sl): probs.append(f"{s}: doppelte Slugs")
    return probs

if __name__ == "__main__":
    print("Probleme:", check())
    for k, d in DECKS.items(): print(k, len(d), "Karten; mit Bedingung:", sum(1 for c in d if c["cond"]))
    for s in "FS": print("Kampfeffekte", s, len(KAMPF[s]), "mit Bedingung", sum(1 for e in KAMPF[s].values() if e["cond"]))
    for s in "FS":
        for t in ("Charakter", "Armee", "Rekrutierung"):
            cs = [c for c in alle(s) if c["typ"] == t]
            print(s, t, len(cs), {p: sum(1 for c in cs if c["sp"] in ("B", p)) for p in SP[s] if p != "B"})
