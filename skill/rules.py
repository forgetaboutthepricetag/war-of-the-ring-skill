# Regelregister: rid -> dict(page, kap, anchors[], why[, faq])
R = {}
K = {3: "Kapitel I: Einführung", 4: "Kapitel II: Spielmaterial", 14: "Kapitel III: Spielaufbau", 18: "Kapitel IV: Die Spielrunde",
     22: "Kapitel V: Ereigniskarten", 24: "Kapitel VI: Armeen und Kämpfe", 34: "Kapitel VII: Politik in Mittelerde",
     36: "Kapitel VIII: Die Gemeinschaft des Rings", 40: "Kapitel IX: Die Jagd nach dem Ring", 44: "Kapitel X: Ende des Spiels",
     45: "Kapitel XI: Regeln für 3 und 4 Spieler"}
def kap(page):
    best = None
    for p in sorted(K):
        if page >= p: best = K[p]
    return best
def r(rid, page, anchors, why):
    R[rid] = dict(page=page, kap=kap(page), anchors=list(anchors), why=why)
def alm(rid, page, sect, why, text):
    R[rid] = dict(page=page, kap="Almanach (Roy & Ivar), Abschnitt „%s“" % sect, anchors=[], why=why,
                  faq=dict(edition="Card Almanac v98 von Roy & Ivar (Englisch), Zusatzregel, nicht im deutschen Regelheft",
                           url="Projektdokument War_of_the_Ring_Almanac_v98.pdf", text=text))

