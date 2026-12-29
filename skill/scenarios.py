import sys; sys.path.insert(0,'/home/claude/skill')
import catalog
def walk(c, labels, start="MENU"):
    N,E=catalog.build(c); cur=start; notes=[]; trail=[]
    for l in labels:
        if cur not in N: return ("ENDEARLY",cur,notes)
        n=N[cur]; m=[x for x in n['opts'] if x['l']==l]
        assert m, f"{c.key}: Label '{l}' nicht in {cur}: {[x['l'] for x in n['opts']]}"
        cur=m[0]['to']; trail.append(cur)
        if m[0]['note']: notes.append((m[0]['note'][0] if isinstance(m[0]['note'],list) else m[0]['note'])['t'][:40])
    return (cur, notes)
F2=catalog.Ctx("F",2); S2=catalog.Ctx("S",2); F3=catalog.Ctx("F",3); F4G=catalog.Ctx("F",4,"Gondor"); S4S=catalog.Ctx("S",4,"Saruman"); S4H=catalog.Ctx("S",4,"Hexenkoenig"); S3H=catalog.Ctx("S",3,"Hexenkoenig")
A=["Aktionswürfel einsetzen"]
KN=["Nein","Nein","Nein"]
T=[
 (F2,A+["Rekrutierung/Armee","Armee","Armeen bewegen"],"PRE:M1:own" if False else "M1_BEL"),
 (S2,A+["Rekrutierung/Armee","Rekrutierung","Diplomatischer Einsatz","Sauron","Nein"],"E:DIP_FIN"),
 (F2,["Elbenring einsetzen","Nein","Ja","Rekrutierung/Armee"],"E:EL_FIN"),
 (F2,A+["Rekrutierung/Armee","Armee","Gegnerische Armee angreifen","Ja","Gegnerische Armee in angrenzender Region angreifen","Ja"],"X:belagert_angriff"),
 (S2,A+["Charakter","Armee mit Anführer bewegt sich/greift an","Greift an","Ja","Ja","Gegnerische Armee in angrenzender Region angreifen","Ja"],"X:belagert_angriff"),
 (F2,A+["Rekrutierung/Armee","Armee","Gegnerische Armee angreifen","Ja","Gegnerische Armee in angrenzender Region angreifen","Nein","Normale Grenze (weiße Linie/Fluss)","Ja","Nein","Stadt oder Wehranlage"]+KN+["Beide Seiten","Nein","Nein"],"KAN_K0"),
 (F2,A+["Rekrutierung/Armee","Armee","Gegnerische Armee angreifen","Ja","Gegnerische Armee in angrenzender Region angreifen","Nein","Normale Grenze (weiße Linie/Fluss)","Ja","Nein","Weder Stadt noch Wehranlage noch Festung"]+KN+["Nur der Angreifer","Ja","Eine Siedlung des Verteidigers"],"E:K_EROB"),
 (F2,A+["Rekrutierung/Armee","Armee","Gegnerische Armee angreifen","Ja","Gegnerische Armee in angrenzender Region angreifen","Nein","Normale Grenze (weiße Linie/Fluss)","Ja","Nein","Weder Stadt noch Wehranlage noch Festung"]+KN+["Nur der Angreifer","Ja","Eine eigene, vom Verteidiger eroberte Siedlung"],"E:K_RUECK"),
 (F2,A+["Rekrutierung/Armee","Armee","Armeen bewegen","Nein","Normale Grenze (weiße Linie/Fluss)","Eigene, vom Gegner eroberte Siedlung ohne gegnerische Einheiten","Nein","Ja","Nein","Nein"],"E:MOVE_FIN"),
 (S2,A+["Armee","Gegnerische Armee angreifen","Ja","Gegnerische Armee in angrenzender Region angreifen","Nein","Normale Grenze (weiße Linie/Fluss)","Ja","Nein","Festung","Rückzug in die Festung","Nein","Nein"],"E:K_FEST_NV"),
 (S2,A+["Armee","Gegnerische Armee angreifen","Ja","Gegnerische Armee in angrenzender Region angreifen","Nein","Normale Grenze (weiße Linie/Fluss)","Ja","Nein","Festung","Rückzug in die Festung","Ja","Ja"],"E:K_FEST"),
 (S2,A+["Armee","Gegnerische Armee angreifen","Ja","Belagerungsschlacht","Ja"]+KN+["Beide Seiten","Nein","Nein"],"E:K_BS_ENDE"),
 (S2,A+["Armee","Gegnerische Armee angreifen","Ja","Belagerungsschlacht","Ja"]+KN+["Nur der Angreifer","Nein"],"E:K_BS_EROB"),
 (S2,A+["Armee","Gegnerische Armee angreifen","Ja","Belagerungsschlacht","Ja"]+KN+["Nur der Angreifer","Ja"],"E:K_BS_RUECK"),
 (F2,["Laufenden Kampf fortsetzen","Verteidiger","Feldschlacht ohne Stadt, Wehranlage oder Festung"]+KN+["Beide Seiten","Nein","Ja","Nein"],"X:rueckzug_frei"),
 (F2,["Laufenden Kampf fortsetzen","Verteidiger","Feldschlacht ohne Stadt, Wehranlage oder Festung"]+KN+["Beide Seiten","Nein","Ja","Ja","Ja","Nein","Nein","Nein"],"E:K_SIEG"),
 (F2,["Laufenden Kampf fortsetzen","Angreifer","Ausfall"]+KN+["Beide Seiten","Ja"],"E:K_ABB_AUS"),
 (F2,["Laufenden Kampf fortsetzen","Angreifer","Ausfall"]+KN+["Beide Seiten","Nein","Ja","Ja","Nein","Nein"],"E:K_RZ_AUS"),
 (F2,["Laufenden Kampf fortsetzen","Angreifer","Feldschlacht ohne Stadt, Wehranlage oder Festung"]+KN+["Nur der Verteidiger"],"E:K_V_SIEG"),
 (F2,["Laufenden Kampf fortsetzen","Angreifer","Feldschlacht ohne Stadt, Wehranlage oder Festung"]+KN+["Beide Seiten","Nein","Nein"],"KAN_K0"),
 (F2,["Ereigniskarten zu Rundenbeginn ziehen","Ja","Ja"],"E:PH1"),
 (S4S,["Ereigniskarten zu Rundenbeginn ziehen","Nein","Nein"],"E:PH1"),
 (S2,["Würfel der Jagd zuweisen","Nein","Ja"],"E:J_ZUW"),
 (S2,["Würfel der Jagd zuweisen","Ja","Nein"],"X:jagd_max"),
 (S2,["Würfel der Jagd zuweisen","Ja","Ja","Nein"],"E:J_ZUW"),
 (F2,["Passen oder Aktion verfallen lassen","Aktion verfallen lassen","Ja"],"E:VF_FIN"),
 (S2,["Siegbedingung prüfen","Nein","Ja","Nein"],"E:PH6"),
 (F2,["Siegbedingung prüfen","Ja","Nein","Nein","Nein"],"E:PH6"),
 (S4S,A+["Charakter","Armee mit Anführer bewegt sich/greift an","Bewegt sich","Ja","Nein","Nein","Ja"],"MC_BEL"),
 (S4S,A+["Charakter","Armee mit Anführer bewegt sich/greift an","Bewegt sich","Ja","Nein","Nein","Nein"],"X:charakterwuerfel_armee"),
 (S4S,A+["Charakter","Armee mit Anführer bewegt sich/greift an","Greift an","Ja","Nein","Nein","Ja"],"TC_NK"),
 (S4S,A+["Charakter","Armee mit Anführer bewegt sich/greift an","Bewegt sich","Ja","Ja","Mein Mitspieler, ich bewege nur meinen Teil heraus"],"MC_0"),
 (S4S,A+["Armee","Armeen bewegen","Ja","Ja","Mein Mitspieler, ich bewege nur meinen Teil heraus"],"M1_BEL"),
 (S4S,A+["Armee","Gegnerische Armee angreifen","Ja","Ja","Mein Mitspieler"],"X:gemischte_armee"),
 (F4G,["Gemeinschaft zeigen, Ratgeber wechseln oder Mordor betreten","Ratgeber wechseln","Ja"],"E:PH2R"),
 (F2,A+["Rekrutierung/Armee","Armee","Armeen bewegen","Nein","Dicke schwarze Linie"],"X:schwarz"),
 (F2,A+["Rekrutierung/Armee","Armee","Armeen bewegen","Nein","Normale Grenze (weiße Linie/Fluss)","Gegnerische Einheiten"],"X:gegn_einh_bewegen"),
 (F2,A+["Rekrutierung/Armee","Armee","Armeen bewegen","Ja"],"X:belagert_verlassen"),
 (F2,A+["Rekrutierung/Armee","Armee","Armeen bewegen","Nein","Normale Grenze (weiße Linie/Fluss)","Eigene Figuren","Ja","Nein"],"X:friedlich_bewegen"),
 (F2,A+["Rekrutierung/Armee","Armee","Armeen bewegen","Nein","Normale Grenze (weiße Linie/Fluss)","Nichts","Nein","Ja","Ja","Trotzdem bewegen","Nein"],"E:MOVE_FIN"),
 (F2,A+["Rekrutierung/Armee","Armee","Armeen bewegen","Nein","Normale Grenze (weiße Linie/Fluss)","Nichts","Nein","Nein","Nur Anführer"],"X:anfuehrer_allein"),
 (F2,A+["Rekrutierung/Armee","Armee","Armeen bewegen","Nein","Normale Grenze (weiße Linie/Fluss)","Nichts","Nein","Nein","Einheiten und Anführer","Ja","Nein","Nein"],"E:MOVE_FIN"),
 (F2,A+["Charakter","Armee mit Anführer bewegt sich/greift an","Bewegt sich","Nein"],"X:charakterwuerfel_armee"),
 (F2,A+["Charakter","Armee mit Anführer bewegt sich/greift an","Greift an","Nein"],"X:charakterwuerfel_angriff"),
 (S2,A+["Charakter","Armee mit Anführer bewegt sich/greift an","Greift an","Nein"],"X:charakterwuerfel_angriff"),
 (F2,A+["Rekrutierung/Armee","Armee","Gegnerische Armee angreifen","Keine"],"X:nicht_im_krieg_angriff"),
 (F2,A+["Rekrutierung/Armee","Armee","Gegnerische Armee angreifen","Ja","Gegnerische Armee in angrenzender Region angreifen","Nein","Normale Grenze (weiße Linie/Fluss)","Nein"],"X:keine_einheiten_kampf"),
 (F2,A+["Rekrutierung/Armee","Armee","Gegnerische Armee angreifen","Ja","Gegnerische Armee in angrenzender Region angreifen","Nein","Normale Grenze (weiße Linie/Fluss)","Ja","Ja"],"X:belagerte_angriff"),
 (F2,A+["Rekrutierung/Armee","Armee","Gegnerische Armee angreifen","Ja","Ausfall","Nein"],"X:kein_ausfall"),
 (F2,A+["Rekrutierung","Verstärkungen rekrutieren","Eine Elite-Einheit","Gondor","Nein"],"X:rekr_im_krieg"),
 (F2,A+["Rekrutierung","Verstärkungen rekrutieren","Zwei Reguläre Einheiten","Gondor","Ja","Ja","Nein"],"X:rekr_siedlungen"),
 (F2,A+["Rekrutierung","Diplomatischer Einsatz","Gondor","Nein","Ja","Ja"],"X:dipl_passiv"),
 (F2,A+["Rekrutierung","Diplomatischer Einsatz","Gondor","Nein","Ja","Nein"],"E:DIP_FIN"),
 (S2,A+["Rekrutierung","Diplomatischer Einsatz","Sauron","Nein"],"E:DIP_FIN"),
 (S2,A+["Rekrutierung","Diplomatischer Einsatz","Isengart","Ja"],"X:dipl_imkrieg"),
 (S2,A+["Rekrutierung","Verstärkungen rekrutieren","Eine Reguläre Einheit und einen Nazgûl","Isengart","Ja","Nein"],"X:rekr_nazgul_krieg"),
 (S4S,A+["Rekrutierung","Verstärkungen rekrutieren","Eine Elite-Einheit","Andere Nation"],"X:eigene_nationen"),
 (S4S,A+["Rekrutierung","Verstärkungen rekrutieren","Zwei Nazgûl"],"X:nur_hexenkoenig"),
 (S4H,A+["Rekrutierung","Verstärkungen rekrutieren","Zwei Nazgûl","Ja","Nein"],"X:rekr_nazgul_festung"),
 (S4H,A+["Charakter","Schergen bewegen","Saruman"],"X:eigene_nationen"),
 (S2,A+["Charakter","Schergen bewegen","Saruman","Ja"],"X:saruman_orthanc"),
 (S2,A+["Charakter","Schergen bewegen","Saurons Mund","Mehr als 3"],"X:mund_3"),
 (S2,A+["Charakter","Schergen bewegen","Nazgûl","Region mit Festung der Freien Völker","Nein"],"X:nazgul_festung"),
 (F2,A+["Charakter","Fortschritt der Gemeinschaft","Nein"],"X:fortschritt_entdeckt"),
 (F2,A+["Charakter","Die Gemeinschaft verstecken","Nein"],"X:verstecken_nur_entdeckt"),
 (F2,A+["Charakter","Gefährten trennen","Ja"],"X:trennen_mordor"),
 (F2,A+["Charakter","Gefährten bewegen","Ja","Ja"],"X:stufe0"),
 (F2,A+["Wille des Westens","Würfel auf anderes Symbol drehen","Rekrutierung/Armee","Armee","Armeen bewegen","Nein","Dicke schwarze Linie"],"X:schwarz"),
 (F2,A+["Ereignis","Ereigniskarte ziehen","Charakterstapel","Ja"],"X:stapel_leer"),
 (F2,A+["Rekrutierung/Armee","Armee","Ereigniskarte spielen","Karte fehlt in der Liste","Charakter"],"X:karte_symbol"),
 (F2,A+["Rekrutierung/Armee","Armee","Ereigniskarte spielen","Karte fehlt in der Liste","Armee","Nicht erfüllt"],"X:karte_bedingung"),
 (F3,A+["Rekrutierung/Armee","Armee","Armeen bewegen","Ja"],"X:drei_folgeaktion"),
 (F4G,A+["Rekrutierung/Armee","Armee","Armeen bewegen","Nein"],"X:eigene_nationen"),
 (F4G,A+["Rekrutierung/Armee","Armee","Armeen bewegen","Ja","Ja","Mein Mitspieler"],"X:gemischte_armee"),
 (F4G,A+["Ereignis","Ereigniskarte spielen","Charakter","Karte fehlt in der Liste","Nein"],"X:karte_spieler"),
 (S2,["Elbenring einsetzen","Ja"],"X:elbenring_einmal"),
 (F2,["Elbenring einsetzen","Nein","Ja","Wille des Westens"],"X:elbenring_wille"),
 (S2,["Elbenring einsetzen","Nein","Ja","Ja"],"X:elbenring_auge"),
 (F2,["Passen oder Aktion verfallen lassen","Passen","Nein"],"X:passen"),
 (F2,["Laufenden Kampf fortsetzen","Angreifer","Festung","Feldschlacht","Ja","Effekt fehlt in der Liste","Nicht erfüllt"],"X:kampfkarte_bedingung"),
 (F2,["Gemeinschaft zeigen, Ratgeber wechseln oder Mordor betreten","Die Gemeinschaft zeigt sich","Nein"],"X:zeigen_versteckt"),
 (F2,["Gemeinschaft zeigen, Ratgeber wechseln oder Mordor betreten","Ratgeber wechseln","Nein"],"X:ratgeber_stufe"),
 (F2,["Gemeinschaft zeigen, Ratgeber wechseln oder Mordor betreten","Ratgeber wechseln","Ja"],"E:PH2R"),
 (F2,["Gemeinschaft zeigen, Ratgeber wechseln oder Mordor betreten","Mordor betreten","Nein"],"X:mordor_ort"),
 (F2,["Gemeinschaft zeigen, Ratgeber wechseln oder Mordor betreten","Mordor betreten","Ja"],"E:PH2M"),
 (F2,A+["Charakter","Gefährten bewegen","Ja","Nein","Nein","Ja"],"X:gef_weite"),
 (F2,A+["Charakter","Gefährten bewegen","Ja","Nein","Nein","Nein","Normale Grenze (weiße Linie/Fluss)","Ja"],"X:gef_belagert"),
 (F2,A+["Charakter","Gefährten bewegen","Ja","Nein","Nein","Nein","Normale Grenze (weiße Linie/Fluss)","Nein","Nein","Nein"],"E:GB_FIN"),
 (F2,A+["Rekrutierung/Armee","Armee","Armeen bewegen","Nein","Normale Grenze (weiße Linie/Fluss)","Von dir belagerte Festung, Gegner nur darin","Nein","Ja","Nein","Nein"],"E:MOVE_FIN"),
 (S2,A+["Armee","Armeen bewegen","Nein","Normale Grenze (weiße Linie/Fluss)","Von dir belagerte Festung, Gegner nur darin","Nein","Ja","Nein","Nein","Nein"],"E:MOVE_FIN"),
    (S2,A+["Rekrutierung","Einen Schergen ins Spiel bringen","Saruman","Nein"],"X:saruman_krieg"),
    (S2,A+["Rekrutierung","Einen Schergen ins Spiel bringen","Saruman","Ja","Nein","Nein"],"E:CHB_S"),
    (S2,A+["Rekrutierung","Einen Schergen ins Spiel bringen","Saruman","Ja","Ja"],"X:saruman_orthanc_erobert"),
    (S2,A+["Rekrutierung","Einen Schergen ins Spiel bringen","Der Hexenkönig","Ja","Nein"],"X:hk_krieg_fv"),
    (S2,A+["Rekrutierung","Einen Schergen ins Spiel bringen","Saurons Mund","Nein","Nein"],"X:mund_bedingung"),
    (S2,A+["Rekrutierung","Einen Schergen ins Spiel bringen","Saurons Mund","Ja","Nein","Nein"],"E:CHB_M"),
    (S2,A+["Rekrutierung","Einen Schergen ins Spiel bringen","Saurons Mund","Ja","Ja"],"X:mund_festung"),
    (S2,A+["Rekrutierung","Einen Schergen ins Spiel bringen","Saurons Mund","Ja","Nein","Ja"],"X:mund_festung"),
    (S2,A+["Rekrutierung","Einen Schergen ins Spiel bringen","Saruman","Ja","Nein","Ja"],"X:saruman_einmal"),
 (F2,A+['Charakter', 'Gefährten trennen']+["Ja"],"X:trennen_mordor"),
 (F2,A+['Charakter', 'Gefährten trennen']+["Nein","Nein","Nein","Nein","Normale Grenze (weiße Linie/Fluss)","Nein","Nein","Nein"],"E:GT_FIN"),
 (F2,A+['Charakter', 'Gefährten trennen']+["Nein","Nein","Ja","Nein","Normale Grenze (weiße Linie/Fluss)","Nein","Ja","Ja"],"E:GT_FIN"),
 (F2,A+['Charakter', 'Gefährten trennen']+["Nein","Nein","Nein","Ja"],"X:trennen_weite"),
 (F2,A+["Charakter","Gefährten trennen","Nein","Nein","Nein","Nein","Normale Grenze (weiße Linie/Fluss)","Ja"],"X:gef_belagert"),
 (F2,A+['Charakter', 'Gefährten trennen']+["Nein","Nein","Nein","Nein","Dicke schwarze Linie"],"X:schwarz"),
 (F2,A+['Charakter', 'Gefährten trennen']+["Nein","Ja","Ja"],"X:gef_belagert"),
 (F2,A+['Charakter', 'Gefährten trennen']+["Nein","Ja","Nein","Ja"],"E:GT_FIN"),
 (F2,A+["Charakter","Fortschritt der Gemeinschaft","Ja","Ja","Ja","Nein","Auge","Ja","Nein"],"E:FJ_FIN"),
 (F2,A+["Charakter","Fortschritt der Gemeinschaft","Ja","Ja","Nein","Ja","Ja","Negativer Wert"],"E:FJ_FIN"),
 (F2,A+['Charakter', 'Fortschritt der Gemeinschaft', 'Ja', 'Nein']+["3","1","Nein","Nein","Nein","Nein"],"E:FJ_NO"),
 (F2,A+['Charakter', 'Fortschritt der Gemeinschaft', 'Ja', 'Nein']+["5 oder mehr","3 oder mehr","Ja","Ja","Ja","Ja","Nein","Zahl","Ja","Nein"],"E:FJ_FIN"),
 (F2,A+['Charakter', 'Fortschritt der Gemeinschaft', 'Ja', 'Nein']+["2","0","Nein","Nein","Nein","Ja","Nein","Negativer Wert"],"E:FJ_FIN"),
 (F3,A+['Charakter', 'Fortschritt der Gemeinschaft', 'Ja', 'Nein']+["2","0","Nein","Nein","Nein","Ja","Ja","Zahl","Ja","Nein","Nein","Ja"],"E:FJ_FIN"),
 (F3,A+["Charakter","Fortschritt der Gemeinschaft","Ja","Nein","2","0","Nein","Nein","Nein","Ja","Ja","Negativer Wert","Ja"],"X:entdeckt_stadt"),
 (F4G,A+['Charakter', 'Fortschritt der Gemeinschaft', 'Ja', 'Nein']+["1","2","Ja","Nein","Ja","Ja","Nein","Auge","Ja","Ja","Den Ratgeber"],"E:FJ_FIN"),
 (F2,A+['Charakter', 'Fortschritt der Gemeinschaft', 'Ja', 'Nein']+["4","0","Nein","Nein","Nein","Ja","Nein","Würfel-Symbol","Nein"],"E:FJ_FIN"),
]

