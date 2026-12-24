// Overview, the first page (redesign R2, S555; prototype 2 of S554): the stream of time — every polity a line, by continent,
// zoomable until each line carries its name — and the table of all polities. The filters of Version 2.4 apply to both.
import { S, t, en, gchip, DIMS, CONTINENTS, inRegions, regionPicker, wireRegionPicker, regionRank, contId, route, core, esc, fr, fy, term, timeScale, scoreColor,
         tip, sheet, TOUCH, polityCard, go, fmtNum, fmtArea, fmtPop, avatar, nameHtml, scoreBlock, PRESENT, reducedMotion, fitSel } from './app.js';
import { nameMatcher, otherNames } from './search.js';

const F = { q: '', regions: new Set(), era: '', gov: '', min: '' };       // shared filters
const V = { lvl: 0, u0: 0, mode: 'score', year: null };                    // the stream's view: zoom step, left edge, colour, year
const TB = { k: 'start', dir: 1, shown: 150 };                            // the table: sort and rows drawn
const ERAS = { anc: [-4000, 499], med: [500, 1499], emod: [1500, 1799], mod: [1800, 9999] };
const filtered = () => !!(F.q.trim() || F.regions.size || F.era || F.gov || F.min);

function matcher(index) {
  const byName = nameMatcher(index, F.q), era = F.era ? ERAS[F.era] : null, min = F.min ? +F.min : 0;
  return p => byName(p) && inRegions(F.regions, p) && (!era || ((p.end ?? PRESENT()) >= era[0] && p.start <= era[1]))
    && (!F.gov || (p.government_type || '').startsWith(F.gov)) && (!min || (p.overall ?? 0) >= min);
}

function bar(vocab, view) {
  const govs = Object.keys(vocab.government_types).filter(k => k.split('.').length === 2);
  const opt = (v, lab, cur) => `<option value="${v}"${v === cur ? ' selected' : ''}>${esc(lab)}</option>`;
  const sel = (id, lab, opts) => `<label class="sel"><span class="k">${lab}</span><select id="${id}">${opts}</select></label>`;
  return `<div class="page ov-bar">
    <nav class="vsw" aria-label="${t('ov.view')}"><a href="#/"${view === 'chart' ? ' aria-current="page"' : ''}>${t('ov.chart')}</a><a href="#/table"${view === 'table' ? ' aria-current="page"' : ''}>${t('ov.table')}</a></nav>
    <div class="ov-f" id="ov-filters">${regionPicker('f-reg', F.regions)}
      ${sel('f-era', t('f.era'), opt('', t('f.all'), F.era) + Object.keys(ERAS).map(k => opt(k, t('era.' + k), F.era)).join(''))}
      ${sel('f-gov', t('f.gov'), opt('', t('f.all'), F.gov) + govs.map(k => opt(k, term('government_types', k), F.gov)).join(''))}
      ${sel('f-min', t('f.min'), opt('', t('f.any'), F.min) + [80, 70, 60, 50, 40].map(n => opt(String(n), n + '+', F.min)).join(''))}
      <input class="uline" type="search" id="f-q" value="${esc(F.q)}" placeholder="${t('f.find.ph')}" aria-label="${t('f.find.ph')}">
      <span class="ov-n num" id="f-count"></span></div></div>`;
}
function wireBar(root, rerender, live) {
  const sels = [...root.querySelectorAll('.sel select')], fit = () => sels.forEach(el => fitSel(el));
  fit(); document.fonts?.ready.then(() => { if (live()) fit(); });
  const map = { 'f-q': 'q', 'f-era': 'era', 'f-gov': 'gov', 'f-min': 'min' };
  for (const [id, k] of Object.entries(map)) {
    const el = root.querySelector('#' + id);
    el.addEventListener(id === 'f-q' ? 'input' : 'change', () => { F[k] = el.value; TB.shown = 150; if (id !== 'f-q') fitSel(el); rerender(); });
  }
  // the other names (alternative, native, historiographic) count in "Find by name" once their file has arrived
  root.querySelector('#f-q').addEventListener('focus', () => otherNames().then(() => { if (live() && F.q.trim()) rerender(); }).catch(() => {}), { once: true });
  if (F.q.trim()) otherNames().then(() => { if (live()) rerender(); }).catch(() => {});
  wireRegionPicker(root, 'f-reg', F.regions, () => { TB.shown = 150; rerender(); });
}
const countText = (n, all) => n === all ? t('y.count', fmtNum(n, 0)) : t('y.count2', fmtNum(n, 0), fmtNum(all, 0));

