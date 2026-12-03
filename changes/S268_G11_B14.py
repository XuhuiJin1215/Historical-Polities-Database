"""S268 — S3-G11-B14: the Republic of San Marino (special batch; standards v1.58; S250 screening R1 b, batch plan B14).
The start set by R1 b (Imperial and Papal Italy, F1 to 1530; F3 not met before); the 2,659 legacy rows of captains regent checked by script:
the 1,986 rows from 1530 against the official list of the Segreteria Istituzionale (reggenzadellarepubblica.sm, "Elenco Storico", the
listaCapitani data behind it, 2,647 entries with days), the English and Italian Wikipedia lists and, from October 1699, WorldStatesmen
"San Marino" (an independent list with days); the 673 rows before 1530 deleted with the earlier years (D1 a). Re-phasing, dated attributes,
codes, per-phase measures, events, the flag check, a relation, a record, crosswalk (Cliopatria v0.21, cloned 2026-11-23) and ratings (rubric v2.1).
PROPOSED 2026-11-23 (S268). Report notes/sessions/2026-11-23-S268-G11-B14.md. Templates: changes/S267_G11_B13c.py, changes/S254_G11_B4.py.

W11 (revised S199): the script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The start: 'a' 1530 (Charles V's settlement ends the F1 period; before it the commune held its mountain and, from 1463–1464, five
     castles of its own contado: F3 not met; nominal start 1291; the rows before 1530 deleted; X1113 the commune `filter`) | 'b' 1463
     (the castles won in the war with Sigismondo Malatesta read as F3; the rows 1463–1529 kept and checked).
  D2 Heads of government: 'a' none in the directorial periods (1906–1926, 1943–): the captains regent preside over the collegial
     Congress of State (A.3: presiding officer); only the fascist one-party years get a party leader and a head of government (Gozi) |
     'b' the Secretaries of State for Foreign Affairs as `head_of_government` from 1906 (parliamentary reading, about 17 rows).
  D3 Term dates: 'a' each row from the year of investiture to the year the term ended (an October term ends in the next year), with the
     days in the note | 'b' the legacy one-year rows (start = end = the year of investiture, as the consular years of S254 D4 a).

Run from the repo root:  python changes/S268_G11_B14.py   then  python scripts/validate.py
"""
import os, sys, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S268')
DATE = '2026-11-23'
W, IT, CLIO = 'enwiki', 'itwiki', 'cliopatria'
SE = 'reg.south_europe'
SMR, PAP, URB = 'P00615', 'P00317', 'P00719'
TAG = ('S3-G11-B14 (S268): ', 'S3-G11-B14（S268）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
X = 'exact'
CR = 'title.captain_regent'

# ------------------------------------------------------------------ sources (2026-11-23)
S = dict(
    OFF=('reggenza_elenco_b14', 'Segreteria Istituzionale della Repubblica di San Marino, "Reggenza della Repubblica – Elenco Storico" (the listaCapitani data behind the page: '
         '2,647 captains regent with the days of each term) (read in the built-in browser, S268)',
         'https://www.reggenzadellarepubblica.sm/pub1/ReggenzaSM/Capitani_Reggenti/Elenco_Storico.html',
         'Official list from 1 October 1244 to the regency of 1 October 2026 (Gerardo Giovagnoli, William Casali); terms 1 April – 1 October and 1 October – 1 April. '
         'Compared semester by semester from 1530 with the enwiki lists (S268): 869 of 986 semesters identical; the rest spelling variants, 12 different readings, '
         'two semesters (1895 October, 1899 April) filed under 1885 and 1889, three semesters missing (1801 October, 1964 April, 1983 October), a single captain '
         'for October 1931, and the irregular terms of 1739–1740, 1920 and 1957 given as regular semesters.'),
    WS=('ws_san_marino_b14', 'WorldStatesmen.org, "San Marino": chronology and the list of captains regent from 1 October 1699 with days (read in the built-in browser, S268)',
        'https://www.worldstatesmen.org/San_Marino.html',
        'c.1234–1443 under Montefeltro protection; 1291 independence recognised by the pope; 1443–1502 and 18 Aug 1503 – 1 Jan 1625 under Urbino protection; Jun–Oct 1502 '
        'and Dec 1502 – 18 Aug 1503 Cesare Borgia; 8 Oct 1600 statutes; 1 Jan 1625 – 28 Oct 1739 papal protection (formalised 1631); 17 Oct 1739 – 5 Feb 1740 Alberoni '
        '(papal governors, annexed to the Papal State from 28 Oct 1739); 5 Feb 1740 – 12 Feb 1797 papal protection; 12 Feb 1797 – 11 Apr 1814 under Napoleon\'s protection; '
        '11 Apr 1814 – 18 Mar 1860 papal protection; 22 Mar 1862 independence recognised by Italy; 25 Mar 1906 referendum (94%) ends oligarchic rule; PFS 10 Aug 1922 – '
        '28 Jul 1943, only legal party 1926 – 28 Jul 1943; Fascio Repubblicano state party 4 Apr – 21 Sep 1944; 10 Aug – 20 Sep 1944 German and 21 Sep – 20 Oct 1944 Allied '
        'occupation; the 1957 provisional government (Rovereta, 1–27 Oct 1957). Captains-regent 1699–2026 agree with enwiki in 633 of 653 semesters (the rest: '
        'replacements, Antonio Belluzzi 1901 and 1905, Giuseppe Arzilli 1922, fuller names).'),
    LS=('enwiki_itwiki_sanmarino_b14', 'English Wikipedia, "List of captains regent of San Marino" (1900–), "… 1500–1700", "… 1701–1900", "San Marino", "Fatti di Rovereta", '
        '"Sammarinese Fascist Party", "San Marino Secretary of State for Foreign and Political Affairs", "Battle of San Marino"; Italian Wikipedia, "Capitani reggenti dal 1501 al 1700", '
        '"… dal 1701 al 1900", "… dal 1901 al 2000", "… dal 2001", "Storia di San Marino", "Fatti di Rovereta", "San Marino" (read through the APIs, S268)',
        'https://it.wikipedia.org/wiki/Storia_di_San_Marino',
        'The commune: consuls from 1243/1244, laws 1263, the judgment of Palamede of Rimini (1291) for the exemption from the Montefeltro taxes, freed from feudal ties (1351); '
        'Fiorentino, Montegiardino, Serravalle and Domagnano granted by Pius II (1463), Faetano joined (1464): the borders since then. The Arengo not convened 1571–1906; the '
        'statutes of 8 October 1600; protection by the Papal State early in the 17th century; Alberoni 1739 – 5 February 1740; Napoleon\'s recognition (1797); Garibaldi (1849); '
        'the treaty of friendship with Italy (22 March 1862); the Arengo of 25 March 1906 and the electoral law of 5 May 1906; the PFS (founded 10 August 1922) in power from 1923, '
        'the other parties dissolved in 1926, dissolved itself 28 July 1943; the Fascio Repubblicano to September 1944; the left coalition 1945–1957; the fatti di Rovereta '
        '(19 September – 14 October 1957); women\'s vote (law of 29 April 1959, from 1 January 1960); Council of Europe 1988, UN 1992. Censuses: 1864 7,080; 1874 7,464; '
        '1899 9,359; 1947 12,100; residents 34,132 (31 July 2025).'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRC = ';'.join((W, IT, LS, WS))
SRC_R0 = ';'.join((OFF, W, IT))            # rows before October 1699
SRC_R1 = ';'.join((OFF, W, IT, WS))        # rows from October 1699


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    """A phase; short/long_ = (reason_en, reason_zh) for the Ph5 exceptions (the note opens with it)."""
    n = abs((int(e) if e else 2026) - int(s))
    if n < 10:
        r = short or ('a mandatory boundary (Ph2)', '强制分界（Ph2）')
        nen, nzh = f'Short phase: {r[0]}. ' + nen, f'短阶段：{r[1]}。' + nzh
    if n > 150:
        r = long_ or ('no datable turning point in the period', '期间无可确定年代之转折')
        nen, nzh = f'Long phase: {r[0]}. ' + nen, f'长阶段：{r[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 0. vocabulary
def g_(x):
    return f'{float(x):g}'
d.set_term('places', 'place.city_of_san_marino', lat=g_('43.9346'), lon=g_('12.4473'), wikidata='Q1848', source=W,
           reason='coordinates and QID from the enwiki API (S268)')
d.add_term('titles', id='title.leader_of_the_pfs', en='Leader of the Sammarinese Fascist Party', zh='圣马力诺法西斯党领袖',
           note_en='Giuliano Gozi, founder and head of the Partito Fascista Sammarinese (1922–1943), the only legal party from 1926',
           note_zh='朱利亚诺·戈齐，圣马力诺法西斯党（1922—1943年）之创立者与首领，该党1926年起为唯一合法政党', gender='n', source=LS)
d.add_term('titles', id='title.secretary_of_state_for_foreign_affairs_smr', en='Secretary of State for Foreign Affairs', zh='外交国务秘书',
           note_en='Segretario di Stato per gli Affari Esteri of San Marino, the senior member of the government and its de facto head',
           note_zh='圣马力诺外交国务秘书，政府之首席成员与事实上之首脑', gender='n', source=LS)

# ------------------------------------------------------------------ 1. the span (D1 a: from 1530, nominal start 1291)
assert [(s['start'], s['end']) for s in d.spans(SMR)] == [('1291', '')]
d.set_polity(SMR, source=SRC, enwiki='San Marino', wikidata='Q238', founder_en='', founder_zh='', present_day_codes='SMR', evidence_tier='A')
d.set_span(SMR, 1, start=1530, start_precision=X, end_precision='', certainty=C, source=SRC,
           note_en=TAG[0] + 'The Republic of San Marino, counted from 1530, when Charles V\'s settlement of Italy ended the F1 period of the communes (S250 R1 b): from then on '
           'the republic, governed by its Great and General Council and two captains regent elected each half-year, kept its own statutes, militia and envoys under the '
           'protection of Urbino (to 1625) and the popes, and is tested singly (I1, V1–V3). Before 1530 the commune held only its mountain and, from 1463–1464, the castles '
           'of Fiorentino, Montegiardino, Serravalle, Domagnano and Faetano within its own contado: F3 not met (D1 a; D1 b: 1463; the commune recorded, X1113). Cesare '
           'Borgia\'s occupations (1502–1503) fall before the start; Cardinal Alberoni\'s (17 October 1739 – 5 February 1740) and the German and Allied occupations '
           '(August – October 1944) lasted under a year (§3.3a). Nominal start: 1291 (the judgment of Palamede of Rimini upheld the commune\'s exemption from the '
           'Montefeltro taxes; consuls attested from 1243/1244, and the commune alone fails F3).',
           note_zh=TAG[1] + '圣马力诺共和国，自1530年起算，是年查理五世之意大利安排结束诸公社之F1时期（S250 R1 b）：此后共和国由大议会与每半年选出之两名执政官治理，'
           '在乌尔比诺（至1625年）与教宗保护下保有自己之法规、民兵与使节，单独检验（I1、V1—V3）。1530年前公社仅有其山，1463—1464年起又有其周边之菲奥伦蒂诺、蒙特贾尔迪诺、'
           '塞拉瓦莱、多马尼亚诺与法埃塔诺诸堡：不符F3（D1 a；D1 b：1463年；公社另有记录，X1113）。切萨雷·博尔贾之占领（1502—1503年）在起算之前；阿尔贝罗尼枢机'
           '（1739年10月17日—1740年2月5日）与德军及盟军（1944年8—10月）之占领均不足一年（§3.3a）。名义起始：1291年（里米尼之帕拉梅德裁决公社免缴蒙泰费尔特罗之赋税；'
           '1243/1244年起有执政官之记载，且公社一地不合F3）。')

# ------------------------------------------------------------------ 2. re-phasing (§1a; Ph2 a at the changes of government type, Ph3 and Ph4 elsewhere)
PH = d.rephase(SMR, [
    P(1530, 1600, 'Under the protection of Urbino', '乌尔比诺保护时期',
      'From Charles V\'s settlement of Italy (1530): a commune-republic of five castles under the protection of the dukes of Urbino, Fabiano del Monte\'s failed night attack (1543), '
      'the Arengo no longer convened after 1571, until the statutes of 1600.',
      '自查理五世之意大利安排（1530年）起：乌尔比诺公爵保护下拥五堡之公社共和国，法比亚诺·德尔蒙特夜袭未遂（1543年），1571年后不再召开家长大会，至1600年法规止。'),
    P(1600, 1740, 'The statutes of 1600', '1600年法规时期',
      'From the statutes of 8 October 1600 (Ph3: a fundamental law): a council of patrician families renewed by co-optation, papal protection after the devolution of Urbino '
      '(1625; formalised 1631), until Cardinal Alberoni\'s occupation and the restoration (5 February 1740).',
      '自1600年10月8日之法规（Ph3：根本法）起：以增补更新之贵族家族议会，乌尔比诺归还教廷（1625年；1631年正式化）后受教宗保护，至阿尔贝罗尼枢机之占领与复国（1740年2月5日）止。'),
    P(1740, 1797, 'From the restoration of 1740', '自1740年复国起',
      'From the restoration of 5 February 1740 (Ph3: after a foreign occupation that suspended normal government): the patrician republic under renewed papal protection, '
      'until Napoleon\'s recognition (1797).',
      '自1740年2月5日复国（Ph3：中断正常统治之外国占领之后）起：重受教宗保护之贵族共和国，至拿破仑之承认（1797年）止。'),
    P(1797, 1862, 'From Napoleon to the Kingdom of Italy', '自拿破仑至意大利王国',
      'From Napoleon\'s recognition and offer of territory (1797; Ph4: the conventional period): the refusal of the offer, recognition at the Congress of Vienna (1815), '
      'papal protection again, Garibaldi\'s refuge (1849), until the treaty of friendship with Italy (1862).',
      '自拿破仑之承认与赠地之议（1797年；Ph4：通行分期）起：辞谢赠地，维也纳会议之承认（1815年），复受教宗保护，加里波第避难（1849年），至与意大利之友好条约（1862年）止。'),
    P(1862, 1906, 'The treaty with Italy', '与意大利之条约时期',
      'From the treaty of friendship with Italy (22 March 1862; Ph4): an enclave of the Kingdom of Italy, the lira and stamps, emigration from a poor farming state, '
      'until the Arengo of 1906.',
      '自与意大利之友好条约（1862年3月22日；Ph4）起：意大利王国之飞地，里拉与邮票，贫穷农业国之移民，至1906年家长大会止。'),
    P(1906, 1926, 'From the Arengo of 1906', '自1906年家长大会起',
      'From the Arengo of 25 March 1906 (Ph2 a: the end of oligarchic rule): an elected Great and General Council, neutrality and the field hospital in the First World War, '
      'the parties of the post-war years and the fascists in power (1923), until the single-list election of 1926.',
      '自1906年3月25日之家长大会（Ph2 a：寡头统治之终结）起：民选大议会，第一次世界大战中之中立与野战医院，战后诸党与法西斯掌权（1923年），至1926年单一名单选举止。'),
    P(1926, 1943, 'The fascist regime', '法西斯政权',
      'From the single-list election of 1926 (Ph2 a: the other parties dissolved): Giuliano Gozi\'s one-party state on the Italian model, public works and the Rimini railway (1932), '
      'the racial law of 1942, until the fall of the PFS (28 July 1943).',
      '自1926年单一名单选举（Ph2 a：他党被解散）起：朱利亚诺·戈齐仿意大利模式之一党制国家，公共工程与里米尼铁路（1932年），1942年种族法，至圣马力诺法西斯党倒台（1943年7月28日）止。'),
    P(1943, 1957, 'War and the Committee of Freedom', '战争与自由委员会',
      'From the fall of the PFS (28 July 1943; Ph2 a): the refugees of the Gothic Line, the Allied bombing and the battle of September 1944, the communist–socialist governments '
      'from 1945 and the Italian blockade (1950), until the fatti di Rovereta (1957).',
      '自圣马力诺法西斯党倒台（1943年7月28日；Ph2 a）起：哥特防线之难民，1944年盟军轰炸与9月之战，1945年起之共产党—社会党政府与意大利之封锁（1950年），至罗韦雷塔事件（1957年）止。'),
    P(1957, '', 'From the fatti di Rovereta', '自罗韦雷塔事件起',
      'From the fatti di Rovereta (September – October 1957; Ph3: a crisis that suspended normal government): Christian Democratic coalitions, women\'s vote (1960), the Council '
      'of Europe (1988) and the United Nations (1992), banking, tourism and the association agreement with the European Union.',
      '自罗韦雷塔事件（1957年9—10月；Ph3：中断正常统治之危机）起：基督教民主党联合政府，妇女投票权（1960年），欧洲委员会（1988年）与联合国（1992年），银行业、旅游业与欧盟联系协定。')],
    source=SRC, reason='S268: San Marino from 1530 re-phased (D1 a)')
assert len(PH) == 9

# ------------------------------------------------------------------ 3. RULERS: the list check (D1 a, D3 a)
# 3a. the rows before 1530 deleted with the earlier years (D1 a)
pre = sorted([r for r in d.rulers(SMR) if int(r['start']) < 1530], key=lambda r: r['ruler_id'])
assert len(pre) == 673, len(pre)
for r in pre:
    d.delete_ruler(r['ruler_id'], source=W, reason='before the start of 1530 (S268 D1 a: the commune fails F3; the captains of 1244–1529 stay in the official list and in X1113)')

# 3b. the rows from 1530, grouped by year in ID order: two April captains, then two October captains (checked against the official list,
#     the Wikipedias and, from October 1699, WorldStatesmen; the semester order of every year confirmed by the name check, S268)
rows = sorted(d.rulers(SMR), key=lambda r: r['ruler_id'])
BY = collections.defaultdict(list)
for r in rows:
    BY[int(r['start'])].append(r)
assert sorted(BY) == list(range(1530, 2027)) and all(len(BY[y]) == 4 for y in range(1530, 2026)) and len(BY[2026]) == 2
SEM = {}
for y, L in BY.items():
    for i, r in enumerate(L):
        SEM[r['ruler_id']] = (y, 'A' if i < 2 else 'O')
MON = {'A': ('1 April', '1 October', '4月1日', '10月1日'), 'O': ('1 October', '1 April', '10月1日', '4月1日')}
def term_note(y, s):
    a, b, za, zb = MON[s]
    if s == 'A':
        return f'Term {a} – {b} {y}.', f'任期{y}年{za}—{zb}。'
    return f'Term {a} {y} – {b} {y + 1}.', f'任期{y}年{za}—{y + 1}年{zb}。'
# corrections (the official list, itwiki and WorldStatesmen agree against the legacy and enwiki spelling)
FIX = {'R012460': ('Antonio Bellucci', 'Antonio Belluzzi', '安东尼奥·贝卢佐'),
       'R012474': ('Antonio Bellucci', 'Antonio Belluzzi', '安东尼奥·贝卢佐'),
       'R012543': ('Giovanni Arzilli', 'Giuseppe Arzilli', '朱塞佩·阿尔齐利')}
# readings kept against the official list (en, it and, from 1699, WorldStatesmen agree), and other notes: id -> (expected name, certainty, note_en, note_zh)
OFFN = 'The official list reads'
VAR = {
    'R011029': ('Carlo di Francesco Lunardini', PR, f'{OFFN} "Carlo di Francesco Belluzzi"; enwiki and itwiki "Lunardini".', '官方名单作“卡洛·迪·弗朗切斯科·贝卢佐”；英文与意大利文维基作“卢纳尔迪尼”。'),
    'R011075': ('Gio. Antonio di Antonio', PR, f'{OFFN} "Gio Antonio Leonardelli" (perhaps the same man by surname).', '官方名单作“乔·安东尼奥·莱奥纳尔代利”（或为同一人之姓氏）。'),
    'R011543': ('Giambattista Zampini', PR, f'{OFFN} "Giambattista Tosini"; enwiki and itwiki "Zampini".', '官方名单作“詹巴蒂斯塔·托西尼”；英文与意大利文维基作“赞皮尼”。'),
    'R011671': ('Pietro Francini', C, f'{OFFN} "Pietro Arancini"; WorldStatesmen "Francini".', '官方名单作“彼得罗·阿兰奇尼”；WorldStatesmen作“弗兰奇尼”。'),
    'R011697': ('Pietro Francini', C, f'{OFFN} "Pietro Arancini"; WorldStatesmen "Francini".', '官方名单作“彼得罗·阿兰奇尼”；WorldStatesmen作“弗兰奇尼”。'),
    'R011713': ('Pietro Francini', C, f'{OFFN} "Pietro Arancini"; WorldStatesmen "Francini".', '官方名单作“彼得罗·阿兰奇尼”；WorldStatesmen作“弗兰奇尼”。'),
    'R011695': ('Melchiorre Martelli', C, f'{OFFN} "Gaspare Calbini"; WorldStatesmen and the Wikipedias "Melchiorre Martelli".', '官方名单作“加斯帕雷·卡尔比尼”；WorldStatesmen与维基作“梅尔基奥雷·马尔泰利”。'),
    'R011723': ('Girolamo Martelli', C, f'{OFFN} "Marino Beni"; WorldStatesmen and the Wikipedias "Girolamo Martelli".', '官方名单作“马里诺·贝尼”；WorldStatesmen与维基作“吉罗拉莫·马尔泰利”。'),
    'R011779': ('Lodovico Anatucci', C, f'{OFFN} "Lodovico Amatucci".', '官方名单作“洛多维科·阿马图奇”。'),
    'R011793': ('Lodovico Anatucci', C, f'{OFFN} "Lodovico Amatucci".', '官方名单作“洛多维科·阿马图奇”。'),
    'R011801': ('Giovanni Maria Giangi', C, f'{OFFN} "Gio Marino Giangi".', '官方名单作“乔·马里诺·贾尼”。'),
    'R011832': ('Giovanni Maria Giangi', C, f'{OFFN} "Gio. Marino Giangi".', '官方名单作“乔·马里诺·贾尼”。'),
    'R011860': ('Giovanni Maria Giangi', C, f'{OFFN} "Gio Marino Giangi".', '官方名单作“乔·马里诺·贾尼”。'),
    'R011890': ('Giacomo Begni', C, f'{OFFN} "Giacomo Antonio Begni".', '官方名单作“贾科莫·安东尼奥·贝尼”。'),
    'R012121': ('Matteo Martelli', C, f'{OFFN} "Matteo Martinelli"; WorldStatesmen "Martelli".', '官方名单作“马泰奥·马尔蒂内利”；WorldStatesmen作“马尔泰利”。'),
    'R012241': ('Costanzo Damiani', C, f'{OFFN} "Costantino Damiani".', '官方名单作“科斯坦蒂诺·达米亚尼”。'),
    'R012274': ('Gaetano Belluzzi', C, 'Represented for most of his term by Filippo Belluzzi (enwiki).', '任期大部分时间由菲利波·贝卢佐代理（英文维基）。'),
    'R012396': ('Antonio Michetti', PR, f'{OFFN} "Antonio Michelotti"; WorldStatesmen and the Wikipedias "Michetti".', '官方名单作“安东尼奥·米凯洛蒂”；WorldStatesmen与维基作“米凯蒂”。'),
    'R012508': ('Ciro Belluzzi', C, 'Spelt "Cirro" in enwiki, itwiki and WorldStatesmen; the official list "Ciro".', '英文与意大利文维基及WorldStatesmen作“奇罗”之异写“Cirro”；官方名单作“Ciro”。'),
    'R012522': ('Egisto Morri', C, f'{OFFN} "Egidio Morri".', '官方名单作“埃吉迪奥·莫里”。'),
    'R012590': ('Marino Rossi', C, f'{OFFN} "Mario Rossi".', '官方名单作“马里奥·罗西”。'),
    'R012593': ('Marino Michelotti', C, f'{OFFN} "Marino Micheloni".', '官方名单作“马里诺·米凯洛尼”。'),
    'R012757': ('Giuseppe Della Balda', C, f'{OFFN} "Giuseppe Maria Della Balda".', '官方名单作“朱塞佩·马里亚·德拉巴尔达”。'),
    'R012795': ('Severiano Tura', C, f'{OFFN} "Severino Tura".', '官方名单作“塞韦里诺·图拉”。'),
    'R012816': ('Cesare Gasperoni', C, f'{OFFN} "Cesare Antonio Gasperoni".', '官方名单作“切萨雷·安东尼奥·加斯佩罗尼”。'),
    'R012875': ('Cesare Gasperoni', C, f'{OFFN} "Cesare Antonio Gasperoni".', '官方名单作“切萨雷·安东尼奥·加斯佩罗尼”。'),
    'R012874': ('Fausta Morganti', C, f'{OFFN} "Fausta Simona Morganti".', '官方名单作“福斯塔·西莫娜·莫尔甘蒂”。'),
    'R012826': ('Patrizia Busignani', C, f'{OFFN} and itwiki "Patricia Busignani"; enwiki and WorldStatesmen "Patrizia".', '官方名单与意大利文维基作“Patricia”；英文维基与WorldStatesmen作“Patrizia”。'),
    'R012884': ('Mirko Tomassoni', C, f'{OFFN} "Mirco Tommassoni", WorldStatesmen "Mirco Tomassoni".', '官方名单作“Mirco Tommassoni”，WorldStatesmen作“Mirco Tomassoni”。'),
    'R012928': ('Mirko Tomassoni', C, f'{OFFN} "Mirco Tommassoni", WorldStatesmen "Mirco Tomassoni".', '官方名单作“Mirco Tommassoni”，WorldStatesmen作“Mirco Tomassoni”。')}
for rid, nm in (('R012060', 'Mariano Begni'), ('R012061', 'Antonio Capicchioni'), ('R012710', 'Marino Benedetto Belluzzi'), ('R012711', 'Eusebio Reffi'),
                ('R012788', 'Renzo Renzi'), ('R012789', 'Germano De Biagi')):
    VAR[rid] = (nm, C, 'Missing from the official list; WorldStatesmen and the Wikipedias agree.', '官方名单缺载；WorldStatesmen与维基一致。')
for rid, nm, y in (('R012436', 'Federico Gozi', 1885), ('R012437', 'Vincenzo Mularoni', 1885), ('R012450', 'Gemino Gozi', 1889), ('R012451', 'Giacomo Marcucci', 1889)):
    VAR[rid] = (nm, C, f'Filed under {y} in the official list (a clerical slip); WorldStatesmen and the Wikipedias agree on this term.', f'官方名单误列于{y}年；WorldStatesmen与维基于此任期一致。')
# irregular terms and replacements: id -> (expected name, start, end, certainty, note_en, note_zh); the replacements added in 3c
IRR = {
    'R011045': ('Pier Paolo Bonelli', 1547, 1548, PR, 'Term from 1 October 1547; replaced on 23 February 1548 by Bartolo Belluzzi (enwiki).', '任期自1547年10月1日起；1548年2月23日由巴尔托洛·贝卢佐接替（英文维基）。'),
    'R011224': ('Camillo Bonelli', 1592, 1592, PR, 'Term from 1 October 1592; replaced later in 1592 by Giovanni Paolo Belluzzi (enwiki).', '任期自1592年10月1日起；同年稍后由乔瓦尼·保罗·贝卢佐接替（英文维基）。'),
    'R011493': ('Antonio Ricci', 1659, 1660, PR, 'Term from 1 October 1659; died in 1660 and was replaced by Francesco Angeli (enwiki).', '任期自1659年10月1日起；1660年卒，由弗朗切斯科·安杰利接替（英文维基）。'),
    'R011731': ('Baldassarre Tini', 1719, 1719, C, 'Term from 1 April 1719; died in office in 1719 and was replaced by Francesco Moracci (enwiki, WorldStatesmen).', '任期自1719年4月1日起；1719年卒于任上，由弗朗切斯科·莫拉奇接替（英文维基、WorldStatesmen）。'),
    'R011812': ('Gian Giacomo Angeli', 1739, 1739, C, 'Term 1 – 18 October 1739, ended by Cardinal Alberoni\'s occupation; Angeli then served the cardinal as gonfalonier to 28 October (WorldStatesmen).', '任期1739年10月1日—18日，因阿尔贝罗尼枢机之占领而止；其后安杰利为枢机任旗手至10月28日（WorldStatesmen）。'),
    'R011813': ('Alfonso Giangi', 1739, 1739, C, 'Term 1 – 18 October 1739, ended by Cardinal Alberoni\'s occupation (WorldStatesmen).', '任期1739年10月1日—18日，因阿尔贝罗尼枢机之占领而止（WorldStatesmen）。'),
    'R011814': ('Marino Enea Bonelli', 1740, 1740, C, 'Term 5 February – 1 October 1740, from the restoration of the republic (enwiki, itwiki, WorldStatesmen; the official list gives 1 April).', '任期1740年2月5日—10月1日，自共和国恢复起（英文与意大利文维基、WorldStatesmen；官方名单作4月1日）。'),
    'R011815': ('Alfonso Giangi', 1740, 1740, C, 'Term 5 February – 1 October 1740, from the restoration of the republic (enwiki, itwiki, WorldStatesmen; the official list gives 1 April).', '任期1740年2月5日—10月1日，自共和国恢复起（英文与意大利文维基、WorldStatesmen；官方名单作4月1日）。'),
    'R011967': ('Francesco Antonio Casali', 1778, 1778, C, 'Term from 1 April 1778; died in office in 1778 and was replaced by Alessandro Martelli (enwiki, WorldStatesmen).', '任期自1778年4月1日起；1778年卒于任上，由亚历山德罗·马尔泰利接替（英文维基、WorldStatesmen）。'),
    'R012194': ('Francesco Maria Belluzzi', 1835, 1835, C, 'Term from 1 April 1835; died in office in 1835 and was replaced by Raffaele Gozi (enwiki, WorldStatesmen).', '任期自1835年4月1日起；1835年卒于任上，由拉法埃莱·戈齐接替（英文维基、WorldStatesmen）。'),
    'R012430': ('Pietro Tonnini', 1894, 1894, C, 'Term 1 April – 22 August 1894 (died); replaced by Giuliano Belluzzi (enwiki, WorldStatesmen).', '任期1894年4月1日—8月22日（卒）；由朱利亚诺·贝卢佐接替（英文维基、WorldStatesmen）。'),
    'R012534': ('Marino Rossi', 1920, 1920, C, 'Term 1 April – 5 December 1920: no regents were installed on 1 October amid the post-war unrest (WorldStatesmen; itwiki after Libertas).', '任期1920年4月1日—12月5日：战后动荡中10月1日未能就职新执政官（WorldStatesmen；意大利文维基据Libertas）。'),
    'R012535': ('Ciro Francini', 1920, 1920, C, 'Term 1 April – 5 December 1920 (WorldStatesmen; itwiki after Libertas).', '任期1920年4月1日—12月5日（WorldStatesmen；意大利文维基据Libertas）。'),
    'R012536': ('Carlo Balsimelli', 1920, 1921, C, 'Term 5 December 1920 – 1 April 1921 (WorldStatesmen, enwiki, itwiki; the official list gives 1 October).', '任期1920年12月5日—1921年4月1日（WorldStatesmen、英文与意大利文维基；官方名单作10月1日）。'),
    'R012537': ('Simone Michelotti', 1920, 1921, C, 'Term 5 December 1920 – 1 April 1921 (WorldStatesmen, enwiki, itwiki; the official list gives 1 October).', '任期1920年12月5日—1921年4月1日（WorldStatesmen、英文与意大利文维基；官方名单作10月1日）。'),
    'R012575': ('Marino Lonfernini', 1930, 1930, C, 'Term 1 April – 10 September 1930 (died); replaced by Turiddu Foschi (enwiki, WorldStatesmen).', '任期1930年4月1日—9月10日（卒）；由图里杜·福斯基接替（英文维基、WorldStatesmen）。'),
    'R012682': ('Giordano Giacomini', 1957, 1957, C, 'Term 1 April – 11 October 1957: prolonged when the council was dissolved without electing successors, to the end of the fatti di Rovereta (itwiki, WorldStatesmen).', '任期1957年4月1日—10月11日：议会解散而未选出继任者，任期延至罗韦雷塔事件结束（意大利文维基、WorldStatesmen）。'),
    'R012683': ('Primo Marani', 1957, 1957, C, 'Term 1 April – 11 October 1957, prolonged during the fatti di Rovereta (itwiki, WorldStatesmen).', '任期1957年4月1日—10月11日，于罗韦雷塔事件中延长（意大利文维基、WorldStatesmen）。'),
    'R012684': ('Marino Valdes Franciosi', 1957, 1958, C, 'Term 27 October 1957 – 1 April 1958, after the provisional government of Rovereta (1–27 October) (enwiki, WorldStatesmen; the official list gives 1 October).', '任期1957年10月27日—1958年4月1日，继罗韦雷塔临时政府（10月1日—27日）之后（英文维基、WorldStatesmen；官方名单作10月1日）。'),
    'R012685': ('Federico Micheloni', 1957, 1958, C, 'Term 27 October 1957 – 1 April 1958 (enwiki, WorldStatesmen; the official list gives 1 October).', '任期1957年10月27日—1958年4月1日（英文维基、WorldStatesmen；官方名单作10月1日）。')}
N_SET = N_FIX = 0
for r in rows:
    rid = r['ruler_id']; y, s = SEM[rid]
    src = SRC_R1 if (y, s) >= (1699, 'O') else SRC_R0
    f = dict(start_precision=X, end_precision=X, is_acting=F, certainty=C, start=str(y), end=str(y if s == 'A' else y + 1))
    f['note_en'], f['note_zh'] = term_note(y, s)
    if rid in FIX:
        old, new, zh = FIX[rid]
        assert r['name_en'] == old, (rid, r['name_en'])
        f.update(name_en=new, name_zh=zh)
        f['note_en'] += f' Name corrected from "{old}" (the official list, itwiki and WorldStatesmen).'
        f['note_zh'] += f'姓名由“{old}”更正（官方名单、意大利文维基与WorldStatesmen）。'
        N_FIX += 1
    if rid in VAR:
        nm, cert, nen, nzh = VAR[rid]
        assert r['name_en'] == nm, (rid, r['name_en'], nm)
        f['certainty'] = cert; f['note_en'] += ' ' + nen; f['note_zh'] += nzh
    if rid in IRR:
        nm, a_, b_, cert, nen, nzh = IRR[rid]
        assert r['name_en'] == nm and int(r['start']) == a_, (rid, r['name_en'], nm)
        f.update(start=str(a_), end=str(b_), certainty=cert, note_en=nen, note_zh=nzh)
    if rid in ('R012958', 'R012959'):                     # the regents of April – October 2026
        assert r['end'] == ''
    d.set_ruler(rid, source=src, reason='checked against the official list (S268 list check, D3 a)', **f); N_SET += 1
assert N_FIX == 3

# 3c. replacements and the regents of October 2026 added; the fascist party leader and head of government (A.3, D2 a)
ZH = {r['name_en']: r['name_zh'] for r in d.t['rulers'] if r['polity_id'] == SMR}
N_ADD = 0
def add(role, title, en, zh, s, e, nen, nzh, src, cert=C, ep=X):
    global N_ADD
    d.add_ruler(SMR, source=src, role=role, title_id=title, name_en=en, name_zh=zh or ZH[en], start=str(s), end=str(e), start_precision=X, end_precision=ep,
                is_acting=F, certainty=cert, note_en=nen, note_zh=nzh); N_ADD += 1
HS = 'head_of_state'
for en, zh, s, e, cert, src, nen, nzh in [
        ('Bartolo Belluzzi', None, 1548, 1548, PR, W, 'Term 23 February – 1 April 1548, replacing Pier Paolo Bonelli (enwiki).', '任期1548年2月23日—4月1日，接替皮埃尔·保罗·博内利（英文维基）。'),
        ('Giovanni Paolo Belluzzi', '乔瓦尼·保罗·贝卢佐', 1592, 1593, PR, W, 'Replaced Camillo Bonelli later in 1592, to 1 April 1593 (enwiki).', '1592年稍后接替卡米洛·博内利，至1593年4月1日（英文维基）。'),
        ('Francesco Angeli', None, 1660, 1660, PR, W, 'Replaced Antonio Ricci after his death in 1660, to 1 April 1660 (enwiki).', '1660年安东尼奥·里奇卒后接替之，至1660年4月1日（英文维基）。'),
        ('Francesco Moracci', None, 1719, 1719, C, ';'.join((W, WS)), 'Replaced Baldassarre Tini after his death in 1719, to 1 October 1719 (enwiki, WorldStatesmen).', '1719年巴尔达萨雷·蒂尼卒后接替之，至1719年10月1日（英文维基、WorldStatesmen）。'),
        ('Alessandro Martelli', '亚历山德罗·马尔泰利', 1778, 1778, C, ';'.join((W, WS)), 'Replaced Francesco Antonio Casali after his death in 1778, to 1 October 1778 (enwiki, WorldStatesmen).', '1778年弗朗切斯科·安东尼奥·卡萨利卒后接替之，至1778年10月1日（英文维基、WorldStatesmen）。'),
        ('Raffaele Gozi', None, 1835, 1835, C, ';'.join((W, WS)), 'Replaced Francesco Maria Belluzzi after his death in 1835, to 1 October 1835 (enwiki, WorldStatesmen).', '1835年弗朗切斯科·马里亚·贝卢佐卒后接替之，至1835年10月1日（英文维基、WorldStatesmen）。'),
        ('Giuliano Belluzzi', None, 1894, 1894, C, ';'.join((W, WS)), 'Term 22 August – 1 October 1894, replacing Pietro Tonnini (enwiki, WorldStatesmen).', '任期1894年8月22日—10月1日，接替彼得罗·托尼尼（英文维基、WorldStatesmen）。'),
        ('Turiddu Foschi', '图里杜·福斯基', 1930, 1930, C, ';'.join((W, WS)), 'Term 16 September – 1 October 1930, replacing Marino Lonfernini (enwiki, WorldStatesmen).', '任期1930年9月16日—10月1日，接替马里诺·隆费尔尼尼（英文维基、WorldStatesmen）。'),
        ('Gerardo Giovagnoli', '杰拉尔多·焦瓦尼奥利', 2026, '', C, SRC_R1, 'Term 1 October 2026 – 1 April 2027 (PSD; the official list, enwiki, itwiki, WorldStatesmen).', '任期2026年10月1日—2027年4月1日（社会民主党；官方名单、英文与意大利文维基、WorldStatesmen）。'),
        ('William Casali', '威廉·卡萨利', 2026, '', C, SRC_R1, 'Term 1 October 2026 – 1 April 2027 (PDCS; the official list, enwiki, itwiki, WorldStatesmen).', '任期2026年10月1日—2027年4月1日（基督教民主党；官方名单、英文与意大利文维基、WorldStatesmen）。')]:
    add(HS, CR, en, zh, s, e, nen, nzh, src, cert=cert, ep=X if e != '' else '')
SRC_G = ';'.join((W, IT, LS, WS))
add('party_leader', 'title.leader_of_the_pfs', 'Giuliano Gozi', None, 1926, 1943,
    'Founder (10 August 1922) and leader of the Sammarinese Fascist Party, the only legal party from 1926 until its dissolution (28 July 1943); recorded for the one-party years (A.3, D2 a).',
    '圣马力诺法西斯党之创立者（1922年8月10日）与领袖，该党1926年起为唯一合法政党，至1943年7月28日解散；仅录一党制年份（A.3，D2 a）。', SRC_G)
add('head_of_government', 'title.secretary_of_state_for_foreign_affairs_smr', 'Giuliano Gozi', None, 1926, 1943,
    'Secretary of State for Foreign Affairs 1918–1943 (with the interior), the head of the government; recorded for the one-party years (A.3, D2 a).',
    '1918—1943年任外交国务秘书（兼内政），为政府首脑；仅录一党制年份（A.3，D2 a）。', SRC_G)

# ------------------------------------------------------------------ 4. attributes (§7): the legacy undated rows replaced by dated rows
for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == SMR]:
    d.delete_attribute(SMR, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows from 1530, checked in the batch (§7)', source=W)
def A(attr, val, role, s, e, nen, nzh, cert=C, primary=T, src=SRC):
    d.add_attribute(SMR, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src)
A('government_type', 'gov.rep.oligarchic', '', 1530, 1906, 'The Great and General Council of sixty, renewed by co-optation among patrician families, elected two captains regent each half-year; the Arengo of heads of family not convened after 1571',
  '六十人大议会于贵族家族中以增补更新，每半年选出两名执政官；1571年后不再召开家长大会')
A('government_type', 'gov.rep.directorial', '', 1906, 1926, 'After the Arengo (25 March 1906) an elected council; the two captains regent head the state and preside over the government',
  '家长大会（1906年3月25日）后议会民选；两名执政官为国家元首并主持政府', primary=F)
A('government_type', 'gov.party', '', 1926, 1943, 'The Sammarinese Fascist Party the only legal party (1926 – 28 July 1943); the captains regent fascists, Giuliano Gozi head of the party and the government',
  '圣马力诺法西斯党为唯一合法政党（1926年—1943年7月28日）；执政官皆为法西斯党人，朱利亚诺·戈齐为党与政府首脑', primary=F)
A('government_type', 'gov.rep.directorial', '', 1943, '', 'A diarchic directorial republic: the captains regent preside over the Congress of State, which answers to the elected Great and General Council (D2 a); the Fascio Repubblicano\'s months of 1944 under a year',
  '二元委员会制共和国：执政官主持对民选大议会负责之国务会议（D2 a）；1944年法西斯共和派之数月不足一年', primary=F)
A('ethnic_group', 'eth.sammarinese', 'ruling', 1530, '', 'The Sammarinese citizens; the patrician families of the council to 1906', '圣马力诺公民；至1906年为议会之贵族家族')
A('language', 'lang.italian', 'majority', 1530, '', 'The Romagnol dialect of San Marino and Italian', '圣马力诺之罗马涅方言与意大利语', cert=PR)
A('language', 'lang.latin', 'official', 1530, 1797, 'Latin, the language of the statutes (1600) and of acts', '拉丁语，法规（1600年）与文书之语言', cert=PR, primary=F)
A('language', 'lang.italian', 'official', 1530, '', 'Italian in the council\'s records and, later, the language of the state', '意大利语用于议会记录，后为国家语言', cert=PR, primary=F)
A('religion', 'rel.catholicism', 'official', 1530, '', 'Catholicism, the religion of the republic of Saint Marinus', '天主教，圣马力诺斯共和国之宗教')
A('capital', 'place.city_of_san_marino', 'seat', 1530, '', 'The City of San Marino on Monte Titano, seat of the council and the Palazzo Pubblico', '蒂塔诺山上之圣马力诺市，议会与公共宫所在')

# ------------------------------------------------------------------ 5. names, relations
d.add_name(SMR, 'official', 'Most Serene Republic of San Marino', '最尊贵的圣马力诺共和国', start=1530, source=SRC,
           note_en='Serenissima Repubblica di San Marino (Serenissima Respublica Sancti Marini), the style made statutory in 1491 (WorldStatesmen)',
           note_zh='“最尊贵的圣马力诺共和国”，1491年定为法定称号（WorldStatesmen）')
d.add_relation(SMR, PAP, 'split_from', start='1530', certainty=PR, source=SRC,
               note_en='A commune of the papal Montefeltro under the protection of Urbino, tested singly after Charles V\'s settlement (I1)',
               note_zh='受乌尔比诺保护之教宗蒙泰费尔特罗地区公社，查理五世之安排后单独检验（I1）')

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
if any(r['scope_id'] == SMR for r in d.t['measures']):
    d.delete_measure(SMR, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
AREA = ('0.061', '61 km², the borders since 1463–1464 (enwiki; Cliopatria\'s 1797–1799 polygon is 47 km²)', '61平方公里，1463—1464年以来之疆界（英文维基；Cliopatria 1797—1799年之多边形为47平方公里）')
MEAS = [  # (area year, population (m), year, method, certainty, source, note_en, note_zh)
    (1550, 0.003, 1550, 'estimate', DI, W, 'about 3,000 (rough estimate)', '约3000人（粗略估计）'),
    (1700, 0.004, 1700, 'estimate', DI, W, 'about 4,000 (rough estimate)', '约4000人（粗略估计）'),
    (1770, 0.005, 1770, 'estimate', DI, W, 'about 5,000 (rough estimate)', '约5000人（粗略估计）'),
    (1830, 0.006, 1830, 'estimate', DI, W, 'about 6,000 (rough estimate, before the first census)', '约6000人（首次人口普查前之粗略估计）'),
    (1864, 0.00708, 1864, 'census', C, IT, '7,080 at the first census (1864)', '首次人口普查（1864年）7080人'),
    (1915, 0.0105, 1915, 'estimate', PR, IT, 'about 10,500 (between the censuses of 1899, 9,359, and 1947)', '约10500人（介于1899年普查之9359人与1947年普查之间）'),
    (1935, 0.0115, 1935, 'estimate', PR, IT, 'about 11,500 (between the censuses of 1899 and 1947)', '约11500人（介于1899年与1947年普查之间）'),
    (1947, 0.0121, 1947, 'census', C, IT, '12,100 at the census of 1947', '1947年普查12100人'),
    (2025, 0.034132, 2025, 'census', C, IT, '34,132 residents (31 July 2025, the statistical office)', '居民34132人（2025年7月31日，统计局）')]
ph_rows = [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(SMR), key=lambda p: int(p['start']))]
assert len(ph_rows) == len(MEAS)
for (sid, s, e), (ay, p, py, pm, pc, ps, pen, pzh) in zip(ph_rows, MEAS):
    assert s <= ay <= e and s <= py <= e, (sid, ay, py)
    d.set_measure(sid, area_kkm2=AREA[0], area_year=str(ay), area_method='estimate', area_source=W, area_certainty=PR,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=ps, population_certainty=pc,
                  note_en=f'Area: {AREA[1]}. Population: {pen}.', note_zh=f'面积：{AREA[2]}。人口：{pzh}。', source=';'.join(dict.fromkeys((W, ps))))

# ------------------------------------------------------------------ 7. events (§4a): the start, phase boundaries, main episodes; existing events linked
PH_, ST_ = 'phase', 'start'
def ev(en, zh, typ, s, e, links, nen, nzh, src=SRC, **kw):
    kw.setdefault('certainty', C)
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw)
EV = []
EV.append(ev('Statutes of San Marino (1600)', '圣马力诺法规（1600年）', 'evt.constitution', 1600, 1600, [(SMR, 'party', PH_)],
             'The Great and General Council promulgated the Leges Statutae (8 October 1600), still a source of Sammarinese law.', '大议会颁布《法规》（1600年10月8日），至今仍为圣马力诺法之渊源。',
             start_month='10', start_day='8', wikidata='Q1143322'))
EV.append(ev('Alberoni\'s occupation of San Marino', '阿尔贝罗尼占领圣马力诺', 'evt.invasion', 1739, 1740, [(SMR, 'affected', ''), (PAP, 'party', '')],
             'Cardinal Giulio Alberoni, papal legate in Romagna, occupied San Marino (17 October 1739) and annexed it to the Papal State (28 October); the Sammarinese refused '
             'the oath and appealed to Clement XII.', '教宗驻罗马涅特使朱利奥·阿尔贝罗尼枢机占领圣马力诺（1739年10月17日），并入教宗国（10月28日）；圣马力诺人拒绝宣誓并向克雷芒十二世申诉。',
             start_month='10', start_day='17'))
EV.append(ev('Restoration of San Marino (1740)', '圣马力诺复国（1740年）', 'evt.restoration', 1740, 1740, [(SMR, 'party', PH_)],
             'Clement XII restored the republic\'s independence on Saint Agatha\'s day (5 February 1740), since then a national holiday.', '克雷芒十二世于圣阿加莎节（1740年2月5日）恢复共和国之独立，此后为国定假日。',
             start_month='2', start_day='5'))
EV.append(ev('French recognition of San Marino (1797)', '法国承认圣马力诺（1797年）', 'evt.treaty', 1797, 1797, [(SMR, 'party', PH_)],
             'Napoleon recognised the republic and, through Gaspard Monge, offered it land to the sea; the regent Antonio Onofri declined, which kept San Marino out of the '
             'settlement of 1815 (WorldStatesmen: under Napoleon\'s protection from 12 February 1797).', '拿破仑承认共和国，并经加斯帕尔·蒙日提议赠以直抵海边之地；执政官安东尼奥·奥诺弗里辞谢，使圣马力诺免于1815年之处置（WorldStatesmen：1797年2月12日起受拿破仑保护）。'))
EV.append(ev('Treaty of friendship between Italy and San Marino (1862)', '意大利与圣马力诺友好条约（1862年）', 'evt.treaty', 1862, 1862, [(SMR, 'party', PH_)],
             'The treaty of 22 March 1862 with the Kingdom of Italy guaranteed the republic\'s independence and good neighbourhood; revised in 1872, 1939 and 1971.', '1862年3月22日与意大利王国之条约保障共和国之独立与睦邻；1872、1939与1971年修订。',
             start_month='3', start_day='22'))
EV.append(ev('Arengo of 1906', '1906年家长大会', 'evt.election', 1906, 1906, [(SMR, 'party', PH_)],
             'The heads of family, convened for the first time since 1571 (25 March 1906; 805 of 1,054), voted to end the oligarchic council; the electoral law of 5 May 1906 made it elective.',
             '自1571年以来首次召开之家长大会（1906年3月25日；1054人中805人出席）投票结束寡头议会；1906年5月5日之选举法使之民选。', start_month='3', start_day='25'))
EV.append(ev('1923 Sammarinese general election', '1923年圣马力诺大选', 'evt.election', 1923, 1923, [(SMR, 'party', '')],
             'The Sammarinese Fascist Party, founded on 10 August 1922, won the election and Giuliano Gozi was the first fascist captain regent (April 1923).', '1922年8月10日成立之圣马力诺法西斯党赢得选举，朱利亚诺·戈齐为首位法西斯执政官（1923年4月）。',
             wikidata='Q3722500'))
EV.append(ev('1926 Sammarinese general election', '1926年圣马力诺大选', 'evt.election', 1926, 1926, [(SMR, 'party', PH_)],
             'A single fascist list with a few Catholics; the other parties were dissolved and the one-party regime began.', '单一法西斯名单，附少数天主教徒；他党被解散，一党制政权开始。',
             wikidata='Q3722501'))
EV.append(ev('Fall of fascism in San Marino', '圣马力诺法西斯政权之倒台', 'evt.revolt', 1943, 1943, [(SMR, 'party', PH_)],
             'Three days after Mussolini\'s fall a mass demonstration obtained the dissolution of the PFS and new elections (28 July 1943).', '墨索里尼倒台三日后，大规模示威迫使圣马力诺法西斯党解散并举行新选举（1943年7月28日）。',
             start_month='7', start_day='28'))
EV.append(ev('Battle of San Marino', '圣马力诺战役', 'evt.battle', 1944, 1944, [(SMR, 'affected', '')],
             'After the Allied bombing of 26 June 1944, German troops entered the neutral republic and the 4th Indian Division took the city (17–20 September 1944); Allied '
             'occupation to 20 October.', '1944年6月26日盟军轰炸后，德军进入中立之共和国，印度第4师攻占都城（1944年9月17日—20日）；盟军占领至10月20日。',
             start_month='9', start_day='17', wikidata='Q2280517'))
EV.append(ev('Fatti di Rovereta', '罗韦雷塔事件', 'evt.coup', 1957, 1957, [(SMR, 'party', PH_)],
             'With the council split 30–30 the left majority resigned and the regents dissolved it (19 September 1957); the new majority proclaimed a provisional government at '
             'Rovereta (1 October), recognised by Italy; the regents gave way on 11 October.', '议会三十对三十僵持，左翼多数辞职，执政官解散议会（1957年9月19日）；新多数于罗韦雷塔宣布临时政府（10月1日），获意大利承认；执政官于10月11日让步。',
             start_month='9', start_day='19', wikidata='Q778405'))
EV.append(ev('Women\'s suffrage in San Marino', '圣马力诺妇女选举权', 'evt.reform', 1959, 1960, [(SMR, 'party', '')],
             'The law of 29 April 1959 gave women the vote from 1 January 1960; they voted first in 1964 and could stand for office from 1973.', '1959年4月29日之法律使妇女自1960年1月1日起享有投票权；1964年首次投票，1973年起可任公职。',
             start_month='4', start_day='29'))
for eid, role, mk, nen, nzh in [
        ('E05146', 'affected', ST_, 'The end of the F1 period of the communes: San Marino tested singly from 1530 (S250 R1 b)', '诸公社F1时期结束：圣马力诺自1530年起单独检验（S250 R1 b）'),
        ('E05293', 'affected', '', 'San Marino passed from the protection of Urbino to that of the popes (formalised 1631)', '圣马力诺由乌尔比诺之保护转归教宗保护（1631年正式化）')]:
    d.link_event(eid, SMR, role, mk, note_en=nen, note_zh=nzh, source=SRC)

# ------------------------------------------------------------------ 8. flags (§7c, strict; notes/scripts/s268_flag_check.py)
d.add_flag(SMR, start='1862', end='2011', start_precision=X, end_precision=X, commons_file='Flag of San Marino (pre–2011).svg', name_en='Flag of San Marino (1862–2011)',
           name_zh='圣马力诺国旗（1862—2011年）', evidence='attested', certainty=PR, source=';'.join((W, WS)),
           note_en='The white and light blue state flag with the arms, from 6 April 1862 to 22 July 2011 (WorldStatesmen); the plain bicolour is the civil flag. Commons file public domain.',
           note_zh='带国徽之白、浅蓝两色国旗，1862年4月6日至2011年7月22日（WorldStatesmen）；无徽之双色旗为民用旗。共享资源文件为公有领域。')
d.add_flag(SMR, start='2011', start_precision=X, commons_file='Flag of San Marino.svg', name_en='Flag of San Marino', name_zh='圣马力诺国旗',
           evidence='attested', certainty=C, source=';'.join((W, WS)),
           note_en='The state flag as specified by the law of 22 July 2011 (WorldStatesmen; enwiki). Commons file public domain.',
           note_zh='依2011年7月22日法律规定之国旗（WorldStatesmen；英文维基）。共享资源文件为公有领域。')

# ------------------------------------------------------------------ 9. administrations (W10): none (no gap, no end; the occupations of 1739–1740 and 1944 lasted under a year)

# ------------------------------------------------------------------ 10. records (exclusions.csv)
X1113 = d.add_exclusion(name_en='Commune of San Marino (1291–1530)', name_zh='圣马力诺公社（1291—1530年）', start='1291', end='1530', region_id=SE, outcome='filter',
                        related_polity_id=SMR, source=SRC,
                        reason_en='Tested on F3 (S268, D1 a; S250 R1 b): a self-governing commune with consuls (from 1243/1244) and captains regent, exempt from the Montefeltro '
                        'taxes (1291) and free of feudal ties (1351), but holding only Monte Titano and, from 1463–1464, the castles of Fiorentino, Montegiardino, Serravalle, '
                        'Domagnano and Faetano within its own contado, under Montefeltro and Urbino protection: no other city held. The republic counts from 1530 (P00615). '
                        'Under D1 b the republic counts from 1463.',
                        reason_zh='依F3检验（S268，D1 a；S250 R1 b）：自治公社，有执政官（1243/1244年起）与执政官制度，免缴蒙泰费尔特罗赋税（1291年），脱离封建束缚（1351年），'
                        '然仅有蒂塔诺山，1463—1464年起又有其周边之菲奥伦蒂诺、蒙特贾尔迪诺、塞拉瓦莱、多马尼亚诺与法埃塔诺诸堡，受蒙泰费尔特罗与乌尔比诺保护：未据有其他城市。'
                        '共和国自1530年起算（P00615）。依D1 b共和国自1463年起算。')

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, cloned 2026-11-23)
d.set_crosswalk(SMR, 'Republic of San Marino', relation='same', wikidata='Q238', source=CLIO,
                note_en='Snapshots 1797–1799 only (47 km²; date_check: no layer before 1797 or after 1799)', note_zh='仅有1797—1799年快照（47平方公里；date_check：1797年前与1799年后无图层）')

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
# Anchors compared: Western Qin (no. 6: C C C C C C, a typical small state); the Republic of Lucca 1530–1799 (S265) and the principalities of
# Liechtenstein and Monaco (G09/G10) as the closest microstates.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
NT = g('C', 'Standard techniques of the region.', '本区域通行技术。')
ORD = g('C', 'Ordinary for its time.', '同时代一般水平。')
OC = g('C', 'Ordinary output for a small state.', '小国之一般文化产出。')
MIL = g('D', 'A militia; defence left to protectors.', '仅有民兵；防务依赖保护者。')
FARM = g('C', 'Farming, livestock and the Titano quarries.', '农牧业与蒂塔诺采石。')
OLIG = g('C', 'A small co-opting oligarchy of captains and council.', '执政官与议会之小型增补寡头制。')
RT = [CC(FARM, MIL, OC, NT, OLIG, ORD),
      CC(FARM, MIL, OC, NT, g('C', 'The statutes of 1600; a closing patriciate.', '1600年法规；日趋封闭之贵族。'), ORD),
      CC(FARM, MIL, OC, NT, OLIG, ORD),
      CC(FARM, MIL, OC, NT, g('C', 'Survived Napoleon and 1815 by tact; an oligarchy.', '以审慎历经拿破仑与1815年；寡头制。'), ORD),
      CC(g('D', 'A poor farming state with mass emigration.', '贫穷农业国，大量移民。'), MIL, OC, NT, OLIG, g('C', 'Mutual aid society and savings bank.', '互助会与储蓄银行。')),
      CC(g('D', 'War inflation and unemployment.', '战时通胀与失业。'), MIL, OC, NT, g('B', 'An elected council after the Arengo (1906).', '家长大会（1906年）后议会民选。'), ORD),
      CC(g('C', 'Public works, the railway and early tourism.', '公共工程、铁路与早期旅游业。'), MIL, OC, NT, g('D', 'One-party rule under Italian fascist tutelage.', '意大利法西斯监护下之一党统治。'),
         g('D', 'Violence against opponents; the racial law of 1942.', '对反对者施暴；1942年种族法。')),
      CC(g('D', 'War damage and the Italian blockade (1950).', '战争损害与意大利之封锁（1950年）。'), MIL, OC, NT, g('C', 'Elected left coalitions under Cold War pressure.', '冷战压力下之民选左翼联合政府。'),
         g('B', 'Social security and health care (1950, 1955).', '社会保障与医疗（1950、1955年）。')),
      CC(g('A', 'Banking, tourism and industry; very high incomes.', '银行、旅游与工业；收入甚高。'), MIL, OC, g('B', 'A modern developed economy.', '现代发达经济。'),
         g('B', 'Stable coalitions; Council of Europe and UN.', '稳定之联合政府；欧洲委员会与联合国。'), g('A', 'Universal suffrage, welfare, long life expectancy.', '普选、福利与高预期寿命。'))]
assert len(RT) == len(ph_rows)
for (sid, s, e), gr in zip(ph_rows, RT):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en)
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=SRC, rated_on=DATE, **f)
if any(r['scope_id'] == SMR for r in d.t['ratings']):
    d.delete_rating(SMR, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46); rulers inside spans
import nominal_labels
for sp_ in d.spans(SMR):
    bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
    assert not bad, (sp_['span_no'], bad)
for r in d.out_of_span_rulers(SMR):
    raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
print(SMR, d.label(SMR), 'phases:', PH)
print('rulers: deleted', len(pre), 'checked', N_SET, '(corrected', N_FIX, ') added', N_ADD, '; total', len(d.rulers(SMR)))
print('events:', EV[0], '…', EV[-1], len(EV), '| record', X1113)