# --- Aktionswürfel / Passen / Elbenringe (S. 19-21)
r("passen", 19, ["Ein Spieler, der weniger unbenutzte Aktionswürfel hat als sein Gegner"], "Passen darf nur, wer weniger unbenutzte Aktionswürfel hat als der Gegner.")
r("elbenring_einmal", 21, ["Pro Runde darf jeder Spieler höchstens einen Elbenring einsetzen."], "Pro Runde darf jeder Spieler höchstens einen Elbenring einsetzen.")
r("elbenring_besitz", 21, ["Die Marker liegen so lange (mit der „Ring“-Seite nach oben)"], "Einsetzbar ist nur ein Elbenringmarker in deinem Besitz.")
r("elbenring_wille", 21, ["Der Spieler der Freien Völker darf einen Würfel nicht auf das Symbol „Wille des Westens“ drehen."], "Die Freien Völker dürfen einen Würfel nicht auf „Wille des Westens“ drehen.")
r("elbenring_auge", 21, ["Er darf jedoch nicht einen Aktionswürfel, der bereits ein „Auge“ zeigt"], "Ein Würfel, der bereits ein „Auge“ zeigt, darf nicht gedreht werden.")
# --- Ereigniskarten (S. 22, 29, 46)
r("karte_symbol", 22, ["über ein gewürfeltes Symbol, das mit dem Symbol in der oberen rechten Kartenecke übereinstimmt"], "Eine Ereigniskarte kann nur über das Ereignissymbol oder das Symbol in der oberen rechten Kartenecke gespielt werden.")
r("karte_bedingung", 22, ["Wenn die Bedingung nicht vollständig erfüllt ist, kann die Karte nicht gespielt werden."], "Ist die Ausspielbedingung nicht vollständig erfüllt, kann die Karte nicht gespielt werden.")
r("stapel_leer", 22, ["Der Spieler kann einfach keine weiteren Karten von diesem Stapel ziehen"], "Aus einem leeren Stapel kann keine Karte gezogen werden.")
r("kampfkarte_bedingung", 29, ["Einige Kampfkarten haben bestimmte Bedingungen"], "Ist die Bedingung der Kampfkarte nicht erfüllt, darf sie nicht gespielt werden.")
r("karte_spieler", 46, ["Das Symbol in der rechten unteren Ecke der oberen Kartenhälfte zeigt an, welcher Spieler diese Ereigniskarte spielen kann."], "Nur Karten mit deinem Spielersymbol oder ohne Spielersymbol darfst du spielen.")
# --- Charaktere / Schergen (S. 24)
r("stufe0", 24, ["Ein Charakter mit Stufe 0 kann nicht bewegt werden"], "Ein Charakter mit Stufe 0 kann nicht bewegt werden.")
r("gef_keine", 24, ["Alle Gefährten bewegen, die nicht Teil der Gemeinschaft sind."], "Bewegt werden nur Gefährten, die nicht Teil der Gemeinschaft sind.")
r("gef_belagert", 24, ["Sie können eine Region mit eigener Festung, die vom Gegner belagert wird, nicht betreten oder verlassen"], "Gefährten können eine eigene, vom Gegner belagerte Festung nicht betreten oder verlassen.")
r("nazgul_festung", 24, ["Die einzige Einschränkung ist, dass Nazgül auf diese Weise nie in eine Region mit Festung bewegt werden dürfen"], "Nazgûl dürfen nicht in eine Region mit Festung der Freien Völker, es sei denn, diese wird belagert.")
r("scherge_festung", 24, ["nicht in Regionen mit Festung, welche die Freien Völker halten"], "Schergen dürfen ohne Armee nicht in eine Region mit Festung der Freien Völker, es sei denn, der Schatten belagert sie.")
r("saruman_orthanc", 24, ["Saruman kann die Region „Orthanc“ nie verlassen."], "Saruman kann Orthanc nie verlassen.")
r("mund_3", 24, ["Saurons Mund kann alleine bis zu 3 Regionen"], "Saurons Mund kann allein höchstens 3 Regionen weit bewegt werden.")
r("mund_belagert", 24, ["kann keine Region mit Festung betreten oder verlassen, die vom Gegner belagert wird"], "Saurons Mund kann eine vom Gegner belagerte Festung weder betreten noch verlassen.")
# --- Rekrutieren (S. 20, 26)
r("rekr_im_krieg", 26, ["Über einen Rekrutierungswürfel können nur solche Verstärkungen ins Spiel gebracht werden, deren Nation „Im Krieg“ ist."], "Über einen Rekrutierungswürfel können nur Verstärkungen von Nationen „Im Krieg“ rekrutiert werden.")
r("rekr_nation", 26, ["stellt sie in eine Stadt, ein Dorf oder eine Festung der Nation, zu der die Figur gehört."], "Rekrutiert wird nur in eine Stadt, ein Dorf oder eine Festung der Nation der Figur.")
r("rekr_nazgul_festung", 26, ["Nazgül werden immer in Festungen Saurons rekrutiert."], "Nazgûl werden immer in Festungen Saurons rekrutiert.")
r("rekr_siedlungen", 26, ["müssen diese immer in zwei unterschiedliche Siedlungen gestellt werden."], "Zwei Figuren müssen in zwei unterschiedliche Siedlungen gestellt werden.")
r("rekr_erobert", 26, ["In Siedlungen, die der Gegner erobert hat"], "In vom Gegner eroberten Siedlungen können keine eigenen Figuren rekrutiert werden.")
r("rekr_belagert", 26, ["In Festungen, die vom Gegner belagert werden (siehe Seite 31-32), können Figuren nur über Ereigniskarten rekrutiert werden."], "In vom Gegner belagerten Festungen kann nur über Ereigniskarten rekrutiert werden.")
r("rekr_frei", 20, ["eigenen Siedlung einer freien Region"], "Rekrutiert wird nur in Siedlungen in freien Regionen.")
r("rekr_vorhanden", 26, ["Es können nur so viele Figuren rekrutiert werden, wie im Spiel vorhanden sind."], "Es können nur so viele Figuren rekrutiert werden, wie in den Verstärkungen vorhanden sind.")
alm("rekr_nazgul_krieg", 15, "The Eagles are Coming!“ C 18", "Nazgûl haben keine Nation, ihre Rekrutierung über einen Rekrutierungswürfel setzt aber voraus, dass Sauron „Im Krieg“ ist.",
    "„Nazgûl have no Nation (even though they require Sauron to be ‘At War’ to recruit)“")
