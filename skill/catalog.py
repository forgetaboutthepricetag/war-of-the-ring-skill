"""Fragenkatalog Der Ringkrieg. Option = dict(l=Label, to=Ziel, note=None, back=False).
Ziele: Knoten-ID | 'X:<regel>' (unmöglich) | 'E:<id>' (Ende mit Hinweisen) | 'FIN'."""
from rules import R
import cards, spielhilfe

ROLLENCODE = {"Gondor": "G", "Rohan": "R", "Saruman": "Sa", "Hexenkoenig": "H"}
def cards_for(c):
    """Ereigniskarten, die der Spieler dieses Kontexts spielen darf (Spielersymbol: eigenes oder keins)."""
    cs = cards.alle(c.side)
    if c.multi: cs = [x for x in cs if x["sp"] in ("B", ROLLENCODE[c.role])]
    return cs
def cid(x): return x["id"].replace("-", "_")
def eff_rest(lines, cond):
    """Kartentext ohne die Spielbedingung (die wurde vorher abgefragt)."""
    out = list(lines)
    if cond:
        rest = out[0][len(cond):].strip()
        out = ([rest] if rest else []) + out[1:]
    return out
def knote(t, src): return dict(t=t, p=None, a=None, src=src)
POLIT = "Auch Karten, die einen Angriff auslösen, lösen eine politische Reaktion aus."

def note(text, page, anchor): return dict(t=text, p=page, a=anchor)
FAQSRC = "Offizielle FAQ v1.2 (Ares Games, 09.09.2014, Englisch)"
def faq(t, fp, sect, quote): return dict(t=t, p=None, a=None, src=f"{FAQSRC}, S. {fp}: „{sect}“", q=quote)
FAQ = {
 "27": faq("Eine Armee darf pro Runde mehrmals bewegt werden, solange für jede Bewegung ein anderer Aktionswürfel eingesetzt wird.", 1, "Rulebook Clarifications – Page 27 – Army Movement",
           "An Army can move several times per turn, as long as it uses a different Action die for each movement."),
 "41": faq("Muss beim Zeigen der Gemeinschaft wegen einer Fähigkeit oder eines Ereignisses ein Jagdplättchen gezogen werden, wird ein „Entdeckt“-Symbol auf dem Plättchen ignoriert, wenn sich die Gemeinschaft in einer Festung oder Stadt der Freien Völker zeigt, die die Freien Völker halten.", 1, "Rulebook Errata – Page 41 – Hunt Effects when Declaring or Revealing the Fellowship",
           "When this happens, ignore any reveal icon on the drawn tile if the Fellowship has been declared in a Free Peoples Stronghold or City controlled by the Free Peoples."),
 "39": faq("Führt der Weg der Ringträgerfigur beim Entdecken durch mehr als eine Schatten-Festung, die der Schatten noch hält, wird für jede dieser Festungen ein Jagdplättchen gezogen.", 2, "Rulebook Clarifications – Page 39 – The Fellowship in Shadow Strongholds",
           "If the Fellowship’s path is traced through more than one Shadow Stronghold (still controlled by the Shadow player) when it is revealed one Hunt Tile is drawn for each such Stronghold."),
 "22": faq("Erst werden alle Karten gezogen, dann wird auf das Handkartenlimit von 6 abgeworfen. Beispiel: Wer zu Beginn der Phase mit dem Ziehen der Ereigniskarten 6 Karten hält, zieht beide Karten und wirft dann von 8 auf 6 Karten ab.", 1, "Rulebook Clarifications – Page 22 – Drawing Event Cards",
           "All draws are completed before a player needs to discard Event card from his hand, down to the hand limit of six cards"),
 "29": faq("Hat eine Kampfkarte mehr als einen Effekt (z. B. „Mûmakil“), hat sie für jeden Effekt mit anderem Zeitpunkt eine eigene Initiativzahl.", 1, "Rulebook Clarifications – Page 29 – Timing of Combat Cards",
           "If a Combat Card has more than one effect (e.g. “Mûmakil”) it has one initiative number for each effect with a different timing."),
 "34": faq("Ein Gefährte mit dem passenden Nationssymbol aktiviert diese Nation auch dann, wenn er in einer Stadt oder Festung dieser Nation ins Spiel kommt.", 2, "Rulebook Clarifications – Page 34 – Activating Free Peoples Nations",
           "A Companion with the appropriate Nation icon can activate that Nation both when he ends his movement in a City or Stronghold of that Nation and if he enters play in a City or Stronghold of that Nation."),
 "11": faq("„Stadt/Festung/Siedlung der Freien Völker“ (bzw. „des Schattens“) meint auf Charakter- und Ereigniskarten jede Siedlung, die ursprünglich den Freien Völkern (bzw. dem Schatten) gehört, egal wer sie gerade hält, außer die Karte nennt die Kontrolle ausdrücklich.", 1, "Rulebook Clarifications – Page 11 – Settlements",
           "The term “Free Peoples City/Stronghold/Settlement” (or “Shadow City/Stronghold/Settlement”) is used, on Character and Event cards, to refer to any City/Stronghold/Settlement originally belonging to the Free Peoples (or Shadow) player, regardless of which player currently controls it (unless control is explicitly mentioned)."),
 "toten": faq("Mit dieser Karte darf in der Zielregion (Erech, Lamedon oder Pelargir) auch dann rekrutiert werden, wenn der Schatten sie noch hält; die rekrutierten Gondor-Einheiten übernehmen dann die Kontrolle über die Region. Am Ende des Kartentexts ist „falls nötig unter Übernahme der Kontrolle“ zu ergänzen.", 2, "Event Card Clarifications – Dead Men of Dunharrow",
           "Using this card, it is possible to recruit in the target region (Erech, Lamedon or Pelargir), even if the region is still controlled by the Shadow; then, the recruited Gondor units will take control of that region. To clarify, add “taking control if necessary” at the end of the card text."),
}
FAQ_KARTEN = {"Die Toten von Dunharg": ["toten"]}

class Ctx:
    def __init__(s, side, players, role=None): s.side, s.players, s.role = side, players, role
    @property
    def F(s): return s.side == "F"
    @property
    def multi(s): return (s.F and s.players == 4) or ((not s.F) and s.players >= 3)
    @property
    def key(s): return f"{s.side}{s.players}{s.role or ''}"

NATIONEN = {("F", None): ["Zwerge","Elben","Gondor","Der Norden","Rohan"], ("F","Gondor"): ["Gondor","Elben"],
            ("F","Rohan"): ["Rohan","Der Norden","Zwerge"], ("S", None): ["Sauron","Isengart","Südländer & Ostlinge"],
            ("S","Hexenkoenig"): ["Sauron"], ("S","Saruman"): ["Isengart","Südländer & Ostlinge"]}
BORDER = [("Normale Grenze (weiße Linie/Fluss)", None), ("Dicke schwarze Linie", "X:schwarz"), ("Meer oder See", "X:meer")]

