// Overview: the stream of time (all polities by continent and region across 5,000 years) and the sortable table (S386; S387)
import { S, t, en, gchip, DIMS, CONTINENTS, inRegions, regionPicker, wireRegionPicker, regionRank, contId, route, core, esc, fr, fy, term, timeScale, scoreColor, gstrip, svgEl, tip, sheet, TOUCH,
         polityCard, go, fmtNum, fmtArea, fmtPop, avatar, nameHtml, scoreBlock, PRESENT } from './app.js';

const F = { q: '', regions: new Set(), era: '', gov: '', min: '' };   // shared filters
let sort = { k: 'overall', dir: -1 }, shown = 200;
const ERAS = { anc: [-4000, 499], med: [500, 1499], emod: [1500, 1799], mod: [1800, 9999] };

function matches(p) {
  if (F.q) { const q = F.q.toLowerCase(); if (!p.en.toLowerCase().includes(q) && !p.zh.includes(F.q)) return false; }
  if (!inRegions(F.regions, p)) return false;
  if (F.era) { const [a, b] = ERAS[F.era]; if ((p.end ?? PRESENT()) < a || p.start > b) return false; }
  if (F.gov && !(p.government_type || '').startsWith(F.gov)) return false;
  if (F.min && (p.overall ?? 0) < +F.min) return false;
  return true;
}

function filterBar(vocab, view) {
  const govs = Object.keys(vocab.government_types).filter(k => k.split('.').length === 2);
  const opt = (v, lab, cur) => `<option value="${v}"${v === cur ? ' selected' : ''}>${esc(lab)}</option>`;
  return `<div class="ctl" id="ov-filters">
    <div class="seg" role="group" aria-label="${t('ov.view')}">
      <button data-view="chart" aria-pressed="${view === 'chart'}">${t('ov.chart')}</button>
      <button data-view="table" aria-pressed="${view === 'table'}">${t('ov.table')}</button>
    </div>
    ${regionPicker('f-reg', F.regions)}
    <label class="fld"><span class="k">${t('f.era')}</span><select id="f-era">${opt('', t('f.all'), F.era)}${Object.keys(ERAS).map(k => opt(k, t('era.' + k), F.era)).join('')}</select></label>
    <label class="fld"><span class="k">${t('f.gov')}</span><select id="f-gov">${opt('', t('f.all'), F.gov)}${govs.map(k => opt(k, term('government_types', k), F.gov)).join('')}</select></label>
    <label class="fld"><span class="k">${t('f.min')}</span><select id="f-min">${opt('', t('f.any'), F.min)}${[80, 70, 60, 50, 40].map(n => opt(String(n), n + '+', F.min)).join('')}</select></label>
    <label class="fld grow"><input type="search" id="f-q" value="${esc(F.q)}" placeholder="${t('f.find.ph')}" aria-label="${t('f.find.ph')}"></label>
    <span class="count" id="f-count"></span>
  </div>`;
}
function wireFilters(root, rerender) {
  root.querySelectorAll('[data-view]').forEach(b => b.onclick = () => go(b.dataset.view === 'table' ? '#/table' : '#/'));
  const map = { 'f-q': 'q', 'f-era': 'era', 'f-gov': 'gov', 'f-min': 'min' };
  for (const [id, k] of Object.entries(map)) {
    const el = root.querySelector('#' + id);
    el.addEventListener(id === 'f-q' ? 'input' : 'change', () => { F[k] = el.value; shown = 200; rerender(); });
  }
  wireRegionPicker(root, 'f-reg', F.regions, () => { shown = 200; rerender(); });
}

