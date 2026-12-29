#!/bin/sh
# Gesamtprüfung nach jeder Änderung
cd /home/claude/skill || exit 1
python3 validate.py | sed -n '/ISSUES/,$p'
python3 scenarios.py | tail -1
python3 -c "import aufbau,runde;b=aufbau.check();r=runde.check();print('Aufbau ok' if not b else b, '| Runde ok' if not r else r)"
python3 export.py && python3 excerpts.py && python3 gen_hilfe.py
python3 -c "import aufbau
for n in (2,3,4): open(f'widgets/aufbau_{n}.html','w').write(aufbau.widget(n))"
cd widgets && python3 gen_start.py >/dev/null && \
node test_stepper.js start.html "Zug durchspielen" "4 Spieler" "Rohan und Saruman" | tail -1 && \
node test_stepper.js start.html "Zug durchspielen" "2 Spieler" | tail -1 && \
node test_stepper.js start.html Spielaufbau "3 Spieler" | tail -1 && \
node test_stepper.js start.html Spielhilfe "Ereigniskarten Schatten" | tail -1 && \
node test_stepper.js start.html Regelfragen | tail -1 && \
node test_stepper.js menu_S.html "Aktionswürfel einsetzen" Auge | tail -1 && \
node test_stepper.js menu_F.html "Aktionswürfel einsetzen" Charakter | tail -1
cd /home/claude/skill && python3 gen_web.py && python3 gen_i18n.py en && python3 gen_i18n.py it && python3 gen_i18n.py es && python3 gen_i18n.py pt && python3 gen_i18n.py pl && python3 web/test_web.py 100 de 2>&1 | grep -E '^Web-Test|^   ' && python3 web/test_web.py 100 en 2>&1 | grep -E '^Web-Test|^   ' && python3 web/test_web.py 100 it 2>&1 | grep -E '^Web-Test|^   ' && python3 web/test_web.py 100 es 2>&1 | grep -E '^Web-Test|^   ' && python3 web/test_web.py 100 pt 2>&1 | grep -E '^Web-Test|^   ' && python3 web/test_web.py 100 pl 2>&1 | grep -E '^Web-Test|^   '