// ---------- the stream of time ----------
const PITCH = [0, 3, 6, 11, 16], ZX = [1, 1.5, 2.4, 3.8, 6], TILE = 1000;
let drawnOnce = false;                                    // the lines draw themselves once per visit
function makeStream(el, ui, live) {
  const U = timeScale(0, 1), inv = u => U.invert(Math.max(0, Math.min(1, u)));
  const now = el.querySelector('.ov-now'), hl = el.querySelector('.ov-hl');
  const yrMin = -3500, yrMax = PRESENT(), endOf = p => p.end ?? yrMax;
  if (V.year === null) V.year = yrMax;
  let bands = [], total = 0, pols = [], W = 0, H = 0, pitch = 1, pad = 26, span = 1, hover = null, dpr = 1, tiles = [], C = {};
  const widths = new Map(), scoreCol = new Map();
  const off = k => (k % 2 ? -(k + 1) / 2 : k / 2);
  const x = y => pad + (U(y) - V.u0) * span, yearAt = px => inv(V.u0 + (px - pad) / span);
  const rowY = (b, k) => b.mid + off(k) * pitch, named = () => pitch >= 10;
  const clampU = () => { V.u0 = Math.max(0, Math.min(1 - 1 / ZX[V.lvl], V.u0)); };
  const colours = () => { const cs = getComputedStyle(document.documentElement), g = v => cs.getPropertyValue(v).trim(); C = { ink2: g('--ink-2'), rule: g('--rule') }; for (const c of CONTINENTS) C[c.id] = g('--c-' + c.id); scoreCol.clear(); };
  const sc = v => { let c = scoreCol.get(v); if (!c) scoreCol.set(v, c = scoreColor(v)); return c; };

  // rows: within a continent every polity takes the first free row; row k lies k/2 steps above or below the band's centre line
  function pack(list) {
    pols = list;
    bands = CONTINENTS.map(c => {
      const ps = pols.filter(p => contId(p.region) === c.id).sort((a, b) => a.start - b.start || endOf(b) - endOf(a));
      const ends = [], rows = [];
      for (const p of ps) { let k = ends.findIndex(e => e < p.start); if (k < 0) { k = ends.length; rows.push([]); } ends[k] = endOf(p); rows[k].push(p); }
      return { c, rows, n: rows.length };
    }).filter(b => b.n);
    total = bands.reduce((a, b) => a + b.n, 0);
  }
  const io = new IntersectionObserver(es => {
    if (!live()) return io.disconnect();
    for (const e of es) { const tl = tiles[+e.target.dataset.i]; if (!tl) continue; if (e.isIntersecting) { if (!tl.live) drawTile(tl); } else if (tl.live) { tl.cv.width = tl.cv.height = 0; tl.live = false; } }
  }, { rootMargin: '700px 0px' });
  function layout() {
    W = el.clientWidth; const phone = W < 620; pad = phone ? 10 : 26;
    const fitGap = phone ? 10 : 18, fit = Math.max(.62, Math.min(16, ((phone ? 330 : 470) - fitGap * Math.max(0, bands.length - 1)) / Math.max(1, total)));
    pitch = V.lvl ? Math.max(fit, PITCH[V.lvl]) : fit;
    const tall = pitch >= 3, gap = tall ? 30 : fitGap;         // from here on a band's name sits above the band, not on its centre line
    let y = tall ? 30 : 8;
    for (const b of bands) { b.h = Math.max(14, b.n * pitch + (tall ? pitch : 0)); b.y0 = y; b.mid = y + b.h / 2; y += b.h + gap; }
    H = Math.max(60, y - gap + 12); span = (W - 2 * pad) * ZX[V.lvl]; clampU();
    dpr = Math.min(2, window.devicePixelRatio || 1);
    el.style.height = H + 'px';
    // the drawing is cut into tiles, drawn at the screen's full resolution when they come near the window
    for (const tl of tiles) { io.unobserve(tl.cv); tl.cv.remove(); }
    tiles = [];
    for (let i = 0; i * TILE < H; i++) {
      const cv = document.createElement('canvas'); cv.className = 'ov-tile'; cv.dataset.i = i; cv.width = cv.height = 0;
      cv.style.top = i * TILE + 'px'; cv.style.height = Math.min(TILE, H - i * TILE) + 'px';
      el.insertBefore(cv, now); tiles.push({ i, cv, live: false });
    }
    // a band's name: on its centre line while the bands are thin; above the band once they are tall, and then it stays under the bar
    // at the top for as long as its band is in view
    el.querySelectorAll('.ov-bandbox').forEach(n => n.remove());
    el.style.setProperty('--ov-top', ui.read.offsetHeight + 'px');
    for (const b of bands) {
      const s = document.createElement('div'); s.className = `ov-bandbox c-${b.c.id}`; s.innerHTML = `<span class="ov-band"><i></i>${esc(b.c[S.lang])}</span>`;
      s.style.top = (tall ? b.y0 - 26 : b.mid - 12) + 'px'; s.style.height = (tall ? b.h + 26 : 24) + 'px'; el.appendChild(s);
    }
    el.classList.toggle('pan', V.lvl > 0);
    ui.zoomBtns.forEach(b => { b.disabled = (+b.dataset.zoom < 0 && V.lvl === 0) || (+b.dataset.zoom > 0 && V.lvl === PITCH.length - 1); });
    ui.modeBtns.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.mode === V.mode)));
    ui.ramp.classList.toggle('off', V.mode !== 'score');      // the ramp keeps its place, so the switch never moves (rule 5)
    const vh = innerHeight, top = el.getBoundingClientRect().top;
    for (const tl of tiles) { const a = top + tl.i * TILE; if (a < vh + 700 && a + TILE > -700) drawTile(tl); io.observe(tl.cv); }
    axis(); over();
  }
  function ticks() {
    const out = []; let last = -1e9;
    for (let y = -3400; y <= 2000; y += 10) {
      if (y === 0) continue;
      const st = y < 0 ? 500 : y < 1500 ? 100 : y < 1800 ? 50 : y < 1900 ? 20 : 10, big = y % (y < 0 ? 1000 : 500) === 0; if (y % st) continue;
      const px = x(y); if (px < pad - 1 || px > W - pad + 1) continue;
      if (px - last < (W < 620 ? 62 : 78) && !(big && px - last >= 46)) continue;
      out.push([y, px]); last = px;
    }
    return out;
  }
  let tk = [];
  function axis() { tk = ticks(); ui.axis.innerHTML = tk.map(([y, px]) => `<span style="left:${px.toFixed(1)}px">${fy(y)}</span>`).join(''); }
  function drawTile(tl) {
    const y0 = tl.i * TILE, h = Math.min(TILE, H - y0), cv = tl.cv;
    cv.width = Math.round(W * dpr); cv.height = Math.round(h * dpr); tl.live = true;
    const g = cv.getContext('2d'), byScore = V.mode === 'score', lab = named();
    g.setTransform(dpr, 0, 0, dpr, 0, -y0 * dpr);
    if (V.lvl) { g.strokeStyle = C.rule; g.lineWidth = 1; g.globalAlpha = .7; for (const [, px] of tk) { g.beginPath(); g.moveTo(Math.round(px) + .5, y0); g.lineTo(Math.round(px) + .5, y0 + h); g.stroke(); } }
    g.lineCap = 'butt'; const fpx = pitch >= 15 ? 12 : 10.5;
    g.font = `${fpx}px "Source Sans 3", "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif`; g.textBaseline = 'alphabetic'; g.textAlign = 'left';
    const lw = lab ? (pitch >= 15 ? 4 : 3) : Math.max(.7, pitch * (pitch < 2 ? 1.04 : .86));
    for (const b of bands) {
      if (b.y0 + b.h < y0 - 24 || b.y0 > y0 + h + 24) continue;
      const col = C[b.c.id];
      b.rows.forEach((row, k) => {
        const cy = rowY(b, k); if (cy < y0 - 24 || cy > y0 + h + 24) return;
        const by = lab ? cy + pitch * .3 : cy;
        row.forEach((p, i) => {
          const x0 = x(p.start), x1 = Math.max(x0 + 1, x(endOf(p))); if (x1 < 0 || x0 > W) return;
          g.lineWidth = lw;
          for (const [s, e, v] of (p.phases?.length ? p.phases : [[p.start, p.end, p.overall]])) {
            const a = x(s), z = Math.max(a + 1, x(e ?? yrMax)); if (z < 0 || a > W) continue;
            if (byScore) { g.globalAlpha = 1; g.strokeStyle = sc(v ?? 30); }
            else { g.strokeStyle = col; g.globalAlpha = (lab ? .5 : .26) + (lab ? .5 : .74) * Math.max(0, Math.min(1, ((v ?? 40) - 30) / 50)) ** 1.5; }
            g.beginPath(); g.moveTo(a, by); g.lineTo(z, by); g.stroke();
          }
          if (lab) {      // the name sits on its line, from the line's start (or the left edge while panned) to the next polity in the row
            const nx = Math.max(x0, 4), next = row[i + 1], room = (next ? x(next.start) : W + 400) - nx - 8; if (room < 26 || x1 < 30) return;
            let s = p[S.lang], key = S.lang + fpx + s, w = widths.get(key); if (w === undefined) widths.set(key, w = g.measureText(s).width);
            if (w > room) { const n = Math.floor(s.length * room / w) - 1; if (n < 2) return; s = s.slice(0, n) + '…'; }
            g.globalAlpha = 1; g.fillStyle = C.ink2; g.fillText(s, nx, cy + pitch * .12);
          }
        });
      });
    }
  }
  const redraw = () => { axis(); for (const tl of tiles) if (tl.live) drawTile(tl); over(); };
  function over() {
    now.style.transform = `translateX(${Math.round(x(V.year))}px)`; now.hidden = x(V.year) < 0 || x(V.year) > W;
    if (!hover) { hl.hidden = true; return; }
    const b = bands.find(b => b.rows.some(r => r.includes(hover))), k = b.rows.findIndex(r => r.includes(hover));
    const y = rowY(b, k) + (named() ? pitch * .3 : 0), a = Math.max(0, x(hover.start)), z = Math.min(W, Math.max(x(hover.start) + 2, x(endOf(hover)))), th = Math.max(2.5, named() ? 5 : pitch * 2.2);
    hl.hidden = false; hl.style.cssText = `left:${a}px;width:${Math.max(2, z - a)}px;top:${y - th / 2}px;height:${th}px`;
  }
  function say() {
    const y = V.year, alive = pols.reduce((n, p) => n + (p.start <= y && endOf(p) >= y ? 1 : 0), 0);
    ui.yr.innerHTML = `${y < 0 ? -y : y}${y < 0 ? `<span class="era">${t('ov.bce')}</span>` : ''}`;
    ui.n.textContent = t('y.count', fmtNum(alive, 0)); ui.go.href = '#/year/' + y;
    el.setAttribute('aria-valuenow', y); el.setAttribute('aria-valuetext', `${fy(y)}${S.lang === 'zh' ? '年' : ''}: ${t('y.count', alive)}`);
  }
  function hit(ev, wide) {
    const r = el.getBoundingClientRect(), px = ev.clientX - r.left, py = ev.clientY - r.top, tol = Math.max(wide ? 12 : 4, pitch * .6);
    let best = null, bd = tol;
    for (const b of bands) {
      if (py < b.y0 - tol || py > b.y0 + b.h + tol) continue;
      b.rows.forEach((row, k) => { const d = Math.abs(rowY(b, k) + (named() ? pitch * .05 : 0) - py); if (d < bd) { const p = row.find(p => x(p.start) <= px + 3 && x(endOf(p)) >= px - 3); if (p) { bd = d; best = p; } } });
    }
    return { yr: Math.max(yrMin, Math.min(yrMax, yearAt(px))), best };
  }
  function move(ev) {
    const { yr, best } = hit(ev); V.year = yr === 0 ? 1 : yr; hover = ev.pointerType === 'touch' ? null : best; say(); over();
    if (hover) { tip(`<span class="ov-tipn">${nameHtml(hover)}</span><span class="ov-tipy num">${fr(hover.start, hover.end)}</span>`, ev); el.style.cursor = 'pointer'; } else { tip(null); el.style.cursor = ''; }
  }
  // zoom: rows grow (the page scrolls) and time stretches (drag sideways); the year and the row under the anchor stay where they are
  function zoom(dir, cx, cy) {
    const lv = Math.max(0, Math.min(PITCH.length - 1, V.lvl + dir)); if (lv === V.lvl) return;
    const r = el.getBoundingClientRect(), px = cx !== undefined ? cx - r.left : W / 2, yr = yearAt(px);
    const py = Math.max(0, Math.min(H, (cy !== undefined ? cy : innerHeight / 2) - r.top)), b = bands.find(b => py <= b.y0 + b.h) || bands[bands.length - 1];
    const f = b ? Math.max(0, Math.min(1, (py - b.y0) / b.h)) : 0;
    V.lvl = lv; span = (el.clientWidth - 2 * pad) * ZX[lv]; V.u0 = U(yr) - (px - pad) / span; el.classList.remove('in'); hover = null; tip(null);
    layout(); if (b) window.scrollBy(0, (b.y0 + f * b.h) - py);
  }
  const pts = new Map(); let drag = null, pinch = 0, dragged = false;
  el.addEventListener('pointerdown', ev => {
    pts.set(ev.pointerId, ev); dragged = false;
    if (pts.size === 2) { const [a, b] = [...pts.values()]; pinch = Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY); drag = null; return; }
    drag = { x: ev.clientX, u0: V.u0 }; if (ev.pointerType !== 'touch') move(ev);
  });
  el.addEventListener('pointermove', ev => {
    if (pts.has(ev.pointerId)) pts.set(ev.pointerId, ev);
    if (pts.size === 2 && pinch) {
      const [a, b] = [...pts.values()], d = Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY), cx = (a.clientX + b.clientX) / 2, cy = (a.clientY + b.clientY) / 2;
      if (d > pinch * 1.35) { zoom(1, cx, cy); pinch = d; } else if (d < pinch * .74) { zoom(-1, cx, cy); pinch = d; }
      dragged = true; return;
    }
    if (drag && V.lvl && Math.abs(ev.clientX - drag.x) > 4) {
      dragged = true; el.classList.add('panning'); hover = null; tip(null);
      V.u0 = drag.u0 - (ev.clientX - drag.x) / span; clampU(); redraw(); return;
    }
    if (ev.pointerType !== 'touch' || drag) move(ev);
  });
  const up = ev => { if (!live()) { removeEventListener('pointerup', up); removeEventListener('pointercancel', up); return; } pts.delete(ev.pointerId); if (pts.size < 2) pinch = 0; drag = null; el.classList.remove('panning'); };
  addEventListener('pointerup', up); addEventListener('pointercancel', up);
  el.addEventListener('pointerleave', () => { hover = null; tip(null); over(); });
  el.addEventListener('click', ev => {
    if (dragged) return;
    if (TOUCH) {                   // no hover on a phone: a tap sets the year and, on a line, shows the polity with a way to its page
      const { yr, best } = hit(ev, true); V.year = yr === 0 ? 1 : yr; say(); over();
      if (best) sheet(polityCard(best, true));
      return;
    }
    const { best } = hit(ev); if (best && ev.detail) { tip(null); go(`#/polity/${best.id}/${Math.max(best.start, Math.min(endOf(best), V.year))}`); }
  });
  el.addEventListener('wheel', ev => {
    if (ev.ctrlKey || ev.metaKey) { ev.preventDefault(); if (Math.abs(ev.deltaY) > 2) zoom(ev.deltaY < 0 ? 1 : -1, ev.clientX, ev.clientY); return; }
    const dx = ev.shiftKey ? ev.deltaY : ev.deltaX;
    if (V.lvl && Math.abs(dx) > Math.abs(ev.shiftKey ? 0 : ev.deltaY)) { ev.preventDefault(); V.u0 += dx / span; clampU(); redraw(); }
  }, { passive: false });
  el.addEventListener('keydown', ev => {
    if (ev.key === '+' || ev.key === '=') return zoom(1); if (ev.key === '-') return zoom(-1);
    if (ev.key === 'Enter') return go('#/year/' + V.year);
    const st = ev.shiftKey ? 10 : 1, d = { ArrowLeft: -st, ArrowRight: st, PageDown: -100, PageUp: 100 }[ev.key]; if (!d) return; ev.preventDefault();
    V.year = Math.max(yrMin, Math.min(yrMax, V.year + d)); if (V.year === 0) V.year = d > 0 ? 1 : -1;
    const px = x(V.year); if (px < pad || px > W - pad) { V.u0 = U(V.year) - .5 / ZX[V.lvl]; clampU(); redraw(); }
    say(); over();
  });
  ui.zoomBtns.forEach(b => b.onclick = () => zoom(+b.dataset.zoom));
  ui.modeBtns.forEach(b => b.onclick = () => { V.mode = b.dataset.mode; el.classList.remove('in'); layout(); });
  let w0 = 0;
  const ro = new ResizeObserver(() => { if (!live()) return ro.disconnect(); if (Math.abs(el.clientWidth - w0) > 1) { w0 = el.clientWidth; layout(); } });
  return {
    show(list) {                                  // (re)draw for a filtered list
      pack(list); colours(); hover = null; w0 = el.clientWidth;
      if (!drawnOnce && !V.lvl && !reducedMotion()) el.classList.add('in'); drawnOnce = true;
      layout(); say(); ro.observe(el);
      document.fonts?.ready.then(() => { if (live() && el.isConnected) { widths.clear(); redraw(); } });
    },
  };
}