def build(c):
    N, E = {}, {}
    F, S = c.F, not c.F
    cur = dict(die=None, army=None)
    def o(l, to, nt=None, back=False): return dict(l=l, to=to, note=nt, back=back)
    def q(i, text, opts, kind="choice", **kw):
        if i.startswith("M2_"): text = "Zweite Armee: " + text
        N[i] = dict(q=text, opts=opts, die=cur["die"], army=cur["army"], **kw); return i
    def yn(i, text, yes, no, ynote=None, nnote=None): return q(i, text, [o("Ja", yes, ynote), o("Nein", no, nnote)])
    def end(i, text, pages=()): E[i] = dict(text=text, pages=list(pages)); return "E:" + i
    def setdie(d, army=False): cur["die"], cur["army"] = d, army
    def nations(): return NATIONEN[(c.side, c.role if c.multi else None)]
    def border(i, nxt, ctxt="den Regionen"):
        return q(i, f"Welche Grenze liegt zwischen {ctxt}?", [o(l, nxt if t is None else t) for l, t in BORDER])
    SAR = (not F) and c.multi and c.role == "Saruman"
    SAR_Q = "Ist Saruman im Spiel und enthält die Armee eine Elite-Einheit von Isengart oder den Südländern & Ostlingen?"
    SAR_N = note("Ist Saruman im Spiel, gelten Elite-Einheiten von Isengart und den Südländern & Ostlingen für Bewegung und Kampf auch als Anführer.", 46, "gelten nicht nur die Elite-Einheiten Isengarts")
    def chain(tag0, first_nodes, nxt):
        """Vorprüfungen für 3/4 Spieler. first_nodes: Liste von Schlüsselwörtern."""
        ids = []
        for k in first_nodes:
            if k == "own" and c.multi: ids.append(("own", "Bewegst oder nutzt du nur Figuren deiner eigenen Nationen?"))
            if k == "mix" and c.multi: ids.append(("mix", None))
            if k == "f3" and F and c.players == 3: ids.append(("f3", "Hast du die vorherige Aktion für dieselbe Nation ausgeführt?"))
        if not ids: return nxt
        tag = tag0
        names = [f"PRE:{tag}:{k}" for k, _ in ids]; names.append(nxt)
        for n, (k, txt) in enumerate(ids):
            nid, nn = names[n], names[n+1]
            if k == "own": q(nid, txt, [o("Ja", nn), o("Nein", "X:eigene_nationen")])
            if k == "f3": q(nid, txt, [o("Nein", nn), o("Ja", "X:drei_folgeaktion")])
            if k == "mix":
                m2 = nid + "2"
                q(nid, "Bilden Figuren beider Spieler deiner Seite in der Region eine gemischte Armee?", [o("Nein", nn), o("Ja", m2)])
                mo = [o("Ich", nn)]
                if tag0 in ("M1", "MC"):
                    mo.append(o("Mein Mitspieler, ich bewege nur meinen Teil heraus", nn, note("Ein Spieler kann mit einer Aktion seinen Teil einer gemischten Armee aus der Region herausbewegen.", 46, "seinen Teil einer gemischten Armee aus der Region")))
                mo.append(o("Mein Mitspieler", "X:gemischte_armee"))
                q(m2, "Wer führt die gemischte Armee?", mo)
        return names[0]

    # ---------- Bewegung ----------
    def build_move(p, mode, second=False):
        setdie("Charakter" if mode == "C" else "Armee", True)
        fin = f"{p}_FIN"
        # Ende
        if mode == "A" and not second:
            nxt2 = build_move("M2", "A", True)
            q(f"{p}_ZWEI", "Bewegst du eine zweite Armee?", [o("Ja", nxt2), o("Nein", "E:MOVE_FIN")])
            fin_target = f"{p}_ZWEI"
        else: fin_target = "E:MOVE_FIN"
        setdie("Charakter" if mode == "C" else "Armee", True)
        if S:
            q(f"{p}_AKT", "Betritt die Armee eine Region einer Nation der Freien Völker?",
              [o("Ja", fin_target, note("Die Nation der Freien Völker wird aktiviert, wenn eine gegnerische Armee ihre Region betritt.", 34, "Eine gegnerische Armee betritt eine Region dieser Nation")),
               o("Nein", fin_target)])
            end_t = f"{p}_AKT"
        else: end_t = fin_target
        q(f"{p}_L2", "Überzählige Einheiten werden vom Spielplan genommen und kommen zu den Verstärkungen. Wie weiter?",
          [o("Trotzdem bewegen", end_t, note("Überzählige Einheiten werden vom Spielplan genommen und kommen zurück zu den Verstärkungen.", 26, "muss er alle überzähligen vom Spielplan")),
           o("Weniger Einheiten bewegen", f"{p}_G", back=True)])
        yn(f"{p}_L", "Stehen nach der Bewegung mehr als 10 Einheiten in der Region?", f"{p}_L2", end_t)
        # Teilung
        if F:
            q(f"{p}_S2", "Bleiben Anführer ohne Einheiten zurück?", [o("Nein", f"{p}_L"), o("Ja", f"{p}_L", note("Die zurückgebliebenen Anführer werden sofort vom Spielplan genommen.", 8, "wird seine Figur sofort vom Brett genommen"))])
            q(f"{p}_S1", "Welche Figuren bewegst du?",
              [o("Nur Einheiten", "X:teilung_charakterwuerfel" if mode == "C" else f"{p}_S2"),
               o("Einheiten und Anführer", f"{p}_S2"), o("Nur Anführer", "X:anfuehrer_allein")])
        else:
            nur = "X:teilung_charakterwuerfel" if mode == "C" else f"{p}_L"
            if mode == "C" and SAR:
                q(f"{p}_S1E", SAR_Q.replace("enthält die Armee", "bewegst du dabei"), [o("Ja", f"{p}_L", SAR_N), o("Nein", "X:teilung_charakterwuerfel")]); nur = f"{p}_S1E"
            q(f"{p}_S1", "Welche Figuren bewegst du?",
              [o("Nur Einheiten", nur),
               o("Einheiten und Nazgûl oder Schergen", f"{p}_L")])
        yn(f"{p}_G", "Bewegst du die ganze Armee?", f"{p}_L", f"{p}_S1")
        q(f"{p}_K", "Sind alle Nationen der bewegten Einheiten und Anführer „Im Krieg“?" if F else "Sind alle Nationen der bewegten Einheiten „Im Krieg“?", [o("Ja", f"{p}_G"), o("Nein", "X:friedlich_bewegen")])
        yn(f"{p}_N", "Gehört die angrenzende Region zu einer anderen Nation als die bewegten Figuren?", f"{p}_K", f"{p}_G")
        q(f"{p}_Z", "Was steht in der angrenzenden Region?",
          [o("Nichts", f"{p}_N"),
           o("Eigene Figuren", f"{p}_N", note("Die Armeen werden am Ende der Aktion verschmolzen; die verschmolzene Armee darf in derselben Aktion nicht weiterbewegt werden.", 27, "weil so die Figuren der ersten Armee zweimal")),
           o("Gegnerische Einheiten", "X:gegn_einh_bewegen"),
           o("Von dir belagerte Festung, Gegner nur darin", f"{p}_N",
             note("Belagerung verstärken: Die Region gilt für den Belagerer als frei; das gilt als Bewegung, nicht als Angriff.", 32, "Spieler weitere Truppen in die Region bewegen")),
           o("Eigene, vom Gegner eroberte Siedlung ohne gegnerische Einheiten", f"{p}_N", note("Rückeroberung: Der Gegner nimmt seinen Eroberungsmarker vom Brett und verliert die Siegpunkte dieser Siedlung.", 32, "dessen Gegner eine Siedlung zurückerobert")),
           o("Gegnerische Siedlung ohne gegnerische Einheiten", f"{p}_N",
             note("Siedlung erobert: Eroberungsmarker legen, Siegpunkte (Stadt 1, Festung 2), Politikmarker der Nation ein Feld nach unten.", 32, "Eine Siedlung gilt als erobert"))])
        border(f"{p}_B", f"{p}_Z")
        q(f"{p}_BEL", "Steht die Armee in einer belagerten Festung?", [o("Nein", f"{p}_B"), o("Ja", "X:belagert_verlassen")])
        first = f"{p}_BEL"
        if second:
            q(f"{p}_AND", "Ist es dieselbe Armee wie die erste oder mit ihr verschmolzen?", [o("Ja", "X:zweimal"), o("Nein", first)])
            first = f"{p}_AND"
        if mode == "C":
            lab = "Enthält die Armee einen Anführer oder Gefährten?" if F else "Enthält die Armee einen Nazgûl oder Schergen?"
            nein = "X:charakterwuerfel_armee"
            if SAR:
                q(f"{p}_0E", SAR_Q, [o("Ja", first, SAR_N), o("Nein", nein)]); nein = f"{p}_0E"
            q(f"{p}_0", lab, [o("Ja", first), o("Nein", nein)]); first = f"{p}_0"
        return chain(p, ["own", "mix", "f3"], first) if not second else first

    # ---------- Angriff ----------
    def build_attack(p, mode):
        setdie("Charakter" if mode == "C" else "Armee", True)
        pol = note("Politische Reaktion: Politikmarker der Nation der angegriffenen Armee ein Feld nach unten" + ("; Nation der Freien Völker wird aktiviert." if S else "."), 34, "Eine Armee mit Einheiten dieser Nation wird angegriffen")
        q(f"{p}_ADJ4", "Was befindet sich in der angegriffenen Region?",
          [o("Weder Stadt noch Wehranlage noch Festung", "KAN_K0", pol),
           o("Stadt oder Wehranlage", "KAS_K0", note("In der ersten Kampfrunde trifft der Angreifer nur mit einer gewürfelten 6.", 31, "trifft der Angreifer in der ersten Kampfrunde")),
           o("Festung", "KAF_0", note("Der Verteidiger entscheidet vor jeder Kampfrunde zwischen Feldschlacht und Rückzug in die Festung.", 31, "Feldschlacht oder für den Rückzug in die Festung"))])
        q(f"{p}_ADJ3", "Steht die gegnerische Armee in einer belagerten Festung?", [o("Nein", f"{p}_ADJ4"), o("Ja", "X:belagerte_angriff")])
        q(f"{p}_ADJ2", "Stehen in der Region gegnerische Einheiten?", [o("Ja", f"{p}_ADJ3"), o("Nein", "X:keine_einheiten_kampf")])
        border(f"{p}_ADJ", f"{p}_ADJ2")
        q(f"{p}_ADJ0", "Steht deine Armee in einer belagerten Festung?", [o("Nein", f"{p}_ADJ"), o("Ja", "X:belagert_angriff")])
        # Belagerungsschlacht
        yn(f"{p}_BEL", "Steht die gegnerische Armee in derselben Region in einer von dir belagerten Festung?",
           "KAB_K0", "X:keine_belagerung", ynote=note("Belagerungsschlacht: Der Angreifer trifft nur mit einer 6, der Verteidiger mit 5 und 6; sie dauert eine Kampfrunde, außer der Angreifer ersetzt freiwillig eine Elite-Einheit durch eine Reguläre.", 32, "In einer Belagerungsschlacht trifft der Angreifer nur"))
        # Ausfall
        q(f"{p}_AUS3", "Hat sowohl die angreifende Armee als auch die Nachhut mindestens eine Einheit?", [o("Ja", "KAA_K0", note("Ausfall: Feldschlacht ohne die Vorteile der Belagerungsschlacht, mindestens eine Kampfrunde; bei Abbruch kehrt die Armee in die Festung zurück; nach einem Sieg kann sie die Region nicht verlassen.", 32, "Ein Ausfall ist eine Feldschlacht")), o("Nein", "X:nachhut")])
        q(f"{p}_AUS2", "Greift die ganze belagerte Armee an?", [o("Ja", "KAA_K0", note("Ausfall: Feldschlacht ohne die Vorteile der Belagerungsschlacht, mindestens eine Kampfrunde; bei Abbruch kehrt die Armee in die Festung zurück; nach einem Sieg kann sie die Region nicht verlassen.", 32, "Ein Ausfall ist eine Feldschlacht")), o("Nein", f"{p}_AUS3")])
        yn(f"{p}_AUS", "Wird deine Armee in einer Festung belagert?", f"{p}_AUS2", "X:kein_ausfall")
        # Belagerung aufbrechen
        q(f"{p}_BRE3", "Stehen in der Region der belagernden Armee gegnerische Einheiten außerhalb der Festung?", [o("Ja", "KAN_K0", note("Die Armee in der Festung nimmt am Kampf nicht teil; nach Vernichtung oder Rückzug der Belagerer kann die angreifende Armee in die Region mit der Festung bewegt werden.", 32, "Die Armee in der Festung nimmt an diesem Kampf nicht")), o("Nein", "X:keine_einheiten_kampf")])
        border(f"{p}_BRE", f"{p}_BRE3", "deiner Region und der Region der belagernden Armee")
        q(f"{p}_TYP", "Welchen Kampf löst du aus?",
          [o("Gegnerische Armee in angrenzender Region angreifen", f"{p}_ADJ0"), o("Belagerungsschlacht", f"{p}_BEL"),
           o("Ausfall", f"{p}_AUS"), o("Eine Belagerung aufbrechen", f"{p}_BRE")])
        q(f"{p}_NH2", "Hat die Nachhut mindestens eine Einheit und die angreifende Armee mindestens eine Einheit?", [o("Ja", f"{p}_TYP"), o("Nein", "X:nachhut")])
        q(f"{p}_NH", "Bleiben die Figuren friedlicher Nationen in der Nachhut?", [o("Ja", f"{p}_NH2"), o("Nein", "X:nachhut_pflicht")])
        q(f"{p}_NK", "Sind alle Einheiten der angreifenden Armee von Nationen „Im Krieg“?",
          [o("Ja", f"{p}_TYP"), o("Nur einige", f"{p}_NH"), o("Keine", "X:nicht_im_krieg_angriff")])
        first = f"{p}_NK"
        if mode == "C":
            lab = "Enthält die angreifende Armee einen Anführer oder Gefährten?" if F else "Enthält die angreifende Armee einen Nazgûl oder Schergen?"
            nein = "X:charakterwuerfel_angriff"
            if SAR:
                q(f"{p}_0E", SAR_Q, [o("Ja", first, SAR_N), o("Nein", nein)]); nein = f"{p}_0E"
            q(f"{p}_0", lab, [o("Ja", first), o("Nein", nein)]); first = f"{p}_0"
        return chain(p, ["own", "mix", "f3"], first)

    # ---------- Rekrutierung ----------
    def build_recruit():
        setdie("Rekrutierung")
        q("R_10", "Stehen nach der Rekrutierung mehr als 10 Einheiten in der Region?",
          [o("Nein", "E:REC_FIN"), o("Ja", "E:REC_FIN", note("Überzählige Einheiten werden vom Spielplan genommen und kommen zurück zu den Verstärkungen.", 26, "muss er alle überzähligen vom Spielplan"))])
        q("R_SF", "Ist die Region der Siedlung frei?", [o("Ja", "R_10"), o("Nein", "X:rekr_frei")])
        q("R_SB", "Ist die Siedlung eine Festung, die vom Gegner belagert wird?", [o("Nein", "R_SF"), o("Ja", "X:rekr_belagert")])
        q("R_SE", "Hat der Gegner die Siedlung erobert?", [o("Nein", "R_SB"), o("Ja", "X:rekr_erobert")])
        q("R_SN", "Ist die Siedlung ein Dorf, eine Stadt oder eine Festung der Nation der Figur?", [o("Ja", "R_SE"), o("Nein", "X:rekr_nation")])
        q("R_2S", "Stehen die beiden Figuren in zwei unterschiedlichen Siedlungen?", [o("Ja", "R_SN"), o("Nein", "X:rekr_siedlungen")])
        q("R_V1", "Sind genug Figuren dieser Art in deinen Verstärkungen?", [o("Ja", "R_SN"), o("Nein", "X:rekr_vorhanden")])
        q("R_V2", "Sind genug Figuren dieser Art in deinen Verstärkungen?", [o("Ja", "R_2S"), o("Nein", "X:rekr_vorhanden")])
        def nat(nid, ikid, nxt, lab):
            q(ikid, "Ist die Nation „Im Krieg“?", [o("Ja", nxt), o("Nein", "X:rekr_im_krieg")])
            ops = [o(n, ikid) for n in nations()]
            if c.multi: ops.append(o("Andere Nation", "X:eigene_nationen"))
            q(nid, lab, ops)
        L = "Für welche Nation rekrutierst du?"
        if F:
            nat("R_N1", "R_IK1", "R_V1", L); nat("R_N2", "R_IK2", "R_V2", L); nat("R_N3", "R_IK3", "R_V2", L); nat("R_N4", "R_IK4", "R_V2", L)
            q("R_0", "Was rekrutierst du?", [o("Eine Elite-Einheit", "R_N1"), o("Zwei Reguläre Einheiten", "R_N2"),
                                             o("Zwei Anführer", "R_N3"), o("Eine Reguläre Einheit und einen Anführer", "R_N4")])
        else:
            naz_ok = (not c.multi) or c.role == "Hexenkoenig"
            nat("R_N1", "R_IK1", "R_V1", L); nat("R_N2", "R_IK2", "R_V2", L)
            if naz_ok:
                q("R_NK2", "Ist Sauron „Im Krieg“?", [o("Ja", "R_NZ2"), o("Nein", "X:rekr_nazgul_krieg")])
                q("R_NK3", "Ist Sauron „Im Krieg“?", [o("Ja", "R_NZ3"), o("Nein", "X:rekr_nazgul_krieg")])
                q("R_NZ2", "Rekrutierst du die Nazgûl in Festungen Saurons?", [o("Ja", "R_V2"), o("Nein", "X:rekr_nazgul_festung")])
                q("R_NZ3", "Rekrutierst du den Nazgûl in einer Festung Saurons?", [o("Ja", "R_V2"), o("Nein", "X:rekr_nazgul_festung")])
                nat("R_N3", "R_IK3", "R_NK3", L)
            q("R_0", "Was rekrutierst du?", [o("Eine Elite-Einheit", "R_N1"), o("Zwei Reguläre Einheiten", "R_N2"),
                o("Zwei Nazgûl", "R_NK2" if naz_ok else "X:nur_hexenkoenig"),
                o("Eine Reguläre Einheit und einen Nazgûl", "R_N3" if naz_ok else "X:nur_hexenkoenig")])
        return chain("R", ["f3"], "R_0")

    def build_dipl(p="D", die="Rekrutierung"):
        setdie(die)
        if F:
            q(f"{p}_2", "Liegt der Politikmarker auf dem Feld direkt über „Im Krieg“?", [o("Nein", "E:DIP_FIN"), o("Ja", "X:dipl_passiv")])
            q(f"{p}_1", "Zeigt der Politikmarker der Nation die „passive“ Seite?", [o("Nein", "E:DIP_FIN"), o("Ja", f"{p}_2")])
            nxt = f"{p}_1"
        else: nxt = "E:DIP_FIN"
        q(f"{p}_IK", "Ist die Nation bereits „Im Krieg“?", [o("Nein", nxt), o("Ja", "X:dipl_imkrieg")])
        nxt = f"{p}_IK"
        opts = [o(n, nxt) for n in nations()]
        if c.multi: opts.append(o("Andere Nation", "X:eigene_nationen"))
        q(f"{p}_0", "Welche Nation bekommt den Diplomatischen Einsatz?" if die else "Für welche Nation bewegst du den Politikmarker?", opts)
        return chain(p, ["f3"], f"{p}_0") if die else f"{p}_0"

    # ---------- Ereigniskarten ----------
    def old_cards(sym):
        setdie(sym)
        lim = 4 if c.multi else 6
        q(f"KS_FIN_{sym}", "Löst die Karte einen Angriff aus?", [o("Nein", "E:CARD_FIN"), o("Ja", "KA_TYP", note("Auch Karten, die einen Angriff auslösen, lösen eine politische Reaktion aus.", 35, "lösen auch eine politische Reaktion aus"))])
        q(f"KS_B_{sym}", "Ist die Ausspielbedingung der Karte erfüllt?", [o("Erfüllt", f"KS_FIN_{sym}"), o("Keine Bedingung", f"KS_FIN_{sym}"), o("Nicht erfüllt", "X:karte_bedingung")])
        nxt = f"KS_B_{sym}"
        if c.multi:
            q(f"KS_P_{sym}", "Zeigt die Karte dein Spielersymbol oder kein Spielersymbol?", [o("Ja", nxt), o("Nein", "X:karte_spieler")]); nxt = f"KS_P_{sym}"
        if sym != "Ereignis":
            q(f"KS_{sym}", "Welches Symbol zeigt die Karte in der oberen rechten Ecke?",
              [o(t, nxt if t == sym else "X:karte_symbol") for t in ["Charakter", "Armee", "Rekrutierung"]])
            return f"KS_{sym}"
        return nxt
    made = set()
    def card_entry(x):
        i = cid(x)
        if i not in made:
            made.add(i); setdie(None)
            q(f"K_A_{i}", "Löst die Karte einen Angriff aus?", [o("Nein", f"E:KE_{i}"), o("Ja", "KA_TYP", knote("\n".join(eff_rest(x["lines"], x["cond"])), f"Ereigniskarte „{x['title']}“ ({cards.quelle(x)})"))])
            if x["cond"]:
                q(f"K_C_{i}", f"„{x['title']}“ – {x['cond']} Ist die Bedingung erfüllt?", [o("Ja", f"K_A_{i}"), o("Nein", f"X:kb_{i}")])
        first = f"K_C_{i}" if x["cond"] else f"K_A_{i}"
        if F and c.players == 3:
            if f"K_F3_{i}" not in N:
                q(f"K_F3_{i}", "Betrifft die Karte dieselbe Nation wie deine vorherige Aktion?", [o("Nein", first), o("Ja", "X:drei_folgeaktion")])
            return f"K_F3_{i}"
        return first
    def build_cards(sym):
        old = old_cards(sym); setdie(sym)
        typs = ["Charakter", "Armee", "Rekrutierung"]
        def listing(i, t):
            cs = [x for x in cards_for(c) if x["typ"] == t]
            opts = [o(x["title"], card_entry(x)) for x in cs]
            setdie(sym); q(i, "Welche Karte spielst du?", opts + [o("Karte fehlt in der Liste", old)])
        if sym == "Ereignis":
            for t in typs: listing(f"K_LIST_Ereignis_{t}", t)
            q("K_LIST_Ereignis", "Welches Symbol zeigt die Karte in der oberen rechten Ecke?", [o(t, f"K_LIST_Ereignis_{t}") for t in typs])
            return "K_LIST_Ereignis"
        listing(f"K_LIST_{sym}", sym)
        return f"K_LIST_{sym}"
    def build_draw():
        setdie("Ereignis")
        lim = 4 if c.multi else 6
        q("KZ_H", f"Hast du danach mehr als {lim} Handkarten?", [o("Nein", "E:DRAW_FIN"), o("Ja", "E:DRAW_FIN", (lambda n: [n, FAQ["22"]] if lim == 6 else n)(note(f"Überzählige Karten sofort verdeckt abwerfen (Handkartenlimit {lim}).", 22 if lim == 6 else 45, "muss sofort überzählige Karten abwerfen" if lim == 6 else "Handkartenlimit 4")))])
        q("KZ_L", "Ist der Stapel leer?", [o("Nein", "KZ_H"), o("Ja", "X:stapel_leer")])
        q("KZ_0", "Von welchem Stapel ziehst du?", [o("Charakterstapel", "KZ_L"), o("Strategiestapel", "KZ_L")])
        return "KZ_0"

    # ---------- Charakteraktionen ----------
    def build_chars():
        setdie("Charakter")
        # Gemeinschaft (nur F)
        if F:
            q("FG_M", "Ist die Gemeinschaft auf der Mordorleiste?", [o("Nein", "FJ_S", note("Gemeinschaftsmarker ein Feld auf der Gemeinschaftsleiste vorrücken; danach folgt die Jagd.", 20, "Den Gemeinschaftsmarker ein Feld auf der")), o("Ja", "FM_ST", note("Auf der Mordorleiste erfolgt kein Jagdwurf; es wird automatisch ein Jagdplättchen gezogen.", 43, "erfolgt kein Jagdwurf"))])
            # Jagd Schritt für Schritt (nach Fortschritt der Gemeinschaft)
            def jtail(pf, fin, auge):
                q(f"{pf}_V2", "Welchen Verlust nimmt der Spieler der Freien Völker hin?", [o(x, fin, note("Der Gefährte wird ganz aus dem Spiel genommen; ein verbleibender Jagdschaden erhöht die Macht des Rings.", 42, "muss er einen Gefährten entfernen")) for x in ["Den Ratgeber", "Einen zufälligen Gefährten"]])
                q(f"{pf}_V1", "Nimmt der Spieler der Freien Völker einen Verlust hin?", [o("Ja", f"{pf}_V2"), o("Nein", fin, note("Für den gesamten Jagdschaden müssen die Ringträger den Ring benutzen: Die Macht des Rings steigt um den Jagdschaden.", 42, "erhöht er damit die Macht des Rings um so viele Felder"))])
                q(f"{pf}_V0", "Ist der Jagdschaden mindestens 1?", [o("Ja", f"{pf}_V1"), o("Nein", fin)])
                q(f"{pf}_T2", "Welchen Wert zeigt das Jagdplättchen?", [
                    o("Zahl", f"{pf}_V0", note("Die Zahl ist der Jagdschaden.", 41, "gibt die Zahl den")),
                    o("Auge", f"{pf}_V0", auge),
                    o("Würfel-Symbol", f"{pf}_V0", note("Der Schatten-Spieler wirft einen Kampfwürfel; der Wurf bestimmt den Jagdschaden.", 40, "wirft einen Kampfwürfel")),
                    o("Negativer Wert", fin, note("Es gibt keinen Jagdschaden; die Macht des Rings sinkt um die Zahl (nicht unter 0).", 40, "Rings um die angegebene Zahl"))])
            auge_n = note("Der Jagdschaden entspricht der Zahl der Erfolge im Jagdwurf und -Neuwurf.", 41, "entspricht der Jagdschaden der Zahl der im Jagdwurf")
            jtail("FJ", "E:FJ_FIN", auge_n)
            jtail("FJD", "FJD_R1", auge_n)
            q("FJD_R2", "Wird die Ringträgerfigur durch, aus oder in eine Festung bewegt, die der Schatten hält, oder bleibt sie in einer stehen?", [o("Ja", "E:FJ_FIN", [note("Sofort ein weiteres Jagdplättchen ziehen, als ob die Jagd erfolgreich gewesen wäre.", 39, "wird sofort ein Jagdplättchen gezogen"), FAQ["39"]]), o("Nein", "E:FJ_FIN")])
            q("FJD_R1", "Entdeckt: Die Ringträgerfigur wird bis zur Zahl des Gemeinschaftsmarkers bewegt. Endet sie in einer Region, in der die Freien Völker eine Stadt oder Festung halten?", [o("Nein", "FJD_R2"), o("Ja", "X:entdeckt_stadt")])
            # Mordorleiste
            jtail("FM", "E:FJ_FIN", note("Auf der Mordorleiste ist der Jagdschaden gleich der Anzahl der Würfel auf dem Jagdfeld (inklusive Würfel der Freien Völker).", 43, "Jagdschaden gleich der Anzahl der Würfel auf"))
            q("FM_E", "Zeigt das Jagdplättchen ein Entdeckt-Symbol?", [o("Ja", "FM_T2", note("Die Gemeinschaft wird entdeckt (Gemeinschaftsmarker auf „Entdeckt“); um sich weiter zu bewegen, muss sie erst wieder versteckt werden.", 43, "Auch um sich auf der Mordorleiste zu bewegen")), o("Nein", "FM_T2")])
            q("FM_SK", "Erreicht die Ringträgerfigur damit die Schicksalsklüfte?", [o("Nein", "FM_E"), o("Ja", "FM_E", note("Die Freien Völker gewinnen, sofern die Macht des Rings nicht 12 erreicht.", 43, "Wenn die Gemeinschaft das letzte Feld der"))])
            q("FM_ST", "Kein Jagdwurf: Ein Jagdplättchen wird gezogen. Zeigt es ein Stopp-Symbol?", [o("Ja", "FM_E", note("Die Ringträgerfigur bleibt auf ihrem Feld stehen.", 43, "bleibt die Ringträgerfigur auf dem bisherigen")), o("Nein", "FM_SK", note("Die Ringträgerfigur rückt auf das nächste Feld der Mordorleiste.", 43, "auf das nächste Feld der Mordorleiste gestellt"))])
            q("FJ_T1", "Zeigt das Jagdplättchen ein Entdeckt-Symbol?", [o("Ja", "FJD_T2", note("Die Gemeinschaft wird entdeckt, nachdem alle anderen Auswirkungen abgehandelt wurden.", 41, "nachdem alle anderen")), o("Nein", "FJ_T2")])
            q("FJ_E", "Hat der Schatten-Spieler im Jagdwurf oder -Neuwurf mindestens einen Erfolg gewürfelt?", [o("Ja", "FJ_T1", note("Der Schatten-Spieler zieht ein Plättchen aus dem Jagdvorrat.", 41, "zieht ein Plättchen aus dem")), o("Nein", "E:FJ_NO", note("Die Jagd ist erfolglos.", 41, "ist die Jagd erfolgreich"))])
            neu = note("Der Schatten-Spieler darf einen Würfel ohne Erfolg neu werfen.", 41, "pro zutreffender Aussage einen Würfel")
            q("FJ_N3", "Steht in der Region der Ringträgerfigur mindestens ein Nazgûl?", [o("Ja", "FJ_E", neu), o("Nein", "FJ_E")])
            q("FJ_N2", "Steht in der Region der Ringträgerfigur mindestens eine Schatten-Einheit?", [o("Ja", "FJ_N3", neu), o("Nein", "FJ_N3")])
            q("FJ_N1", "Hält der Schatten in der Region der Ringträgerfigur eine Festung?", [o("Ja", "FJ_N2", neu), o("Nein", "FJ_N2")])
            for si in range(6):
                dice = min(si, 5)
                fo = []
                for fi, fl in enumerate(["0", "1", "2", "3 oder mehr"]):
                    ab = f"Erfolg bei {6 - fi} oder höher" if fi < 3 else "Erfolg bei 3 oder höher (bei mehr als 3 Würfeln entsprechend niedriger)"
                    fo.append(o(fl, "FJ_N1", note(f"Jagdwurf: {dice} Kampfwürfel; {ab}; eine 1 ist immer ein Misserfolg.", 41, "Im Jagdwurf können höchstens 5 Würfel")))
                q(f"FJ_F{si}", "Wie viele Aktionswürfel der Freien Völker liegen auf dem Jagdfeld (ohne den eben eingesetzten)?", fo)
            q("FJ_S", "Wie viele Aktionswürfel des Schattens liegen auf dem Jagdfeld?", [o(x, f"FJ_F{i}") for i, x in enumerate(["0", "1", "2", "3", "4", "5 oder mehr"])])
            q("FG_0", "Ist die Gemeinschaft versteckt?", [o("Ja", "FG_M"), o("Nein", "X:fortschritt_entdeckt")])
            q("GV_0", "Ist die Gemeinschaft entdeckt?", [o("Ja", "E:GV_FIN"), o("Nein", "X:verstecken_nur_entdeckt")])
            rat = note("Sofort wird einer der verbleibenden Gefährten mit der höchsten Stufe der neue Ratgeber; sind keine Gefährten mehr in der Gemeinschaft, wird Gollum der neue Ratgeber.", 39, "wird sofort einer der verbleibenden Gefährten")
            q("GT_MA", "Beendet der Gefährte die Bewegung in einer Stadt oder Festung einer Nation?", [o("Nein", "E:GT_FIN"), o("Ja", "E:GT_FIN", note("Ein Gefährte, der die Nation aktivieren kann, aktiviert sie.", 34, "beendet seine Bewegung in einer Stadt oder Festung dieser Nation"))])
            q("GT_MF", "Betritt der Gefährte eine Region mit einer Festung, die der Schatten hält?", [o("Nein", "GT_MA"), o("Ja", "GT_MA", note("Der Gefährte muss anhalten, wenn er eine Region mit Festung betritt, die der Schatten hält.", 24, "müssen jedoch anhalten"))])
            q("GT_MS", "Betritt der Gefährte eine Region mit eigener Festung, die vom Gegner belagert wird?", [o("Nein", "GT_MF"), o("Ja", "X:gef_belagert")])
            border("GT_MB", "GT_MS", "den Regionen")
            q("GT_M1", "Ist die Bewegungsweite größer als Gemeinschaftsmarker plus Stufe (Gruppe: höchste Stufe)?", [o("Nein", "GT_MB"), o("Ja", "X:trennen_weite")])
            q("GT_R", "Wird der Ratgeber getrennt?", [o("Nein", "GT_M1"), o("Ja", "GT_M1", rat)])
            q("GT_R2", "Wird der Ratgeber getrennt?", [o("Nein", "E:GT_FIN"), o("Ja", "E:GT_FIN", rat)])
            q("GT_BL", "Verlassen die Gefährten die Festung?", [o("Nein", "GT_R2"), o("Ja", "X:gef_belagert")])
            q("GT_B", "Steht die Ringträgerfigur in einer vom Schatten belagerten Festung?", [o("Nein", "GT_R"), o("Ja", "GT_BL", note("Die getrennten Gefährten bleiben in der Festung, solange die Belagerung anhält.", 39, "bleiben diese Gefährten in der Festung"))])
            q("GT_0", "Ist die Gemeinschaft auf der Mordorleiste?", [o("Nein", "GT_B"), o("Ja", "X:trennen_mordor")])
            q("GB_A", "Beendet der Gefährte die Bewegung in einer Stadt oder Festung einer Nation?", [o("Nein", "E:GB_FIN"), o("Ja", "E:GB_FIN", note("Ein Gefährte, der die Nation aktivieren kann, aktiviert sie.", 34, "beendet seine Bewegung in einer Stadt oder Festung dieser Nation"))])
            q("GB_F", "Betritt der Gefährte eine Region mit einer Festung, die der Schatten hält?", [o("Nein", "GB_A"), o("Ja", "GB_A", note("Der Gefährte muss anhalten, wenn er eine Region mit Festung betritt, die der Schatten hält.", 24, "müssen jedoch anhalten"))])
            q("GB_MS", "Betritt der Gefährte eine Region mit eigener Festung, die vom Gegner belagert wird?", [o("Nein", "GB_F"), o("Ja", "X:gef_belagert")])
            border("GB_B", "GB_MS", "den Regionen")
            q("GB_W", "Ist die Bewegungsweite größer als die Stufe des Gefährten (Gruppe: höchste Stufe)?", [o("Nein", "GB_B"), o("Ja", "X:gef_weite")])
            q("GB_G", "Steht der Gefährte in einer eigenen Festung, die vom Gegner belagert wird?", [o("Nein", "GB_W"), o("Ja", "X:gef_belagert")])
            q("GB_S", "Hat der Gefährte Stufe 0?", [o("Nein", "GB_G"), o("Ja", "X:stufe0")])
            q("GB_0", "Stehen Gefährten auf dem Spielplan, die nicht Teil der Gemeinschaft sind?", [o("Ja", "GB_S"), o("Nein", "X:gef_keine")])
        else:
            # Schergen bewegen
            q("SB_N2", "Wird die Festung vom Schatten belagert?", [o("Ja", "E:SB_FIN"), o("Nein", "X:nazgul_festung")])
            q("SB_N", "Wohin bewegen sich die Nazgûl?", [o("Region ohne Festung der Freien Völker", "E:SB_FIN"), o("Region mit Festung der Freien Völker", "SB_N2")])
            if not (c.multi and c.role == "Saruman"):
                q("SB_M5", "Wird die Festung vom Schatten belagert?", [o("Ja", "E:SB_FIN"), o("Nein", "X:scherge_festung")])
                q("SB_M3", "Betritt oder verlässt Saurons Mund eine Festung, die vom Gegner belagert wird?", [o("Nein", "SB_M4"), o("Ja", "X:mund_belagert")])
                q("SB_M4", "Betritt Saurons Mund eine Region mit Festung der Freien Völker?", [o("Nein", "E:SB_FIN"), o("Ja", "SB_M5")])
                border("SB_MB", "SB_M3", "den Regionen")
                q("SB_M", "Wie viele Regionen weit bewegst du Saurons Mund?", [o("1", "SB_MB"), o("2", "SB_MB"), o("3", "SB_MB"), o("Mehr als 3", "X:mund_3")])
            if not (c.multi and c.role == "Hexenkoenig"):
                q("SB_S", "Verlässt Saruman die Region Orthanc?", [o("Nein", "E:SB_FIN"), o("Ja", "X:saruman_orthanc")])
            hk_x = "X:eigene_nationen" if c.multi and c.role == "Saruman" else None
            sa_x = "X:eigene_nationen" if c.multi and c.role == "Hexenkoenig" else None
            q("SB_0", "Welche Figur bewegst du?", [o("Nazgûl", "SB_N"),
                o("Saurons Mund", hk_x or "SB_M"), o("Saruman", sa_x or "SB_S")])
        return None

    # ---------- Würfel Wille des Westens / Rekrutierung Charakter ----------
    # ---------- Aufbau Aktionsebene ----------
    ctxs = {}
    # Armee
    def mark(p, first):
        for k, n in N.items():
            if k.startswith(p + "_"): n["astart"] = first
    ctxs["MV_A"] = build_move("M1", "A"); mark("M1", ctxs["MV_A"]); mark("M2", "M2_AND")
    ctxs["MV_C"] = build_move("MC", "C"); mark("MC", ctxs["MV_C"])
    ctxs["AT_A"] = build_attack("T1", "A"); mark("T1", ctxs["AT_A"])
    ctxs["AT_C"] = build_attack("TC", "C"); mark("TC", ctxs["AT_C"])
    ctxs["REC"] = build_recruit()
    ctxs["DIP"] = build_dipl("D","Rekrutierung")
    ctxs["KS_Charakter"] = build_cards("Charakter"); ctxs["KS_Armee"] = build_cards("Armee")
    ctxs["KS_Rekrutierung"] = build_cards("Rekrutierung"); ctxs["KS_Ereignis"] = build_cards("Ereignis")
    ctxs["KZ"] = build_draw()
    build_chars()
    setdie("Rekrutierung")
    if S:
        hk = [("Saruman", "Saruman", "CHB_S1"), ("Der Hexenkönig", "Hexenkoenig", "CHB_H1"), ("Saurons Mund", "Hexenkoenig", "CHB_M1")]
        opts = []
        for lab, owner, start in hk:
            bad = c.multi and c.role != owner
            opts.append(o(lab, "X:eigene_nationen" if bad else start))
        if not (c.multi and c.role != "Saruman"): q("CHB_S4", "Ist Saruman schon einmal im Spiel gewesen?", [o("Ja", "X:saruman_einmal"), o("Nein", "E:CHB_S")])
        if not (c.multi and c.role != "Saruman"): q("CHB_S3", "Ist Orthanc erobert?", [o("Ja", "X:saruman_orthanc_erobert"), o("Nein", "CHB_S4")])
        if not (c.multi and c.role != "Saruman"): q("CHB_S1", "Ist Isengart „Im Krieg“?", [o("Ja", "CHB_S3"), o("Nein", "X:saruman_krieg")])
        if not (c.multi and c.role != "Hexenkoenig"): q("CHB_H3", "Steht der Hexenkönig bei einer Armee mit mindestens einer Sauron-Einheit?", [o("Ja", "E:CHB_H"), o("Nein", "X:hk_armee")])
        if not (c.multi and c.role != "Hexenkoenig"): q("CHB_H2", "Ist mindestens eine Nation der Freien Völker „Im Krieg“?", [o("Ja", "CHB_H3"), o("Nein", "X:hk_krieg_fv")])
        if not (c.multi and c.role != "Hexenkoenig"): q("CHB_H1", "Ist Sauron „Im Krieg“?", [o("Ja", "CHB_H2"), o("Nein", "X:hk_krieg_sauron")])
        if not (c.multi and c.role != "Hexenkoenig"): q("CHB_M4", "Ist die Festung Orthanc, Umbar oder Angmar?", [o("Ja", "X:mund_festung"), o("Nein", "E:CHB_M")])
        if not (c.multi and c.role != "Hexenkoenig"): q("CHB_M3", "Ist die Festung, in die Saurons Mund gestellt wird, erobert?", [o("Ja", "X:mund_festung"), o("Nein", "CHB_M4")])
        if not (c.multi and c.role != "Hexenkoenig"): q("CHB_M2", "Sind alle Nationen der Freien Völker „Im Krieg“?", [o("Ja", "CHB_M3"), o("Nein", "X:mund_bedingung")])
        if not (c.multi and c.role != "Hexenkoenig"): q("CHB_M1", "Ist die Gemeinschaft auf der Mordorleiste?", [o("Ja", "CHB_M3"), o("Nein", "CHB_M2")])
        q("CHB_0", "Welchen Schergen bringst du ins Spiel?", opts)
    setdie("Wille des Westens")
    if F:
        q("WD_0", "Auf welches Symbol drehst du den Würfel?", [o("Charakter", "SYM:Charakter"), o("Rekrutierung", "SYM:Rekrutierung"), o("Rekrutierung/Armee", "SYM:Rekrutierung/Armee"), o("Ereignis", "SYM:Ereignis")])
        q("WG_A2", "Halten die Freien Völker diese Siedlung?", [o("Ja", "E:WG_A"), o("Nein", "X:aragorn_siedlung")])
        q("WG_A1", "Ist Streicher in Minas Tirith, Dol Amroth oder Pelargir?", [o("Ja", "WG_A2"), o("Nein", "X:aragorn_ort")])
        q("WG_G2", "Ist ein Scherge im Spiel oder war einer im Spiel?", [o("Ja", "E:WG_G"), o("Nein", "X:gandalf_scherge")])
        q("WG_G1", "Wurde Gandalf der Graue entfernt oder hat er die Gemeinschaft verlassen?", [o("Ja", "WG_G2"), o("Nein", "X:gandalf_grau")])
        q("WG_0", "Welchen Gefährten bringst du ins Spiel?", [o("Gandalf der Weiße", "WG_G1"), o("Aragorn", "WG_A1")])
    # Aktionsfragen je Symbol
    def sym(name, opts):
        setdie(name); q(f"SYM:{name}", "Welche Aktion?", opts)
    sym("Charakter", ([o("Armee mit Anführer bewegt sich/greift an", "CH_ARMEE"), o("Ereigniskarte spielen", ctxs["KS_Charakter"])] +
        ([o("Fortschritt der Gemeinschaft", "FG_0"), o("Die Gemeinschaft verstecken", "GV_0"), o("Gefährten trennen", "GT_0"), o("Gefährten bewegen", "GB_0")] if F else [o("Schergen bewegen", "SB_0")])))
    setdie("Charakter"); q("CH_ARMEE", "Was macht die Armee?", [o("Bewegt sich", ctxs["MV_C"]), o("Greift an", ctxs["AT_C"])])
    sym("Armee", [o("Armeen bewegen", ctxs["MV_A"]), o("Gegnerische Armee angreifen", ctxs["AT_A"]), o("Ereigniskarte spielen", ctxs["KS_Armee"])])
    sym("Rekrutierung", [o("Diplomatischer Einsatz", ctxs["DIP"]), o("Ereigniskarte spielen", ctxs["KS_Rekrutierung"]), o("Verstärkungen rekrutieren", ctxs["REC"])] + ([o("Einen Schergen ins Spiel bringen", "CHB_0")] if S else []))
    sym("Ereignis", [o("Ereigniskarte ziehen", ctxs["KZ"]), o("Ereigniskarte spielen", ctxs["KS_Ereignis"])])
    if F: sym("Wille des Westens", [o("Würfel auf anderes Symbol drehen", "WD_0"), o("Einen Gefährten ins Spiel bringen", "WG_0")])
    setdie(None)
    ra = note("Mit diesem Würfel kann eine beliebige Aktion ausgeführt werden, die unter „Rekrutierung“ oder unter „Armee“ aufgeführt ist.", 21, "Eine beliebige Aktion ausführen, die unter")
    setdie(None)
    q("SYM:Rekrutierung/Armee", "Welches Symbol nutzt du?", [o("Rekrutierung", "SYM:Rekrutierung", ra), o("Armee", "SYM:Armee", ra)])
    # Freie Völker: kein reines Armee-Symbol, Armee nur zusammen mit Rekrutierung (S. 18)
    syms = [("Charakter","SYM:Charakter")] + ([] if F else [("Armee","SYM:Armee")]) + [("Rekrutierung","SYM:Rekrutierung"),("Rekrutierung/Armee","SYM:Rekrutierung/Armee"),("Ereignis","SYM:Ereignis")]
    syms += [("Wille des Westens","SYM:Wille des Westens")] if F else [("Auge","E:AUGE")]
    q("SYMBOL", "Welches Symbol zeigt der Aktionswürfel?", [o(l, t) for l, t in syms])

    # ---------- Elbenringe ----------
    setdie(None)
    ring_sym = [o(l, "E:EL_FIN") for l in ["Charakter"] + ([] if F else ["Armee"]) + ["Rekrutierung","Rekrutierung/Armee","Ereignis"]] + ([o("Wille des Westens","X:elbenring_wille")] if F else [o("Auge","E:EL_FIN",note("Der Würfel wird sofort auf das Jagdfeld gelegt; das gilt nicht als Aktion.",21,"Dies gilt nicht als Aktion"))])
    q("EL_S", "Auf welches Symbol drehst du den Würfel?", ring_sym)
    if S: q("EL_A", "Zeigt der Würfel bereits ein „Auge“?", [o("Nein","EL_S"), o("Ja","X:elbenring_auge")])
    q("EL_B", "Liegt ein Elbenringmarker mit der Seite „Ring“ auf deinem Elbenringfeld?" if F else "Hast du einen Elbenringmarker mit der Seite „Auge“ erhalten?",
      [o("Ja", "EL_S" if F else "EL_A"), o("Nein", "X:elbenring_besitz")])
    q("EL_1", "Hast du in dieser Runde schon einen Elbenring eingesetzt?", [o("Nein","EL_B"), o("Ja","X:elbenring_einmal")])
    q("PA_0", "Hast du weniger unbenutzte Aktionswürfel als dein Gegner?", [o("Ja","E:PA_FIN"), o("Nein","X:passen")])
    q("VF_0", "Hast du noch unbenutzte Aktionswürfel?", [o("Ja","E:VF_FIN"), o("Nein","E:VF_FIN",note("Der Gegner darf seine verbleibenden unbenutzten Aktionswürfel nacheinander einsetzen.",21,"darf der Gegner seine verbleibenden unbenutzten Aktions"))])
    # ---------- Kampf (integriert; Fragen mit "Angreifer:"/"Verteidiger:") ----------
    setdie(None)
    other = "S" if F else "F"
    POLK = note("Politik: Der Politikmarker jeder Nation mit angegriffenen Einheiten rückt ein Feld vor; Nationen der Freien Völker werden dabei aktiviert. Jeder Kampf zählt als ein Angriff.", 34, "wobei jeder Kampf als ein Angriff")
    VERN = note("Wurden alle Einheiten einer Armee vernichtet, werden auch alle Anführer und Charaktere dieser Armee vernichtet.", 30, "werden alle Anführer (auch Charaktere)")
    TREF = {
        "N": note("Kampfwurf: so viele Würfel wie die Kampfstärke (höchstens 5), Treffer bei 5 und 6. Anführer-Neuwurf: so viele Fehlwürfe neu, wie die Führung angibt (höchstens 5).", 30, "Jede gewürfelte 5 oder 6 ist ein Treffer"),
        "S": note("Erste Kampfrunde gegen Stadt oder Wehranlage: Der Angreifer trifft nur mit einer 6, der Verteidiger mit 5 und 6. Kampfstärke und Führung höchstens 5 Würfel.", 31, "trifft der Angreifer in der ersten Kampfrunde"),
        "F": note("Feldschlacht wie ein normaler Kampf: Treffer bei 5 und 6, höchstens 5 Würfel im Kampfwurf und im Neuwurf.", 31, "Eine Feldschlacht wird wie ein normaler Kampf ausgetragen"),
        "B": note("Belagerungsschlacht: Der Angreifer trifft nur mit einer 6, der Verteidiger mit 5 und 6; höchstens 5 Würfel im Kampfwurf und im Neuwurf.", 32, "In einer Belagerungsschlacht trifft der Angreifer nur"),
        "A": note("Ausfall: normale Kampfregeln, beide Seiten treffen bei 5 und 6; höchstens 5 Würfel im Kampfwurf und im Neuwurf.", 32, "Für einen Ausfall gelten die normalen Kampfregeln"),
    }
    def kliste(i, rolle, side, nxt):
        opts = [o("Keine", nxt)]
        for name, ef in cards.KAMPF[side].items():
            s = cards.slug(name)
            kn = knote("\n".join(eff_rest(ef["lines"], ef["cond"])), f"Kampfeffekt „{name}“ ({cards.SEITE[side]})")
            if ef["cond"]:
                q(f"{i}_{s}", f"{rolle}: „{name}“ – {ef['cond']} Ist die Bedingung erfüllt?", [o("Ja", nxt, kn), o("Nein", f"X:kk_{side}_{s}")])
                opts.append(o(name, f"{i}_{s}"))
            else: opts.append(o(name, nxt, kn))
        q(f"{i}_X", f"{rolle}: Erfüllt die Karte ihre Ausspielbedingung?", [o("Erfüllt", nxt), o("Keine Bedingung", nxt), o("Nicht erfüllt", "X:kampfkarte_bedingung")])
        opts.append(o("Effekt fehlt in der Liste", f"{i}_X"))
        q(i, f"{rolle}: Welchen Kampfeffekt zeigt deine Kampfkarte?", opts)
    def kampf(pf, T, aside, vside):
        p = pf + T
        start = f"{p}_0" if T == "F" else f"{p}_K0"
        if T == "F":
            q(f"{p}_FV", "Angreifer: Rückst du in die Region um die Festung vor?", [o("Ja", "E:K_FEST"), o("Nein", "E:K_FEST_NV")])
            q(f"{p}_F5", "Verteidiger: Hast du mehr als fünf Einheiten?", [o("Nein", f"{p}_FV"), o("Ja", f"{p}_FV", note("Überzählige Einheiten werden sofort entfernt und kommen zurück zu den Verstärkungen.", 31, "werden überzählige"))])
            q(f"{p}_0", "Verteidiger: Feldschlacht oder Rückzug in die Festung?", [o("Feldschlacht", f"{p}_K0"), o("Rückzug in die Festung", f"{p}_F5")])
        q(f"{p}_K0", "Spielt mindestens eine Seite eine Kampfkarte?", [o("Nein", f"{p}_W"), o("Ja", f"{p}_KA", [note("Der Angreifer sagt zuerst an, dann der Verteidiger; die Karten werden gleichzeitig aufgedeckt. Die niedrigere Initiativzahl wirkt zuerst, bei Gleichstand die Karte des Verteidigers.", 29, "Falls beide Karten die gleiche Initiativzahl haben"), FAQ["29"]])])
        kliste(f"{p}_KA", "Angreifer", aside, f"{p}_KV")
        kliste(f"{p}_KV", "Verteidiger", vside, f"{p}_W")
        mod = note(TREF[T]["t"] + " Modifikatoren werden zu den Würfeln addiert; eine 1 trifft nie, eine 6 immer.", TREF[T]["p"], TREF[T]["a"])
        q(f"{p}_W", "Kampfwurf und Anführer-Neuwurf: Wird ein Wurf durch eine Kampfkarte oder Fähigkeit modifiziert?", [o("Nein", f"{p}_VL", TREF[T]), o("Ja", f"{p}_VL", mod)])
        q(f"{p}_VL", "Verluste: Muss eine Seite eine Elite-Einheit ersetzen, hat aber keine Reguläre Einheit in Verlusten oder Verstärkungen?",
          [o("Nein", f"{p}_O", note("Je Treffer eine Reguläre entfernen oder eine Elite durch eine Reguläre ersetzen; für je zwei Treffer kann eine Elite entfernt werden. Der Angreifer entscheidet zuerst. Verluste der Freien Völker werden aus dem Spiel genommen, Verluste des Schattens kommen zu den Verstärkungen.", 30, "Für je zwei Treffer kann ein Spieler auch einfach eine")),
           o("Ja", f"{p}_O", note("Die Elite-Einheit muss dann vernichtet werden, auch bei nur einem Treffer.", 30, "muss (auch bei nur"))])
        sieg_a = {"B": f"{p}_BE", "A": "E:K_AUS_SIEG"}.get(T, f"{p}_VR")
        if T == "B":
            q(f"{p}_BE", "Ist die Festung eine eigene Festung des Angreifers, die der Verteidiger erobert hatte?", [o("Nein", "E:K_BS_EROB"), o("Ja", "E:K_BS_RUECK")])
        q(f"{p}_O", "Wer hat nach dem Entfernen der Verluste noch Einheiten im Kampf?",
          [o("Beide Seiten", f"{p}_AB"), o("Nur der Angreifer", sieg_a, VERN), o("Nur der Verteidiger", "E:K_V_SIEG", VERN), o("Keine Seite", "E:K_BEIDE", VERN)])
        weiter = f"{pf}N_K0" if T == "S" else start
        wb = T != "S"
        if T == "B":
            q(f"{p}_BS", "Angreifer: Ersetzt du eine Elite-Einheit durch eine Reguläre, damit die Belagerungsschlacht weitergeht?", [o("Ja", start, back=True), o("Nein", "E:K_BS_ENDE")])
            nach_ab = f"{p}_BS"
        else:
            q(f"{p}_RZ", "Verteidiger: Ziehst du dich zurück?", [o("Nein", weiter, back=wb), o("Ja", f"{p}_Z1")])
            nach_ab = f"{p}_RZ"
        q(f"{p}_AB", "Angreifer: Brichst du den Angriff ab?", [o("Nein", nach_ab), o("Ja", "E:K_ABB_AUS" if T == "A" else "E:K_ABB")])
        if T != "B":
            nach_rz = "E:K_RZ_AUS" if T == "A" else f"{p}_VR"
            q(f"{p}_Z4", "Verteidiger: Ist ein Charakter der Stufe 0 Teil der Armee?", [o("Nein", nach_rz), o("Ja", nach_rz, note("Ein Charakter der Stufe 0 bleibt in der Region zurück.", 31, "bleibt dieser Charakter in der"))])
            q(f"{p}_Z3", "Verteidiger: Sind alle Nationen der Figuren, die sich zurückziehen, „Im Krieg“?", [o("Ja", f"{p}_Z4"), o("Nein", f"{p}_Z4", note("Beim Rückzug vom Kampf dürfen friedliche Nationen sich in Regionen anderer Nationen zurückziehen; bei ihrer nächsten Bewegung müssen sie die Region wieder verlassen, außer sie sind inzwischen „Im Krieg“.", 35, "Beim Rückzug vom Kampf"))])
            q(f"{p}_Z2", "Verteidiger: Gehört diese Region zu einer anderen Nation als die Figuren, die sich zurückziehen?", [o("Nein", f"{p}_Z4"), o("Ja", f"{p}_Z3")])
            q(f"{p}_Z1", "Verteidiger: Gibt es eine angrenzende freie Region für den Rückzug?", [o("Ja", f"{p}_Z2"), o("Nein", "X:rueckzug_frei")])
        if T not in ("B", "A"):
            q(f"{p}_VS", "Welche Siedlung ist in der umkämpften Region?", [o("Keine oder eine eigene, nicht eroberte", "E:K_VOR"), o("Eine Siedlung des Verteidigers", "E:K_EROB"), o("Eine eigene, vom Verteidiger eroberte Siedlung", "E:K_RUECK")])
            q(f"{p}_VR", "Angreifer: Bewegst du Figuren in die umkämpfte Region?", [o("Ja", f"{p}_VS", note("Der Angreifer darf sofort beliebig viele angreifende Figuren hineinbewegen; die Nachhut nicht.", 31, "darf der Angreifer sofort beliebig viele der")), o("Nein", "E:K_SIEG")])
        return start
    for pf, a_s, v_s in (("KA", c.side, other), ("KV", other, c.side)):
        for T in "NSFBA": kampf(pf, T, a_s, v_s)
        typen = [("Feldschlacht ohne Stadt, Wehranlage oder Festung", f"{pf}N_K0"), ("Stadt oder Wehranlage, erste Kampfrunde", f"{pf}S_K0"),
                 ("Stadt oder Wehranlage, ab der zweiten Kampfrunde", f"{pf}N_K0"), ("Festung", f"{pf}F_0"), ("Belagerungsschlacht", f"{pf}B_K0"), ("Ausfall", f"{pf}A_K0")]
        q(f"KF_{pf}", "Welcher Kampf läuft?", [o(l, t) for l, t in typen])
    q("KA_TYP", "Welcher Kampf beginnt?", [o("Feldschlacht ohne Stadt, Wehranlage oder Festung", "KAN_K0"), o("Stadt oder Wehranlage", "KAS_K0"), o("Festung", "KAF_0"), o("Belagerungsschlacht", "KAB_K0"), o("Ausfall", "KAA_K0")])
    q("K", "Welche Rolle hat deine Seite im Kampf?", [o("Angreifer", "KF_KA"), o("Verteidiger", "KF_KV")])

    # ---------- Phase 1, 3, Passen ----------
    lim = 4 if c.multi else 6
    q("P1_H", f"Hast du danach mehr als {lim} Handkarten?", [o("Nein", "E:PH1"), o("Ja", "E:PH1", note(f"Überzählige Karten sofort verdeckt abwerfen (Handkartenlimit {lim}).", 22 if lim == 6 else 45, "muss sofort überzählige Karten abwerfen" if lim == 6 else "beträgt das Handkartenlimit 4"))])
    q("P1_L", "Ist einer deiner Ereigniskartenstapel leer?", [o("Nein", "P1_H"), o("Ja", "P1_H", note("Abgeworfene Karten werden nicht neu gemischt; du ziehst nur noch vom anderen Stapel.", 22, "werden die abgeworfenen Karten nicht neu gemischt"))])
    if S:
        q("J_ZB", "Weist der Schatten genau einen Würfel zu?", [o("Ja","J_Z1"), o("Nein","X:jagd_max")])
        q("J_ZA", "Weist der Schatten mehr Würfel zu, als Gefährten in der Gemeinschaft sind?", [o("Nein","J_Z1"), o("Ja","J_ZB")])
    if S: q("J_Z1", "Hat der Spieler der Freien Völker in Phase 1 mindestens einen Aktionswürfel vom Jagdfeld zurückgenommen?", [o("Ja","E:J_ZUW",note("Der Schatten-Spieler muss mindestens einen Aktionswürfel der Jagd zuweisen.",18,"Er muss mindestens 1 Aktionswürfel")), o("Nein","E:J_ZUW")])
    q("PV", "Was möchtest du tun?", [o("Passen","PA_0"), o("Aktion verfallen lassen","VF_0")])

    # ---------- Phasen 2 und 6 ----------
    if F: q("PH_2c", "Ist die Gemeinschaft versteckt?", [o("Ja","E:PH2"), o("Nein","X:zeigen_versteckt")])
    q("PH_6b", "Hält der Spieler der Freien Völker Siedlungen des Schattens im Wert von mindestens 4 Siegpunkten?", [o("Ja","E:PH6"), o("Nein","E:PH6")])
    q("PH_6M2", "Haben die Freien Völker in dieser Runde versucht, die Gemeinschaft zu bewegen oder zu verstecken?", [o("Ja","PH_6a"), o("Nein","PH_6a",note("Die Macht des Rings steigt automatisch um 1.",43,"nicht versucht hat, die Gemeinschaft zu bewegen"))])
    q("PH_6M", "Ende von Phase 5: Ist die Gemeinschaft auf der Mordorleiste?", [o("Nein","PH_6a"), o("Ja","PH_6M2")])
    q("PH_6a", "Hält der Schatten Siedlungen der Freien Völker im Wert von mindestens 10 Siegpunkten?", [o("Ja","PH_6b"), o("Nein","PH_6b")])
    if F:
        q("PH_MO", "Ist die Gemeinschaft in Minas Morgul oder Morannon?", [o("Ja","E:PH2M"), o("Nein","X:mordor_ort")])
        q("PH_RG", "Hat der neue Ratgeber (mit) die höchste Stufe in der Gemeinschaft?", [o("Ja","E:PH2R"), o("Nein","X:ratgeber_stufe")])
        sp = note("Der Startspieler der Freien Völker entscheidet.", 45, "Der Startspieler der Freien Völker entscheidet") if c.players == 4 else None
        q("PH_2", "Was passiert in Phase 2?", [o("Die Gemeinschaft zeigt sich","PH_2c",sp), o("Ratgeber wechseln","PH_RG",sp), o("Mordor betreten","PH_MO",sp)])

    # ---------- Hauptmenü (Reihenfolge der Runde) ----------
    setdie(None)
    menu = [o("Ereigniskarten zu Rundenbeginn ziehen", "P1_L")]
    menu += [o("Gemeinschaft zeigen, Ratgeber wechseln oder Mordor betreten", "PH_2")] if F else [o("Würfel der Jagd zuweisen", "J_ZA")]
    menu += [o("Elbenring einsetzen", "EL_1"), o("Aktionswürfel einsetzen", "SYMBOL"), o("Laufenden Kampf fortsetzen", "K"),
             o("Passen oder Aktion verfallen lassen", "PV"), o("Siegbedingung prüfen", "PH_6M")]
    q("MENU", "Was passiert gerade?", menu)
    return N, E

