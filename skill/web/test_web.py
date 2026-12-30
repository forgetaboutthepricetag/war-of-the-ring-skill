"""Browser-Test für web/app.js (lokaler Server statt jsDelivr). Aufruf: python3 web/test_web.py [Zufallsklicks je Runde]"""
import http.server, random, socketserver, sys, threading, functools
from playwright.sync_api import sync_playwright

ROOT = "/home/claude/skill"
PAGE = ('<!doctype html><meta charset="utf-8"><body><div id="wotr" data-lang="%s"></div>'
        '<script>window.SENT=[];function sendPrompt(t){SENT.push(t)}</script>'
        '<script src="/web/app.js"></script></body>')

class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        if self.path.startswith("/test.html"):
            v = self.path.partition("?")[2]; b = (PAGE.replace(' data-lang="%s"', "") if v == "auto" else PAGE % (v or LANG)).encode(); self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b); return
        super().do_GET()

def serve():
    socketserver.TCPServer.allow_reuse_address = True
    s = socketserver.ThreadingTCPServer(("127.0.0.1", 0), functools.partial(H, directory=ROOT))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s

L = {"de": dict(rules="Regelfragen", help="Spielhilfe", other="Anderes Thema", setup="Spielaufbau", pl=" Spieler", done="Erledigt", fin="Spielaufbau abgeschlossen · ", turn="Zug durchspielen", ok="Möglich.", no="Nicht möglich", nav=("Zurück", "Neu starten", "Beenden", "Vorherige Antwort ändern"), conf=[("2 Spieler", None), ("3 Spieler", "Hexenkönig"), ("3 Spieler", "Saruman"), ("4 Spieler", "Gondor und Hexenkönig"), ("4 Spieler", "Rohan und Saruman")]),
     "en": dict(rules="Rules questions", help="Player aid", other="Other topic", setup="Game setup", pl=" players", done="Done", fin="Game setup complete · ", turn="Play through a turn", ok="Possible.", no="Not possible", nav=("Back", "Start over", "End", "Change previous answer"), conf=[("2 players", None), ("3 players", "Witch-king"), ("3 players", "Saruman"), ("4 players", "Gondor and Witch-king"), ("4 players", "Rohan and Saruman")]),
     "it": dict(rules="Domande sulle regole", help="Aiuto al gioco", other="Altro argomento", setup="Preparazione del Gioco", pl=" giocatori", done="Fatto", fin="Preparazione completata · ", turn="Giocare un turno", ok="Possibile.", no="Non possibile", nav=("Indietro", "Ricomincia", "Termina", "Modifica la risposta precedente"), conf=[("2 giocatori", None), ("3 giocatori", "Re Stregone"), ("3 giocatori", "Saruman"), ("4 giocatori", "Gondor e Re Stregone"), ("4 giocatori", "Rohan e Saruman")]),
     "es": dict(rules="Preguntas de reglas", help="Ayuda de juego", other="Otro tema", setup="Preparativos", pl=" jugadores", done="Hecho", fin="Preparativos completados · ", turn="Jugar un turno", ok="Posible.", no="No es posible", nav=("Atrás", "Empezar de nuevo", "Terminar", "Cambiar la respuesta anterior"), conf=[("2 jugadores", None), ("3 jugadores", "Rey Brujo"), ("3 jugadores", "Saruman"), ("4 jugadores", "Gondor y Rey Brujo"), ("4 jugadores", "Rohan y Saruman")]),
     "pt": dict(rules="Perguntas sobre regras", help="Auxílio ao Jogador", other="Outro tema", setup="Preparação do Jogo", pl=" jogadores", done="Feito", fin="Preparação concluída · ", turn="Jogar um turno", ok="Possível.", no="Não é possível", nav=("Voltar", "Recomeçar", "Encerrar", "Alterar a resposta anterior"), conf=[("2 jogadores", None), ("3 jogadores", "Rei dos Bruxos"), ("3 jogadores", "Saruman"), ("4 jogadores", "Gondor e Rei dos Bruxos"), ("4 jogadores", "Rohan e Saruman")]),
     "pl": dict(rules="Pytania o zasady", help="Pomoc w grze", other="Inny temat", setup="Przygotowanie gry", pl=" graczy", done="Gotowe", fin="Przygotowanie zakończone · ", turn="Rozegraj turę", ok="Możliwe.", no="Niemożliwe", nav=("Wstecz", "Od nowa", "Zakończ", "Zmień poprzednią odpowiedź"), conf=[("2 graczy", None), ("3 graczy", "Czarnoksiężnik z Angmaru"), ("3 graczy", "Saruman"), ("4 graczy", "Gondor i Czarnoksiężnik z Angmaru"), ("4 graczy", "Rohan i Saruman")])}
