"""Regeln aus den Kartentexten: Schergen (K1), Gefährten (K2), Ereigniskarten-Bedingungen (K3), Kampfeffekte (K4)."""
import rules, cards
R = rules.R

def karte_regel(rid, why, quelle, lines, mark, faq=None):
    """Regel mit Quelle = Karte (ohne Regelheft-Seite). faq: optionale Almanach-Ergänzung (nur Zusatz)."""
    assert any(mark in l for l in lines), (rid, mark)
    R[rid] = dict(page=None, kap=quelle, anchors=[], why=why, karte=dict(quelle=quelle, lines=list(lines), mark=mark))
    if faq: R[rid]["faq"] = faq

def almanach(sect, page, text):
    return dict(edition="Card Almanac v98 von Roy & Ivar (Englisch), Zusatzregel, nicht auf der deutschen Karte", url="Projektdokument War_of_the_Ring_Almanac_v98.pdf",
                text=text, sect=sect, page=page)

SARUMAN = "Schergenkarte 1/3: Saruman, Verdorbener Zauberer (Schatten)"
MUND = "Schergenkarte 2/3: Saurons Mund, Befehlshaber von Barad-Dûr (Schatten)"
HK = "Schergenkarte 3/3: Der Hexenkönig, Der Schwarze Heermeister (Schatten)"
L_SAR = ["Wenn Isengart „Im Krieg“ ist und Orthanc vom Schatten gehalten wird (auch unter Belagerung), kannst du einen Rekrutierungswürfel einsetzen, um Saruman nach Orthanc zu stellen.", "Saruman kann Orthanc nicht verlassen."]
L_MUND = ["Wenn die Gemeinschaft auf der Mordorleiste ist oder alle Nationen der Freien Völker „Im Krieg“ sind, kannst du einen Rekrutierungswürfel einsetzen, um Saurons Mund in eine beliebige Region der Sauron-Nation zu stellen, in der eine Festung vom Schatten gehalten wird (egal, ob belagert oder nicht)."]
L_HK = ["Wenn Sauron und mindestens eine Nation der Freien Völker „Im Krieg“ sind, kannst du einen Rekrutierungswürfel einsetzen, um den Hexenkönig in eine Region zu stellen, in der eine Schatten-Armee mit mindestens einer Sauron-Einheit steht.", "Alle Nationen der Freien Völker werden aktiviert."]
GANDALF = "Gefährtenkarte 8/11: Gandalf der Weiße, Bote aus dem Westen (Freie Völker)"
ARAGORN = "Gefährtenkarte 9/11: Aragorn, Erbe des Isildur (Freie Völker)"
L_GAN = ["Wenn Gandalf der Graue entfernt wurde oder die Gemeinschaft verlassen hat und ein Scherge im Spiel ist (oder war), kannst du einen „Wille des Westens“-Würfel einsetzen, um Gandalf den Weißen ins Spiel zu bringen.", "Wenn Gandalf der Graue auf dem Spielplan ist, ersetze ihn durch Gandalf den Weißen; wenn nicht, stelle Gandalf den Weißen nach Fangorn oder in eine von den Freien Völkern gehaltene Elben-Festung (selbst wenn sie belagert wird)."]
L_ARA = ["Wenn Streicher in Minas Tirith, Dol Amroth oder Pelargir ist, und die Freien Völker diese Siedlung halten (selbst unter Belagerung), kannst du einen „Wille des Westens“-Würfel einsetzen, um Streicher durch Aragorn zu ersetzen."]

# --- K1 Schergen: deutsche Karte als Quelle, Almanach nur als Zusatz
karte_regel("saruman_krieg", "Saruman kommt nur ins Spiel, wenn Isengart „Im Krieg“ ist.", SARUMAN, L_SAR, "Wenn Isengart „Im Krieg“ ist")
karte_regel("saruman_orthanc_erobert", "Saruman kommt nur ins Spiel, wenn Orthanc vom Schatten gehalten wird (auch unter Belagerung); bei erobertem Orthanc ist das nicht der Fall.", SARUMAN, L_SAR, "Orthanc vom Schatten gehalten wird (auch unter Belagerung)",
            almanach("Saruman, Corrupted Wizard", 8, "„may not enter play if Orthanc is conquered and a Shadow Army has besieged it“"))