route(/^\/$/, async (m, main, live) => {
  const { index, vocab } = await core();
  const stops = [20, 35, 50, 60, 70, 85].map(s => scoreColor(s)).join(',');
  main.innerHTML = `${bar(vocab, 'chart')}
    <div class="ov-read"><div class="ov-read-in"><span class="yr num" id="ov-yr"></span><span class="n num" id="ov-n"></span><a id="ov-go" href="#/year">${t('ov.goyear')}</a>
      <div class="ov-ctl"><span class="ov-col"><span class="k">${t('m.colour')}</span><span class="ov-mode" role="group" aria-label="${t('m.colour')}"><button type="button" data-mode="score">${t('ov.score')}</button><button type="button" data-mode="continent">${t('ov.cont')}</button></span></span>
        <span class="ov-ramp num" id="ov-ramp" title="${t('ov.leg')}"><span>20</span><i style="background:linear-gradient(90deg,${stops})"></i><span>90+</span></span>
        <span class="ov-zoom"><button type="button" data-zoom="-1" aria-label="${t('rt.out')}">−</button><button type="button" data-zoom="1" aria-label="${t('rt.in')}">+</button></span></div></div>
      <div class="ov-axis num" id="ov-axis" aria-hidden="true"></div></div>
    <div class="ov-stream" id="ov-stream" tabindex="0" role="slider" aria-valuemin="-3500" aria-valuemax="${PRESENT()}" aria-valuenow="${V.year ?? PRESENT()}" aria-label="${t('ov.chart')}"><i class="ov-now"></i><i class="ov-hl" hidden></i></div>`;
  const q = s => main.querySelector(s);
  const stream = makeStream(q('#ov-stream'), { read: q('.ov-read'), yr: q('#ov-yr'), n: q('#ov-n'), go: q('#ov-go'), axis: q('#ov-axis'), ramp: q('#ov-ramp'),
    zoomBtns: [...main.querySelectorAll('[data-zoom]')], modeBtns: [...main.querySelectorAll('[data-mode]')] }, live);
  const render = () => { const list = index.filter(matcher(index)); q('#f-count').textContent = filtered() ? countText(list.length, index.length) : ''; stream.show(list); };
  wireBar(main, render, live);
  render();
}, 'overview');