LANG = "de"
import re as _re
GERMAN = _re.compile(r"[äöüßÄÖÜ„]| der | und | nicht | ist | wird | eine | einen | oder |Spieler|Würfel|Spielbar|Seite ")
def main(n_rand):
    X = L[LANG]
    s = serve(); url = f"http://127.0.0.1:{s.server_address[1]}/test.html"
    errs = []; ok = 0
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = br.new_page()
        pg.on("pageerror", lambda e: errs.append("JS: " + str(e)))
        def load(): pg.goto(url); pg.wait_for_selector("#wotr button")
        def click(l): pg.get_by_role("button", name=l, exact=True).first.click(); pg.wait_for_timeout(30)
        def q(): return pg.inner_text("#wotr")
        def check(c, m):
            nonlocal ok
            if c: ok += 1
            else: errs.append(m)
        # 1 Regelfragen
        load(); click(X["rules"]); check(pg.evaluate("SENT") == [X["rules"]], "Regelfragen nicht gesendet")
        # 2 Spielhilfe, alle Themen
        load(); click(X["help"])
        labels = pg.evaluate("[...document.querySelectorAll('#wotr button:not(.nav)')].map(b=>b.textContent)")
        for l in labels:
            click(l); pg.wait_for_selector("#wotr .x, #wotr table, #wotr h3", timeout=3000)
            check("Daten konnten nicht" not in q() and "could not be loaded" not in q(), "Spielhilfe " + l)
            if LANG != "de" and GERMAN.search(q().replace("Nazgûl","")): errs.append("Deutsch in Spielhilfe " + l + ": " + GERMAN.search(q()).group(0))
            click(X["other"])
        check(len(labels) == 20, f"Spielhilfe-Themen {len(labels)}")
        # 3 Spielaufbau 2/3/4
        for n, steps in (("2", 72), ("3", 73), ("4", 73)):
            load(); click(X["setup"]); click(f"{n}{X['pl']}")
            for _ in range(steps):
                if LANG != "de" and GERMAN.search(q()): errs.append("Deutsch im Aufbau: " + q()[:120])
                click(X["done"])
            check(f"{X['fin']}{n}{X['pl']}" in q(), f"Aufbau {n}")
        # 4 Zug durchspielen: Zufallsklicks je Startkonfiguration
        random.seed(1)
        confs = X["conf"]
        stats = dict(ende=0, regel=0, symbol_bilder=0)
        for sp, st in confs:
            load(); click(X["turn"]); click(sp)
            if st: click(st)
            for i in range(n_rand):
                t = q()
                if "Daten konnten nicht" in t or "could not be loaded" in t: errs.append(f"{sp}/{st}: {t[:200]}"); load(); click(X["turn"]); click(sp); st and click(st); continue
                if "[object" in t or "undefined" in t: errs.append(f"Anzeigefehler: {t[:120]}")
                if X["ok"] in t: stats["ende"] += 1
                if LANG != "de" and GERMAN.search(t): errs.append("Deutsch: " + GERMAN.search(t).group(0) + " | " + t[:160].replace(chr(10)," / "))
                if X["no"] in t: stats["regel"] += 1
                imgs = pg.evaluate("[...document.querySelectorAll('#wotr img')].map(i=>i.complete&&i.naturalWidth>0)")
                if imgs:
                    stats["symbol_bilder"] += 1
                    if not all(imgs): errs.append(f"Bild nicht geladen: {t[:80]}")
                if pg.locator("#wotr-find").count():
                    stats["suche"] = stats.get("suche", 0) + 1
                    pg.fill("#wotr-find", random.choice("abcdefghiklmnoprstuvwz")); pg.wait_for_timeout(10)
                    if pg.locator("#wotr .hit").count(): pg.locator("#wotr .hit").first.click(); pg.wait_for_timeout(15); stats["treffer"] = stats.get("treffer", 0) + 1; continue
                bs = pg.evaluate("[...document.querySelectorAll('#wotr button')].map(b=>b.textContent)")
                pref = [b for b in bs if b not in X["nav"] and "Language: " not in b]
                pick = random.choice(pref or bs)
                pg.locator("#wotr button").nth(bs.index(pick)).click(); pg.wait_for_timeout(15)
            ok += 1
        # 4b Kartensuche: jeder Name in jeder Liste (exakt = erster Treffer; ein Buchstabe fehlt = gefunden)
        load()
        R = pg.evaluate('''async lang => { const W = window.__wotr, bad = []; let lists = 0, names = 0;
          for (const c of ['F2','F3','F4Gondor','F4Rohan','S2','S3Hexenkoenig','S3Saruman','S4Hexenkoenig','S4Saruman']) for (const k of ['katalog','karten','kampf']) {
            const d = await (await fetch(W.BASE + 'data/' + (lang === 'de' ? '' : lang + '/') + k + '_' + c + '.json')).json();
            for (const [id, n] of Object.entries(d.nodes)) {
              const s = W.SEARCH.test(id); if (!s) { if (n.o.length > 8) bad.push('lange Liste ohne Suche ' + c + ' ' + id); continue; }
              lists++; const a = n.o.map(o => o[0]).slice(id.startsWith('K_LIST_') ? 0 : 1, -1);
              a.forEach((x, i) => { names++; if (a[W.find(a, x)[0]] !== x) bad.push('exakt ' + id + ' ' + x);
                const m = Math.floor(x.length / 2); if (x.length > 5 && !W.find(a, x.slice(0, m) + x.slice(m + 1)).includes(i)) bad.push('Tippfehler ' + id + ' ' + x); });
            } } return { lists, names, bad }; }''', LANG)
        errs.extend(R["bad"]); check(R["lists"] > 0, "keine Suchlisten"); print("Kartensuche:", R["lists"], "Listen,", R["names"], "Namen")
        # 5 Sprachauswahl: Umschalten in jede Sprache, danach Daten der Zielsprache
        names = dict(de="Deutsch", en="English", it="Italiano", es="Español", pt="Português (Brasil)", pl="Polski")
        load()
        for c, n in names.items():
            pg.locator("#wotr button", has_text="Language: ").click(); pg.wait_for_timeout(30)
            check(pg.locator("#wotr button:not(.nav)").count() == 6, "Sprachliste unvollständig")
            click(n); pg.wait_for_selector("#wotr button:has-text('Language: ')")
            check(f"Language: {n}" in q() and L[c]["setup"] in q(), "Umschalten " + c)
            click(L[c]["setup"]); click("2" + L[c]["pl"]); check(L[c]["done"] in q(), "Aufbau nach Umschalten " + c)
            load() if c == LANG else (click(L[c]["nav"][0]), click(L[c]["nav"][0]))
        # 6 Startsprache: data-lang vor Browsersprache, unbekannt = Englisch
        for loc, v, want in (("pl-PL", "auto", "pl"), ("pt-BR", "auto", "pt"), ("fr-FR", "auto", "en"), ("de-DE", "it", "it"), ("de-DE", "fr", "en"), ("de-DE", "pt-BR", "pt")):
            cx = br.new_context(locale=loc); g = cx.new_page(); g.goto(url + "?" + v); g.wait_for_selector("#wotr button")
            check(f"Language: {names[want]}" in g.inner_text("#wotr"), f"Startsprache {loc}/{v}"); cx.close()
        br.close()
    s.shutdown()
    print(f"Web-Test {LANG}:", ok, "ok |", stats, "| Fehler:", len(errs))
    for e in errs[:15]: print("  ", e)
    return not errs

if __name__ == "__main__":
    LANG = sys.argv[2] if len(sys.argv) > 2 else "de"
    if LANG == "pl": GERMAN = _re.compile(GERMAN.pattern.replace("„", ""))  # PL nutzt selbst „…”; Wortprüfung bleibt
    sys.exit(0 if main(int(sys.argv[1]) if len(sys.argv) > 1 else 150) else 1)
