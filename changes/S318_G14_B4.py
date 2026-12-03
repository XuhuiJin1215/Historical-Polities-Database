"""S318 — S3-G14-B4: Kongo and the Loango coast — the Kingdom of Kongo (P00679) re-dated, re-phased (3 → 11 phases) and its ruler list
checked, the civil-war lines of 1665–1709 entered as phases and `rival_claimant` rows (S284 R3 a; S314 C022); the Kingdom of Loango (P00798)
re-dated and re-phased (3 → 4) and its ruler list rebuilt; the Tio Kingdom (S314 C009) and Soyo (S314 C018) added; Kakongo and Ngoyo
(C012) and Nsonso (C023) tested and recorded; Kongo under Portuguese protection, Portuguese Congo and French Congo as administrations (W10).
Standards v1.61.
Every ruler row checked against the English Wikipedia ("List of rulers of Kongo", "Kingdom of Kongo", "Kongo Civil War", "Pedro V of Kongo",
"Kingdom of Loango", "List of rulers of Loango", "Tio Kingdom", "Soyo", "Battle of Kitombo") and an independent list: WorldStatesmen "Angola
traditional states" (Kongo, Ngoya) and "Congo (Brazzaville) traditional states" (Lwããgu, Tyo), read 2026-11-29; frwiki "Royaume de Loango",
"Liste de Mâ Loango", "Royaume de Kakongo"; independent extracts: Biographie Coloniale Belge (Cuvelier) on the counts of Soyo, Britannica
"Ngoyo", Martin (JAH 1987) on the Ngoyo king-lists. Cliopatria v0.21: "Kingdom of Kongo" 1440–1669 (crosswalked); nothing for Loango, Tio or Soyo.
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, relations, administrations, crosswalk and ratings (rubric v2.1).
No flags (§7c: none attested as a state flag in the sources read; Afonso I's arms of 1512 are arms).
PROPOSED 2026-11-29 (S318). Report notes/sessions/2026-11-29-S318-G14-B4.md. Templates: changes/S317_G14_B3.py, changes/S316_G14_B2.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The end of Kongo: 'a' keep 1859 (Pedro V took São Salvador with Portuguese troops after swearing vassalage, and a Portuguese garrison stayed
     in the capital until 1866/1870; V1) | 'b' a second span from the garrison's withdrawal (1866) to the treaty of 1888.
  D2 Loango after 1787 (no king crowned with the Maloango rites; the Nganga Mvumbi and kings of the first initiation degree): 'a' one polity to
     the French treaty of 1883 | 'b' Loango ends in 1787.
  D3 The end of the Tio Kingdom (R4 a): 'a' 1884 (Iloo I ratified de Brazza's treaty in April 1884 and the French sent a garrison to Mbe) |
     'b' 1880 (the treaty of 10 September 1880 and Malamine's post at Mfwa).
  D4 Kakongo and Ngoyo (S314 C012): 'a' both recorded `i4` (no succession of two dated rulers in the sources read) | 'b' Ngoyo added,
     c. 1550–1830 (effectively independent from about 1550, Britannica; dissolved when the nobles failed to elect a king in the 1830s).
Run from the repo root:  python changes/S318_G14_B4.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S318')
DATE = '2026-11-29'
W = 'enwiki'
KON, LOA = 'P00679', 'P00798'
POR, POR2 = 'P00528', 'P01059'
FR3 = 'P01033'
TAG = ('S3-G14-B4 (S318): ', 'S3-G14-B4（S318）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, FL, UN, XA = 'circa', 'floruit', 'unknown', 'exact'

# ------------------------------------------------------------------ sources (2026-11-29); keys must not shadow the precision constants (S304)
S = dict(
    KGW=('enwiki_kongo_g14b4', 'English Wikipedia, "List of rulers of Kongo" (tables), "Kingdom of Kongo", "Kongo Civil War", "Pedro V of Kongo", '
         '"Pedro IV of Kongo", "Battle of Mbwila", "Nsonso" (read through the API in the built-in browser, S318)', 'https://en.wikipedia.org/wiki/List_of_rulers_of_Kongo',
         'List: Lukeni lua Nimi c. 1390–c. 1420, Nanga, Nlaza, Nkuwu a Ntinu to c. 1470, João I c. 1470–1509 (baptised 3 May 1491), Afonso I 1509–1542/43, '
         'Pedro I to 1545, Francisco I 1545, Diogo I to 4 November 1561, Afonso II to 1 December 1561, Bernardo I to 10 April 1567, Henrique I to 1 February '
         '1568, Álvaro I to 6 March 1587, Álvaro II to 9 August 1614, Bernardo II to 20 August 1615, Álvaro III to 4 May 1622, Pedro II 27 April 1622 – 13 '
         'April 1624, Garcia I to 26 June 1626, Ambrósio I March 1626 – 7 March 1631, Álvaro IV 8 February 1631 – 24 February 1636, Álvaro V 27 February – '
         '14 August 1636, Álvaro VI 27 August 1636 – 22 February 1641, Garcia II 23 February 1641 – 23 January 1660, António I to 29 October 1665 (killed at '
         'Mbwila); the civil-war claimants at São Salvador (Afonso II November–December 1665, Álvaro VII to June 1666, Álvaro VIII to January 1669, Pedro III '
         'to June 1669, Álvaro IX to the end of 1670, Rafael I to mid-1673, Afonso III to mid-1674, Daniel I to mid-1678; interregnum 1678–1691; Manuel '
         'Afonso Nzinga an Elenke 1691–1692; Pedro IV claimant 1692–1704; Pedro Constantino da Silva 1704 – 15 February 1709) and the separate lines of Kibangu '
         '(Sebastião I 1666–1669/70, Garcia III to 1685/89, André I, Manuel Afonso, Álvaro X 1688–1695, Pedro IV 1 December 1695 – 15 February 1709), Nkondo '
         '(Afonso II 1666–1669, Afonso III to mid-1673, Ana Afonso de Leão 1673–1709), Lemba-Mbula (Pedro III June 1669 – 1680/83, João Manuel II to 1716) and '
         'Mbamba-Lovata (Manuel de Nóbrega 1678–1715); after reunification Pedro IV to 21 February 1718, Manuel II to 21 April 1743, Garcia IV 27 July 1743 – 31 '
         'March 1752, Nicolau I 27 August 1752 – post 1758, Afonso IV, António II and Sebastião (undated), Pedro V September 1763 – 1764, Álvaro XI May 1764 – '
         '1778, José I 1778–1785, Afonso V 1785–1787, Álvaro XII 1787–?, Aleixo I ?–1793, Joaquim I 1793–1794, Henrique II 10 January 1794 – 1803, Garcia V to '
         '1830, André II 1830–1842, Henrique III 1842 – January 1857, Álvaro XIII January 1857 – 7 August 1859; Pedro V Elelo 7 August 1859 – February 1891 '
         '(vassalage treaty 1888). Kingdom of Kongo: Afonso I; the Jaga 1568; the war with Soyo 1641–1656; Mbwila 1665; the sack of São Salvador 1678; Pedro '
         'IV\'s restoration 1709; Pedro V (the first) driven out by Álvaro XI 1764 and kept a court at Sembo in Luvota; José I\'s victory at São Salvador 1781 '
         '(30,000 soldiers); Garcia V proclaimed 1805; Henrique III overthrew André II 1842; Pedro V won with Portuguese help 1859, swore vassalage, a fort and '
         'garrison at São Salvador, withdrawn 1866 (the Pedro V article: 1870); about half a million people in a core of some 130,000 km² at the end of the '
         '16th century. Nsonso: taken over by Kongo in the 16th century, de facto independent by the end of the 17th; "larger than the Kingdom of Kongo" in '
         '1699 (Thornton 2020).'),
    LCW=('enwiki_loango_coast_g14b4', 'English Wikipedia, "Kingdom of Loango", "List of rulers of Loango", "Kakongo", "Ngoyo", "Treaty of Simulambuco", '
         '"French Congo", "Portuguese Angola", "Colonial history of Angola", "Zaire Province"; frwiki "Royaume de Loango", "Liste de Mâ Loango", "Royaume de '
         'Kakongo" (built-in browser, S318)', 'https://en.wikipedia.org/wiki/Kingdom_of_Loango',
         'Loango: first documented c. 1561 (Diogo I\'s missionaries); 1585 "a friend of the King of Congo and … a vassal in past times"; Dapper\'s founding '
         'tradition (a prince from Nzari in Kakongo defeated Wansi, Kilongo and Piri and built Buali); Battell c. 1610 named "Gymbe" as the predecessor of the '
         'reigning king; a Dutch source of 1625: a king who took the throne about 1565 ruled "a good 60 years", very likely Njimbe; frwiki: c. 1565 political '
         'independence and a new dynasty; the provincial rotation of Kaye, Boke, Selage and Kabango; Afonso baptised 1663, civil war to the 1670s; Mucundy '
         'governing 1701; the king who died in 1766, a seven-year interregnum under the Mani Boman, Buatu 1773–1787; after 1787 no king crowned for over a century, '
         'the Nganga Mvumbi; Nombe ?–1874, Ntatu 1874–1883/4, Makosso Chikussu from 1883/4 (enwiki list after Martin 1972); frwiki: Ngangue Mvumba is the first '
         'ritual title of a new king before Maloango; Makosso Tchikussu signed the treaty with Lt Robert Cordier on 12 (23) March 1883; 1886 Loango under the '
         'lieutenant-governor of French Congo. Kakongo: in Afonso I\'s titles 1535, independent in all but name from the 16th century (frwiki: c. 1630–1640), '
         'capital Kinguele, port of Cabinda, French mission 1766–1776; no king list. Ngoyo: capital Mbanza Ngoyo; a son of the ruler of Soyo installed in the '
         '1630s; Miguel da Silva elected ruler and reigning in 1682; with Kakongo destroyed the Portuguese fort of 1783; disintegrated in the 1830s when the '
         'nobles failed to elect a king; the Treaty of Simulambuco (1 February 1885) made Cacongo, Loango and Ngoio a Portuguese protectorate. No Portuguese fort '
         'north of Ambriz before 1884; the District of Congo from 1885, split 1919 into Cabinda and Zaire. French Congo from 1882.'),
    TSW=('enwiki_tio_soyo_g14b4', 'English Wikipedia, "Tio Kingdom" (text and list of kings after Vansina), "Soyo", "Battle of Kitombo"; "Battle of '
         'Mbidizi River" (search extract) (built-in browser, S318)', 'https://en.wikipedia.org/wiki/Tio_Kingdom',
         'Tio: on the Mbe plateau and the Malebo Pool, founded about the 14th century by fusion of smaller kingdoms (Gongola); halted Kongo\'s eastward expansion; '
         'the first written mention of an õkoo, "Mukoko Ansiko", 1507; killed Henrique I of Kongo (1568); Dapper: the king over 13 other "kings", capital '
         '"Monsol"; nkobi among the lords from about 1700, the high lord Nzã Mbã; Õkoo Opontaba (died between c. 1810 and c. 1820) seized the nkobi and fought '
         'the northern lords at Idzwa Itieerie; the Bobangi wars 1820–1840/50; Õkoo Pieele\'s revolt and move to Ngõ; Iloo I (came to power 1865–1875) signed de '
         'Brazza\'s treaty on 10 September 1880, Malamine left at Mfwa, ratified by Iloo in April 1884, a French garrison sent to Mbe, Brazzaville founded May '
         '1884; Iloo died 1892. List: Ngantso c. 1800, Opontaba ?–(1810–1820), Ncu acumpfiri, Pieele, Iloo I (1865–75)–1892. Soyo: a province with the mwene '
         'Soyo; Miguel recognised as a more or less independent count in the 1590s; Paulo placed by Pedro II 1626–1641; Daniel da Silva from 1641 claimed '
         'election by his nobles and defeated Garcia II\'s wars of 1641, 1643, 1645 and 1656 at Nfinda Ngula; prince and grand prince; Kitombo 18 October '
         '1670 (Soyo with Ngoyo and the Dutch; Estêvão da Silva); Estêvão II from 1676; António II Barreto da Silva at war with Kakongo and Ngoyo in the 1680s; '
         'after 1708 no part in Kongo\'s elections; Mbidizi (June 1670): the count Estêvão da Silva and his brother prince Paulo da Silva.'),
    WSK=('worldstatesmen_kongo_loango_g14b4', 'WorldStatesmen, "Angola traditional states" (Kongo, Ngoya), "Congo (Brazzaville) traditional states" (Lwããgu, '
         'Tyo) and "Congo (Brazzaville)" (chronology) (built-in browser, S318)', 'https://www.worldstatesmen.org/Angola_native.html',
         'Kongo: founded c. 1390; Diogo Cão August 1482; Portuguese vassal 1576 – October 1641 and 1649–1859; disrupted by civil war 29 October 1665 – February '
         '1709; Portuguese protectorate 1859–1914 (reconfirmed 1888), troops at São Salvador 1860–1870 and from August 1888; kingship abolished 1914. Kings: the '
         'same dates as enwiki to 1665 (Pedro II from 26 May 1622; Garcia I 27 April 1624 – 7 March 1626; Álvaro IV from 8 March 1631; Garcia II from 22 January '
         '1641), the civil-war claimants and the lines in dissidence at Kibangu, Nkondo, Lemba-Mbula and Mbamba-Lovata as in enwiki (Manuel Afonso to 23 '
         'September 1692; João II to 4 October 1709, in dissidence to 1716); Afonso IV 1758–1760, António II 1760–1762, Sebastião Nanga kia Kunga 1762–1763, '
         'Pedro V September 1763 – 1764 (in dissidence in Ambamba Lovata to 1779), Álvaro XI May 1764 – 1779, José I 15 December 1779 – 1785, Afonso V April '
         '1785 – 1787, Álvaro XII 22 June 1787 – 1791, Aleixo I 1791–1793, Joaquim I 1793–1794, Henrique II 10 March 1794 – 1803, Garcia V 1803 – January 1830, '
         'André II to 1842, Henrique III to 23 January 1857, Dona Isabel Mbamba regent 1857, Álvaro XIII to 7 August 1859, Pedro V Elelo to 14 February 1891. '
         'Ngoya: Mafouk Kokelo to 1800 … Mbatchi Nyongo (d. c. 1830), Moe Npongonga (d. 1830), Moe Gimbi II 1830, Loemba "king Jack" 1830 – c. 1852, Francisco '
         'Franque 1853–1875. Lwããgu: founded c. 1600; Kõde dynasty 1773; Nõbo Sinda 1773–1787, undated successors, Makoso "Tutili nvula" 18..–1879, Makoso '
         'Mansãgu 1879–1885, Mwe Pratta from 1885. Tyo: French protectorate 10 September 1880, incorporated into French Congo 12 November 1882; makokos Ngantso, '
         'Opontaba, Ncu acumpfiri, Pieele, Nge ilieele, Ngoolua (undated), Iloo I 1880?–1892. French Congo established 30 November 1882 (France ratified the '
         'treaties of 10 September and 3 October 1880).'),
    INB=('kongo_loango_independent_g14b4', 'Biographie Coloniale Belge, t. II (1951), Cuvelier, entries "Silva (Michel de)", "Silva (Antoine I Baretto de)", '
         '"Silva de Baretto (Jean)", "Silva (Pedro da)" (kaowarsom.be PDFs); Encyclopaedia Britannica, "Ngoyo"; Martin, "Family strategies in nineteenth-'
         'century Cabinda", JAH 28 (1987) (Cambridge abstract and note 13); Ziółkowska-Kuczyńska (?) on Christianity in 17th-century Soyo (SALC abstract); South '
         'African History Online, "Angola"; the History Files, "Kongo (colonial)" (search extracts, S318)', 'https://www.kaowarsom.be/documents/bbom/Tome_II/Silva_de.Michel.pdf',
         'Independent: Michel de Silva elected count of Soyo in 1650, cousin of Daniel, died 1658; Antoine I Barreto succeeded Étienne de Silva about 1680, '
         'negotiated peace with Luanda, died 12 June 1691; Jean de Barreto elected 1691, nephew of Antoine, supported the pretender Manuel Afonso, made war on '
         'the king of Ngoyo, died about 1697; Pedro da Silva (Pedro Mfutila Nzinga) succeeded his brother Étienne in August 1672, won a brilliant victory over '
         'the Portuguese, ruled tyrannically and was killed in a riot (1674?), succeeded by Dom Paul da Silva (BCB). Ngoyo "effectively independent from about '
         '1550", its king rendered ineffectual by the slave-trading nobility (Britannica); the Ngoyo king-lists have ten names, the last from the mid-19th '
         'century, the last crowned king the eighth (Martin 1987, n. 13). Soyo virtually independent from Kongo in the 1640s, a Capuchin mission from 1645 (SALC).'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid

# ------------------------------------------------------------------ vocabulary terms
for f_, wiki, src in [
        (dict(id='place.mbanza_soyo', en='Mbanza Soyo', zh='姆班扎索约', note_en='Seat of the counts and princes of Soyo near the Congo mouth (Santo António do Zaire; modern Soyo)', note_zh='刚果河口附近索约伯爵与亲王之驻地（扎伊尔圣安东尼奥；今索约）',
              modern_en='Soyo', modern_zh='索约', country='AGO'), 'Soyo', 'TSW'),
        (dict(id='place.mbe', en='Mbe', zh='姆贝', note_en='Royal seat of the õkoo of the Tio on the Mbe plateau (Mbe Nkulu, "Old Mbe", from the early 19th century)', note_zh='姆贝高原上蒂奥人之奥科驻地（19世纪初起之姆贝恩库卢，“旧姆贝”）',
              modern_en='Mbé', modern_zh='姆贝', country='COG'), 'Mbé', 'TSW')]:
    d.add_term('places', source=globals()[src], **f_)
    d.request_wikidata('places', f_['id'], wiki)
for vid, en, zh, par, iso, wiki in [('lang.vili', 'Vili', '维利语', 'lang.bantu', 'vif', 'Vili language'),
                                    ('lang.teke_east', 'East Teke', '东泰凯语', 'lang.bantu', '', 'East Teke language')]:
    d.add_term('languages', source=LCW if vid == 'lang.vili' else TSW, id=vid, en=en, zh=zh, parent=par, level='language', iso639_3=iso)
    d.request_wikidata('languages', vid, wiki)
for vid, en, zh, wiki in [('eth.vili', 'Vili', '维利', 'Vili people'), ('eth.teke', 'Teke (Tio)', '泰凯（蒂奥）', 'Teke people')]:
    d.add_term('ethnic_groups', source=LCW if vid == 'eth.vili' else TSW, id=vid, en=en, zh=zh, parent='eth.bantu', level='people')
    d.request_wikidata('ethnic_groups', vid, wiki)
for tid, en, zh, nen, nzh, g_, src in [
        ('title.okoo', 'Õkoo', '奥科', 'King of the Tio (Teke) on the Mbe plateau, the "Makoko" of the European sources; kept untranslated (A.4)', '姆贝高原蒂奥（泰凯）人之王，欧洲资料之“马科科”；保留原称（A.4）', 'm', 'TSW'),
        ('title.mani_soyo', 'Mani Soyo', '马尼索约', 'Ruler of Soyo: mwene Soyo, styled Count (from the 1590s), then Prince and Grand Prince; kept untranslated (A.4)', '索约统治者：姆韦内索约，称伯爵（1590年代起），后称亲王与大亲王；保留原称（A.4）', 'm', 'TSW'),
        ('title.nganga_mvumbi', 'Nganga Mvumbi', '恩甘加姆文比', 'Loango: the "priest of the corpse" who held royal authority over the unburied king (enwiki), and the first ritual title of a king not yet crowned Maloango (frwiki); kept untranslated (A.4)', '卢安果：守护未葬国王遗体并掌王权之“遗体祭司”（英文维基），亦为未行马洛安果加冕之国王之首级仪式称号（法文维基）；保留原称（A.4）', 'n', 'LCW')]:
    d.add_term('titles', id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender=g_, source=globals()[src])


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


def SP(s, e, sp, ep, cert, src, nen, nzh):
    return dict(start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=TAG[0] + nen, note_zh=TAG[1] + nzh)


SRC_KON = ';'.join((W, KGW, WSK, INB))
SRC_LOA = ';'.join((W, LCW, WSK))
SRC_TIO = ';'.join((W, TSW, WSK))
SRC_SOY = ';'.join((W, TSW, INB))

# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
for pid_ in (KON, LOA):
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. Kongo and Loango: labels and spans (D1 a, D2 a)
d.set_polity(KON, source=SRC_KON, enwiki='Kingdom of Kongo', wikidata='Q796583', evidence_tier='A', present_day_codes='AGO;COD;COG')
assert [(s['start'], s['end']) for s in d.spans(KON)] == [('1390', '1859')]
d.set_span(KON, 1, start=1390, end=1859, start_precision=CA, end_precision=XA, certainty=PB, source=SRC_KON,
           note_en=TAG[0] + 'The kingdom of the manikongo (mwene Kongo, ntotila) at Mbanza Kongo (São Salvador), from the Atlantic to the Kwango. Counted from '
           'c. 1390, the founding in tradition by Lukeni lua Nimi, who crossed the river from Vungu and allied with the mwene Mbata (both lists; Kongo\'s '
           'predecessors are recorded i4, X1366). The Portuguese arrived in 1482/83; Nzinga a Nkuwu was baptised as João I (1491) and Afonso I (1509–1542/43) made '
           'Catholicism the religion of the court. The kings were chosen by electors from the royal kanda; provinces were held by appointed governors (I1, '
           'X1367), Soyo becoming a separate polity from 1641. After Mbwila (1665) the kings of the Kinlaza and Kimpanzu houses fought for the throne from '
           'separate capitals at Kibangu, Nkondo, Lemba-Mbula and Mbamba-Lovata, and São Salvador lay empty from 1678 until Pedro IV reunited the kingdom (15 '
           'February 1709); each claimed the whole realm, so the lines are phases of the one polity with rival_claimant rows (S284 R3 a; S314 C022), not a gap. '
           'D1 a: ends when Pedro V, who had sworn vassalage to Portugal for its help, took São Salvador with Portuguese troops (7 August 1859), and a Portuguese '
           'fort and garrison held the capital until 1866 (1870 in WorldStatesmen and the Pedro V article) (V1). Nominal end: 1914 (the vassalage treaty of 1888, '
           'a resident at São Salvador, the kingship abolished after the revolt of 1913–1914). Evidence tier A (I4 v1.24): first contemporary record 1482/83 '
           '(Diogo Cão), before the midpoint (1624).',
           note_zh=TAG[1] + '马尼刚果（姆韦内刚果、恩托蒂拉）于姆班扎刚果（圣萨尔瓦多）所建之王国，自大西洋至宽果河。自约1390年起算，传说卢肯尼·卢阿·尼米自文古渡河、与姆巴塔之'
           '姆韦内结盟而立国（两表皆然；刚果之前身记为i4，X1366）。葡萄牙人于1482/83年抵达；恩津加·阿·恩库武受洗为若昂一世（1491年），阿丰索一世（1509—1542/43年）使天主教成为宫廷'
           '宗教。国王由选王者自王族坎达中选出；诸省由委任之长官治理（I1，X1367），索约自1641年起另为政体。姆布维拉之战（1665年）后，金拉扎与金潘祖两家之王各据基班古、恩孔多、伦巴—'
           '姆布拉与姆班巴—洛瓦塔争位，圣萨尔瓦多自1678年荒废，至佩德罗四世统一王国（1709年2月15日）；诸王皆主张全国，故各支系为同一政体之阶段并录对立君主行（S284 R3 a；S314 '
           'C022），非中断。D1 a：佩德罗五世为获葡萄牙援助宣誓臣属，借葡军取圣萨尔瓦多（1859年8月7日）而止，葡萄牙要塞与驻军守都城至1866年（WorldStatesmen与佩德罗五世条目作'
           '1870年）（V1）。名义终止：1914年（1888年臣属条约，驻圣萨尔瓦多之驻扎官，1913—1914年起事后废除王位）。证据等级A（I4 v1.24）：最早同时代记载为1482/83年（迪奥戈·康），'
           '在中点（1624年）之前。')

d.set_polity(LOA, source=SRC_LOA, enwiki='Kingdom of Loango', wikidata='Q1479630', evidence_tier='A', present_day_codes='COG;AGO;GAB')
assert [(s['start'], s['end']) for s in d.spans(LOA)] == [('1550', '1883')]
d.set_span(LOA, 1, start=1565, end=1883, start_precision=CA, end_precision=XA, certainty=PB, source=SRC_LOA,
           note_en=TAG[0] + 'The Vili kingdom of Loango on the coast north of the Congo, its capital Buali (Mbanza Loango). Counted from c. 1565, when the king who '
           'ruled "a good 60 years" (a Dutch source of 1625), very likely Njimbe, took the throne: frwiki dates Loango\'s political independence from Kongo\'s '
           'influence and a new dynasty to about 1565, and Kongo\'s ambassador still called it a former vassal in 1585 (the legacy start c. 1550 is moved). The '
           'king ruled the central province directly and the outer districts through appointed nobles, with a council of ministers (foreign affairs, war, trade); '
           'Vili traders carried copper, cloth and slaves from Mindouli and the Pool. The succession by provincial rotation gave way in the 18th century to long '
           'interregna; after Buatu\'s death (1787) no king was crowned with the full Maloango rites for over a century, but the council, the mafouks and kings '
           'of the first initiation degree (Nganga Mvumbi) kept a common government that treated with the Europeans (D2 a). Ends with the treaty that Makosso '
           'Tchikussu signed with Lt Robert Cordier (12 March 1883, 23 March in frwiki), placing Loango under French protection, and the French posts on the coast '
           '(R4 a; the Treaty of Chicambo of 1884 gave Portugal the southern part with Massabi). Traditional (nominal) start: c. 1400 (Martin: the late 14th or '
           'early 15th century, from the traditions linking Loango\'s founding to Kongo\'s). Nominal end: 1885 (Moe Pratt deposed; the throne vacant to 1898). '
           'Evidence tier A (I4 v1.24): first contemporary record c. 1561 (Sebastião de Souto), before the midpoint (1724).',
           note_zh=TAG[1] + '刚果河以北沿海之维利人卢安果王国，都布阿利（姆班扎卢安果）。自约1565年起算，时据1625年荷兰资料“统治足足六十年”之王即位，极可能即恩金贝：法文维基定卢安果脱离'
           '刚果影响而政治独立并建新王朝于约1565年，1585年刚果使节仍称其为昔日附庸（旧有起点约1550年移后）。国王直辖中央省，外围诸区由委任贵族治理，并有大臣会议（外交、战争、贸易）；'
           '维利商人自明杜利与马莱博湖运来铜、布与奴隶。18世纪轮流继承渐为长期空位所取代；布阿图死（1787年）后逾百年无人完成马洛安果全礼加冕，然会议、马富克与初阶国王（恩甘加姆文比）'
           '维持与欧洲人交涉之共同政府（D2 a）。以马科索·奇库苏与海军上尉罗贝尔·科尔迪耶所签条约（1883年3月12日，法文维基作23日）置卢安果于法国保护之下及法国沿海设站而止（R4 a；'
           '1884年奇坎博条约将南部连同马萨比划归葡萄牙）。传统（名义）起始：约1400年（马丁：据将卢安果立国与刚果相联之传说，定于14世纪末或15世纪初）。名义终止：1885年（莫埃·普拉特被废；'
           '王位虚悬至1898年）。证据等级A（I4 v1.24）：最早同时代记载为约1561年（塞巴斯蒂昂·德·索托），在中点（1724年）之前。')


# ------------------------------------------------------------------ 3. new polities
def ADD(fields, spans, phases, src, reason, codes, region='reg.central_africa'):
    f = dict(region_id=region, present_day_codes=codes)
    f.update(fields)
    return d.add_polity(fields=f, spans=spans, phases=phases, ratings={}, source=src, reason_en=reason)


TIO = ADD(dict(name_en='Tio Kingdom', name_zh='蒂奥王国', founder_en='', founder_zh='', evidence_tier='A', enwiki='Tio Kingdom', wikidata='Q4778463'),
    [SP(1400, 1884, CA, XA, DP, SRC_TIO,
        'The kingdom of the Tio (eastern Teke) on the Mbe plateau and the Malebo Pool, the "Anziku" or "Great Makoko" of the Portuguese and Dutch records '
        '(S314 C009). Counted from c. 1400: Gongola places its formation in the 14th century by the fusion of smaller kingdoms, and the Tio held the plateau '
        'from at least the 13th. The õkoo drew authority from the national spirit Nkwe Mbali and gave titles to the lords, who sent him half their tribute; in '
        'the 15th and 16th centuries the Tio halted Kongo\'s expansion and killed Henrique I of Kongo (1568); Dapper wrote that the king ruled 13 other '
        '"kings". From about 1700 the nkobi shrines made the northern lords under Nzã Mbã the effective powers, until Õkoo Opontaba seized them (early 19th '
        'century); the Bobangi wars and Pieele\'s civil war weakened the crown again. D3 a: Iloo I signed de Brazza\'s treaty (10 September 1880), which France '
        'ratified (30 November 1882) and Iloo confirmed in April 1884, when the French sent a garrison to his capital at Mbe and founded Brazzaville (May 1884): '
        'ends 1884 (R4 a; Malamine\'s post of 1880 stood at Mfwa on a lord\'s land, and the king did not obey it). Nominal end: 1918 (Ngaayüo died; the French '
        'left the throne empty and made Ngalifourou chef de canton). Evidence tier A (I4 v1.24): first contemporary record 1507 ("Mukoko Ansiko"), before the '
        'midpoint (1642); the kings are dated only from the early 19th century (Vansina\'s list).',
        '马莱博湖与姆贝高原上蒂奥人（东泰凯人）之王国，即葡荷记载中之“安齐库”或“大马科科”（S314 C009）。自约1400年起算：贡戈拉定其于14世纪由小王国合并而成，蒂奥人至迟自13世纪'
        '即居高原。奥科之权威来自国家神灵恩奎·姆巴利，并向诸领主授衔，领主以其贡赋之半奉王；15—16世纪蒂奥人阻遏刚果扩张，杀刚果之恩里克一世（1568年）；达珀谓其王统辖十三位“王”。约'
        '1700年起，恩科比神龛使恩扎·姆巴所领之北方领主成为实权者，至奥科奥蓬塔巴夺取之（19世纪初）；博班吉战争与皮埃莱之内战再度削弱王权。D3 a：伊洛一世与德布拉柴签约（1880年9月'
        '10日），法国批准（1882年11月30日），伊洛于1884年4月确认，时法国遣驻军至其都城姆贝并建布拉柴维尔（1884年5月）：止于1884年（R4 a；1880年马拉明之哨所在姆法一位领主之地，'
        '国王不受其节制）。名义终止：1918年（恩加约卒；法国使王位虚悬并任恩加利富鲁为区长）。证据等级A（I4 v1.24）：最早同时代记载为1507年（“穆科科·安西科”），在中点（1642年）之前；'
        '诸王仅自19世纪初起有年代（万西纳王表）。')],
    [P(1400, 1700, 'The Anziku kingdom and the wars with Kongo', '安齐库王国与对刚果之战',
       'From the kingdom\'s formation (c. 1400): the rivalry with Kongo, the first written õkoo (1507), Henrique I of Kongo killed (1568), the slave trade from the Pool, the king over the "twelve lords of the crown", until the nkobi (c. 1700).',
       '自王国形成（约1400年）起：与刚果之竞争，首位见于文字之奥科（1507年），杀刚果之恩里克一世（1568年），马莱博湖之奴隶贸易，统辖“王冠十二领主”之王，至恩科比出现（约1700年）止。',
       long_=('the undated kings of the Portuguese and Dutch records', '葡荷记载中无年代之诸王')),
     P(1700, 1815, 'The nkobi lords and Opontaba', '恩科比领主与奥蓬塔巴',
       'From the nkobi among the northern lords (c. 1700): Nzã Mbã\'s ascendancy, the wars of the Ngobila at the Pool, Opontaba\'s seizure of the nkobi and the battle of Idzwa Itieerie, until his death (c. 1815).',
       '自北方领主间出现恩科比（约1700年）起：恩扎·姆巴之优势，马莱博湖恩戈比拉之战，奥蓬塔巴夺取恩科比及伊兹瓦·伊蒂埃里之战，至其死（约1815年）止。'),
     P(1815, 1884, 'The Bobangi wars and Iloo I', '博班吉战争与伊洛一世',
       'From Opontaba\'s death (c. 1815): the Bobangi wars, Pieele\'s civil war and the move to Ngõ, Iloo I, de Brazza\'s treaty (1880), until its ratification and the French garrison at Mbe (1884).',
       '自奥蓬塔巴之死（约1815年）起：博班吉战争，皮埃莱之内战及迁都恩戈，伊洛一世，德布拉柴条约（1880年），至条约获确认及法国驻军姆贝（1884年）止。')],
    SRC_TIO, 'S314 C009 added (W12): the Tio Kingdom, c. 1400–1884 (D3 a)', 'COG;COD')

SOY = ADD(dict(name_en='Soyo', qualifier_en='Principality', name_zh='索约', qualifier_zh='公国', founder_en='Daniel da Silva', founder_zh='达尼埃尔·达席尔瓦', evidence_tier='A'),
    [SP(1641, 1885, XA, XA, DP, SRC_SOY,
        'The county, later principality, of Soyo south of the Congo mouth, its seat Mbanza Soyo and its port Mpinda (S314 C018). A Kongo province under the '
        'mwene Soyo, appointed by the king from the royal family (I1, X1367; Miguel was recognised as a more or less independent count in the 1590s, but later '
        'kings again placed their own men). Counted from 1641, when Daniel da Silva replaced the king\'s count Paulo and claimed that the counts of Soyo were '
        'chosen by their own nobles; Garcia II\'s wars to restore royal appointment failed in 1641, 1643, 1645 and 1656, and from then no king of Kongo chose '
        'the ruler of Soyo (V1). The princes and grand princes installed and deposed kings of Kongo in the civil war, routed the Portuguese of Angola at '
        'Kitombo (18 October 1670) and obtained papal mediation, fought Kakongo and Ngoyo in the 1680s, and after 1708 took no part in Kongo\'s elections. The '
        'rulers of the 18th and 19th centuries are not named in the sources read. Ends with the Portuguese occupation of the left bank of the Congo: Portugal '
        'had no fort or settlement north of Ambriz before 1884, and the agreements of 1885 with the Congo Free State and the powers placed the coast from the '
        'Congo mouth in the District of Congo of Portuguese Angola (1885; the year of the first Portuguese act at Mbanza Soyo itself is not given in the sources '
        'read, hence disputed). Evidence tier A (I4 v1.24): first contemporary record 1641 (Dapper\'s portrait of Count Daniel; the Capuchin mission from 1645).',
        '刚果河口以南之索约伯国（后为公国），驻姆班扎索约，港口姆平达（S314 C018）。原为刚果一省，由国王自王族中委任姆韦内索约治理（I1，X1367；1590年代米格尔被承认为近乎独立之伯爵，'
        '然后来诸王复委己人）。自1641年起算，时达尼埃尔·达席尔瓦取代国王所委之伯爵保罗，主张索约伯爵由其本地贵族推选；加西亚二世为恢复委任所发动之战争于1641、1643、1645与1656年皆告'
        '失败，自此刚果国王不再选定索约统治者（V1）。诸亲王与大亲王于内战中拥立并废黜刚果国王，于基通博大败安哥拉葡军（1670年10月18日）并获教廷调停，1680年代与卡孔戈及恩戈约交战，1708年'
        '后不再参与刚果选王。18—19世纪之统治者于所读资料中无名可考。以葡萄牙占领刚果河左岸而止：1884年前葡萄牙于安布里什以北无要塞或聚落，1885年与刚果自由邦及列强之协定将刚果河口以下'
        '海岸划入葡属安哥拉之刚果区（1885年；所读资料未载葡萄牙于姆班扎索约本地首次行动之年，故存疑）。证据等级A（I4 v1.24）：最早同时代记载为1641年（达珀所载达尼埃尔伯爵像；1645年起'
        '嘉布遣会传教）。')],
    [P(1641, 1670, 'The counts against Garcia II', '对抗加西亚二世之诸伯爵',
       'From Daniel da Silva\'s accession (1641): the elected counts, Garcia II\'s failed wars (1641–1656), the Capuchin mission, Miguel da Silva, Soyo\'s kings installed at São Salvador, until Kitombo (1670).',
       '自达尼埃尔·达席尔瓦即位（1641年）起：推选之伯爵，加西亚二世之失败战争（1641—1656年），嘉布遣会传教，米格尔·达席尔瓦，索约于圣萨尔瓦多拥立国王，至基通博之战（1670年）止。'),
     P(1670, 1709, 'Kitombo and the grand princes', '基通博与诸大亲王',
       'From the victory at Kitombo (1670): papal recognition, Pedro and Estêvão II da Silva, the Barreto princes at war with Kakongo and Ngoyo, Soyo in the Kongo civil war, until Kongo\'s reunification (1709).',
       '自基通博之胜（1670年）起：教廷承认，佩德罗与埃斯特旺二世·达席尔瓦，与卡孔戈及恩戈约交战之巴雷托诸亲王，索约介入刚果内战，至刚果统一（1709年）止。'),
     P(1709, 1885, 'The principality outside Kongo\'s elections', '不预刚果选王之公国',
       'From Kongo\'s reunification (1709): Soyo took no part in the elections, the coast trade of the 18th and 19th centuries, rulers not named in the sources read, until the Portuguese District of Congo (1885).',
       '自刚果统一（1709年）起：索约不预选王，18—19世纪之海岸贸易，所读资料无统治者名，至葡属刚果区（1885年）止。',
       long_=('a principality whose rulers are not named in the sources read', '所读资料无统治者名之公国'))],
    SRC_SOY, 'S314 C018 added (W12): Soyo, 1641–1885', 'AGO')

ALL_NEW = [TIO, SOY]
ALL = [KON, LOA] + ALL_NEW
SRC = {KON: SRC_KON, LOA: SRC_LOA, TIO: SRC_TIO, SOY: SRC_SOY}
for p_ in ALL_NEW:   # the polity-level ratings rows written by add_polity: every phase is graded below (V45)
    d.delete_rating(p_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 4. re-phasing Kongo and Loango (§1a)
d.rephase(KON, [
    P(1390, 1491, 'Early manikongos', '早期马尼刚果',
      'From Lukeni lua Nimi\'s founding (c. 1390): the conquest of Mpemba Kasi and the alliance with Mbata, Nanga, Nlaza and Nkuwu a Ntinu, Diogo Cão\'s arrival (1482/83), until João I\'s baptism (1491).',
      '自卢肯尼·卢阿·尼米立国（约1390年）起：征服姆彭巴卡西并与姆巴塔结盟，南加、恩拉扎与恩库武·阿·恩蒂努，迪奥戈·康到来（1482/83年），至若昂一世受洗（1491年）止。'),
    P(1491, 1543, 'Conversion and Afonso I', '皈依与阿丰索一世',
      'From João I\'s baptism (1491): Afonso I\'s Catholic monarchy, schools and letters to Lisbon, the slave trade through Mpinda, until his death (1542/43).',
      '自若昂一世受洗（1491年）起：阿丰索一世之天主教君主制、学校与致里斯本之书信，经姆平达之奴隶贸易，至其死（1542/43年）止。'),
    P(1543, 1568, 'Afonso\'s heirs', '阿丰索之后裔',
      'From Pedro I\'s accession (1543): the contested successions of Afonso\'s descendants, Diogo I, the brief reigns of 1561–1568 and the Tio wars, until the Jaga invasion (1568).',
      '自佩德罗一世即位（1543年）起：阿丰索后裔之继承争夺，迭戈一世，1561—1568年之短暂诸王与对蒂奥之战，至贾加入侵（1568年）止。'),
    P(1568, 1622, 'The House of Kwilu', '奎卢家族',
      'From Álvaro I\'s accession (1568): the Jaga expelled with Portuguese help, the European titles of nobility, Álvaro II and the see of São Salvador, until the Portuguese war and the battle of Mbumbi (1622).',
      '自阿尔瓦罗一世即位（1568年）起：借葡萄牙之助驱逐贾加，欧式贵族称号，阿尔瓦罗二世与圣萨尔瓦多主教区，至对葡战争与姆本比之战（1622年）止。'),
    P(1622, 1641, 'Nsundi and Kwilu kings', '恩松迪与奎卢诸王',
      'From Pedro II\'s election (1622): the victory over the Portuguese at Mbanda Kasi, Garcia I, Ambrósio I, the short reigns of 1631–1641, until Garcia II (1641).',
      '自佩德罗二世当选（1622年）起：于姆班达卡西战胜葡萄牙人，加西亚一世，安布罗西奥一世，1631—1641年之短暂诸王，至加西亚二世（1641年）止。'),
    P(1641, 1665, 'The House of Kinlaza', '金拉扎家族',
      'From Garcia II\'s accession (1641): the Dutch alliance, the failed wars on Soyo (1641–1656), António I\'s anti-Portuguese league, until his death at Mbwila (1665).',
      '自加西亚二世即位（1641年）起：荷兰同盟，对索约之失败战争（1641—1656年），安东尼奥一世之反葡同盟，至其战死于姆布维拉（1665年）止。'),
    P(1665, 1678, 'Civil war at São Salvador', '圣萨尔瓦多之内战',
      'From Mbwila (1665): kings made and unmade at São Salvador by Soyo and the Kinlaza, rival kings at Kibangu, Nkondo and Lemba, until the sack of São Salvador (1678).',
      '自姆布维拉之战（1665年）起：索约与金拉扎于圣萨尔瓦多立废诸王，基班古、恩孔多与伦巴之对立国王，至圣萨尔瓦多遭洗劫（1678年）止。'),
    P(1678, 1709, 'The divided kingdom and Pedro IV', '分裂之王国与佩德罗四世',
      'From the sack of São Salvador (1678): the capital empty, kings on the mountains of Kibangu, Nkondo, Lemba-Mbula and Mbamba-Lovata, the Antonians, until Pedro IV retook São Salvador (1709).',
      '自圣萨尔瓦多遭洗劫（1678年）起：都城荒废，诸王据基班古、恩孔多、伦巴—姆布拉与姆班巴—洛瓦塔诸山，安东尼派，至佩德罗四世收复圣萨尔瓦多（1709年）止。'),
    P(1709, 1764, 'The restored kingdom', '复兴之王国',
      'From Pedro IV\'s reunification (1709): the rotation between the Kinlaza and Kimpanzu, Manuel II, Garcia IV and Nicolau I, until Álvaro XI drove out Pedro V (1764).',
      '自佩德罗四世统一（1709年）起：金拉扎与金潘祖之轮替，曼努埃尔二世、加西亚四世与尼古劳一世，至阿尔瓦罗十一世逐佩德罗五世（1764年）止。'),
    P(1764, 1803, 'Álvaro XI and the succession wars', '阿尔瓦罗十一世与继承战争',
      'From Álvaro XI\'s accession (1764): Pedro V\'s court at Sembo, José I\'s victory at São Salvador (1781), the slave exports of the 1780s, until Henrique II\'s death (1803).',
      '自阿尔瓦罗十一世即位（1764年）起：佩德罗五世据森博之朝廷，若泽一世于圣萨尔瓦多之胜（1781年），1780年代之奴隶输出，至恩里克二世之死（1803年）止。'),
    P(1803, 1859, 'Garcia V to Álvaro XIII', '自加西亚五世至阿尔瓦罗十三世',
      'From Garcia V\'s accession (1803): André II, Henrique III and the rival court at Mbanza Mputo, the entrepreneurial nobles, until Pedro V\'s Portuguese-backed victory (1859).',
      '自加西亚五世即位（1803年）起：安德烈二世，恩里克三世与姆班扎姆普托之对立朝廷，企业型贵族，至佩德罗五世借葡萄牙之力获胜（1859年）止。')],
    source=SRC_KON, reason='S3-G14-B4: re-phased by houses, the civil war and the restoration (§1a)')
d.rephase(LOA, [
    P(1565, 1663, 'Njimbe\'s dynasty and the provincial rotation', '恩金贝王朝与诸省轮替',
      'From Njimbe\'s accession (c. 1565): the conquest of Wansi, Kilongo and Piri, the capital at Buali, the succession through Kaye, Boke, Selage and Kabango, the Dutch trade, until Afonso\'s baptism (1663).',
      '自恩金贝即位（约1565年）起：征服万西、基隆戈与皮里，都布阿利，经卡耶、博克、塞拉热与卡班戈之继承，荷兰贸易，至阿丰索受洗（1663年）止。'),
    P(1663, 1701, 'Christian and traditionalist kings', '基督徒国王与传统派国王',
      'From Afonso\'s baptism (1663): the civil war between the Christian and traditionalist parties into the 1670s, the Christian exiles in Ngoyo, until the regency of Mucundy (1701).',
      '自阿丰索受洗（1663年）起：基督徒派与传统派之内战延至1670年代，流亡恩戈约之基督徒，至穆昆迪摄政（1701年）止。'),
    P(1701, 1787, 'Interregna and the council', '空位期与会议',
      'From Mucundy\'s regency (1701): the slave trade at Loango Bay, the council of trading officials, the interregnum of 1766–1773 under the Mani Boman, Buatu, until his death (1787).',
      '自穆昆迪摄政（1701年）起：卢安果湾之奴隶贸易，经商官员之会议，1766—1773年马尼博曼主持之空位，布阿图，至其死（1787年）止。'),
    P(1787, 1883, 'Kings without the Maloango crowning', '未行马洛安果加冕之诸王',
      'From Buatu\'s death (1787): the Nganga Mvumbi and kings of the first initiation degree, the illegal slave trade and the palm-oil trade, until the French treaty (1883).',
      '自布阿图之死（1787年）起：恩甘加姆文比与初阶国王，非法奴隶贸易与棕榈油贸易，至法国条约（1883年）止。')],
    source=SRC_LOA, reason='S3-G14-B4: re-phased by successions (§1a)')

# ------------------------------------------------------------------ 5. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def chk(pid_, rid, s, e, cert, nen, nzh, title, sp=CA, ep=CA, role=None, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    if role:
        f['role'] = role
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=F, certainty=cert, title_id=title,
                note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=CA, ep=CA, role='monarch', **f):
    global N_ADD
    d.add_ruler(pid_, source=SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1

MK, RC = 'title.manikongo', 'rival_claimant'
# --- Kongo: enwiki "List of rulers of Kongo"; WorldStatesmen "Kongo"
TRAD = ('both lists c. {0}; a king of the tradition before the Portuguese records', '两表皆作约{0}；葡萄牙记载以前之传说国王')
for rid, a, b in [('R013711', 1390, 1420), ('R013712', 1420, 1435), ('R013713', 1435, 1450), ('R013714', 1450, 1470)]:
    chk(KON, rid, a, b, PB, TRAD[0].format(f'{a}–{b}'), TRAD[1].format(f'{a}—{b}年'), MK)
chk(KON, 'R013715', 1470, 1509, CT, 'both lists c. 1470–1509; baptised João I on 3 May 1491, returned to the old religion about 1495', '两表皆作约1470—1509年；1491年5月3日受洗为若昂一世，约1495年复归旧教', MK, ep=XA)
chk(KON, 'R013716', 1509, 1542, PB, 'both lists 1509–1542/43; the first Catholic king; arms granted (1512)', '两表皆作1509—1542/43年；首位天主教国王；获授纹章（1512年）', MK, sp=XA)
chk(KON, 'R013717', 1543, 1545, CT, 'both lists 1542/43–1545', '两表皆作1542/43—1545年', MK, ep=XA)
chk(KON, 'R013718', 1545, 1545, CT, 'both lists 1545', '两表皆作1545年', MK, sp=XA, ep=XA)
EXD = ('both lists {0}', '两表皆作{0}')
for rid, a, b, ytxt, ztxt in [('R013719', 1545, 1561, '1545 – 4 November 1561', '1545年—1561年11月4日'), ('R013720', 1561, 1561, '4 November – 1 December 1561', '1561年11月4日—12月1日'),
                              ('R013721', 1561, 1567, '1 December 1561 – 10 April 1567', '1561年12月1日—1567年4月10日'),
                              ('R013722', 1567, 1568, '10 April 1567 – 1 February 1568; killed fighting the Tio (enwiki "Tio Kingdom")', '1567年4月10日—1568年2月1日；战死于对蒂奥之战（英文维基《蒂奥王国》）'),
                              ('R013723', 1568, 1587, '1 February 1568 – 6 March 1587', '1568年2月1日—1587年3月6日'), ('R013724', 1587, 1614, '6 March 1587 – 9 August 1614', '1587年3月6日—1614年8月9日'),
                              ('R013725', 1614, 1615, '9 August 1614 – 20 August 1615', '1614年8月9日—1615年8月20日'), ('R013726', 1615, 1622, '20 August 1615 – 4 May 1622', '1615年8月20日—1622年5月4日'),
                              ('R013730', 1631, 1636, '1631 – 24 February 1636 (from 8 February in enwiki, 8 March in WorldStatesmen)', '1631年—1636年2月24日（英文维基起于2月8日，WorldStatesmen起于3月8日）'),
                              ('R013731', 1636, 1636, '27 February – 14 August 1636', '1636年2月27日—8月14日'),
                              ('R013732', 1636, 1641, '27 August 1636 – January/February 1641', '1636年8月27日—1641年1/2月'),
                              ('R013733', 1641, 1660, '1641 – 23 January 1660 (from 23 February in enwiki, 22 January in WorldStatesmen)', '1641年—1660年1月23日（英文维基起于2月23日，WorldStatesmen起于1月22日）'),
                              ('R013734', 1660, 1665, '23 January 1660 – 29 October 1665; killed at Mbwila', '1660年1月23日—1665年10月29日；战死于姆布维拉')]:
    chk(KON, rid, a, b, CT, EXD[0].format(ytxt), EXD[1].format(ztxt), MK, sp=XA, ep=XA)
chk(KON, 'R013727', 1622, 1624, CT, 'enwiki 27 April 1622 – 13 April 1624, WorldStatesmen 26 May 1622 – 3 April 1624; defeated the Portuguese at Mbanda Kasi', '英文维基作1622年4月27日—1624年4月13日，WorldStatesmen作1622年5月26日—1624年4月3日；于姆班达卡西击败葡萄牙人', MK, sp=XA, ep=XA)
chk(KON, 'R013728', 1624, 1626, CT, 'enwiki 13 April 1624 – 26 June 1626, WorldStatesmen 27 April 1624 – 7 March 1626', '英文维基作1624年4月13日—1626年6月26日，WorldStatesmen作1624年4月27日—1626年3月7日', MK, sp=XA, ep=XA)
chk(KON, 'R013729', 1626, 1631, CT, 'both lists March 1626 – 7 March 1631', '两表皆作1626年3月—1631年3月7日', MK, sp=XA, ep=XA)
# the civil war (S284 R3 a): kings holding São Salvador as monarchs; the lines at Kibangu, Nkondo, Lemba-Mbula and Mbamba-Lovata as rival claimants
chk(KON, 'R013736', 1665, 1665, CT, 'both lists November–December 1665 at São Salvador, put on the throne by Soyo; deposed and fled to Nkondo (rival row)', '两表皆作1665年11—12月据圣萨尔瓦多，为索约所立；被废后逃往恩孔多（见对立行）', MK, sp=XA, ep=XA)
add(KON, 'Afonso II', '阿丰索二世', 1665, 1669, CT, 'both lists: at Nkondo from December 1665 (WorldStatesmen; 1666 in enwiki) until his death (1669), claiming the throne', '两表：自1665年12月（WorldStatesmen；英文维基作1666年）据恩孔多，至其死（1669年），主张王位', MK, sp=XA, ep=XA, role=RC, alt_name_en='Nkondo', alt_name_zh='恩孔多')
chk(KON, 'R013735', 1665, 1666, CT, 'both lists December 1665 – June 1666; killed when Soyo marched on São Salvador', '两表皆作1665年12月—1666年6月；索约进军圣萨尔瓦多时被杀', MK, sp=XA, ep=XA)
chk(KON, 'R013737', 1666, 1669, CT, 'both lists June 1666 – January 1669; elected under Soyo\'s auspices', '两表皆作1666年6月—1669年1月；于索约主持下当选', MK, sp=XA, ep=XA)
chk(KON, 'R013738', 1666, 1670, PB, 'both lists 1666–1669/70 at Kibangu; killed by Rafael I; his sons founded the Água Rosada line', '两表皆作1666—1669/70年据基班古；为拉斐尔一世所杀；其子创阿瓜罗萨达支系', MK, sp=XA, role=RC)
chk(KON, 'R013741', 1669, 1669, CT, 'both lists January–June 1669 at São Salvador; driven out by Soyo to Lemba (rival row)', '两表皆作1669年1—6月据圣萨尔瓦多；为索约逐往伦巴（见对立行）', MK, sp=XA, ep=XA)
add(KON, 'Pedro III Nsimba Ntamba', '佩德罗三世', 1669, 1680, DP, 'both lists: at Lemba-Mbula from June 1669 to 1680/83; burnt São Salvador (1678); assassinated by Manuel de Nóbrega under a truce (1680 in "Kongo Civil War")', '两表：自1669年6月据伦巴—姆布拉至1680/83年；焚圣萨尔瓦多（1678年）；于休战中为曼努埃尔·德诺布雷加所刺（《刚果内战》作1680年）', MK, sp=XA, role=RC)
chk(KON, 'R013739', 1669, 1670, CT, 'both lists June 1669 – end of 1670; placed by Soyo, overthrown by Rafael I', '两表皆作1669年6月—1670年底；为索约所立，为拉斐尔一世所推翻', MK, sp=XA, ep=XA)
chk(KON, 'R013740', 1673, 1674, CT, 'both lists mid-1673 – mid-1674 at São Salvador; earlier at Nkondo (rival row)', '两表皆作1673年中—1674年中据圣萨尔瓦多；此前据恩孔多（见对立行）', MK)
add(KON, 'Afonso III Mvemba a Nimi', '阿丰索三世', 1669, 1673, CT, 'both lists: at Nkondo after his brother Afonso II, 1669 – mid-1673', '两表：继其兄阿丰索二世据恩孔多，1669年—1673年中', MK, sp=XA, role=RC)
chk(KON, 'R013742', 1670, 1673, CT, 'both lists end of 1670 – mid-1673; sought Portuguese help against Soyo', '两表皆作1670年底—1673年中；求葡萄牙助其对抗索约', MK)
chk(KON, 'R013743', 1670, 1685, DP, 'both lists 1669/70–1685/89 at Kibangu; killed by Pedro III\'s partisans', '两表皆作1669/70—1685/89年据基班古；为佩德罗三世一派所杀', MK, role=RC)
chk(KON, 'R013744', 1673, 1709, PB, 'both lists 1673–1709 at Nkondo; sister of Garcia II, the matriarch of the Kinlaza, who sought to reconcile the factions', '两表皆作1673—1709年据恩孔多；加西亚二世之妹，金拉扎之女家长，力图调和诸派', MK, ep=XA, role=RC)
chk(KON, 'R013745', 1674, 1678, CT, 'both lists mid-1674 – mid-1678; killed in the sack of São Salvador', '两表皆作1674年中—1678年中；于圣萨尔瓦多遭洗劫时被杀', MK)
chk(KON, 'R013746', 1678, 1715, DP, 'both lists 1678–1715 at Mbamba-Lovata (Manuel de Nóbrega; enwiki d. 1715; WorldStatesmen conflates him with Manuel II, d. 1743)', '两表皆作1678—1715年据姆班巴—洛瓦塔（曼努埃尔·德诺布雷加；英文维基作1715年卒；WorldStatesmen与卒于1743年之曼努埃尔二世相混）', MK, role=RC)
chk(KON, 'R013747', 1680, 1716, DP, 'both lists 1680/83–1716 at Lemba-Mbula; defeated by Pedro IV at Mbula (4 October 1709), refused to recognise him', '两表皆作1680/83—1716年据伦巴—姆布拉；于姆布拉为佩德罗四世所败（1709年10月4日），拒不承认之', MK, role=RC)
chk(KON, 'R013749', 1685, 1686, DP, 'both lists 1685/89–1686/90 at Kibangu (the legacy row had 1689–1690)', '两表皆作1685/89—1686/90年据基班古（旧行作1689—1690年）', MK, role=RC)
chk(KON, 'R013750', 1686, 1688, DP, 'both lists 1686/90–1687/91 at Kibangu; overthrown by the Água Rosada brothers (1688 in "Kongo Civil War")', '两表皆作1686/90—1687/91年据基班古；为阿瓜罗萨达兄弟所推翻（《刚果内战》作1688年）', MK, role=RC)
chk(KON, 'R013748', 1688, 1695, PB, 'both lists 1688 (1687/91 in WorldStatesmen) – December 1695 at Kibangu', '两表皆作1688年（WorldStatesmen作1687/91年）—1695年12月据基班古', MK, ep=XA, role=RC)
chk(KON, 'R013751', 1691, 1692, DP, 'both lists 1691–1692 at São Salvador; executed 23 September 1693 (enwiki) or 1692 (WorldStatesmen)', '两表皆作1691—1692年据圣萨尔瓦多；1693年9月23日被处决（英文维基）或1692年（WorldStatesmen）', MK)
chk(KON, 'R013752', 1695, 1718, CT, 'both lists: at Kibangu from 1 December 1695, recognised by most claimants and the Capuchins, reunited the kingdom at São Salvador (15 February 1709), died 21 February 1718', '两表：自1695年12月1日据基班古，获多数主张者与嘉布遣会承认，于圣萨尔瓦多统一王国（1709年2月15日），1718年2月21日卒', MK, sp=XA, ep=XA)
chk(KON, 'R013753', 1704, 1709, CT, 'both lists 1704 – 15 February 1709 at São Salvador, protector of Kimpa Vita\'s Antonians; beheaded after Pedro IV\'s victory', '两表皆作1704年—1709年2月15日据圣萨尔瓦多，金帕·维塔安东尼派之保护者；佩德罗四世胜后被斩首', MK, sp=XA, ep=XA, role=RC)
chk(KON, 'R013754', 1718, 1743, CT, 'both lists 21 February 1718 – 21 April 1743', '两表皆作1718年2月21日—1743年4月21日', MK, sp=XA, ep=XA)
chk(KON, 'R013755', 1743, 1752, CT, 'both lists 27 July 1743 – 31 March 1752', '两表皆作1743年7月27日—1752年3月31日', MK, sp=XA, ep=XA)
chk(KON, 'R013756', 1752, 1758, PB, 'both lists from 27 August 1752; enwiki "post 1758", WorldStatesmen to 1758', '两表皆作自1752年8月27日起；英文维基作“1758年后”，WorldStatesmen作至1758年', MK, sp=XA)
for en, zh, a, b in [('Afonso IV Nkanga a Nkanga', '阿丰索四世', 1758, 1760), ('António II Mvita a Mpanzu', '安东尼奥二世', 1760, 1762), ('Sebastião Nanga kia Kunga', '塞巴斯蒂昂·南加·基亚·昆加', 1762, 1763)]:
    add(KON, en, zh, a, b, PB, f'WorldStatesmen {a}–{b}; named without dates in the enwiki list (between Nicolau I and Pedro V)', f'WorldStatesmen作{a}—{b}年；英文维基列表有名无年（在尼古劳一世与佩德罗五世之间）', MK)
chk(KON, 'R013757', 1763, 1764, CT, 'both lists September 1763 – 1764; a Kimpanzu driven out by Álvaro XI', '两表皆作1763年9月—1764年；为阿尔瓦罗十一世所逐之金潘祖', MK, sp=XA, ep=XA)
add(KON, 'Pedro V Ntivila a Nkanga', '佩德罗五世', 1764, 1779, PB, 'WorldStatesmen: in dissidence in Ambamba Lovata to 1779; "Kingdom of Kongo": kept a separate court at Sembo in Luvota and never acknowledged the usurpation', 'WorldStatesmen：据安班巴洛瓦塔叛立至1779年；《刚果王国》：于卢沃塔之森博另立朝廷，始终不承认篡位', MK, sp=XA, role=RC)
chk(KON, 'R013758', 1764, 1778, DP, 'enwiki May 1764 – 1778, WorldStatesmen May 1764 – 1779', '英文维基作1764年5月—1778年，WorldStatesmen作1764年5月—1779年', MK, sp=XA)
chk(KON, 'R013759', 1778, 1785, DP, 'enwiki 1778–1785, WorldStatesmen 15 December 1779 – 1785; won the battle of São Salvador (1781)', '英文维基作1778—1785年，WorldStatesmen作1779年12月15日—1785年；赢得圣萨尔瓦多之战（1781年）', MK, ep=XA)
chk(KON, 'R013760', 1785, 1787, CT, 'both lists 1785–1787 (April 1785 in WorldStatesmen); died suddenly, perhaps poisoned', '两表皆作1785—1787年（WorldStatesmen作1785年4月）；暴卒，或遭毒杀', MK, sp=XA, ep=XA)
chk(KON, 'R013761', 1787, 1791, DP, 'enwiki 1787–unknown, WorldStatesmen 22 June 1787 – 1791 (the legacy row had 1787 only)', '英文维基作1787年—不详，WorldStatesmen作1787年6月22日—1791年（旧行仅作1787年）', MK, sp=XA)
chk(KON, 'R013762', 1791, 1793, DP, 'enwiki unknown–1793, WorldStatesmen 1791–1793', '英文维基作不详—1793年，WorldStatesmen作1791—1793年', MK, ep=XA)
chk(KON, 'R013763', 1793, 1794, CT, 'both lists 1793–1794', '两表皆作1793—1794年', MK, sp=XA, ep=XA)
chk(KON, 'R013764', 1794, 1803, CT, 'both lists 1794–1803 (from 10 January in enwiki, 10 March in WorldStatesmen); divided the succession between three parties', '两表皆作1794—1803年（英文维基起于1月10日，WorldStatesmen起于3月10日）；将继承分予三派', MK, sp=XA, ep=XA)
chk(KON, 'R013765', 1803, 1830, CT, 'both lists 1803 – January 1830 ("Kingdom of Kongo": proclaimed himself in 1805)', '两表皆作1803年—1830年1月（《刚果王国》：1805年自立）', MK, sp=XA, ep=XA)
chk(KON, 'R013766', 1830, 1842, CT, 'both lists 1830–1842; overthrown by Henrique III, kept up his claims at Mbanza Mputo', '两表皆作1830—1842年；为恩里克三世所推翻，于姆班扎姆普托续主张王位', MK, sp=XA, ep=XA)
chk(KON, 'R013767', 1842, 1857, CT, 'both lists 1842 – January 1857 (23 January in WorldStatesmen)', '两表皆作1842年—1857年1月（WorldStatesmen作1月23日）', MK, sp=XA, ep=XA)
chk(KON, 'R013768', 1857, 1859, CT, 'both lists January 1857 – 7 August 1859; driven from São Salvador by Pedro V with Portuguese troops, kept a base at Nkunga; the row ends with the polity', '两表皆作1857年1月—1859年8月7日；为佩德罗五世借葡军逐出圣萨尔瓦多，据恩昆加；本行止于政体终止', MK, sp=XA, ep=XA)

# --- Loango: enwiki "List of rulers of Loango" (after Martin 1972); frwiki "Liste de Mâ Loango"; WorldStatesmen "Lwããgu" (from 1773)
ML, NG = 'title.maloango', 'title.nganga_mvumbi'
chk(LOA, 'R015484', 1565, 1624, DP, 'enwiki: a king who took the throne about 1565 and ruled "a good 60 years" (Dutch, 1625), very likely Njimbe, the founder in the traditions (Dennett, Bastian); Battell (c. 1610) names "Gymbe" as the predecessor of the reigning king; frwiki c. 1600–1660; not in WorldStatesmen (founded c. 1600)',
    '英文维基：约1565年即位、统治“足足六十年”之王（荷兰，1625年），极可能即传说中之开国者恩金贝（丹尼特、巴斯蒂安）；巴特尔（约1610年）称“金贝”为在位国王之前任；法文维基作约1600—1660年；WorldStatesmen未载（作约1600年立国）', ML)
add(LOA, 'Iemby Cambrijs', '伊恩比·坎布赖斯', 1624, 1624, PB, 'enwiki: named in an anonymous Dutch source as the sister\'s son and successor of the king who died about 1624; not in WorldStatesmen or frwiki', '英文维基：佚名荷兰资料称其为约1624年去世之王之外甥兼继承人；WorldStatesmen与法文维基未载', ML, sp=FL, ep=FL)
chk(LOA, 'R015485', 1663, 1664, PB, 'enwiki: baptised Afonso by the Capuchin Bernardo Ungaro (1663); a non-Christian rival took over at his death and was overthrown in 1665; not in WorldStatesmen', '英文维基：1663年为嘉布遣会士贝尔纳多·温加罗施洗名阿丰索；其死后非基督徒对手继位，1665年被推翻；WorldStatesmen未载', ML, sp=XA)
chk(LOA, 'R015486', 1701, 1701, PB, 'enwiki: Nathaniel Uring (1701) found the king recently dead and affairs in the hands of "Mucundy", the officer over women\'s affairs; not in WorldStatesmen', '英文维基：纳撒尼尔·尤林（1701年）见国王新丧，政务操于“穆昆迪”（掌妇女事务之官）；WorldStatesmen未载', 'title.regent_shezheng', sp=FL, ep=FL, role='regent')
chk(LOA, 'R015487', 1766, 1766, PB, 'enwiki: the king who died in 1766 (Proyart\'s missionaries), followed by a seven-year interregnum; frwiki: Makosso Ma Nombo, d. 1766; not in WorldStatesmen', '英文维基：卒于1766年之王（普鲁瓦亚尔之传教士），其后空位七年；法文维基：马科索·马·农博，卒于1766年；WorldStatesmen未载', ML, sp=FL, ep=XA)
chk(LOA, 'R015488', 1773, 1787, PB, 'enwiki and frwiki 1773–1787 (Degrandpré saw his funeral in 1787; frwiki "Moe Poaty I"); WorldStatesmen 1773–1787 as Nõbo Sinda of the Kõde dynasty; Pechuël-Loesche: the last crowned king', '英文维基与法文维基作1773—1787年（德格朗普雷于1787年目睹其葬礼；法文维基作“莫埃·波阿蒂一世”）；WorldStatesmen作科德王朝之诺博·辛达，1773—1787年；佩许埃尔-勒施：最后一位加冕之王', ML, sp=XA, ep=XA)
chk(LOA, 'R015489', 1787, 1800, PB, 'enwiki: the Nganga Mvumbi, "priest of the corpse", held royal authority over Buatu\'s unburied body from 1787 until at least 1800; several succeeded one another (names not ordered); not in WorldStatesmen', '英文维基：恩甘加姆文比，“遗体祭司”，自1787年至少至1800年守布阿图未葬之遗体而掌王权；数人相继（名序不明）；WorldStatesmen未载', NG, sp=XA, role='regent')
chk(LOA, 'R015490', 1874, 1874, DP, 'enwiki and frwiki: Nombe (Nombo) ?–1874; WorldStatesmen has Makoso "Tutili nvula" 18..–1879 here', '英文维基与法文维基：农贝（农博），?—1874年；WorldStatesmen此处作马科索“图蒂利恩武拉”，18..—1879年', NG, sp=FL, ep=XA)
chk(LOA, 'R015491', 1874, 1883, DP, 'enwiki 1874–1883/4, frwiki 1874–1882/1883; WorldStatesmen Makoso Mansãgu 1879–1885; a king of the first degree (Nganga Mvumbi, frwiki)', '英文维基作1874—1883/4年，法文维基作1874—1882/1883年；WorldStatesmen作马科索·曼桑古，1879—1885年；初阶之王（恩甘加姆文比，法文维基）', NG, sp=XA)
add(LOA, 'Makosso Tchikussu', '马科索·奇库苏', 1883, 1883, PB, 'enwiki list from 1883/4 (Makosso Chikussu); frwiki: signed the treaty with Lt Robert Cordier, 12 March 1883; not in WorldStatesmen; the row ends with the polity', '英文维基列表作1883/4年起（马科索·奇库苏）；法文维基：1883年3月12日与海军上尉罗贝尔·科尔迪耶签约；WorldStatesmen未载；本行止于政体终止', NG, ep=XA)

# --- Tio: enwiki "Tio Kingdom" (list after Vansina); WorldStatesmen "Tyo (Téké)"
OK_ = 'title.okoo'
add(TIO, 'Ngantso', '恩甘佐', 1800, 1800, DP, 'enwiki list: c. 1800, at the same time as the high lord Nzã Mbã; WorldStatesmen first of the undated makokos', '英文维基列表：约1800年，与高级领主恩扎·姆巴同时；WorldStatesmen列为首位无年代之马科科', OK_, sp=FL, ep=FL)
add(TIO, 'Opontaba', '奥蓬塔巴', '', 1815, DP, 'enwiki list: ?–(1810–1820); built Mbe Nkulu and seized the nkobi of the northern lords; WorldStatesmen undated; the start is not dated', '英文维基列表：?—（1810—1820年）；建姆贝恩库卢并夺取北方领主之恩科比；WorldStatesmen无年代；起年不详', OK_, sp=UN)
add(TIO, 'Ncu acumpfiri', '恩楚·阿昆普菲里', 1815, 1840, DP, 'enwiki list and WorldStatesmen: named between Opontaba and Pieele, not dated (the years only place him between them)', '英文维基列表与WorldStatesmen：列于奥蓬塔巴与皮埃莱之间，无年代（年份仅表其位于二者之间）', OK_)
add(TIO, 'Pieele', '皮埃莱', 1840, 1870, DP, 'enwiki list: undated, son of Opontaba; put down a nephew\'s revolt about the mid-19th century and moved the capital to Ngõ; WorldStatesmen undated (Nge ilieele and Ngoolua may have reigned between him and Iloo)', '英文维基列表：无年代，奥蓬塔巴之子；约19世纪中叶平定外甥之叛并迁都恩戈；WorldStatesmen无年代（恩盖·伊利埃莱与恩古卢阿或在其与伊洛之间在位）', OK_)
add(TIO, 'Iloo I', '伊洛一世', 1870, 1884, PB, 'enwiki list (1865–75)–1892; WorldStatesmen 1880?–1892; signed de Brazza\'s treaty (10 September 1880) and ratified it (April 1884); the row ends with the polity', '英文维基列表作（1865—75年）—1892年；WorldStatesmen作1880?—1892年；签署德布拉柴条约（1880年9月10日）并确认之（1884年4月）；本行止于政体终止', OK_, ep=XA)

# --- Soyo: enwiki "Soyo", "Battle of Kitombo", "Kongo Civil War"; Biographie Coloniale Belge (Cuvelier)
SY = 'title.mani_soyo'
add(SOY, 'Daniel da Silva', '达尼埃尔·达席尔瓦', 1641, 1650, PB, 'enwiki: replaced Count Paulo in 1641 and defeated Garcia II\'s wars; BCB: his cousin Miguel elected in 1650; not in WorldStatesmen', '英文维基：1641年取代保罗伯爵并击败加西亚二世之战；BCB：其堂兄弟米格尔于1650年当选；WorldStatesmen未载', SY, sp=XA)
add(SOY, 'Miguel da Silva', '米格尔·达席尔瓦', 1650, 1658, PB, 'BCB: count of Soyo elected 1650, cousin of Daniel, died 1658; not in enwiki or WorldStatesmen', 'BCB：1650年当选索约伯爵，达尼埃尔之堂兄弟，1658年卒；英文维基与WorldStatesmen未载', SY, sp=XA, ep=XA)
add(SOY, 'Paulo da Silva', '保罗·达席尔瓦', 1666, 1669, DP, 'enwiki: the "Prince of Soyo Paulo da Silva" marched on São Salvador (1666) and placed Álvaro IX (1669); the Mbidizi article makes him the count\'s brother, killed in 1670', '英文维基：“索约亲王保罗·达席尔瓦”进军圣萨尔瓦多（1666年）并立阿尔瓦罗九世（1669年）；《姆比迪齐河之战》以其为伯爵之弟，1670年阵亡', SY, sp=FL)
add(SOY, 'Estêvão da Silva', '埃斯特旺·达席尔瓦', 1670, 1672, DP, 'enwiki: count of Soyo at Mbidizi and Kitombo (1670), killed in 1670 ("Kongo Civil War", "Battle of Kitombo"); BCB: succeeded by his brother Pedro in August 1672', '英文维基：基通博与姆比迪齐之战（1670年）时之索约伯爵，1670年阵亡（《刚果内战》《基通博之战》）；BCB：其弟佩德罗于1672年8月继位', SY, sp=FL, ep=XA)
add(SOY, 'Pedro da Silva', '佩德罗·达席尔瓦', 1672, 1674, DP, 'BCB: Pedro Mfutila Nzinga da Silva succeeded his brother in August 1672, killed in a riot (1674?); enwiki: led the army at Kitombo (1670)', 'BCB：佩德罗·姆富蒂拉·恩津加·达席尔瓦于1672年8月继其兄位，死于民变（1674年?）；英文维基：于基通博（1670年）统军', SY, sp=XA)
add(SOY, 'Paulo da Silva', '保罗·达席尔瓦', 1674, 1676, DP, 'BCB: Dom Paul da Silva succeeded Pedro (1674?); enwiki: "several changes of rulership" in the early 1670s', 'BCB：堂保罗·达席尔瓦继佩德罗位（1674年?）；英文维基：1670年代初“统治者数度更替”', SY)
add(SOY, 'Estêvão II da Silva', '埃斯特旺二世·达席尔瓦', 1676, 1680, PB, 'enwiki: ruler from 1676, a power broker in Kongo; BCB: Antoine Barreto succeeded "Étienne de Silva" about 1680', '英文维基：1676年起为统治者，左右刚果政局；BCB：安托万·巴雷托约1680年继“艾蒂安·德席尔瓦”位', SY, sp=XA)
add(SOY, 'António Barreto da Silva', '安东尼奥·巴雷托·达席尔瓦', 1680, 1691, PB, 'enwiki (António II): at war with Kakongo and Ngoyo in the 1680s; BCB: succeeded about 1680, negotiated peace with Luanda, died 12 June 1691', '英文维基（安东尼奥二世）：1680年代与卡孔戈及恩戈约交战；BCB：约1680年继位，与罗安达议和，1691年6月12日卒', SY, ep=XA)
add(SOY, 'João Barreto da Silva', '若昂·巴雷托·达席尔瓦', 1691, 1697, PB, 'BCB: elected 1691, nephew of António Barreto, supported the pretender Manuel Afonso and made war on the king of Ngoyo, died about 1697; not in enwiki', 'BCB：1691年当选，安东尼奥·巴雷托之侄，支持王位主张者曼努埃尔·阿丰索并与恩戈约国王交战，约1697年卒；英文维基未载', SY, sp=XA)


# ------------------------------------------------------------------ 6. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None, sp=CA, ep=XA):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
# Kongo
A(KON, 'government_type', 'gov.mon.elective', '', 1390, 1859, 'The manikongo elected from the royal kanda by the electors (the mwene Vunda, the mwene Mbata and others) and the royal council; provinces under appointed governors', '由选王者（姆韦内文达、姆韦内姆巴塔等）与王室会议自王族坎达中选出之马尼刚果；诸省由委任长官治理', cert=CT)
A(KON, 'language', 'lang.kongo', 'official', 1390, 1859, 'Kikongo; Portuguese at court and in letters from the 16th century', '刚果语；16世纪起宫廷与书信用葡萄牙语', cert=CT)
A(KON, 'ethnic_group', 'eth.kongo', 'ruling', 1390, 1859, 'The Bakongo', '巴刚果人', cert=CT)
A(KON, 'religion', 'rel.kongo_religion', 'official', 1390, 1491, 'The Kongo cults of the nkisi and the ancestors', '刚果之恩基西与祖先崇拜', cert=CT)
A(KON, 'religion', 'rel.catholicism', 'official', 1491, 1859, 'Catholicism from João I\'s baptism (1491) and as the court religion under Afonso I and after; a see at São Salvador from 1596', '自若昂一世受洗（1491年）起，阿丰索一世及其后为宫廷宗教之天主教；1596年起圣萨尔瓦多设主教区', cert=CT, sp=XA)
A(KON, 'capital', 'place.sao_salvador', 'seat', 1390, 1678, 'Mbanza Kongo, renamed São Salvador (1570s)', '姆班扎刚果，1570年代改名圣萨尔瓦多', cert=CT)
A(KON, 'capital', 'place.sao_salvador', 'seat', 1709, 1859, 'São Salvador, resettled by Pedro IV (1709) after the years of abandonment (1678–1709), when the kings held the mountain fortresses of Kibangu, Nkondo and Lemba', '佩德罗四世于荒废期（1678—1709年，诸王据基班古、恩孔多与伦巴诸山寨）后重新安置之圣萨尔瓦多（1709年）', cert=CT, sp=XA, primary=F)
# Loango
A(LOA, 'government_type', 'gov.mon.elective', '', 1565, 1883, 'The Maloango with the council of ministers (Mamboma, Mangofo, Makaka, Mfouka and others) and the provincial governors; elected by the late king\'s office-holders', '马洛安果与大臣会议（马姆博马、曼戈福、马卡卡、姆富卡等）及诸省长官；由先王之官员推选', cert=CT, sp=CA)
A(LOA, 'language', 'lang.vili', 'official', 1565, 1883, 'Vili (Fiote), a northern Kikongo language', '维利语（菲奥特语），北部刚果语之一', cert=CT)
A(LOA, 'ethnic_group', 'eth.vili', 'ruling', 1565, 1883, 'The Vili, with the Yombe, Kunyi, Lumbu and Babongo', '维利人，及永贝、昆伊、伦布与巴邦戈人', cert=CT)
A(LOA, 'religion', 'rel.kongo_religion', 'official', 1565, 1883, 'The nkisi shrines and the sacred kingship; missions in 1663 and 1766–1776 without a lasting church', '恩基西神龛与神圣王权；1663年与1766—1776年传教未建持久教会', cert=CT)
A(LOA, 'capital', 'place.buali', 'seat', 1565, 1883, 'Buali (Mbanza Loango); the Kõde kings at Diosso from 1773', '布阿利（姆班扎卢安果）；1773年起科德王朝诸王居迪奥索')
# Tio
A(TIO, 'government_type', 'gov.mon.elective', '', 1400, 1884, 'The õkoo chosen from the royal kin by the lords Ngeiliino, Ngandzio, Ngampo and Ngaaliõ; lords and squires holding domains and tribute', '由恩盖利诺、恩甘齐奥、恩甘波与恩加利奥诸领主自王族中选出之奥科；领主与乡绅持领地与贡赋')
A(TIO, 'language', 'lang.teke_east', 'official', 1400, 1884, 'Eastern Teke (Tio)', '东泰凯语（蒂奥语）', cert=CT)
A(TIO, 'ethnic_group', 'eth.teke', 'ruling', 1400, 1884, 'The Tio (eastern Teke) of the plateau and the Pool', '高原与马莱博湖之蒂奥人（东泰凯人）', cert=CT)
A(TIO, 'religion', 'rel.african_traditional', 'official', 1400, 1884, 'The nkira nature spirits, with the national spirit Nkwe Mbali at the Lefini falls under the Lipie', '恩基拉自然神灵，及莱菲尼瀑布由利皮耶主祀之国家神灵恩奎·姆巴利', cert=CT)
A(TIO, 'capital', 'place.mbe', 'seat', 1800, 1884, 'Mbe Nkulu ("Old Mbe"), built by Opontaba, and Mbe under Iloo I (Ngõ under Pieele); "Monsol" in the 17th-century records', '奥蓬塔巴所建之姆贝恩库卢（“旧姆贝”）及伊洛一世之姆贝（皮埃莱时为恩戈）；17世纪记载作“蒙索尔”', cert=DP)
# Soyo
A(SOY, 'government_type', 'gov.mon.elective', '', 1641, 1885, 'The count (later prince and grand prince) elected by his noble subordinates from the da Silva kanda', '由其属下贵族自达席尔瓦坎达中推选之伯爵（后为亲王与大亲王）', cert=CT, sp=XA)
A(SOY, 'language', 'lang.kongo', 'official', 1641, 1885, 'Kikongo (the Solongo of the coast); Portuguese in letters', '刚果语（沿海之索隆戈语）；书信用葡萄牙语', cert=CT, sp=XA)
A(SOY, 'ethnic_group', 'eth.kongo', 'ruling', 1641, 1885, 'The Bakongo of the coast (Solongo)', '沿海之巴刚果人（索隆戈人）', cert=CT, sp=XA)
A(SOY, 'religion', 'rel.catholicism', 'official', 1641, 1885, 'Catholicism, with a Capuchin mission from 1645 and the feast of St Luke for Kitombo', '天主教，1645年起嘉布遣会传教，以圣路加节纪念基通博之胜', cert=CT, sp=XA)
A(SOY, 'capital', 'place.mbanza_soyo', 'seat', 1641, 1885, 'Mbanza Soyo, defended by the forest of Nfinda Ngula; the port of Mpinda', '姆班扎索约，以恩芬达恩古拉森林为屏；港口姆平达', cert=CT, sp=XA)

# ------------------------------------------------------------------ 7. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (KON, 'alternative', 'Reino do Congo', '刚果王国（葡文）', 1482, 1859, 'The Portuguese name', '葡萄牙文名'),
        (LOA, 'alternative', 'Lwããgu', '卢安古', 1565, 1883, 'The Vili name (WorldStatesmen)', '维利语名（WorldStatesmen）'),
        (TIO, 'alternative', 'Anziku', '安齐库', 1400, 1700, 'The Kikongo name in the Portuguese records ("Ansiku")', '葡萄牙记载中之刚果语名（“安西库”）'),
        (TIO, 'alternative', 'Kingdom of the Great Makoko', '大马科科王国', 1400, 1884, 'The European name after the king\'s title', '欧洲人以王号所称之名'),
        (SOY, 'alternative', 'Sonho', '松约', 1641, 1885, 'The Portuguese spelling', '葡萄牙文拼法'),
        (SOY, 'historiographic', 'County of Soyo', '索约伯国', 1641, 1700, 'Before the counts took the title of prince', '伯爵改称亲王以前')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 8. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
def E(a, ay, aen, azh, p, py, pen, pzh, asrc=W, clio=False):
    if clio:
        return (a, ay, 'gis', 'cliopatria', PB, aen, azh, p, py, 'estimate', KGW, DP, pen, pzh)
    return (a, ay, 'estimate', asrc, DP, aen + '; no Cliopatria layer', azh + '；Cliopatria无图层', p, py, 'estimate', asrc, DP, pen, pzh)
K16 = ('"probably over half a million" in a core of some 130,000 km² at the end of the 16th century (enwiki)', '16世纪末约13万平方公里核心区内“或逾五十万”（英文维基）')
MEAS = {
    KON: [E(131.6, 1450, 'Cliopatria "Kingdom of Kongo" 1440–1491', 'Cliopatria“Kingdom of Kongo”1440—1491年', 0.4, 1450, 'below the late-16th-century figure', '低于16世纪末之数', clio=True),
          E(131.6, 1500, 'Cliopatria "Kingdom of Kongo" 1492–1578', 'Cliopatria“Kingdom of Kongo”1492—1578年', 0.5, 1500, *K16, clio=True),
          E(131.6, 1555, 'Cliopatria "Kingdom of Kongo" 1492–1578', 'Cliopatria“Kingdom of Kongo”1492—1578年', 0.5, 1555, *K16, clio=True),
          E(131.2, 1600, 'Cliopatria "Kingdom of Kongo" 1579–1669', 'Cliopatria“Kingdom of Kongo”1579—1669年', 0.5, 1600, *K16, clio=True),
          E(131.2, 1630, 'Cliopatria "Kingdom of Kongo" 1579–1669', 'Cliopatria“Kingdom of Kongo”1579—1669年', 0.5, 1630, *K16, clio=True),
          E(115, 1655, 'the Cliopatria layer (131.2) less Soyo, separate from 1641', 'Cliopatria图层（131.2）减去1641年起分立之索约', 0.45, 1655, 'the 16th-century figure less Soyo', '16世纪之数减去索约'),
          E(100, 1670, 'the kingdom without Soyo, divided among the claimants', '不含索约之王国，为诸主张者所分', 0.4, 1670, 'war and slave exports', '战争与奴隶输出'),
          E(90, 1690, 'the lands of the mountain kings, São Salvador empty', '诸山寨国王之地，圣萨尔瓦多荒废', 0.35, 1690, 'war and slave exports', '战争与奴隶输出'),
          E(90, 1740, 'the restored kingdom with Nsundi and the outer provinces only nominal', '复兴之王国，恩松迪与外围诸省仅名义归属', 0.35, 1740, 'no figure', '无数字'),
          E(80, 1780, 'São Salvador and the provinces that recognised the king', '圣萨尔瓦多及承认国王之诸省', 0.3, 1780, 'up to 62,000 slaves exported in 1780–1790 (enwiki)', '1780—1790年输出奴隶至多6.2万（英文维基）'),
          E(70, 1840, 'the royal domain among the trading clans', '诸商业氏族间之王室领地', 0.3, 1840, 'no figure', '无数字')],
    LOA: [E(50, 1620, 'from the Kouilou to near the Congo mouth at its height (enwiki); the legacy figure 100 is the sphere of influence', '极盛时自奎卢河至近刚果河口（英文维基）；旧有数字100为势力范围', 0.2, 1620, 'no figure', '无数字'),
          E(50, 1680, 'the same lands', '疆土同前', 0.2, 1680, 'no figure', '无数字'),
          E(40, 1750, 'Loango after Kakongo and Ngoyo went their own way', '卡孔戈与恩戈约自行其是后之卢安果', 0.2, 1750, 'no figure', '无数字'),
          E(30, 1840, 'the coast and the Kouilou valley', '海岸与奎卢河谷', 0.15, 1840, 'no figure', '无数字')],
    TIO: [E(50, 1600, 'the plateau about 320 by 240 km at its widest (enwiki), the Pool included', '高原最宽处约320×240公里（英文维基），含马莱博湖', 0.15, 1600, 'a sparsely peopled plateau', '人烟稀少之高原'),
          E(50, 1750, 'the same lands', '疆土同前', 0.12, 1750, 'slave and ivory exports', '奴隶与象牙输出'),
          E(40, 1850, 'the plateau after the Bobangi gained the river', '博班吉人取得河道后之高原', 0.1, 1850, 'no figure', '无数字')],
    SOY: [E(12, 1650, 'from the Congo mouth to the Loge, about 100 km inland (enwiki), with Pambala and Lovata', '自刚果河口至洛热河，向内陆约100公里（英文维基），含潘巴拉与洛瓦塔', 0.1, 1650, 'Mbanza Soyo about 30,000 in 1670 (enwiki)', '1670年姆班扎索约约三万人（英文维基）'),
          E(12, 1690, 'the same lands', '疆土同前', 0.1, 1690, 'Mbanza Soyo about 30,000 in 1670 (enwiki)', '1670年姆班扎索约约三万人（英文维基）'),
          E(10, 1800, 'the coast between the Congo mouth and Ambriz', '刚果河口至安布里什之间海岸', 0.08, 1800, 'no figure', '无数字')]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
OURS = set()
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= v[1] <= e and s <= v[8] <= e, (sid, s, e, v[1], v[8])
        MS(sid, *v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer or estimate in another phase or polity).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段或政体之同一图层或估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 9. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PB)
    kw.setdefault('start_precision', CA); kw.setdefault('end_precision', CA)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))
XEX = dict(start_precision=XA, end_precision=XA)
ev('Baptism of Nzinga a Nkuwu', '恩津加·阿·恩库武受洗', 'evt.conversion', 1491, 1491, [(KON, 'party', PH_), (POR, 'party', '')],
   'The manikongo Nzinga a Nkuwu was baptised as João I on 3 May 1491 by Portuguese priests; he returned to the old religion about 1495, but his son Afonso I made Catholicism the religion of the court.',
   '马尼刚果恩津加·阿·恩库武于1491年5月3日由葡萄牙教士施洗为若昂一世；约1495年复归旧教，然其子阿丰索一世使天主教成为宫廷宗教。', SRC_KON, certainty=CT, start_month='5', start_day='3', **XEX)
ev('Jaga invasion of Kongo', '贾加入侵刚果', 'evt.invasion', 1568, 1570, [(KON, 'affected', PH_)],
   'The Jaga invaded Kongo from the east (1568), drove Álvaro I from São Salvador to an island in the Congo and were expelled with the help of a Portuguese expedition from São Tomé (c. 1570–1573).',
   '贾加人自东方入侵刚果（1568年），逐阿尔瓦罗一世自圣萨尔瓦多至刚果河中一岛，后借圣多美葡萄牙远征军之助被逐（约1570—1573年）。', SRC_KON)
ev('Battle of Mbumbi', '姆本比之战', 'evt.battle', 1622, 1622, [(KON, 'party', PH_), (POR, 'party', '')],
   'The Portuguese governor of Angola invaded southern Kongo and won at Mbumbi (1622); Pedro II defeated the invaders at Mbanda Kasi the same year, opening the first Kongo–Portuguese war.',
   '葡属安哥拉总督入侵刚果南部，于姆本比获胜（1622年）；同年佩德罗二世于姆班达卡西击败入侵者，开启第一次刚果—葡萄牙战争。', SRC_KON)
ev('Kongo–Soyo wars', '刚果—索约战争', 'evt.war', 1641, 1656, [(KON, 'party', ''), (SOY, 'party', ST_)],
   'Garcia II\'s campaigns of 1641, 1643, 1645 and 1656 to impose his own count on Soyo all failed at the fortified forest of Nfinda Ngula; in 1645 his son Afonso was captured and ransomed through the Capuchins.',
   '加西亚二世于1641、1643、1645与1656年为向索约强加己任之伯爵而发动之征战皆败于设防之恩芬达恩古拉森林；1645年其子阿丰索被俘，经嘉布遣会赎回。', X2(SRC_KON, SRC_SOY))
ev('Battle of Mbwila', '姆布维拉之战', 'evt.battle', 1665, 1665, [(KON, 'party', PH_), (POR, 'party', '')],
   'The army of Portuguese Angola defeated the army of Kongo at Ulanga below Mbanza Mbwila (29 October 1665); António I and many nobles were killed, opening the Kongo civil war.',
   '葡属安哥拉军于姆班扎姆布维拉下之乌兰加击败刚果军（1665年10月29日）；安东尼奥一世与众多贵族阵亡，刚果内战由是而起。', SRC_KON, certainty=CT, start_month='10', start_day='29', **XEX)
ev('Kongo Civil War', '刚果内战', 'evt.civil_war', 1665, 1709, [(KON, 'party', ''), (SOY, 'party', '')],
   'The war of succession between the Kinlaza and Kimpanzu houses after Mbwila, in which Soyo made and unmade kings at São Salvador, the capital was sacked (1678) and rival kings held Kibangu, Nkondo, Lemba-Mbula and Mbamba-Lovata, until Pedro IV retook São Salvador (1709).',
   '姆布维拉之战后金拉扎与金潘祖两家之继承战争，索约于圣萨尔瓦多立废诸王，都城遭洗劫（1678年），对立诸王据基班古、恩孔多、伦巴—姆布拉与姆班巴—洛瓦塔，至佩德罗四世收复圣萨尔瓦多（1709年）。', X2(SRC_KON, SRC_SOY), certainty=CT, **XEX)
ev('Battle of Kitombo', '基通博之战', 'evt.battle', 1670, 1670, [(SOY, 'party', PH_), (POR, 'party', '')],
   'The army of Soyo, with men from Ngoyo and Dutch guns, routed the Portuguese expedition sent at the request of Rafael I of Kongo, in the forest of Nfinda Ngula near Kitombo (18 October 1670); the papal nuncio then obtained Portugal\'s recognition of Soyo\'s independence.',
   '索约军得恩戈约兵员与荷兰枪炮之助，于基通博附近之恩芬达恩古拉森林大败应刚果拉斐尔一世之请而来之葡萄牙远征军（1670年10月18日）；其后教廷使节取得葡萄牙对索约独立之承认。', SRC_SOY, certainty=CT, start_month='10', start_day='18', **XEX)
ev('Sack of São Salvador', '圣萨尔瓦多遭洗劫', 'evt.battle', 1678, 1678, [(KON, 'affected', PH_)],
   'Pedro III marched on São Salvador with Jaga mercenaries (1678), killed Daniel I and burnt most of the city, which lay empty until 1705–1709.',
   '佩德罗三世率贾加雇佣兵进军圣萨尔瓦多（1678年），杀达尼埃尔一世并焚毁城市大半，城自此荒废至1705—1709年。', SRC_KON, certainty=CT, **XEX)
ev('Reunification of Kongo', '刚果统一', 'evt.unification', 1709, 1709, [(KON, 'party', PH_), (SOY, 'affected', PH_)],
   'Pedro IV marched on São Salvador and defeated Pedro Constantino da Silva and the Antonians (15 February 1709), then beat João II at Mbula (4 October 1709) and reunited the kingdom with a rotation between the Kinlaza and Kimpanzu.',
   '佩德罗四世进军圣萨尔瓦多，击败佩德罗·康斯坦丁诺·达席尔瓦与安东尼派（1709年2月15日），复于姆布拉击败若昂二世（1709年10月4日），以金拉扎与金潘祖轮替而统一王国。', SRC_KON, certainty=CT, start_month='2', start_day='15', **XEX)
ev('Expulsion of Pedro V of Kongo', '刚果佩德罗五世被逐', 'evt.coup', 1764, 1764, [(KON, 'party', PH_)],
   'Álvaro XI, a Kinlaza, drove the Kimpanzu king Pedro V from São Salvador (1764), breaking the rotation; Pedro and his successors kept a rival court at Sembo in Luvota.',
   '金拉扎之阿尔瓦罗十一世逐金潘祖国王佩德罗五世出圣萨尔瓦多（1764年），打破轮替；佩德罗及其后继者于卢沃塔之森博另立朝廷。', SRC_KON, certainty=CT, **XEX)
ev('Kongo succession war of 1857–1859', '1857—1859年刚果继承战争', 'evt.war', 1857, 1859, [(KON, 'party', EN_), (POR, 'party', '')],
   'Pedro V Elelo contested the election of Álvaro XIII, swore vassalage to Portugal for its help and with Portuguese troops took São Salvador (7 August 1859), where Portugal built a fort and kept a garrison until 1866 (1870 in other accounts).',
   '佩德罗五世·埃莱洛争夺阿尔瓦罗十三世之当选，为获葡萄牙援助宣誓臣属，借葡军取圣萨尔瓦多（1859年8月7日），葡萄牙于此筑堡驻军至1866年（他说作1870年）。', SRC_KON, certainty=CT, **XEX)
ev('Kongo–Tio wars', '刚果—蒂奥战争', 'evt.war', 1491, 1568, [(KON, 'party', ''), (TIO, 'party', '')],
   'Wars between Kongo and the Tio (Anziku) over the lands towards the Pool: in 1491 the manikongo asked the Portuguese for help against the Tio, and the Tio killed Henrique I of Kongo (1568) and possibly Bernardo I (1567).',
   '刚果与蒂奥（安齐库）争夺通往马莱博湖之地之战：1491年马尼刚果求葡萄牙助其对抗蒂奥，蒂奥人杀刚果之恩里克一世（1568年），或亦杀贝尔纳多一世（1567年）。', X2(SRC_TIO, SRC_KON))
ev('Nkobi among the Tio lords', '蒂奥领主间之恩科比', 'evt.religious', 1700, 1700, [(TIO, 'party', PH_)],
   'About 1700, with the wealth of the Loango trade route, the nkobi boxes of charms spread from Abala among the northern Tio lords, giving the high lord Nzã Mbã an ideology of power detached from the king.',
   '约1700年，随卢安果商路之财富，恩科比符咒盒自阿巴拉传入蒂奥北方领主间，使高级领主恩扎·姆巴拥有独立于国王之权力意识形态。', SRC_TIO, certainty=DP)
ev('Battle of Idzwa Itieerie', '伊兹瓦·伊蒂埃里之战', 'evt.civil_war', 1810, 1815, [(TIO, 'party', PH_)],
   'After Õkoo Opontaba seized the nkobi of the northern lords, the lord Muidzu Mpio led them against the king at Idzwa Itieerie near Mbe; the battle was inconclusive, but royal authority was reaffirmed.',
   '奥科奥蓬塔巴夺取北方领主之恩科比后，领主穆伊祖·姆皮奥率众于姆贝附近之伊兹瓦·伊蒂埃里与王交战；胜负未分，然王权得以重申。', SRC_TIO, certainty=DP)
ev('Bobangi wars', '博班吉战争', 'evt.war', 1820, 1850, [(TIO, 'party', '')],
   'Raids and counter-raids between Tio lords and Bobangi chiefs who sought to break the Tio monopoly of the Pool trade (between 1820 and 1840/50); the Tio kept the trading centres, the Bobangi the river.',
   '蒂奥领主与欲打破蒂奥人垄断马莱博湖贸易之博班吉酋长间之相互劫掠（1820至1840/50年间）；蒂奥人保住商贸中心，博班吉人得河道。', SRC_TIO, certainty=DP)
ev('Makoko Treaty', '马科科条约', 'evt.treaty', 1880, 1880, [(TIO, 'party', ''), (FR3, 'party', '')],
   'Treaty signed by Õkoo Iloo I and Pierre Savorgnan de Brazza at Mbe (10 September 1880), ceding land at Mfwa and transferring the Tio\'s sovereignty to France; a second treaty with lords at the Pool on 3 October; France ratified both on 30 November 1882.',
   '奥科伊洛一世与皮埃尔·萨沃尼昂·德布拉柴于姆贝所签条约（1880年9月10日），割让姆法之地并将蒂奥主权让予法国；10月3日与马莱博湖诸领主另订一约；法国于1882年11月30日批准二约。', SRC_TIO, certainty=CT, start_month='9', start_day='10', **XEX)
ev('Ratification of the Makoko Treaty at Mbe', '马科科条约于姆贝获确认', 'evt.annexation', 1884, 1884, [(TIO, 'affected', EN_), (FR3, 'party', '')],
   'De Brazza returned and Iloo I ratified the treaty in April 1884, Ngeiliino Opontaba and Ngantsu being forced to agree; the French sent a garrison to Iloo\'s capital at Mbe and founded Brazzaville in May 1884.',
   '德布拉柴返回，伊洛一世于1884年4月确认条约，恩盖利诺·奥蓬塔巴与恩甘楚被迫同意；法国遣驻军至伊洛之都姆贝，并于1884年5月建布拉柴维尔。', SRC_TIO, certainty=CT, start_month='4', **XEX)
ev('Loango civil war of 1663–1670s', '1663—1670年代卢安果内战', 'evt.civil_war', 1663, 1675, [(LOA, 'party', PH_)],
   'After the baptism of King Afonso (1663) a non-Christian rival took the throne at his death and was overthrown by a Christian in 1665; the war between the parties was still going on in the 1670s, and Christian exiles went to Ngoyo.',
   '国王阿丰索受洗（1663年）后，其死时非基督徒对手登位，1665年为基督徒所推翻；两派之战至1670年代仍在持续，基督徒流亡者赴恩戈约。', SRC_LOA)
ev('Regency of Mucundy in Loango', '卢安果穆昆迪摄政', 'evt.succession', 1701, 1701, [(LOA, 'party', PH_)],
   'The English merchant Nathaniel Uring found the king of Loango recently dead (1701) and dealt with "Mucundy", the officer over women\'s affairs, who governed in the interval; the record then falls silent until 1766.',
   '英国商人纳撒尼尔·尤林见卢安果国王新丧（1701年），与掌妇女事务、于空位间主政之“穆昆迪”交涉；此后记载沉寂至1766年。', SRC_LOA, **XEX)
ev('Death of Buatu of Loango', '卢安果布阿图之死', 'evt.succession', 1787, 1787, [(LOA, 'party', PH_)],
   'King Buatu died in 1787 (Degrandpré saw his funeral); no successor was crowned with the full Maloango rites for over a century, the Nganga Mvumbi and kings of the first degree keeping royal authority.',
   '国王布阿图卒于1787年（德格朗普雷目睹其葬礼）；逾百年无继承者完成马洛安果全礼加冕，由恩甘加姆文比与初阶国王维持王权。', SRC_LOA, certainty=CT, **XEX)
ev('Franco-Loango treaty of 1883', '1883年法国—卢安果条约', 'evt.treaty', 1883, 1883, [(LOA, 'party', EN_), (FR3, 'party', '')],
   'Treaty of sovereignty, trade and cession signed by Makosso Tchikussu of Loango with Lieutenant Robert Cordier of the French navy (12 March 1883; 23 March in frwiki), placing Loango under French protection; the Berlin Conference left the north to France, the south to Portugal.',
   '卢安果之马科索·奇库苏与法国海军上尉罗贝尔·科尔迪耶所签主权、贸易与割让条约（1883年3月12日；法文维基作23日），置卢安果于法国保护之下；柏林会议将北部归法国、南部归葡萄牙。', SRC_LOA, start_month='3', **XEX)
ev('Soyo war with Kakongo and Ngoyo', '索约与卡孔戈及恩戈约之战', 'evt.war', 1680, 1697, [(SOY, 'party', '')],
   'The Barreto princes of Soyo made war on Kakongo and Ngoyo north of the Congo; English traders tried in vain to protect Ngoyo, and Soyo took the island of Nzari a Kongo from Kakongo (about 1688).',
   '索约之巴雷托诸亲王对刚果河以北之卡孔戈与恩戈约用兵；英国商人保护恩戈约未果，索约约1688年自卡孔戈夺取恩扎里阿刚果岛。', X2(SRC_SOY, LCW))
ev('Portuguese District of Congo', '葡属刚果区', 'evt.annexation', 1885, 1885, [(SOY, 'affected', EN_), (POR, 'party', '')],
   'After the Berlin conference and the agreements with the Congo Free State, France and Germany (1885–1886), Portugal organised the District of Congo of Angola over the left bank of the Congo and Cabinda (from the Treaty of Simulambuco, 1 February 1885); before 1884 it had no fort or settlement north of Ambriz.',
   '柏林会议及与刚果自由邦、法、德之协定（1885—1886年）后，葡萄牙于刚果河左岸与卡宾达（据1885年2月1日辛姆兰布科条约）设安哥拉之刚果区；1884年前其于安布里什以北无要塞或聚落。', X2(SRC_SOY, LCW), certainty=DP)

# ------------------------------------------------------------------ 10. records (exclusions.csv)
XS = []
def X(**kw):
    XS.append(d.add_exclusion(**kw))
X(name_en='Kakongo and Ngoyo (c. 1550–1885)', name_zh='卡孔戈与恩戈约（约1550—1885年）', start=1550, end=1885, start_precision=CA, end_precision=XA,
  region_id='reg.central_africa', outcome='i4', related_polity_id=LOA, source=';'.join((W, LCW, WSK, INB)),
  reason_en='Tested singly on I4 and V1–V3 (S314 C012; D4 a). Kakongo (capital Kinguele, port Cabinda) appears in Afonso I\'s titles in 1535 and was '
            'independent for all purposes from the 16th century (c. 1630–1640 in frwiki), but no king list survives in the sources read. Ngoyo (Mbanza Ngoyo) '
            'was "effectively independent from about 1550" (Britannica); Soyo installed a ruler\'s son there in the 1630s (V1) and Miguel da Silva was elected '
            'ruler by 1682; its king-lists have ten names, undated before the last (Martin 1987), and WorldStatesmen dates rulers only from about 1830, after '
            'which the nobles failed to elect a king and the kingdom disintegrated. No succession of two dated rulers in the sources read for either (`i4`; D4 b '
            'would add Ngoyo, c. 1550–1830). Both signed the Treaty of Simulambuco (1885) as parts of Portuguese Congo (S318)',
  reason_zh='依I4与V1—V3逐一检验（S314 C012；D4 a）。卡孔戈（都金盖莱，港卡宾达）见于1535年阿丰索一世之称号，自16世纪起实际独立（法文维基作约1630—1640年），然所读资料无王表'
            '存世。恩戈约（姆班扎恩戈约）“约自1550年起实际独立”（不列颠百科）；1630年代索约立其统治者之子为王（V1），至1682年米格尔·达席尔瓦被选为统治者；其王表有十名，除末位外皆无年代'
            '（马丁1987年），WorldStatesmen仅自约1830年起系年，此后贵族未能选出国王，王国瓦解。所读资料中两国皆无两位有年代之相继统治者（`i4`；D4 b将增补恩戈约，约1550—1830年）。'
            '两国皆以葡属刚果之一部签署辛姆兰布科条约（1885年）（S318）')
X(name_en='Nsonso (c. 1680–1720)', name_zh='恩松索（约1680—1720年）', start=1680, end=1720, start_precision=CA, end_precision=CA,
  region_id='reg.central_africa', outcome='i4', related_polity_id=KON, source=';'.join((W, KGW)),
  reason_en='Tested on I4 and V1 (S314 C023): a land taken over by Kongo in the 16th century that became de facto independent by the end of the 17th, '
            '"larger than the Kingdom of Kongo" in a visitor\'s account of 1699 (enwiki, after Thornton 2020); no ruler of Nsonso is named in the sources read '
            '(`i4`) (S318)',
  reason_zh='依I4与V1检验（S314 C023）：16世纪为刚果所并之地，至17世纪末已实际独立，1699年一位访客记其“大于刚果王国”（英文维基，据桑顿2020年）；所读资料中无恩松索统治者之名（`i4`）（S318）')

# ------------------------------------------------------------------ 11. relations
d.add_relation(SOY, KON, 'split_from', start='1641', certainty=CT, source=SRC_SOY,
               note_en='A province of Kongo under appointed counts until Daniel da Silva claimed election by Soyo\'s nobles and defeated Garcia II (1641)', note_zh='达尼埃尔·达席尔瓦主张由索约贵族推选并击败加西亚二世（1641年）前为由委任伯爵治理之刚果省份')
d.add_relation(LOA, KON, 'split_from', start='1565', certainty=DP, source=SRC_LOA,
               note_en='"A friend of the King of Congo … a vassal in past times" (1585); independence from Kongo\'s influence about 1565 (frwiki)', note_zh='“刚果国王之友……昔为附庸”（1585年）；约1565年脱离刚果之影响（法文维基）')

# ------------------------------------------------------------------ 12. administrations (W10)
AD = []
AD.append(d.add_administration(name_en='Kongo under Portuguese protection (1859–1914)', name_zh='葡萄牙保护下之刚果（1859—1914年）', type='client_state', start=1859, end=1914,
    admin_polity_ids=';'.join((POR, POR2)), native_polity_id=KON, present_day_codes='AGO', certainty=CT, source=SRC_KON,
    note_en='W10 (S318): the kings at São Salvador from Pedro V, who swore vassalage to Portugal and took the capital with Portuguese troops (7 August '
            '1859); a Portuguese fort and garrison to 1866 (1870 in WorldStatesmen), the vassalage treaty of 1888 and a resident from 1888, the kings within the '
            'District of Congo of Portuguese Angola, until Portugal abolished the kingship after the revolt of 1913–1914',
    note_zh='W10（S318）：自宣誓臣属葡萄牙并借葡军取都城（1859年8月7日）之佩德罗五世起之圣萨尔瓦多诸王；葡萄牙要塞与驻军至1866年（WorldStatesmen作1870年），1888年臣属条约及驻扎官，'
            '诸王位于葡属安哥拉刚果区内，至葡萄牙于1913—1914年起事后废除王位'))
AD.append(d.add_administration(name_en='Portuguese Congo (1885–1975)', name_zh='葡属刚果（1885—1975年）', type='protectorate', start=1885, end=1975,
    admin_polity_ids=';'.join((POR, POR2)), present_day_codes='AGO', certainty=CT, source=';'.join((W, LCW, TSW)),
    note_en='W10 (S318): the protectorate over Cacongo, Loango (Massabi) and Ngoio by the Treaty of Simulambuco (1 February 1885) and the District of Congo of '
            'Portuguese Angola over the left bank of the Congo with Soyo and São Salvador (1885); split in 1919 into the districts of Cabinda and Zaire; Cabinda '
            'an exclave of Angola at independence (11 November 1975)',
    note_zh='W10（S318）：依辛姆兰布科条约（1885年2月1日）对卡孔戈、卢安果（马萨比）与恩戈约之保护，及葡属安哥拉于刚果河左岸含索约与圣萨尔瓦多之刚果区（1885年）；1919年分为卡宾达与'
            '扎伊尔二区；独立（1975年11月11日）时卡宾达为安哥拉之飞地'))
AD.append(d.add_administration(name_en='French Congo (1882–1910)', name_zh='法属刚果（1882—1910年）', type='colony', start=1882, end=1910,
    admin_polity_ids=FR3, present_day_codes='COG;GAB;CAF', wikidata='Q265319', certainty=CT, source=';'.join((W, LCW, TSW, WSK)),
    note_en='W10 (S318): the French Congo from France\'s ratification of de Brazza\'s treaties with the Tio (30 November 1882), with Loango from the treaty of '
            '1883 (Loango under the lieutenant-governor from 1886); joined with Gabon (1886–1888) and reorganised as Middle Congo (1903) within French '
            'Equatorial Africa (1910), which B7 records',
    note_zh='W10（S318）：自法国批准德布拉柴与蒂奥人所订条约（1882年11月30日）起之法属刚果，1883年条约后含卢安果（1886年起归副总督）；与加蓬合并（1886—1888年），改组为中刚果'
            '（1903年）并入法属赤道非洲（1910年），后者由B7记录'))

# ------------------------------------------------------------------ 13. crosswalk (Cliopatria v0.21)
d.set_crosswalk(KON, 'Kingdom of Kongo', relation='same', wikidata='Q796583', source=W,
                note_en='Snapshots 1440 to 1669 (131.6 and 131.2 thousand km²); the data has c. 1390–1859 (date_check: the layer starts 50 years late and ends 190 years early)',
                note_zh='快照1440—1669年（13.16万与13.12万平方公里）；本数据为约1390—1859年（date_check：图层起始晚50年，终止早190年）')

# ------------------------------------------------------------------ 14. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
ORDY = g('C', 'Ordinary for the period.', '同期一般水平。')
KTE = g('C', 'Iron, raffia weaving and copper; no wheel or plough.', '冶铁、酒椰编织与铜；无轮无犁。')
KTW = g('B', 'Literacy in Portuguese at court, schools and Kongo crafts.', '宫廷葡萄牙文读写、学校与刚果工艺。')
KCU = g('B', 'A Christian kingdom with churches, letters and art.', '有教堂、书信与艺术之基督教王国。')
KSO = g('C', 'Nobles, free villagers and slaves.', '贵族、自由村民与奴隶。')
KSL = g('D', 'Civil wars fed the Atlantic slave trade.', '内战助长大西洋奴隶贸易。')
CEC = g('C', 'Raffia cloth, copper and slaves for European goods.', '以酒椰布、铜与奴隶换欧洲货物。')
RT = {
  KON: [CC(g('C', 'Nzimbu shell money, raffia cloth and tribute.', '恩津布贝币、酒椰布与贡赋。'), g('B', 'Conquered Mpemba Kasi; allied with Mbata.', '征服姆彭巴卡西；与姆巴塔结盟。'),
           L('known only from later tradition.', '仅见于后世传说。'), KTE, g('C', 'An elected king with provincial governors.', '选立之王与诸省长官。'), KSO),
        CC(g('B', 'Shell money, cloth and a rising slave trade through Mpinda.', '贝币、布匹与经姆平达日增之奴隶贸易。'), g('B', 'Afonso I\'s wars; the largest state of the region.', '阿丰索一世之战；区内最大国家。'),
           g('A', 'Afonso I\'s Catholic monarchy, schools and letters to Lisbon and Rome.', '阿丰索一世之天主教君主制、学校及致里斯本与罗马之书信。'), KTW,
           g('B', 'A centralised court with appointed governors.', '有委任长官之集权朝廷。'), g('C', 'Slaves sold abroad; nobles and villagers.', '奴隶外销；贵族与村民。')),
        CC(g('B', 'The slave trade and the São Tomé connection.', '奴隶贸易与圣多美之联系。'), g('C', 'Wars with the Tio; a king killed.', '与蒂奥交战；一王阵亡。'), KCU, KTW,
           g('C', 'Contested successions among Afonso\'s heirs.', '阿丰索后裔间之继承争夺。'), KSO),
        CC(g('B', 'Trade with Luanda and the Dutch; nzimbu money.', '与罗安达及荷兰之贸易；恩津布币。'), g('B', 'Expelled the Jaga; held Angola at bay.', '驱逐贾加；抵御安哥拉。'),
           g('B', 'A cathedral see, European titles and embassies to Rome.', '主教座堂、欧式称号与赴罗马之使节。'), KTW, g('B', 'Kwilu kings with titled nobility.', '奎卢诸王与有封号之贵族。'), KSO),
        CC(CEC, g('B', 'Defeated the Portuguese at Mbanda Kasi (1622).', '于姆班达卡西击败葡萄牙人（1622年）。'), KCU, KTW,
           g('C', 'Short reigns and factional succession.', '短暂在位与派系继承。'), KSO),
        CC(CEC, g('B', 'The Dutch alliance, Kombi (1647); failed against Soyo.', '荷兰同盟，孔比之战（1647年）；对索约失利。'),
           g('B', 'Capuchin missions; a Kikongo catechism (1624) in print.', '嘉布遣会传教；刚果语教理问答（1624年）付印。'), KTW,
           g('B', 'Garcia II\'s strong kingship.', '加西亚二世之强势王权。'), KSO),
        CC(g('C', 'War and slave exports disrupted trade.', '战争与奴隶输出扰乱贸易。'), g('D', 'Defeated at Mbwila; kings made by Soyo.', '败于姆布维拉；国王由索约所立。'), KCU, KTE,
           g('D', 'Rival kings and murdered claimants.', '对立之王与遭杀之主张者。'), KSL),
        CC(g('D', 'The capital empty; trade moved to Soyo and Loango.', '都城荒废；贸易转向索约与卢安果。'), g('D', 'Mountain kings at war with each other.', '诸山寨国王相互攻战。'),
           g('B', 'The Antonian movement of Kimpa Vita.', '金帕·维塔之安东尼运动。'), KTE, g('D', 'No common government until 1709.', '1709年前无共同政府。'), KSL),
        CC(CEC, g('C', 'Local wars, as in Mbamba (1730s).', '地方战争，如姆班巴（1730年代）。'), g('B', 'African Christian art and the Nkulumbimbi legend.', '非洲基督教艺术与恩库伦宾比传说。'), KTE,
           g('C', 'A rotation between the houses; outer provinces nominal.', '诸家轮替；外围诸省仅名义归属。'), KSO),
        CC(g('C', 'Slave exports through Loango and Luanda.', '经卢安果与罗安达之奴隶输出。'), g('C', 'The battle of São Salvador (1781) with 30,000 men.', '圣萨尔瓦多之战（1781年），兵三万。'),
           ORDY, KTE, g('D', 'Succession wars and rival courts.', '继承战争与对立朝廷。'), KSL),
        CC(g('C', 'Ivory, wax and peanuts replacing slaves.', '象牙、蜡与花生取代奴隶。'), g('D', 'Kings dependent on clans and Portuguese help.', '国王依赖氏族与葡萄牙援助。'), ORDY, KTE,
           g('D', 'Trading magnates drained royal authority.', '商业巨头蚕食王权。'), KSO)],
  LOA: [CC(g('B', 'Copper, cloth and ivory to the Dutch and Luanda.', '向荷兰与罗安达输出铜、布与象牙。'), g('C', 'Conquests of Wansi, Kilongo and Piri.', '征服万西、基隆戈与皮里。'),
           g('C', 'Sacred kingship and regional nkisi shrines.', '神圣王权与地方恩基西神龛。'), KTE, g('B', 'A king with provincial rotation and appointed nobles.', '有诸省轮替与委任贵族之王。'), KSO),
        CC(CEC, g('C', 'Civil war between the parties.', '两派内战。'), g('C', 'Missions and a contested conversion.', '传教与有争议之皈依。'), KTE,
           g('C', 'Christian and traditionalist kings in turn.', '基督徒与传统派国王交替。'), KSO),
        CC(g('B', 'Loango Bay a major slave port; Vili traders inland.', '卢安果湾为主要奴隶港；维利商人深入内陆。'), ORDY, ORDY, KTE,
           g('C', 'A council of officials; long interregna.', '官员会议；长期空位。'), g('D', 'A slaving society; slaves sold to the Atlantic.', '劫奴社会；奴隶售与大西洋。')),
        CC(g('C', 'The illegal slave trade, then palm oil.', '非法奴隶贸易，后为棕榈油。'), ORDY, ORDY, KTE,
           g('D', 'No crowned king; regents and first-degree kings.', '无加冕之王；摄政与初阶国王。'), KSO)],
  TIO: [CC(g('C', 'Slaves, raffia and copper at the Pool markets.', '马莱博湖市场之奴隶、酒椰与铜。'), g('B', 'Halted Kongo\'s expansion; killed a manikongo.', '阻遏刚果扩张；杀一马尼刚果。'),
           g('C', 'Sacred kingship of Nkwe Mbali; smithing anvils.', '恩奎·姆巴利之神圣王权；锻造铁砧。'), KTE, g('C', 'A king over twelve lords of the crown.', '统辖王冠十二领主之王。'), KSO),
        CC(g('B', 'The Pool linked the Loango and Luanda routes to the river.', '马莱博湖连接卢安果与罗安达商路及河道。'), g('C', 'Lords\' wars and Opontaba\'s campaign.', '领主之战与奥蓬塔巴之征。'),
           ORDY, KTE, g('D', 'The nkobi lords outweighed the king.', '恩科比领主权势压过国王。'), g('C', 'Lords, squires, free villagers and slaves.', '领主、乡绅、自由村民与奴隶。')),
        CC(g('B', 'The ivory trade at the Pool after 1840.', '1840年后马莱博湖之象牙贸易。'), g('C', 'The Bobangi wars; a civil war.', '博班吉战争；内战。'), ORDY, KTE,
           g('D', 'Royal prestige declining; lords autonomous.', '王威衰落；领主自主。'), g('C', 'Lords, squires, free villagers and slaves.', '领主、乡绅、自由村民与奴隶。'))],
  SOY: [CC(g('B', 'Mpinda port and the Dutch trade.', '姆平达港与荷兰贸易。'), g('B', 'Defeated Garcia II four times.', '四败加西亚二世。'),
           g('C', 'A Capuchin mission and an ideology of Soyo\'s separateness.', '嘉布遣会传教及索约独立之意识形态。'), KTE, g('C', 'Counts elected by their nobles.', '由本地贵族推选之伯爵。'), KSO),
        CC(g('B', 'Dutch guns and the coast trade.', '荷兰枪炮与海岸贸易。'), g('A', 'Routed the Portuguese at Kitombo; made kings of Kongo.', '于基通博大败葡萄牙人；拥立刚果国王。'),
           g('C', 'Papal diplomacy and Catholic feasts.', '教廷外交与天主教节庆。'), KTE, g('C', 'Princes chosen within the da Silva kanda.', '自达席尔瓦坎达中选出之亲王。'), KSL),
        CC(g('C', 'The coast trade of the Congo mouth.', '刚果河口之海岸贸易。'), L('the rulers are not named.', '统治者无名可考。'), L('little recorded.', '记载甚少。'), KTE,
           L('a principality outside Kongo\'s elections.', '不预刚果选王之公国。'), KSO)]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        assert grade_ in ('S', 'A', 'B', 'C', 'D'), (sid, dim, grade_)
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(RT[pid_]), (pid_, len(rows_), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows_, RT[pid_]):
        rate(sid, gr, SRC[pid_])

# ------------------------------------------------------------------ 15. nominal years asserted (V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD)