// ---------- the stream of time ----------
function drawStream(host, index, vocab) {
  const W = Math.max(900, host.clientWidth), LAB = 132, R = 10, BAR = 4, GAP = 1, PAD_T = 28, CH = 20;
  const x = timeScale(LAB + 4, W - R);
  const pols = index.filter(matches);
  const lanes = [], heads = [];
  let y = PAD_T;
  for (const c of CONTINENTS) {
    const start = y; let any = false;
    for (const reg of c.regions) {
      const ps = pols.filter(p => p.region === reg).sort((a, b) => a.start - b.start || b.duration - a.duration);
      if (!ps.length) continue;
      if (!any) { any = true; y += CH; }
      const rowsEnd = [];
      const placed = ps.map(p => {
        const x0 = x(p.start), x1 = Math.max(x0 + 2, x(p.end ?? PRESENT()));
        let r = rowsEnd.findIndex(e => e + 1.5 < x0);
        if (r < 0) { r = rowsEnd.length; rowsEnd.push(0); }
        rowsEnd[r] = x1;
        return { p, r, x0, x1 };
      });
      const h = Math.max(30, rowsEnd.length * (BAR + GAP) + 10);
      lanes.push({ reg, y, h, placed });
      y += h;
    }
    if (any) heads.push({ c, y: start, h: y - start });
  }
  const H = y + 4;
  const svg = svgEl('svg', { class: 'stream', viewBox: `0 0 ${W} ${H}`, width: W, height: H, style: `width:${W}px`, role: 'img', 'aria-label': t('ov.chart.aria') });
  lanes.forEach((ln, i) => { if (i % 2 === 0) svg.append(svgEl('rect', { x: 0, y: ln.y, width: W, height: ln.h, class: 'lane-bg' })); });
  const ax = svgEl('g', { class: 'axis' });
  for (const tk of x.ticks) {
    const xx = x(tk);
    ax.append(svgEl('line', { x1: xx, x2: xx, y1: PAD_T - 6, y2: H }));
    const tx = svgEl('text', { x: xx, y: PAD_T - 11, 'text-anchor': 'middle' }); tx.textContent = fy(tk); ax.append(tx);
  }
  svg.append(ax);
  for (const hd of heads) {      // a colour band and name for each continent
    svg.append(svgEl('rect', { x: 0, y: hd.y, width: W, height: CH, class: `cont-band c-${hd.c.id}` }));
    svg.append(svgEl('rect', { x: 0, y: hd.y, width: 5, height: hd.h, class: `cont-band c-${hd.c.id}` }));
    const tx = svgEl('text', { class: 'cont-lab', x: 12, y: hd.y + 14.5 }); tx.textContent = hd.c[S.lang]; svg.append(tx);
  }
  for (const ln of lanes) {
    const tx = svgEl('text', { class: 'lane-label', x: 12, y: ln.y + 15 }); tx.textContent = vocab.regions[ln.reg][S.lang];
    const n = svgEl('text', { class: 'lane-n', x: 12, y: ln.y + 27 }); n.textContent = ln.placed.length;
    svg.append(tx, n);
    for (const { p, r, x0, x1 } of ln.placed) {
      const g = svgEl('g', { class: 'bar', 'data-id': p.id });
      const yy = ln.y + 5 + r * (BAR + GAP);
      const phs = p.phases?.length ? p.phases : [[p.start, p.end, p.overall]];
      for (const [s, e, sc] of phs) {
        const a = x(s), b = Math.max(a + 1, x(e ?? PRESENT()));
        g.append(svgEl('rect', { x: a, y: yy, width: b - a, height: BAR, fill: scoreColor(sc) }));
      }
      if (phs.length === 1 && x1 - x0 < 1) g.firstChild.setAttribute('width', 2);
      svg.append(g);
    }
  }
  const cur = svgEl('line', { class: 'cursor', y1: PAD_T - 4, y2: H, visibility: 'hidden' });
  const curLab = svgEl('text', { class: 'cursor-lab', y: 11, 'text-anchor': 'middle', visibility: 'hidden' });
  svg.append(cur, curLab);
  host.replaceChildren(svg);

  const toLocal = ev => { const b = svg.getBoundingClientRect(); return (ev.clientX - b.left) * W / b.width; };
  const mark = xx => {
    for (const e of [cur]) { e.setAttribute('x1', xx); e.setAttribute('x2', xx); e.setAttribute('visibility', 'visible'); }
    curLab.setAttribute('x', Math.min(W - 40, Math.max(LAB + 40, xx))); curLab.textContent = fy(x.invert(xx)); curLab.setAttribute('visibility', 'visible');
  };
  // a bar is only 4 px high: take the nearest bar within a few pixels, so fingers can hit it
  const pick = ev => {
    const g = ev.target.closest?.('.bar'); if (g) return g;
    for (const dy of [-4, 4, -8, 8]) { const e = document.elementFromPoint(ev.clientX, ev.clientY + dy)?.closest?.('.bar'); if (e) return e; }
    return null;
  };
  svg.addEventListener('mousemove', ev => {
    if (TOUCH) return;
    const xx = toLocal(ev);
    if (xx < LAB) { cur.setAttribute('visibility', 'hidden'); curLab.setAttribute('visibility', 'hidden'); } else mark(xx);
    const g = ev.target.closest('.bar');
    tip(g ? polityCard(S.byId[g.dataset.id]) : null, ev);
  });
  svg.addEventListener('mouseleave', () => { tip(null); cur.setAttribute('visibility', 'hidden'); curLab.setAttribute('visibility', 'hidden'); });
  svg.addEventListener('click', ev => {
    const g = TOUCH ? pick(ev) : ev.target.closest('.bar'), xx = toLocal(ev);
    if (TOUCH) {       // no hover on a phone: the first tap shows the details, with buttons to go on
      if (xx >= LAB) mark(xx);
      const yr = x.invert(Math.max(LAB, xx));
      sheet((g ? polityCard(S.byId[g.dataset.id], true) : '') + `<a class="btn ghost" href="#/year/${yr}">${t('ov.clickyear', fy(yr))}</a>`);
      return;
    }
    if (g) go('#/polity/' + g.dataset.id);
    else if (xx >= LAB) go('#/year/' + x.invert(xx));
  });
  return pols.length;
}

function legend() {
  const stops = [20, 35, 50, 60, 70, 85].map(s => scoreColor(s)).join(',');
  return `<div class="legend"><span>${t('ov.leg')}</span><span class="num">20</span><span class="ramp" style="background:linear-gradient(90deg,${stops})"></span><span class="num">90+</span></div>`;
}