def N_(t,p,a): return dict(t=t,p=p,a=a)
def ends(c):
    F=c.F; m=c.multi
    E={}
    def e(i,*notes): E[i]=list(notes)
    e("MOVE_FIN",N_("Die Armee wird in die angrenzende Region gestellt; der Aktionswürfel wird für die nächste Runde beiseite gelegt.",19,"legt er den entsprechenden Aktionswürfel für die nächste Runde"))
    e("REC_FIN",N_("Die Figuren werden von den verfügbaren Verstärkungen genommen und in die Siedlungen gestellt.",26,"nimmt er sie von seinen verfügbaren Verstärkungen"))
    e("DIP_FIN",N_("Den Politikmarker der Nation ein Feld nach unten schieben.",34,"ein Feld nach unten (in Richtung des Felds"))
    e("CARD_FIN",N_("Der Text der Karte wird ausgeführt, soweit möglich; Karte danach abwerfen, außer sie bleibt im Spiel.",22,"Aller Text einer Aktionskarte muss ausgeführt werden"))
    e("DRAW_FIN",N_("Eine Ereigniskarte von einem eigenen Ereigniskartenstapel ziehen.",21,"Eine Ereigniskarte von"))
    e("FG_FIN",N_("Gemeinschaftsmarker ein Feld vorrücken, die Jagd nach dem Ring durchführen, dann den Aktionswürfel auf das Jagdfeld legen.",20,"Den Gemeinschaftsmarker ein Feld auf der"))
    e("PH2R",N_("Die Charakterkarte des neuen Ratgebers offen oben auf den Gemeinschaftsstapel legen.",37,"Die Charakterkarte des Ratgebers liegt immer offen"))
    e("PH2M",N_("Ringträgerfigur auf das erste Feld der Mordorleiste stellen; neuen Jagdvorrat bilden (gezogene Auge-Plättchen zurückmischen, bereitgelegte besondere Plättchen hinzufügen).",43,"Die Ringträgerfigur wird auf das erste Feld der Mordorleiste"))
    e("FJ_NO",N_("Den eingesetzten Aktionswürfel auf das Jagdfeld legen.",37,"wird der eingesetzte Aktionswürfel auf das Jagdfeld gelegt"))
    e("FJ_FIN",N_("Erreicht die Macht des Rings 12, gewinnt der Schatten sofort.",43,"Sobald dieser Marker das Feld mit der 12 erreicht"),N_("Auswirkungen der Jagd in dieser Reihenfolge: 1) „Bleibt im Spiel“-Karte, 2) Fähigkeit des Ratgebers, dann Verlust hinnehmen, 3) Ring benutzen, 4) bei Entdeckt-Symbol Gemeinschaftsmarker auf „Entdeckt“.",42,"Eine erfolgreiche Jagd wird wie folgt abgehandelt"),N_("Danach den eingesetzten Aktionswürfel auf das Jagdfeld legen.",37,"wird der eingesetzte Aktionswürfel auf das Jagdfeld gelegt"))
    e("GV_FIN",N_("Gemeinschaftsmarker auf „Versteckt“ drehen; die Gemeinschaft wird dabei nicht bewegt, der Aktionswürfel kommt nicht auf das Jagdfeld.",39,"Die Gemeinschaft wird bei dieser Aktion nur versteckt"))
    e("GT_FIN",N_("Figur vom Gemeinschaftsfeld auf die Region der Ringträgerfigur stellen und so viele Regionen weit bewegen, wie der Gemeinschaftsmarker angibt, plus Stufe (Gruppe: höchste Stufe).",39,"plus so viele Regionen, wie seine Stufe angibt"))
    e("GB_FIN",N_("Gefährten dürfen bis zu so viele Regionen bewegt werden, wie ihre Stufe angibt; Gefährten in derselben Region können gemeinsam bewegt werden.",24,"um bis zu so viele Regionen"))
    e("SB_FIN",N_("Die Nazgûl dürfen auf beliebige Regionen gezogen werden; es müssen nicht alle bewegt werden.",24,"Es müssen nicht alle Nazgûl bewegt werden"))
    e("CHB_S",N_("Saruman kommt nach Orthanc. Es gelten die Regeln der Charakterkarte, nicht die normalen Rekrutierungsregeln.",24,"Für diesen Einsatz dieses"))
    e("CHB_H",N_("Alle Nationen der Freien Völker werden aktiviert (Charakterkarte). Es gilt keine Beschränkung, wenn die Armee in einer Festung belagert wird. Regeln der Charakterkarte, nicht die normalen Rekrutierungsregeln.",24,"Für diesen Einsatz dieses"))
    e("CHB_M",N_("Sauron muss nicht „Im Krieg“ sein. Auch eine belagerte Festung Saurons mit Schatten-Armee ist erlaubt. Regeln der Charakterkarte, nicht die normalen Rekrutierungsregeln.",24,"Für diesen Einsatz dieses"))
    e("WG_FIN",N_("Es gelten die Regeln auf der Charakterkarte: Charakterkarte lesen.",21,"gemäß den Regeln auf"))
    e("AUGE",N_("Würfel, die nach dem Wurf „Auge“ zeigen, werden sofort auf das Jagdfeld gelegt; keine Aktion.",21,"Alle Würfel, die nach dem Wurf das Symbol"))
    e("EL_FIN",N_("Danach normal eine Aktion ausführen, passen oder eine Aktion verfallen lassen.",21,"Danach führt er ganz normal eine Aktion aus"))
    e("PA_FIN",N_("Du darfst passen, anstatt eine Aktion auszuführen.",19,"darf passen anstatt eine Aktion auszuführen"),*([N_("Wer passt, ist selbst wieder an der Reihe, wenn seine Seite das nächste Mal dran ist, nicht sein Mitspieler.",45,"Wenn ein Spieler passt, ist er")] if m else []))
    e("VF_FIN",N_("Einen unbenutzten Aktionswürfel beiseite legen, ohne die Aktion auszuführen.",21,"Man darf auch eine Aktion verfallen lassen"))
    e("K_FEST",N_("Der Angreifer ist in die Region um die Festung vorgerückt: Die Festung gilt als belagert, der Kampf ist zu Ende.",31,"Wenn der Angreifer in die Region vorrückt"),N_("Politik: Der Politikmarker jeder Nation mit angegriffenen Einheiten rückt ein Feld vor; Nationen der Freien Völker werden dabei aktiviert. Jeder Kampf zählt als ein Angriff.",34,"wobei jeder Kampf als ein Angriff"))
    e("J_ZUW",N_("Höchstens so viele Würfel wie Gefährten in der Gemeinschaft, mindestens einen immer; zugewiesene Würfel werden nicht geworfen." + (" Der Startspieler des Schattens entscheidet." if m and not F else ""),19,"Er kann höchstens so viele Aktionswürfel der Jagd"))
    e("PH1",N_("Würfel bereitlegen und Ereigniskarten ziehen." + (" In Runde 1 je 1 Karte von jedem eigenen Stapel, ab Runde 2 nur 1 Karte von einem eigenen Stapel nach Wahl. Handkartenlimit 4; Kartentausch mit dem Mitspieler möglich." if m else " Je 1 Karte von jedem eigenen Stapel ziehen."),18,"Jeder Spieler legt die Würfel bereit"))
    e("PH2",N_("Die Gemeinschaft zeigt sich: Ringträgerfigur bis zur Zahl des Gemeinschaftsmarkers weit bewegen, Marker auf 0; in einer Stadt oder Festung der Freien Völker wird die Nation aktiviert und die Macht des Rings um 1 verringert.",38,"darf der Spieler der"))
    e("PH4",N_("Alle Aktionswürfel werfen (außer denen auf dem Jagdfeld); der Schatten legt Augen sofort auf das Jagdfeld.",18,"Jeder Spieler wirft seine Aktionswürfel"))
    e("PH6",N_("Der Schatten gewinnt ab 10, die Freien Völker ab 4 Siegpunkten; bei gleichzeitiger Erfüllung hat die niedrigere Zahl der Siegbedingung Vorrang.",44,"Wenn zwei oder mehr Siegbedingungen gleichzeitig"))
    # --- Karten (K1-K4)
    E["CHB_S"].append(knote("„Saruman kann Orthanc nicht verlassen.“", "Schergenkarte 1/3: Saruman, Verdorbener Zauberer (Schatten)"))
    E["CHB_H"].append(knote("„Alle Nationen der Freien Völker werden aktiviert.“", "Schergenkarte 3/3: Der Hexenkönig, Der Schwarze Heermeister (Schatten)"))
    E["CHB_M"].append(knote("Saurons Mund kommt in eine Region der Sauron-Nation, in der eine Festung vom Schatten gehalten wird (egal, ob belagert oder nicht).", "Schergenkarte 2/3: Saurons Mund, Befehlshaber von Barad-Dûr (Schatten)"))
    if F:
        _g = "Gefährtenkarte 8/11: Gandalf der Weiße, Bote aus dem Westen (Freie Völker)"
        E["WG_G"] = [knote("Wenn Gandalf der Graue auf dem Spielplan ist, ersetze ihn durch Gandalf den Weißen; wenn nicht, stelle Gandalf den Weißen nach Fangorn oder in eine von den Freien Völkern gehaltene Elben-Festung (selbst wenn sie belagert wird).", _g), E["WG_FIN"][0]]
        E["WG_A"] = [knote("Streicher wird durch Aragorn ersetzt.", "Gefährtenkarte 9/11: Aragorn, Erbe des Isildur (Freie Völker)"), E["WG_FIN"][0]]
    for _x in cards_for(c):
        _src = f"Ereigniskarte „{_x['title']}“ ({cards.quelle(_x)})"
        E[f"KE_{cid(_x)}"] = [knote("\n".join(eff_rest(_x["lines"], _x["cond"])), _src), E["CARD_FIN"][0]]
    # Kampf-Enden (Politik einmal pro Kampf)
    POLK = N_("Politik: Der Politikmarker jeder Nation mit angegriffenen Einheiten rückt ein Feld vor; Nationen der Freien Völker werden dabei aktiviert. Jeder Kampf zählt als ein Angriff.",34,"wobei jeder Kampf als ein Angriff")
    EROB = N_("Siedlung erobert: Eroberungsmarker legen; Stadt 1, Festung 2 Siegpunkte; Politikmarker der Nation ein Feld vor; dort keine Rekrutierung des Gegners.",32,"legt einen seiner Eroberungsmarker")
    ZEHN = N_("Danach höchstens 10 Einheiten in der Region; überzählige kommen zu den Verstärkungen.",26,"mehr als 10 eigene Einheiten in derselben")
    e("K_ABB",N_("Der Kampf endet; die überlebenden Einheiten des Angreifers bleiben in ihrer Region.",31,"bleiben seine"),POLK)
    e("K_ABB_AUS",N_("Der Ausfall endet; die Armee kehrt in die Festung zurück.",32,"kehrt seine Armee in die Festung"),POLK)
    e("K_RZ_AUS",N_("Die belagernde Armee zieht sich in eine freie angrenzende Region zurück; die Belagerung endet. Die Armee des Ausfalls kann die Region nicht verlassen.",32,"Wenn der Angreifer den Ausfall gewinnt"),POLK)
    e("K_AUS_SIEG",N_("Die Belagerung endet; überlebende Einheiten werden vom Festungsfeld zurück in die Region gestellt. Die Armee des Ausfalls kann die Region nicht verlassen.",32,"Wenn der Angreifer den Ausfall gewinnt"),POLK)
    e("K_BS_EROB",N_("Die Armee in der Festung ist vernichtet: Die Festung ist erobert.",32,"die Armee, die eine Festung verteidigt, vollständig"),EROB,POLK)
    e("K_BS_ENDE",N_("Die Belagerungsschlacht endet; die verteidigende Armee bleibt belagert.",32,"gilt die verteidigende Armee"),POLK)
    e("K_V_SIEG",N_("Der Kampf endet; die angreifende Armee ist vernichtet.",31,"Ein Kampf endet, wenn der Angreifer den Kampf abbricht"),POLK)
    e("K_BEIDE",N_("Der Kampf endet; beide Armeen sind vernichtet.",31,"Ein Kampf endet, wenn der Angreifer den Kampf abbricht"),POLK)
    e("K_SIEG",N_("Der Kampf endet; die angreifende Armee bleibt in ihrer Region.",28,"bewegt sie sich"),POLK)
    e("K_VOR",N_("Die angreifenden Figuren stehen jetzt in der umkämpften Region.",31,"darf der Angreifer sofort beliebig viele der"),ZEHN,POLK)
    e("K_RUECK",N_("Die angreifenden Figuren stehen jetzt in der umkämpften Region.",31,"darf der Angreifer sofort beliebig viele der"),N_("Rückeroberung: Der Gegner nimmt seinen Eroberungsmarker vom Brett und verliert die Siegpunkte dieser Siedlung.",32,"dessen Gegner eine Siedlung zurückerobert"),ZEHN,POLK)
    e("K_BS_RUECK",N_("Die Armee in der Festung ist vernichtet: Die eigene Festung ist zurückerobert.",32,"die Armee, die eine Festung verteidigt, vollständig"),N_("Der Gegner nimmt seinen Eroberungsmarker vom Brett und verliert die Siegpunkte dieser Festung.",32,"dessen Gegner eine Siedlung zurückerobert"),POLK)
    e("K_FEST_NV",N_("Der Verteidiger steht in der Festung; ohne Vorrücken des Angreifers gilt sie nicht als belagert.",31,"Wenn der Angreifer in die Region vorrückt"),POLK)
    e("K_EROB",N_("Die angreifenden Figuren stehen jetzt in der umkämpften Region.",31,"darf der Angreifer sofort beliebig viele der"),EROB,ZEHN,POLK)
    for _k, _v in spielhilfe.THEMEN.items():
        E[f"SH_{_k}"] = [N_(t, pg, a) for t, pg, a in _v[1]]
    # --- Offizielle FAQ v1.2 (nur, was das deutsche Regelheft bzw. der deutsche Kartentext nicht regelt)
    E["MOVE_FIN"].append(FAQ["27"]); E["PH2"].append(FAQ["41"])
    if not m: E["PH1"].append(FAQ["22"])
    if F: E["WG_G"].append(FAQ["34"]); E["WG_A"].append(FAQ["34"])
    import re as _re
    for _x in cards_for(c):
        _t = " ".join(_x["lines"])
        _k = list(FAQ_KARTEN.get(_x["title"], []))
        if _re.search(r"(Stadt|Festung|Siedlung)[^.]{0,15}(der Freien Völker|des Schattens)", _t): _k.append("11")
        for _f in _k: E[f"KE_{cid(_x)}"].append(FAQ[_f])
    e("FIN")
    return E