// ---------- the table of all polities ----------
const GR = { S: 5, A: 4, B: 3, C: 2, D: 1 };
const COLS = [
  ['name', 'col.name', p => p[S.lang], ''], ['region', 'col.region', p => regionRank(p.region), ''], ['start', 'col.years', p => p.start, ''],
  ['duration', 'col.dur', p => p.duration, 'r'], ['overall', 'col.overall', p => p.overall ?? -1, 'r'], ['peak', 'col.peak', p => p.peak ?? -1, 'r'],
  ...DIMS.map(d => ['g_' + d, 'dim2.' + d, p => GR[p.grades?.[d]] ?? 0, 'gd', d]),        // one narrow sortable column per dimension (S520 D3 a)
  ['area', 'col.area', p => p.area ?? -1, 'r'], ['pop', 'col.pop', p => p.pop ?? -1, 'r'],
];
const DESC_FIRST = k => ['overall', 'peak', 'area', 'pop', 'duration'].includes(k) || k.startsWith('g_');
route(/^\/table$/, async (m, main, live) => {
  const { index, vocab } = await core();
  main.innerHTML = `${bar(vocab, 'table')}
    <div class="page ov-tbl"><div class="tb-wrap"><table class="all"><thead><tr>${COLS.map(([k, lab, , cls, d]) =>
      `<th scope="col" data-k="${k}" class="${cls}"><button type="button"${d ? ` title="${esc(en('dimension', d))}"` : ''}>${t(lab)}</button></th>`).join('')}</tr></thead><tbody></tbody></table></div>
    <div id="tb-more"></div></div>`;
  const tb = main.querySelector('tbody'), loc = S.lang === 'zh' ? 'zh-CN' : 'en-GB';
  let rows = [], drawn = 0;
  const rowHtml = p => `<tr><td class="nm"><span>${avatar(p, p.flag, 'sm')}<a href="#/polity/${p.id}">${nameHtml(p)}</a></span></td>
    <td class="rg c-${contId(p.region)}"><i></i>${esc(term('regions', p.region))}</td><td>${fr(p.start, p.end)}</td><td class="r">${fmtNum(p.duration, 0)}</td>
    <td class="r">${scoreBlock(p.overall)}</td><td class="r pk">${p.peak ?? '–'}</td>${DIMS.map(d => `<td class="gd">${gchip(p.grades?.[d], en('dimension', d))}</td>`).join('')}
    <td class="r">${fmtArea(p.area)}</td><td class="r">${fmtPop(p.pop)}</td></tr>`;
  const more = n => { const next = rows.slice(drawn, drawn + n); drawn += next.length; TB.shown = Math.max(TB.shown, drawn); tb.insertAdjacentHTML('beforeend', next.map(rowHtml).join('')); };
  const render = () => {
    const f = COLS.find(c => c[0] === TB.k)[2];
    rows = index.filter(matcher(index));
    rows.sort(TB.k === 'name' ? (a, b) => TB.dir * f(a).localeCompare(f(b), loc) : (a, b) => { const x = f(a), y = f(b); return (x < y ? -1 : x > y ? 1 : 0) * TB.dir || a.start - b.start; });
    main.querySelector('#f-count').textContent = countText(rows.length, index.length);
    main.querySelectorAll('th[data-k]').forEach(th => { if (th.dataset.k === TB.k) th.setAttribute('aria-sort', TB.dir > 0 ? 'ascending' : 'descending'); else th.removeAttribute('aria-sort'); });
    tb.innerHTML = ''; drawn = 0; more(Math.max(150, TB.shown));          // on the way back the rows already seen are drawn at once, so the scroll position can return
  };
  main.querySelector('thead').addEventListener('click', ev => {
    const th = ev.target.closest('th[data-k]'); if (!th) return; const k = th.dataset.k;
    if (TB.k === k) TB.dir = -TB.dir; else { TB.k = k; TB.dir = DESC_FIRST(k) ? -1 : 1; }
    TB.shown = 150; render();
  });
  const io = new IntersectionObserver(es => { if (!live()) return io.disconnect(); if (es[0].isIntersecting && drawn < rows.length) more(150); }, { rootMargin: '700px' });
  io.observe(main.querySelector('#tb-more'));
  wireBar(main, render, live);
  render();
}, 'overview');
