// Lineages and personal unions (S386; redesigned S387). Both live under Explore.
import { S, t, L, other, route, core, load, loadPolity, esc, fr, fy, term, en, linScale, timeScale, scoreColor, scoreBlock, svgEl, tip, sheet, TOUCH, polityCard,
         avatar, nameHtml, plink, contId, fmtNum, firstSentences, PRESENT, endOf } from './app.js';
import { subnav } from './explore.js';

const has = v => v !== null && v !== undefined;
const sep = () => S.lang === 'zh' ? '、' : ', ';

// a staircase chart: one row per member, phases coloured by score; optional highlight band(s)
function stairs(host, members, { bands = [], ranges = {} } = {}) {
  const W = Math.max(680, host.clientWidth), LAB = 230, ROW = 34;
  const lo = Math.min(...members.map(m => m.start)), hi = Math.max(...members.map(m => endOf(m.end)));
  const pad = Math.max(2, Math.round((hi - lo) * 0.02));
  const x = linScale(lo - pad, hi + pad, LAB + 6, W - 8);
  const H = 26 + members.length * ROW + 6;
  // S558: the chart is named for readers that do not see it, and its frame can be reached and scrolled from the keyboard (axe: svg-img-alt,
  // scrollable-region-focusable; the earlier view checks opened a lineage address that does not exist, so the page was never tested)
  const name = host.closest('.page')?.querySelector('h1')?.textContent || '';
  host.tabIndex = 0; host.setAttribute('role', 'group'); host.setAttribute('aria-label', name);
  const svg = svgEl('svg', { viewBox: `0 0 ${W} ${H}`, height: H, role: 'img', 'aria-label': name, style: `width:${W}px` });
  const ax = svgEl('g', { class: 'axis' }); svg.append(ax);
  for (const tk of x.ticks) { const xx = x(tk); ax.append(svgEl('line', { x1: xx, x2: xx, y1: 18, y2: H }));
    const tx = svgEl('text', { x: xx, y: 12, 'text-anchor': 'middle' }); tx.textContent = fy(tk); ax.append(tx); }
  for (const [a, b] of bands) svg.append(svgEl('rect', { x: x(a), y: 18, width: Math.max(2, x(endOf(b)) - x(a)), height: H - 18, class: 'band' }));
  members.forEach((m, i) => {
    const y = 28 + i * ROW;
    const g = svgEl('g', { class: 'row', 'data-id': m.id });
    if (i % 2 === 0) g.append(svgEl('rect', { x: 0, y: y - 8, width: W, height: ROW, class: 'zebra' }));
    const spans = m.spans || [{ start: m.start, end: m.end }];
    spans.forEach((s, k) => { if (k) { const a = x(spans[k - 1].end), b = x(s.start); g.append(svgEl('line', { x1: a, x2: b, y1: y + 9, y2: y + 9, class: 'gapline' })); } });
    const phs = m.phases?.length ? m.phases : [{ start: m.start, end: m.end, score: null }];
    for (const ph of phs) {
      const a = x(ph.start), b = Math.max(a + 1.5, x(endOf(ph.end)));
      g.append(svgEl('rect', { x: a, y, width: b - a, height: 18, fill: scoreColor(ph.score), opacity: ranges[m.id] ? .4 : 1 }));
    }
    for (const [a, b] of (ranges[m.id] || [])) g.append(svgEl('rect', { x: x(a), y: y - 2, width: Math.max(2, x(endOf(b)) - x(a)), height: 22, class: 'inunion' }));
    const nm = S.lang === 'zh' ? m.label_zh : m.label_en, max = S.lang === 'zh' ? 17 : 32;
    const tx = svgEl('text', { class: 'lab', x: 8, y: y + 14 }); tx.textContent = nm.length > max ? nm.slice(0, max - 1) + '…' : nm; g.append(tx);
    const right = x(endOf(m.end)) + 6, room = W - right > 86;
    const yl = svgEl('text', { class: 'yrs', x: room ? right : x(m.start) - 6, y: y + 13, 'text-anchor': room ? 'start' : 'end' }); yl.textContent = fr(m.start, m.end); g.append(yl);
    svg.append(g);
  });
  host.replaceChildren(svg);
  svg.addEventListener('click', ev => { const g = ev.target.closest('[data-id]'); if (!g) return; if (TOUCH) sheet(polityCard(S.byId[g.dataset.id], true)); else location.hash = '#/polity/' + g.dataset.id; });
  svg.addEventListener('mousemove', ev => { const g = ev.target.closest('[data-id]'); const p = g && S.byId[g.dataset.id]; tip(p ? polityCard(p) : null, ev); });
  svg.addEventListener('mouseleave', () => tip(null));
}

