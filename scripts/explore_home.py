"""Summaries for the Explore home page (S547; the ledger of S559): one small file, home.json, so the page draws its
pictures without loading the large event, exclusion and attribute files.

Called by build.py after the other outputs are written; reads them back from the output folder. Standard library only.

home.json:
    ev      events per 25-year bin from 3500 BCE: [[bin start, count], ...] (bins with no event left out)
    fam     per axis (languages, religions, peoples, government): the top-level terms with their polity counts, largest first
    exc     the Not included page's reason groups with their counts
(S559: the lineage and union picked for the old cards, the small world map and the government types through time are gone
with the cards; the page reads lineages.json and unions.json itself and counts today's countries from the index.)
"""
import json, os

# the Not included page's grouping of outcomes (explore.js XO)
XO = {'i1': 'dep', 'i2_t1': 'dep', 'i2_t2': 'dep', 'i2_t3': 'dep', 'i5_v1': 'dep', 'i5_v2': 'dep', 'i5_v3': 'dep', 'i3': 'brief',
      'i4': 'evid', 'filter': 'small', 'non_polity': 'nonp', 'removed': 'removed', 'defer': 'evid'}

def write(out, repo, present):
    J = lambda n: json.load(open(os.path.join(out, n), encoding='utf-8'))
    vocab, events, attrs, excl = J('vocab.json'), J('events.json'), J('attributes.json'), J('exclusions.json')
    home = {}
    # events: a density strip over 5,500 years
    bins = {}
    for e in events.values():
        b = (e['start'] + 3500) // 25 * 25 - 3500
        bins[b] = bins.get(b, 0) + 1
    home['ev'] = sorted([b, n] for b, n in bins.items())
    # language, religion, people and government families: polities in each top-level term's subtree (as the tree pages count)
    fam = {}
    for ax, attr, voc in (('languages', 'language', 'languages'), ('religions', 'religion', 'religions'), ('peoples', 'ethnic_group', 'ethnic_groups'),
                          ('government', 'government_type', 'government_types')):
        V = vocab.get(voc, {})
        def top(t):
            seen = set()
            while V.get(t, {}).get('parent') and t not in seen:
                seen.add(t); t = V[t]['parent']
            return t
        s = {}
        for t, rows in attrs.get(attr, {}).items():
            s.setdefault(top(t), set()).update(r[0] for r in rows)
        fam[ax] = sorted(([t, len(v)] for t, v in s.items()), key=lambda x: -x[1])
    home['fam'] = fam
    # not included: the reason groups
    ex = {}
    for x in excl:
        g = XO.get(x.get('outcome'), 'dep')
        ex[g] = ex.get(g, 0) + 1
    home['exc'] = [[g, ex[g]] for g in ('dep', 'brief', 'evid', 'small', 'nonp', 'removed') if g in ex]
    with open(os.path.join(out, 'home.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(home, f, ensure_ascii=False, separators=(',', ':'))
    return os.path.getsize(os.path.join(out, 'home.json'))

if __name__ == '__main__':
    import sys
    here = os.path.dirname(os.path.abspath(__file__)); repo = os.path.dirname(here)
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(repo), 'build', 'data')
    print('home.json', write(out, repo, json.load(open(os.path.join(out, 'meta.json')))['present_year']), 'bytes')