# Startfragen (vor build(); feste Darstellung). ui: "widget" | "overlay"; border: Rahmenfarbe je Option; symbol: Symbolbild je Option
START = [
    dict(id="ST_MODUS", q="Wähle aus, wobei ich dich unterstützen kann:", ui="widget",
         opts=[dict(l="Regelfragen"), dict(l="Spielhilfe"), dict(l="Zug durchspielen"), dict(l="Spielaufbau")]),
    dict(id="ST_START", q="Wer hat in dieser Runde die Startspielermarker?", ui="widget", when="3|4",
         opts=[dict(l="Gondor und Hexenkönig", when="4"), dict(l="Rohan und Saruman", when="4"),
               dict(l="Hexenkönig", when="3"), dict(l="Saruman", when="3")]),
    dict(id="ST_SEITE", q="Welche Seite fragt?", ui="widget",
         opts=[dict(l="Freie Völker", border="#185FA5"), dict(l="Schatten", border="#A32D2D")]),
    dict(id="ST_SPIELER", q="Mit wie vielen Spielern spielt ihr?", ui="overlay",
         opts=[dict(l="2 Spieler"), dict(l="3 Spieler"), dict(l="4 Spieler")]),
    dict(id="ST_ROLLE_F", q="Welche Rolle spielst du?", ui="overlay", when="F4",
         opts=[dict(l="Gondor-Spieler"), dict(l="Rohan-Spieler")]),
    dict(id="ST_ROLLE_S", q="Welche Rolle spielst du?", ui="overlay", when="S3|S4",
         opts=[dict(l="Hexenkönig-Spieler"), dict(l="Saruman-Spieler")]),
]
SYMBOLE = {"Charakter","Armee","Rekrutierung","Rekrutierung/Armee","Ereignis","Auge","Wille des Westens"}
# Darstellungsregel für Spielfragen: widget wenn >4 Optionen oder Symbole/Seitenfarben nötig (SYMBOL, MENU), sonst overlay.
def ui_of(node_id, node):
    labs = {o["l"] for o in node["opts"]}
    if node_id in ("SYMBOL", "MENU") or len(node["opts"]) > 4 or len(labs & SYMBOLE) >= 2:
        return "widget"
    return "overlay"

