"""Spielhilfe: Themen zum Nachschlagen. Jeder Eintrag: (Kurzfassung, Seite, Anker im Regelheft-Text).
THEMEN[key] = (Label, [(Text, Seite, Anker), ...])"""

THEMEN = {
    "wuerfelseiten": ("Würfelseiten", [
        ("Freie Völker: Charakter (auf zwei Seiten), Rekrutierung, Ereignis, Rekrutierung/Armee, Wille des Westens. Ein reines Armee-Symbol gibt es nicht.", 19, "Die Aktionswürfel der Freien Völker haben auf zwei Seiten"),
        ("Schatten: Charakter, Armee, Rekrutierung, Ereignis, Rekrutierung/Armee, Auge.", 19, "Die Aktionswürfel der Freien Völker haben auf zwei Seiten"),
        ("Rekrutierung/Armee: eine beliebige Aktion aus „Rekrutierung“ oder „Armee“.", 21, "Eine beliebige Aktion ausführen, die unter"),
    ]),
    "einstieg": ("Einstieg für neue Spieler", [
        ("Offizielles interaktives Tutorial von Ares und Dized: kostenlos in der Dized-App (Android, iOS) und im Web, nur auf Englisch: https://rules.dized.com/game/QyWMz3nySiqXu-1OHZ9PIg/aI974j38SuubaNwq1tJdHA/chapter-i-introduction", None, None),
    ]),
    "runde": ("Rundenablauf", [
        ("Phase 1: Würfel bereitlegen (benutzte plus hinzugekommene, minus entfernte), dann zieht jeder Spieler je 1 Karte von jedem eigenen Ereigniskartenstapel.", 18, "Jeder Spieler legt die Würfel bereit"),
        ("Phase 2: Die Freien Völker können die Gemeinschaft sich zeigen lassen; am Ende der Phase kann der Ratgeber ausgetauscht werden.", 18, "auch den Ratgeber der Gemeinschaft austauschen"),
        ("Phase 3: Der Schatten weist der Jagd Aktionswürfel zu (mindestens 1, wenn die Freien Völker in Phase 1 Würfel vom Jagdfeld zurückgenommen haben; höchstens so viele wie Gefährten in der Gemeinschaft).", 18, "Der Schatten-Spieler kann jetzt Aktionswürfel auf das"),
        ("Phase 4: Beide werfen ihre Würfel; der Schatten legt alle Augen sofort auf das Jagdfeld.", 18, "Dann legt der Schatten-Spieler sofort alle"),
        ("Phase 5: Abwechselnd je einen Würfel einsetzen, die Freien Völker beginnen.", 18, "Der Spieler der Freien Völker führt die erste Aktion aus"),
        ("Phase 6: Prüfen, ob ein militärischer Sieg vorliegt; sonst beginnt eine neue Runde.", 18, "Hier prüfen die Spieler, ob einer der beiden einen"),
    ]),
    "wuerfel": ("Aktionswürfel und Symbole", [
        ("Start: Schatten 7 Würfel, Freie Völker 4. Je 1 Würfel kommt hinzu für Saruman, den Hexenkönig, Saurons Mund, Aragorn und Gandalf den Weißen; die Änderung wirkt ab der nächsten Runde.", 18, "Der Schatten-Spieler beginnt das Spiel mit 7 Würfeln"),
        ("Die Würfel der Freien Völker haben zwei Charakter-Seiten; Armee gibt es dort nur zusammen mit Rekrutierung.", 18, "taucht nur in Kombination mit dem"),
        ("Rekrutierung/Armee: eine beliebige Aktion aus „Rekrutierung“ oder „Armee“ ausführen.", 21, "Eine beliebige Aktion ausführen, die unter"),
        ("Wille des Westens: auf ein beliebiges anderes Symbol der Freien Völker drehen oder Gandalf den Weißen bzw. Aragorn ins Spiel bringen.", 21, "können sobald sie eingesetzt werden auf eine"),
        ("Auge: Würfel mit Auge kommen sofort auf das Jagdfeld.", 21, "Alle Würfel, die nach dem Wurf das Symbol"),
        ("Nach der Aktion wird der Würfel beiseite gelegt; wer die Gemeinschaft bewegt, legt den Würfel nach der Jagd auf das Jagdfeld.", 19, "legt er den entsprechenden Aktionswürfel für die nächste Runde"),
        ("Passen darf, wer weniger unbenutzte Würfel hat als der Gegner; eine Aktion verfallen lassen darf man immer.", 19, "Ein Spieler, der weniger unbenutzte Aktionswürfel hat als"),
    ]),
    "elbenringe": ("Elbenringe", [
        ("Wer am Zug ist, kann einen Elbenring einsetzen, um einen unbenutzten Würfel auf eine beliebige Seite zu drehen, und führt danach normal eine Aktion aus.", 21, "kann er einen Elbenring einsetzen, um einen"),
        ("Die Freien Völker geben den eingesetzten Ring mit der Auge-Seite an den Schatten; setzt der Schatten ihn ein, wird er aus dem Spiel genommen.", 21, "dreht er einen der Marker"),
        ("Höchstens ein Elbenring pro Spieler und Runde; die Freien Völker dürfen nicht auf „Wille des Westens“ drehen.", 21, "Pro Runde darf jeder Spieler höchstens einen Elbenring"),
        ("Der Schatten darf auf „Auge“ drehen (Würfel sofort aufs Jagdfeld, keine Aktion), aber keinen Würfel, der schon ein Auge zeigt, umdrehen.", 21, "Der Schatten-Spieler darf einen Würfel auch auf das"),
    ]),
    "karten": ("Ereigniskarten und Kampfkarten", [
        ("Jeder Spieler hat einen Charakter- und einen Strategiestapel; in Phase 1 zieht er von jedem eine Karte.", 22, "müssen beide Spieler je eine Karte von jedem"),
        ("Handkartenlimit 6 (zu viert 4); überzählige Karten sofort verdeckt abwerfen.", 22, "muss sofort überzählige Karten abwerfen"),
        ("Ein leerer Stapel wird nicht neu gemischt.", 22, "werden die abgeworfenen Karten nicht neu gemischt"),
        ("Spielen über ein Ereignis-Symbol oder ein Symbol, das zum Symbol oben rechts auf der Karte passt; die Bedingung muss vollständig erfüllt sein.", 22, "über ein gewürfeltes Symbol, das mit dem Symbol in"),
        ("Kartentext hat Vorrang; alle anderen Regeln gelten weiter. Was nicht ganz ausführbar ist, wird so weit wie möglich ausgeführt.", 22, "Die meisten Karten erlauben einem Spieler Dinge"),
        ("Zu Beginn jeder Kampfrunde kann jeder Spieler eine Karte als Kampfkarte spielen (unterer Kartenteil); am Ende der Kampfrunde wird sie abgeworfen.", 29, "Am Anfang jeder Kampfrunde kann jeder Spieler eine"),
        ("Angreifer sagt zuerst an, dann der Verteidiger; gleichzeitig aufdecken; niedrigere Initiativzahl zuerst, bei Gleichstand die Karte des Verteidigers.", 29, "Falls beide Karten die gleiche Initiativzahl haben"),
    ]),
    "armeen": ("Armeen, Bewegung, Rekrutierung", [
        ("Alle Einheiten, Anführer und Charaktere einer Seite in einer Region bilden eine Armee; höchstens 10 Einheiten pro Region.", 26, "In jeder Region können höchstens 10 Einheiten"),
        ("Freie Region: keine gegnerische Armee und keine vom Gegner gehaltene Siedlung; eine vom Gegner gehaltene Festung zählt als frei, wenn man sie selbst belagert.", 10, "Eine Region gilt für einen Spieler als"),
        ("Anführer können nicht allein bewegt werden; ein Anführer ohne Armee wird sofort vom Spielplan genommen.", 8, "Anführer können nicht alleine bewegt werden"),
        ("Armeewürfel: zwei verschiedene Armeen je eine Region weit; Charakterwürfel: eine Armee mit Anführer oder Charakter.", 27, "kann er zwei verschiedene Armeen bewegen"),
        ("Nur in freie Regionen oder in Regionen mit gegnerischer Siedlung ohne gegnerische Einheiten; nie über dicke schwarze Linien; friedliche Nationen nicht in Regionen anderer Nationen.", 27, "Eine Armee kann nur in eine freie Region"),
        ("Rekrutierung nur für Nationen „Im Krieg“: 2 Reguläre, 2 Anführer/Nazgûl, 1 Reguläre und 1 Anführer/Nazgûl oder 1 Elite, in Siedlungen der eigenen Nation.", 26, "Über einen Rekrutierungswürfel kann ein Spieler die"),
        ("Zwei Figuren in zwei verschiedene Siedlungen; nicht in eroberten oder belagerten Siedlungen; Nazgûl nur in Festungen Saurons.", 26, "müssen diese immer in zwei unterschiedliche"),
    ]),
    "charaktere": ("Charaktere bewegen", [
        ("Charakterwürfel: Die Freien Völker bewegen alle Gefährten außerhalb der Gemeinschaft, der Schatten alle Nazgûl und Schergen.", 24, "Ein Charakterwürfel kann wie folgt eingesetzt werden"),
        ("Gefährten: bis zu so viele Regionen wie ihre Stufe (Gruppe: höchste Stufe); Charaktere mit Stufe 0 können nicht bewegt werden.", 24, "bewegt werden, wie ihre Stufe angibt"),
        ("Gefährten werden von gegnerischen Armeen nicht behindert, müssen aber in einer Region mit vom Schatten gehaltener Festung anhalten.", 24, "müssen jedoch anhalten"),
        ("Gefährten können eine eigene, vom Gegner belagerte Festung weder betreten noch verlassen; keine dicken schwarzen Linien.", 24, "Sie können eine Region mit eigener Festung, die vom"),
        ("Nazgûl (auch der Hexenkönig) dürfen in jede Region, außer in eine Festung der Freien Völker, die nicht belagert wird.", 24, "Die einzige Einschränkung ist, dass Nazg"),
        ("Saurons Mund bis zu 3 Regionen weit; Saruman kann Orthanc nicht verlassen (Charakterkarte).", 20, "Saurons Mund (sofern im"),
    ]),
    "kampf": ("Kampfablauf", [
        ("Nur Armeen aus Einheiten von Nationen „Im Krieg“ können angreifen; mit einem Armeewürfel greift nur eine Armee an.", 28, "Nur Armeen aus Einheiten von Nationen"),
        ("Kampfrunde: 1) Kampfkarte, 2) Kampfwurf, 3) Anführer-Neuwurf, 4) Verluste entfernen, 5) Angriff abbrechen oder zurückziehen.", 29, "Eine Kampfkarte spielen (optional)"),
        ("Kampfwurf: Würfel = Kampfstärke (Einheiten), höchstens 5, Treffer bei 5 und 6; Neuwurf so viele Fehlwürfe wie die Führung, höchstens 5.", 30, "Jede gewürfelte 5 oder 6 ist ein Treffer"),
        ("Verluste: je Treffer eine Reguläre entfernen oder eine Elite ersetzen; für je zwei Treffer eine Elite entfernen.", 30, "Für je zwei Treffer kann ein Spieler auch einfach eine"),
        ("Rückzug nur in eine angrenzende freie Region; danach darf der Angreifer sofort in die umkämpfte Region vorrücken.", 31, "Zieht sich der Verteidiger zurück, muss er seine Armee"),
    ]),
    "belagerung": ("Festungen, Belagerung, Eroberung", [
        ("Stadt oder Wehranlage: In der ersten Kampfrunde trifft der Angreifer nur mit 6.", 31, "trifft der Angreifer in der ersten Kampfrunde"),
        ("Festung: Der Verteidiger wählt vor jeder Kampfrunde Feldschlacht oder Rückzug in die Festung (höchstens 5 Einheiten darin). Rückt der Angreifer dann in die Region vor, gilt die Festung als belagert und der Kampf ist zu Ende.", 31, "Feldschlacht oder für den Rückzug in die Festung"),
        ("Belagerungsschlacht: Angreifer trifft nur mit 6, dauert eine Runde, außer der Angreifer ersetzt eine Elite durch eine Reguläre.", 32, "In einer Belagerungsschlacht trifft der Angreifer nur"),
        ("Ausfall: Die belagerte Armee greift den Belagerer an; normale Kampfregeln, bei Abbruch zurück in die Festung.", 32, "Ein Ausfall ist eine Feldschlacht"),
        ("Eine Siedlung ist erobert, wenn eine gegnerische Armee in die Region mit Dorf, Stadt oder leerer Festung zieht oder die Festungsarmee vernichtet wird.", 32, "Eine Siedlung gilt als erobert, wenn"),
        ("Eroberte Stadt 1, Festung 2 Siegpunkte; dort keine Rekrutierung des alten Besitzers.", 32, "rückt er seinen Marker auf der Siegpunktleiste ein Feld vor"),
        ("Rückeroberung: Der Gegner nimmt seinen Eroberungsmarker vom Brett und verliert die Siegpunkte dieser Siedlung.", 32, "dessen Gegner eine Siedlung zurückerobert"),
    ]),
    "politik": ("Politikleiste und „Im Krieg“", [
        ("Erst auf dem untersten Feld ist eine Nation „Im Krieg“; eine passive Nation kann nicht dorthin.", 34, "Solange eine Nation passiv ist, kann ihr Marker nicht"),
        ("Aktivierung: gegnerische Armee betritt eine Region der Nation, Armee der Nation wird angegriffen, Gemeinschaft zeigt sich in Stadt/Festung der Nation, passender Gefährte beendet dort seine Bewegung.", 34, "Eine Nation wird in jedem der folgenden Fälle aktiviert"),
        ("Bewegung: Rekrutierungswürfel oder Ereigniskarte; automatisch, wenn eine Armee der Nation angegriffen oder eine Siedlung erobert wird.", 34, "automatisch ein Feld nach unten bewegt"),
        ("Friedliche Nationen: keine Region einer anderen Nation betreten, nicht angreifen, nicht über Rekrutierungswürfel rekrutieren; Rückzug in fremde Regionen ist erlaubt.", 35, "Für Einheiten und Anführer friedlicher Nationen gelten"),
        ("Gefährten, Schergen und Nazgûl gelten immer als „Im Krieg“.", 35, "Im Prinzip gelten sie von Anfang an als"),
    ]),
    "gemeinschaft": ("Gemeinschaft, Ratgeber, Entdeckung", [
        ("Bewegung: Charakterwürfel, Gemeinschaftsmarker ein Feld vor, danach Jagd; nur möglich, wenn versteckt.", 37, "Jedes Mal, wenn die Gemeinschaft bewegt wird"),
        ("Zeigen (Phase 2): Ringträgerfigur bis zur Zahl des Markers bewegen, Marker auf 0.", 38, "darf der Spieler der Freien Völker die Ringträgerfigur um so viele"),
        ("Zeigt sie sich in einer Stadt oder Festung der Freien Völker, die nicht vom Schatten gehalten wird, sinkt die Macht des Rings um 1.", 39, "die nicht vom Schatten gehalten"),
        ("Entdeckt: Ringträgerfigur bewegen, darf nicht in einer Stadt oder Festung der Freien Völker enden; erst nach dem Verstecken wieder bewegen.", 38, "darf die Gemeinschaft ihre Bewegung aber nicht in"),
        ("Zieht die Ringträgerfigur nach dem Entdecken durch, aus oder in eine Festung des Schattens oder bleibt darin, wird sofort ein weiteres Jagdplättchen gezogen.", 39, "wird sofort ein Jagdplättchen gezogen"),
        ("Ratgeber ist immer der Gefährte mit der höchsten Stufe; Wechsel am Ende von Phase 2 oder wenn sich die Gemeinschaft ändert.", 37, "Ratgeber der Gemeinschaft ist immer der Gefährte mit der"),
        ("Gefährten trennen: Marker plus Stufe weit bewegen; getrennte Gefährten können sich nie wieder anschließen.", 39, "kann er sich ihr nie wieder anschließen"),
    ]),
    "jagd": ("Jagd und Jagdplättchen", [
        ("Jagdwurf: so viele Würfel wie Schatten-Würfel auf dem Jagdfeld (höchstens 5), Erfolg bei 6; +1 je Würfel der Freien Völker auf dem Jagdfeld; eine 1 ist immer Misserfolg.", 41, "Pro Aktionswürfel der Freien Völker auf dem Jagdfeld"),
        ("Neuwurf je zutreffender Aussage: Schatten-Festung, Schatten-Einheit, Nazgûl in der Region der Ringträger.", 41, "pro zutreffender Aussage einen Würfel"),
        ("Bei Erfolg ein Plättchen ziehen: Zahl = Jagdschaden; Auge = Zahl der Erfolge; Entdeckt-Symbol = Gemeinschaft entdeckt.", 41, "entspricht der Jagdschaden der Zahl der im Jagdwurf"),
        ("Reihenfolge: „Bleibt im Spiel“-Karte, Ratgeber-Fähigkeit, Verlust hinnehmen, Ring benutzen, dann ggf. entdeckt.", 42, "Eine erfolgreiche Jagd wird wie folgt abgehandelt"),
    ]),
    "mordor": ("Mordor und Macht des Rings", [
        ("Mordor betreten: in Phase 2 aus Minas Morgul oder Morannon; Ringträgerfigur auf das erste Feld der Mordorleiste, neuer Jagdvorrat.", 43, "in Minas Morgul oder Morannon"),
        ("Auf der Mordorleiste: keine Gefährten trennen; statt Jagdwurf wird ein Plättchen gezogen; Auge = Anzahl Würfel auf dem Jagdfeld; Stopp-Symbol: stehen bleiben.", 43, "erfolgt kein Jagdwurf"),
        ("Wer bis Ende Phase 5 nicht versucht hat, die Gemeinschaft zu bewegen oder zu verstecken, erhöht die Macht des Rings um 1.", 43, "nicht versucht hat, die Gemeinschaft zu bewegen"),
        ("Macht des Rings 12: Der Schatten gewinnt sofort.", 43, "Sobald dieser Marker das Feld mit der 12 erreicht"),
    ]),
    "sieg": ("Siegbedingungen", [
        ("1) Macht des Rings 12 oder mehr: Schatten gewinnt sofort. 2) Ringträger auf den Schicksalsklüften und Macht unter 12: Freie Völker gewinnen sofort.", 44, "Die Ringträger erliegen der Macht des Rings"),
        ("3) Schatten hält Siedlungen der Freien Völker mit mindestens 10 Siegpunkten. 4) Freie Völker halten Siedlungen des Schattens mit mindestens 4 Siegpunkten (beide in Phase 6).", 44, "Der Schatten unterwirft Mittelerde"),
        ("Gleichzeitig erfüllt: die niedrigere Nummer hat Vorrang.", 44, "Wenn zwei oder mehr Siegbedingungen gleichzeitig"),
    ]),
    "mehrspieler": ("Spiel zu dritt und zu viert", [
        ("Zu viert: Gondor (mit Elben) und Rohan (mit Norden und Zwergen) gegen Hexenkönig (Sauron) und Saruman (Isengart, Südländer & Ostlinge).", 45, "Im Spiel zu viert teilen sich die Spieler wie folgt auf"),
        ("Phase 1: Runde 1 je eine Karte von jedem Stapel, danach eine Karte von einem Stapel nach Wahl; Handkartenlimit 4; Tausch einer Karte mit dem Mitspieler.", 45, "In den folgenden Runden zieht jeder Spieler eine Karte von"),
        ("Würfel und Karten nur für eigene Nationen und Figuren; Startspieler entscheiden über Phase 2 und Jagdzuweisung.", 45, "Jeder Spieler kann Aktionswürfel und Ereigniskarten"),
        ("Gemischte Armeen führt der Spieler mit den meisten Einheiten; nur er bewegt und greift an.", 46, "Der Spieler, der die meisten Einheiten beisteuert"),
        ("Zu dritt: ein Spieler der Freien Völker nach 2-Spieler-Regeln, aber keine zwei Aktionen nacheinander für dieselbe Nation.", 46, "darf keine zwei"),
    ]),
}
REIHENFOLGE = ["einstieg", "runde", "wuerfel", "elbenringe", "karten", "armeen", "charaktere", "kampf", "belagerung", "politik", "gemeinschaft", "jagd", "mordor", "sieg", "mehrspieler"]
FREI = None  # Freie Fragen laufen jetzt über den Bereich „Regelfragen“