// every lineage (or union) on one sheet: a name and a ribbon on a shared time axis
function ribbons(rows, x, ticks) {
  return `<div class="rib"><div class="rib-ax"><span></span><div class="rib-track">${ticks.map(tk => `<i style="left:${x(tk)}%"><b>${fy(tk)}</b></i>`).join('')}</div></div>
    ${rows.map(r => `<a class="rib-row" href="${r.href}"><span class="rib-lab"><b>${esc(r.name)}</b><span>${r.meta}</span></span>
      <span class="rib-track">${ticks.map(tk => `<i class="grid" style="left:${x(tk)}%"></i>`).join('')}${r.segs.map(s => `<i class="rseg ${s.cls || ''}" style="left:${x(s.a)}%;width:${Math.max(.35, x(s.b) - x(s.a))}%;${s.fill ? `background:${s.fill}` : ''}"></i>`).join('')}</span></a>`).join('')}</div>`;
}

route(/^\/lineages$/, async () => {
  await core(); const Ls = await load('lineages');
  const rows = Object.entries(Ls).map(([id, l]) => { const ms = l.members.map(x => S.byId[x]).filter(Boolean);
    const s = Math.min(...ms.map(p => p.start)), open = ms.some(p => p.end === undefined), e = Math.max(...ms.map(p => endOf(p.end)));
    return { id, s, href: `#/lineage/${id}`, name: L(l), meta: `${t('lin.n', ms.length)} · ${fr(s, open ? null : e)}`,
      segs: ms.map(p => ({ a: p.start, b: endOf(p.end), fill: scoreColor(p.overall) })) }; }).sort((a, b) => a.s - b.s);
  const x = timeScale(0, 100);
  return `<div class="page wide xp">${subnav('lineages')}${ribbons(rows, x, [-3000, -1000, 0, 500, 1000, 1500, 1800, 2000])}</div>`;
}, 'explore');

route(/^\/lineage\/(L\d{4})$/, async (m, main, live) => {
  await core(); const Ls = await load('lineages'); const l = Ls[m[1]];
  if (!l) return `<div class="page wide xp"><h1>${t('err.nf')}</h1></div>`;
  const ms = (await Promise.all(l.members.map(loadPolity))).filter(Boolean);
  if (!live()) return;
  const lab = p => S.lang === 'zh' ? p.label_zh : p.label_en;
  const card = (P, i) => { const p = S.byId[P.id], phs = P.phases || [];
    const tot = phs.reduce((a, ph) => a + Math.max(1, endOf(ph.end) - ph.start), 0) || 1;
    return `<a class="mcard c-${contId(P.region)}" href="#/polity/${P.id}"><span class="mc-n">${i + 1}</span>${avatar(p, p.flag, 'md')}
      <span class="mc-txt"><b>${nameHtml(p)}</b><span class="num">${fr(P.start, P.end)} · ${t('p.years', fmtNum(P.duration, 0))}</span>
        <span class="mc-ph">${phs.map(ph => `<i style="flex:${Math.max(1, endOf(ph.end) - ph.start) / tot};background:${scoreColor(ph.score)}"></i>`).join('')}</span></span>
      ${scoreBlock(p.overall)}</a>`; };
  let chain = '';
  ms.forEach((b, i) => {
    if (i) {
      const a = ms[i - 1];
      const rel = (b.relations || []).find(r => r.to === a.id || r.from === a.id) || (a.relations || []).find(r => r.to === b.id || r.from === b.id);
      const gap = b.start - endOf(a.end);
      const kind = gap > 0 ? 'gap' : gap < 0 ? 'overlap' : 'direct';
      const reason = L(rel, 'note') || firstSentences(L(b.spans[0], 'note'), 2);
      chain += `<div class="brk k-${kind}"><span class="brk-tag">${gap > 0 ? t('lin.gap', gap) : gap < 0 ? t('lin.overlap', -gap) : t('lin.direct')}</span>
        <span class="brk-y num">${gap ? fr(Math.min(endOf(a.end), b.start), Math.max(endOf(a.end), b.start)) : fy(b.start)}</span>${reason ? `<p>${esc(reason)}</p>` : ''}</div>`;
    }
    chain += card(b, i);
  });
  const s = Math.min(...ms.map(p => p.start)), open = ms.some(p => p.end === undefined), e = Math.max(...ms.map(p => endOf(p.end)));
  const ruled = ms.reduce((a, p) => a + p.duration, 0), note = L(l, 'note');
  document.title = `${L(l)} · Historical Polities`;
  main.innerHTML = `<div class="page wide xp">${subnav('lineages')}
    <header class="xhero"><div><h1>${esc(L(l))}</h1><div class="p-alt">${esc(other(l))}</div>${note ? `<p class="lede">${esc(note)}</p>` : ''}</div>
      <dl class="stats"><div><dt>${t('lin.s.pol')}</dt><dd>${ms.length}</dd></div><div><dt>${t('lin.s.span')}</dt><dd>${fr(s, open ? null : e)}</dd></div><div><dt>${t('lin.s.years')}</dt><dd>${fmtNum(ruled, 0)}</dd></div></dl></header>
    <div class="chain" id="chain"></div>
    <h2 class="h2">${t('lin.chain')}</h2><div class="mchain">${chain}</div></div>`;
  stairs(main.querySelector('#chain'), ms);
}, 'explore');