# Ablauf: Bei JEDEM Start einer Abfrage (nach jeder abgeschlossenen Antwort) zuerst ST_SEITE, dann MENU. Spielerzahl/Rolle nur einmal pro Sitzung.
ASK_SIDE_EACH_QUERY = True

# Korrektur: Bei 3/4 Spielern wird auch die Rolle bei jedem Start einer Abfrage erfragt (ST_SEITE -> ST_ROLLE_* -> MENU).
# Nur ST_SPIELER wird einmal pro Sitzung gestellt.
ASK_ROLE_EACH_QUERY = True

# Reihenfolge (verbindlich): ST_SPIELER (einmal pro Sitzung) -> je Abfrage: ST_SEITE -> ST_ROLLE_* (nur 3/4 Spieler) -> MENU
START.sort(key=lambda s: ["ST_MODUS","ST_SPIELER","ST_START","ST_SEITE","ST_ROLLE_F","ST_ROLLE_S"].index(s["id"]))
# Ablauf (verbindlich, 29.12.): je Anfrage ST_MODUS (Startwidget, widgets/start.html):
#  Spielaufbau -> ST_SPIELER -> widgets/aufbau_<n>.html | Regelfragen -> freie Frage (Projektanweisungen)
#  | Spielhilfe -> Themenliste -> data/spielhilfe/<Thema>.html | Zug durchspielen -> ST_SPIELER -> ST_START (3/4) -> runde.py (Phase 1–6, alle Spieler)
# ST_SEITE/ST_ROLLE_* werden nur noch innerhalb von „Zug durchspielen“ über runde.py bestimmt (Kontext je Spieler).
SPIELHILFE = [(spielhilfe.label(k), "SH:" + k) for k in spielhilfe.REIHENFOLGE]

# Ausgabe ⛔: Reihenfolge fest: (1) SendUserMessage "⛔ Aktion nicht möglich." + Grund + Quelle (Kapitel, Seite), (2) Seitenwidget mit Markierung, (3) Variantenfrage.
# Person-sichtbarer Text zwischen Werkzeugaufrufen geht nur über SendUserMessage (sonst wird er zusammengefasst/nicht angezeigt).
X_OUTPUT_ORDER = ("message", "page_widget", "variants")

# Nach jeder Antwort (Ergebnis, nicht ⛔-Varianten) direkt die Startfrage zeigen, kein "Next" tippen nötig
AFTER_ANSWER_SHOW = "ST_MODUS"
# Gilt auch nach Antworten auf Nachfragen/Seitenfragen des Nutzers und nach Bestätigungen: jede Antwort endet mit der Startfrage, wenn keine Frage offen ist
AFTER_ANSWER_ALSO_SIDE_QUESTIONS = True
