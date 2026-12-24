// The search palette (redesign R2, S555; S553 D5 a, prototype 2 of S554): polities by every name, rulers, classification terms,
// a typed year, and names one or two letters away when nothing matches. The results stay until a choice, Esc or Close.
// Indexes: search.json (other names, terms) and search_rulers.json (every ruler row), both loaded when the palette first opens.
import { S, t, en, core, load, go, fr, fy, esc, nameHtml, avatar, PRESENT } from './app.js';

const $ = s => document.querySelector(s);
// lower case, no diacritics, no apostrophes or transliteration marks; hyphens, dashes and brackets count as spaces
export const norm = s => (s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[ʿʾʻʼ’'‘`·]/g, '')
  .replace(/đ/g, 'd').replace(/ı/g, 'i').replace(/ł/g, 'l').replace(/ø/g, 'o').replace(/æ/g, 'ae').replace(/ß/g, 'ss')
  .replace(/[-–—()（）,，]/g, ' ').replace(/\s+/g, ' ').trim();

// ---------- names of polities: the two labels at once, the other names when search.json has arrived ----------
let NAMES = null, namesWanted = null;
function labels(index) {
  if (!NAMES) { NAMES = new Map(); for (const p of index) NAMES.set(p.id, { n: [norm(p.en), norm(p.zh)], a: [] }); }
  return NAMES;
}
export function otherNames() {            // resolves when the other names are in; safe to call many times
  if (!namesWanted) namesWanted = Promise.all([core(), load('search')]).then(([{ index }, sj]) => {
    const N = labels(index);
    for (const id in sj.names) { const e = N.get(id); if (e) e.a = sj.names[id].map(a => [norm(a), a]); }
    return sj;
  }).catch(e => { namesWanted = null; throw e; });
  return namesWanted;
}
// does a polity match a typed name? (the Overview's "Find by name"; other names count once they are loaded)
export function nameMatcher(index, raw) {
  const q = norm(raw); if (!q) return () => true;
  const N = labels(index);
  return p => { const e = N.get(p.id); return e.n[0].includes(q) || e.n[1].includes(q) || e.a.some(a => a[0].includes(q)); };
}

// ---------- matching ----------
const CJK = /[\u3400-\u9fff]/;
function rank(q, s) {
  if (!s) return 9; if (s === q) return 0; if (s.startsWith(q)) return 1; if ((' ' + s).includes(' ' + q)) return 2;
  if (s.includes(q)) return CJK.test(q) ? 1 : 3;          // Chinese has no word breaks: 西汉 answers 汉 as well as 汉诺威 does
  const ts = q.split(' '); return ts.length > 1 && ts.every(w => s.includes(w)) ? 3.5 : 9;
}
function lev(a, b, max) {
  if (Math.abs(a.length - b.length) > max) return max + 1;
  let prev = Array.from({ length: b.length + 1 }, (_, i) => i);
  for (let i = 1; i <= a.length; i++) {
    const cur = [i]; let m = i;
    for (let j = 1; j <= b.length; j++) { cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); m = Math.min(m, cur[j]); }
    if (m > max) return max + 1; prev = cur;
  }
  return prev[b.length];
}
function parseYear(q) {
  let m = q.match(/^(?:公元)?前\s*(\d{1,4})\s*年?$/); if (m) return -m[1];
  m = q.match(/^(-?\d{1,4})\s*年?$/); if (m) return +m[1];
  m = q.match(/^(\d{1,4})\s*(bce|bc|ce|ad)\.?$/i); if (m) return /b/i.test(m[2]) ? -m[1] : +m[1];
  return null;
}

// ---------- the palette ----------
const P = { items: [], sel: 0, all: {}, index: null, terms: null, R: null, RN: null };
const store = { get(k) { try { return localStorage.getItem('hp-' + k); } catch (e) { return null; } }, set(k, v) { try { localStorage.setItem('hp-' + k, v); } catch (e) {} } };
let rulersWanted = false;
function loadIndexes() {
  otherNames().then(sj => { P.terms = sj.terms.map(x => [norm(x[1]), norm(x[2]), x]); if (!$('#pal').hidden) search(); }).catch(() => {});
  if (rulersWanted) return; rulersWanted = true;
  load('search_rulers').then(r => {
    if (r.n !== P.index.length) return;                    // not the same build as index.json: leave the rulers out
    P.R = r; P.RN = r.rulers.map(x => [norm(x[0]), norm(x[1]), x[6] ? norm(x[6]) : '']);
    if (!$('#pal').hidden) search();
  }).catch(() => { rulersWanted = false; });
}
const aliveN = y => { let n = 0; for (const p of P.index) if (p.start <= y && (p.end ?? PRESENT()) >= y) n++; return n; };
function search(keep = 0) {
  const inp = $('#pal-q'), raw = inp.value.trim(), q = norm(raw), box = $('#pal-list'), zh = S.lang === 'zh';
  const N = labels(P.index), byId = S.byId;
  P.items = []; let html = '';
  const group = (title, rows) => { if (rows.length) html += `<div role="group" aria-label="${title}"><div class="h" aria-hidden="true">${title}</div>${rows.join('')}</div>`; };
  const item = (act, main, side, lead = '') => { const i = P.items.push(act) - 1; return `<div class="it${lead ? ' fl-row' : ''}" role="option" id="pi-${i}" data-i="${i}" aria-selected="false">${lead}<span class="n">${main}</span><span class="y">${side || ''}</span></div>`; };
  const polityRow = (p, also) => item({ hash: '#/polity/' + p.id, rec: p.id }, nameHtml(p) + (also ? `<small>${t('pal.also')} ${esc(also)}</small>` : ''), fr(p.start, p.end), avatar(p, p.flag, 'sm'));
  const more = (k, n) => { const i = P.items.push({ all: k }) - 1; return `<div class="it more" role="option" id="pi-${i}" data-i="${i}" aria-selected="false"><span class="n">${t('pal.all', n)}</span></div>`; };
  if (!q) {
    let rec = []; try { rec = JSON.parse(store.get('recent') || '[]').filter(id => byId[id]); } catch (e) {}
    group(t('pal.recent'), rec.map(id => polityRow(byId[id])));
  } else {
    const yr = parseYear(raw);
    if (yr !== null && yr >= -3500 && yr <= PRESENT() && yr !== 0) group(t('y.year'), [item({ hash: '#/year/' + yr }, fy(yr) + (zh ? '年' : ''), t('y.count', aliveN(yr)))]);
    const st = [];
    for (const p of P.index) {
      const e = N.get(p.id); let b = Math.min(rank(q, e.n[0]), rank(q, e.n[1])), also = null;
      if (b > 3.5) for (const [n, o] of e.a) { const r = rank(q, n) + .4; if (r < b) { b = r; also = o; } }
      if (b < 9) st.push([b, p, also]);
    }
    st.sort((a, b) => a[0] - b[0] || (b[1].overall ?? 0) - (a[1].overall ?? 0));
    const capS = P.all.s ? 60 : 7;
    group(t('pal.polities'), st.slice(0, capS).map(([, p, also]) => polityRow(p, also)).concat(st.length > capS ? [more('s', st.length)] : []));
    const ru = [];
    if (P.RN && q.length >= 2) {
      for (let i = 0; i < P.RN.length; i++) { const [a, b, c] = P.RN[i]; let r = Math.min(rank(q, a), rank(q, b)); if (r === 9 && c) r = rank(q, c) < 9 ? 4 : 9; if (r < 9) ru.push([r, i]); }
      const R = P.R.rulers; ru.sort((a, b) => a[0] - b[0] || (P.index[R[b[1]][2]].overall ?? 0) - (P.index[R[a[1]][2]].overall ?? 0) || (R[a[1]][3] ?? 0) - (R[b[1]][3] ?? 0));
    }
    const capR = P.all.r ? 60 : 5;
    group(t('p.rulers'), ru.slice(0, capR).map(([rk, i]) => {
      const r = P.R.rulers[i], p = P.index[r[2]], ti = P.R.titles[r[5]] || [], tt = zh ? (ti[1] || ti[0]) : ti[0], nm = zh ? (r[1] || r[0]) : r[0];
      return item({ hash: `#/polity/${p.id}/${r[3] ?? p.start}/rulers`, rec: p.id, ruler: r[0] },
        `${esc(nm)}${rk === 4 ? `<small>${t('pal.also')} ${esc(r[6].split(' / ').find(a => norm(a).includes(q)) || r[6])}</small>` : ''}<small>${esc(tt || '')}${tt ? (zh ? '，' : ', ') : ''}${esc(p[S.lang])}</small>`, r[3] === null ? '' : r[4] === null && p.end !== undefined ? fy(r[3]) + (zh ? '年' : '') : fr(r[3], r[4]));
    }).concat(ru.length > capR ? [more('r', ru.length)] : []));
    const te = [];
    if (P.terms && q.length >= 2) for (const [a, b, x] of P.terms) { const r = Math.min(rank(q, a), rank(q, b)); if (r < 9) te.push([r, x]); }
    te.sort((a, b) => a[0] - b[0] || b[1][4] - a[1][4]);
    const capT = P.all.t ? 60 : 4;
    group(t('pal.terms'), te.slice(0, capT).map(([, x]) => item({ hash: '#/term/' + x[0] }, `${esc(zh ? (x[2] || x[1]) : x[1])}<small>${esc(en('attribute', x[3]))}</small>`, t('y.count', x[4])))
      .concat(te.length > capT ? [more('t', te.length)] : []));
    if (!st.length && !ru.length && !te.length && yr === null && q.length >= 4) {       // a typing slip: names one or two letters away
      const max = q.length >= 8 ? 2 : 1, near = [];
      for (const p of P.index) { const n0 = N.get(p.id).n[0]; let b = 9; for (const w of n0.split(' ').concat(n0)) b = Math.min(b, lev(q, w, max)); if (b <= max) near.push([b, p]); }
      near.sort((a, b) => a[0] - b[0] || (b[1].overall ?? 0) - (a[1].overall ?? 0));
      group(t('pal.near'), near.slice(0, 6).map(([, p]) => polityRow(p)));
    }
    if (!P.items.length && (P.RN || q.length < 2)) html = `<div class="pal-none" role="option" aria-disabled="true" aria-selected="false">${t('pal.none')}</div>`;
  }
  box.innerHTML = html; box.setAttribute('role', html ? 'listbox' : 'presentation'); P.sel = Math.min(keep, Math.max(0, P.items.length - 1)); mark(!keep);
}
function mark(scroll = true) {
  document.querySelectorAll('#pal-list .it').forEach(n => n.setAttribute('aria-selected', String(+n.dataset.i === P.sel)));
  const n = document.getElementById('pi-' + P.sel); if (scroll) n?.scrollIntoView({ block: 'nearest' });
  $('#pal-q').setAttribute('aria-activedescendant', n ? n.id : '');
}
function act(i) {
  const a = P.items[i]; if (!a) return;
  if (a.all) { P.all[a.all] = true; return search(i); }        // "All 62": the group opens in place, the marker stays
  if (a.rec) { try { const r = JSON.parse(store.get('recent') || '[]').filter(x => x !== a.rec); r.unshift(a.rec); store.set('recent', JSON.stringify(r.slice(0, 6))); } catch (e) {} }
  S.findRuler = a.ruler || null;             // the Rulers tab puts the name in its "Find a ruler" box
  close(false); go(a.hash);
}
let lastFocus = null;
async function open() {
  const pal = $('#pal'); if (!pal.hidden) return;
  P.index = (await core()).index;
  lastFocus = document.activeElement; pal.hidden = false; document.documentElement.classList.add('pal-open');
  const inp = $('#pal-q'); inp.select(); P.all = {}; search(); inp.focus(); loadIndexes();
}
function close(refocus = true) {
  const pal = $('#pal'); if (pal.hidden) return;
  pal.hidden = true; document.documentElement.classList.remove('pal-open');
  if (refocus) lastFocus?.focus?.({ preventScroll: true });
}

$('#pal-q').addEventListener('input', () => { P.all = {}; search(); });
$('#pal-q').addEventListener('keydown', ev => {
  if (ev.key === 'ArrowDown') { P.sel = Math.min(P.items.length - 1, P.sel + 1); mark(); ev.preventDefault(); }
  else if (ev.key === 'ArrowUp') { P.sel = Math.max(0, P.sel - 1); mark(); ev.preventDefault(); }
  else if (ev.key === 'Enter') { act(P.sel); ev.preventDefault(); }
});
$('#pal').addEventListener('keydown', ev => {
  if (ev.key === 'Escape') { close(); ev.preventDefault(); }
  else if (ev.key === 'Tab') {                 // the focus stays inside the dialog: the field and Close
    const els = [$('#pal-q'), $('#pal .pal-in button')], i = els.indexOf(document.activeElement);
    els[(i + (ev.shiftKey ? els.length - 1 : 1)) % els.length].focus(); ev.preventDefault();
  }
});
$('#pal-list').addEventListener('mousedown', ev => ev.preventDefault());                 // a press on the list or its scrollbar keeps the field's focus
$('#pal-list').addEventListener('click', ev => {
  const it = ev.target.closest('.it'); if (it) act(+it.dataset.i);
});
$('#pal-list').addEventListener('pointermove', ev => { const it = ev.target.closest('.it'); if (it && ev.pointerType === 'mouse' && +it.dataset.i !== P.sel) { P.sel = +it.dataset.i; mark(false); } });
$('#find').addEventListener('click', open);
document.addEventListener('click', ev => { if (ev.target.closest('[data-pal-close]')) close(); });
document.addEventListener('hp-route', () => close(false));
addEventListener('keydown', ev => {
  const typing = /INPUT|TEXTAREA|SELECT/.test(document.activeElement?.tagName || '');
  if ((ev.key === '/' && !typing && !ev.ctrlKey && !ev.metaKey) || ((ev.ctrlKey || ev.metaKey) && ev.key.toLowerCase() === 'k')) { ev.preventDefault(); open(); }
});