# Übersichten (aus Kartendaten und Aufbau berechnet), Reihenfolge in der Themenliste nach REIHENFOLGE
UEBERSICHTEN = {"karten_F": "Ereigniskarten Freie Völker", "karten_S": "Ereigniskarten Schatten",
                "kampfeffekte": "Kampfeffekte", "startaufstellung": "Startaufstellung"}
REIHENFOLGE = ["einstieg", "runde", "wuerfel", "wuerfelseiten", "elbenringe", "karten", "karten_F", "karten_S", "kampfeffekte",
               "armeen", "startaufstellung", "charaktere", "kampf", "belagerung", "politik", "gemeinschaft", "jagd", "mordor", "sieg", "mehrspieler"]
SP = {"B": "beide", "G": "Gondor", "R": "Rohan", "H": "Hexenkönig", "Sa": "Saruman"}

def label(k): return UEBERSICHTEN.get(k) or THEMEN[k][0]

def uebersicht(k):
    """Liefert (Titel, HTML-Inhalt, Quelle) einer Übersicht."""
    import cards, aufbau, html
    e = html.escape
    if k.startswith("karten_"):
        side = k[-1]; out = []
        for d, info in cards.DECKINFO.items():
            if info["side"] != side: continue
            stapel = "Strategiekarten" if any(c["typ"] != "Charakter" for c in cards.DECKS[d]) else "Charakterkarten"
            rows = "".join(f"<tr><td>{c['n']}</td><td>{e(c['title'])}<br><small>Kampf: {e(c['kname'])}</small></td><td>{c['typ']}<br><small>{SP.get(c['sp'], c['sp'])}</small></td></tr>" for c in cards.DECKS[d])
            out.append(f"<h4>{stapel} ({len(cards.DECKS[d])})</h4><table><tr><th>Nr.</th><th>Titel</th><th>Typ<br><small>Spieler 3/4</small></th></tr>{rows}</table>")
        return label(k), "".join(out), "Ereigniskarten (Projektdokumente „Ringkrieg_Ereigniskarten_…“); Kartentypen: Regelheft S. 23"
    if k == "kampfeffekte":
        out = []
        for side in "FS":
            rows = ""
            for name, ef in cards.KAMPF[side].items():
                n = sum(1 for c in cards.alle(side) if c["kname"] == name)
                rows += f"<tr><td>{e(name)}</td><td>{e(ef['cond']) if ef['cond'] else 'keine'}</td><td>{n}</td></tr>"
            out.append(f"<h4>{cards.SEITE[side]}</h4><table><tr><th>Effekt</th><th>Ausspielbedingung</th><th>Karten</th></tr>{rows}</table>")
        return label(k), "".join(out), "Kampfeffekte der Ereigniskarten (Projektdokumente); Regeln: Regelheft S. 29"
    if k == "startaufstellung":
        out, nat = [], None
        rows = {}
        for n_, reg, fig in aufbau.ARMEEN: rows.setdefault(n_, []).append(f"<tr><td>{e(reg)}</td><td>{fig}</td></tr>")
        for n_, fig in aufbau.VERST: rows[n_].append(f"<tr><td><i>Verstärkungen</i></td><td>{fig}</td></tr>")
        for n_, r in rows.items(): out.append(f"<h4>{e(n_)}</h4><table>{''.join(r)}</table>")
        return label(k), "".join(out), "Regelheft Kapitel III, Armeeaufbau S. 16/17"
    raise KeyError(k)
