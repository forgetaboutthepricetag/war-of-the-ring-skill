(() => {
const SCRIPT = document.currentScript || [...document.querySelectorAll('script[src]')].find(x => /\/web\/app\.js/.test(x.src));
const BASE = SCRIPT.src.replace(/app\.js(\?.*)?$/, '');
const ROOT = document.getElementById('wotr') || SCRIPT.parentElement;
const LANGS = [['de', 'Deutsch', 'Sprache / Language'], ['en', 'English', 'Language'], ['it', 'Italiano', 'Lingua / Language'], ['es', 'Español', 'Idioma / Language'], ['pt', 'Português (Brasil)', 'Idioma / Language'], ['pl', 'Polski', 'Język / Language']];
const UI = {
  de: { find: 'Namen eintippen', none: 'Kein Treffer. Schreibweise prüfen.', more: 'Weitere Treffer: Namen genauer eintippen.', back: 'Zurück', restart: 'Neu starten', ok: 'Möglich.', no: '⛔ Nicht möglich.', next: 'Weiter', prev: 'Vorherige Antwort ändern', other: 'Andere Aktion desselben Würfels', end: 'Beenden', topic: 'Anderes Thema', loading: 'Lädt …', fail: 'Daten konnten nicht geladen werden.', done: 'Erledigt', setupDone: 'Spielaufbau abgeschlossen · ', players: ' Spieler', setup: 'Spielaufbau · ', step: ' Spieler · Schritt ', of: ' von ', rules: 'Regelfragen', tr: '' },
  en: { find: 'Type the name', none: 'No match. Check the spelling.', more: 'More matches: type more of the name.', back: 'Back', restart: 'Start over', ok: 'Possible.', no: '⛔ Not possible.', next: 'Continue', prev: 'Change previous answer', other: 'Other action with the same die', end: 'End', topic: 'Other topic', loading: 'Loading …', fail: 'Data could not be loaded.', done: 'Done', setupDone: 'Game setup complete · ', players: ' players', setup: 'Game setup · ', step: ' players · Step ', of: ' of ', rules: 'Rules questions', tr: 'Card text translated from the German edition, not the official English wording.' },
  it: { find: 'Digita il nome', none: 'Nessun risultato. Controlla l’ortografia.', more: 'Altri risultati: digita più lettere del nome.', back: 'Indietro', restart: 'Ricomincia', ok: 'Possibile.', no: '⛔ Non possibile.', next: 'Avanti', prev: 'Modifica la risposta precedente', other: 'Altra azione con lo stesso dado', end: 'Termina', topic: 'Altro argomento', loading: 'Caricamento …', fail: 'Impossibile caricare i dati.', done: 'Fatto', setupDone: 'Preparazione completata · ', players: ' giocatori', setup: 'Preparazione del Gioco · ', step: ' giocatori · Passo ', of: ' di ', rules: 'Domande sulle regole', tr: 'Testo della carta tradotto dall’edizione tedesca, non è il testo ufficiale italiano.' },
  es: { find: 'Escribe el nombre', none: 'Sin resultados. Revisa la ortografía.', more: 'Más resultados: escribe más letras del nombre.', back: 'Atrás', restart: 'Empezar de nuevo', ok: 'Posible.', no: '⛔ No es posible.', next: 'Continuar', prev: 'Cambiar la respuesta anterior', other: 'Otra acción con el mismo dado', end: 'Terminar', topic: 'Otro tema', loading: 'Cargando …', fail: 'No se pudieron cargar los datos.', done: 'Hecho', setupDone: 'Preparativos completados · ', players: ' jugadores', setup: 'Preparativos · ', step: ' jugadores · Paso ', of: ' de ', rules: 'Preguntas de reglas', tr: 'Texto de la carta traducido de la edición alemana, no es el texto oficial en español.' },
  pt: { find: 'Digite o nome', none: 'Nenhum resultado. Verifique a grafia.', more: 'Mais resultados: digite mais letras do nome.', back: 'Voltar', restart: 'Recomeçar', ok: 'Possível.', no: '⛔ Não é possível.', next: 'Continuar', prev: 'Alterar a resposta anterior', other: 'Outra ação com o mesmo dado', end: 'Encerrar', topic: 'Outro tema', loading: 'Carregando …', fail: 'Não foi possível carregar os dados.', done: 'Feito', setupDone: 'Preparação concluída · ', players: ' jogadores', setup: 'Preparação do Jogo · ', step: ' jogadores · Passo ', of: ' de ', rules: 'Perguntas sobre regras', tr: 'Texto da carta traduzido da edição alemã, não é o texto oficial em português.' },
  pl: { find: 'Wpisz nazwę', none: 'Brak wyników. Sprawdź pisownię.', more: 'Więcej wyników: wpisz więcej liter nazwy.', back: 'Wstecz', restart: 'Od nowa', ok: 'Możliwe.', no: '⛔ Niemożliwe.', next: 'Dalej', prev: 'Zmień poprzednią odpowiedź', other: 'Inna akcja tą samą kością', end: 'Zakończ', topic: 'Inny temat', loading: 'Ładowanie …', fail: 'Nie udało się załadować danych.', done: 'Gotowe', setupDone: 'Przygotowanie zakończone · ', players: ' graczy', setup: 'Przygotowanie gry · ', step: ' graczy · KROK ', of: ' z ', rules: 'Pytania o zasady', tr: 'Tekst karty przetłumaczony z wydania niemieckiego, nie jest to oficjalny tekst polski.' }
};
// Reihenfolge: data-lang (Eingabesprache), sonst Browsersprache; nicht unterstützt = Englisch
const pickLang = v => { const c = String(v || '').toLowerCase().split(/[-_]/)[0]; return UI[c] ? c : 'en'; };
let LANG = pickLang((ROOT.dataset && ROOT.dataset.lang) || SCRIPT.dataset.lang || navigator.language);
let U = UI[LANG];
const COL = { F: '#185FA5', S: '#A32D2D', N: '#888780' };
const SYMNODES = new Set(['SYMBOL', 'WD_0', 'SYM:Rekrutierung/Armee']);
let C = {};
const dataPath = () => BASE + 'data/' + (LANG === 'de' ? '' : LANG + '/');
const get = (p, t) => C[p] || (C[p] = fetch(dataPath() + p).then(r => { if (!r.ok) throw new Error(p + ' ' + r.status); return t ? r.text() : r.json(); }));
const css = document.createElement('style');
css.textContent = '#wotr{padding-top:40px;font-size:15px;color:var(--text-primary)}#wotr .q{font-size:16px;font-weight:500;margin:0 0 14px}#wotr .who{font-size:12px;color:var(--text-secondary);margin:0 0 4px}#wotr .note{font-size:13px;color:var(--text-secondary);margin:0 0 12px}#wotr button{display:flex;align-items:center;gap:14px;width:100%;min-height:56px;text-align:left;margin:0 0 14px;padding:10px 16px;font-size:15px;border-radius:8px;background:var(--surface-2);color:var(--text-primary);border-width:2px;border-style:solid}#wotr button.nav{min-height:44px;border-width:1px;border-color:var(--border-strong)}#wotr label{display:block;margin:0 0 6px}#wotr input{width:100%;box-sizing:border-box;height:48px;font-size:16px;margin:0 0 12px}#wotr .sym{background:#fff;padding:2px 4px;border-radius:4px;display:flex}#wotr .sym img{height:32px}#wotr .res{font-size:17px;font-weight:500;margin:0 0 10px}#wotr .ax>div,#wotr .card{font-size:14px;line-height:1.6;padding:14px 16px;border:1px solid var(--border);border-radius:8px;background:var(--surface-2);margin:0 0 10px}#wotr .ax h4,#wotr .card h4{margin:0 0 8px;font-size:12px;font-weight:500;color:var(--text-secondary)}#wotr .x{font-size:14px;line-height:1.6;padding:14px 16px;border:1px solid var(--border);border-radius:8px;background:var(--surface-2);margin:0 0 18px}#wotr .x h3{margin:0 0 10px;font-size:16px;font-weight:500}#wotr .x h4{margin:14px 0 6px;font-size:12px;font-weight:500;color:var(--text-secondary)}#wotr .x ul{margin:0 0 8px;padding-left:20px}#wotr .x table{border-collapse:collapse;width:100%;font-size:13px}#wotr .x td,#wotr .x th{border-bottom:1px solid var(--border);padding:4px 6px;text-align:left;vertical-align:top}#wotr .x .q{font-size:12px;color:var(--text-secondary);margin-top:10px}#wotr .x small{color:var(--text-secondary)}#wotr .x th{font-weight:500;color:var(--text-secondary)}#wotr .fq{margin:8px 0 0;padding:0 0 0 10px;border-left:3px solid var(--border-strong);font-style:italic}#wotr .fq mark{background:#ffe600;color:#000}#wotr .bar{height:6px;background:var(--border);border-radius:3px;margin:0 0 14px}#wotr .bar>i{display:block;height:6px;background:#888780;border-radius:3px}';
document.head.appendChild(css);
let M = null;
const H = [];
function el(t, c, txt) { const e = document.createElement(t); if (c) e.className = c; if (txt != null) e.textContent = txt; return e; }
function screen(fn) { H.push(fn); fn(); }
function back() { if (H.length > 1) { H.pop(); H[H.length - 1](); } }
function restart() { if (!M) return load(LANG); H.length = 0; screen(startScreen); }
function render(parts) {
  ROOT.replaceChildren();
  if (parts.who) ROOT.append(el('p', 'who', parts.who));
  if (parts.res) ROOT.append(el('p', 'res', parts.res));
  if (parts.q) ROOT.append(el('p', 'q', parts.q));
  if (parts.note) ROOT.append(el('p', 'note', parts.note));
  for (const n of parts.nodes || []) ROOT.append(n);
  for (const o of parts.opts || []) {
    const b = el('button', o.nav ? 'nav' : '');
    if (!o.nav) b.style.borderColor = parts.col || COL.N;
    if (o.img) { const s = el('span', 'sym'), i = el('img'); i.src = BASE + 'img/' + o.img; i.alt = ''; s.append(i); b.append(s); }
    b.append(o.l); b.onclick = o.fn; ROOT.append(b);
  }
  if (H.length > 1 && !parts.noback) { const b = el('button', 'nav', U.back); b.onclick = back; ROOT.append(b); }
}
function fail(e) { ROOT.replaceChildren(el('p', 'q', U.fail), el('p', 'note', String(e && e.message || e))); const b = el('button', 'nav', U.restart); b.onclick = restart; ROOT.append(b); }
function html(h, cls) { const d = el('div', cls); d.innerHTML = h; return d; }

function startScreen() {
  render({ q: M.modus.q, opts: M.modus.o.map(l => ({ l, fn: () => {
    if (l === M.modus.o[0]) return sendPrompt(U.rules);
    if (l === M.modus.o[1]) return screen(hilfeList);
    screen(() => spielerScreen(l));
  } })).concat({ l: LANGS.find(x => x[0] === LANG)[2] + ': ' + LANGS.find(x => x[0] === LANG)[1], nav: 1, fn: () => screen(langScreen) }) });
}
function langScreen() { render({ q: LANGS.find(x => x[0] === LANG)[2], opts: LANGS.map(([c, n]) => ({ l: n, fn: () => load(c) })) }); }
function load(c) {
  LANG = c; U = UI[c]; C = {}; H.length = 0;
  ROOT.replaceChildren(el('p', 'note', U.loading));
  get('manifest.json').then(m => { M = m; screen(startScreen); }).catch(fail);
}
function spielerScreen(mode) {
  render({ q: M.spieler.q, opts: M.spieler.o.map(l => ({ l, fn: () => {
    const n = l.split(' ')[0];
    if (mode === M.modus.o[3]) return aufbauStart(n);
    if (n === '2') return rundeStart(M.runde2);
    screen(() => render({ q: M.startq, opts: M.start[n].map(([sl, key]) => ({ l: sl, fn: () => rundeStart(key) })) }));
  } })) });
}
function hilfeList() { render({ q: M.hinweis_spielhilfe, opts: M.hilfe.map(([l, k]) => ({ l, fn: () => screen(() => hilfePage(l, k)) })) }); }
function hilfePage(l, k) {
  get('spielhilfe/' + k + '.html', 1).then(h => render({ nodes: [html(h)], opts: [{ l: U.topic, nav: 1, fn: back }, { l: U.restart, nav: 1, fn: restart }], noback: 1 })).catch(fail);
}
function aufbauStart(n) {
  const S = M.aufbau[n]; let i = 0;
  const step = () => {
    const bar = el('div', 'bar'), fill = el('i'); fill.style.width = Math.round(100 * i / S.length) + '%'; bar.append(fill);
    if (i >= S.length) return render({ res: U.setupDone + n + U.players, nodes: [bar], opts: [{ l: U.restart, nav: 1, fn: restart }], noback: 1 });
    const opts = [{ l: U.done, fn: () => { i++; step(); } }];
    if (i > 0) opts.push({ l: U.back, nav: 1, fn: () => { i--; step(); } });
    else opts.push({ l: U.back, nav: 1, fn: back });
    render({ who: U.setup + n + U.step + (i + 1) + U.of + S.length, nodes: [bar], q: S[i].t, note: S[i].q, opts, noback: 1 });
  };
  screen(step);
}

// Kartenlisten: Freitext statt Liste. Vergleich ohne Akzente/Satzzeichen, Umlaute auch als ae/oe/ue; ohne direkten Treffer mit Tippfehlern
const SEARCH = /^(K_LIST_|K[AV][A-Z]_K[AV]$)/;
const norm = t => t.toLowerCase().replace(/ß/g, 'ss').replace(/ł/g, 'l').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/([aou])e/g, '$1').replace(/[^a-z0-9]+/g, ' ').trim();
function dist(a, b) { // kleinster Abstand von a zu einem Anfang von b
  let p = Array.from({ length: b.length + 1 }, (_, i) => i);
  for (let i = 1; i <= a.length; i++) { const c = [i]; for (let j = 1; j <= b.length; j++) c[j] = Math.min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); p = c; }
  return Math.min(...p);
}
function find(names, text) {
  const t = norm(text); if (!t) return [];
  const hit = [];
  names.forEach((n, i) => { const x = norm(n), k = x === t ? 0 : x.startsWith(t) ? 1 : (' ' + x).includes(' ' + t) ? 2 : t.length > 2 && x.replace(/ /g, '').includes(t.replace(/ /g, '')) ? 3 : -1; if (k >= 0) hit.push([k, i]); });
  if (!hit.length && t.length > 3) {
    const max = t.length > 7 ? 2 : 1;
    names.forEach((n, i) => { const w = norm(n).split(' '); const d = Math.min(...w.map((_, j) => dist(t, w.slice(j).join(' ')))); if (d <= max) hit.push([d, i]); });
  }
  return hit.sort((a, b) => a[0] - b[0] || a[1] - b[1]).map(h => h[1]);
}
function searchBox(opts, col) {
  const box = el('div'), lab = el('label', 'note', U.find), inp = el('input'), msg = el('p', 'note'), res = el('div');
  inp.id = 'wotr-find'; inp.type = 'text'; inp.autocomplete = 'off'; inp.spellcheck = false; lab.htmlFor = inp.id; msg.setAttribute('aria-live', 'polite');
  let hits = [];
  inp.oninput = () => {
    hits = find(opts.map(o => o.l), inp.value).map(i => opts[i]);
    msg.textContent = hits.length > 6 ? U.more : !hits.length && norm(inp.value) ? U.none : '';
    res.replaceChildren(...hits.slice(0, 6).map(o => { const b = el('button', 'hit', o.l); b.style.borderColor = col; b.onclick = o.fn; return b; }));
  };
  inp.onkeydown = e => { if (e.key === 'Enter' && hits.length && (hits.length === 1 || norm(hits[0].l) === norm(inp.value))) hits[0].fn(); };
  box.append(lab, inp, msg, res);
  return box;
}

