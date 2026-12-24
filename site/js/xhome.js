// Explore home (S559; S558 D6 b): the section's contents as a ledger. Each of the nine pages is a row: its name, its count and a
// small true picture of what the page holds — the three lists in time (lineages, personal unions, events) drawn on one time axis,
// the six classifications as their largest groups. The polity of the day stands beside the ledger (under it on a narrow screen).
import { S, t, L, route, core, load, esc, fr, fy, term, timeScale, scoreColor, scoreBlock, gchip, nameHtml, DIMS, CONTINENTS,
         contId, fmtNum, endOf } from './app.js';

const TICKS = [-3000, -1000, 0, 500, 1000, 1500, 1800, 2000];
const f1 = v => v.toFixed(1);

// ---------- the polity of the day: local date; from a fixed pool, stepping through it by a large prime ----------
const today = () => { const d = new Date(); return Math.floor(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 864e5); };
const pool = index => index.filter(p => p.tier === 'A' && (p.duration ?? 0) >= 50).sort((a, b) => a.id < b.id ? -1 : 1);
const pick = (P, n) => P[((n * 7919) % P.length + P.length) % P.length];
function pod(p) {
  const span = Math.max(1, endOf(p.end) - p.start), g = p.grades || {};
  const band = (p.phases?.length ? p.phases : [[p.start, p.end, p.overall]]).map(([s, e, sc]) =>
    `<rect x="${((s - p.start) / span * 100).toFixed(2)}%" y="0" width="${Math.max(.6, (endOf(e) - s) / span * 100).toFixed(2)}%" height="100%" fill="${scoreColor(sc)}"></rect>`).join('');
  return `<div class="xh-pk"><h2 id="xh-pod-h">${t('xh.pod')}</h2><button type="button" class="xh-next">${t('xh.another')}</button></div>
    <a class="xh-pn" href="#/polity/${p.id}">${p.flag ? `<img class="xh-flag" src="${esc(p.flag)}" alt="" onerror="this.remove()">` : ''}<span class="xh-nm">${nameHtml(p)}</span></a>
    <p class="pp-when"><b class="num">${fr(p.start, p.end)}</b><span>${t('p.years', fmtNum(p.duration, 0))}</span></p>
    <dl class="pp-facts"><div><dt>${t('p.region')}</dt><dd><span class="rg c-${contId(p.region)}"><i></i>${esc(term('regions', p.region))}</span></dd></div></dl>
    ${p.overall ? `<div class="xh-rt"><div class="ov"><span>${t('ov.overall')}</span>${scoreBlock(p.overall)}</div>
      <div class="xh-tiles">${DIMS.map(d => `<div>${gchip(g[d])}<span>${t('dim.' + d)}</span></div>`).join('')}</div></div>` : ''}
    <div class="xh-band"><svg width="100%" height="10" aria-hidden="true" focusable="false">${band}</svg>
      <div class="num"><span>${fy(p.start)}</span><span>${fy(p.end)}</span></div></div>`;
}

// ---------- the pictures of the three lists in time (0–1000 across; stretched to the track, so no text inside) ----------
const strip = (h, body, cls = '') => `<svg class="xh-strip ${cls}" viewBox="0 0 1000 ${h}" preserveAspectRatio="none" height="${h}" aria-hidden="true" focusable="false">${body}</svg>`;
// lanes: each span in the first lane that is free at its start (spans sorted by start)
function lanes(spans) {
  const ends = []; return [spans.map(([a, b]) => { let r = ends.findIndex(e => e < a); if (r < 0) r = ends.push(0) - 1; ends[r] = b; return r; }), ends.length];
}
function picLineages(Ls, x) {                                      // every lineage a line of its polities, each in its Overall colour
  const rows = Object.values(Ls).map(l => l.members.map(id => S.byId[id]).filter(Boolean)).filter(ms => ms.length)
    .map(ms => ({ ms, a: Math.min(...ms.map(p => p.start)), b: Math.max(...ms.map(p => endOf(p.end))) })).sort((p, q) => p.a - q.a);
  const [lane, n] = lanes(rows.map(r => [r.a, r.b])), PITCH = 3;
  return strip(n * PITCH, rows.map((r, i) => r.ms.map(p => { const a = x(p.start), b = Math.max(a + 1.2, x(endOf(p.end)));
    return `<rect x="${f1(a)}" y="${lane[i] * PITCH}" width="${f1(b - a)}" height="${PITCH - 1}" fill="${scoreColor(p.overall)}"></rect>`; }).join('')).join(''));
}
function picUnions(U, x) {                                         // every union a bar, in the colour of the unions' list
  const rows = Object.values(U).map(u => [u.start, endOf(u.end)]).sort((p, q) => p[0] - q[0]);
  const [lane, n] = lanes(rows), PITCH = 4;
  return strip(n * PITCH, rows.map(([s, e], i) => { const a = x(s), b = Math.max(a + 1.6, x(e));
    return `<rect x="${f1(a)}" y="${lane[i] * PITCH}" width="${f1(b - a)}" height="${PITCH - 1}"></rect>`; }).join(''), 'u');
}
function picEvents(ev, x) {                                        // events in each 25 years; the height is the square root of their density on the axis
  const d = ev.map(([b, n]) => { const a = x(b), w = Math.max(.8, x(b + 25) - a); return [a, w, Math.sqrt(n / w)]; }), mx = Math.max(...d.map(r => r[2])), Hh = 52;
  return strip(Hh, d.map(([a, w, v]) => { const h = Math.max(1, v / mx * Hh); return `<rect x="${f1(a)}" y="${f1(Hh - h)}" width="${f1(Math.max(.6, w - .4))}" height="${f1(h)}"></rect>`; }).join(''), 'e');
}