route(/^\/unions$/, async () => {
  await core(); const U = await load('unions');
  const us = Object.entries(U).sort((a, b) => a[1].start - b[1].start);
  const lo = Math.min(...us.map(u => u[1].start)), x = linScale(lo - 10, PRESENT(), 0, 100);
  const rows = us.map(([id, u]) => ({ href: `#/union/${id}`, name: L(u), meta: `${t('un.n', new Set(u.members.map(m => m.id)).size)} · ${fr(u.start, u.end)}`,
    segs: u.members.map(mm => ({ a: mm.start, b: endOf(mm.end), cls: 'u' })) }));
  const ticks = []; for (let y = Math.ceil(lo / 200) * 200; y <= PRESENT(); y += 200) ticks.push(y);
  return `<div class="page wide xp">${subnav('unions')}${ribbons(rows, x, ticks)}</div>`;
}, 'explore');

route(/^\/union\/(U\d{4})$/, async (m, main, live) => {
  await core(); const U = await load('unions'); const u = U[m[1]];
  if (!u) return `<div class="page wide xp"><h1>${t('err.nf')}</h1></div>`;
  const ids = [...new Set(u.members.map(x => x.id))];
  const ms = (await Promise.all(ids.map(loadPolity))).filter(Boolean);
  if (!live()) return;
  const ranges = {}; for (const x of u.members) (ranges[x.id] ??= []).push([x.start, x.end]);
  // shared crowns: monarchs (or heads of state) of each member during its membership, aligned by year
  const cols = ms.map(p => {
    const rs = (p.rulers || []).filter(r => ['monarch', 'head_of_state'].includes(r.role) && has(r.start) && !r.acting
      && ranges[p.id].some(([a, b]) => r.start <= endOf(b) && (r.end ?? PRESENT()) >= a));
    const role = rs.some(r => r.role === 'monarch') ? 'monarch' : 'head_of_state';
    return rs.filter(r => r.role === role);
  });
  const starts = [...new Set(cols.flat().map(r => Math.max(r.start, u.start)))].filter(y => y < endOf(u.end) || y === u.start).sort((a, b) => a - b);
  const rowsHtml = starts.map(y => `<tr><th scope="row" class="num">${fy(y)}</th>${cols.map((c, i) => {
    const r = c.filter(r => Math.max(r.start, u.start) <= y && y < (r.end ?? PRESENT() + 1) && ranges[ms[i].id].some(([a, b]) => a <= y && y <= endOf(b))).sort((a, b) => b.start - a.start)[0];
    const isStart = r && Math.max(r.start, u.start) === y;
    return `<td class="${r ? (isStart ? 'new' : 'same') : 'out'}">${r ? (isStart ? `<b>${esc(L(r))}</b><span>${esc(term('titles', r.title))}</span>` : '〃') : ''}</td>`; }).join('')}</tr>`).join('');
  const note = L(u, 'note');
  document.title = `${L(u)} · Historical Polities`;
  main.innerHTML = `<div class="page wide xp">${subnav('unions')}
    <header class="xhero"><div><h1>${esc(L(u))}</h1><div class="p-alt">${esc(other(u))}</div>${note ? `<p class="lede">${esc(note)}</p>` : ''}</div>
      <dl class="stats"><div><dt>${t('un.s.span')}</dt><dd>${fr(u.start, u.end)}</dd></div><div><dt>${t('un.s.mem')}</dt><dd>${ms.length}</dd></div></dl></header>
    <div class="ucards">${ms.map(P => { const p = S.byId[P.id]; return `<a class="mcard c-${contId(P.region)}" href="#/polity/${P.id}">${avatar(p, p.flag, 'md')}
      <span class="mc-txt"><b>${nameHtml(p)}</b><span class="num">${t('un.in')} ${ranges[P.id].map(([a, b]) => fr(a, b)).join(sep())}</span></span>${scoreBlock(p.overall)}</a>`; }).join('')}</div>
    <div class="chain" id="chain"></div>
    <p class="keyline"><i class="k-in"></i>${t('un.k.in')}<i class="k-band"></i>${t('un.k.band')}</p>
    <h2 class="h2">${t('un.crowns')}</h2>
    <div class="tbl-wrap"><table class="tbl shared"><thead><tr><th>${t('un.from')}</th>${ms.map(p => `<th>${plink(p.id)}</th>`).join('')}</tr></thead><tbody>${rowsHtml}</tbody></table></div></div>`;
  stairs(main.querySelector('#chain'), ms, { bands: [[u.start, u.end]], ranges });
}, 'explore');