function ctxData(ctx) {
  return Promise.all([get('katalog_' + ctx + '.json'), get('karten_' + ctx + '.json'), get('kampf_' + ctx + '.json')]).then(([k, a, b]) => {
    if (!k._m) { Object.assign(k.nodes, a.nodes, b.nodes); Object.assign(k.ends, a.ends); k._m = 1; }
    return k;
  });
}
function side(ctx) { return ctx[0] === 'F' ? COL.F : COL.S; }
function go(ctx, target, fr) {
  if (target.startsWith('X:')) return screen(() => ruleScreen(ctx, target.slice(2), fr));
  if (target.startsWith('E:')) return screen(() => endScreen(ctx, target.slice(2), fr));
  screen(() => nodeScreen(ctx, target, fr));
}
function nodeScreen(ctx, id, fr) {
  ctxData(ctx).then(K => {
    const n = K.nodes[id]; if (!n) throw new Error('Knoten fehlt: ' + ctx + ' ' + id);
    const im = M.img[ctx[0]];
    const all = n.o.map(o => ({ l: o[0], img: SYMNODES.has(id) && im[o[0]], fn: () => {
      const f = Object.assign({}, fr || {}, { path: ((fr && fr.path) || []).concat([[ctx, id]]) });
      if (o[2]) f.notes = ((fr && fr.notes) || []).concat(o[2]);
      go(ctx, o[1], f);
    } }));
    if (!SEARCH.test(id)) return render({ who: fr && fr.wer, q: n.q, col: side(ctx), opts: all });
    // Kampfkarten: „Keine“ (erste) und immer „fehlt in der Liste“ (letzte) bleiben als Knopf sichtbar
    const fix = id.startsWith('K_LIST_') ? 0 : 1;
    render({ who: fr && fr.wer, q: n.q, col: side(ctx), nodes: [searchBox(all.slice(fix, -1), side(ctx))], opts: all.slice(0, fix).concat(all.slice(-1)) });
    document.getElementById('wotr-find').focus({ preventScroll: true });
  }).catch(fail);
}
function lastSym(fr) { const p = (fr && fr.path) || []; for (let i = p.length - 1; i >= 0; i--) if (p[i][1].startsWith('SYM:') && p[i][1] !== 'SYM:Rekrutierung/Armee') return p[i]; return null; }
function exitLauf(fr) { if (fr && fr.rkey) return () => rundeGo(fr.rkey, fr.from); return restart; }
function ruleScreen(ctx, rid, fr) {
  Promise.all([get('regeln.json'), get('auszug/' + rid + '.html', 1).catch(() => '')]).then(([R, ax]) => {
    const r = R[rid] || {}; const nodes = [];
    if (r.why) nodes.push(el('p', 'q', r.why));
    if (ax) nodes.push(html(ax, 'ax'));
    if (r.tr && U.tr) nodes.push(el('p', 'note', U.tr));
    const opts = [{ l: U.prev, nav: 1, fn: back }];
    const s = lastSym(fr); if (s) opts.push({ l: U.other, nav: 1, fn: () => screen(() => nodeScreen(s[0], s[1], fr)) });
    opts.push({ l: U.end, nav: 1, fn: exitLauf(fr) });
    render({ who: fr && fr.wer, res: U.no, nodes, opts, noback: 1 });
  }).catch(fail);
}
function endScreen(ctx, eid, fr) {
  Promise.all([ctxData(ctx), get('enden.json')]).then(([K, EX]) => {
    const hs = ((fr && fr.notes) || []).concat(K.ends[eid] || []); const nodes = [];
    for (const h of hs) {
      const c = el('div', 'card');
      if (h.src) c.append(el('h4', '', h.src));
      for (const line of String(h.t || '').split('\n')) c.append(el('div', '', line));
      if (h.q) { const b = el('blockquote', 'fq'), mk = el('mark', '', h.q); b.append(mk); c.append(b); }
      if (h.tr && U.tr) c.append(el('p', 'note', U.tr));
      nodes.push(c);
      if (h.p && h.a && EX[h.p + '|' + h.a]) nodes.push(html(EX[h.p + '|' + h.a], 'ax'));
    }
    const opts = fr && fr.rkey ? [{ l: U.next, fn: () => rundeGo(fr.rkey, fr.ret) }] : [{ l: U.restart, nav: 1, fn: restart }];
    opts.push({ l: U.back, nav: 1, fn: back });
    render({ who: fr && fr.wer, res: U.ok, nodes, opts, col: side(ctx), noback: 1 });
  }).catch(fail);
}
function rundeStart(key) { rundeGo(key, 'R1_0'); }
function rundeGo(key, id) { screen(() => rundeScreen(key, id)); }
function rundeScreen(key, id) {
  get(key + '.json').then(N => {
    const n = N[id]; if (!n) throw new Error('Rundenknoten fehlt: ' + key + ' ' + id);
    render({ q: n.q, opts: n.opts.map(o => ({ l: o.l, fn: () => {
      if (o.lauf) return go(o.lauf[0], o.lauf[1], { rkey: key, ret: o.ret, from: id, wer: o.wer });
      if (o.to === 'ENDE') return restart();
      if (o.to.startsWith('RUNDE:')) return rundeGo(o.to.slice(6), 'R1_0');
      rundeGo(key, o.to);
    } })) });
  }).catch(fail);
}
load(LANG);
window.__wotr = { BASE, H, find, SEARCH };
})();