R["rekr_nazgul_krieg"]["kap"] = "Almanach (Roy & Ivar), Karte „The Eagles are Coming!“ C 18"
# --- Armeen bewegen (S. 27)
r("charakterwuerfel_armee", 27, ["diese Armee muss mindestens einen Anführer oder Charakter beinhalten"], "Mit einem Charakterwürfel kann nur eine Armee bewegt werden, die einen Anführer oder Charakter enthält.")
r("teilung_charakterwuerfel", 27, ["muss mindestens ein Anführer oder Charakter mit bewegt werden"], "Wird eine Armee per Charakterwürfel geteilt, muss mindestens ein Anführer oder Charakter mitziehen.")
r("anfuehrer_allein", 8, ["Anführer können nicht alleine bewegt werden"], "Anführer können nicht alleine bewegt werden; sie müssen immer Teil einer Armee sein.")
r("gegn_einh_bewegen", 27, ["Eine Armee kann nicht in eine Region bewegt werden, in der gegnerische Einheiten stehen."], "Eine Armee kann nicht in eine Region mit gegnerischen Einheiten bewegt werden.")
r("zweimal", 27, ["solange keine Figur zweimal mit derselben Aktion bewegt wird"], "Keine Figur darf innerhalb derselben Aktion zweimal bewegt werden.")
alm("belagert_verlassen", 20, "„Through a Day and a Night“ A 12", "Eine Armee kann eine belagerte Festung, in der sie steht, nicht verlassen.",
    "„into or out of a Stronghold besieged by a Shadow Army“")
R["belagert_verlassen"]["kap"] = "Almanach (Roy & Ivar), Karte „Through a Day and a Night“ A 12"
r("meer", 10, ["Seen und Meere sind keine Regionen und können nicht betreten oder passiert werden."], "Seen und Meere sind keine Regionen und können nicht betreten werden.")
r("schwarz", 10, ["ist eine unpassierbare Grenze, die nicht überschritten werden kann"], "Eine dicke schwarze Linie ist eine unpassierbare Grenze.")
# --- Angriff (S. 28, 31, 32)
r("keine_einheiten_kampf", 28, ["Eine gegnerische Armee in einer angrenzenden Region angreifen."], "Angegriffen wird eine gegnerische Armee in einer angrenzenden Region.")
r("keine_belagerung", 28, ["Eine Belagerung oder einen Ausfall gegen eine gegnerische Armee in derselben Region starten"], "Eine Belagerung oder einen Ausfall gibt es nur gegen eine gegnerische Armee in derselben Region.")
r("charakterwuerfel_angriff", 28, ["muss die Armee, mit der er angreifen will, mindestens einen Anführer oder Charakter beinhalten"], "Mit einem Charakterwürfel kann nur eine Armee mit Anführer oder Charakter angreifen.")
r("nachhut", 28, ["Sowohl die angreifende Armee als auch die Nachhut müssen mindestens eine Einheit beinhalten."], "Angreifende Armee und Nachhut müssen jeweils mindestens eine Einheit enthalten.")
r("nachhut_pflicht", 28, ["muss die Armee geteilt werden"], "Figuren von Nationen, die nicht „Im Krieg“ sind, müssen in der Nachhut bleiben.")
r("belagerte_angriff", 32, ["Eine Armee in einer belagerten Festung kann nur von einer Armee in derselben Region angegriffen werden."], "Eine Armee in einer belagerten Festung kann nur von einer Armee in derselben Region angegriffen werden.")
r("kein_ausfall", 32, ["Eine belagerte Armee kann in Phase 5 (Aktionen ausführen) über einen Aktionswürfel die belagernde Armee angreifen."], "Einen Ausfall kann nur eine belagerte Armee machen.")
r("rueckzug_frei", 31, ["muss er seine Armee in eine angrenzende freie Region bewegen"], "Ein Rückzug führt nur in eine angrenzende freie Region.")
# --- Politik (S. 34-35)
r("dipl_passiv", 34, ["Solange eine Nation passiv ist, kann ihr Marker nicht"], "Eine passive Nation kann nicht auf „Im Krieg“ gezogen werden.")
r("nicht_im_krieg_angriff", 35, ["Sie können nicht angreifen (wohl aber verteidigen)."], "Figuren friedlicher Nationen können nicht angreifen; sie müssen in der Nachhut bleiben.")
r("friedlich_bewegen", 35, ["aber keine Region einer anderen Nation betreten (auch nicht einer befreundeten)"], "Figuren friedlicher Nationen dürfen keine Region einer anderen Nation betreten.")
# --- Gemeinschaft (S. 38-39)
r("zeigen_versteckt", 38, ["entscheiden, dass die Gemeinschaft sich zeigt"], "Die Gemeinschaft kann sich nur zeigen, wenn sie versteckt ist (Phase 2).")
r("fortschritt_entdeckt", 39, ["Die Gemeinschaft kann nur bewegt werden, wenn sie versteckt ist."], "Die Gemeinschaft kann nur bewegt werden, wenn sie versteckt ist.")
r("verstecken_nur_entdeckt", 39, ["um den Gemeinschaftsmarker von der „Entdeckt“-Seite wieder auf die „Versteckt“-Seite zu drehen."], "Nur eine entdeckte Gemeinschaft kann wieder versteckt werden.")
r("trennen_mordor", 39, ["außer die Gemeinschaft ist auf der Mordorleiste"], "Auf der Mordorleiste dürfen Gefährten nicht getrennt werden.")
r("trennen_weite", 39, ["plus so viele Regionen, wie seine Stufe angibt"], "Getrennte Gefährten dürfen höchstens so viele Regionen weit bewegt werden, wie der Gemeinschaftsmarker angibt, plus Stufe (Gruppe: höchste Stufe).")
# --- 3 und 4 Spieler (S. 45-46)
r("eigene_nationen", 45, ["Jeder Spieler kann Aktionswürfel und Ereigniskarten nur für Figuren seiner eigenen Nationen einsetzen"], "Aktionswürfel und Ereigniskarten nur für Figuren der eigenen Nationen.")
r("gemischte_armee", 46, ["Nur der Spieler, der die Armee führt, darf sie bewegen und mit ihr angreifen."], "Eine gemischte Armee darf nur der Spieler bewegen oder damit angreifen, der sie führt.")
r("nur_hexenkoenig", 46, ["aber nur der Hexenkönig-Spieler darf neue Nazgül rekrutieren"], "Neue Nazgûl darf nur der Hexenkönig-Spieler rekrutieren.")
r("drei_folgeaktion", 46, ["Der Spieler der Freien Völker darf keine zwei aufeinander folgenden Aktionen für dieselbe Nation ausführen"], "Im Spiel zu dritt darf der Spieler der Freien Völker keine zwei aufeinander folgenden Aktionen für dieselbe Nation ausführen.")
# --- Almanach: Charaktere ins Spiel bringen
alm("saruman_einmal", 8, "Saruman, Corrupted Wizard", "Saruman kann nur einmal pro Spiel ins Spiel gebracht werden.", "„he may only be brought into play once per game“")