// ---------- the classifications: the largest groups, each with its count and a bar (its share of the largest) ----------
const groups = items => { const mx = Math.max(1, ...items.map(i => i.n));
  return `<span class="xh-gr${items[0]?.c ? ' ct' : ''}">${items.map(i => `<span class="xh-g${i.c ? ' c-' + i.c : ''}"><i style="--w:${(i.n / mx * 100).toFixed(1)}%"></i><b class="num">${fmtNum(i.n, 0)}</b><span>${i.c ? '<em></em>' : ''}${esc(i.name)}</span></span>`).join('')}</span>`; };

route(/^\/explore$/, async (m, main, live) => {
  const { meta, index } = await core();
  main.innerHTML = `<div class="page wide xp"><h1 class="h1">${t('nav.explore')}</h1><p class="loading">${t('loading')}</p></div>`;
  const [Ls, U, H] = await Promise.all([load('lineages'), load('unions'), load('home')]); if (!live()) return;
  const c = meta.counts, V = S.data.vocab || {}, x = timeScale(0, 1000), xp = timeScale(0, 100);
  const codes = new Set(index.flatMap(p => p.countries || []));
  const fam = (ax, voc) => (H.fam[ax] || []).slice(0, 5).map(([id, n]) => ({ name: term(voc, id), n }));
  const rows = [
    ['lineages', Object.keys(Ls).length, picLineages(Ls, x), 1],
    ['unions', c.unions, picUnions(U, x), 1],
    ['events', c.events, picEvents(H.ev, x), 1],
    ['countries', codes.size, groups(CONTINENTS.map(k => ({ name: k[S.lang] || k.en, c: k.id, n: [...codes].filter(cc => V.countries?.[cc]?.continent === k.id).length })))],
    ['languages', Object.keys(V.languages || {}).length, groups(fam('languages', 'languages'))],
    ['religions', Object.keys(V.religions || {}).length, groups(fam('religions', 'religions'))],
    ['peoples', Object.keys(V.ethnic_groups || {}).length, groups(fam('peoples', 'ethnic_groups'))],
    ['government', Object.keys(V.government_types || {}).length, groups(fam('government', 'government_types'))],
    ['excluded', c.exclusions, groups(H.exc.map(([g, n]) => ({ name: t('xc.' + g), n })))],
  ];
  const grid = TICKS.map(tk => `<i${tk === -1000 || tk === 500 ? ' class="s"' : ''} style="left:${xp(tk).toFixed(2)}%"><b>${fy(tk)}</b></i>`).join('');   // the years show under a picture on a phone only (fewer of them)
  const P = pool(index), day = today(); let shift = 0;
  main.innerHTML = `<div class="page wide xp xhome"><h1 class="h1">${t('nav.explore')}</h1>
    <div class="xh-2"><nav class="xh-led" aria-label="${esc(t('nav.explore'))}">
      <div class="xh-ax" aria-hidden="true"><span></span><span class="xh-track">${TICKS.map(tk => `<i style="left:${xp(tk).toFixed(2)}%"><b>${fy(tk)}</b></i>`).join('')}</span></div>
      ${rows.map(([k, n, pic, time]) => `<a class="xh-row${time ? ' xh-tm' : ''}" href="#/${k}"><span class="xh-hd"><b>${t('x.' + k)}</b><span class="num">${fmtNum(n, 0)}</span></span>
        ${time ? `<span class="xh-track">${grid}${pic}</span>` : pic}</a>`).join('')}</nav>
      <aside class="xh-pod" aria-labelledby="xh-pod-h">${pod(pick(P, day))}</aside></div></div>`;
  // "Another": the next polity of the pool; only the polity's block is redrawn
  const box = main.querySelector('.xh-pod');
  box.addEventListener('click', ev => { if (!ev.target.closest('.xh-next')) return; shift++; box.innerHTML = pod(pick(P, day + shift)); box.querySelector('.xh-next').focus(); });
}, 'explore');