# --- Kartentexte (K1-K4)
W=A+["Wille des Westens","Einen Gefährten ins Spiel bringen"]
T+=[
 (F2,W+["Gandalf der Weiße","Nein"],"X:gandalf_grau"),
 (F2,W+["Gandalf der Weiße","Ja","Nein"],"X:gandalf_scherge"),
 (F2,W+["Gandalf der Weiße","Ja","Ja"],"E:WG_G"),
 (F2,W+["Aragorn","Nein"],"X:aragorn_ort"),
 (F2,W+["Aragorn","Ja","Nein"],"X:aragorn_siedlung"),
 (F2,W+["Aragorn","Ja","Ja"],"E:WG_A"),
 (F2,A+["Rekrutierung/Armee","Armee","Ereigniskarte spielen","Die letzte Schlacht","Nein"],"X:kb_F1_01"),
 (F2,A+["Rekrutierung/Armee","Armee","Ereigniskarte spielen","Die letzte Schlacht","Ja","Nein"],"E:KE_F1_01"),
 (F2,A+["Rekrutierung/Armee","Armee","Ereigniskarte spielen","Eine zu große Macht","Ja"],"KA_TYP"),
 (F2,A+["Ereignis","Ereigniskarte spielen","Rekrutierung","Elronds Weisheit","Nein"],"E:KE_F1_08"),
 (S2,A+["Charakter","Ereigniskarte spielen","Ork-Patrouille","Nein"],"X:kb_S2_05"),
 (F2,["Laufenden Kampf fortsetzen","Angreifer","Ausfall","Ja","Tapferkeit","Nein"],"X:kk_F_tapferkeit"),
 (F2,["Laufenden Kampf fortsetzen","Angreifer","Belagerungsschlacht","Ja","Tageslicht"],"KAB_KV"),
 (S2,["Laufenden Kampf fortsetzen","Verteidiger","Stadt oder Wehranlage, erste Kampfrunde","Ja","Keine","Wörter der Macht","Ja"],"KVS_W"),
]
# Jede Karte jedes Kontexts: Pfad über die Kartenliste; Bedingung Nein -> kb_, Ja -> Ende KE_
import cards
for cx in [F2,F3,F4G,catalog.Ctx("F",4,"Rohan"),S2,S3H,S4S,S4H,catalog.Ctx("S",3,"Saruman")]:
    for x in catalog.cards_for(cx):
        base=A+(["Rekrutierung/Armee","Armee"] if cx.F and x["typ"]=="Armee" else [x["typ"]])+["Ereigniskarte spielen",x["title"]]+(["Nein"] if cx.F and cx.players==3 else [])
        i=catalog.cid(x)
        if cx.F and cx.players==3: T.append((cx,A+(["Rekrutierung/Armee","Armee"] if x["typ"]=="Armee" else [x["typ"]])+["Ereigniskarte spielen",x["title"],"Ja"],"X:drei_folgeaktion"))
        if x["cond"]:
            T.append((cx,base+["Nein"],"X:kb_"+i)); T.append((cx,base+["Ja","Nein"],"E:KE_"+i))
        else: T.append((cx,base+["Nein"],"E:KE_"+i))
    for n,e in cards.KAMPF[cx.side].items():
        sl=cards.slug(n)
        for base,nxt in ((["Laufenden Kampf fortsetzen","Angreifer","Feldschlacht ohne Stadt, Wehranlage oder Festung","Ja",n],"KAN_KV"),
                         (["Laufenden Kampf fortsetzen","Verteidiger","Feldschlacht ohne Stadt, Wehranlage oder Festung","Ja","Keine",n],"KVN_W")):
            if e["cond"]: T.append((cx,base+["Nein"],f"X:kk_{cx.side}_{sl}")); T.append((cx,base+["Ja"],nxt))
            else: T.append((cx,base,nxt))
# Spielersymbol: fremde Karten stehen nicht in der Liste
_N,_=catalog.build(F4G)
assert "Tom Bombadils Macht" not in [x["l"] for x in _N["K_LIST_Armee"]["opts"]] and "Die letzte Schlacht" in [x["l"] for x in _N["K_LIST_Armee"]["opts"]]
_N,_=catalog.build(S4S)
assert "Olog-hai" not in [x["l"] for x in _N["K_LIST_Armee"]["opts"]] and "Corsaren von Umbar" in [x["l"] for x in _N["K_LIST_Armee"]["opts"]]
bad=0
for c,l,exp in T:
    try:
        r=walk(c,l)
        got=r[0]
    except AssertionError as e:
        print("FEHLER",e); bad+=1; continue
    if exp is not None and got!=exp: print("ABWEICHUNG",c.key,l[-3:],"erwartet",exp,"erhalten",got); bad+=1
    if exp is None: print("INFO",c.key,got)
print("Szenarien",len(T),"Abweichungen",bad)
