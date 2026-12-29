"""Browser-Test für web/app.js (lokaler Server statt jsDelivr). Aufruf: python3 web/test_web.py [Zufallsklicks je Runde]"""
import http.server, random, socketserver, sys, threading, functools
from playwright.sync_api import sync_playwright

ROOT = "/home/claude/skill"
PAGE = ('<!doctype html><meta charset="utf-8"><body><div id="wotr"></div>'
        '<script>window.SENT=[];function sendPrompt(t){SENT.push(t)}</script>'
        '<script src="/web/app.js"></script></body>')

class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        if self.path == "/test.html":
            b = PAGE.encode(); self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b); return
        super().do_GET()

def serve():
    socketserver.TCPServer.allow_reuse_address = True
    s = socketserver.ThreadingTCPServer(("127.0.0.1", 0), functools.partial(H, directory=ROOT))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s

def main(n_rand):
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
        load(); click("Regelfragen"); check(pg.evaluate("SENT") == ["Regelfragen"], "Regelfragen nicht gesendet")
        # 2 Spielhilfe, alle Themen
        load(); click("Spielhilfe")
        labels = pg.evaluate("[...document.querySelectorAll('#wotr button:not(.nav)')].map(b=>b.textContent)")
        for l in labels:
            click(l); pg.wait_for_selector("#wotr .x, #wotr table, #wotr h3", timeout=3000)
            check("Daten konnten nicht" not in q(), "Spielhilfe " + l); click("Anderes Thema")
        check(len(labels) == 20, f"Spielhilfe-Themen {len(labels)}")
        # 3 Spielaufbau 2/3/4
        for n, steps in (("2", 72), ("3", 73), ("4", 73)):
            load(); click("Spielaufbau"); click(f"{n} Spieler")
            for _ in range(steps): click("Erledigt")
            check(f"Spielaufbau abgeschlossen · {n} Spieler" in q(), f"Aufbau {n}")
        # 4 Zug durchspielen: Zufallsklicks je Startkonfiguration
        random.seed(1)
        confs = [("2 Spieler", None), ("3 Spieler", "Hexenkönig"), ("3 Spieler", "Saruman"), ("4 Spieler", "Gondor und Hexenkönig"), ("4 Spieler", "Rohan und Saruman")]
        stats = dict(ende=0, regel=0, symbol_bilder=0)
        for sp, st in confs:
            load(); click("Zug durchspielen"); click(sp)
            if st: click(st)
            for i in range(n_rand):
                t = q()
                if "Daten konnten nicht" in t: errs.append(f"{sp}/{st}: {t[:200]}"); load(); click("Zug durchspielen"); click(sp); st and click(st); continue
                if "[object" in t or "undefined" in t: errs.append(f"Anzeigefehler: {t[:120]}")
                if "Möglich." in t: stats["ende"] += 1
                if "Nicht möglich" in t: stats["regel"] += 1
                imgs = pg.evaluate("[...document.querySelectorAll('#wotr img')].map(i=>i.complete&&i.naturalWidth>0)")
                if imgs:
                    stats["symbol_bilder"] += 1
                    if not all(imgs): errs.append(f"Bild nicht geladen: {t[:80]}")
                bs = pg.evaluate("[...document.querySelectorAll('#wotr button')].map(b=>b.textContent)")
                pref = [b for b in bs if b not in ("Zurück", "Neu starten", "Beenden", "Vorherige Antwort ändern")]
                pick = random.choice(pref or bs)
                pg.locator("#wotr button").nth(bs.index(pick)).click(); pg.wait_for_timeout(15)
            ok += 1
        br.close()
    s.shutdown()
    print("Web-Test:", ok, "ok |", stats, "| Fehler:", len(errs))
    for e in errs[:15]: print("  ", e)
    return not errs

if __name__ == "__main__":
    sys.exit(0 if main(int(sys.argv[1]) if len(sys.argv) > 1 else 150) else 1)
