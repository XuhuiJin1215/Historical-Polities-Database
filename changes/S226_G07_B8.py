"""S226 — S3-G07-B8: the Soviet Union and its East European successors, with the G07 (East Europe) close.
Legacy polities checked, re-phased and sourced: the USSR (P01087), the Russian Federation (P01335), Ukraine (P01325), Belarus (P01312),
Moldova (P01317) and Transnistria (P01308). Adds: the Chechen Republic of Ichkeria (S217 R6 a, 1991–2000) and the Gagauz Republic (D3 a).
Tests (S217 C129, C132, C137): the Gagauz Republic (D3), Transnistria on the S216 D1 reading (D5), the Donetsk and Luhansk republics (D4).
G07 close items with data: place.kyiv merged into place.kiev; the Ukrainian lineage (D6); administrations for the German and Romanian
occupation (1941–1944) and the Russian occupation of Ukraine (2014–).
PROPOSED 2026-11-19 (S226). Report notes/sessions/2026-11-19-S226-G07-B8.md. Template: changes/S225_G07_B7.py (adds as S224_G07_G1.py).

W11 (revised S199): this script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Russia's government type: 'a' gov.personalist from 2000 (Putin's presidency; Geddes et al. class Russia as a personalist autocracy) |
     'b' from 2012 (Putin's return) | 'c' semi-presidential throughout.
  D2 Belarus's government type: 'a' gov.personalist from the referendum of November 1996 | 'b' presidential throughout (as Kazakhstan, G05).
  D3 Gagauz Republic (C129): 'a' a polity 1991–1995 (a de facto state with its own president, Supreme Soviet and Budjak battalion between the
     Soviet collapse and the autonomy law in force 14 January 1995) | 'b' recorded i1 (it never declared independence from Moldova).
  D4 Donetsk and Luhansk People's Republics (C137): 'a' recorded i2_t3 (created by Russian forces and agents: Girkin's unit seized Sloviansk,
     the Muscovite Borodai headed the DPR government, Russian regular troops decided Ilovaisk and Debaltseve) | 'b' polities 2014–2022.
  D5 Transnistria on the S216 D1 reading (C132): 'a' kept to the present (local leaders, its own elections and institutions; Russian troops by
     the 1992 agreement) | 'b' ends 1992 (T2: the Russian 14th Army decided the war and has guarded the line since).
  D6 Ukrainian lineage (G07 close): 'a' the Cossack Hetmanate, the Ukrainian People's Republic and Ukraine | 'b' also the Principality of
     Kiev and Galicia-Volhynia.

Run from the repo root:  python changes/S226_G07_B8.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S226')
DATE = '2026-11-19'
W = 'enwiki'
EE = 'reg.east_europe'
CLIO = 'cliopatria'
USSR, RUS, UKR, BLR, MDA, TRN = 'P01087', 'P01335', 'P01325', 'P01312', 'P01317', 'P01308'
LEG = [USSR, RUS, UKR, BLR, MDA, TRN]
RSF, GRE, POL2, FIN, ROM, HUN, CSR, KAZ, GEO = 'P01068', 'P01073', 'P01075', 'P01069', 'P01027', 'P01135', 'P01130', 'P01315', 'P01306'
HET, UPR, KIEV, GALV = 'P02013', 'P02015', 'P00523', 'P00553'
TAG = ('S3-G07-B8 (S226): ', 'S3-G07-B8（S226）：')
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

(BRIT_USSR_END, BRIT_UKR_GOV, HRW_BLR, GS_BLR, CNAS_PERS, CARN_RUS, KMU_KOR, AP_KOR, JT_TRN, KI_TRN, RIDL_TRN, CK_MASK, RFE_CHE, RFE_TL,
 KOS_GAG, NEE_GAG, AC_BOR, TOI_BOR, MEDUZA_DNR, KHPG_CCU) = (
    'brit_collapse_soviet_union', 'brit_ukraine_government', 'hrw_belarus_1997', 'globalsecurity_belarus_1996', 'cnas_personalist_2021',
    'carnegie_schulmann_2015', 'kmu_koretskyi_2026', 'ap_koretskyi_2026', 'jamestown_transnistria_2026', 'kyivindependent_krasnoselsky_2026',
    'ridl_transnistria_2026', 'caucasianknot_maskhadov', 'rferl_basayev_2006', 'rferl_chechnya_timeline', 'kosienkowski_gagauz_2017',
    'neweasterneurope_gagauzia_2019', 'atlanticcouncil_borodai_2014', 'timesofisrael_borodai_2014', 'meduza_dnr_2019', 'khpg_ccu_2010')
for args in [
        (BRIT_USSR_END, 'Encyclopaedia Britannica, "The collapse of the Soviet Union: the rise of Yeltsin and the foundation of post-Soviet Russia" and "25th Anniversary of the End of the Soviet Union" (read through search extracts)',
         'https://www.britannica.com/event/the-collapse-of-the-Soviet-Union', DATE,
         'Search extracts: the presidents of 11 of the 12 remaining republics signed the CIS documents at Alma-Ata; on 25 December 1991 Gorbachev announced his '
         'resignation as Soviet president, and six days later the USSR ceased to exist.'),
        (BRIT_UKR_GOV, 'Encyclopaedia Britannica, "Ukraine: Government and society" (read through a search extract)', 'https://www.britannica.com/place/Ukraine/Government-and-society', DATE,
         'Search extract: Ukraine adopted a new constitution in 1996, the Soviet-era constitution having remained in force with adjustments; a 2004 reform that took '
         'effect in 2006 shifted power from the president to the prime minister; in 2010 the Constitutional Court declared it unconstitutional, restoring the strong '
         'presidency of 1996; those changes were repealed in February 2014.'),
        (KHPG_CCU, 'Kharkiv Human Rights Protection Group, "Constitutional Court revokes 2004 Changes to the Constitution" (1 October 2010; read through a search extract)',
         'https://archive.khpg.org/en/1285923204', DATE,
         'Search extract: the Constitutional Court found the law of 8 December 2004 No. 2222-IV unconstitutional and reinstated the 1996 Constitution; the 2004 '
         'amendments had changed the presidential-parliamentary form of government to a parliamentary-presidential one.'),
        (HRW_BLR, 'Human Rights Watch, "Belarus: Crushing Civil Society" (1997), background chapter (read through search extracts)', 'https://www.hrw.org/reports/1997/belarus/Belarus-03.htm', DATE,
         'Search extracts: the constitution of 15 March 1994 favoured parliament; Lukashenka was elected president in July 1994 in relatively free and fair elections; '
         'in November 1996 a referendum sealed the president\'s monopolisation of state power, giving him quasi-dictatorial powers, including decrees with the force of law.'),
        (GS_BLR, 'GlobalSecurity.org, "Belarus: Referendum – November 1996" (read through a search extract)', 'https://www.globalsecurity.org/military/world/belarus/politics-1996.htm', DATE,
         'Search extract: Lukashenka used a non-democratic referendum in November 1996 to amend the 1994 constitution, broaden his powers and extend his term; the '
         'unicameral parliament was dissolved and a bicameral system created; in 2004 a referendum removed the term limits.'),
        (CNAS_PERS, 'Center for a New American Security, "How Personalist Politics is Changing Democracies" (15 July 2021; read through a search extract)',
         'https://cnas.org/publications/commentary/how-personalist-politics-is-changing-democracies', DATE,
         'Search extract: Putin has tightened his grip on power since his election in 2000 by systematically eliminating checks on his authority (legislature, '
         'judiciary, regional governments, civil society) and installing loyalists; in a personalist autocracy neither the party nor the security apparatus exerts independent control.'),
        (CARN_RUS, 'E. Schulmann, "A Bashful Autocracy: Why There is no Putin Street in St. Petersburg", Carnegie Moscow Center (25 August 2015; read through a search extract)',
         'https://carnegieendowment.org/russia-eurasia/posts/2015/08/a-bashful-autocracy-why-there-is-no-putin-street-in-st-petersburg', DATE,
         'Search extract: Barbara Geddes classifies Russia as a "personalist autocracy", distinct from single-party or military autocracies; it is a personalist '
         'regime that still follows procedural niceties.'),
        (KMU_KOR, 'Government of Ukraine (kmu.gov.ua), "Verkhovna Rada appoints Sergii Koretskyi Prime Minister of Ukraine" (16 July 2026; read through a search extract)',
         'https://www.kmu.gov.ua/en/news/verkhovna-rada-pryznachyla-serhiia-koretskoho-premier-ministrom-ukrainy', DATE,
         'Search extract: the Verkhovna Rada appointed Sergii Koretskyi prime minister with 289 votes on 16 July 2026 after accepting the resignation of Yulia '
         'Svyrydenko, whose cabinet had been appointed on 17 July 2025.'),
        (AP_KOR, 'Associated Press, "Ukraine\'s parliament approves Serhii Koretskyi as the country\'s new prime minister" (16 July 2026; read through a search extract)',
         'https://lasvegassun.com/news/2026/jul/16/ukraines-parliament-approves-serhii-koretskyi-as-t/', DATE,
         'Search extract: parliament approved Koretskyi, head of the state energy company Naftogaz, as prime minister in a government reshuffle initiated by President Zelenskyy.'),
        (JT_TRN, 'Jamestown Foundation, Eurasia Daily Monitor, "Transnistria approaches first presidential succession in a decade" (2026; read through a search extract)',
         'https://jamestown.org/transnistria-approaches-first-presidential-succession-in-a-decade/', DATE,
         'Search extract: Transnistria\'s presidential election of 13 December 2026 is its first open contest since 2016; term limits bar Krasnoselsky after two '
         'five-year mandates.'),
        (KI_TRN, 'The Kyiv Independent, "Head of Russian-occupied Transnistria returns from Moscow as Moldova bans him from leaving country" (November 2026; read through a search extract)',
         'https://kyivindependent.com/head-of-russian-occupied-transnistria-returns-from-moscow-as-moldova-bans-him-from-leaving-country/', DATE,
         'Search extract: Krasnoselsky, the de facto leader of Transnistria since 2016, attended the Kremlin ceremony of 4 November 2026 and returned to Moldova on 15 November.'),
        (RIDL_TRN, 'Riddle Russia, "Status quo under pressure: Transnistria after 2022" (2026; read through a search extract)', 'https://ridl.io/status-quo-under-pressure-transnistria-after-2022/', DATE,
         'Search extract: between 2022 and 2026 Russia\'s position in Transnistria weakened as trade and energy links eroded; at the start of 2026 the EU supplied 41.5 '
         'per cent of its imports and Russia 3.3 per cent.'),
        (CK_MASK, 'Caucasian Knot, "Maskhadov, Aslan (Khalid) Alievich" (read through search extracts)', 'https://www.caucasianknot.org/articles/120', DATE,
         'Search extracts: after the seizure of Grozny by Chechen units in August 1996 Maskhadov negotiated with Lebed, leading to the Khasavyurt Accords of 31 August '
         '1996; he won the presidential election of 26 January 1997 (59.1 per cent) and was inaugurated on 12 February 1997.'),
        (RFE_CHE, 'RFE/RL, "Chechnya: Shamil Basayev\'s Life Of War And Terror" (10 July 2006; read through search extracts)', 'https://www.rferl.org/a/1069740.html', DATE,
         'Search extracts: Basayev played a key role in the attack on Grozny (August 1996) that led to the Khasavyurt accord; in late 1998 he and two other field '
         'commanders sought to impeach Maskhadov; he was wounded in February 2000 during the retreat from Grozny.'),
        (RFE_TL, 'RFE/RL, "Russia: Annotated Timeline Of The Chechen Conflict" (read through a search extract)', 'https://www.rferl.org/amp/1065508.html', DATE,
         'Search extract: January/February 1999 Maskhadov declares that Shari\'a law will be phased in and field commanders form a rival body; February 2000 Russian '
         'troops capture Grozny; May 2000 Putin declares direct rule; June 2000 Kadyrov heads the Russian administration.'),
        (KOS_GAG, 'M. Kosienkowski, "The Gagauz Republic: Internal Dynamics of De Facto Statehood", Annales UMCS (journals.umcs.pl; read through a search extract); also his '
                  '"The Gagauz Republic: An Autonomism-Driven De Facto State", The Soviet and Post-Soviet Review 44:3 (2017)', 'https://journals.umcs.pl/k/article/download/4176/5066', DATE,
         'Search extract: the Gagauz Republic was a de facto state within Moldova between 1990 and 1995, the first Eurasian de facto state; its leadership was moderately '
         'successful in territorial, military and state-building activities.'),
        (NEE_GAG, 'New Eastern Europe, "Gagauzia: geopolitics and identity" (2 May 2019; read through a search extract)', 'https://neweasterneurope.eu/2019/05/02/gagauzia-geopolitics-and-identity/', DATE,
         'Search extract: by the end of 1991 the Gagauz Republic held its own presidential election and elected Stepan Topal; it had a university and a self-defence '
         'battalion; the law on the special legal status of Gagauzia (December 1994) granted territorial autonomy within Moldova.'),
        (AC_BOR, 'Atlantic Council, "A Ukraine Secessionist from Moscow Builds Greater Russia, One Province at a Time" (May 2014; read through a search extract)',
         'https://www.atlanticcouncil.org/blogs/new-atlanticist/a-ukraine-secessionist-from-moscow-builds-greater-russia-one-province-at-a-time/', DATE,
         'Search extract: the leaders of the uprising in Donetsk turned out to be from Moscow; Alexander Borodai, named "prime minister" of the DPR, is a Muscovite of '
         'the extreme-right fringe of Russian politics.'),
        (TOI_BOR, 'AFP via The Times of Israel, "Mysterious Russian fixer heads Ukraine rebel state" (May 2014; read through a search extract)',
         'https://www.timesofisrael.com/mysterious-russian-fixer-heads-ukraine-rebel-state/', DATE,
         'Search extract: a Moscow "consultant" who helped steer Russia\'s annexation of Crimea was appointed prime minister of the DPR; Borodai: "I am a Russian citizen".'),
        (MEDUZA_DNR, 'Meduza, "Where are they now" (1 June 2019; read through a search extract)', 'https://meduza.io/en/feature/2019/06/01/where-are-they-now', DATE,
         'Search extract: Igor Girkin ("Strelkov") was DPR defence minister from 16 May to 14 August 2014; Borodai arrived in Donetsk in spring 2014 and was approved as '
         'prime minister by the DPR Supreme Council in mid-May.')]:
    d.add_source(*args)


def P(s, e, en, zh, nen, nzh):
    if abs(int(e or 2026) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SPN(pid, n, src, en, zh, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=(TAG[0] + en).strip(), note_zh=(TAG[1] + zh).strip(),
               drop_phases=True, **kw)
def SP(s, e, src, en, zh, cert='probable', sp='exact', ep='exact'):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': TAG[0] + en, 'note_zh': TAG[1] + zh}
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

for pid in LEG:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 0. vocabulary (coordinates, QIDs and zh titles from the enwiki API, 2026-11-19)
d.recode_term('places', 'place.kyiv', 'place.kiev', reason='G07 close (S223 item): place.kyiv duplicated place.kiev (Kyiv, Q1899); the row with coordinates and QID is kept', source=W)
d.set_term('places', 'place.chisinau', lat='47.023', lon='28.835', wikidata='Q21197', source=W, reason='coordinates and QID from the English Wikipedia API (S226)')
d.set_term('places', 'place.tiraspol', lat='46.84', lon='29.643', wikidata='Q132572', source=W, reason='coordinates and QID from the English Wikipedia API (S226)')
d.add_term('places', id='place.grozny', en='Grozny', zh='格罗兹尼', modern_en='Grozny', modern_zh='格罗兹尼', country='RUS', lat='43.313', lon='45.699', wikidata='Q5196', source=W,
           note_en='Capital of the Chechen Republic of Ichkeria (renamed Dzhokhar-Gala in 1996–1997)', note_zh='车臣伊奇克里亚共和国首都（1996—1997年改称焦哈尔—加拉）')
d.add_term('places', id='place.comrat', en='Comrat', zh='科姆拉特', modern_en='Comrat', modern_zh='科姆拉特', country='MDA', lat='46.317', lon='28.667', wikidata='Q241122', source=W)
d.add_term('languages', id='lang.chechen', en='Chechen', zh='车臣语', parent='lang.nakh_daghestanian', level='language', iso639_3='che', glottocode='chec1245', source=W)
d.add_term('languages', id='lang.gagauz', en='Gagauz', zh='加告兹语', parent='lang.oghuz', level='language', iso639_3='gag', glottocode='gaga1249', source=W)
d.add_term('ethnic_groups', id='eth.gagauz', en='Gagauz', zh='加告兹', parent='eth.oghuz_turk', level='people', source=W)
for tid, en, zh, nen, nzh in [
        ('title.first_secretary_of_cpsu', 'First Secretary of the CPSU', '苏共中央第一书记',
         'The leader\'s title in the Communist Party of the Soviet Union from September 1953 to April 1966 (Khrushchev, Brezhnev)', '1953年9月至1966年4月苏联共产党领导人之职称（赫鲁晓夫、勃列日涅夫）'),
        ('title.chairman_of_the_verkhovna_rada', 'Chairman of the Verkhovna Rada', '最高拉达主席',
         'Speaker of the Ukrainian parliament, head of state from the declaration of independence (24 August 1991) until the first president took office (5 December 1991)',
         '乌克兰议会议长，自宣布独立（1991年8月24日）至首任总统就职（1991年12月5日）为国家元首'),
        ('title.chairman_of_the_republic', 'Chairman of the Republic', '共和国主席',
         'Igor Smirnov\'s title as head of the Pridnestrovian republic (November 1990 – December 1991), before the presidency', '伊戈尔·斯米尔诺夫任德涅斯特河沿岸共和国元首之称号（1990年11月—1991年12月），设总统之前'),
        ('title.chairman_of_the_inter_republican_economic_committee', 'Chairman of the Inter-Republican Economic Committee', '共和国间经济委员会主席',
         'Ivan Silayev\'s office as head of the Soviet economic administration after the August coup (August–December 1991), in place of a cabinet',
         '伊万·西拉耶夫于八月政变后主管苏联经济行政之职（1991年8—12月），代行内阁')]:
    d.add_term('titles', id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender='n', source=W)

# ------------------------------------------------------------------ 1. polities, spans and phases
d.set_polity(USSR, enwiki='Soviet Union', wikidata='Q15180', founder_en='Vladimir Lenin', founder_zh='弗拉基米尔·列宁', source=W)
d.set_polity(RUS, enwiki='Russia', wikidata='Q159', founder_en='Boris Yeltsin', founder_zh='鲍里斯·叶利钦', source=W)
d.set_polity(UKR, enwiki='Ukraine', wikidata='Q212', founder_en='Leonid Kravchuk', founder_zh='列昂尼德·克拉夫丘克', source=W)
d.set_polity(BLR, enwiki='Belarus', wikidata='Q184', founder_en='Stanislav Shushkevich', founder_zh='斯坦尼斯拉夫·舒什克维奇', source=W)
d.set_polity(MDA, enwiki='Moldova', wikidata='Q217', founder_en='Mircea Snegur', founder_zh='米尔恰·斯内古尔', source=W)
d.set_polity(TRN, enwiki='Transnistria', wikidata='Q907112', founder_en='Igor Smirnov', founder_zh='伊戈尔·斯米尔诺夫', source=W)

# --- USSR, 1922–1991
U_EN = ('Founded by the Treaty on the Creation of the USSR (30 December 1922) of the Russian, Ukrainian, Byelorussian and Transcaucasian Soviet republics, under the '
        'constitution of 1924: a federal party-state of the Communist Party, whose leading role was written into the constitutions of 1936 (art. 126) and 1977 '
        '(art. 6). It industrialised under the five-year plans from 1928, annexed eastern Poland, the Baltic states, Bessarabia and Finnish Karelia (1939–1940), '
        'defeated Germany in the Second World War and was a nuclear superpower in the Cold War. In March 1990 Article 6 was repealed and Gorbachev became president; '
        'after the August coup of 1991 the republics left, the Belovezha Accords (8 December) and the Alma-Ata Protocol (21 December) replaced it with the CIS, and '
        'Gorbachev resigned on 25 December 1991 (Britannica). Ends 1991; the Russian Federation is its continuator state. ' + T_A[0] + '1922 (the Union Treaty).')
U_ZH = ('由1922年12月30日俄罗斯、乌克兰、白俄罗斯与外高加索诸苏维埃共和国签订之《苏联成立条约》建立，依1924年宪法而立：共产党之联邦党国，其领导地位载入1936年（第126条）与1977年（第6条）宪法。'
        '1928年起依五年计划工业化，1939—1940年吞并波兰东部、波罗的海三国、比萨拉比亚与芬兰卡累利阿，于第二次世界大战中击败德国，冷战中为核超级大国。1990年3月废除宪法第6条，戈尔巴乔夫任总统；'
        '1991年八月政变后诸共和国相继脱离，《别洛韦日协定》（12月8日）与《阿拉木图议定书》（12月21日）以独联体取而代之，戈尔巴乔夫于1991年12月25日辞职（《不列颠百科全书》）。'
        '1991年终；俄罗斯联邦为其继续国。' + T_A[1] + '1922年（联盟条约）。')
SPN(USSR, 1, W + ';' + BRIT_USSR_END, U_EN, U_ZH, start=1922, end=1991, start_precision='exact', end_precision='exact')
rp(USSR, [P(1922, 1928, 'Formation and the New Economic Policy', '建国与新经济政策',
            'From the Union Treaty (December 1922): the constitution of 1924, Lenin\'s death and the struggle for succession under the New Economic Policy, until the first five-year plan (October 1928).',
            '自联盟条约（1922年12月）起：1924年宪法，列宁去世与新经济政策下之继承之争，至第一个五年计划（1928年10月）止。'),
          P(1928, 1939, 'Stalin\'s revolution from above', '斯大林之“自上而下的革命”',
            'From the first five-year plan (1928): forced industrialisation, collectivisation and the famine of 1932–1933, the constitution of 1936 and the Great Purge, until the Molotov–Ribbentrop Pact (August 1939).',
            '自第一个五年计划（1928年）起：强制工业化、集体化与1932—1933年饥荒，1936年宪法与大清洗，至苏德互不侵犯条约（1939年8月）止。'),
          P(1939, 1945, 'Expansion and the Second World War', '扩张与第二次世界大战',
            'From the Molotov–Ribbentrop Pact (1939): the invasion of Poland, the Winter War, the annexations of 1940, the German invasion (1941), Stalingrad and the advance to Berlin, until the victory and Potsdam (1945).',
            '自苏德互不侵犯条约（1939年）起：入侵波兰，冬季战争，1940年之吞并，德国入侵（1941年），斯大林格勒与进军柏林，至胜利与波茨坦会议（1945年）止。'),
          P(1945, 1964, 'Postwar reconstruction and the early Cold War', '战后重建与冷战初期',
            'Rubric anchor 24 (P01087-04, legacy 1946–1964; ID and anchor grades kept, rubric §5). From the victory (1945): reconstruction, the famine of 1946–1947, the atomic bomb (1949), Stalin\'s death (1953), the Thaw and Sputnik, until Khrushchev\'s removal (October 1964).',
            '评级锚点24（P01087-04，旧为1946—1964年；保留编号与锚点等级，评级细则§5）。自胜利（1945年）起：重建，1946—1947年饥荒，原子弹（1949年），斯大林去世（1953年），解冻与人造卫星，至赫鲁晓夫被解职（1964年10月）止。'),
          P(1964, 1985, 'Brezhnev era', '勃列日涅夫时代',
            'From Khrushchev\'s removal (1964): collective leadership, Czechoslovakia (1968), strategic parity and détente, the constitution of 1977, Afghanistan (1979), Andropov and Chernenko, until Gorbachev\'s election (March 1985).',
            '自赫鲁晓夫被解职（1964年）起：集体领导，捷克斯洛伐克（1968年），战略均势与缓和，1977年宪法，阿富汗（1979年），安德罗波夫与契尔年科，至戈尔巴乔夫当选（1985年3月）止。'),
          P(1985, 1990, 'Perestroika', '改革（佩雷斯特罗伊卡）',
            'From Gorbachev\'s election (1985): glasnost, Chernobyl (1986), the Congress of People\'s Deputies (1989), the withdrawal from Afghanistan and the fall of the Eastern Bloc, until the presidency (March 1990).',
            '自戈尔巴乔夫当选（1985年）起：公开性，切尔诺贝利（1986年），人民代表大会（1989年），撤出阿富汗与东欧剧变，至设总统（1990年3月）止。'),
          P(1990, 1991, 'Presidency and dissolution', '总统制与解体',
            'From the repeal of Article 6 and Gorbachev\'s presidency (March 1990): the parade of sovereignties, the Union referendum and the August coup (1991), until the Belovezha Accords and Gorbachev\'s resignation (December 1991).',
            '自废除宪法第6条与戈尔巴乔夫任总统（1990年3月）起：主权大游行，联盟公投与八月政变（1991年），至《别洛韦日协定》与戈尔巴乔夫辞职（1991年12月）止。')],
   src=W + ';' + BRIT_USSR_END)
assert PH[USSR][3] == 'P01087-04', PH[USSR]

# --- Russian Federation, 1991–
R_EN = ('The RSFSR declared its sovereignty (12 June 1990) and elected Boris Yeltsin president (12 June 1991, in office 10 July); after the August coup its Supreme '
        'Soviet ratified the Belovezha Accords and left the Union Treaty (12 December 1991), and the state was renamed the Russian Federation (25 December 1991), the '
        'continuator of the USSR (UN seat). A member republic that becomes independent when a union dissolves is a new polity (S48). The constitutional crisis of '
        '1993 ended with the constitution of 12 December 1993 (a president-parliamentary republic). From 2000 Putin\'s personal rule (D1 a: gov.personalist). Russia '
        'annexed Crimea (2014) and the occupied Donetsk, Luhansk, Zaporizhzhia and Kherson regions (2022); the annexations are not recognised, and the occupied land '
        'is entered in administrations.csv. ' + T_A[0] + '1991 (the Belovezha Accords and the renaming).')
R_ZH = ('俄罗斯苏维埃联邦社会主义共和国宣布主权（1990年6月12日），选鲍里斯·叶利钦为总统（1991年6月12日，7月10日就职）；八月政变后其最高苏维埃批准《别洛韦日协定》并退出联盟条约'
        '（1991年12月12日），国名改为俄罗斯联邦（1991年12月25日），为苏联之继续国（联合国席位）。联盟解体时独立之加盟共和国为新政权（S48）。1993年宪政危机以1993年12月12日宪法告终'
        '（总统—议会制共和国）。2000年起为普京之个人统治（D1 a：个人独裁）。俄罗斯吞并克里米亚（2014年）及所占之顿涅茨克、卢甘斯克、扎波罗热与赫尔松四州（2022年）；吞并未获承认，被占领土记入administrations.csv。'
        + T_A[1] + '1991年（《别洛韦日协定》与更名）。')
SPN(RUS, 1, W + ';' + BRIT_USSR_END + ';' + CNAS_PERS, R_EN, R_ZH)
rp(RUS, [P(1991, 1993, 'Yeltsin and the Supreme Soviet', '叶利钦与最高苏维埃',
           'From the dissolution of the Soviet Union (December 1991): shock therapy and hyperinflation, the Federation Treaty (1992) and the struggle with the Congress of People\'s Deputies, until the constitution of December 1993.',
           '自苏联解体（1991年12月）起：休克疗法与恶性通胀，联邦条约（1992年）及与人民代表大会之争，至1993年12月宪法止。'),
         P(1993, 2000, 'Constitution of 1993 under Yeltsin', '叶利钦时期之1993年宪法',
           'From the constitution of 1993: the First Chechen War, the loans-for-shares privatisation, the re-election of 1996 and the default of 1998, until Yeltsin\'s resignation and Putin\'s election (2000).',
           '自1993年宪法起：第一次车臣战争，贷款换股份私有化，1996年连任与1998年违约，至叶利钦辞职与普京当选（2000年）止。'),
         P(2000, 2022, 'Putin\'s rule', '普京之统治',
           'From Putin\'s election (2000; D1 a): the Second Chechen War, the oil boom, the power vertical, the tandem with Medvedev (2008–2012), the war with Georgia (2008) and the annexation of Crimea (2014), until the invasion of Ukraine (February 2022).',
           '自普京当选（2000年；D1 a）起：第二次车臣战争，石油繁荣，权力垂直体系，与梅德韦杰夫之“双头”（2008—2012年），俄格战争（2008年）与吞并克里米亚（2014年），至入侵乌克兰（2022年2月）止。'),
         P(2022, '', 'War against Ukraine', '对乌克兰之战',
           'From the full-scale invasion of Ukraine (24 February 2022): the annexation of four occupied regions, mobilisation, sanctions and the Wagner mutiny (2023).',
           '自全面入侵乌克兰（2022年2月24日）起：吞并四个被占州，动员，制裁与瓦格纳兵变（2023年）。')],
   src=W + ';' + CNAS_PERS)

# --- Ukraine, 1991–
K_EN = ('The Verkhovna Rada declared independence on 24 August 1991, confirmed by the referendum of 1 December 1991 (90 per cent), when Leonid Kravchuk was elected '
        'president. The Soviet-era constitution stayed in force, amended, until the constitution of 28 June 1996. Government type by the president\'s and prime minister\'s '
        'powers (A.3): president-parliamentary to 2006, premier-presidential under the 2004 amendments in force from 1 January 2006, president-parliamentary again '
        'after the Constitutional Court\'s ruling of 30 September 2010, premier-presidential from the restoration of 21 February 2014 (Britannica; KHPG). One republic '
        'through the Orange Revolution (2004) and the Revolution of Dignity (2014) (v1.9). Russia annexed Crimea (2014), backed the Donetsk and Luhansk republics (2014; '
        'D4: recorded) and invaded in 2022; territorial loss does not split (§3.2). ' + T_A[0] + '1991 (the Act of Declaration of Independence).')
K_ZH = ('最高拉达于1991年8月24日宣布独立，经1991年12月1日公投确认（90%），同日列昂尼德·克拉夫丘克当选总统。苏联时期宪法经修订沿用至1996年6月28日宪法。政体按总统与总理之权限定（A.3）：'
        '2006年前为总统—议会制，2004年修宪于2006年1月1日生效后为总理—总统制，2010年9月30日宪法法院裁决后复为总统—议会制，2014年2月21日恢复修宪后为总理—总统制（《不列颠百科全书》；哈尔科夫人权组织）。'
        '历经橙色革命（2004年）与尊严革命（2014年）仍为同一共和国（v1.9）。俄罗斯吞并克里米亚（2014年），扶植顿涅茨克与卢甘斯克共和国（2014年；D4：入记录），并于2022年入侵；领土丧失不致分割（§3.2）。'
        + T_A[1] + '1991年（《独立宣言法令》）。')
SPN(UKR, 1, W + ';' + BRIT_UKR_GOV + ';' + KHPG_CCU, K_EN, K_ZH)
rp(UKR, [P(1991, 1996, 'Independence and the Soviet-era constitution', '独立与苏联时期宪法',
           'From the declaration of independence (August 1991): Kravchuk\'s presidency, hyperinflation, the Budapest Memorandum and the nuclear disarmament (1994) and Kuchma\'s election, until the constitution of June 1996.',
           '自宣布独立（1991年8月）起：克拉夫丘克总统任期，恶性通胀，布达佩斯备忘录与核裁军（1994年）及库奇马当选，至1996年6月宪法止。'),
         P(1996, 2006, 'Constitution of 1996', '1996年宪法',
           'From the constitution of 1996: the hryvnia, Kuchma\'s second term and the Gongadze affair, the Orange Revolution (2004) and Yushchenko\'s presidency, until the constitutional reform took effect (January 2006).',
           '自1996年宪法起：格里夫纳货币，库奇马第二任期与贡加泽案，橙色革命（2004年）与尤先科总统任期，至宪政改革生效（2006年1月）止。'),
         P(2006, 2010, 'Constitutional reform of 2004', '2004年宪政改革',
           'From the 2004 amendments in force (2006): coalition cabinets of Yanukovych and Tymoshenko, the gas dispute and the crisis of 2008–2009, until the Constitutional Court restored the 1996 text (September 2010).',
           '自2004年修宪生效（2006年）起：亚努科维奇与季莫申科之联合内阁，天然气争端与2008—2009年危机，至宪法法院恢复1996年文本（2010年9月）止。'),
         P(2010, 2014, 'Yanukovych\'s presidency', '亚努科维奇总统任期',
           'From the Constitutional Court\'s ruling (2010): the strengthened presidency, Tymoshenko\'s imprisonment and the refusal of the EU association agreement, until the Revolution of Dignity (February 2014).',
           '自宪法法院裁决（2010年）起：强化之总统权，季莫申科入狱与拒签欧盟联系国协定，至尊严革命（2014年2月）止。'),
         P(2014, 2022, 'Revolution of Dignity and the war in Donbas', '尊严革命与顿巴斯战争',
           'From the Revolution of Dignity (February 2014): the loss of Crimea, the war in Donbas and the Minsk agreements, the EU association agreement and Zelenskyy\'s election (2019), until the Russian invasion (February 2022).',
           '自尊严革命（2014年2月）起：失克里米亚，顿巴斯战争与明斯克协议，欧盟联系国协定与泽连斯基当选（2019年），至俄罗斯入侵（2022年2月）止。'),
         P(2022, '', 'Russian invasion and martial law', '俄罗斯入侵与战时状态',
           'From the full-scale Russian invasion (24 February 2022): the defence of Kyiv, the counteroffensives of 2022, martial law and EU candidacy (2022).',
           '自俄罗斯全面入侵（2022年2月24日）起：基辅保卫战，2022年反攻，战时状态与成为欧盟候选国（2022年）。')],
   src=W + ';' + BRIT_UKR_GOV)

# --- Belarus, 1991–
B_EN = ('The Supreme Soviet declared the Byelorussian SSR\'s independence on 25 August 1991 and renamed it the Republic of Belarus (19 September 1991), with Stanislav '
        'Shushkevich as chairman and head of state. The constitution of 15 March 1994 created a presidency; Alexander Lukashenko, elected in July 1994, turned the '
        'referendum of 24 November 1996 into quasi-dictatorial powers (HRW), and the referendums of 2004 and 2022 removed the term limits and extended them (D2 a: '
        'gov.personalist from 1996). One republic (v1.9); the Union State with Russia (1999) is an alliance. ' + T_A[0] + '1991 (the declaration of 25 August).')
B_ZH = ('最高苏维埃于1991年8月25日宣布白俄罗斯苏维埃社会主义共和国独立，并更名为白俄罗斯共和国（1991年9月19日），以斯坦尼斯拉夫·舒什克维奇为主席兼国家元首。1994年3月15日宪法设总统；'
        '1994年7月当选之亚历山大·卢卡申科借1996年11月24日公投取得准独裁权力（人权观察），2004与2022年公投取消并延长任期限制（D2 a：1996年起为个人独裁）。仍为同一共和国（v1.9）；'
        '与俄罗斯之联盟国家（1999年）为同盟。' + T_A[1] + '1991年（8月25日之宣言）。')
SPN(BLR, 1, W + ';' + HRW_BLR + ';' + GS_BLR, B_EN, B_ZH)
rp(BLR, [P(1991, 1994, 'Supreme Council', '最高委员会',
           'From the declaration of independence (1991): Shushkevich and Hryb as chairmen of the Supreme Council beside Kebich\'s government, the Belovezha Accords and the nuclear withdrawal, until the presidency (July 1994).',
           '自宣布独立（1991年）起：舒什克维奇与赫雷布任最高委员会主席，与克比奇政府并立，《别洛韦日协定》与撤出核武器，至设总统（1994年7月）止。'),
         P(1994, 1996, 'Constitution of 1994', '1994年宪法',
           'From the constitution of 1994 and Lukashenko\'s election (July 1994): the referendum of 1995 (Russian as a state language, the Soviet-style flag), until the referendum of November 1996.',
           '自1994年宪法与卢卡申科当选（1994年7月）起：1995年公投（俄语为国语、苏联式国旗），至1996年11月公投止。'),
         P(1996, 2020, 'Lukashenko\'s personal rule', '卢卡申科之个人统治',
           'From the referendum of 1996 (D2 a): the appointed parliament, the Union State with Russia (1999), the removal of term limits (2004) and the elections of 2001–2015, until the protests of August 2020.',
           '自1996年公投（D2 a）起：任命制议会，与俄罗斯之联盟国家（1999年），取消任期限制（2004年）与2001—2015年历次选举，至2020年8月抗议止。'),
         P(2020, '', 'Repression after 2020', '2020年后之镇压',
           'From the disputed election and the protests of August 2020: mass repression, the constitution of 2022, Russian forces on its soil and nuclear weapons stationed (2023).',
           '自2020年8月争议选举与抗议起：大规模镇压，2022年宪法，俄军驻其境内与部署核武器（2023年）。')],
   src=W + ';' + HRW_BLR)

# --- Moldova, 1991–
M_EN = ('The Moldavian SSR, renamed the Republic of Moldova (23 May 1991), declared independence on 27 August 1991 under President Mircea Snegur. It lost the left '
        'bank of the Dniester to Transnistria in the war of 1992 (§3.2: territorial loss does not split). The constitution of 29 July 1994 made it a semi-presidential '
        'republic; the amendment of 5 July 2000 had parliament elect the president (from 2001), and direct election returned in 2016 with the parliamentary powers '
        'unchanged. The Gagauz Republic (D3 a: a polity 1991–1995) was reintegrated by the autonomy law of 1994. EU candidate from 2022. ' + T_A[0] + '1991 (the Declaration of Independence).')
M_ZH = ('摩尔达维亚苏维埃社会主义共和国更名摩尔多瓦共和国（1991年5月23日），于1991年8月27日在米尔恰·斯内古尔总统治下宣布独立。1992年战争中失德涅斯特河左岸于德涅斯特河沿岸（§3.2：领土丧失不致分割）。'
        '1994年7月29日宪法定为半总统制共和国；2000年7月5日修宪改由议会选举总统（2001年起），2016年恢复直选而议会制权力不变。加告兹共和国（D3 a：1991—1995年为政权）依1994年自治法重新并入。'
        '2022年起为欧盟候选国。' + T_A[1] + '1991年（《独立宣言》）。')
SPN(MDA, 1, W, M_EN, M_ZH)
rp(MDA, [P(1991, 2001, 'Independence and the Transnistria War', '独立与德涅斯特河沿岸战争',
           'From the declaration of independence (1991): the war of 1992, the constitution of 1994 and the Gagauz autonomy, the economic collapse, until the parliamentary election of 2001.',
           '自宣布独立（1991年）起：1992年战争，1994年宪法与加告兹自治，经济崩溃，至2001年议会选举止。'),
         P(2001, 2009, 'Communist government', '共产党人政府',
           'From the election of 2001: Voronin\'s Party of Communists with a parliamentary majority, the Kozak memorandum (2003) and the 2009 protests, until the Alliance for European Integration (2009).',
           '自2001年选举起：沃罗宁之共产党人党掌议会多数，科扎克备忘录（2003年）与2009年抗议，至欧洲一体化联盟（2009年）止。'),
         P(2009, 2021, 'Pro-European coalitions and the captured state', '亲欧联盟与“被俘获之国家”',
           'From the Alliance for European Integration (2009): acting presidents (2009–2012), the EU association agreement (2014), the bank fraud of 2014 and Plahotniuc\'s rule, until the election of 2021.',
           '自欧洲一体化联盟（2009年）起：代总统（2009—2012年），欧盟联系国协定（2014年），2014年银行欺诈案与普拉霍特纽克之统治，至2021年选举止。'),
         P(2021, '', 'Sandu\'s majority and EU candidacy', '桑杜之多数与欧盟候选国',
           'From the election of 2021: the Party of Action and Solidarity\'s majority, EU candidate status (2022), the referendum of 2024 and the accession talks.',
           '自2021年选举起：行动与团结党之多数，欧盟候选国地位（2022年），2024年公投与入盟谈判。')],
   src=W)

# --- Transnistria, 1991–
X_EN = ('The Pridnestrovian Moldavian SSR was proclaimed on 2 September 1990 by left-bank deputies to stay in the Soviet Union; it declared independence on 25 August 1991 '
        'and became the Pridnestrovian Moldavian Republic (5 November 1991). It held the left bank of the Dniester and Bender after the war of 1992, with the Russian '
        '14th Army (later the Operational Group) and the trilateral peacekeepers of the 1992 agreement. D5 a (the S216 D1 reading): its presidents were local '
        'figures elected in its own elections, and no outsider was installed by Russia, so it passes T3 to the present; Russia\'s weight has fallen since 2022 (Riddle). '
        'Not recognised by any UN member. Presidential election due on 13 December 2026, Krasnoselsky being term-limited (Jamestown). Nominal start: 1990 (the '
        'Pridnestrovian SSR proclaimed within the USSR). ' + T_A[0] + '1991 (the declaration of independence).')
X_ZH = ('德涅斯特河沿岸摩尔达维亚苏维埃社会主义共和国于1990年9月2日由左岸代表宣告成立，以留在苏联；1991年8月25日宣布独立，并成为德涅斯特河沿岸摩尔达维亚共和国（1991年11月5日）。'
        '1992年战争后据有德涅斯特河左岸与本德尔，有俄罗斯第14集团军（后为作战集群）及1992年协议之三方维和部队驻扎。D5 a（S216 D1之解读）：其历任总统为本地人物，经其自身选举产生，'
        '俄罗斯未安插外来者，故至今符合T3；2022年后俄罗斯之影响下降（Riddle）。无联合国会员国承认。2026年12月13日将举行总统选举，克拉斯诺谢利斯基任期届满（詹姆斯敦基金会）。'
        '名义起始：1990年（于苏联内宣告成立之德涅斯特河沿岸苏维埃共和国）。' + T_A[1] + '1991年（独立宣言）。')
SPN(TRN, 1, W + ';' + JT_TRN + ';' + RIDL_TRN, X_EN, X_ZH)
rp(TRN, [P(1991, 1992, 'Independence and the Transnistria War', '独立与德涅斯特河沿岸战争',
           'From the declaration of independence (August 1991): Smirnov\'s arrest and return, the presidency (December 1991) and the war with Moldova, until the ceasefire agreement (July 1992).',
           '自宣布独立（1991年8月）起：斯米尔诺夫被捕与返回，设总统（1991年12月）与对摩尔多瓦之战，至停火协议（1992年7月）止。'),
         P(1992, 2011, 'Smirnov\'s presidency', '斯米尔诺夫总统任期',
           'From the ceasefire (1992): the peacekeeping regime, the Sheriff company, the Kozak memorandum (2003), the referendum of 2006, until the constitutional reform and Shevchuk\'s election (2011).',
           '自停火（1992年）起：维和体制，“警长”公司，科扎克备忘录（2003年），2006年公投，至宪政改革与谢夫丘克当选（2011年）止。'),
         P(2011, '', 'Presidency with a prime minister', '设总理之总统制',
           'From the constitutional reform and the election of 2011: Shevchuk and Krasnoselsky, the war in Ukraine (2022) and the gas crisis of 2025.',
           '自2011年宪政改革与选举起：谢夫丘克与克拉斯诺谢利斯基，乌克兰战争（2022年）与2025年天然气危机。')],
   src=W + ';' + JT_TRN)

# --- adds
I_EN = ('S217 C131 (R6 a). Dzhokhar Dudayev\'s All-National Congress of the Chechen People seized power in Grozny in the Chechen Revolution (September 1991); Dudayev was '
        'elected president on 27 October and decreed independence on 1 November 1991. The republic held Grozny and most of Chechnya until the Russian invasion '
        '(December 1994), kept its forces and territory through the First Chechen War and recaptured Grozny (August 1996), after which the Khasavyurt Accords '
        '(31 August 1996) left it de facto independent (Caucasian Knot). Under Maskhadov (1997) field commanders defied the president and invaded Dagestan (1999); '
        'R6 a keeps one span, the president commanding the main forces (S147 R4). Ends 2000: Russian troops took Grozny (February 2000) and most of the republic; '
        'the government continued in exile (§3.3a) (RFE/RL). Recognised only by Gamsakhurdia\'s government in exile (1992) and the Taliban (2000). ' + T_A[0] + '1991 (the decree of 1 November).')
I_ZH = ('S217 C131（R6 a）。焦哈尔·杜达耶夫之车臣人民全民族大会于车臣革命（1991年9月）中夺取格罗兹尼政权；杜达耶夫于10月27日当选总统，并于1991年11月1日颁令独立。'
        '该共和国据有格罗兹尼与车臣大部至俄军入侵（1994年12月），第一次车臣战争中保有其武装与领土并收复格罗兹尼（1996年8月），其后《哈萨维尤尔特协定》（1996年8月31日）使其事实独立（高加索结）。'
        '马斯哈多夫时期（1997年）诸战地指挥官违抗总统并入侵达吉斯坦（1999年）；R6 a以总统统率主力（S147 R4）保留为一段。2000年终：俄军攻占格罗兹尼（2000年2月）与共和国大部；'
        '政府流亡续存（§3.3a）（自由欧洲电台）。仅获加姆萨胡尔季阿流亡政府（1992年）与塔利班（2000年）承认。' + T_A[1] + '1991年（11月1日之法令）。')
ICH = d.add_polity(fields={'region_id': EE, 'evidence_tier': 'A', 'present_day_codes': 'RUS', 'name_en': 'Chechen Republic of Ichkeria', 'name_zh': '车臣伊奇克里亚共和国',
                           'qualifier_en': '', 'qualifier_zh': '', 'enwiki': 'Chechen Republic of Ichkeria', 'wikidata': 'Q210036',
                           'founder_en': 'Dzhokhar Dudayev', 'founder_zh': '焦哈尔·杜达耶夫'},
                   spans=[SP(1991, 2000, W + ';' + CK_MASK + ';' + RFE_TL, I_EN, I_ZH)],
                   phases=[P(1991, 1994, 'Dudayev\'s republic', '杜达耶夫之共和国',
                             'From the decree of independence (November 1991): the failed state of emergency, the withdrawal of Russian troops (1992), the split with Ingushetia and the opposition backed by Moscow, until the Russian invasion (December 1994).',
                             '自独立法令（1991年11月）起：紧急状态之失败，俄军撤离（1992年），与印古什分立及莫斯科扶植之反对派，至俄军入侵（1994年12月）止。'),
                           P(1994, 1996, 'First Chechen War', '第一次车臣战争',
                             'From the Russian invasion (December 1994): the fall of Grozny (1995), Budyonnovsk, Dudayev\'s death (April 1996) and the recapture of Grozny, until the Khasavyurt Accords (August 1996).',
                             '自俄军入侵（1994年12月）起：格罗兹尼陷落（1995年），布琼诺夫斯克，杜达耶夫之死（1996年4月）与收复格罗兹尼，至《哈萨维尤尔特协定》（1996年8月）止。'),
                           P(1996, 2000, 'De facto independence under Maskhadov', '马斯哈多夫治下之事实独立',
                             'From the Khasavyurt Accords (1996): the Russian withdrawal, Maskhadov\'s election (1997), kidnappings and the field commanders, sharia (1999) and the invasion of Dagestan, until the fall of Grozny (2000).',
                             '自《哈萨维尤尔特协定》（1996年）起：俄军撤离，马斯哈多夫当选（1997年），绑架与诸战地指挥官，沙里亚（1999年）与入侵达吉斯坦，至格罗兹尼陷落（2000年）止。')],
                   ratings={}, source=W + ';' + CK_MASK, reason_en=TAG[0] + 'S217 C131 (R6 a)')
G_EN = ('S217 C129 (test; D3 a). The Congress of People\'s Deputies of the Steppe South proclaimed the Gagauz Republic within the Soviet Union on 19 August 1990, '
        'separate from the Moldavian SSR; Soviet troops prevented Moldovan volunteers from suppressing it. After the Soviet collapse it was a de facto state over the '
        'Gagauz districts around Comrat with its own Supreme Soviet, president (Stepan Topal, elected December 1991), budget and Budjak battalion (Kosienkowski; New '
        'Eastern Europe), though it never declared independence from Moldova. D3 a: it governed a defined territory with its own administration and forces for three '
        'years (S184 R8 a). Ends 1995: the law on the special legal status of Gagauzia (23 December 1994) entered into force on 14 January 1995. Nominal start: 1990 '
        '(the Gagauz Republic proclaimed within the USSR). ' + T_A[0] + '1990 (the proclamation of 19 August).')
G_ZH = ('S217 C129（检验；D3 a）。南部草原人民代表大会于1990年8月19日宣告在苏联内成立加告兹共和国，脱离摩尔达维亚苏维埃社会主义共和国；苏军阻止摩尔多瓦志愿者予以镇压。'
        '苏联解体后，该国为以科姆拉特为中心之加告兹诸区之事实国家，有其最高苏维埃、总统（斯捷潘·托帕尔，1991年12月当选）、预算与布贾克营（科先科夫斯基；《新东欧》），然从未宣布脱离摩尔多瓦独立。'
        'D3 a：其以自有行政与武装治理明确领土达三年（S184 R8 a）。1995年终：《加告兹特殊法律地位法》（1994年12月23日）于1995年1月14日生效。名义起始：1990年（于苏联内宣告成立之加告兹共和国）。'
        + T_A[1] + '1990年（8月19日之宣告）。')
GAG = d.add_polity(fields={'region_id': EE, 'evidence_tier': 'A', 'present_day_codes': 'MDA', 'name_en': 'Gagauz Republic', 'name_zh': '加告兹共和国',
                           'qualifier_en': '', 'qualifier_zh': '', 'enwiki': 'Gagauz Republic', 'wikidata': 'Q2504040',
                           'founder_en': 'Stepan Topal', 'founder_zh': '斯捷潘·托帕尔'},
                   spans=[SP(1991, 1995, W + ';' + KOS_GAG + ';' + NEE_GAG, G_EN, G_ZH, cert='disputed')],
                   phases=[P(1991, 1995, 'De facto Gagauz Republic', '事实上之加告兹共和国',
                             'From the Soviet collapse (December 1991): Topal\'s presidency, the Budjak battalion and the talks with Chișinău, until the autonomy law came into force (January 1995).',
                             '自苏联解体（1991年12月）起：托帕尔总统任期，布贾克营与对基希讷乌之谈判，至自治法生效（1995年1月）止。')],
                   ratings={}, source=W + ';' + KOS_GAG, reason_en=TAG[0] + 'S217 C129 test (D3 a: a polity 1991–1995)')
ADDS = [ICH, GAG]
assert ADDS == ['P02026', 'P02027'], ADDS
ALL = LEG + ADDS

# ------------------------------------------------------------------ 2. names
NAMES = [(USSR, 'official', 'Union of Soviet Socialist Republics', '苏维埃社会主义共和国联盟', '', '', W, 'Soyuz Sovetskikh Sotsialisticheskikh Respublik (SSSR)', '俄文全称（СССР）'),
         (USSR, 'historiographic', 'Soviet Union', '苏联', '', '', W, 'Usual short name', '通用简称'),
         (UKR, 'official', 'Ukraine', '乌克兰', '1991', '', W, 'Ukraina; the constitution gives no longer form', '乌克兰语Україна；宪法无长式国名'),
         (MDA, 'official', 'Republic of Moldova', '摩尔多瓦共和国', '1991', '', W, 'Republica Moldova', '罗马尼亚语国名'),
         (TRN, 'official', 'Pridnestrovian Moldavian Republic', '德涅斯特河沿岸摩尔达维亚共和国', '1991', '', W, 'Pridnestrovskaya Moldavskaya Respublika (PMR), from 5 November 1991', '俄文国名（ПМР），1991年11月5日起'),
         (ICH, 'alternative', 'Chechen Republic', '车臣共和国', '1991', '1994', W, 'Its name until the constitution of March 1992 and in common use; "Ichkeria" was added in January 1994', '1992年3月宪法前之名称，亦为通称；1994年1月始加“伊奇克里亚”'),
         (GAG, 'alternative', 'Gagauz Yeri', '加告兹耶里', '', '', W, '"Gagauz land", the autonomy\'s name after 1994; Gagauz Respublikası', '“加告兹之地”，1994年后自治区之名；加告兹语国名')]
for pid, typ, en, zh, s, e, src, nen, nzh in NAMES:
    if any(r['polity_id'] == pid and r['name_type'] == typ and r['name_en'] == en for r in d.t['polity_names']):
        continue
    d.add_name(pid, typ, en, zh, start=s, end=e, source=src, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. RULERS
USED, DROP = set(), set()
LEG_RIDS = {r['ruler_id'] for pid in LEG for r in d.rulers(pid)}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='head_of_government', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='',
      src=W, lst=('enwiki', '英文维基'), acting='false'):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp, end_precision=ep if e != '' else '',
             is_acting=acting, alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid, row(rid)['polity_id'])
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
HS, HG, PL = 'head_of_state', 'head_of_government', 'party_leader'
PM, PRES, CSC, CSS = 'title.prime_minister', 'title.president', 'title.chairman_of_the_supreme_council', 'title.chairman_of_the_supreme_soviet'
GS, FS = 'title.general_secretary_of_cpsu', 'title.first_secretary_of_cpsu'
CEC, CPS, CPC, CCM = ('title.chairman_of_the_central_executive_committee', 'title.chairman_of_the_presidium_of_the_supreme_soviet',
                      'title.chairman_of_the_council_of_peoples_commissars', 'title.chairman_of_the_council_of_ministers')
T = 'true'

# --- USSR (enwiki "List of leaders of the Soviet Union", "List of heads of state of the Soviet Union", "Premier of the Soviet Union")
LU = ('enwiki "List of leaders of the Soviet Union", "List of heads of state of the Soviet Union", "Premier of the Soviet Union"', '英文维基“苏联领导人列表”“苏联国家元首列表”“苏联部长会议主席”')
# party leaders
R(USSR, 'R020079', 'Joseph Stalin', '约瑟夫·斯大林', 1922, 1953, GS, PL, lst=LU, x_en='General Secretary from 3 April 1922 (before the Union Treaty); leader of the party after Lenin\'s death (1924); the office was abolished in October 1952 and he remained the senior secretary until his death (5 March 1953)', x_zh='自1922年4月3日任总书记（联盟条约之前）；列宁去世（1924年）后为党之领袖；1952年10月该职撤销，仍为首席书记至去世（1953年3月5日）')
R(USSR, 'R020083', 'Nikita Khrushchev', '尼基塔·赫鲁晓夫', 1953, 1964, FS, PL, lst=LU, x_en='head of the Secretariat from 14 March 1953, First Secretary from 7 September 1953 to his removal (14 October 1964)', x_zh='自1953年3月14日主持书记处，1953年9月7日任第一书记，至被解职（1964年10月14日）')
R(USSR, '', 'Leonid Brezhnev', '列昂尼德·勃列日涅夫', 1964, 1966, FS, PL, lst=LU, x_en='First Secretary from 14 October 1964; the title became General Secretary on 8 April 1966', x_zh='自1964年10月14日任第一书记；1966年4月8日职称改为总书记')
R(USSR, 'R020086', 'Leonid Brezhnev', '列昂尼德·勃列日涅夫', 1966, 1982, GS, PL, lst=LU, x_en='General Secretary from 8 April 1966 to his death (10 November 1982)', x_zh='自1966年4月8日任总书记，至去世（1982年11月10日）')
R(USSR, 'R020090', 'Yuri Andropov', '尤里·安德罗波夫', 1982, 1984, GS, PL, lst=LU, x_en='12 November 1982 – 9 February 1984 (died)', x_zh='1982年11月12日—1984年2月9日（去世）')
R(USSR, 'R020093', 'Konstantin Chernenko', '康斯坦丁·契尔年科', 1984, 1985, GS, PL, lst=LU, x_en='13 February 1984 – 10 March 1985 (died)', x_zh='1984年2月13日—1985年3月10日（去世）')
R(USSR, 'R020097', 'Mikhail Gorbachev', '米哈伊尔·戈尔巴乔夫', 1985, 1991, GS, PL, lst=LU, x_en='11 March 1985 – 24 August 1991 (resigned after the August coup; Vladimir Ivashko acted for five days)', x_zh='1985年3月11日—1991年8月24日（八月政变后辞职；弗拉基米尔·伊瓦什科代理五日）')
# heads of state
for rid, en, zh, s, e, t, xe, xz, act in [
        ('R020078', 'Mikhail Kalinin', '米哈伊尔·加里宁', 1922, 1938, CEC, 'chairman of the Central Executive Committee of the USSR from 30 December 1922 to 12 January 1938 (one of its rotating chairmen, the senior and the head of state by convention)', '1922年12月30日至1938年1月12日任苏联中央执行委员会主席（轮值主席之一，按惯例为首席及国家元首）', 'false'),
        ('R020080', 'Mikhail Kalinin', '米哈伊尔·加里宁', 1938, 1946, CPS, '17 January 1938 – 19 March 1946', '1938年1月17日—1946年3月19日', 'false'),
        ('R020081', 'Nikolai Shvernik', '尼古拉·什韦尔尼克', 1946, 1953, CPS, '19 March 1946 – 15 March 1953', '1946年3月19日—1953年3月15日', 'false'),
        ('R020082', 'Kliment Voroshilov', '克利缅特·伏罗希洛夫', 1953, 1960, CPS, '15 March 1953 – 7 May 1960', '1953年3月15日—1960年5月7日', 'false'),
        ('R020084', 'Leonid Brezhnev', '列昂尼德·勃列日涅夫', 1960, 1964, CPS, '7 May 1960 – 15 July 1964', '1960年5月7日—1964年7月15日', 'false'),
        ('R020085', 'Anastas Mikoyan', '阿纳斯塔斯·米高扬', 1964, 1965, CPS, '15 July 1964 – 9 December 1965', '1964年7月15日—1965年12月9日', 'false'),
        ('R020087', 'Nikolai Podgorny', '尼古拉·波德戈尔内', 1965, 1977, CPS, '9 December 1965 – 16 June 1977', '1965年12月9日—1977年6月16日', 'false'),
        ('R020088', 'Leonid Brezhnev', '列昂尼德·勃列日涅夫', 1977, 1982, CPS, '16 June 1977 – 10 November 1982 (died)', '1977年6月16日—1982年11月10日（去世）', 'false'),
        ('R020089', 'Vasily Kuznetsov', '瓦西里·库兹涅佐夫', 1982, 1983, CPS, 'acting, as First Deputy Chairman, 10 November 1982 – 16 June 1983', '以第一副主席代理，1982年11月10日—1983年6月16日', T),
        ('R020091', 'Yuri Andropov', '尤里·安德罗波夫', 1983, 1984, CPS, '16 June 1983 – 9 February 1984 (died)', '1983年6月16日—1984年2月9日（去世）', 'false'),
        ('R020092', 'Vasily Kuznetsov', '瓦西里·库兹涅佐夫', 1984, 1984, CPS, 'acting, 9 February – 11 April 1984', '代理，1984年2月9日—4月11日', T),
        ('R020094', 'Konstantin Chernenko', '康斯坦丁·契尔年科', 1984, 1985, CPS, '11 April 1984 – 10 March 1985 (died)', '1984年4月11日—1985年3月10日（去世）', 'false'),
        ('R020095', 'Vasily Kuznetsov', '瓦西里·库兹涅佐夫', 1985, 1985, CPS, 'acting, 10 March – 27 July 1985', '代理，1985年3月10日—7月27日', T),
        ('R020096', 'Andrei Gromyko', '安德烈·葛罗米柯', 1985, 1988, CPS, '27 July 1985 – 1 October 1988', '1985年7月27日—1988年10月1日', 'false'),
        ('R020098', 'Mikhail Gorbachev', '米哈伊尔·戈尔巴乔夫', 1988, 1989, CPS, '1 October 1988 – 25 May 1989', '1988年10月1日—1989年5月25日', 'false'),
        ('', 'Mikhail Gorbachev', '米哈伊尔·戈尔巴乔夫', 1989, 1990, CSS, 'Chairman of the Supreme Soviet elected by the Congress of People\'s Deputies, 25 May 1989 – 15 March 1990', '人民代表大会选出之最高苏维埃主席，1989年5月25日—1990年3月15日', 'false'),
        ('R020099', 'Mikhail Gorbachev', '米哈伊尔·戈尔巴乔夫', 1990, 1991, PRES, 'President of the Soviet Union, 15 March 1990 – 25 December 1991; Gennady Yanayev claimed the office during the coup (19–21 August 1991)', '苏联总统，1990年3月15日—1991年12月25日；政变期间（1991年8月19—21日）根纳季·亚纳耶夫自称代总统', 'false')]:
    R(USSR, rid, en, zh, s, e, t, HS, lst=LU, x_en=xe, x_zh=xz, acting=act)
# heads of government
for rid, en, zh, s, e, t, xe, xz in [
        ('R020077', 'Vladimir Lenin', '弗拉基米尔·列宁', 1923, 1924, CPC, 'Chairman of the Council of People\'s Commissars of the USSR from 6 July 1923 to his death (21 January 1924); incapacitated by strokes from March 1923; the RSFSR\'s Sovnarkom acted for the Union before July 1923', '自1923年7月6日任苏联人民委员会主席，至去世（1924年1月21日）；1923年3月起因中风失能；1923年7月前由俄罗斯联邦人民委员会代行联盟职能'),
        ('', 'Alexei Rykov', '阿列克谢·李可夫', 1924, 1930, CPC, '2 February 1924 – 19 December 1930', '1924年2月2日—1930年12月19日'),
        ('', 'Vyacheslav Molotov', '维亚切斯拉夫·莫洛托夫', 1930, 1941, CPC, '19 December 1930 – 6 May 1941', '1930年12月19日—1941年5月6日'),
        ('', 'Joseph Stalin', '约瑟夫·斯大林', 1941, 1946, CPC, '6 May 1941 – 15 March 1946, when the Council of People\'s Commissars became the Council of Ministers', '1941年5月6日—1946年3月15日，是日人民委员会改称部长会议'),
        ('', 'Joseph Stalin', '约瑟夫·斯大林', 1946, 1953, CCM, '15 March 1946 – 5 March 1953 (died)', '1946年3月15日—1953年3月5日（去世）'),
        ('', 'Georgy Malenkov', '格奥尔吉·马林科夫', 1953, 1955, CCM, '5 March 1953 – 8 February 1955; also senior party secretary for nine days (5–14 March 1953)', '1953年3月5日—1955年2月8日；亦曾任首席书记九日（1953年3月5—14日）'),
        ('', 'Nikolai Bulganin', '尼古拉·布尔加宁', 1955, 1958, CCM, '8 February 1955 – 27 March 1958', '1955年2月8日—1958年3月27日'),
        ('', 'Nikita Khrushchev', '尼基塔·赫鲁晓夫', 1958, 1964, CCM, '27 March 1958 – 15 October 1964', '1958年3月27日—1964年10月15日'),
        ('', 'Alexei Kosygin', '阿列克谢·柯西金', 1964, 1980, CCM, '15 October 1964 – 23 October 1980', '1964年10月15日—1980年10月23日'),
        ('', 'Nikolai Tikhonov', '尼古拉·吉洪诺夫', 1980, 1985, CCM, '23 October 1980 – 27 September 1985', '1980年10月23日—1985年9月27日'),
        ('', 'Nikolai Ryzhkov', '尼古拉·雷日科夫', 1985, 1991, CCM, '27 September 1985 – 14 January 1991', '1985年9月27日—1991年1月14日'),
        ('', 'Valentin Pavlov', '瓦连京·帕夫洛夫', 1991, 1991, PM, 'Prime Minister of the Soviet Union (Cabinet of Ministers), 14 January – 22 August 1991, arrested after the coup; formally dismissed 28 August', '苏联总理（内阁），1991年1月14日—8月22日，政变后被捕；8月28日正式免职'),
        ('', 'Ivan Silayev', '伊万·西拉耶夫', 1991, 1991, 'title.chairman_of_the_inter_republican_economic_committee', 'head of the committees that ran the Soviet economy in place of a cabinet, 28 August – 25 December 1991 (Committee for the Operational Management of the National Economy, then the Inter-Republican and Inter-State Economic Committee)', '1991年8月28日—12月25日主持代行内阁管理苏联经济之委员会（国民经济业务管理委员会，后为共和国间及国家间经济委员会）')]:
    R(USSR, rid, en, zh, s, e, t, HG, lst=LU, x_en=xe, x_zh=xz)

# --- Russian Federation (enwiki "President of Russia"; president-parliamentary to 2000 and personalist after (D1 a): the president only, A.3)
LR = ('enwiki "President of Russia"', '英文维基“俄罗斯总统”')
R(RUS, 'R023259', 'Boris Yeltsin', '鲍里斯·叶利钦', 1991, 1999, PRES, HS, lst=LR, x_en='President of the RSFSR from 10 July 1991, of the Russian Federation from its independence (December 1991) to his resignation (31 December 1999); also head of government to June 1992', x_zh='自1991年7月10日任俄罗斯苏维埃联邦社会主义共和国总统，俄罗斯联邦独立（1991年12月）后续任至辞职（1999年12月31日）；1992年6月前兼政府首脑')
R(RUS, '', 'Vladimir Putin', '弗拉基米尔·普京', 1999, 2000, PRES, HS, lst=LR, acting=T, x_en='acting president as prime minister, 31 December 1999 – 7 May 2000', x_zh='以总理代理总统，1999年12月31日—2000年5月7日')
R(RUS, 'R023260', 'Vladimir Putin', '弗拉基米尔·普京', 2000, 2008, PRES, HS, lst=LR, x_en='7 May 2000 – 7 May 2008', x_zh='2000年5月7日—2008年5月7日')
R(RUS, 'R023261', 'Dmitry Medvedev', '德米特里·梅德韦杰夫', 2008, 2012, PRES, HS, lst=LR, x_en='7 May 2008 – 7 May 2012; Putin was prime minister and kept the dominant role in the tandem', x_zh='2008年5月7日—2012年5月7日；普京任总理，于“双头”中仍居主导')
R(RUS, 'R023262', 'Vladimir Putin', '弗拉基米尔·普京', 2012, '', PRES, HS, lst=LR, x_en='from 7 May 2012 (re-elected 2018 and 2024; the amendments of 2020 reset his term count)', x_zh='2012年5月7日起（2018与2024年连任；2020年修宪重置其任期计数）')

# --- Ukraine (enwiki "List of presidents of Ukraine", "List of prime ministers of Ukraine"; prime ministers only in the premier-presidential periods, A.3)
LK = ('enwiki "List of presidents of Ukraine"', '英文维基“乌克兰总统列表”')
LKP = ('enwiki "List of prime ministers of Ukraine"', '英文维基“乌克兰总理列表”')
R(UKR, '', 'Leonid Kravchuk', '列昂尼德·克拉夫丘克', 1991, 1991, 'title.chairman_of_the_verkhovna_rada', HS, lst=LK, x_en='Chairman of the Verkhovna Rada (from 1990) and head of state from the declaration of independence (24 August 1991) until he took office as president (5 December 1991)', x_zh='最高拉达主席（1990年起），自宣布独立（1991年8月24日）至就任总统（1991年12月5日）为国家元首')
for rid, en, zh, s, e, xe, xz, act in [
        ('R023180', 'Leonid Kravchuk', '列昂尼德·克拉夫丘克', 1991, 1994, '5 December 1991 – 19 July 1994', '1991年12月5日—1994年7月19日', 'false'),
        ('R023181', 'Leonid Kuchma', '列昂尼德·库奇马', 1994, 2005, '19 July 1994 – 23 January 2005', '1994年7月19日—2005年1月23日', 'false'),
        ('R023182', 'Viktor Yushchenko', '维克托·尤先科', 2005, 2010, '23 January 2005 – 25 February 2010', '2005年1月23日—2010年2月25日', 'false'),
        ('R023183', 'Viktor Yanukovych', '维克托·亚努科维奇', 2010, 2014, '25 February 2010 – 22 February 2014 (removed by the Verkhovna Rada after his flight)', '2010年2月25日—2014年2月22日（出逃后为最高拉达解职）', 'false'),
        ('R023184', 'Oleksandr Turchynov', '奥列克桑德尔·图尔奇诺夫', 2014, 2014, 'acting, as Chairman of the Verkhovna Rada, 23 February – 7 June 2014', '以最高拉达主席代理，2014年2月23日—6月7日', T),
        ('R023185', 'Petro Poroshenko', '彼得罗·波罗申科', 2014, 2019, '7 June 2014 – 20 May 2019', '2014年6月7日—2019年5月20日', 'false'),
        ('R023186', 'Volodymyr Zelenskyy', '弗拉基米尔·泽连斯基', 2019, '', 'from 20 May 2019; elections suspended under martial law since 2022', '2019年5月20日起；2022年起因战时状态暂停选举', 'false')]:
    R(UKR, rid, en, zh, s, e, PRES, HS, lst=LK, x_en=xe, x_zh=xz, acting=act)
for en, zh, s, e, xe, xz, src in [
        ('Yuriy Yekhanurov', '尤里·叶哈努罗夫', 2006, 2006, 'prime minister from 8 September 2005 to 4 August 2006; listed from 1 January 2006, when the 2004 amendments took effect', '2005年9月8日至2006年8月4日任总理；自2004年修宪生效之2006年1月1日起列入', W),
        ('Viktor Yanukovych', '维克托·亚努科维奇', 2006, 2007, '4 August 2006 – 18 December 2007 (his second premiership)', '2006年8月4日—2007年12月18日（第二次任总理）', W),
        ('Yulia Tymoshenko', '尤利娅·季莫申科', 2007, 2010, '18 December 2007 – 4 March 2010 (her second premiership)', '2007年12月18日—2010年3月4日（第二次任总理）', W),
        ('Mykola Azarov', '米科拉·阿扎罗夫', 2010, 2010, 'prime minister from 11 March 2010 to 28 January 2014; listed until the Constitutional Court restored the 1996 text (30 September 2010)', '2010年3月11日至2014年1月28日任总理；列至宪法法院恢复1996年文本（2010年9月30日）', W + ';' + KHPG_CCU),
        ('Arseniy Yatsenyuk', '阿尔谢尼·亚采纽克', 2014, 2016, '27 February 2014 – 14 April 2016', '2014年2月27日—2016年4月14日', W),
        ('Volodymyr Groysman', '弗拉基米尔·格罗伊斯曼', 2016, 2019, '14 April 2016 – 29 August 2019', '2016年4月14日—2019年8月29日', W),
        ('Oleksiy Honcharuk', '奥列克西·贡恰鲁克', 2019, 2020, '29 August 2019 – 4 March 2020', '2019年8月29日—2020年3月4日', W),
        ('Denys Shmyhal', '杰尼斯·什米加尔', 2020, 2025, '4 March 2020 – 17 July 2025', '2020年3月4日—2025年7月17日', W),
        ('Yulia Svyrydenko', '尤利娅·斯维里坚科', 2025, 2026, '17 July 2025 – 16 July 2026 (resignation accepted on 14 July 2026)', '2025年7月17日—2026年7月16日（2026年7月14日辞职获准）', W + ';' + KMU_KOR),
        ('Serhii Koretskyi', '谢尔盖·科列茨基', 2026, '', 'from 16 July 2026, appointed by 289 votes on Zelenskyy\'s nomination; formerly head of Naftogaz', '2026年7月16日起，经泽连斯基提名以289票任命；原为乌克兰国家石油天然气公司负责人', W + ';' + KMU_KOR + ';' + AP_KOR)]:
    R(UKR, '', en, zh, s, e, PM, HG, lst=LKP, x_en=xe, x_zh=xz, src=src)

# --- Belarus (enwiki "Supreme Council of Belarus", "List of prime ministers of Belarus", "President of Belarus"; the president only from 1994, A.3)
LB = ('enwiki "Supreme Council of Belarus", "List of prime ministers of Belarus", "President of Belarus"', '英文维基“白俄罗斯最高委员会”“白俄罗斯总理列表”“白俄罗斯总统”')
R(BLR, 'R023015', 'Stanislav Shushkevich', '斯坦尼斯拉夫·舒什克维奇', 1991, 1994, CSC, HS, lst=LB, x_en='acting chairman from 25 August 1991, when Nikolai Dementei resigned, elected 18 September 1991; to 26 January 1994 (Vyacheslav Kuznetsov acted for two days)', x_zh='自尼古拉·杰缅捷伊辞职之1991年8月25日代理主席，1991年9月18日当选；至1994年1月26日（维亚切斯拉夫·库兹涅佐夫代理两日）')
R(BLR, 'R023017', 'Myechyslaw Hryb', '米奇斯瓦夫·赫雷布', 1994, 1994, CSC, HS, lst=LB, x_en='head of state from 28 January to 20 July 1994, when the presidency began; chairman of the Supreme Council to 1996', x_zh='1994年1月28日至7月20日设总统时为国家元首；任最高委员会主席至1996年')
R(BLR, 'R023016', 'Vyacheslav Kebich', '维亚切斯拉夫·克比奇', 1991, 1994, 'title.chairman_of_the_council_of_ministers', HG, lst=LB, x_en='Chairman of the Council of Ministers of the Byelorussian SSR from 7 April 1990 and of the Republic of Belarus to 21 July 1994; not listed after the presidency began (A.3)', x_zh='自1990年4月7日任白俄罗斯苏维埃社会主义共和国部长会议主席，续任白俄罗斯共和国至1994年7月21日；设总统后不列（A.3）')
R(BLR, 'R023018', 'Alexander Lukashenko', '亚历山大·卢卡申科', 1994, '', PRES, HS, lst=LB, x_en='from 20 July 1994; re-elected in 2001, 2006, 2010, 2015, 2020 and 2025 in elections not recognised as free', x_zh='1994年7月20日起；2001、2006、2010、2015、2020与2025年连任，选举未被认可为自由')

# --- Moldova (enwiki "President of Moldova", "Prime Minister of Moldova"; premier-presidential and parliamentary: president + head of government)
LM = ('enwiki "President of Moldova", "Prime Minister of Moldova"', '英文维基“摩尔多瓦总统”“摩尔多瓦总理”')
for rid, en, zh, s, e, xe, xz, act in [
        ('R023084', 'Mircea Snegur', '米尔恰·斯内古尔', 1991, 1997, 'President from 3 September 1990 (elected by parliament; by popular vote on 8 December 1991) to 15 January 1997', '1990年9月3日起任总统（议会选举；1991年12月8日民选）至1997年1月15日', 'false'),
        ('R023087', 'Petru Lucinschi', '彼得鲁·卢钦斯基', 1997, 2001, '15 January 1997 – 7 April 2001', '1997年1月15日—2001年4月7日', 'false'),
        ('R023091', 'Vladimir Voronin', '弗拉基米尔·沃罗宁', 2001, 2009, '7 April 2001 – 11 September 2009, elected by parliament', '2001年4月7日—2009年9月11日，由议会选举', 'false'),
        ('R023093', 'Mihai Ghimpu', '米哈伊·吉姆普', 2009, 2010, 'acting, as President of the Parliament, 11 September 2009 – 28 December 2010 (Vlad Filat then acted for two days)', '以议会议长代理，2009年9月11日—2010年12月28日（其后弗拉德·菲拉特代理两日）', T),
        ('R023095', 'Marian Lupu', '马里安·卢普', 2010, 2012, 'acting, as President of the Parliament, 30 December 2010 – 23 March 2012', '以议会议长代理，2010年12月30日—2012年3月23日', T),
        ('R023096', 'Nicolae Timofti', '尼古拉·蒂莫夫蒂', 2012, 2016, '23 March 2012 – 23 December 2016', '2012年3月23日—2016年12月23日', 'false'),
        ('R023103', 'Igor Dodon', '伊戈尔·多东', 2016, 2020, '23 December 2016 – 24 December 2020 (temporarily suspended several times by the Constitutional Court in 2017–2019)', '2016年12月23日—2020年12月24日（2017—2019年数度被宪法法院暂时停职）', 'false'),
        ('R023107', 'Maia Sandu', '玛雅·桑杜', 2020, '', 'from 24 December 2020; re-elected in 2024', '2020年12月24日起；2024年连任', 'false')]:
    R(MDA, rid, en, zh, s, e, PRES, HS, lst=LM, x_en=xe, x_zh=xz, acting=act)
for rid, en, zh, s, e, xe, xz, act in [
        ('R023083', 'Valeriu Muravschi', '瓦列里乌·穆拉夫斯基', 1991, 1992, 'prime minister from 28 May 1991 (of the Moldavian SSR) to 1 July 1992', '1991年5月28日起任总理（摩尔达维亚苏维埃社会主义共和国时期）至1992年7月1日', 'false'),
        ('R023085', 'Andrei Sangheli', '安德烈·桑盖利', 1992, 1997, '1 July 1992 – 24 January 1997', '1992年7月1日—1997年1月24日', 'false'),
        ('R023086', 'Ion Ciubuc', '扬·丘布克', 1997, 1999, '24 January 1997 – 1 February 1999', '1997年1月24日—1999年2月1日', 'false'),
        ('R023088', 'Ion Sturza', '扬·斯图尔扎', 1999, 1999, 'acting from 19 February 1999, prime minister 12 March – 21 December 1999', '1999年2月19日起代理，1999年3月12日—12月21日任总理', 'false'),
        ('R023089', 'Dumitru Braghiș', '杜米特鲁·布拉吉什', 1999, 2001, '21 December 1999 – 19 April 2001', '1999年12月21日—2001年4月19日', 'false'),
        ('R023090', 'Vasile Tarlev', '瓦西列·塔尔列夫', 2001, 2008, '19 April 2001 – 31 March 2008', '2001年4月19日—2008年3月31日', 'false'),
        ('R023092', 'Zinaida Greceanîi', '泽纳伊达·格雷恰内伊', 2008, 2009, '31 March 2008 – 14 September 2009 (Vitalie Pîrlog acted for eleven days)', '2008年3月31日—2009年9月14日（维塔利·珀尔洛格代理十一日）', 'false'),
        ('R023094', 'Vlad Filat', '弗拉德·菲拉特', 2009, 2013, '25 September 2009 – 25 April 2013', '2009年9月25日—2013年4月25日', 'false'),
        ('R023097', 'Iurie Leancă', '尤里·利安卡', 2013, 2015, 'acting from 25 April 2013, prime minister 30 May 2013 – 18 February 2015', '2013年4月25日起代理，2013年5月30日—2015年2月18日任总理', 'false'),
        ('R023098', 'Chiril Gaburici', '基里尔·加布里奇', 2015, 2015, '18 February – 22 June 2015', '2015年2月18日—6月22日', 'false'),
        ('R023099', 'Natalia Gherman', '纳塔利娅·格尔曼', 2015, 2015, 'acting, 22 June – 30 July 2015', '代理，2015年6月22日—7月30日', T),
        ('R023100', 'Valeriu Streleț', '瓦列里乌·斯特雷列茨', 2015, 2015, '30 July – 30 October 2015', '2015年7月30日—10月30日', 'false'),
        ('R023101', 'Gheorghe Brega', '格奥尔基·布雷加', 2015, 2016, 'acting, 30 October 2015 – 20 January 2016', '代理，2015年10月30日—2016年1月20日', T),
        ('R023102', 'Pavel Filip', '帕维尔·菲利普', 2016, 2019, '20 January 2016 – 8 June 2019 (contested during the constitutional crisis of June 2019)', '2016年1月20日—2019年6月8日（2019年6月宪政危机中有争议）', 'false'),
        ('R023104', 'Maia Sandu', '玛雅·桑杜', 2019, 2019, '8 June – 14 November 2019', '2019年6月8日—11月14日', 'false'),
        ('R023105', 'Ion Chicu', '扬·基库', 2019, 2020, '14 November 2019 – 31 December 2020', '2019年11月14日—2020年12月31日', 'false'),
        ('R023106', 'Aureliu Ciocoi', '奥雷利乌·乔科伊', 2020, 2021, 'acting, 31 December 2020 – 6 August 2021', '代理，2020年12月31日—2021年8月6日', T),
        ('R023108', 'Natalia Gavrilița', '纳塔利娅·加夫里利察', 2021, 2023, '6 August 2021 – 16 February 2023', '2021年8月6日—2023年2月16日', 'false'),
        ('R023109', 'Dorin Recean', '多林·雷琴', 2023, 2025, '16 February 2023 – 1 November 2025', '2023年2月16日—2025年11月1日', 'false'),
        ('R023110', 'Alexandru Munteanu', '亚历山德鲁·蒙特亚努', 2025, 2026, '1 November 2025 – 8 July 2026 (Eugen Osmochescu then acted for two weeks)', '2025年11月1日—2026年7月8日（其后欧根·奥斯莫切斯库代理两周）', 'false'),
        ('R024185', 'Vasile Tofan', '瓦西列·托凡', 2026, '', 'from 22 July 2026', '2026年7月22日起', 'false')]:
    R(MDA, rid, en, zh, s, e, PM, HG, lst=LM, x_en=xe, x_zh=xz, acting=act)

# --- Transnistria (enwiki "President of Transnistria"; presidential, from 2011 president-parliamentary: the president only, A.3)
LX = ('enwiki "President of Transnistria"', '英文维基“德涅斯特河沿岸总统”')
R(TRN, '', 'Igor Smirnov', '伊戈尔·斯米尔诺夫', 1991, 1991, 'title.chairman_of_the_republic', HS, lst=LX, x_en='Chairman of the Republic from 29 November 1990; arrested in Ukraine on 29 August 1991 and freed on 1 October; president from 3 December 1991', x_zh='自1990年11月29日任共和国主席；1991年8月29日于乌克兰被捕，10月1日获释；1991年12月3日起任总统')
R(TRN, '', 'Andrey Manoylov', '安德烈·马诺伊洛夫', 1991, 1991, 'title.chairman_of_the_republic', HS, lst=LX, acting=T, x_en='acting chairman during Smirnov\'s arrest, 29 August – 1 October 1991', x_zh='斯米尔诺夫被捕期间代理主席，1991年8月29日—10月1日')
R(TRN, 'R022979', 'Igor Smirnov', '伊戈尔·斯米尔诺夫', 1991, 2011, PRES, HS, lst=LX, x_en='3 December 1991 – 30 December 2011 (re-elected 1996, 2001, 2006; defeated in 2011)', x_zh='1991年12月3日—2011年12月30日（1996、2001、2006年连任；2011年落选）')
R(TRN, 'R022980', 'Yevgeny Shevchuk', '叶夫根尼·谢夫丘克', 2011, 2016, PRES, HS, lst=LX, x_en='30 December 2011 – 16 December 2016', x_zh='2011年12月30日—2016年12月16日')
R(TRN, 'R022981', 'Vadim Krasnoselsky', '瓦季姆·克拉斯诺谢利斯基', 2016, '', PRES, HS, lst=LX, src=W + ';' + JT_TRN + ';' + KI_TRN, x_en='from 16 December 2016 (re-elected 2021); term-limited, the election of his successor due on 13 December 2026', x_zh='2016年12月16日起（2021年连任）；任期届满，继任者选举定于2026年12月13日')

# --- Ichkeria (enwiki "President of Ichkeria"; Caucasian Knot)
LI = ('enwiki "President of Ichkeria"', '英文维基“伊奇克里亚总统”')
R(ICH, '', 'Dzhokhar Dudayev', '焦哈尔·杜达耶夫', 1991, 1996, PRES, HS, lst=LI, x_en='elected 27 October 1991, inaugurated 9 November 1991; killed by a Russian missile on 21 April 1996', x_zh='1991年10月27日当选，11月9日就职；1996年4月21日为俄军导弹所杀')
R(ICH, '', 'Zelimkhan Yandarbiyev', '泽利姆汗·扬达尔比耶夫', 1996, 1997, PRES, HS, lst=LI, acting=T, x_en='acting, as vice-president, 21 April 1996 – 12 February 1997', x_zh='以副总统代理，1996年4月21日—1997年2月12日')
R(ICH, '', 'Aslan Maskhadov', '阿斯兰·马斯哈多夫', 1997, 2000, PRES, HS, lst=LI, src=W + ';' + CK_MASK, x_en='elected 26 January 1997 (59.1 per cent), inaugurated 12 February 1997; president in exile after the fall of Grozny (2000) until his death (2005)', x_zh='1997年1月26日当选（59.1%），2月12日就职；格罗兹尼陷落（2000年）后为流亡总统至去世（2005年）')

# --- Gagauz Republic (enwiki "Stepan Topal", "Gagauz Republic")
R(GAG, '', 'Stepan Topal', '斯捷潘·托帕尔', 1991, 1995, PRES, HS, lst=('enwiki "Stepan Topal", "Gagauz Republic"', '英文维基“斯捷潘·托帕尔”“加告兹共和国”'), src=W + ';' + NEE_GAG,
  x_en='chairman of the Supreme Soviet from 31 October 1990, president from 1 December 1991; governor (başkan) of the autonomy after 1995', x_zh='1990年10月31日起任最高苏维埃主席，1991年12月1日起任总统；1995年后为自治区行政长官（巴什坎）')

LEFT = LEG_RIDS - USED - DROP
assert not LEFT, sorted(LEFT)

# ------------------------------------------------------------------ 4. attributes (§7): legacy undated rows replaced by dated rows over each whole polity
for pid in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
F = 'false'
def att(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def spans_of(pid):
    return [(int(s['start']), int(s['end']) if s['end'] else None) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def A(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    first = True
    for a, b in spans_of(pid):
        lo = max(a, s or a)
        hi = (min(b, e) if e else b) if b is not None else (e or None)
        if hi is None or lo <= hi:
            att(pid, attr, val, role, lo, '' if hi is None else hi, primary if first else F, nen, nzh, cert, src)
            first = False
SEMI = 'gov.rep.semi_presidential'
PERS = 'gov.personalist'   # D1 a (Russia from 2000), D2 a (Belarus from 1996)
# USSR
A(USSR, 'government_type', 'gov.party.communist', '', 0, 0, T, 'One-party state of the Communist Party (VKP(b), from 1952 the CPSU); the party\'s monopoly was repealed in March 1990, but it held the government until the August coup of 1991', '共产党（联共（布），1952年起苏共）之一党制国家；1990年3月废除其垄断地位，然至1991年八月政变仍掌政府', src=W + ';' + BRIT_USSR_END)
A(USSR, 'ideology', 'ideo.marxism_leninism', 'official', 0, 0, T, 'Marxism–Leninism, with Stalin\'s "socialism in one country"', '马克思列宁主义，及斯大林之“一国社会主义”')
A(USSR, 'language', 'lang.russian', 'official', 0, 0, T, 'Russian, the language of the union administration (declared the official language of the USSR by the law of 24 April 1990); the republics\' languages at their level', '俄语，联盟行政之语言（1990年4月24日法律定为苏联官方语言）；各共和国语言用于其本级')
A(USSR, 'ethnic_group', 'eth.russian', 'ruling', 0, 0, T, 'Russians, 50.8 per cent in 1989 (58 per cent in 1926)', '俄罗斯人，1989年占50.8%（1926年占58%）')
A(USSR, 'ethnic_group', 'eth.ukrainian', 'minor', 0, 0, F, 'Ukrainians, 15.5 per cent in 1989', '乌克兰人，1989年占15.5%')
A(USSR, 'capital', 'place.moscow', 'seat', 0, 0, T, 'Moscow', '莫斯科')
# Russian Federation
A(RUS, 'government_type', SEMI, '', 0, 2000, T, 'President-parliamentary: the elected president appoints and dismisses the government (to 1993 beside the Congress of People\'s Deputies; then the constitution of 1993)', '总统—议会制：民选总统任免政府（1993年前与人民代表大会并立；其后为1993年宪法）')
A(RUS, 'government_type', PERS, '', 2000, 0, F, 'Putin\'s personal rule over the "power vertical", the security services and a controlled parliament; elections not free (D1 a; Geddes: a personalist autocracy)', '普京凌驾于“权力垂直体系”、安全部门与受控议会之个人统治；选举不自由（D1 a；格迪斯：个人独裁）', src=W + ';' + CNAS_PERS + ';' + CARN_RUS)
A(RUS, 'language', 'lang.russian', 'official', 0, 0, T, 'Russian, the state language (constitution, art. 68)', '俄语，国语（宪法第68条）')
A(RUS, 'ethnic_group', 'eth.russian', 'ruling', 0, 0, T, 'Russians, 81 per cent of those stating an ethnicity in 2002 and 2010', '俄罗斯人，2002与2010年占申报民族者之81%')
A(RUS, 'religion', 'rel.eastern_orthodoxy', 'majority', 0, 0, T, 'Russian Orthodox, the majority self-identification in surveys; no state church (constitution, art. 14)', '俄罗斯东正教，调查中多数之自我认同；无国教（宪法第14条）')
A(RUS, 'religion', 'rel.sunni_islam', 'small', 0, 0, F, 'Muslims, about 6–10 per cent (the Volga and North Caucasus peoples)', '穆斯林，约6—10%（伏尔加与北高加索诸民族）')
A(RUS, 'capital', 'place.moscow', 'seat', 0, 0, T, 'Moscow', '莫斯科')
# Ukraine
A(UKR, 'government_type', SEMI, '', 0, 2006, T, 'President-parliamentary: the amended Soviet-era constitution, then the constitution of 1996 (A.3: the president only)', '总统—议会制：修订之苏联时期宪法，后为1996年宪法（A.3：仅列总统）', src=W + ';' + BRIT_UKR_GOV)
A(UKR, 'government_type', SEMI, '', 2006, 2010, F, 'Premier-presidential: the 2004 amendments in force from 1 January 2006, a government formed by the parliamentary coalition (A.3: president + prime minister)', '总理—总统制：2004年修宪于2006年1月1日生效，政府由议会联盟组成（A.3：总统与总理）', src=W + ';' + BRIT_UKR_GOV)
A(UKR, 'government_type', SEMI, '', 2010, 2014, F, 'President-parliamentary again after the Constitutional Court restored the 1996 text (30 September 2010)', '宪法法院恢复1996年文本（2010年9月30日）后复为总统—议会制', src=W + ';' + KHPG_CCU)
A(UKR, 'government_type', SEMI, '', 2014, 0, F, 'Premier-presidential: the 2004 amendments restored on 21 February 2014', '总理—总统制：2014年2月21日恢复2004年修宪', src=W + ';' + BRIT_UKR_GOV)
A(UKR, 'language', 'lang.ukrainian', 'official', 0, 0, T, 'Ukrainian, the state language (constitution, art. 10)', '乌克兰语，国语（宪法第10条）')
A(UKR, 'language', 'lang.russian', 'major', 0, 0, F, 'Russian, the first language of 30 per cent in 2001', '俄语，2001年为30%之第一语言')
A(UKR, 'ethnic_group', 'eth.ukrainian', 'ruling', 0, 0, T, 'Ukrainians, 77.8 per cent in 2001', '乌克兰人，2001年占77.8%')
A(UKR, 'ethnic_group', 'eth.russian', 'minor', 0, 0, F, 'Russians, 17.3 per cent in 2001', '俄罗斯人，2001年占17.3%')
A(UKR, 'religion', 'rel.eastern_orthodoxy', 'majority', 0, 0, T, 'Orthodox, divided between the Moscow-linked church and the autocephalous Orthodox Church of Ukraine (2018)', '东正教，分属与莫斯科相连之教会及自主之乌克兰东正教会（2018年）')
A(UKR, 'religion', 'rel.catholicism', 'small', 0, 0, F, 'Ukrainian Greek Catholics, about 8–9 per cent, mainly in the west', '乌克兰希腊礼天主教徒，约8—9%，主要在西部')
A(UKR, 'capital', 'place.kiev', 'seat', 0, 0, T, 'Kyiv', '基辅')
# Belarus
A(BLR, 'government_type', 'gov.rep.parliamentary', '', 0, 1994, T, 'The Supreme Council, its chairman head of state, beside a Council of Ministers responsible to it', '最高委员会，其主席为国家元首，与对其负责之部长会议并立')
A(BLR, 'government_type', 'gov.rep.presidential', '', 1994, 1996, F, 'Presidential republic under the constitution of 15 March 1994 (the prime minister answers to the president)', '1994年3月15日宪法下之总统制共和国（总理对总统负责）', src=W + ';' + HRW_BLR)
A(BLR, 'government_type', PERS, '', 1996, 0, F, 'Lukashenko\'s personal rule from the referendum of November 1996: decrees with the force of law, an appointed upper house, no free elections (D2 a)', '自1996年11月公投起卢卡申科之个人统治：具法律效力之法令，任命之上院，无自由选举（D2 a）', src=W + ';' + HRW_BLR + ';' + GS_BLR)
A(BLR, 'language', 'lang.belarusian', 'official', 0, 0, T, 'Belarusian, the sole state language until 1995', '白俄罗斯语，1995年前之唯一国语')
A(BLR, 'language', 'lang.russian', 'official', 1995, 0, F, 'Russian, a second state language from the referendum of 1995, the language of most public life', '俄语，1995年公投起为第二国语，公共生活之主要语言')
A(BLR, 'ethnic_group', 'eth.belarusian', 'ruling', 0, 0, T, 'Belarusians, 84.9 per cent in 2019', '白俄罗斯人，2019年占84.9%')
A(BLR, 'religion', 'rel.eastern_orthodoxy', 'majority', 0, 0, T, 'Orthodox, the majority of believers (Belarusian Exarchate of the Russian Orthodox Church)', '东正教，信徒之多数（俄罗斯东正教会白俄罗斯督主教区）')
A(BLR, 'religion', 'rel.catholicism', 'small', 0, 0, F, 'Catholic, about 7 per cent, mainly in the west', '天主教，约7%，主要在西部')
A(BLR, 'capital', 'place.minsk', 'seat', 0, 0, T, 'Minsk', '明斯克')
# Moldova
A(MDA, 'government_type', SEMI, '', 0, 2001, T, 'Premier-presidential: a directly elected president beside a government responsible to parliament (constitution of 1994)', '总理—总统制：直选总统与对议会负责之政府并立（1994年宪法）')
A(MDA, 'government_type', 'gov.rep.parliamentary', '', 2001, 0, F, 'Parliamentary republic from the amendment of 5 July 2000 (the first president elected by parliament in April 2001); direct election returned in 2016 with the powers unchanged', '自2000年7月5日修宪起为议会制共和国（2001年4月首任议会所选总统）；2016年恢复直选而权力不变')
A(MDA, 'language', 'lang.romanian', 'official', 0, 0, T, 'Romanian, called "Moldovan" in the constitution until 2023 (the Constitutional Court ruled for "Romanian" in 2013)', '罗马尼亚语，宪法于2023年前称“摩尔多瓦语”（宪法法院2013年裁定为“罗马尼亚语”）')
A(MDA, 'ethnic_group', 'eth.moldovan', 'ruling', 0, 0, T, 'Moldovans and Romanians, 82 per cent in 2014 (75 and 7 per cent), without Transnistria', '摩尔多瓦人与罗马尼亚人，2014年占82%（75%与7%），不含德涅斯特河沿岸')
A(MDA, 'religion', 'rel.eastern_orthodoxy', 'predominant', 0, 0, T, 'Orthodox, about 95 per cent', '东正教，约95%')
A(MDA, 'capital', 'place.chisinau', 'seat', 0, 0, T, 'Chișinău', '基希讷乌')
# Transnistria
A(TRN, 'government_type', 'gov.rep.presidential', '', 0, 2011, T, 'Presidential republic: the president headed the government (constitution of 1995)', '总统制共和国：总统领导政府（1995年宪法）')
A(TRN, 'government_type', SEMI, '', 2011, 0, F, 'President-parliamentary: the reform of 2011 created a prime minister appointed by the president (A.3: the president only)', '总统—议会制：2011年改革设总统任命之总理（A.3：仅列总统）')
A(TRN, 'language', 'lang.russian', 'official', 0, 0, T, 'Russian, Moldovan (in Cyrillic) and Ukrainian are official; Russian is the working language', '俄语、摩尔多瓦语（西里尔字母）与乌克兰语为官方语言；俄语为工作语言')
A(TRN, 'language', 'lang.romanian', 'official', 0, 0, F, '"Moldovan" in the Cyrillic script', '西里尔字母书写之“摩尔多瓦语”')
A(TRN, 'language', 'lang.ukrainian', 'official', 0, 0, F, 'Ukrainian', '乌克兰语')
A(TRN, 'ethnic_group', 'eth.russian', 'ruling', 0, 0, T, 'Russians, 29 per cent in 2015, and the Russian-speaking elite', '俄罗斯人，2015年占29%，及讲俄语之精英')
A(TRN, 'ethnic_group', 'eth.moldovan', 'major', 0, 0, F, 'Moldovans, 29 per cent in 2015', '摩尔多瓦人，2015年占29%')
A(TRN, 'ethnic_group', 'eth.ukrainian', 'major', 0, 0, F, 'Ukrainians, 23 per cent in 2015', '乌克兰人，2015年占23%')
A(TRN, 'religion', 'rel.eastern_orthodoxy', 'predominant', 0, 0, T, 'Orthodox, about 90 per cent', '东正教，约90%')
A(TRN, 'capital', 'place.tiraspol', 'seat', 0, 0, T, 'Tiraspol', '蒂拉斯波尔')
# Ichkeria
A(ICH, 'government_type', 'gov.rep.presidential', '', 0, 0, T, 'Presidential republic (constitution of 12 March 1992); Maskhadov ruled by special powers from 1997 and proclaimed sharia (February 1999)', '总统制共和国（1992年3月12日宪法）；马斯哈多夫1997年起以特别权力统治，并宣布实行沙里亚（1999年2月）', src=W + ';' + CK_MASK + ';' + RFE_TL)
A(ICH, 'language', 'lang.chechen', 'official', 0, 0, T, 'Chechen, the state language; Russian remained in use', '车臣语，国语；俄语仍在使用')
A(ICH, 'ethnic_group', 'eth.chechen', 'ruling', 0, 0, T, 'Chechens, the great majority after the flight of most Russians (1991–1994)', '车臣人，多数俄罗斯人出走（1991—1994年）后居绝大多数')
A(ICH, 'religion', 'rel.sunni_islam', 'predominant', 0, 0, T, 'Sunni Islam (Sufi brotherhoods); proclaimed an Islamic republic in 1997–1999', '逊尼派伊斯兰教（苏非教团）；1997—1999年宣布为伊斯兰共和国')
A(ICH, 'capital', 'place.grozny', 'seat', 0, 0, T, 'Grozny (Dzhokhar-Gala 1996–1997)', '格罗兹尼（1996—1997年称焦哈尔—加拉）')
# Gagauz Republic
A(GAG, 'government_type', 'gov.rep.presidential', '', 0, 0, T, 'A president elected in December 1991 beside the Supreme Soviet of the republic', '1991年12月选出之总统与共和国最高苏维埃并立', src=W + ';' + NEE_GAG)
A(GAG, 'language', 'lang.gagauz', 'official', 0, 0, T, 'Gagauz, with Russian and Moldovan', '加告兹语，并用俄语与摩尔多瓦语')
A(GAG, 'language', 'lang.russian', 'official', 0, 0, F, 'Russian, the working language', '俄语，工作语言')
A(GAG, 'ethnic_group', 'eth.gagauz', 'ruling', 0, 0, T, 'Gagauz, about 80 per cent of the districts it held', '加告兹人，约占其所据诸区之80%', cert='disputed')
A(GAG, 'religion', 'rel.eastern_orthodoxy', 'predominant', 0, 0, T, 'Orthodox', '东正教')
A(GAG, 'capital', 'place.comrat', 'seat', 0, 0, T, 'Comrat', '科姆拉特')

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), d._end(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), d._end(p['end'])))]
def M(a, ay, am, asrc, ac, p, py, pm, psrc, pc, en, zh):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, en, zh)
def G(a, ay, name, yrs, p, py, pm, pc, pen, pzh, aen='', azh=''):
    zy = yrs.replace('–', '—')
    return M(a, ay, 'gis', CLIO, 'probable', p, py, pm, W, pc, f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km² (with inland waters).' + (' ' + aen if aen else '') + ' ' + pen,
             f'面积：Cliopatria“{name}”{zy}年多边形，{a:g}千平方公里（含内陆水域）。' + azh + pzh)
CEN = lambda yr, v, en_extra='', zh_extra='': (f'Population: census of {yr}, {v} million{en_extra}.', f'人口：{yr}年普查，{v}百万{zh_extra}。')
EST = lambda yr, v, en_extra='', zh_extra='': (f'Population: estimate for {yr}, {v} million{en_extra}.', f'人口：{yr}年估计，{v}百万{zh_extra}。')
SU, RF = 'Union of Soviet Socialist Republics', 'Russian Federation'
MEAS = {
    USSR: [G(21615.8, 1926, SU, '1926–1928', 147.028, 1926, 'census', 'probable', *CEN(1926, '147.028')),
           G(21450.5, 1937, SU, '1936–1939', 170.557, 1939, 'census', 'probable', *CEN(1939, '170.557', ', in the borders before September 1939', '，1939年9月前疆界')),
           G(23485.9, 1940, SU, '1940', 196.7, 1941, 'estimate', 'disputed', *EST(1941, '196.7', ', in the borders of June 1941', '，1941年6月疆界'), 'With the annexations of 1939–1940.', '含1939—1940年之吞并。'),
           G(21979.9, 1959, SU, '1953–1968', 208.827, 1959, 'census', 'probable', *CEN(1959, '208.827')),
           G(22217.6, 1979, SU, '1979–1982', 262.436, 1979, 'census', 'probable', *CEN(1979, '262.436')),
           G(22168.0, 1989, SU, '1987–1989', 286.731, 1989, 'census', 'probable', *CEN(1989, '286.731')),
           G(21915.8, 1991, SU, '1991', 290.1, 1991, 'published', 'probable', 'Population: official estimate for 1 January 1991, 290.1 million.', '人口：1991年1月1日官方估计，290.1百万。', 'Without the Baltic states from 1991.', '1991年起不含波罗的海三国。')],
    RUS: [G(16908.9, 1992, RF, '1992–1995', 148.5, 1992, 'published', 'probable', 'Population: official estimate for 1992, 148.5 million.', '人口：1992年官方估计，148.5百万。'),
          G(16926.2, 1996, RF, '1996–1999', 148.3, 1996, 'published', 'probable', 'Population: official estimate for 1 January 1996, 148.3 million.', '人口：1996年1月1日官方估计，148.3百万。'),
          G(16908.8, 2002, RF, '2000–2005', 145.167, 2002, 'census', 'probable', *CEN(2002, '145.167'), 'From 2014 the polygon includes Crimea (16,948.1 thousand km²).', '2014年起多边形含克里米亚（16,948.1千平方公里）。'),
          G(16948.1, 2024, RF, '2024', 146.2, 2024, 'published', 'disputed', 'Population: official estimate for 1 January 2024, 146.2 million, including annexed Crimea.', '人口：2024年1月1日官方估计，146.2百万，含被吞并之克里米亚。',
            'The polygon includes Crimea but not the regions annexed in 2022.', '多边形含克里米亚而不含2022年吞并之诸州。')],
    UKR: [G(590.2, 1992, 'Ukraine', '1992–2023', 52.2, 1993, 'published', 'probable', 'Population: official estimate for 1993, 52.2 million (the peak).', '人口：1993年官方估计，52.2百万（峰值）。',
            'Cliopatria gives the layer the Wikidata item of Sloboda Ukraine (Q598570).', 'Cliopatria为该图层标注斯洛博达乌克兰之维基数据条目（Q598570）。'),
          G(590.2, 2001, 'Ukraine', '1992–2023', 48.457, 2001, 'census', 'probable', *CEN(2001, '48.457')),
          G(590.2, 2008, 'Ukraine', '1992–2023', 46.4, 2008, 'published', 'probable', 'Population: official estimate for 1 January 2008, 46.4 million.', '人口：2008年1月1日官方估计，46.4百万。'),
          G(590.2, 2012, 'Ukraine', '1992–2023', 45.6, 2012, 'published', 'probable', 'Population: official estimate for 1 January 2012, 45.6 million.', '人口：2012年1月1日官方估计，45.6百万。'),
          G(590.2, 2020, 'Ukraine', '1992–2023', 41.6, 2021, 'published', 'probable', 'Population: official estimate for 1 January 2021, 41.6 million, without Crimea.', '人口：2021年1月1日官方估计，41.6百万，不含克里米亚。',
            'The polygon still includes Crimea and the Donbas held by Russia\'s proxies (§7b: about 44 thousand km² outside government control).', '多边形仍含克里米亚及俄罗斯代理人所据之顿巴斯（§7b：约44千平方公里不在政府控制下）。'),
          G(568.3, 2024, 'Ukraine', '2024', 33.0, 2024, 'estimate', 'disputed', 'Population: estimate of about 31–35 million in government-held territory in 2024 (no census since 2001; millions abroad).', '人口：2024年政府控制区约31—35百万之估计（2001年后无普查；数百万人在外）。',
            'About a fifth of the country was under Russian occupation.', '全国约五分之一为俄罗斯占领。')],
    BLR: [G(208.5, 1992, 'Republic of Belarus', '1992–2023', 10.22, 1992, 'published', 'probable', 'Population: official estimate for 1 January 1992, 10.22 million.', '人口：1992年1月1日官方估计，10.22百万。'),
          G(208.5, 1995, 'Republic of Belarus', '1992–2023', 10.21, 1995, 'published', 'probable', 'Population: official estimate for 1 January 1995, 10.21 million.', '人口：1995年1月1日官方估计，10.21百万。'),
          G(208.5, 1999, 'Republic of Belarus', '1992–2023', 10.045, 1999, 'census', 'probable', *CEN(1999, '10.045')),
          G(208.5, 2024, 'Republic of Belarus', '2024', 9.155, 2024, 'published', 'probable', 'Population: official estimate for 1 January 2024, 9.155 million (the census of 2019 counted 9.413 million).', '人口：2024年1月1日官方估计，9.155百万（2019年普查9.413百万）。')],
    MDA: [G(27.3, 1992, 'Republic of Moldova', '1992–2023', 3.66, 1992, 'estimate', 'disputed', 'Population: estimate without the left bank (the census of 1989 counted 4.335 million with it).', '人口：不含左岸之估计（1989年普查含左岸4.335百万）。',
            'The polygon leaves out Transnistria.', '多边形不含德涅斯特河沿岸。'),
          G(27.3, 2004, 'Republic of Moldova', '1992–2023', 3.383, 2004, 'census', 'probable', *CEN(2004, '3.383', ', without Transnistria', '，不含德涅斯特河沿岸')),
          G(27.3, 2014, 'Republic of Moldova', '1992–2023', 2.804, 2014, 'census', 'probable', *CEN(2014, '2.804', ' enumerated (2.998 million estimated in all), without Transnistria', '已统计（估计总数2.998百万），不含德涅斯特河沿岸')),
          G(27.3, 2024, 'Republic of Moldova', '2024', 2.423, 2024, 'census', 'probable', *CEN(2024, '2.423', ', without Transnistria', '，不含德涅斯特河沿岸'))],
    TRN: [M(4.163, 1991, 'published', W, 'probable', 0.68, 1991, 'estimate', W, 'disputed', 'Area: 4,163 km² (no Cliopatria polygon). Population: estimate after the census of 1989 (about 0.68 million on the left bank and in Bender).', '面积：4,163平方公里（无Cliopatria多边形）。人口：据1989年普查之估计（左岸与本德尔约0.68百万）。'),
          M(4.163, 2004, 'published', W, 'probable', 0.555, 2004, 'census', W, 'probable', 'Area: 4,163 km² (no Cliopatria polygon). Population: census of 2004, 0.555 million.', '面积：4,163平方公里（无Cliopatria多边形）。人口：2004年普查，0.555百万。'),
          M(4.163, 2015, 'published', W, 'probable', 0.475, 2015, 'census', W, 'probable', 'Area: 4,163 km² (no Cliopatria polygon). Population: census of 2015, 0.475 million.', '面积：4,163平方公里（无Cliopatria多边形）。人口：2015年普查，0.475百万。')],
    ICH: [G(17.4, 1992, 'Chechen Republic', '1992–1995', 1.08, 1992, 'estimate', 'disputed', 'Population: estimate from the census of 1989 for the Chechen districts (about 1.08 million).', '人口：据1989年普查车臣诸区之估计（约1.08百万）。'),
          G(17.4, 1995, 'Chechen Republic', '1992–1995', 1.0, 1995, 'estimate', 'disputed', 'Population: estimate, about 1 million after the Russian exodus and the war.', '人口：估计，俄罗斯人出走与战争后约1百万。'),
          M(15.6, 1997, 'published', W, 'probable', 0.85, 1997, 'estimate', W, 'disputed', 'Area: the republic\'s 15.6 thousand km² (no Cliopatria polygon for 1996–1999). Population: estimate, about 0.8–0.9 million after the war.', '面积：共和国15.6千平方公里（1996—1999年无Cliopatria多边形）。人口：估计，战后约0.8—0.9百万。')],
    GAG: [M(1.8, 1993, 'published', W, 'disputed', 0.17, 1993, 'estimate', W, 'disputed', 'Area: about 1.8 thousand km², the later autonomy\'s 1,832 km² (the districts held varied). Population: estimate, about 0.17 million (the census of 2004 counted 0.156 million in the autonomy).', '面积：约1.8千平方公里，即后来自治区之1,832平方公里（所据诸区有变）。人口：估计，约0.17百万（2004年普查自治区0.156百万）。')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v)

# ------------------------------------------------------------------ 6. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
EVS = [
    # USSR
    ('Constitution of the USSR (1924)', '苏联宪法（1924年）', 'evt.constitution', 1924, 1924, [(USSR, 'party', '')],
     'The Second Congress of Soviets ratified the Union\'s first constitution (31 January 1924), with a bicameral Central Executive Committee and the union Sovnarkom.', '第二次苏维埃代表大会批准联盟首部宪法（1924年1月31日），设两院制中央执行委员会与联盟人民委员会。', {}),
    ('First five-year plan', '第一个五年计划', 'evt.reform', 1928, 1932, [(USSR, 'party', 'phase')],
     'The plan begun in October 1928 and declared fulfilled in 1932 forced the pace of heavy industry, with the collectivisation of agriculture from 1929.', '1928年10月启动、1932年宣布完成之计划强行加快重工业发展，1929年起推行农业集体化。', {}),
    ('Soviet famine of 1930–1933', '1930—1933年苏联大饥荒', 'evt.famine', 1930, 1933, [(USSR, 'party', '')],
     'Collectivisation and grain requisitions caused a famine that killed about 5.5–8.7 million, most in Ukraine (the Holodomor) and Kazakhstan.', '集体化与征粮造成饥荒，死者约550万至870万，多在乌克兰（大饥荒）与哈萨克斯坦。', {}),
    ('Constitution of the USSR (1936)', '苏联宪法（1936年）', 'evt.constitution', 1936, 1936, [(USSR, 'party', '')],
     'The "Stalin constitution" (5 December 1936) created the Supreme Soviet and named the party the "leading core" (art. 126).', '“斯大林宪法”（1936年12月5日）设最高苏维埃，并称党为“领导核心”（第126条）。', {}),
    ('Great Purge', '大清洗', 'evt.mass_atrocity', 1936, 1938, [(USSR, 'party', '')],
     'The NKVD\'s terror of 1936–1938 (the Moscow trials, the purge of the army) killed about 680,000–750,000 by execution and sent over a million to the Gulag.', '内务人民委员部1936—1938年之恐怖（莫斯科审判、清洗军队）处决约68万至75万人，逾百万人送入古拉格。', {}),
    ('Soviet invasion of Poland', '苏联入侵波兰', 'evt.invasion', 1939, 1939, [(USSR, 'party', ''), (POL2, 'affected', '')],
     'Under the secret protocol the Red Army occupied eastern Poland from 17 September 1939; the land was annexed to the Ukrainian and Byelorussian SSRs.', '依秘密议定书，红军自1939年9月17日占领波兰东部；其地并入乌克兰与白俄罗斯苏维埃社会主义共和国。', {}),
    ('Winter War', '冬季战争', 'evt.war', 1939, 1940, [(USSR, 'party', ''), (FIN, 'party', '')],
     'The Soviet attack on Finland (30 November 1939 – 13 March 1940) won Karelia and Salla at heavy cost; the USSR was expelled from the League of Nations.', '苏联进攻芬兰（1939年11月30日—1940年3月13日），付出惨重代价夺得卡累利阿与萨拉；苏联被逐出国际联盟。', {}),
    ('German–Soviet War (Great Patriotic War)', '苏德战争（伟大卫国战争）', 'evt.war', 1941, 1945, [(USSR, 'party', ''), (GRE, 'party', '')],
     'From the German invasion (22 June 1941) to the capture of Berlin and Germany\'s surrender (May 1945); about 27 million Soviet citizens died.', '自德国入侵（1941年6月22日）至攻克柏林与德国投降（1945年5月）；苏联公民死亡约2700万。', {}),
    ('Battle of Stalingrad', '斯大林格勒战役', 'evt.battle', 1942, 1943, [(USSR, 'party', ''), (GRE, 'party', '')],
     'The Red Army encircled and destroyed the German Sixth Army (August 1942 – 2 February 1943), the turning point of the war in the east.', '红军包围并歼灭德国第六集团军（1942年8月—1943年2月2日），东线战争之转折点。', {}),
    ('Potsdam Conference', '波茨坦会议', 'evt.congress', 1945, 1945, [(USSR, 'party', 'phase')],
     'Stalin, Truman and Churchill (then Attlee) settled the occupation of Germany and Poland\'s western border (17 July – 2 August 1945).', '斯大林、杜鲁门与丘吉尔（后为艾德礼）议定对德占领与波兰西部边界（1945年7月17日—8月2日）。', {}),
    ('Soviet famine of 1946–1947', '1946—1947年苏联饥荒', 'evt.famine', 1946, 1947, [(USSR, 'party', '')],
     'Drought, war damage and continued grain exports caused a famine that killed about 1–1.5 million, mainly in Ukraine and Moldavia.', '干旱、战争破坏与持续出口粮食造成饥荒，死者约100万至150万，主要在乌克兰与摩尔达维亚。', {}),
    ('Khrushchev\'s Secret Speech', '赫鲁晓夫秘密报告', 'evt.reform', 1956, 1956, [(USSR, 'party', '')],
     '"On the Cult of Personality and Its Consequences" at the Twentieth Party Congress (25 February 1956) denounced Stalin\'s crimes and opened the Thaw.', '于苏共二十大所作之《关于个人崇拜及其后果》（1956年2月25日）揭露斯大林之罪行，开启解冻。', {}),
    ('Hungarian Revolution of 1956', '1956年匈牙利革命', 'evt.revolution', 1956, 1956, [(HUN, 'affected', ''), (USSR, 'party', '')],
     'The rising against the communist government (23 October 1956) and Nagy\'s exit from the Warsaw Pact were crushed by the Soviet army (4–10 November).', '反对共产党政府之起义（1956年10月23日）与纳吉退出华约之举为苏军镇压（11月4—10日）。', {}),
    ('Removal of Khrushchev', '赫鲁晓夫被解职', 'evt.coup', 1964, 1964, [(USSR, 'party', 'phase')],
     'The Central Committee plenum of 14 October 1964, prepared by Brezhnev and others, removed Khrushchev from his party and state offices.', '勃列日涅夫等人筹划之1964年10月14日中央全会解除赫鲁晓夫之党政职务。', {}),
    ('Warsaw Pact invasion of Czechoslovakia', '华约入侵捷克斯洛伐克', 'evt.invasion', 1968, 1968, [(USSR, 'party', ''), (CSR, 'affected', '')],
     'Soviet-led forces ended the Prague Spring (20–21 August 1968); the Brezhnev Doctrine asserted the bloc\'s right to intervene.', '苏联领导之部队终结布拉格之春（1968年8月20—21日）；勃列日涅夫主义宣称集团有权干预。', {}),
    ('Constitution of the USSR (1977)', '苏联宪法（1977年）', 'evt.constitution', 1977, 1977, [(USSR, 'party', '')],
     'The "Brezhnev constitution" (7 October 1977) defined the party as "the leading and guiding force" (art. 6).', '“勃列日涅夫宪法”（1977年10月7日）规定党为“领导力量和指导力量”（第6条）。', {}),
    ('Perestroika', '改革（佩雷斯特罗伊卡）', 'evt.reform', 1985, 1991, [(USSR, 'party', 'phase')],
     'Gorbachev\'s restructuring from his election (March 1985): glasnost, the law on cooperatives (1988), the contested elections of 1989 and the end of the Brezhnev Doctrine.', '戈尔巴乔夫当选（1985年3月）后之改革：公开性，合作社法（1988年），1989年竞争性选举与放弃勃列日涅夫主义。', {}),
    ('Soviet presidency and the repeal of Article 6', '设立苏联总统与废除宪法第6条', 'evt.constitution', 1990, 1990, [(USSR, 'party', 'phase')],
     'The Congress of People\'s Deputies ended the party\'s constitutional monopoly and elected Gorbachev president (14–15 March 1990).', '人民代表大会终止党之宪法垄断地位，并选戈尔巴乔夫为总统（1990年3月14—15日）。', {}),
    ('August coup (1991)', '八月政变（1991年）', 'evt.coup', 1991, 1991, [(USSR, 'affected', ''), (RUS, 'party', '')],
     'The State Committee on the State of Emergency held Gorbachev at Foros (19–21 August 1991) but failed before Yeltsin\'s resistance in Moscow; the republics then declared independence.', '国家紧急状态委员会于福罗斯软禁戈尔巴乔夫（1991年8月19—21日），因叶利钦在莫斯科之抵抗而失败；诸共和国随即宣布独立。', dict(source='enwiki;' + BRIT_USSR_END)),
    ('Belovezha Accords', '别洛韦日协定', 'evt.treaty', 1991, 1991, [(USSR, 'affected', ''), (RUS, 'party', ''), (UKR, 'party', ''), (BLR, 'party', '')],
     'Yeltsin, Kravchuk and Shushkevich declared that the USSR had ceased to exist and founded the Commonwealth of Independent States (8 December 1991).', '叶利钦、克拉夫丘克与舒什克维奇宣布苏联不复存在，并成立独立国家联合体（1991年12月8日）。', dict(source='enwiki;' + BRIT_USSR_END)),
    # Russia
    ('1993 Russian constitutional crisis', '1993年俄罗斯宪政危机', 'evt.coup', 1993, 1993, [(RUS, 'party', '')],
     'Yeltsin dissolved the Congress of People\'s Deputies (21 September 1993); the army shelled the White House (4 October), and about 150 died.', '叶利钦解散人民代表大会（1993年9月21日）；军队炮击白宫（10月4日），约150人死亡。', {}),
    ('Constitution of Russia (1993)', '俄罗斯宪法（1993年）', 'evt.constitution', 1993, 1993, [(RUS, 'party', 'phase')],
     'Approved by referendum (12 December 1993): a strong president who appoints the government, the State Duma and the Federation Council.', '经全民公投通过（1993年12月12日）：强势总统任命政府，国家杜马与联邦委员会。', {}),
    ('First Chechen War', '第一次车臣战争', 'evt.war', 1994, 1996, [(RUS, 'party', ''), (ICH, 'party', 'phase')],
     'Russia invaded Chechnya (11 December 1994), took Grozny (1995) but lost it in August 1996; the war killed tens of thousands of civilians.', '俄罗斯入侵车臣（1994年12月11日），攻占格罗兹尼（1995年），1996年8月复失；战争造成数万平民死亡。', dict(source='enwiki;' + CK_MASK)),
    ('Khasavyurt Accord', '哈萨维尤尔特协定', 'evt.treaty', 1996, 1996, [(RUS, 'party', ''), (ICH, 'party', 'phase')],
     'Lebed and Maskhadov agreed a ceasefire and Russian withdrawal, deferring Chechnya\'s status to 2001 (31 August 1996); the last federal troops left by 31 December 1996.', '列别德与马斯哈多夫议定停火与俄军撤离，车臣地位延至2001年再议（1996年8月31日）；最后之联邦部队于1996年12月31日前撤出。', dict(source='enwiki;' + CK_MASK)),
    ('1998 Russian financial crisis', '1998年俄罗斯金融危机', 'evt.economic_crisis', 1998, 1998, [(RUS, 'affected', '')],
     'Russia devalued the rouble and defaulted on its domestic debt (17 August 1998).', '俄罗斯卢布贬值并对国内债务违约（1998年8月17日）。', {}),
    ('Invasion of Dagestan (1999)', '入侵达吉斯坦（1999年）', 'evt.invasion', 1999, 1999, [(ICH, 'party', ''), (RUS, 'affected', '')],
     'Basayev\'s and Khattab\'s fighters invaded Dagestan from Chechnya (August–September 1999), against Maskhadov\'s wishes; Russia answered with the Second Chechen War.', '巴萨耶夫与哈塔卜之武装违背马斯哈多夫之意自车臣入侵达吉斯坦（1999年8—9月）；俄罗斯以第二次车臣战争回应。', dict(source='enwiki;' + RFE_CHE)),
    ('Second Chechen War', '第二次车臣战争', 'evt.war', 1999, 2009, [(RUS, 'party', ''), (ICH, 'affected', 'end')],
     'Russian forces re-entered Chechnya (October 1999), took Grozny (February 2000) and imposed direct rule (May 2000); the insurgency lasted to 2009.', '俄军再入车臣（1999年10月），攻占格罗兹尼（2000年2月）并实行直接统治（2000年5月）；叛乱持续至2009年。', dict(source='enwiki;' + RFE_TL)),
    ('2000 Russian presidential election', '2000年俄罗斯总统选举', 'evt.election', 2000, 2000, [(RUS, 'party', 'phase')],
     'Putin, acting president since Yeltsin\'s resignation (31 December 1999), won in the first round (26 March 2000).', '自叶利钦辞职（1999年12月31日）起任代总统之普京于首轮获胜（2000年3月26日）。', dict(source='enwiki;' + CNAS_PERS)),
    ('Annexation of Crimea by Russia', '俄罗斯吞并克里米亚', 'evt.annexation', 2014, 2014, [(RUS, 'party', ''), (UKR, 'affected', '')],
     'Russian troops without insignia seized Crimea (February–March 2014); after a referendum held under occupation Russia annexed it (18 March 2014).', '无标识之俄军夺取克里米亚（2014年2—3月）；占领下举行公投后俄罗斯将其吞并（2014年3月18日）。', {}),
    ('War in Donbas', '顿巴斯战争', 'evt.war', 2014, 2022, [(UKR, 'party', ''), (RUS, 'party', '')],
     'Russian-backed forces and Russian troops fought Ukraine in Donetsk and Luhansk (April 2014 – February 2022), frozen by the Minsk agreements (2014–2015).', '俄罗斯支持之武装及俄军与乌克兰于顿涅茨克与卢甘斯克交战（2014年4月—2022年2月），明斯克协议（2014—2015年）使之冻结。', {}),
    ('Russian invasion of Ukraine', '俄罗斯入侵乌克兰', 'evt.invasion', 2022, '', [(RUS, 'party', 'phase'), (UKR, 'affected', 'phase'), (BLR, 'party', '')],
     'The full-scale invasion from Russia, Belarus and Crimea began on 24 February 2022; Ukraine held Kyiv and recovered Kharkiv and Kherson provinces in part (2022).', '自俄罗斯、白俄罗斯与克里米亚之全面入侵始于2022年2月24日；乌克兰守住基辅，并部分收复哈尔科夫与赫尔松两州（2022年）。', {}),
    ('Wagner Group rebellion', '瓦格纳集团兵变', 'evt.revolt', 2023, 2023, [(RUS, 'affected', '')],
     'Prigozhin\'s mercenaries seized Rostov-on-Don and marched towards Moscow (23–24 June 2023) before a deal brokered by Lukashenko.', '普里戈任之雇佣军占领顿河畔罗斯托夫并向莫斯科进军（2023年6月23—24日），后经卢卡申科斡旋达成协议。', {}),
    # Ukraine
    ('Declaration of Independence of Ukraine', '乌克兰独立宣言', 'evt.independence', 1991, 1991, [(UKR, 'party', 'start'), (USSR, 'affected', '')],
     'The Verkhovna Rada proclaimed Ukraine\'s independence (24 August 1991), confirmed by 90 per cent in the referendum of 1 December 1991.', '最高拉达宣告乌克兰独立（1991年8月24日），经1991年12月1日公投以90%确认。', {}),
    ('Budapest Memorandum', '布达佩斯备忘录', 'evt.treaty', 1994, 1994, [(UKR, 'party', ''), (RUS, 'party', ''), (BLR, 'party', ''), (KAZ, 'party', '')],
     'Russia, the United States and Britain gave security assurances to Ukraine, Belarus and Kazakhstan for giving up the Soviet nuclear weapons on their soil (5 December 1994).', '俄罗斯、美国与英国向乌克兰、白俄罗斯与哈萨克斯坦提供安全保证，以换取其放弃境内之苏联核武器（1994年12月5日）。', {}),
    ('Constitution of Ukraine (1996)', '乌克兰宪法（1996年）', 'evt.constitution', 1996, 1996, [(UKR, 'party', 'phase')],
     'Adopted by the Verkhovna Rada on 28 June 1996 after an all-night session: a semi-presidential republic.', '最高拉达经通宵会议于1996年6月28日通过：半总统制共和国。', dict(source='enwiki;' + BRIT_UKR_GOV)),
    ('Orange Revolution', '橙色革命', 'evt.revolution', 2004, 2005, [(UKR, 'party', '')],
     'Protests against the rigged run-off of November 2004 forced a re-run that Yushchenko won; the compromise of 8 December 2004 amended the constitution.', '针对2004年11月舞弊决选之抗议迫使重选，尤先科获胜；2004年12月8日之妥协修订宪法。', {}),
    ('Ukrainian constitutional reform of 2004', '2004年乌克兰宪政改革', 'evt.constitution', 2006, 2006, [(UKR, 'party', 'phase')],
     'The amendments of 8 December 2004 took effect on 1 January 2006 (fully on 25 May 2006), moving the formation of the government to the parliamentary coalition.', '2004年12月8日之修宪于2006年1月1日生效（2006年5月25日全面施行），政府改由议会联盟组成。', dict(source='enwiki;' + BRIT_UKR_GOV)),
    ('2010 ruling of the Constitutional Court of Ukraine', '2010年乌克兰宪法法院裁决', 'evt.constitution', 2010, 2010, [(UKR, 'party', 'phase')],
     'The Constitutional Court annulled the 2004 amendments on procedural grounds and restored the 1996 text (30 September 2010, published 1 October).', '宪法法院以程序为由撤销2004年修宪，恢复1996年文本（2010年9月30日，10月1日公布）。', dict(source='enwiki;' + KHPG_CCU)),
    ('Revolution of Dignity', '尊严革命', 'evt.revolution', 2014, 2014, [(UKR, 'party', 'phase')],
     'The Euromaidan protests (from November 2013) ended with Yanukovych\'s flight and removal (22 February 2014) and the restoration of the 2004 amendments (21 February).', '欧洲广场抗议（2013年11月起）以亚努科维奇出逃与被解职（2014年2月22日）及恢复2004年修宪（2月21日）告终。', {}),
    # Belarus
    ('Declaration of independence of Belarus', '白俄罗斯独立宣言', 'evt.independence', 1991, 1991, [(BLR, 'party', 'start'), (USSR, 'affected', '')],
     'The Supreme Soviet gave constitutional force to the declaration of sovereignty of 1990 (25 August 1991) and renamed the republic Belarus (19 September).', '最高苏维埃赋予1990年主权宣言以宪法效力（1991年8月25日），并更名为白俄罗斯（9月19日）。', {}),
    ('Constitution of Belarus (1994)', '白俄罗斯宪法（1994年）', 'evt.constitution', 1994, 1994, [(BLR, 'party', 'phase')],
     'The Supreme Council adopted a constitution with a presidency (15 March 1994); Lukashenko won the first election (10 July 1994).', '最高委员会通过设总统之宪法（1994年3月15日）；卢卡申科赢得首次选举（1994年7月10日）。', dict(source='enwiki;' + HRW_BLR)),
    ('1996 Belarusian referendum', '1996年白俄罗斯公投', 'evt.election', 1996, 1996, [(BLR, 'party', 'phase')],
     'The referendum of 24 November 1996, condemned by the OSCE, gave Lukashenko a new constitution, an appointed upper house and an extended term.', '1996年11月24日之公投遭欧安组织谴责，赋予卢卡申科新宪法、任命之上院与延长之任期。', dict(source='enwiki;' + HRW_BLR + ';' + GS_BLR)),
    ('Treaty on the Creation of a Union State of Russia and Belarus', '俄白联盟国家条约', 'evt.treaty', 1999, 1999, [(RUS, 'party', ''), (BLR, 'party', '')],
     'Signed on 8 December 1999: a supranational union with joint bodies, largely unimplemented; both states keep their sovereignty.', '1999年12月8日签订：设共同机构之超国家联盟，多未落实；两国保留主权。', {}),
    ('2020 Belarusian protests', '2020年白俄罗斯抗议', 'evt.revolt', 2020, 2021, [(BLR, 'party', 'phase')],
     'Mass protests against the falsified election of 9 August 2020 were crushed; tens of thousands were detained.', '针对2020年8月9日舞弊选举之大规模抗议遭镇压；数万人被拘。', {}),
    # Moldova and Transnistria
    ('Declaration of Independence of Moldova', '摩尔多瓦独立宣言', 'evt.independence', 1991, 1991, [(MDA, 'party', 'start'), (USSR, 'affected', '')],
     'The Moldovan parliament proclaimed independence (27 August 1991).', '摩尔多瓦议会宣告独立（1991年8月27日）。', {}),
    ('Pridnestrovian declaration of independence', '德涅斯特河沿岸独立宣言', 'evt.independence', 1991, 1991, [(TRN, 'party', 'start'), (MDA, 'affected', '')],
     'The Supreme Council of the Pridnestrovian SSR declared independence (25 August 1991); the state took its present name on 5 November 1991.', '德涅斯特河沿岸苏维埃共和国最高委员会宣布独立（1991年8月25日）；1991年11月5日改用今名。', {}),
    ('Transnistria War', '德涅斯特河沿岸战争', 'evt.war', 1992, 1992, [(MDA, 'party', ''), (TRN, 'party', 'phase'), (RUS, 'party', '')],
     'Fighting between Moldova and the Transnistrian forces with Cossack volunteers (March–July 1992) ended when the Russian 14th Army intervened at Bender; the ceasefire of 21 July 1992 set up the peacekeepers.', '摩尔多瓦与德涅斯特河沿岸武装及哥萨克志愿者之战（1992年3—7月）以俄罗斯第14集团军于本德尔介入告终；1992年7月21日停火协议设立维和部队。', {}),
    ('Constitution of Moldova (1994)', '摩尔多瓦宪法（1994年）', 'evt.constitution', 1994, 1994, [(MDA, 'party', '')],
     'Adopted on 29 July 1994: a neutral, semi-presidential republic with autonomy for Gagauzia and a special status promised to the left bank.', '1994年7月29日通过：中立之半总统制共和国，给予加告兹自治并许左岸以特殊地位。', {}),
    ('2001 Moldovan parliamentary election', '2001年摩尔多瓦议会选举', 'evt.election', 2001, 2001, [(MDA, 'party', 'phase')],
     'The Party of Communists won 71 of 101 seats (25 February 2001), and parliament elected Voronin president under the amendment of 2000.', '共产党人党赢得101席中之71席（2001年2月25日），议会依2000年修宪选沃罗宁为总统。', {}),
    ('July 2009 Moldovan parliamentary election', '2009年7月摩尔多瓦议会选举', 'evt.election', 2009, 2009, [(MDA, 'party', 'phase')],
     'After the April protests and a deadlock, the opposition parties won a majority (29 July 2009) and formed the Alliance for European Integration.', '经4月抗议与僵局后，反对党赢得多数（2009年7月29日），组成欧洲一体化联盟。', {}),
    ('2021 Moldovan parliamentary election', '2021年摩尔多瓦议会选举', 'evt.election', 2021, 2021, [(MDA, 'party', 'phase')],
     'The Party of Action and Solidarity won an absolute majority (11 July 2021).', '行动与团结党赢得绝对多数（2021年7月11日）。', {}),
    ('2024 Moldovan European Union constitutional referendum', '2024年摩尔多瓦欧盟宪法公投', 'evt.election', 2024, 2024, [(MDA, 'party', '')],
     'A narrow majority (50.4 per cent, 20 October 2024) wrote the goal of EU membership into the constitution, amid Russian vote-buying.', '在俄罗斯贿选之下，以微弱多数（50.4%，2024年10月20日）将加入欧盟之目标写入宪法。', {}),
    ('2011 Transnistrian presidential election', '2011年德涅斯特河沿岸总统选举', 'evt.election', 2011, 2011, [(TRN, 'party', 'phase')],
     'Shevchuk defeated Smirnov and Moscow\'s favourite Kaminsky (December 2011); the constitutional reform of the same year created a prime minister.', '谢夫丘克击败斯米尔诺夫及莫斯科属意之卡明斯基（2011年12月）；同年宪政改革设总理。', {}),
    # Ichkeria and Gagauzia
    ('Chechen Revolution and declaration of independence', '车臣革命与独立宣言', 'evt.independence', 1991, 1991, [(ICH, 'party', 'start')],
     'The All-National Congress seized the Supreme Soviet building (6 September 1991); Dudayev, elected president, decreed independence (1 November 1991).', '全民族大会夺取最高苏维埃大楼（1991年9月6日）；当选总统之杜达耶夫颁令独立（1991年11月1日）。', {}),
    ('Law on the Special Legal Status of Gagauzia', '加告兹特殊法律地位法', 'evt.unification', 1994, 1995, [(MDA, 'party', ''), (GAG, 'party', 'end')],
     'Moldova\'s parliament granted Gagauz Yeri territorial autonomy (23 December 1994, in force 14 January 1995); the Gagauz Republic was dissolved into it by mid-1995.', '摩尔多瓦议会给予加告兹耶里领土自治（1994年12月23日，1995年1月14日生效）；加告兹共和国于1995年中前并入之。', dict(source='enwiki;' + NEE_GAG))]
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    src = kw.pop('source', W)
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)
d.link_event('E03928', USSR, 'party', 'phase', source=W)                  # Molotov–Ribbentrop Pact: the USSR's 1939 phase
d.link_event('E02711', RUS, 'party', 'start', source=W + ';' + BRIT_USSR_END)   # Dissolution of the Soviet Union: the Russian Federation's start
d.link_event('E02711', GAG, 'party', 'start', source=W + ';' + KOS_GAG)        # and the Gagauz Republic's de facto independence

# ------------------------------------------------------------------ 7. records (exclusions.csv)
d.add_exclusion(name_en='Donetsk and Luhansk People\'s Republics', name_zh='顿涅茨克与卢甘斯克人民共和国', start=2014, end=2022, start_precision='exact', end_precision='exact',
                outcome='i2_t3', related_polity_id=RUS, region_id=EE, source='enwiki;' + AC_BOR + ';' + TOI_BOR + ';' + MEDUZA_DNR,
                reason_en='Tested (S217 C137; D4 a): the two republics proclaimed in April–May 2014 were created by their patron. A Russian paramilitary unit under the former '
                          'GRU colonel Girkin, sent from occupied Crimea, seized Sloviansk and Kramatorsk (12 April 2014) and he became the DPR\'s defence minister; the '
                          'Muscovite consultant Borodai, who had worked on the annexation of Crimea, was its first prime minister (May–August 2014); Russian regular troops '
                          'decided Ilovaisk (2014) and Debaltseve (2015), and Russian officials (Surkov\'s office) ran them, deposing Plotnitsky in Luhansk (2017). An '
                          'outsider installed by the patron fails T3 (S216 D1). Annexed by Russia on 30 September 2022. Their land is entered in administrations.csv. '
                          'Under D4 b both are added for 2014–2022 (S226)',
                reason_zh='经检验（S217 C137；D4 a）：2014年4—5月宣告之两共和国由其扶植国所建。前格鲁乌上校吉尔金率自被占克里米亚派出之俄罗斯准军事分队夺取斯拉维扬斯克与克拉马托尔斯克'
                          '（2014年4月12日），并任“顿涅茨克人民共和国”国防部长；曾参与吞并克里米亚之莫斯科顾问博罗代任其首任总理（2014年5—8月）；俄罗斯正规军决定伊洛瓦伊斯克（2014年）'
                          '与杰巴利采沃（2015年）之战，俄罗斯官员（苏尔科夫办公室）操控之，并于卢甘斯克废黜普洛特尼茨基（2017年）。扶植国安插之外来者不符T3（S216 D1）。2022年9月30日为俄罗斯吞并。'
                          '其地记入administrations.csv。若取D4 b，则两者以2014—2022年增列（S226）')

# ------------------------------------------------------------------ 8. administrations (W10)
for kw in [
        dict(name_en='Reichskommissariat Ukraine (1941–1944)', name_zh='乌克兰专员辖区（1941—1944年）', type='military_occupation', start=1941, end=1944, admin_polity_ids=GRE,
             present_day_codes='UKR;BLR;MDA', wikidata='Q46315',
             note_en='The German civil administration of occupied Ukraine with southern Belarus (Polesia), from 1941 until the Red Army\'s return (1944); eastern Ukraine stayed under military administration; Galicia went to the General Government.',
             note_zh='德国对被占乌克兰及白俄罗斯南部（波列西耶）之民政管理，自1941年至红军返回（1944年）；乌克兰东部仍归军政管理；加利西亚归总督府。'),
        dict(name_en='Transnistria Governorate (1941–1944)', name_zh='德涅斯特河沿岸总督区（1941—1944年）', type='military_occupation', start=1941, end=1944, admin_polity_ids=ROM,
             present_day_codes='UKR;MDA', wikidata='Q167641',
             note_en='The Romanian administration between the Dniester and the Southern Bug with Odessa (August 1941 – March 1944), where Romanian forces deported and killed the Jews of Bessarabia and Bukovina.',
             note_zh='罗马尼亚于德涅斯特河与南布格河之间含敖德萨之管理区（1941年8月—1944年3月），罗马尼亚军队于此驱逐并杀害比萨拉比亚与布科维纳之犹太人。'),
        dict(name_en='Russian-occupied Crimea (2014–)', name_zh='俄罗斯占领之克里米亚（2014年起）', type='military_occupation', start=2014, end='', admin_polity_ids=RUS,
             present_day_codes='UKR', wikidata='Q15966495',
             note_en='The Crimean peninsula with Sevastopol, seized by Russian troops in February–March 2014 and annexed on 18 March 2014; the brief "Republic of Crimea" (X0807) and the annexation are not recognised.',
             note_zh='克里米亚半岛及塞瓦斯托波尔，2014年2—3月为俄军夺取，2014年3月18日被吞并；短暂之“克里米亚共和国”（X0807）与吞并均未获承认。'),
        dict(name_en='Donetsk People\'s Republic (2014–2022)', name_zh='顿涅茨克人民共和国（2014—2022年）', type='client_state', start=2014, end=2022, admin_polity_ids=RUS,
             present_day_codes='UKR', wikidata='Q16150196', source_extra=AC_BOR,
             note_en='The Russian client in part of Donetsk oblast (D4 a: recorded, i2_t3), from its proclamation (7 April 2014) to Russia\'s annexation (30 September 2022); then part of the Russian occupation.',
             note_zh='俄罗斯于顿涅茨克州部分地区之附庸（D4 a：入记录，i2_t3），自宣告（2014年4月7日）至俄罗斯吞并（2022年9月30日）；其后为俄罗斯占领之一部。'),
        dict(name_en='Luhansk People\'s Republic (2014–2022)', name_zh='卢甘斯克人民共和国（2014—2022年）', type='client_state', start=2014, end=2022, admin_polity_ids=RUS,
             present_day_codes='UKR', wikidata='Q16746854', source_extra='',
             note_en='The Russian client in part of Luhansk oblast (D4 a: recorded, i2_t3), from its proclamation (27 April 2014) to Russia\'s annexation (30 September 2022); Plotnitsky was deposed with Russian backing in 2017.',
             note_zh='俄罗斯于卢甘斯克州部分地区之附庸（D4 a：入记录，i2_t3），自宣告（2014年4月27日）至俄罗斯吞并（2022年9月30日）；2017年普洛特尼茨基在俄罗斯支持下被废黜。'),
        dict(name_en='Russian-occupied territories of Ukraine (2022–)', name_zh='俄罗斯占领之乌克兰领土（2022年起）', type='military_occupation', start=2022, end='', admin_polity_ids=RUS,
             present_day_codes='UKR', wikidata='Q20094029', source_extra='',
             note_en='The land taken in the invasion of 2022 in the Donetsk, Luhansk, Zaporizhzhia, Kherson and Kharkiv oblasts, with the former client republics; Russia annexed four oblasts on 30 September 2022 (not recognised); its military-civil administrations are X0807.',
             note_zh='2022年入侵所占顿涅茨克、卢甘斯克、扎波罗热、赫尔松与哈尔科夫诸州之地，含原附庸共和国；俄罗斯于2022年9月30日吞并四州（未获承认）；其军事—民事行政当局见X0807。')]:
    extra = kw.pop('source_extra', '')
    d.add_administration(certainty='probable', source=W + (';' + extra if extra else ''), **kw)
# (Reichskommissariat Ostland, A0392 (S225), already lists Belarus; the Generalbezirk Weißruthenien needs no row of its own: the S223 G07-close item is met)

# ------------------------------------------------------------------ 9. relations and the Ukrainian lineage (D6 a)
REL = [(ICH, RUS, 'split_from', 1991, '', 'Independence decreed by Dudayev (1 November 1991), from the Checheno-Ingush ASSR of the RSFSR.', '杜达耶夫颁令独立（1991年11月1日），脱离俄罗斯联邦之车臣—印古什自治共和国。', 'probable'),
       (ICH, RUS, 'merged_into', 2000, '', 'Reconquered in the Second Chechen War; Russian direct rule (May 2000).', '于第二次车臣战争中被重新征服；俄罗斯直接统治（2000年5月）。', 'probable'),
       (GAG, MDA, 'split_from', 1991, '', 'Proclaimed from the Moldavian SSR (August 1990); de facto independent after the Soviet collapse.', '自摩尔达维亚苏维埃社会主义共和国宣告分立（1990年8月）；苏联解体后事实独立。', 'probable'),
       (GAG, MDA, 'merged_into', 1995, '', 'The autonomy law (in force 14 January 1995).', '自治法（1995年1月14日生效）。', 'probable'),
       (TRN, MDA, 'split_from', 1991, '', 'Declared independence on 25 August 1991, two days before Moldova; claimed by Moldova.', '1991年8月25日宣布独立，早于摩尔多瓦两日；摩尔多瓦主张其主权。', 'probable')]
existing = {(r['from_id'], r['to_id'], r['type']) for r in d.t['relations']}
for f_, t_, typ, s, e, en, zh, cert in REL:
    if (f_, t_, typ) not in existing:
        d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)
d.add_lineage('Ukraine', '乌克兰', [HET, UPR, UKR], source=W,
              note_en='The Cossack Hetmanate (1648–1659, 1666–1676), the Ukrainian People\'s Republic (1917–1920) and Ukraine (1991), which claims the Hetmanate and the UPR as its predecessors (the constitution\'s preamble; the UPR government-in-exile handed its insignia to President Kravchuk in 1992). Kievan Rus\' and its principalities are claimed by Russia, Ukraine and Belarus and stay outside any lineage (D6 a).',
              note_zh='哥萨克酋长国（1648—1659、1666—1676年）、乌克兰人民共和国（1917—1920年）与乌克兰（1991年），后者以前二者为其前身（宪法序言；1992年乌克兰人民共和国流亡政府向克拉夫丘克总统移交印信）。基辅罗斯及其诸公国为俄罗斯、乌克兰与白俄罗斯共同追溯，不归入任何谱系（D6 a）。')

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-19) and flags (§7c)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(USSR, 'Union of Soviet Socialist Republics', 'same', 'Q15180', 'Snapshots 1922–1991 (20,605.7 to 24,600.1 thousand km²; the war years 1942–1944 drawn without the occupied west)', '快照1922—1991年（20,605.7至24,600.1千平方公里；1942—1944年战时不含被占之西部）')
CW(RUS, 'Russian Federation', 'same', 'Q159', 'Snapshots 1992–2024 (16,908.8 to 16,948.1 thousand km²); Crimea included from 2014, the regions annexed in 2022 not drawn', '快照1992—2024年（16,908.8至16,948.1千平方公里）；2014年起含克里米亚，2022年吞并之诸州未绘')
CW(RUS, '(Russian Federation)', 'composite', 'Q159', 'S217 C134: a composite of the Russian Federation with the "Russian-occupied territories" layer (Abkhazia and South Ossetia, P01330 and P01321)', 'S217 C134：俄罗斯联邦与“俄罗斯占领区”图层（阿布哈兹与南奥塞梯，P01330与P01321）之复合体')
CW(UKR, 'Ukraine', 'same', 'Q598570', 'Snapshots 1992–2024 (590.2, in 2024 568.3 thousand km²); the layer carries the Wikidata item of Sloboda Ukraine (Q598570), not Ukraine (Q212); Crimea and the proxy-held Donbas are included to 2023', '快照1992—2024年（590.2，2024年568.3千平方公里）；图层所标为斯洛博达乌克兰之维基数据条目（Q598570），非乌克兰（Q212）；2023年前含克里米亚与代理人所据之顿巴斯')
CW(BLR, 'Republic of Belarus', 'same', 'Q184', 'Snapshots 1992–2024 (208.5 thousand km²); none for 1991', '快照1992—2024年（208.5千平方公里）；无1991年')
CW(MDA, 'Republic of Moldova', 'same', 'Q217', 'Snapshots 1992–2024 (27.3 thousand km²), without Transnistria (no layer of its own)', '快照1992—2024年（27.3千平方公里），不含德涅斯特河沿岸（无单独图层）')
CW(ICH, 'Chechen Republic', 'same', 'Q5187', 'Snapshots 1992–1995 (17.4 thousand km²) of Ichkeria; the snapshots of 2000–2005 are the Russian republic (date_check); the QID is Chechnya\'s', '快照1992—1995年（17.4千平方公里）为伊奇克里亚；2000—2005年之快照为俄罗斯之共和国（date_check）；QID为车臣之条目')
FLAGS = [(USSR, 1922, 1991, 'Flag of the Soviet Union.svg', 'Red Banner (flag of the Soviet Union)', '苏联国旗（红旗）', 'official',
          'The red flag with the gold hammer and sickle and star, first adopted in December 1922, fixed by the statutes of 1923 and 1924 and adjusted in 1936 and 1955 (enwiki "Flag of the Soviet Union").',
          '金色锤子镰刀与五角星之红旗，1922年12月首次通过，经1923与1924年法规确定，1936与1955年调整（英文维基“苏联国旗”）。'),
         (RUS, 1991, '', 'Flag of Russia.svg', 'White-blue-red tricolour', '白蓝红三色旗', 'official',
          'Adopted by the RSFSR after the August coup (22 August 1991) and kept by the Russian Federation; proportions and shades fixed by Yeltsin in 1993 (enwiki "Flag of Russia").',
          '八月政变后俄罗斯苏维埃联邦社会主义共和国采用（1991年8月22日），俄罗斯联邦沿用；1993年叶利钦确定比例与色调（英文维基“俄罗斯国旗”）。'),
         (UKR, 1992, '', 'Flag of Ukraine.svg', 'Blue-yellow bicolour', '蓝黄双色旗', 'official',
          'Flown over the Verkhovna Rada from September 1991 and adopted as the state flag on 28 January 1992 (enwiki "Flag of Ukraine").', '1991年9月起飘扬于最高拉达，1992年1月28日定为国旗（英文维基“乌克兰国旗”）。'),
         (BLR, 1991, 1995, 'Flag of Belarus (1918, 1991–1995).svg', 'White-red-white flag', '白红白旗', 'official',
          'The flag of the Belarusian People\'s Republic (1918), adopted on 19 September 1991 and replaced after the referendum of 1995 (enwiki "Flag of Belarus").', '白俄罗斯人民共和国（1918年）之旗，1991年9月19日采用，1995年公投后更换（英文维基“白俄罗斯国旗”）。'),
         (BLR, 1995, 2012, 'Flag of Belarus (1995–2012).svg', 'Red-green flag with the ornament', '带纹饰之红绿旗', 'official',
          'Adopted after the referendum of May 1995 (decree of 7 June 1995), modelled on the Byelorussian SSR flag without the hammer and sickle (enwiki).', '1995年5月公投后采用（1995年6月7日法令），仿白俄罗斯苏维埃社会主义共和国旗而去锤子镰刀（英文维基）。'),
         (BLR, 2012, '', 'Flag of Belarus.svg', 'Red-green flag with the ornament', '带纹饰之红绿旗', 'official',
          'The 1995 design with the dimensions and colours redefined by the State Committee for Standardisation in 2012 (enwiki "Flag of Belarus").', '1995年之图案，2012年国家标准化委员会重新确定尺寸与颜色（英文维基“白俄罗斯国旗”）。'),
         (MDA, 1991, '', 'Flag of Moldova.svg', 'Blue-yellow-red tricolour with the arms', '带国徽之蓝黄红三色旗', 'official',
          'Adopted by the Supreme Soviet of the Moldavian SSR on 27 April 1990, the arms (an eagle holding a cross) added later that year, and kept at independence (enwiki "Flag of Moldova").', '摩尔达维亚苏维埃社会主义共和国最高苏维埃1990年4月27日通过，同年加入国徽（衔十字架之鹰），独立后沿用（英文维基“摩尔多瓦国旗”）。'),
         (TRN, 1991, '', 'Flag of Transnistria (state).svg', 'Red-green-red flag with the hammer and sickle', '带锤子镰刀之红绿红旗', 'attested',
          'The flag of the Moldavian SSR (1952), kept by the Pridnestrovian republic from 1990 and defined by its state flag law (enwiki "Flag of Transnistria").', '摩尔达维亚苏维埃社会主义共和国之旗（1952年），德涅斯特河沿岸共和国自1990年沿用，并以其国旗法规定（英文维基“德涅斯特河沿岸国旗”）。'),
         (ICH, 1991, 2000, 'Flag of the Chechen Republic of Ichkeria.svg', 'Green flag with white and red stripes', '带白红条纹之绿旗', 'attested',
          'The green flag with white and red stripes flown by the Ichkerian government from 1991 (enwiki "Flag of Chechnya", historic flags); several variants were used.', '伊奇克里亚政府自1991年使用之带白红条纹之绿旗（英文维基“车臣旗”，历史旗帜）；曾用数种变体。')]
for pid, s, e, f, en, zh, evd, nen, nzh in FLAGS:
    d.add_flag(pid, start=s, end=e, commons_file=f, evidence=evd, source=W, name_en=en, name_zh=zh, certainty='probable', note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #24 USSR (P01087-04, kept as the anchor),
#     #23 United Kingdom 1816–1870 and #20 Roman Empire for the upper bound, #26 Ghana for the typical current state; the 20th century of G06 (Türkiye,
#     Azerbaijan, Georgia, Armenia), the RSFSR (S223) and the Baltic states (S225).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
OC = g('C', 'Ordinary for its region and time.', '同时代本地区之一般水平。')
RT = {}
RT[USSR] = [CC(g('C', 'NEP recovery from war communism to roughly prewar output by 1926.', '新经济政策使经济自战时共产主义恢复，1926年约及战前产量。'), g('B', 'The Red Army, victorious in the civil war, the largest army in Europe.', '内战获胜之红军，欧洲最大军队。'),
               g('A', 'Comintern and Soviet avant-garde art, film and architecture with worldwide influence.', '共产国际与苏联先锋派艺术、电影与建筑影响遍及世界。'), TC,
               g('C', 'A new federal party-state; Lenin\'s succession settled by faction struggle.', '新建之联邦党国；列宁之继承以派系斗争解决。'), g('C', 'Mass literacy campaigns and free schooling after the famine of 1921–1922.', '1921—1922年饥荒后推行扫盲运动与免费教育。')),
            CC(g('A', 'Five-year plans made it the third industrial producer (Magnitogorsk, the Dnieper dam).', '五年计划使其成为第三大工业生产国（马格尼托哥尔斯克、第聂伯水电站）。'), g('A', 'The largest tank and air forces of the 1930s, despite the purge of the officers.', '1930年代规模最大之坦克与空军，虽有军官清洗。'),
               g('A', 'Marxism–Leninism exported through the Comintern; socialist realism imposed.', '马克思列宁主义经共产国际输出；推行社会主义现实主义。'), g('B', 'Mass electrification and heavy engineering plants copied from abroad.', '大规模电气化与仿自外国之重型机械厂。'),
               g('C', 'Central planning by a vast bureaucracy, ruled through terror.', '庞大官僚机构实行中央计划，以恐怖统治。'), g('D', 'Famine of 1930–1933, the Great Purge and the Gulag.', '1930—1933年饥荒、大清洗与古拉格。')),
            CC(g('B', 'Factories evacuated east; war output outproduced Germany in tanks and guns.', '工厂东迁；战时坦克与火炮产量超过德国。'), g('S', 'Defeated the German army from Moscow and Stalingrad to Berlin.', '自莫斯科、斯大林格勒至柏林击败德军。'),
               g('B', 'Wartime film, music and literature (Shostakovich\'s Seventh).', '战时电影、音乐与文学（肖斯塔科维奇第七交响曲）。'), g('B', 'T-34 tank and Katyusha rocket launchers in mass production.', 'T-34坦克与“喀秋莎”火箭炮大量生产。'),
               g('C', 'Stalin\'s State Defence Committee ran the war economy.', '斯大林之国防委员会主持战时经济。'), g('D', 'About 27 million dead; mass deportations of whole peoples.', '死亡约2700万；整个民族遭大规模流放。')),
            CC(g('A', 'The world\'s second-largest industrial economy under central planning.', '计划经济下的世界第二大工业经济体。'), g('S', 'A nuclear superpower leading the Warsaw Pact across Eurasia.', '核超级大国，领导横跨欧亚的华约。'),
               g('A', 'Soviet ideology, literature and arts shaped the Eastern Bloc and many new states.', '苏联意识形态、文学与艺术深刻影响东方集团与众多新兴国家。'), g('A', 'First artificial satellite (Sputnik, 1957) and first human in space (1961).', '首颗人造卫星（1957年）与首次载人航天（1961年）。'),
               g('B', 'A vast central bureaucracy, but no rule-bound succession (1953) and law subordinate to the party.', '中央官僚机构庞大，但领导更替无章可循（1953年），法律从属于党。'), g('B', 'Universal schooling and health care; the famine of 1946–1947 and forced-labour camps.', '普及教育与医疗；1946—1947年饥荒与劳改营。')),
            CC(g('B', 'Second-largest economy, slowing into stagnation and grain imports.', '第二大经济体，增长放缓陷于停滞并进口粮食。'), g('S', 'Strategic nuclear parity with the United States; the largest conventional forces.', '与美国战略核均势；最大规模之常规部队。'),
               g('A', 'Bolshoi ballet, chess and Olympic dominance; its model followed across the Third World.', '大剧院芭蕾、国际象棋与奥运称雄；其模式为第三世界效仿。'), g('A', 'Salyut space stations and Soyuz; lagging in computing.', '礼炮号空间站与联盟号；计算机方面落后。'),
               g('B', 'Stable collective leadership and orderly successions in 1982–1985.', '集体领导稳定，1982—1985年更替有序。'), g('B', 'Universal health care, schooling and housing; male life expectancy fell.', '全民医疗、教育与住房；男性预期寿命下降。')),
            CC(g('C', 'Falling oil revenue, shortages and budget deficits.', '石油收入下滑、物资短缺与财政赤字。'), g('A', 'Still a nuclear superpower; withdrew from Afghanistan (1989).', '仍为核超级大国；撤出阿富汗（1989年）。'),
               g('A', 'Glasnost opened the press, history and the arts.', '公开性开放新闻、历史与艺术。'), g('B', 'Mir space station; the Chernobyl disaster (1986).', '和平号空间站；切尔诺贝利核灾难（1986年）。'),
               g('C', 'Reforms loosened party control without new institutions.', '改革放松党的控制而未建新制度。'), g('C', 'Services held but worsening shortages.', '服务维持而短缺加剧。')),
            CC(g('D', 'Output fell sharply; the planned economy broke down.', '产出锐减；计划经济崩溃。'), g('B', 'Nuclear arsenal intact, but army split by the republics.', '核武库完整，然军队为各共和国分割。'), g('B', 'Free press and open politics for the first time.', '首次出现自由新闻与开放政治。'), TC,
               g('D', 'Failed coup and the republics\' secession dissolved the state.', '政变失败与诸共和国分离致国家解体。'), g('C', 'Services continued amid shortages and rationing.', '服务在短缺与配给中维持。'))]
RT[RUS] = [CC(g('D', 'Shock therapy; hyperinflation of about 2,500 per cent in 1992.', '休克疗法；1992年恶性通胀约2500%。'), g('B', 'Inherited the Soviet nuclear arsenal and UN seat; army in decay.', '继承苏联核武库与联合国席位；军队衰败。'), g('B', 'Free press, publishing and a lively arts scene.', '新闻、出版自由，艺术繁荣。'), TC,
              g('D', 'Standoff between president and parliament ended by shelling (1993).', '总统与议会对峙以炮击告终（1993年）。'), g('D', 'Life expectancy collapsed; wages unpaid.', '预期寿命骤降；工资拖欠。')),
           CC(g('D', 'Loans-for-shares oligarchs and the default of 1998.', '贷款换股份之寡头与1998年违约。'), g('C', 'Lost the First Chechen War (1996).', '输掉第一次车臣战争（1996年）。'), g('B', 'Russian literature, music and cinema of world standing.', '俄罗斯文学、音乐与电影享誉世界。'), TC,
              g('C', 'Weak state, regional barons and a dominant presidency.', '国家虚弱，地方大员割据，总统专权。'), g('D', 'Low life expectancy, poverty and unpaid pensions.', '预期寿命低，贫困与拖欠养老金。')),
           CC(g('B', 'Oil-and-gas boom; a top-ten economy by PPP; reserves rebuilt.', '油气繁荣；按购买力平价居世界前十；外汇储备重建。'), g('A', 'Nuclear superpower; Georgia (2008), Crimea (2014), Syria (2015).', '核超级大国；格鲁吉亚（2008年）、克里米亚（2014年）、叙利亚（2015年）。'),
              g('B', 'Global Russian media and cultural reach; sport mega-events.', '俄语媒体与文化影响全球；大型体育赛事。'), g('B', 'Space launches, nuclear power exports and arms industry.', '航天发射、核电出口与军工业。'),
              g('C', 'Personal rule through the power vertical; elections not free.', '借权力垂直体系之个人统治；选举不自由。'), g('C', 'Living standards rose; pensions and health care improved.', '生活水平提高；养老与医疗改善。')),
           CC(g('C', 'War economy under sanctions; growth driven by arms spending.', '制裁下之战时经济；增长靠军费拉动。'), g('A', 'Largest war in Europe since 1945; occupies about a fifth of Ukraine at heavy cost.', '1945年后欧洲最大战争；以惨重代价占领乌克兰约五分之一。'),
              g('B', 'Russian culture abroad curtailed by boycotts.', '俄罗斯文化之海外影响因抵制而受限。'), g('B', 'Drones, missiles and electronic warfare adapted in war.', '战时改进无人机、导弹与电子战。'),
              g('D', 'Mass repression, censorship and mobilisation by decree.', '大规模镇压、审查与以法令动员。'), g('C', 'Payments to soldiers\' families; emigration of the educated.', '向军人家属发放补贴；知识人口外流。'))]
RT[UKR] = [CC(g('D', 'Output halved; hyperinflation above 10,000 per cent in 1993.', '产出减半；1993年恶性通胀逾10000%。'), g('C', 'Inherited a large Soviet army; gave up its nuclear weapons (1994).', '继承庞大苏军；放弃核武器（1994年）。'), OC, TC,
              g('C', 'New state built on the Soviet-era constitution.', '依苏联时期宪法建立新国家。'), g('C', 'Soviet-era services, with falling incomes.', '苏联时期之服务，收入下降。')),
           CC(g('C', 'Hryvnia (1996); growth from 2000 on steel and grain.', '格里夫纳（1996年）；2000年起依钢铁与粮食增长。'), g('C', 'Peacekeeping abroad; a shrinking army.', '海外维和；军队缩减。'), g('B', 'Ukrainian-language culture revived; the Orange Revolution.', '乌克兰语文化复兴；橙色革命。'), TC,
              g('C', 'Strong presidency; the Gongadze affair and rigged run-off.', '强势总统；贡加泽案与舞弊决选。'), OC),
           CC(g('C', 'Boom ended in the crash of 2008–2009 (GDP down 15 per cent).', '繁荣以2008—2009年崩溃告终（国内生产总值降15%）。'), g('C', 'Small reformed forces; no wars.', '经改革之小型部队；无战事。'), OC, TC,
              g('C', 'Feuding coalitions under the reformed constitution.', '修宪后联盟内斗不休。'), OC),
           CC(g('C', 'Stagnation and gas dependence on Russia.', '停滞，天然气依赖俄罗斯。'), g('D', 'Army hollowed out; Crimea lost without a fight (2014).', '军队空心化；2014年不战而失克里米亚。'), OC, TC,
              g('C', 'Yanukovych\'s power grab and Tymoshenko\'s imprisonment.', '亚努科维奇揽权，季莫申科入狱。'), OC),
           CC(g('C', 'Lost Donbas industry; recovered on farm and IT exports.', '失去顿巴斯工业；依农业与信息技术出口恢复。'), g('B', 'Rebuilt army held the Donbas front for eight years.', '重建之军队坚守顿巴斯前线八年。'), g('B', 'National revival in language, film and the church\'s autocephaly (2019).', '语言、电影与教会自主（2019年）之民族复兴。'), TC,
              g('B', 'Peaceful transfers of power (2014, 2019) and anti-corruption reforms.', '权力和平交接（2014、2019年）与反腐改革。'), OC),
           CC(g('D', 'GDP fell about 29 per cent in 2022; dependent on foreign aid.', '2022年国内生产总值约降29%；依赖外援。'), g('A', 'Repelled the assault on Kyiv; drove the Black Sea Fleet from the west.', '击退对基辅之进攻；将黑海舰队逐出西部海域。'),
              g('B', 'Wartime culture and worldwide solidarity.', '战时文化与全球声援。'), g('B', 'Pioneered mass drone warfare, at sea and in the air.', '率先大规模运用海空无人机作战。'),
              g('B', 'Institutions held under martial law; EU candidacy.', '战时状态下制度坚持运作；成为欧盟候选国。'), g('D', 'Millions displaced, cities shelled, the energy grid struck.', '数百万人流离失所，城市遭炮击，电网受袭。'))]
RT[BLR] = [CC(g('D', 'Collapse of Soviet demand; inflation.', '苏联需求崩溃；通货膨胀。'), g('C', 'Inherited Soviet forces; nuclear weapons handed to Russia.', '继承苏军；核武器移交俄罗斯。'), OC, TC,
              g('C', 'Parliamentary institutions with a Soviet-era government.', '议会制度与苏联时期之政府并存。'), OC),
           CC(g('D', 'Recession and price controls.', '经济衰退与价格管制。'), g('C', 'Small army; Russian bases.', '小型军队；俄罗斯基地。'), g('D', 'Belarusian-language schooling cut back after 1995.', '1995年后白俄罗斯语教育缩减。'), TC,
              g('C', 'President against parliament under the constitution of 1994.', '1994年宪法下总统与议会对立。'), OC),
           CC(g('C', 'State-run industry on Russian subsidies and refining.', '国营工业依赖俄罗斯补贴与炼油。'), g('C', 'Small army tied to Russia.', '依附俄罗斯之小型军队。'), OC, g('C', 'BelAZ trucks and IT park of regional note.', '别拉斯卡车与信息技术园具地区影响。'),
              g('C', 'Personal rule with a functioning administration; elections rigged.', '行政运转之个人统治；选举舞弊。'), g('B', 'Low inequality, universal health care and schooling; high HDI.', '不平等程度低，全民医疗与教育；人类发展指数高。')),
           CC(g('C', 'Sanctions; reliance on the Russian market.', '制裁；依赖俄罗斯市场。'), g('C', 'Hosted the invasion force (2022) and Russian nuclear arms.', '为入侵部队提供基地（2022年）并部署俄罗斯核武器。'), OC, TC,
              g('D', 'Mass arrests and over a thousand political prisoners.', '大规模逮捕，政治犯逾千。'), g('C', 'Services held; emigration of hundreds of thousands.', '服务维持；数十万人外流。'))]
RT[MDA] = [CC(g('D', 'Output more than halved; Europe\'s poorest country.', '产出减半以上；欧洲最贫穷国家。'), g('D', 'Lost the Transnistria War (1992).', '输掉德涅斯特河沿岸战争（1992年）。'), OC, TC,
              g('C', 'Semi-presidential institutions and peaceful transfers.', '半总统制制度与和平交接。'), g('D', 'Unpaid wages and mass emigration.', '拖欠工资与大规模外流。')),
           CC(g('C', 'Growth on remittances and wine exports.', '依侨汇与葡萄酒出口增长。'), g('D', 'Token army; neutrality.', '象征性军队；中立。'), OC, TC, g('C', 'Communist party dominance; the 2009 crackdown.', '共产党人党独大；2009年镇压。'), OC),
           CC(g('C', 'Remittance economy; the billion-dollar bank fraud (2014).', '侨汇经济；十亿美元银行欺诈案（2014年）。'), g('D', 'Token army; neutrality.', '象征性军队；中立。'), OC, TC, g('C', 'Oligarchic capture of state institutions.', '寡头俘获国家机构。'), OC),
           CC(g('C', 'Energy crisis and refugees after 2022; EU-funded reforms.', '2022年后能源危机与难民；欧盟资助之改革。'), g('D', 'Token army; Russian troops in Transnistria.', '象征性军队；俄军驻德涅斯特河沿岸。'), OC, TC,
              g('B', 'Clean elections, anti-corruption reform and EU accession talks.', '选举清廉、反腐改革与入盟谈判。'), OC)]
RT[TRN] = [CC(g('C', 'Held the MSSR\'s left-bank industry and power station.', '据有摩尔达维亚苏维埃共和国左岸之工业与电站。'), g('C', 'Won the war with Cossacks and the Russian 14th Army.', '借哥萨克与俄罗斯第14集团军赢得战争。'), OC, TC,
              g('C', 'Soviet-style councils under Smirnov.', '斯米尔诺夫治下之苏联式议会。'), OC),
           CC(g('C', 'Steel works and the Sheriff conglomerate on free Russian gas.', '依赖俄罗斯免费天然气之钢厂与“警长”集团。'), g('D', 'Small forces behind Russian peacekeepers.', '俄罗斯维和部队后之小型武装。'), OC, TC,
              g('D', 'Smirnov\'s clan rule; elections not free.', '斯米尔诺夫家族统治；选举不自由。'), OC),
           CC(g('D', 'Gas cut-off and economic emergency (2025).', '天然气断供与经济紧急状态（2025年）。'), g('D', 'Small forces; Russian garrison cut off since 2022.', '小型武装；2022年后俄驻军孤立。'), OC, TC,
              g('C', 'Contested elections; power shared with Sheriff.', '选举有竞争；与“警长”集团分享权力。'), OC)]
RT[ICH] = [CC(g('D', 'Economy collapsed; a haven for smuggling and crime.', '经济崩溃；走私与犯罪之渊薮。'), g('C', 'Seized Soviet arms; Dudayev\'s national guard.', '夺取苏军武器；杜达耶夫之国民卫队。'), OC, TC,
              g('D', 'Dudayev dissolved parliament; civil conflict with the opposition.', '杜达耶夫解散议会；与反对派内战。'), g('D', 'Unpaid wages, flight of the Russian population.', '拖欠工资，俄罗斯居民出走。')),
           CC(g('D', 'Ruined by war.', '为战争所毁。'), g('A', 'Defeated the Russian army and retook Grozny (1996).', '击败俄军并收复格罗兹尼（1996年）。'), OC, TC,
              g('C', 'Government waged war from the mountains.', '政府自山区作战。'), g('D', 'Tens of thousands of civilians killed; Grozny razed.', '数万平民遇难；格罗兹尼被夷平。')),
           CC(g('D', 'No reconstruction; kidnapping for ransom an industry.', '未能重建；绑架勒索成产业。'), g('C', 'Field commanders\' private armies.', '战地指挥官之私人武装。'), OC, TC,
              g('D', 'President defied by warlords; sharia courts (1999).', '总统遭军阀违抗；沙里亚法庭（1999年）。'), g('D', 'Mass poverty, kidnappings and public executions.', '普遍贫困、绑架与公开处决。'))]
RT[GAG] = [CC(g('D', 'A poor farming region dependent on Moldova and Russia.', '贫穷农业区，依赖摩尔多瓦与俄罗斯。'), g('D', 'Budjak battalion of local volunteers.', '本地志愿者之布贾克营。'), OC, TC,
              g('C', 'Own elected president and Supreme Soviet.', '自选总统与最高苏维埃。'), OC)]
RSRC = {USSR: W + ';' + BRIT_USSR_END, RUS: W + ';' + CNAS_PERS, UKR: W + ';' + BRIT_UKR_GOV, BLR: W + ';' + HRW_BLR, MDA: W, TRN: W + ';' + RIDL_TRN, ICH: W + ';' + RFE_TL, GAG: W + ';' + KOS_GAG}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        rate(sid, gr, RSRC[pid])
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in ALL:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