# Kartenregeln (Schergen-, Gefährten-, Ereignis- und Kampfkarten) aus den Kartentexten
r("gef_weite", 24, ["bewegt werden, wie ihre Stufe angibt"], "Gefährten dürfen höchstens so viele Regionen weit bewegt werden, wie ihre Stufe angibt (Gruppe: höchste Stufe).")
r("dipl_imkrieg", 35, ["auf dem untersten Feld der Politikleiste liegt"], "Eine Nation „Im Krieg“ liegt bereits auf dem untersten Feld der Politikleiste; der Marker kann nicht weiter bewegt werden.")
r("entdeckt_stadt", 38, ["darf die Gemeinschaft ihre Bewegung aber nicht in"], "Wird die Gemeinschaft entdeckt, darf sie ihre Bewegung nicht in einer Region beenden, in der die Freien Völker eine Stadt oder Festung halten.")
r("ratgeber_stufe", 37, ["muss der neue Ratgeber (mit) die höchste"], "Der neue Ratgeber muss (mit) die höchste Stufe innerhalb der Gemeinschaft haben.")
r("mordor_ort", 43, ["in Minas Morgul oder Morannon"], "Mordor betreten kann die Gemeinschaft nur, wenn sie in Phase 2 in Minas Morgul oder Morannon ist.")
r("jagd_max", 19, ["Er kann höchstens so viele Aktionswürfel der"], "Der Schatten darf höchstens so viele Würfel der Jagd zuweisen, wie Gefährten in der Gemeinschaft sind; einen Würfel darf er immer zuweisen.")
r("belagert_angriff", 32, ["Eine belagerte Armee kann in Phase 5"], "Aus einer belagerten Festung ist nur ein Ausfall gegen die belagernde Armee in derselben Region möglich.")
R["belagert_angriff"]["faq"] = dict(edition="Card Almanac v98 von Roy & Ivar (Englisch), Zusatzregel, nicht im deutschen Regelheft", url="Projektdokument War_of_the_Ring_Almanac_v98.pdf", text="„into or out of a Stronghold besieged by a Shadow Army“ (Karte „Through a Day and a Night“ A 12: eine belagerte Armee kann die Festung nicht verlassen)")
import kartenregeln  # noqa: E402
