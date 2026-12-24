// About: method, scale, versions, credits (S386; S387)
import { S, t, route, core, load, esc, en, gchip, fmtNum, DIMS } from './app.js';

const WEIGHT = { dur: 1, area: 2, pop: 2, econ: 3, mil: 3, cult: 3, tech: 3, gov: 2, soc: 1 };

route(/^\/about$/, async () => {
  const { meta } = await core();
  const media = await load('media');
  const c = meta.counts;
  const credits = Object.entries(media).filter(([, m]) => m.attribution_required).sort((a, b) => a[0].localeCompare(b[0]));
  // S558 (R5): the page in the new design, in two columns (method; the data and credits). The lines that used to explain the
  // Explore pages and the Query by Year list (design rule 1 took them off those pages) are kept here, under "Terms"
  const defs = [['x.lineages', 'lin.lede'], ['x.unions', 'un.lede'], ['nav.year', 'y.note'], ['x.languages', 'tm.lede.languages'], ['x.religions', 'tm.lede.religions'],
    ['x.peoples', 'tm.lede.peoples'], ['x.government', 'tm.lede.government']].filter(([, k]) => t(k) !== k);
  return `<div class="page wide xp about">
    <h1 class="h1">${t('ab.title')}</h1>
    <div class="ab-2"><div>
    <p class="lede">${t('ab.lede', fmtNum(c.polities, 0))}</p>
    <h2>${t('ab.dims')}</h2>
    <p>${t('ab.dims.p')}</p>
    <table class="tbl ab-w"><thead><tr><th>${t('ab.dim')}</th><th class="r">${t('ab.weight')}</th></tr></thead><tbody>
      ${DIMS.map(d => `<tr><td>${esc(en('dimension', d))}</td><td class="r num">×${WEIGHT[d]}</td></tr>`).join('')}</tbody></table>
    <div class="scale">${['S', 'A', 'B', 'C', 'D'].map(g => `<div>${gchip(g)} <span class="num">${{ S: 5, A: 4, B: 3, C: 2, D: 1 }[g]}</span><br>${t('ab.g.' + g)}</div>`).join('')}</div>
    <p>${t('ab.score')}</p>
    <p>${t('ab.size')}</p>
    <h2>${t('ab.inc')}</h2><p>${t('ab.inc.p', fmtNum(c.exclusions, 0))}</p>
    <h2>${t('ab.defs')}</h2><dl class="ab-defs">${defs.map(([k, v]) => `<dt>${t(k)}</dt><dd>${t(v)}</dd>`).join('')}</dl>
    </div><div>
    <h2>${t('ab.data')}</h2>
    <dl class="kv"><dt>${t('ab.n.pol')}</dt><dd>${fmtNum(c.polities, 0)}</dd><dt>${t('ab.n.ph')}</dt><dd>${fmtNum(c.phases, 0)}</dd>
      <dt>${t('ab.n.ru')}</dt><dd>${fmtNum(c.rulers, 0)}</dd><dt>${t('ab.n.ev')}</dt><dd>${fmtNum(c.events, 0)}</dd>
      <dt>${t('ab.n.un')}</dt><dd>${fmtNum(c.unions, 0)}</dd><dt>${t('ab.n.ad')}</dt><dd>${fmtNum(c.administrations, 0)}</dd>
      <dt>${t('ab.n.fl')}</dt><dd>${fmtNum(c.flags, 0)}</dd><dt>${t('ab.ver')}</dt><dd>${t('colo.versions', meta.standards_version, meta.schema_version, meta.rubric_version, meta.site_version)}</dd>
      ${meta.facts_checked_to ? `<dt>${t('ab.facts')}</dt><dd>${t('ab.factsv', +meta.facts_checked_to.slice(0, 4), +meta.facts_checked_to.slice(5, 7))}</dd>` : ''}
      <dt>${t('colo.built')}</dt><dd>${esc(meta.built.slice(0, 10))}</dd></dl>
    <p class="ab-repo">${t('ab.repo')}</p>
    <h2>${t('ab.credits')}</h2><p>${t('ab.maps.p')}</p><p>${t('ab.credits.p')}</p>
    <details class="fold"><summary>${t('ab.credits.show', credits.length)}</summary><ul class="src">${credits.map(([f, m]) => `<li><a href="${esc(m.page)}" rel="noopener">${esc(f)}</a> — ${esc(m.author || '')}, <a href="${esc(m.licence_url || '#')}" rel="noopener">${esc(m.licence_name || m.licence)}</a></li>`).join('')}</ul></details>
    </div></div>
  </div>`;
}, 'about');
