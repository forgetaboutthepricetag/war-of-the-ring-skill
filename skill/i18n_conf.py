"""Sprachkonfiguration für gen_i18n.py (je Sprache: Quelldateien, Beschriftungen, Quellenangaben)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))

EN = dict(
    strings="en_strings.json", anchors="anchors_en.json", kartenzeilen="kartenzeilen_en.json", karten="karten_de_en.json",
    txt="/home/claude/sym/ocr_en",
    card_src=("Event card", "Minion card", "Companion card", "Combat card"),
    faq_quote_only=True,
    faq_src="Official FAQ v1.2 (Ares Games, 09/09/2014), page {n}: “{s}”",
    ex_repl=[("Regelheft, Seite ", "Rulebook, page "), (", S. ", ", p. "), ("Zusatz: Almanach (Roy & Ivar), Abschnitt", "Addition: Card Almanac, section"), ("Zusatz: Almanach (Roy &amp; Ivar), Abschnitt", "Addition: Card Almanac, section")],
    ex_sect_re=r"section „(.*?)“", ex_sect_sub=r"section “\1”",
    alm_ed="Card Almanac v98 (Roy & Ivar, English), additional rule, not in the rulebook",
    alm_url="War of the Ring Card Almanac v98 (project file)",
    alm_note=" (card “Through a Day and a Night” A 12: a besieged Army cannot leave the Stronghold)",
    q_sub=r"“\1”",
    hilfe=dict(
        typ={"Charakter": "Character", "Armee": "Army", "Rekrutierung": "Muster"},
        sp={"B": "both", "G": "Gondor", "R": "Rohan", "H": "Witch-king", "Sa": "Saruman"},
        strat="Strategy cards", char="Character cards", combat="Combat: ", mark="",
        no="No.", title="Title", type="Type<br><small>Player 3/4</small>",
        names_src="Card names: official English names (Card Almanac); card types: Rulebook p. 23",
        none="none", fv="Free Peoples", sh="Shadow", eff="Effect", cond="Play condition", cards="Cards",
        kampf_note='<p><small>Play conditions translated from the German cards, not the official English wording.</small></p>',
        kampf_src="Combat card effects of the Event cards; rules: Rulebook p. 29",
        nat={"Zwerge": "Dwarves", "Elben": "Elves", "Gondor": "Gondor", "Der Norden": "The North", "Rohan": "Rohan", "Isengart": "Isengard", "Sauron": "Sauron", "Südländer & Ostlinge": "Southrons & Easterlings"},
        regular="Regular", elite="Elite", leader="Leader", reinf="Reinforcements",
        setup_src="Rulebook Chapter III, Army Setup p. 16/17", source="Source: ", rulebook="Rulebook ", p="p. "),
)

CONF = {"en": EN}

def _load(lang):
    """Weitere Sprachen: i18n/<lang>/conf.json (gleiche Schlüssel wie EN)."""
    f = f"{HERE}/i18n/{lang}/conf.json"
    if os.path.exists(f):
        c = json.load(open(f, encoding="utf8"))
        c["card_src"] = tuple(c["card_src"]); c["ex_repl"] = [tuple(x) for x in c["ex_repl"]]
        CONF[lang] = c
for _l in ("it", "es", "pt", "pl"): _load(_l)