karte_regel("hk_krieg_sauron", "Der Hexenkönig kommt nur ins Spiel, wenn Sauron „Im Krieg“ ist.", HK, L_HK, "Wenn Sauron und mindestens eine Nation der Freien Völker „Im Krieg“ sind")
karte_regel("hk_krieg_fv", "Der Hexenkönig kommt nur ins Spiel, wenn mindestens eine Nation der Freien Völker „Im Krieg“ ist.", HK, L_HK, "Wenn Sauron und mindestens eine Nation der Freien Völker „Im Krieg“ sind")
karte_regel("hk_armee", "Der Hexenkönig wird zu einer Schatten-Armee mit mindestens einer Sauron-Einheit gestellt.", HK, L_HK, "in eine Region zu stellen, in der eine Schatten-Armee mit mindestens einer Sauron-Einheit steht")
karte_regel("mund_bedingung", "Saurons Mund kommt nur ins Spiel, wenn die Gemeinschaft auf der Mordorleiste ist oder alle Nationen der Freien Völker „Im Krieg“ sind.", MUND, L_MUND,
            "Wenn die Gemeinschaft auf der Mordorleiste ist oder alle Nationen der Freien Völker „Im Krieg“ sind")
karte_regel("mund_festung", "Saurons Mund wird nur in eine vom Schatten gehaltene Festung der Sauron-Nation gestellt, nicht in eine eroberte und nicht nach Orthanc, Umbar oder Angmar.", MUND, L_MUND,
            "in eine beliebige Region der Sauron-Nation zu stellen, in der eine Festung vom Schatten gehalten wird (egal, ob belagert oder nicht)",
            almanach("The Mouth of Sauron, Lieutenant of Barad-dûr", 9, "„any unconquered Sauron Stronghold (i.e., cannot be Orthanc, Umbar or Angmar“"))
# --- K2 Gefährten
karte_regel("gandalf_grau", "Gandalf der Weiße kommt nur ins Spiel, wenn Gandalf der Graue entfernt wurde oder die Gemeinschaft verlassen hat.", GANDALF, L_GAN, "Wenn Gandalf der Graue entfernt wurde oder die Gemeinschaft verlassen hat")
karte_regel("gandalf_scherge", "Gandalf der Weiße kommt nur ins Spiel, wenn ein Scherge im Spiel ist oder war.", GANDALF, L_GAN, "ein Scherge im Spiel ist (oder war)")
karte_regel("aragorn_ort", "Aragorn ersetzt Streicher nur, wenn Streicher in Minas Tirith, Dol Amroth oder Pelargir ist.", ARAGORN, L_ARA, "Wenn Streicher in Minas Tirith, Dol Amroth oder Pelargir ist")
karte_regel("aragorn_siedlung", "Aragorn ersetzt Streicher nur, wenn die Freien Völker die Siedlung halten (auch unter Belagerung).", ARAGORN, L_ARA, "die Freien Völker diese Siedlung halten (selbst unter Belagerung)")

# --- K3 Spielbedingungen der Ereigniskarten, K4 Kampfeffekte
def cid(c): return c["id"].replace("-", "_")
for _c in [c for c in cards.alle("F") + cards.alle("S") if c["cond"]]:
    R[f"kb_{cid(_c)}"] = dict(page=22, kap=rules.kap(22), anchors=list(R["karte_bedingung"]["anchors"]),
        why=f"Die Karte „{_c['title']}“ verlangt: „{_c['cond']}“ Ist die Bedingung nicht erfüllt, kann die Karte nicht gespielt werden.",
        karte=dict(quelle=f"Ereigniskarte „{_c['title']}“ ({cards.quelle(_c)})", lines=_c["lines"], mark=_c["cond"]))
for _s in "FS":
    for _n, _e in cards.KAMPF[_s].items():
        if _e["cond"]:
            R[f"kk_{_s}_{cards.slug(_n)}"] = dict(page=29, kap=rules.kap(29), anchors=list(R["kampfkarte_bedingung"]["anchors"]),
                why=f"Der Kampfeffekt „{_n}“ verlangt: „{_e['cond']}“ Ist die Bedingung nicht erfüllt, darf die Karte nicht gespielt werden.",
                karte=dict(quelle=f"Kampfeffekt „{_n}“ ({cards.SEITE[_s]})", lines=_e["lines"], mark=_e["cond"]))