route(/^\/$/, async (m, main, live) => {
  const { index, vocab } = await core();
  main.innerHTML = `<div class="page wide">${filterBar(vocab, 'chart')}<div class="ov-sub">${legend()}<p class="hint-scroll">${t('hint.scroll')}</p></div><div class="stream-wrap" id="stream" tabindex="0" role="region" aria-label="${t('ov.chart.aria')}"></div></div>`;
  const host = main.querySelector('#stream');
  const render = () => { const n = drawStream(host, index, vocab); main.querySelector('#f-count').textContent = t('f.count', n); };
  wireFilters(main, render);
  render();
  let w = host.clientWidth;
  const ro = new ResizeObserver(() => { if (!live()) return ro.disconnect(); if (Math.abs(host.clientWidth - w) > 20) { w = host.clientWidth; render(); } });
  ro.observe(host);
}, 'overview');

// ---------- the table ----------
const COLS = [
  ['name', 'col.name', p => p[S.lang], 1], ['start', 'col.start', p => p.start], ['end', 'col.end', p => p.end ?? PRESENT()],
  ['duration', 'col.dur', p => p.duration], ['region', 'col.region', p => regionRank(p.region), 1],
  ['overall', 'col.overall', p => p.overall ?? -1], ['peak', 'col.peak', p => p.peak ?? -1],
  ['area', 'col.area', p => p.area ?? -1], ['pop', 'col.pop', p => p.pop ?? -1],
];
// one narrow sortable column per dimension, short heads with the full name on hover and in the legend (S520 D3 a)
const GR = { S: 5, A: 4, B: 3, C: 2, D: 1 };
for (const d of DIMS) COLS.push(['g_' + d, 'dim2.' + d, p => GR[p.grades?.[d]] ?? 0, 0, d]);
const gradeLegend = () => `<p class="g-legend small dim">${DIMS.map(d => `<b>${t('dim2.' + d)}</b> ${esc(en('dimension', d))}`).join(' · ')}</p>`;
route(/^\/table$/, async (m, main) => {
  const { index, vocab } = await core();
  main.innerHTML = `<div class="page wide">${filterBar(vocab, 'table')}<div class="tbl-wrap"><table class="tbl big"><thead><tr>
    ${COLS.map(([k, lab, , txt, d]) => d ? `<th scope="col" data-k="${k}" class="gd" title="${esc(en('dimension', d))}"><abbr title="${esc(en('dimension', d))}">${t(lab)}</abbr></th>`
      : `<th scope="col" data-k="${k}" class="${txt ? '' : 'r'}"${k === 'name' ? ' colspan="2"' : ''}>${t(lab)}</th>`).join('')}
    </tr></thead><tbody></tbody></table></div>${gradeLegend()}<div class="more"></div></div>`;
  const tb = main.querySelector('tbody'), more = main.querySelector('.more');
  const render = () => {
    const col = COLS.find(c => c[0] === sort.k), f = col[2];
    const rows = index.filter(matches).sort((a, b) => { const x = f(a), y = f(b); return (x < y ? -1 : x > y ? 1 : 0) * sort.dir || a.start - b.start; });
    main.querySelector('#f-count').textContent = t('f.count', rows.length);
    main.querySelectorAll('th[data-k]').forEach(th => { th.removeAttribute('aria-sort'); if (th.dataset.k === sort.k) th.setAttribute('aria-sort', sort.dir > 0 ? 'ascending' : 'descending'); });
    tb.innerHTML = rows.slice(0, shown).map(p => `<tr>
      <td class="av">${avatar(p, p.flag, 'sm')}</td>
      <td class="nm"><a href="#/polity/${p.id}">${nameHtml(p)}</a></td>
      <td class="r">${fy(p.start)}</td><td class="r">${p.end === undefined ? t('present') : fy(p.end)}</td><td class="r">${fmtNum(p.duration, 0)}</td>
      <td><span class="rtag c-${contId(p.region)}">${esc(term('regions', p.region))}</span></td>
      <td class="r">${scoreBlock(p.overall)}</td><td class="r dimnum">${p.peak ?? '–'}</td>
      <td class="r">${fmtArea(p.area)}</td><td class="r">${fmtPop(p.pop)}</td>${DIMS.map(d => `<td class="gd">${gchip(p.grades?.[d])}</td>`).join('')}</tr>`).join('');
    more.innerHTML = rows.length > shown ? `<button class="btn ghost" id="more">${t('tbl.more', rows.length - shown)}</button>` : '';
    const b = more.querySelector('#more'); if (b) b.onclick = () => { shown += 400; render(); };
  };
  main.querySelectorAll('th[data-k]').forEach(th => th.onclick = () => {
    sort = { k: th.dataset.k, dir: sort.k === th.dataset.k ? -sort.dir : (['overall', 'peak', 'area', 'pop', 'duration'].includes(th.dataset.k) || th.dataset.k.startsWith('g_') ? -1 : 1) };
    render();
  });
  wireFilters(main, render);
  render();
}, 'overview');
