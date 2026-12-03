"""S338 — S3-G16-B3: Zambia and the upper Zambezi. The Lozi Kingdom (P00842) re-phased and its ruler list checked; the planned adds of S335
(C037 the Kololo Kingdom, C019 the Bemba Kingdom); the tests of C044 (Mpezeni's Ngoni: passes and is added) and C022 (the Lunda, Luvale,
Luchazi and Nkoya states of the upper Zambezi); the Lozi exile groups of the Kololo years; Barotziland–North-Western Rhodesia, North-Eastern
Rhodesia (Kazembe after 1899, carried from G14) and Northern Rhodesia as administrations (W10); Portuguese Lunda read as part of Portuguese
Angola (A0776). Standards v1.63 (R1: F1 applies to the southern African chiefdoms, F3 alone; the S322 R4 a reading of protection treaties).
Every ruler row checked against the English Wikipedia (the articles named in the sources below) and an independent list: WorldStatesmen
"Zambian Traditional States" (read 2026-11-30); the Bemba also against Roberts (1970), "Chronology of the Bemba".
PROPOSED 2026-11-30 (S338). Report notes/sessions/2026-11-30-S338-G16-B3.md. Templates: changes/S337_G16_B2.py, changes/S336_G16_B1.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The start of the Lozi Kingdom: 'a' kept at c. 1650, tier B (the narrative tradition of Mboo, Ngalama's and Ngombala's conquests, which
     Mainga and Flint treat as historical: I4 case note rule 1); kings before Mulambwa not entered | 'b' start c. 1780 at Mulambwa, the first
     king with dates in the lists (rule 2) (-1 phase, -130 years).
  D2 The end of the Lozi Kingdom under the S322 R4 a reading: 'a' 1899 kept, the Barotziland–North-Western Rhodesia Order in Council putting
     the kingdom under Company administration (the Lochner Concession of 1890 was not acted on; Coryndon, the resident of 1897, was not obeyed
     until the Lawley Concession of 1898 and the Order) | 'b' 1897, the resident's arrival (WorldStatesmen: "1897 British protectorate")
     (-2 years).
  D3 The Kololo Kingdom (C037, add): 'a' c. 1838–1864, from the settlement by the Zambezi and the conquest of the Luyana (I3: a defined
     territory), with Sebetwane's trek from the highveld (1823) as the nominal start | 'b' 1823–1864, one state across the migration (the
     S335 note; the Mthwakazi reading) (+15 years, +1 phase).
  D4 The Bemba Kingdom (C019, add): 'a' c. 1770–1898 (F3 counts from the first dependent chiefdom, Mwamba of Ituna given by Mukuka wa Malekano;
     the 17th-century Chitimukuluship is the nominal start; ends when the Company's force occupied the country in November 1898 and installed
     the new Chitimukulu and Mwamba) | 'b' end 1896, Sampa's death and the vacancy (-2 years).
  D5 Mpezeni's Ngoni (C044, test): 'a' passes I1–I4 tested singly (as the Jere and Maseko Ngoni, S329) and is added for c. 1865–1898 | 'b'
     recorded `i4` (one king, recorded only from the 1880s) (-1 polity, -2 phases, -1 row).
  D6 The Lunda, Luvale, Luchazi and Nkoya states of the upper Zambezi (C022, test): 'a' all `i4` (no two successive rulers in a record of
     their time; the Nkoya chiefs Lozi tributaries) | 'b' `defer` to the Stage 3 close.
  D7 The Lozi exile groups at Lukwakwa and Nyengo (1838–1864): 'a' recorded `i4` | 'b' added as a polity (Imasiku, Imbua, Sipopa;
     +1 polity, +1 phase, +3 rows).
Run from the repo root:  python changes/S338_G16_B3.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S338')
DATE = '2026-11-30'
W = 'enwiki'
LOZ, KZB, JER = 'P00842', 'P02339', 'P02363'
GBR = 'P00859'
TAG = ('S3-G16-B3 (S338): ', 'S3-G16-B3（S338）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, FL, XA, CE, YR, UN = 'circa', 'floruit', 'exact', 'century', '', 'unknown'

# ------------------------------------------------------------------ sources (2026-11-30)
S = dict(
    LZW=('enwiki_lozi_g16b3', 'English Wikipedia, "Lozi kingdom", "Litunga" (list of Litunga), "Mulambwa", "Sipopa", "Lewanika", "Barotziland–North-Western '
         'Rhodesia", "Robert Coryndon" (read through the API in the built-in browser, S338)', 'https://en.wikipedia.org/wiki/Lozi_kingdom',
         'Founded probably in the 17th century in Kalabo District by a Lunda-derived dynasty, the first Litunga Mboo Mwanasilundu Muyunda; Ngalama (4th) '
         'conquered Mwanambinyi and Mange, Ngombala (6th) set up the southern seat at Nalolo and campaigned to the Victoria Falls, the Chobe and the Mbunda; '
         'Mwananyanda (to c. 1780), Mulambwa (c. 1780 – c. 1830), the Nkoya and Mbunda chiefs seated in the Kuta; the succession war of Silumelume and '
         'Mubukwanu; the Makololo conquest "around 1840"; the Lukwakwa and Nyengo exiles; the rising of 1864 and Sipopa; Mamili\'s rebellion (1876), '
         'Mwanawina II (1876–1878), Lubosi anointed 1878, deposed 1884, Akufuna, restored 1885 as Lewanika; Coillard (1886), the Ware Concession (1889), the '
         'Lochner Concession (1890, rejected and resented), the first British resident (1897), the Lawley Concession (1898), the Order in Council (1899); '
         'about 390,000 km² of influence in the late 19th century; incorporated in Northern Rhodesia (1911). Litunga list: Mulambwa 1780–1830, Silumelume '
         '1830, Mubukwanu 1830–1838, Imasiku 1838; Sebetwane 1838–1851 … Mbololo 1863–1864; Sipopa 1864–1876, Mowa Mamili regent 1876, Mwanawina II '
         '1876–1878, Lubosi 1878–1884, Akufuna Tatila 1884–1885, Sikufele (in rebellion) 1885, Lubosi (Lewanika) 1885–1916. Coryndon reached Lealui in '
         'October 1897, "a cool reception"; the Order of November 1899; administrator from September 1900.'),
    KLW=('enwiki_kololo_g16b3', 'English Wikipedia, "Kololo people", "Sebetwane", "Sekeletu" (built-in browser, S338)', 'https://en.wikipedia.org/wiki/Kololo_people',
         'The Patsa Fokeng under Sebetwane left the Free State in 1823, raided through southern Botswana, were routed at Dithubaruba (1826), beat the '
         'Batawana (1835), settled near the Victoria Falls (1838), crossed the Zambezi and conquered the Luyana ("by 1845" in one article); repelled the '
         'Ndebele; Sebetwane died on 7 July 1851 after meeting Livingstone at Linyanti; Mamochisane abdicated for Sekeletu (Livingstone met him in 1853, '
         'aged about 18); Sekeletu\'s leprosy and purges, the LMS mission of 1860; his death (1863), the succession war of Mamili and Mbololo, the Lozi '
         'rising of 1864.'),
    BMW=('enwiki_bemba_g16b3', 'English Wikipedia, "Bemba people", "Chitimukulu" (the Chitimukulu list from Tanguy), "Joseph Dupont (bishop)" (built-in browser, S338)',
         'https://en.wikipedia.org/wiki/Bemba_people',
         'The Bena Ng\'andu royal clan from the Luba lands; the 22nd Chitimukulu Mukuka wa Malekano pushed out the Lungu at the end of the 18th century '
         'and gave Ituna to his brother Chitundu (Mwamba I), a tributary chiefdom; Chilyamafwa made his son Makasa I; Chileshe Chepela (1810–1860 in one '
         'section) and Mutale Chitapankwa (1866–1887) brought nearby peoples under their rule; over fifteen chieftainships under the Chitimukulu\'s kin; '
         'the list: … Mukuka wa Malekano XXII, Chilya Mafwa XXIII, Chincinta Susula XXIV (removed), Chileshe Chepela XXV, Bwembya XXVI, Chitapankwa '
         'XXVII (?–1883), Sampa Kapalakasha XXVIII (1883–1896), Makumba (1896–1911); Sampa died in 1896 and the title stayed vacant; Mwamba III sent for '
         'Dupont (1898); on 3 November 1898 the Company sent McKinnon and Young with a force, which "paved the way for a new Chitimukulu and Chief Mwamba '
         'to be installed" and a boma at Kasama.'),
    MPW=('enwiki_mpezeni_g16b3', 'English Wikipedia, "Mpezeni I" and "Ngoni people" (built-in browser, S338)', 'https://en.wikipedia.org/wiki/Ngoni_people',
         'Mpezeni (c. 1827–1900), son of Zwangendaba, warrior-king of one of the largest Ngoni groups, based in the Chipata District; courted by the '
         'Portuguese; the Company\'s agents Sharpe (1889) and Maloney (1895) failed to obtain a treaty; in 1897 he rose with over 4,000 warriors and was '
         'defeated; his successors take the title Inkosi ya Makhosi Mpezeni.'),
    RHW=('enwiki_rhodesias_g16b3', 'English Wikipedia, "North-Eastern Rhodesia", "Northern Rhodesia" (built-in browser, S338)', 'https://en.wikipedia.org/wiki/North-Eastern_Rhodesia',
         'North-Eastern Rhodesia: treaties from 1890, effective Company administration by the end of 1899, the Order in Council of January 1900, capital '
         'Fort Jameson; amalgamated with Barotziland–North-Western Rhodesia into Northern Rhodesia (17 August 1911), Company rule to 1924, then a Crown '
         'protectorate until independence as Zambia (24 October 1964).'),
    UZW=('enwiki_upper_zambezi_g16b3', 'English Wikipedia, "Lunda people", "Luvale people", "Nkoya people", "Mutondo" (built-in browser, S338)', 'https://en.wikipedia.org/wiki/Luvale_people',
         'The Kanongesha and Ishindi Lunda of north-western Zambia; the Luvale "do not recognize a paramount leader" but local chiefs, the Kakenge '
         'chieftainship founded around 1747; Luvale slave raids and the Wars of Ulamba, Ishinde\'s appeal to Lewanika; the Nkoya kingdom of Mutondo in '
         'Kaoma District.'),
    WSZ=('worldstatesmen_zambia_native', 'WorldStatesmen, "Zambian Traditional States" (Zambia_native.html), read 2026-11-30 (S338)', 'https://www.worldstatesmen.org/Zambia_native.html',
         'Bemba (founded before 1700): undated Chitimukulus XVI–XXII, Cilyamafwa to 1820, Cincinta Susula 1820–1827, Cileshye Cepela 1827–1860, Bwembya I '
         '1860–1866, Mutale Mutuka Citapankwa 1866–1883, Mulenda Sampa Kapalakashya 1883–May 1896, regency 1896–1898, Makumba 1898–1911. Bulozi (founded '
         'c. 1550): suppressed by the Makololo 1838, restored 1864, "1897 British protectorate"; undated Litunga Mboo … Mwanawina I, Mwananyanda to 1812, '
         'Mulambwa 1812–1830 … Sebetwane 1838–7 July 1851, Mma Motshisane 1851, Sekeletu 1851–June 1863, Mambili June 1863, Liswaniso 1863 (in rebellion), '
         'Mbololo 1863–1864, Sipopa June 1864–August 1876, Mowa Mamili regent August–October 1876, Mwanawina II October 1876–May 1878, Lubosi August '
         '1878–August 1884, Tatila Akufuna September 1884–July 1885, Sikufele 1885 (in rebellion), Lubosi (Lewanika) 4 November 1885–1916; British Resident '
         'Coryndon from 27 September 1897. Jere-Ngoni: Mpezeni I 1848–21 September 1900. Kahare, Luchazi, Momba, Mukamba: undated lists before the 1880s; '
         'Mutondo: an undated list to 1817, then Mate Shinkisha 1817–1860, Kashina II 1860–1867, Kashunkani 1867–1895.'),
    RBT=('roberts_bemba_chronology', 'A. D. Roberts, "Chronology of the Bemba (N.E. Zambia)", Journal of African History 11, 2 (1970), 221–240 (PDF read through '
         'the web fetch tool, 2026-11-30); with Roberts, A History of the Bemba (1973), as cited', 'https://www.jstor.org/stable/180318',
         'No continuous genealogy of Chitimukulus before the end of the 18th century; the Chitimukuluship probably created in the 17th century; Mubanga '
         '(Mwamba) ruling in Ituna before 1799; Chileshye Chepela succeeded in 1826 or 1827 and died about 1860; Bwembya removed soon after (1866 '
         'undocumented); Chitapankwa Chitimukulu 1867–1883; Sampa from 1883, his death reported on 20 May 1896; Makumba died 1911; Gamitto (1831) records '
         'Bemba chiefs conquering the Bisa from 1826; first firm dates from Livingstone (1867, 1872) and Giraud (1883); the first written list by Young (1898).'),
    BRZ=('britannica_zambia_g16b3', 'Encyclopaedia Britannica, "Lozi", "Sebetwane" and "Mpezeni" (read through the web fetch tool, 2026-11-30)', 'https://www.britannica.com/biography/Sebetwane',
         'Lozi: the Aluyi conquered by the Kololo in 1838, the Kololo defeated in 1864. Sebetwane: king c. 1820–1851; his Patsa attacked the Ngwaketse '
         '(1824); movements from the mid-1820s to the late 1830s not precisely known; c. 1838–1839 the Kololo settled south of the Zambezi, then north of it, '
         'absorbing the Lozi; he died in 1851. Mpezeni (c. 1830 – 21 September 1900): after Zwangendaba\'s death (c. 1848) led a group into the Luangwa '
         'valley and founded a state there in the 1860s; friendly with Portuguese traders; the Wiese concession; the attack on Wiese and the North '
         'Charterland prospectors (1897), the British-led war and his surrender in February 1898.'),
    NGX=('ngoni_mpezeni_independent', 'Independent extracts on Mpezeni\'s Ngoni: Lukhero (1992) as cited (Mbelwa and Mpezeni settled "in about 1865"); the chapter '
         '"Mfecane mutation in Central Africa: a comparison of the Makololo and the Ngoni in Zambia, 1830s–1898" (Cambridge, 1995: settled in the Chipata '
         'district "in about 1870"); Rau, Mpezeni\'s Ngoni of Eastern Zambia, 1870–1920 (1974), as catalogued; the execution of Nsingu (February 1898) '
         '(search extracts, 2026-11-30)', 'https://cambridge.org/core/product/identifier/CBO9781868146352A024/type/BOOK_PART',
         'The Ngoni of Chipata settled there about 1870 (1865 in Lukhero), usurping Chewa sovereignty; Nsingu led the regiments against Fort Jameson in '
         'January 1898 and was executed after the capital was taken.'))
for k, (sid, cit, url, note) in S.items():
    if cit:
        d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))

# ------------------------------------------------------------------ vocabulary terms (5 Wikidata requests); place.kasanje coordinates by hand
d.add_term('titles', source=KLW, id='title.morena', en='Morena', zh='莫雷纳', note_en='The Sotho title of the Kololo king ("lord"); kept untranslated (A.4)',
           note_zh='科洛洛国王之索托语称号（“主”）；保留原称（A.4）', gender='m')
d.add_term('titles', source=BMW, id='title.chitimukulu', en='Chitimukulu', zh='奇蒂穆库卢', note_en='The paramount king of the Bemba, after the first Chiti ("Chiti the Great"); kept untranslated (A.4)',
           note_zh='本巴最高君主之称，源自首位奇蒂（“伟大的奇蒂”）；保留原称（A.4）', gender='m')
d.add_term('ethnic_groups', source=KLW, id='eth.kololo', en='Kololo', zh='科洛洛', parent='eth.sotho', note_en='The Patsa Fokeng of Sebetwane and those they incorporated on the trek north',
           note_zh='塞贝特瓦内之帕察福肯人及北迁途中所吸纳之众', level='people')
d.request_wikidata('ethnic_groups', 'eth.kololo', 'Kololo people')
d.add_term('ethnic_groups', source=BMW, id='eth.bemba', en='Bemba', zh='本巴', parent='eth.bantu', note_en='The people of the Chitimukulu and the Bena Ng\'andu royal clan in north-eastern Zambia',
           note_zh='赞比亚东北奇蒂穆库卢与贝纳恩甘杜王族氏族之民', level='people')
d.request_wikidata('ethnic_groups', 'eth.bemba', 'Bemba people')
d.add_term('places', source=KLW, id='place.linyanti', en='Linyanti', zh='利尼扬蒂', note_en='Sebetwane\'s and Sekeletu\'s town by the Linyanti swamps (no article; point of the constituency requested)',
           note_zh='塞贝特瓦内与塞凯莱图位于利尼扬蒂沼泽旁之城（无条目；请求所在选区之坐标）', modern_en='Linyanti Constituency', modern_zh='利尼扬蒂选区', country='NAM')
d.request_wikidata('places', 'place.linyanti', '~Linyanti Constituency')
d.add_term('places', source=LZW, id='place.sesheke', en='Sesheke', zh='塞谢凯', note_en='The southern Lozi centre on the Zambezi; Sipopa\'s capital from 1874',
           note_zh='赞比西河畔之洛齐南部中心；1874年起为西波帕之都', modern_en='Sesheke', modern_zh='塞谢凯', country='ZMB')
d.request_wikidata('places', 'place.sesheke', 'Sesheke')
d.add_term('places', source=MPW, id='place.feni', en='Feni (Mpezeni\'s capital)', zh='费尼（姆佩泽尼之都）', note_en='Mpezeni\'s royal kraal in the hills near the later Fort Jameson (no article; point of Chipata requested)',
           note_zh='姆佩泽尼之王家营地，位于后来之詹姆森堡附近山中（无条目；请求奇帕塔之坐标）', modern_en='Chipata', modern_zh='奇帕塔', country='ZMB')
d.request_wikidata('places', 'place.feni', '~Chipata')
d.set_term('places', 'place.kasanje', source=X2(W, 'enwiki_kasanje_g16b2'), lat='-9.3', lon='17.3',
           reason='fetch_wikidata.py found no coordinates for the Baixa de Cassanje item (Q4848752); the approximate centre of the Baixa entered by hand')


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n + 1 > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


SRC = {LOZ: X2(W, LZW, WSZ, BRZ, KLW)}

# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
OLD = [LOZ]
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. spans and re-phasing (§1a)
def SP(pid_, no, s, e, sp, ep, cert, nen, nzh, tag=True):
    d.set_span(pid_, no, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=SRC[pid_],
               note_en=(TAG[0] if tag else '') + nen, note_zh=(TAG[1] if tag else '') + nzh, drop_phases=True)
PH = {}

# --- Lozi (D1 a, D2 a)
d.set_polity(LOZ, source=SRC[LOZ], enwiki='Lozi kingdom', wikidata='Q808750')
SP(LOZ, 1, 1650, 1838, CA, CA, DP,
   'The Luyana (Lozi) kingdom of the Bulozi floodplain of the upper Zambezi, ruled by the Litunga with the Kuta (national council), the Ngambela '
   'and the makolo, and from Ngombala\'s reign a subordinate southern seat at Nalolo (the Lwambi). Traditional (nominal) start: c. 1650 (Mboo '
   'Mwanasilundu Muyunda, the first Litunga of tradition, dated to the 17th century; the stored start). D1 a: the start is kept under the I4 case '
   'note (rule 1), because the tradition is a narrative of events, the conquest of the Mishulundu and Imilangu by Mboo, of Mwanambinyi and Mange '
   'by Ngalama and Ngombala\'s campaigns to the Victoria Falls, the Chobe and the Mbunda, which Mainga and Flint read as history; the kings before '
   'Mulambwa are undated and not entered. Mulambwa (c. 1780 – c. 1830) seated the Nkoya king and the Mbunda chiefs who had fled Angola in the Kuta '
   'and beat the Luvale with Mbunda help (the Mbunda chiefs in Barotseland belong to this kingdom). His sons Silumelume and Mubukwanu fought over '
   'the succession; Silumelume was shot at the Kuta, and before Mubukwanu could be installed the Kololo of Sebetwane defeated the Luyana at Kataba, '
   'Nea and Liondo (c. 1838; Britannica and WorldStatesmen 1838, enwiki "around 1840"). Evidence tier B (I4 v1.24): no contemporary written record '
   'of a Litunga before the Kololo conquest in the sources read; the first written accounts of the kingdom are Livingstone\'s of the 1850s, of the '
   'Luyana under the Kololo, long after the midpoint.',
   '上赞比西布洛齐泛滥平原之卢亚纳（洛齐）王国，由利通加偕库塔（国民议会）、恩甘贝拉与马科洛统治，自恩贡巴拉时起于纳洛洛设从属之南都（卢瓦姆比）。传统（名义）起始：约1650年（传说中首位利通加姆博·'
   '姆瓦纳西伦杜·穆云达，定于17世纪；即所存起始）。D1 a：依I4案例说明（第1条）保留此起始，因该传说为事件之叙述——姆博征服米舒伦杜与伊米兰古，恩加拉马平定姆瓦南宾伊与曼格，恩贡巴拉远征维多利亚'
   '瀑布、乔贝河与姆本达人——梅恩加与弗林特视之为史实；穆兰布瓦之前诸王无年代，不录。穆兰布瓦（约1780—约1830年）令恩科亚王与自安哥拉逃来之姆本达酋长列席库塔，并借姆本达人之助击败卢瓦莱人（巴罗策'
   '兰之姆本达酋长属本王国）。其子西卢梅卢梅与穆布夸努争位；西卢梅卢梅于库塔中箭身亡，穆布夸努未及即位，塞贝特瓦内之科洛洛人即于卡塔巴、内亚与利翁多击败卢亚纳人（约1838年；不列颠百科与'
   'WorldStatesmen作1838年，英文维基作“约1840年”）。证据等级B（I4 v1.24）：所读资料中科洛洛征服前无利通加之同时代文字记载；王国最早之文字记述为19世纪50年代利文斯通关于科洛洛治下卢亚纳人之记载，'
   '远在中点之后。')
SP(LOZ, 2, 1864, 1899, YR, YR, PB,
   'After a gap (1838–1864: conquest and rule by the Kololo Kingdom, P02378), the Lozi rose under Njekwa against Mbololo, massacred the Kololo and '
   'invited Sipopa Lutangu, son of Mubukwanu and grandson of Mulambwa, from the exile group at Lukwakwa to the kingship ("the Restoration"; same '
   'house and title after 26 years, §3.3). Sipopa was shot fleeing Mamili\'s rebellion (1876); Mwanawina II was driven out (1878) and Lubosi, '
   'anointed in 1878 at Lealui, was deposed by Mataa\'s rising (1884) and restored after the battle of 1885 as Lewanika, who revived the pre-Kololo '
   'institutions, conquered Lukwakwa (1889) and sought British protection through Coillard. The Lochner Concession (1890) gave the British South '
   'Africa Company mining rights in return for protection while "respecting Lozi sovereignty"; Lewanika repudiated it, and no resident came until '
   'Robert Coryndon reached Lealui in October 1897 to a cool reception. D2 a: ends in 1899 under the S322 R4 a reading, with the Barotziland–North-'
   'Western Rhodesia Order in Council (November 1899), which put the kingdom under the Company\'s administrator after the Lawley Concession (1898) '
   'had given the Company administrative rights over the Plain; Lewanika lost his powers outside Bulozi proper (D2 b: 1897, the resident\'s '
   'arrival). Nominal end: 1911 (the Litunga\'s government kept a distinct status within Barotziland until the merger into Northern Rhodesia, after '
   'which the kingdom was in effect a province; the Litunga reigns on).',
   '经中断（1838—1864年：为科洛洛王国P02378所征服统治）后，洛齐人在恩杰夸率领下起义反抗姆博洛洛，屠戮科洛洛人，自卢夸夸流亡群体中迎立穆布夸努之子、穆兰布瓦之孙西波帕·卢坦古为王（“复辟”；26年后'
   '同王室同王号，§3.3）。西波帕于马米利之乱中出逃被射杀（1876年）；姆瓦纳维纳二世被逐（1878年），1878年于莱阿卢伊受膏之卢博西为马塔阿之乱所废（1884年），1885年之战后复位，号勒瓦尼卡，复兴科洛洛'
   '前之制度，征服卢夸夸（1889年），并经夸亚尔寻求英国保护。洛赫纳特许（1890年）以保护换取英国南非公司之采矿权，并“尊重洛齐主权”；勒瓦尼卡拒认之，直至1897年10月罗伯特·科林登抵莱阿卢伊（受冷遇）'
   '方有驻扎官。D2 a：依S322 R4 a解读止于1899年，即巴罗策兰—西北罗得西亚枢密院令（1899年11月）将王国置于公司行政长官之下，此前劳利特许（1898年）已予公司对泛滥平原之行政权；勒瓦尼卡失去布洛齐本土'
   '以外之权力（D2 b：1897年，驻扎官抵达）。名义终止：1911年（利通加政府在巴罗策兰保有独特地位，至并入北罗得西亚，此后王国实同一省；利通加延续至今）。', tag=False)
PH[LOZ] = d.rephase(LOZ, [
    P(1650, 1780, 'Litungas of tradition', '传说中之利通加',
      'From Mboo\'s paramountcy in Kalabo District (17th century): the conquests of Ngalama and Ngombala, the southern seat at Nalolo, the tribute of '
      'the forest peoples and the strife under Mwananyanda, until Mulambwa\'s accession (c. 1780).',
      '自姆博于卡拉博区称雄（17世纪）起：恩加拉马与恩贡巴拉之征服，纳洛洛之南都，森林诸族之贡赋与姆瓦纳尼扬达时之内争，至穆兰布瓦即位（约1780年）止。'),
    P(1780, 1830, 'Mulambwa', '穆兰布瓦',
      'From Mulambwa\'s accession (c. 1780): his laws, the revolts, the Nkoya alliance, the war with the Luvale and the Mbunda refugees seated in the '
      'Kuta, until his death (c. 1830).', '自穆兰布瓦即位（约1780年）起：其法度，诸叛乱，恩科亚同盟，对卢瓦莱之战与列席库塔之姆本达难民，至其卒（约1830年）止。'),
    P(1830, 1838, 'Succession war', '继承之战',
      'From Mulambwa\'s death (c. 1830): Silumelume\'s killing at the Kuta, Mubukwanu\'s war with the Namuso faction, until the Kololo conquest (c. 1838).',
      '自穆兰布瓦卒（约1830年）起：西卢梅卢梅于库塔被杀，穆布夸努与纳穆索派之战，至科洛洛征服（约1838年）止。',
      short=('the succession war between Mulambwa\'s death and the Kololo conquest', '穆兰布瓦卒后至科洛洛征服间之继承战争')),
    P(1864, 1876, 'Sipopa and the Restoration', '西波帕与复辟',
      'From the rising against the Kololo (1864): Sipopa\'s pacification of the Plain, Njekwa\'s death, the plot of 1869, the move to Sesheke (1874), '
      'until Mamili\'s rebellion (1876).', '自反科洛洛起义（1864年）起：西波帕平定泛滥平原，恩杰夸之死，1869年之谋，迁都塞谢凯（1874年），至马米利之乱（1876年）止。'),
    P(1876, 1885, 'Mwanawina II and Lubosi\'s first reign', '姆瓦纳维纳二世与卢博西首次在位',
      'From Mamili\'s rebellion (1876): Mwanawina II, Lubosi at Lealui (1878), Arnot\'s stay, Mataa\'s rising (1884) and Akufuna, until the loyalists\' '
      'victory (1885).', '自马米利之乱（1876年）起：姆瓦纳维纳二世，卢博西于莱阿卢伊（1878年），阿诺特之驻留，马塔阿之乱（1884年）与阿库富纳，至拥护者获胜（1885年）止。',
      short=('the unstable reigns between Sipopa\'s fall and Lewanika\'s restoration', '西波帕倒台至勒瓦尼卡复位间之动荡在位')),
    P(1885, 1899, 'Lewanika and the concessions', '勒瓦尼卡与诸特许',
      'From Lewanika\'s restoration (1885): the purge, the conquest of Lukwakwa (1889), Coillard\'s mission, the Ware and Lochner Concessions, the '
      'resident (1897) and the Lawley Concession, until the Order in Council (1899).',
      '自勒瓦尼卡复位（1885年）起：清洗，征服卢夸夸（1889年），夸亚尔之传教团，韦尔与洛赫纳特许，驻扎官（1897年）与劳利特许，至枢密院令（1899年）止。')],
    source=SRC[LOZ], reason='S338: re-cut under §1a; start c. 1650 kept (D1 a), span 1 ends at the Kololo conquest c. 1838, end 1899 kept (D2 a)')

# ------------------------------------------------------------------ 2b. new polities: Kololo (C037, D3 a), Bemba (C019, D4 a), Mpezeni's Ngoni (C044, D5 a)
KLSRC = X2(W, KLW, LZW, WSZ, BRZ)
KLL = d.add_polity(fields=dict(region_id='reg.south_africa', evidence_tier='A', name_en='Kololo Kingdom', name_zh='科洛洛王国',
                               founder_en='Sebetwane', founder_zh='塞贝特瓦内', present_day_codes='NAM;ZMB;BWA'),
    spans=[dict(start=1838, end=1864, start_precision=CA, end_precision=YR, certainty=PB, source=KLSRC, note_en=TAG[0] +
        'The kingdom of the Kololo (Makololo) on the upper Zambezi, planned as an add in S335 (C037, carried from G14 C014). Sebetwane led the Patsa '
        'Fokeng north from the highveld near Senekal (1823), raided the Tswana, was routed at Dithubaruba (1826), beat the Batawana (1835), settled by '
        'the Victoria Falls (1838) and, crossing the Zambezi, defeated the Luyana at Kataba, Nea and Liondo and conquered the Bulozi floodplain. D3 a: '
        'the start is set at c. 1838, the settlement and conquest that gave the Kololo a defined territory (I3; as the Jere Ngoni from 1835 and Gaza '
        'from 1825, S329); before that they were a migrating army whose movements are "not precisely known" (Britannica). Nominal start: 1823 '
        '(Sebetwane\'s trek from the highveld; the S335 note counted the state from it, D3 b). Sebetwane ruled from Linyanti over the Luyana lands and '
        'beyond, repelled Nxaba\'s Ndebele and two attacks of Mzilikazi, and traded slaves and ivory to the Mambari for guns; Sikololo became the '
        'language of the Plain. He died on 7 July 1851, weeks after receiving Livingstone; his daughter Mamochisane abdicated for Sekeletu, whose '
        'leprosy and purges lost him the Valley, while the Lozi exiles at Lukwakwa and Nyengo held out. After his death (1863) Mbololo won the '
        'succession war against Mamili. Ends in 1864, when the Lozi rose under Njekwa, killed the Kololo leaders and restored the Lozi kingship '
        '(P00842). Nominal end: none (the Kololo chiefs of the Shire, Livingstone\'s porters, are a separate story, X1459). Evidence tier A (I4 v1.24): '
        'first contemporary record 1849 (Livingstone and Oswell heard of Sebetwane at Lake Ngami; Livingstone\'s visit of 1851 and his journals of '
        '1853–1855 under Sekeletu), before the midpoint.',
        note_zh=TAG[1] + '上赞比西科洛洛（马科洛洛）人之王国，S335计划增补（C037，自G14 C014移交）。塞贝特瓦内率帕察福肯人自塞内卡尔附近之高原北迁（1823年），袭掠茨瓦纳诸部，于迪图巴鲁巴大败'
        '（1826年），击败巴塔瓦纳人（1835年），定居维多利亚瀑布附近（1838年），渡赞比西河后于卡塔巴、内亚与利翁多击败卢亚纳人，征服布洛齐泛滥平原。D3 a：起始定于约1838年，即使科洛洛人获得确定领土之'
        '定居与征服（I3；同1835年起之杰雷恩戈尼与1825年起之加扎，S329）；此前为迁徙之军，其行踪“不能确知”（不列颠百科）。名义起始：1823年（塞贝特瓦内自高原起程；S335之说明由此起算，D3 b）。塞贝特'
        '瓦内自利尼扬蒂统治卢亚纳故地及以外之地，击退恩夏巴之恩德贝莱人与姆济利卡兹两次进攻，以奴隶与象牙向马姆巴里人换取枪械；西科洛洛语成为泛滥平原之通用语。其于接见利文斯通数周后卒于1851年7月7日；'
        '其女马莫奇萨内让位于塞凯莱图，后者因麻风与清洗失去河谷，卢夸夸与恩延戈之洛齐流亡者坚守不降。其卒（1863年）后姆博洛洛于继承战争中胜马米利。止于1864年：洛齐人在恩杰夸率领下起义，杀科洛洛首领，'
        '复立洛齐王统（P00842）。名义终止：无（利文斯通之挑夫——希雷河之科洛洛酋长另为一事，X1459）。证据等级A（I4 v1.24）：最早同时代记载为1849年（利文斯通与奥斯韦尔于恩加米湖闻塞贝特瓦内之名；'
        '利文斯通1851年之访与其1853—1855年塞凯莱图治下之日志），在中点之前。')],
    phases=[P(1838, 1851, 'Sebetwane in Bulozi', '塞贝特瓦内统治布洛齐',
              'From the conquest of the Luyana (c. 1838): the pacification of the Valley, the defeat of Nxaba\'s Ndebele, the Mambari gun trade and the '
              'capital at Linyanti, until Sebetwane\'s death (1851).', '自征服卢亚纳人（约1838年）起：平定河谷，击败恩夏巴之恩德贝莱人，马姆巴里枪械贸易与利尼扬蒂之都，至塞贝特瓦内卒（1851年）止。'),
            P(1851, 1864, 'Sekeletu and the succession war', '塞凯莱图与继承之战',
              'From Mamochisane\'s abdication (1851): Livingstone\'s journeys with Sekeletu\'s porters, Mpepe\'s revolt (1853), the leper king\'s purges, the '
              'LMS mission (1860), the war of Mamili and Mbololo (1863), until the Lozi rising (1864).',
              '自马莫奇萨内让位（1851年）起：利文斯通借塞凯莱图之挑夫远行，姆佩佩之叛（1853年），麻风国王之清洗，伦敦传道会传教团（1860年），马米利与姆博洛洛之战（1863年），至洛齐起义（1864年）止。')],
    ratings={}, source=KLSRC, reason_en='S335 C037 planned add: the Kololo Kingdom, c. 1838–1864')

BMSRC = X2(W, BMW, WSZ, RBT)
BMB = d.add_polity(fields=dict(region_id='reg.south_africa', evidence_tier='B', name_en='Bemba Kingdom', name_zh='本巴王国',
                               founder_en='', founder_zh='', present_day_codes='ZMB'),
    spans=[dict(start=1770, end=1898, start_precision=CA, end_precision=YR, certainty=DP, source=BMSRC, note_en=TAG[0] +
        'The kingdom of the Chitimukulu of the Bena Ng\'andu (crocodile) clan on the plateau of north-eastern Zambia around Kasama, planned as an add '
        'in S335 (C019) under R1 a: from the late 18th century the Chitimukulu held the chiefdoms of his brothers, sons and nephews (Mwamba of Ituna, '
        'Makasa, Nkula, Chikwanda and others) and the conquered Lungu, Bisa and Mambwe as dependants, more than fifteen chieftainships by the 1890s (F3). '
        'D4 a: the start is set at c. 1770, when Mukuka wa Malekano, the 22nd Chitimukulu of the list, drove out the Lungu and gave Ituna to his brother '
        'Chitundu as Mwamba I, the first dependent chiefdom (Mubanga, Mwamba II, ruled Ituna before 1799; Roberts). Nominal start: c. 1650 (the '
        'Chitimukuluship was probably created in the 17th century, Roberts; the tradition of Chiti and Nkole, sons of the Luba king Mukulumpe, and the '
        'kings before Mukuka are undated and not entered). Chileshye Chepela (from 1826/1827) conquered the Bisa lands and held off the Ngoni; '
        'Chitapankwa (1867–1883) defeated them and traded ivory and slaves to the Swahili; Sampa (1883–1896) opposed the missions, and after his death '
        'the title stayed vacant. Ends in 1898 (D4 a, the S322 R4 a reading): after Mwamba III\'s death the British South Africa Company sent McKinnon '
        'and Young with a force (3 November 1898), which occupied the country, installed the new Chitimukulu and Mwamba and set up the boma at Kasama '
        '(D4 b: 1896, Sampa\'s death). Nominal end: none (the Chitimukulu reigns on; Makumba, installed in 1898, to 1911). Evidence tier B (I4 v1.24): '
        'the first contemporary record read is Gamitto\'s (1831) of Bemba chiefs conquering the Bisa, within 25 years of the midpoint 1834, and the '
        'Chitimukulus before it are known from the lists collected from 1898 (borderline, decided as tradition); the first Chitimukulu met by a writer '
        'is Chitapankwa (Livingstone, 1867).',
        note_zh=TAG[1] + '赞比亚东北卡萨马周围高原上贝纳恩甘杜（鳄鱼）氏族之奇蒂穆库卢王国，S335依R1 a计划增补（C019）：18世纪末起，奇蒂穆库卢以其兄弟、子侄之酋邦（伊图纳之姆万巴、马卡萨、'
        '恩库拉、奇夸恩达等）与被征服之伦古、比萨及姆安布韦人为附庸，至19世纪90年代逾十五个酋长领（F3）。D4 a：起始定于约1770年，即名单第22位奇蒂穆库卢穆库卡·瓦·马莱卡诺逐伦古人并以伊图纳授其'
        '弟奇通杜为姆万巴一世，此为首个附庸酋邦（姆万巴二世穆班加于1799年前已治伊图纳；罗伯茨）。名义起始：约1650年（奇蒂穆库卢之位或创于17世纪，罗伯茨；卢巴王穆库伦佩之子奇蒂与恩科莱之传说及穆库卡'
        '之前诸王无年代，不录）。奇莱舍·切佩拉（1826/1827年起）征服比萨之地并抵御恩戈尼人；奇塔潘夸（1867—1883年）败之，并与斯瓦希里人进行象牙与奴隶贸易；桑帕（1883—1896年）抗拒传教团，其卒后王位'
        '空悬。止于1898年（D4 a，S322 R4 a解读）：姆万巴三世卒后，英国南非公司遣麦金农与扬率军前来（1898年11月3日），占领其地，扶立新奇蒂穆库卢与姆万巴，并于卡萨马设行政站（D4 b：1896年，桑帕卒）。'
        '名义终止：无（奇蒂穆库卢延续至今；1898年即位之马昆巴在位至1911年）。证据等级B（I4 v1.24）：所读最早同时代记载为加米托（1831年）关于本巴酋长征服比萨人之记述，距中点1834年不足25年，此前诸'
        '奇蒂穆库卢据1898年起所辑名单而知（临界，判为传说）；首位为作者所见之奇蒂穆库卢为奇塔潘夸（利文斯通，1867年）。')],
    phases=[P(1770, 1827, 'Mukuka wa Malekano and Chilyamafwa', '穆库卡·瓦·马莱卡诺与奇利亚马夫瓦',
              'From the first dependent chiefdom (c. 1770): the Lungu driven west, Mwamba of Ituna, Makasa of Mpanda and the Mambwe pushed north, '
              'Chincinta\'s short reign, until his removal and Chileshye Chepela\'s accession (1827).',
              '自首个附庸酋邦（约1770年）起：伦古人西逐，伊图纳之姆万巴，姆潘达之马卡萨与姆安布韦人北迁，钦钦塔之短暂在位，至其被废与奇莱舍·切佩拉即位（1827年）止。'),
            P(1827, 1867, 'Chileshye Chepela and Bwembya', '奇莱舍·切佩拉与布韦姆比亚',
              'From Chileshye Chepela\'s accession (1827): the conquest of the Bisa lands (from 1826), Gamitto\'s report (1831), the first Ngoni wars, his death '
              '(c. 1860) and Bwembya\'s short reign, until Chitapankwa replaced him (1867).',
              '自奇莱舍·切佩拉即位（1827年）起：征服比萨之地（1826年起），加米托之报告（1831年），首轮恩戈尼战争，其卒（约1860年）与布韦姆比亚之短暂在位，至奇塔潘夸取而代之（1867年）止。'),
            P(1867, 1883, 'Chitapankwa', '奇塔潘夸',
              'From Chitapankwa\'s accession (1867): the defeat of the Ngoni, Livingstone\'s visits (1867, 1872), the Swahili ivory and slave trade and the '
              'guns it brought, until his death (1883).', '自奇塔潘夸即位（1867年）起：击败恩戈尼人，利文斯通来访（1867年、1872年），斯瓦希里象牙与奴隶贸易及其带来之枪械，至其卒（1883年）止。'),
            P(1883, 1898, 'Sampa and the vacancy', '桑帕与空位',
              'From Sampa Kapalakasha\'s accession (1883): Giraud\'s visit, the raids for the slave trade, the White Fathers at Makasa\'s (1895), Sampa\'s '
              'death (1896) and the vacancy, until the Company\'s occupation (1898).',
              '自桑帕·卡帕拉卡沙即位（1883年）起：吉罗来访，为奴隶贸易之袭掠，白衣神父会至马卡萨处（1895年），桑帕卒（1896年）与空位，至公司占领（1898年）止。')],
    ratings={}, source=BMSRC, reason_en='S335 C019 planned add: the Bemba Kingdom, c. 1770–1898')

MPSRC = X2(W, MPW, WSZ, BRZ, NGX)
MPZ = d.add_polity(fields=dict(region_id='reg.south_africa', evidence_tier='B', name_en='Mpezeni\'s Ngoni Kingdom', name_zh='姆佩泽尼之恩戈尼王国',
                               founder_en='Mpezeni', founder_zh='姆佩泽尼', present_day_codes='ZMB;MWI'),
    spans=[dict(start=1865, end=1898, start_precision=CA, end_precision=YR, certainty=PB, source=MPSRC, note_en=TAG[0] +
        'The kingdom of Mpezeni, son of Zwangendaba, in the highlands of the Luangwa–Lake Malawi watershed around the later Fort Jameson (Chipata), '
        'handed over by G15 (S322) and tested in G16 B3 (S335 C044): after Zwangendaba\'s death (c. 1848) the Jere Ngoni split, and Mpezeni led his '
        'following into the Bemba country, where the Bemba drove them back, and then south. It passes I1–I4 tested singly, as the Jere and Maseko '
        'kingdoms did (S329; the Ngoni states are outside the chiefdom systems of R1): from about 1865 (Lukhero; "about 1870" in other accounts) the '
        'inkosi ruled a defined territory, conquered and incorporated the Chewa and Nsenga into his regiments and raided far beyond. D5 a: start c. 1865. '
        'Nominal start: c. 1848 (Mpezeni\'s following left the Jere kingdom after the succession war; WorldStatesmen counts his reign from 1848). He '
        'traded with the Portuguese, refused the treaties of the Company\'s agents Sharpe (1889) and Maloney (1895), and granted the Wiese concession to '
        'keep the Company out; no protection treaty was acted on. Ends in 1898, when the Company\'s forces, answering the attack on Wiese and the North '
        'Charterland prospectors, defeated Nsingu\'s regiments, took the capital and executed Nsingu (February 1898), and Mpezeni surrendered. Nominal '
        'end: none (Mpezeni lived under the Company until 1900; the Inkosi ya Makhosi Mpezeni reigns on). Evidence tier B (I4 v1.24): the first '
        'contemporary record read naming the king is Sharpe\'s mission (1889), within 25 years of the midpoint 1881, and the reign before it is told '
        'from Ngoni tradition (borderline, decided as tradition, as the Maseko Ngoni).',
        note_zh=TAG[1] + '赞比西河支流卢安瓜河与马拉维湖分水岭高地上、后来詹姆森堡（奇帕塔）周围之兹万根达巴之子姆佩泽尼之王国，由G15（S322）移交，于G16 B3检验（S335 C044）：兹万根达巴卒（约'
        '1848年）后杰雷恩戈尼分裂，姆佩泽尼率众入本巴之地，为本巴人所逐，继而南下。依I1—I4单独检验通过，同杰雷与马塞科王国（S329；恩戈尼诸国不属R1之酋邦体系）：约自1865年起（卢凯罗；他说作“约1870'
        '年”），因科西统治确定之领土，征服切瓦与恩森加人并编入其团营，袭掠远方。D5 a：起始约1865年。名义起始：约1848年（继承战争后姆佩泽尼之众离开杰雷王国；WorldStatesmen自1848年计其在位）。其与葡萄'
        '牙人通商，拒绝公司代理人夏普（1889年）与马洛尼（1895年）之条约，并授维泽特许以拒公司；无保护条约得到执行。止于1898年：公司军队因维泽与北特许地公司勘探者遇袭而出兵，击败恩辛古之团营，攻占都城'
        '并处决恩辛古（1898年2月），姆佩泽尼投降。名义终止：无（姆佩泽尼在公司治下生活至1900年；因科西·亚·马科西姆佩泽尼延续至今）。证据等级B（I4 v1.24）：所读最早记其王之同时代记载为夏普使团（1889年），'
        '距中点1881年不足25年，此前之统治据恩戈尼传说而知（临界，判为传说，同马塞科恩戈尼）。')],
    phases=[P(1865, 1889, 'Settlement and conquests', '定居与征服',
              'From the settlement in the Chipata highlands (c. 1865): the conquest of the Chewa and Nsenga, the regimental towns and the raids, the '
              'Portuguese traders, until Sharpe\'s mission (1889).', '自定居奇帕塔高地（约1865年）起：征服切瓦与恩森加人，团营城镇与袭掠，葡萄牙商人，至夏普使团（1889年）止。'),
            P(1889, 1898, 'Concessions and the war', '特许与战争',
              'From Sharpe\'s mission (1889): the Wiese concession and the North Charterland Company, Maloney\'s mission (1895), the rising of 1897, until '
              'the Company\'s conquest (1898).', '自夏普使团（1889年）起：维泽特许与北特许地公司，马洛尼使团（1895年），1897年起事，至公司征服（1898年）止。',
              short=('the treaty missions and the war that ended the kingdom', '终结王国之条约使团与战争'))],
    ratings={}, source=MPSRC, reason_en='S335 C044 tested and passing (W12): Mpezeni\'s Ngoni Kingdom, c. 1865–1898')
NEWP = [KLL, BMB, MPZ]
SRC.update({KLL: KLSRC, BMB: BMSRC, MPZ: MPSRC})
assert KLL == 'P02378', KLL      # the Lozi span note names it
d.add_relation(MPZ, JER, 'split_from', start=1865, certainty=PB, source=MPSRC,
               note_en='Mpezeni\'s following left the Jere kingdom after the succession war that followed Zwangendaba\'s death (c. 1848) and settled in the Chipata highlands (c. 1865)',
               note_zh='兹万根达巴卒（约1848年）后之继承战争后，姆佩泽尼之众离开杰雷王国，定居奇帕塔高地（约1865年）')

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def chk(pid_, rid, s, e, cert, nen, nzh, title, sp=YR, ep=YR, role=None, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    if role:
        f['role'] = role
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=F, certainty=cert, title_id=title,
                note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=YR, ep=YR, role='monarch', **f):
    global N_ADD
    d.add_ruler(pid_, source=SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
LT, MR, CH, NK = 'title.litunga', 'title.morena', 'title.chitimukulu', 'title.nkosi'
def both(x='', y=''):
    return ('enwiki and WorldStatesmen' + (f'; {x}' if x else ''), '英文维基与WorldStatesmen' + (f'；{y}' if y else ''))

# --- Lozi: enwiki (Litunga list and the kingdom article) against WorldStatesmen
chk(LOZ, 'R015988', 1780, 1830, DP, 'enwiki c. 1780 – c. 1830 (died at Lilundu about July 1830); WorldStatesmen from 1812, after Mwananyanda; the 10th Litunga of tradition',
    '英文维基约1780—约1830年（约1830年7月卒于利伦杜）；WorldStatesmen自1812年，继姆瓦纳尼扬达；传说中第10位利通加', LT, sp=CA, ep=CA)
n, z = both('declared Litunga by Ngambela Muswa, shot at the Kuta by an Mbunda (enwiki)', '由恩甘贝拉穆斯瓦宣立为利通加，于库塔中为一姆本达人射杀（英文维基）')
chk(LOZ, 'R015989', 1830, 1830, PB, n, z, LT, sp=CA, ep=CA)
n, z = both('Lwambi ruler at Nalolo, claimed the kingship after Silumelume\'s death but was not installed before the Kololo conquest (enwiki); killed at Liondo or poisoned at Lukwakwa',
            '纳洛洛之卢瓦姆比统治者，西卢梅卢梅死后争位，科洛洛征服前未及即位（英文维基）；死于利翁多或于卢夸夸被毒杀')
chk(LOZ, 'R015990', 1830, 1838, DP, n, z, LT, sp=CA, ep=CA)
n, z = both('son of Mubukwanu; led the exile group at Lukwakwa until Sipopa killed him (1860), never installed at the royal graves (enwiki)', '穆布夸努之子；率卢夸夸流亡群体至1860年为西波帕所杀，未于王陵即位（英文维基）')
chk(LOZ, 'R015991', 1838, 1838, DP, n, z, LT, sp=CA, ep=CA)
n, z = both('June 1864 – August 1876 in WorldStatesmen; shot fleeing Mamili\'s rebellion', 'WorldStatesmen作1864年6月—1876年8月；于马米利之乱中出逃被射杀')
chk(LOZ, 'R015996', 1864, 1876, CT, n, z, LT)
n, z = both('Ngambela who led the rebellion and appointed Mwanawina; regent August–October 1876 (WorldStatesmen); executed by the Manduna', '领导叛乱并拥立姆瓦纳维纳之恩甘贝拉；1876年8月至10月摄政（WorldStatesmen）；为诸曼杜纳所处决')
chk(LOZ, 'R015997', 1876, 1876, PB, n, z, 'title.regent', role='regent')
n, z = both('October 1876 – May 1878 (WorldStatesmen); driven to the Batoka plateau, defeated at the Lumbe (1879)', '1876年10月—1878年5月（WorldStatesmen）；逃往巴托卡高原，于伦贝河战败（1879年）')
chk(LOZ, 'R015998', 1876, 1878, CT, n, z, LT)
d.rename_ruler('R015999', source=SRC[LOZ], name_en='Lubosi', name_zh='卢博西', alt_name_en='Lewanika', alt_name_zh='勒瓦尼卡', reason='his name in his first reign; the praise name Lewanika dates from 1885 (enwiki)')
n, z = both('anointed August 1878 at Lealui; deposed by Mataa\'s rising, August 1884 (WorldStatesmen)', '1878年8月于莱阿卢伊受膏；1884年8月为马塔阿之乱所废（WorldStatesmen）')
chk(LOZ, 'R015999', 1878, 1884, CT, n, z, LT)
n, z = both('September 1884 – July 1885 (WorldStatesmen); son of Imbua, brought from Lukwakwa by Ngambela Mataa, fled to the Batoka plateau', '1884年9月—1885年7月（WorldStatesmen）；英布阿之子，由恩甘贝拉马塔阿自卢夸夸迎立，逃往巴托卡高原')
chk(LOZ, 'R016000', 1884, 1885, CT, n, z, LT)
n, z = both('grandson of Mulambwa, made king by Mataa\'s party at Lukwakwa and killed in the battle that restored Lubosi (1885)', '穆兰布瓦之孙，马塔阿一派于卢夸夸所立，于卢博西复位之战中被杀（1885年）')
add(LOZ, 'Sikufele', '西库费莱', 1885, 1885, PB, n, z, LT, role='rival_claimant')
d.rename_ruler('R016001', source=SRC[LOZ], name_en='Lewanika', name_zh='勒瓦尼卡', alt_name_en='Lubosi', alt_name_zh='卢博西', reason='enwiki\'s article name; his birth name as alternative')
n, z = both('restored 4 November 1885 (WorldStatesmen); reigned to his death on 4 February 1916; the row ends with the polity (the Order in Council, 1899)', '1885年11月4日复位（WorldStatesmen）；在位至1916年2月4日卒；本行止于政体终止（1899年枢密院令）')
chk(LOZ, 'R016001', 1885, 1899, CT, n, z, LT)

# --- Kololo: enwiki (Litunga list, Sebetwane, Sekeletu) against WorldStatesmen
n, z = both('chief of the Patsa Fokeng from the early 1820s (Britannica: king c. 1820–1851); the row starts with the polity (c. 1838); died 7 July 1851', '19世纪20年代初起为帕察福肯人酋长（不列颠百科：约1820—1851年在位）；本行始于政体起始（约1838年）；1851年7月7日卒')
add(KLL, 'Sebetwane', '塞贝特瓦内', 1838, 1851, CT, n, z, MR, sp=CA)
n, z = both('daughter of Sebetwane; abdicated in favour of her half-brother Sekeletu (1851); later married Sipopa', '塞贝特瓦内之女；让位于异母弟塞凯莱图（1851年）；后嫁西波帕')
add(KLL, 'Mamochisane', '马莫奇萨内', 1851, 1851, CT, n, z, 'title.queen', alt_name_en='Mma Motshisane', alt_name_zh='玛·莫奇萨内')
n, z = both('1851 – June 1863 (WorldStatesmen); Livingstone thought him about 18 in 1853; died of leprosy', '1851年—1863年6月（WorldStatesmen）；1853年利文斯通以为其约18岁；死于麻风')
add(KLL, 'Sekeletu', '塞凯莱图', 1851, 1863, CT, n, z, MR)
n, z = both('Sekeletu\'s confidant, claimant in the succession war, June 1863 (WorldStatesmen "Mambili"), defeated by Mbololo', '塞凯莱图之亲信，继承战争中之争位者，1863年6月（WorldStatesmen作“马姆比利”），为姆博洛洛所败')
add(KLL, 'Mamili', '马米利', 1863, 1863, PB, n, z, MR, alt_name_en='Mambili', alt_name_zh='马姆比利')
add(KLL, 'Liswaniso', '利斯瓦尼索', 1863, 1863, PB, 'In rebellion in 1863 (enwiki list and WorldStatesmen); not described further', '1863年起事（英文维基名单与WorldStatesmen）；无更多记述', MR, role='rival_claimant')
n, z = both('Sebetwane\'s brother; won the succession war (1863) and was killed in the Lozi rising (1864)', '塞贝特瓦内之弟；赢得继承战争（1863年），死于洛齐起义（1864年）')
add(KLL, 'Mbololo', '姆博洛洛', 1863, 1864, CT, n, z, MR, alt_name_en='Mpololo', alt_name_zh='姆波洛洛')

# --- Bemba: the enwiki Chitimukulu list (Tanguy) against WorldStatesmen and Roberts (1970)
add(BMB, 'Mukuka wa Malekano', '穆库卡·瓦·马莱卡诺', 1770, '', DP, 'The 22nd Chitimukulu of the list; drove out the Lungu and gave Ituna to his brother Chitundu, Mwamba I (enwiki, end of the 18th century); WorldStatesmen undated; Roberts: generations before Chilyamafwa',
    '名单第22位奇蒂穆库卢；逐伦古人并以伊图纳授其弟奇通杜即姆万巴一世（英文维基，18世纪末）；WorldStatesmen无年代；罗伯茨：在奇利亚马夫瓦之前数代', CH, sp=FL, ep=UN)
add(BMB, 'Chilyamafwa', '奇利亚马夫瓦', 1790, 1820, DP, 'Nephew of Mukuka; made his son Makasa I and pushed the Mambwe north (enwiki); WorldStatesmen to 1820; Roberts: late 18th century, Mubanga Mwamba II blocking the roads to Kazembe before 1799',
    '穆库卡之甥；立其子为马卡萨一世并北逐姆安布韦人（英文维基）；WorldStatesmen至1820年；罗伯茨：18世纪末，姆万巴二世穆班加于1799年前阻断通往卡宗贝之路', CH, sp=CA, ep=CA, alt_name_en='Chilya Mafwa', alt_name_zh='奇利亚·马夫瓦')
add(BMB, 'Chincinta Susula', '钦钦塔·苏苏拉', 1820, 1827, PB, 'Removed and replaced by Chileshye Chepela (enwiki); WorldStatesmen 1820–1827; Roberts: a few years before being expelled, shortly before 1826–1827',
    '被废，由奇莱舍·切佩拉取代（英文维基）；WorldStatesmen 1820—1827年；罗伯茨：在位数年后被逐，略早于1826—1827年', CH, sp=CA)
add(BMB, 'Chileshye Chepela', '奇莱舍·切佩拉', 1827, 1860, PB, 'Roberts: succeeded in 1826 or 1827, died about 1860; WorldStatesmen 1827–1860; enwiki 1810–1860 in one section; conquered the Bisa and held off the Ngoni',
    '罗伯茨：1826或1827年继位，约1860年卒；WorldStatesmen 1827—1860年；英文维基一节作1810—1860年；征服比萨人并抵御恩戈尼人', CH, ep=CA)
add(BMB, 'Bwembya', '布韦姆比亚', 1860, 1867, PB, 'Younger brother of Chileshye; replaced by the councillors with Chitapankwa (enwiki; Encyclopaedia Africana); WorldStatesmen 1860–1866; Roberts: removed soon after Chileshye\'s death, the date 1866 undocumented',
    '奇莱舍之弟；为议事者以奇塔潘夸取代（英文维基；《非洲百科》）；WorldStatesmen 1860—1866年；罗伯茨：奇莱舍卒后不久被废，1866年之说无据', CH, sp=CA, ep=CA)
add(BMB, 'Chitapankwa', '奇塔潘夸', 1867, 1883, CT, 'Roberts: Chitimukulu 1867–1883 (Livingstone 1867, Giraud 1883); WorldStatesmen 1866–1883; Mutale Mutuka, the 27th of the list',
    '罗伯茨：1867—1883年为奇蒂穆库卢（利文斯通1867年、吉罗1883年）；WorldStatesmen 1866—1883年；名单第27位穆塔莱·穆图卡', CH, alt_name_en='Mutale Chitapankwa', alt_name_zh='穆塔莱·奇塔潘夸')
add(BMB, 'Sampa Kapalakasha', '桑帕·卡帕拉卡沙', 1883, 1896, CT, 'Roberts: from 1883, his death reported at Kayambi on 20 May 1896; WorldStatesmen 1883–May 1896; enwiki 1883–1896',
    '罗伯茨：1883年起，其死讯于1896年5月20日传至卡扬比；WorldStatesmen 1883年—1896年5月；英文维基1883—1896年', CH)

# --- Mpezeni: enwiki against WorldStatesmen and Britannica
add(MPZ, 'Mpezeni', '姆佩泽尼', 1865, 1898, CT, 'Son of Zwangendaba (c. 1827/1830 – 21 September 1900); WorldStatesmen counts his reign from 1848; the row runs with the polity; surrendered February 1898 (Britannica)',
    '兹万根达巴之子（约1827/1830年—1900年9月21日）；WorldStatesmen自1848年计其在位；本行与政体同起止；1898年2月投降（不列颠百科）', NK, sp=CA, alt_name_en='Mphezeni I', alt_name_zh='姆佩泽尼一世')

# ------------------------------------------------------------------ 4. attributes (§7): dated rows (split at gaps, V10)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None, sp=YR, ep=YR):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
def spans_of(pid_):
    return [(int(s['start']), int(s['end']), s['start_precision'], s['end_precision']) for s in sorted(d.spans(pid_), key=lambda x: int(x['start']))]
def AS(pid_, attr, val, role, nen, nzh, cert=PB):
    for s, e, sp, ep in spans_of(pid_):
        A(pid_, attr, val, role, s, e, nen, nzh, cert=cert, sp=sp, ep=ep)
AT = {
    LOZ: [('language', 'lang.lozi', 'predominant', 'Siluyana at court before the Kololo; Silozi, formed from Sikololo, after 1864', '科洛洛之前宫廷用西卢亚纳语；1864年后用由西科洛洛语形成之西洛齐语', PB),
          ('religion', 'rel.lozi_religion', 'official', 'Nyambe and the cult of the royal graves (litino)', '尼扬贝与王陵（利蒂诺）崇拜', CT),
          ('ethnic_group', 'eth.lozi', 'ruling', 'The Luyana (Lozi) royal house and aristocracy', '卢亚纳（洛齐）王室与贵族', CT)],
    KLL: [('language', 'lang.sotho', 'official', 'Sikololo, a Sotho language that became the lingua franca of the Plain', '西科洛洛语，一种索托语，成为泛滥平原之通用语', CT),
          ('religion', 'rel.african_traditional', 'official', 'Sotho ancestor cults; the diviners of the court', '索托祖先崇拜；宫廷之占卜者', PB),
          ('ethnic_group', 'eth.kololo', 'ruling', 'The Kololo of Sebetwane', '塞贝特瓦内之科洛洛人', CT),
          ('ethnic_group', 'eth.lozi', 'majority', 'The Luyana and the peoples of the Plain', '卢亚纳人与泛滥平原诸族', PB)],
    BMB: [('language', 'lang.bemba', 'predominant', 'Bemba', '本巴语', CT),
          ('religion', 'rel.african_traditional', 'official', 'The royal relics (babenye), the burial grove at Mwalule and the bakabilo priests', '王家圣物（巴本耶），姆瓦卢莱之王陵林与巴卡比洛祭司', PB),
          ('ethnic_group', 'eth.bemba', 'ruling', 'The Bena Ng\'andu royal clan', '贝纳恩甘杜王族氏族', CT)],
    MPZ: [('language', 'lang.zulu', 'official', 'Ngoni (a Zulu dialect) of the court and the regiments', '宫廷与团营之恩戈尼语（祖鲁语方言）', PB),
          ('language', 'lang.chewa', 'major', 'Chewa of the incorporated subjects', '被吸纳臣民之切瓦语', PB),
          ('religion', 'rel.african_traditional', 'official', 'Nguni ancestor cults and the Nc\'wala first-fruits festival', '恩古尼祖先崇拜与恩奎瓦拉初果节', PB),
          ('ethnic_group', 'eth.nguni', 'ruling', 'The Ngoni aristocracy of Zwangendaba\'s Jere line', '兹万根达巴杰雷世系之恩戈尼贵族', CT),
          ('ethnic_group', 'eth.chewa', 'majority', 'The Chewa and Nsenga conquered and incorporated', '被征服吸纳之切瓦与恩森加人', PB)]}
for pid_, rows_ in AT.items():
    for attr, val, role, nen, nzh, cert in rows_:
        AS(pid_, attr, val, role, nen, nzh, cert=cert)
for pid_, nen, nzh in [(LOZ, 'Litunga with the Kuta and the Ngambela; the southern Litunga at Nalolo', '利通加与库塔及恩甘贝拉；纳洛洛之南方利通加'),
                       (KLL, 'Morena with his headmen; accessible kingship, few formal checks', '莫雷纳与其头人；亲民之王权，少有正式约束'),
                       (BMB, 'Chitimukulu with the bakabilo councillors and the chiefdoms of his kin', '奇蒂穆库卢与巴卡比洛议事者及其亲族之酋邦'),
                       (MPZ, 'Inkosi with regimental and village heads', '因科西与团营及村落首领')]:
    for s, e, sp, ep in spans_of(pid_):
        A(pid_, 'government_type', 'gov.mon', '', s, e, nen, nzh, cert=PB, sp=sp, ep=ep)
A(LOZ, 'capital', 'place.sesheke', 'seat', 1874, 1876, 'Sipopa\'s capital after his move south (1874)', '西波帕南迁后之都（1874年）', cert=PB)
A(LOZ, 'capital', 'place.lealui', 'seat', 1878, 1899, 'Lealui, built by Lubosi on the floodplain (1878)', '莱阿卢伊，卢博西建于泛滥平原（1878年）', cert=CT)
A(KLL, 'capital', 'place.linyanti', 'seat', 1838, 1864, 'Linyanti by the swamps, Sebetwane\'s and Sekeletu\'s town', '沼泽旁之利尼扬蒂，塞贝特瓦内与塞凯莱图之城', cert=PB, sp=CA)
A(MPZ, 'capital', 'place.feni', 'seat', 1865, 1898, 'Mpezeni\'s royal kraal in the hills near the later Fort Jameson', '后来詹姆森堡附近山中姆佩泽尼之王家营地', cert=PB, sp=CA)

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (LOZ, 'historiographic', 'Luyana Kingdom', '卢亚纳王国', 1650, 1838, 'The kingdom before the Kololo, after its people\'s earlier name (Mainga, enwiki)', '科洛洛之前之王国，依其民旧称（梅恩加，英文维基）'),
        (LOZ, 'alternative', 'Bulozi', '布洛齐', 1864, 1899, 'The Lozi name of the country (WorldStatesmen)', '该国之洛齐语名（WorldStatesmen）'),
        (LOZ, 'alternative', 'Barotse Kingdom', '巴罗策王国', 1864, 1899, 'The European rendering of Lozi (enwiki)', '洛齐之欧洲拼写（英文维基）'),
        (KLL, 'alternative', 'Makololo Kingdom', '马科洛洛王国', 1838, 1864, 'enwiki; the Kololo with the plural prefix', '英文维基；加复数前缀之科洛洛'),
        (BMB, 'alternative', 'Lubemba', '卢本巴', 1770, 1898, 'The Bemba heartland, Ulubemba, whose owner is the Chitimukulu (enwiki)', '本巴核心地区乌卢本巴，奇蒂穆库卢为其主（英文维基）'),
        (MPZ, 'alternative', 'Mpezeni\'s Ngoniland', '姆佩泽尼之恩戈尼兰', 1865, 1898, 'The Company\'s name for the country (North Charterland)', '公司对该地之称（北特许地）')]:
    for a_, b_, _, _ in spans_of(pid_):
        if a_ <= e and s <= b_:
            d.add_name(pid_, typ, en, zh, start=max(s, a_), end=min(e, b_), source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²); no Cliopatria layer
def MS(sid, a, ay, aen, azh, p, py, pen, pzh, asrc):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method='estimate', area_source=asrc, area_certainty=DP,
                  population_m=f'{p:g}', population_year=str(py), population_method='estimate', population_source=asrc, population_certainty=DP,
                  note_en=f'Area: about {a:g} thousand km² ({aen}; no Cliopatria layer). Population: about {p:g} million ({pen}; rough estimate).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}；Cliopatria无图层）。人口：约{p:g}百万（{pzh}；粗略估计）。', source=asrc)
NF = ('no figure', '无数字')
MEAS = {
    LOZ: [(60, 1720, 'the Bulozi floodplain and its margins', '布洛齐泛滥平原及其边缘', 0.12, 1720, *NF),
          (120, 1810, 'the Plain with the tributary forest peoples', '泛滥平原连同纳贡之森林诸族', 0.2, 1810, *NF),
          (90, 1834, 'the Plain divided in the succession war', '继承战争中分裂之泛滥平原', 0.18, 1834, *NF),
          (150, 1870, 'the Plain and the Sesheke country', '泛滥平原与塞谢凯地区', 0.2, 1870, *NF),
          (150, 1880, 'the kingdom of the rebellions', '诸叛乱时之王国', 0.2, 1880, *NF),
          (390, 1895, 'about 150,000 sq mi of Lozi influence in the late 19th century (enwiki), well beyond direct rule', '19世纪末洛齐影响所及约15万平方英里（英文维基），远超直接统治范围', 0.3, 1895,
           'about 363,000 in Barotseland in 1964 (WorldStatesmen)', '1964年巴罗策兰约36.3万（WorldStatesmen）')],
    KLL: [(200, 1845, 'the Luyana lands with the Batoka and Chobe country (enwiki: beyond the former Luyana state)', '卢亚纳故地连同巴托卡与乔贝地区（英文维基：超出卢亚纳故国）', 0.2, 1845, *NF),
          (150, 1855, 'the southern Plain and the Linyanti swamps, the Valley slipping away', '南部泛滥平原与利尼扬蒂沼泽，河谷渐失', 0.18, 1855, *NF)],
    BMB: [(20, 1800, 'Lubemba and Ituna', '卢本巴与伊图纳', 0.05, 1800, *NF),
          (40, 1845, 'with the Bisa lands', '连同比萨之地', 0.08, 1845, *NF),
          (60, 1875, 'the plateau between Lakes Bangweulu and Tanganyika', '班韦乌卢湖与坦噶尼喀湖间之高原', 0.12, 1875, *NF),
          (65, 1890, 'more than fifteen chieftainships', '逾十五个酋长领', 0.13, 1890, '250,000 Bemba in 1963 (enwiki)', '1963年本巴人25万（英文维基）')],
    MPZ: [(20, 1880, 'the Chipata highlands with the Chewa and Nsenga villages', '奇帕塔高地连同切瓦与恩森加村落', 0.08, 1880, *NF),
          (22, 1895, 'the Ngoni country claimed by the North Charterland Company', '北特许地公司所索之恩戈尼地区', 0.09, 1895, *NF)]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
ALL = OLD + NEWP
OURS = set()
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= v[1] <= e and s <= v[5] <= e, (sid, s, e, v[1], v[5])
        MS(sid, *v, asrc=SRC[pid_]); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same estimate in another phase or polity).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段或政体之同一估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, phase boundaries
ST_, EN_, PH_ = 'start', 'end', 'phase'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PB)
    kw.setdefault('start_precision', XA); kw.setdefault('end_precision', XA)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
CAx = dict(start_precision=CA, end_precision=CA)
ev('Lozi succession war (1830s)', '洛齐继承之战（19世纪30年代）', 'evt.succession', 1830, 1838, [(LOZ, 'affected', PH_)],
   'After Mulambwa\'s death the kingmaker indunas split between Silumelume in the north and Mubukwanu, the southern ruler at Nalolo; Silumelume was shot by an Mbunda at the Kuta, and Mubukwanu fought the Namuso faction of Mwananono until the Kololo invaded.',
   '穆兰布瓦卒后，拥立君主之诸因杜纳分裂，北支西卢梅卢梅，南支纳洛洛之统治者穆布夸努；西卢梅卢梅于库塔为一姆本达人射杀，穆布夸努与姆瓦纳诺诺之纳穆索派交战，至科洛洛入侵止。', SRC[LOZ], **CAx)
ev('Kololo conquest of Bulozi', '科洛洛征服布洛齐', 'evt.invasion', 1838, 1838, [(LOZ, 'affected', EN_), (KLL, 'party', ST_)],
   'Sebetwane\'s Kololo, settled by the Victoria Falls, entered the floodplain, ambushed Mubukwanu\'s forces at Kataba and defeated them again at Nea and Liondo; the Luyana split into exile groups at Lukwakwa and Nyengo and the Kololo pacified the Valley (c. 1838; "around 1840" in enwiki).',
   '定居维多利亚瀑布附近之塞贝特瓦内科洛洛人进入泛滥平原，于卡塔巴伏击穆布夸努之军，复于内亚与利翁多败之；卢亚纳人分为卢夸夸与恩延戈之流亡群体，科洛洛人平定河谷（约1838年；英文维基作“约1840年”）。', X2(SRC[LOZ], KLSRC), **CAx)
ev('Death of Sebetwane', '塞贝特瓦内之死', 'evt.succession', 1851, 1851, [(KLL, 'affected', PH_)],
   'Sebetwane died on 7 July 1851 at Linyanti, weeks after receiving Livingstone and Oswell; his daughter Mamochisane succeeded and soon abdicated in favour of her half-brother Sekeletu, against the claims of Mpepe.',
   '塞贝特瓦内于接见利文斯通与奥斯韦尔数周后，1851年7月7日卒于利尼扬蒂；其女马莫奇萨内继位，旋即让位于异母弟塞凯莱图，姆佩佩争位未果。', KLSRC, certainty=CT)
ev('Kololo succession war', '科洛洛继承之战', 'evt.civil_war', 1863, 1864, [(KLL, 'affected', '')],
   'After Sekeletu\'s death (June 1863) his confidant Mamili and his uncle Mbololo fought for the kingship; Mbololo won and ruled by executions, provoking the Lozi rising.',
   '塞凯莱图卒（1863年6月）后，其亲信马米利与其叔姆博洛洛争夺王位；姆博洛洛获胜，以杀戮为治，激起洛齐起义。', KLSRC)
ev('Lozi rising against the Kololo', '洛齐反科洛洛起义', 'evt.revolt', 1864, 1864, [(KLL, 'affected', EN_), (LOZ, 'party', ST_)],
   'When Mbololo ordered the execution of the sons of Lozi chiefs, the nobleman Njekwa led a rising that captured the Kololo strongholds and killed their leaders (1864); he invited Sipopa from Lukwakwa to be installed as Litunga.',
   '姆博洛洛下令处决洛齐酋长之子，贵族恩杰夸遂率众起义，攻取科洛洛据点并杀其首领（1864年）；其自卢夸夸迎立西波帕为利通加。', X2(SRC[LOZ], KLSRC), certainty=CT)
ev('Rebellion against Sipopa', '反西波帕之乱', 'evt.revolt', 1876, 1876, [(LOZ, 'affected', PH_)],
   'Ngambela Mowa Mamili, refused by Sipopa at Sesheke, led a rebellion (1876); Sipopa was shot while fleeing and Mamili set up Mwanawina II.',
   '恩甘贝拉莫瓦·马米利于塞谢凯为西波帕所拒，遂起兵叛乱（1876年）；西波帕出逃时被射杀，马米利立姆瓦纳维纳二世。', SRC[LOZ], certainty=CT)
ev('Rebellion against Lubosi', '反卢博西之乱', 'evt.civil_war', 1884, 1885, [(LOZ, 'affected', PH_)],
   'Mataa\'s party, with the Mbunda and the southern indunas, drove Lubosi to the Mashi valley (1884) and made Akufuna king; the loyalists rallied, and in 1885 Lubosi\'s and Silumbu\'s forces killed Sikufele, Mataa and Numwa and restored him as Lewanika.',
   '马塔阿一派联合姆本达人与南方诸因杜纳，逐卢博西至马希河谷（1884年），立阿库富纳为王；拥护者重整，1885年卢博西与西伦布之军杀西库费莱、马塔阿与努姆瓦，卢博西复位，号勒瓦尼卡。', SRC[LOZ])
ev('Lochner Concession', '洛赫纳特许', 'evt.treaty', 1890, 1890, [(LOZ, 'party', '')],
   'Frank Lochner, for the British South Africa Company, obtained from Lewanika mining rights over the whole country in return for protection, schools and industries, "while respecting Lozi sovereignty" (27 June 1890); Lewanika, finding the protection was a company\'s, not the Crown\'s, repudiated it.',
   '弗兰克·洛赫纳代表英国南非公司自勒瓦尼卡取得全境采矿权，以保护、学校与工业为交换，“同时尊重洛齐主权”（1890年6月27日）；勒瓦尼卡发现保护者为公司而非王室，遂拒认之。', SRC[LOZ])
ev('Lawley Concession', '劳利特许', 'evt.treaty', 1898, 1898, [(LOZ, 'party', '')],
   'The concession signed with the Company\'s Arthur Lawley (1898), without the missionaries present, formalised the protectorate, gave the Company administrative rights over the Plain with the mining rights and bound Lewanika to suppress witchcraft and slavery.',
   '与公司之阿瑟·劳利签订之特许（1898年，传教士未在场）确立保护关系，予公司对泛滥平原之行政权与采矿权，并责成勒瓦尼卡禁绝巫术与奴隶制。', SRC[LOZ])
ev('Barotziland–North-Western Rhodesia Order in Council', '巴罗策兰—西北罗得西亚枢密院令', 'evt.annexation', 1899, 1899, [(LOZ, 'affected', EN_), (GBR, 'party', '')],
   'Queen Victoria\'s Order in Council of November 1899 united Barotseland and North-Western Rhodesia as a protectorate under an administrator of the British South Africa Company appointed by the High Commissioner; the Lozi kept their laws "except so far as the same may be incompatible with the due exercise of Her Majesty\'s power and jurisdiction".',
   '维多利亚女王1899年11月之枢密院令合巴罗策兰与西北罗得西亚为一保护地，由高级专员任命之英国南非公司行政长官治理；洛齐人保留其法律，“惟与女王陛下权力与管辖之正当行使相抵触者除外”。', X2(SRC[LOZ], RHW), certainty=CT)
ev('Bemba conquest of the Bisa lands', '本巴征服比萨之地', 'evt.invasion', 1826, 1831, [(BMB, 'party', PH_)],
   'From 1826 Bemba chiefs under Chileshye Chepela, among them Chikwanda I, overran the Bisa country south of the Chambeshi; Gamitto\'s expedition to Kazembe (1831) found them established there.',
   '自1826年起，奇莱舍·切佩拉治下之本巴诸酋长（其中有奇夸恩达一世）席卷钱贝希河以南之比萨地区；加米托赴卡宗贝之远征队（1831年）见其已立足于此。', BMSRC, **CAx)
ev('Bemba–Ngoni wars', '本巴—恩戈尼战争', 'evt.war', 1850, 1867, [(BMB, 'party', PH_)],
   'The Ngoni who had broken away after Zwangendaba\'s death, Mpezeni\'s and Mperembe\'s among them, raided and settled on the Bemba plateau; Chileshye held them off, and Chitapankwa, after a first defeat, drove them from the north-eastern plateau by about 1867, when Livingstone saw Ngoni skulls on his stockade.',
   '兹万根达巴卒后分裂之恩戈尼人（包括姆佩泽尼与姆佩伦贝之众）袭掠并定居本巴高原；奇莱舍抵御之，奇塔潘夸初败后约于1867年将其逐出东北高原，是年利文斯通见其寨栅饰以恩戈尼人头骨。', X2(BMSRC, MPW), **CAx)
ev('British South Africa Company occupation of Bemba country', '英国南非公司占领本巴地区', 'evt.invasion', 1898, 1898, [(BMB, 'affected', EN_), (GBR, 'party', '')],
   'After Mwamba III died in October 1898 and asked Bishop Dupont to take care of Ituna, the Company sent Charles McKinnon and R. A. Young with a force from Mbala (3 November 1898); they drove off the rival claimants, opened the way to the installation of a new Chitimukulu and Mwamba, and set up the boma at Kasama.',
   '姆万巴三世于1898年10月卒，临终托杜邦主教照管伊图纳，公司遂遣查尔斯·麦金农与R. A. 扬自姆巴拉率军前来（1898年11月3日）；其驱逐争位者，为新奇蒂穆库卢与姆万巴之就位开路，并于卡萨马设行政站。', BMSRC, certainty=CT)
ev('Mpezeni\'s settlement in the Chipata highlands', '姆佩泽尼定居奇帕塔高地', 'evt.invasion', 1865, 1865, [(MPZ, 'party', ST_)],
   'Driven back by the Bemba, Mpezeni\'s Ngoni moved south into the highlands above the Luangwa, defeated the Chewa and Nsenga chiefs and settled there (about 1865 in Lukhero; about 1870 in other accounts).',
   '姆佩泽尼之恩戈尼人为本巴人所逐，南下至卢安瓜河上方之高地，击败切瓦与恩森加酋长并定居于此（卢凯罗作约1865年；他说作约1870年）。', MPSRC, **CAx)
ev('Sharpe\'s mission to Mpezeni', '夏普出使姆佩泽尼', 'evt.congress', 1889, 1889, [(MPZ, 'party', PH_)],
   'Alfred Sharpe, sent to obtain a treaty for the Company, failed to win Mpezeni\'s signature (1889); Joseph Maloney failed again in 1895, while Mpezeni granted a concession to the German trader Karl Wiese to keep the Company out.',
   '阿尔弗雷德·夏普奉命为公司取得条约，未获姆佩泽尼签署（1889年）；约瑟夫·马洛尼于1895年再度失败，其间姆佩泽尼授德国商人卡尔·维泽以特许以拒公司。', MPSRC)
ev('Anglo-Ngoni War (1897–1898)', '英国—恩戈尼战争（1897—1898年）', 'evt.war', 1897, 1898, [(MPZ, 'party', EN_), (GBR, 'party', '')],
   'After Ngoni warriors attacked Wiese and the North Charterland prospectors (1897), Nsingu led the regiments against the Europeans at Fort Jameson (January 1898); British-led forces from Nyasaland defeated them, took and sacked the capital, executed Nsingu and received Mpezeni\'s surrender (February 1898).',
   '恩戈尼战士袭击维泽与北特许地勘探者（1897年）后，恩辛古率团营攻詹姆森堡之欧洲人（1898年1月）；英国自尼亚萨兰率领之军击败之，攻掠其都城，处决恩辛古，姆佩泽尼投降（1898年2月）。', MPSRC, certainty=CT)

# ------------------------------------------------------------------ 8. records (exclusions.csv): C022, the Lozi exile groups
XS = []
def X(en, zh, s, e, sp, ep, outcome, rel, src, ren, rzh, region='reg.south_africa'):
    XS.append(d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep, region_id=region, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren + ' (S338)', reason_zh=rzh + '（S338）'))
X('Lunda, Luvale, Luchazi and Nkoya states of the upper Zambezi (Kanongesha, Ishinde, Kakenge, Kalunga of the Luchazi; Mutondo, Kahare, Momba and Mukamba; c. 1700–1906)',
  '赞比西河上游之隆达、卢瓦莱、卢查齐与恩科亚诸国（卡农盖沙、伊辛德、卡肯盖、卢查齐之卡伦加；穆通多、卡哈雷、蒙巴与穆坎巴；约1700—1906年）', 1700, 1906, CA, YR, 'i4', LOZ, X2(W, UZW, WSZ, LZW),
  'Tested (S335 C022; S338 D6 a), re-reading X1393 (S319) with the Zambian sources. The Lunda title-holders of the upper Zambezi (Kanongesha of the '
  'Ndembu, Ishinde of the southern Lunda) and the Luvale chiefs, among whom no paramount was recognised before colonial rule (Kakenge founded c. 1747 '
  'by tradition), raided for slaves and fought each other in the Wars of Ulamba, when Ishinde called in Lewanika; the Nkoya kingdoms of Mutondo and '
  'Kahare were tributaries of the Lozi from Mulambwa\'s reign, their king seated in the Kuta. WorldStatesmen gives undated lists for Kahare, the '
  'Luchazi, Momba and Mukamba and dates for Mutondo from 1817 that rest on tradition; the sources read name no two successive rulers of any of them '
  'in a record of their time (Livingstone met Shinte, 1854, alone) (I4). Under D6 b they would be deferred to the Stage 3 close',
  '已检验（S335 C022；S338 D6 a），以赞比亚资料重读X1393（S319）。赞比西河上游之隆达持衔者（恩登布之卡农盖沙、南隆达之伊辛德）与卢瓦莱酋长——殖民统治前其中无公认之最高首领（据传卡肯盖约1747年'
  '所立）——掠奴并于乌兰巴诸战中互斗，伊辛德曾求援于勒瓦尼卡；恩科亚之穆通多与卡哈雷王国自穆兰布瓦时起为洛齐之纳贡者，其王列席库塔。WorldStatesmen所列卡哈雷、卢查齐、蒙巴与穆坎巴名单无年代，穆通多'
  '1817年起之年代系据传说；所读资料中均无两位相继之君见于其当时记载（利文斯通1854年仅见辛特一人）（I4）。依D6 b则延至第三阶段收尾')
X('Lozi exile groups at Lukwakwa and Nyengo (1838–1864)', '卢夸夸与恩延戈之洛齐流亡群体（1838—1864年）', 1838, 1864, CA, YR, 'i4', LOZ, X2(W, LZW, KLW),
  'Recorded with the Lozi Kingdom (S338 D7 a). After the Kololo conquest one Luyana group went north to Lukwakwa under Imasiku and later Imbua, '
  'another, with most of the royal family, north-west to Nyengo; both repelled Kololo invasions but quarrelled with each other, and "their distance '
  'from the Royal Graves belied the establishment of a new Litunga"; Sipopa killed Imasiku at Lukwakwa (1860) and was called to the kingship in '
  '1864, and Nyengo dispersed into the other groups. Their leaders are known from Lozi tradition (Livingstone heard of "Masiko" in the 1850s), and no '
  'Litunga was installed (I4). Under D7 b Lukwakwa would be added as a polity for 1838–1864 (Imasiku, Imbua, Sipopa)',
  '与洛齐王国同录（S338 D7 a）。科洛洛征服后，一支卢亚纳人在伊马西库、后在英布阿率领下北赴卢夸夸，另一支携大部分王族西北赴恩延戈；两者皆击退科洛洛人之进犯，然彼此不和，且“远离王陵使新利通加无从'
  '确立”；西波帕于卢夸夸杀伊马西库（1860年），1864年受迎为王，恩延戈则散入其他群体。其首领据洛齐传说而知（利文斯通19世纪50年代闻“马西科”之名），且未立利通加（I4）。依D7 b则卢夸夸作为政体增补于'
  '1838—1864年（伊马西库、英布阿、西波帕）')

# ------------------------------------------------------------------ 9. administrations (W10): the Rhodesias north of the Zambezi; Portuguese Lunda is part of A0776
AD = []
AD.append(d.add_administration(name_en='Barotziland–North-Western Rhodesia (1899–1911)', name_zh='巴罗策兰—西北罗得西亚（1899—1911年）', type='protectorate', start=1899, end=1911,
    start_precision=XA, end_precision=XA, admin_polity_ids=GBR, native_polity_id='', present_day_codes='ZMB', wikidata='Q20312596', certainty=CT, source=X2(W, LZW, RHW),
    note_en='W10 (S338): the British protectorate constituted by the Order in Council of November 1899 over the Lozi Kingdom (P00842, ends 1899) and the '
            'country to its east, administered under charter by the British South Africa Company (administrator Coryndon from September 1900; capital '
            'Kalomo, Livingstone from 1907); within Barotziland the Litunga kept customary law and internal matters under the Company; lands west of '
            'the Zambezi lost to Portuguese Angola by the arbitration of 1905; merged with North-Eastern Rhodesia into Northern Rhodesia (1911).',
    note_zh='W10（S338）：依1899年11月枢密院令于洛齐王国（P00842，止于1899年）及其以东地区所设之英国保护地，由英国南非公司依特许状管理（1900年9月起科林登任行政长官；都卡洛莫，1907年起利文斯通）；'
            '巴罗策兰境内利通加在公司之下保有习惯法与内部事务；赞比西河以西之地依1905年仲裁划归葡属安哥拉；1911年与东北罗得西亚合并为北罗得西亚。'))
AD.append(d.add_administration(name_en='North-Eastern Rhodesia (1898–1911)', name_zh='东北罗得西亚（1898—1911年）', type='protectorate', start=1898, end=1911,
    start_precision=XA, end_precision=XA, admin_polity_ids=GBR, native_polity_id='', present_day_codes='ZMB', wikidata='Q2753015', certainty=PB, source=X2(W, RHW, BMSRC, MPSRC, 'enwiki_kazembe_g14b5'),
    note_en='W10 (S338; carried from G14): the British South Africa Company\'s territory between the Luangwa and the lakes, over the Bemba Kingdom '
            '(P02379) and Mpezeni\'s Ngoni (P02380), both conquered in 1898, and the Kingdom of Kazembe (P02339) after the expedition of 1899; treaties '
            'from 1890 and the Company\'s stations from the early 1890s, effective administration by the end of 1899, proclaimed a protectorate under '
            'the name by the Order in Council of January 1900 (administrator Codrington; capital Fort Jameson); merged into Northern Rhodesia (1911).',
    note_zh='W10（S338；自G14移交）：英国南非公司于卢安瓜河与诸湖之间之领地，含1898年被征服之本巴王国（P02379）与姆佩泽尼之恩戈尼（P02380），及1899年远征后之卡宗贝王国（P02339）；1890年起订约，'
            '19世纪90年代初起设站，至1899年末实施有效管理，1900年1月枢密院令以此名宣布为保护地（行政长官科德林顿；都詹姆森堡）；1911年并入北罗得西亚。'))
AD.append(d.add_administration(name_en='Northern Rhodesia (1911–1964)', name_zh='北罗得西亚（1911—1964年）', type='protectorate', start=1911, end=1964,
    start_precision=XA, end_precision=XA, admin_polity_ids=GBR, native_polity_id='', present_day_codes='ZMB', wikidata='Q953903', certainty=CT, source=X2(W, RHW, LZW),
    note_en='W10 (S338): the British protectorate formed by merging Barotziland–North-Western Rhodesia and North-Eastern Rhodesia (17 August 1911), '
            'administered by the British South Africa Company until 1924 and then by the Colonial Office, with Barotseland a province with its own '
            'native government (a separate protectorate within it from 1953); part of the Federation of Rhodesia and Nyasaland (1953–1963, entered in '
            'G16 B9); independent as the Republic of Zambia (P01201) on 24 October 1964.',
    note_zh='W10（S338）：由巴罗策兰—西北罗得西亚与东北罗得西亚合并（1911年8月17日）而成之英国保护地，1924年前由英国南非公司管理，此后归殖民部，巴罗策兰为设土著政府之一省（1953年起为其内之单独保护地）；'
            '1953—1963年属罗得西亚和尼亚萨兰联邦（于G16 B9录入）；1964年10月24日独立为赞比亚共和国（P01201）。'))

# ------------------------------------------------------------------ 10. flags (§7c): none attested in the sources read (see the flag check)

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
ORDY = L('ordinary for the period.', '同期一般水平。')
TRAD = L('oral tradition only.', '仅有口述传说。')
SLAVE = g('D', 'Slave raiding and sale to the caravan trade.', '掠奴并售予商队贸易。')
SERF = g('C', 'Aristocrats, commoners and serfs with rights under law.', '贵族、平民与依法有权之农奴。')
IRONW = g('C', 'Ironworking, canoes and floodplain mounds.', '冶铁、独木舟与泛滥平原之土丘。')
ANCES = g('C', 'Ancestor cults and diviners.', '祖先崇拜与占卜者。')
GUNS = g('C', 'Firearms bought through the caravan trade.', '经商队贸易购入火器。')
RT = {
  LOZ: [CC(g('C', 'Floodplain farming, fishing and cattle; forest tribute.', '泛滥平原农耕、捕鱼与牧牛；森林贡赋。'), L('conquests of the Plain in tradition.', '传说中之平原征服。'), TRAD, IRONW,
           L('Litunga, Kuta and southern seat in tradition.', '传说中之利通加、库塔与南都。'), SERF),
        CC(g('B', 'Tribute system enriched the Litunga.', '贡赋制度使利通加富足。'), g('B', 'Beat the Luvale with Mbunda allies.', '借姆本达盟军败卢瓦莱人。'), g('C', 'Royal graves cult; Mulambwa\'s laws.', '王陵崇拜；穆兰布瓦之法。'), IRONW,
           g('B', 'Code of laws; Nkoya and Mbunda chiefs in the Kuta.', '法典；恩科亚与姆本达酋长列席库塔。'), SERF),
        CC(g('C', 'Raids for slaves and cattle cut off.', '掠奴掠牛之路断绝。'), g('D', 'Civil war; defeated by the Kololo.', '内战；为科洛洛人所败。'), ANCES, IRONW,
           g('D', 'Contested succession; kingmaker indunas.', '继承有争；因杜纳操纵废立。'), SERF),
        CC(g('B', 'Ivory trade with Europeans and Mambari.', '与欧洲人及马姆巴里人之象牙贸易。'), g('B', 'Pacified the Plain; foiled the plot of 1869.', '平定泛滥平原；挫败1869年之谋。'), g('C', 'Silozi formed from Sikololo.', '西洛齐语由西科洛洛语形成。'), GUNS,
           g('C', 'Restored kingship turning despotic.', '复辟之王权趋于专制。'), SLAVE),
        CC(g('C', 'Trade disrupted by rebellion.', '叛乱扰乱贸易。'), g('C', 'Rebellions and civil war.', '叛乱与内战。'), g('C', 'Arnot\'s mission school (1882).', '阿诺特之教会学校（1882年）。'), GUNS,
           g('D', 'Regents, depositions and civil war.', '摄政、废立与内战。'), SLAVE),
        CC(g('B', 'Canals, tribute and redistribution; famine offset.', '运河、贡赋与再分配；缓解饥荒。'), g('B', 'Conquered Lukwakwa; raids; aid in the Wars of Ulamba.', '征服卢夸夸；袭掠；援助乌兰巴诸战。'),
           g('B', 'Paris Mission schools from 1886.', '1886年起巴黎传道会学校。'), g('B', 'Extensive canal system on the floodplain.', '泛滥平原上之大规模运河系统。'),
           g('B', 'Revived lilalo units; diplomacy with the Company.', '复兴利拉洛行政单位；与公司周旋。'), SLAVE)],
  KLL: [CC(g('B', 'Cattle; slaves and ivory traded for guns.', '牛；以奴隶与象牙换取枪械。'), g('B', 'Conquered the Luyana; routed the Ndebele.', '征服卢亚纳人；击溃恩德贝莱人。'), g('C', 'Sikololo spread as lingua franca.', '西科洛洛语传为通用语。'), GUNS,
           g('B', 'Accessible king; conquered peoples conciliated.', '亲民之王；安抚被征服诸族。'), SLAVE),
        CC(g('C', 'Trade with Livingstone and the Mambari.', '与利文斯通及马姆巴里人通商。'), g('C', 'Ndebele raids; revolts; overthrown in 1864.', '恩德贝莱袭掠；叛乱；1864年被推翻。'), g('C', 'Livingstone; the LMS mission (1860).', '利文斯通；伦敦传道会传教团（1860年）。'), GUNS,
           g('D', 'Leper king\'s purges; succession war.', '麻风国王之清洗；继承之战。'), SLAVE)],
  BMB: [CC(g('C', 'Citemene farming and tribute.', '奇特梅内耕作与贡赋。'), g('B', 'Drove out the Lungu and Mambwe.', '逐伦古与姆安布韦人。'), TRAD, IRONW, g('C', 'Chitimukulu with chiefdoms of royal kin.', '奇蒂穆库卢与王族亲属之酋邦。'), ORDY),
        CC(g('C', 'Tribute; the ivory trade begins.', '贡赋；象牙贸易兴起。'), g('B', 'Conquered the Bisa lands; held off the Ngoni.', '征服比萨之地；抵御恩戈尼人。'), g('C', 'Mwalule royal burial cult; bakabilo.', '姆瓦卢莱王葬崇拜；巴卡比洛。'), IRONW,
           g('C', 'Chiefdoms of royal kin; one king removed.', '王族亲属之酋邦；一王被废。'), SLAVE),
        CC(g('B', 'Ivory and slave trade with the Swahili.', '与斯瓦希里人之象牙与奴隶贸易。'), g('B', 'Defeated the Ngoni; dominated the plateau.', '击败恩戈尼人；称霸高原。'), g('C', 'Livingstone\'s visits (1867, 1872).', '利文斯通来访（1867年、1872年）。'), GUNS,
           g('B', 'Federation of chiefdoms under royal kin.', '王族亲属治下之酋邦联合。'), SLAVE),
        CC(g('B', 'Slave and ivory trade at its height.', '奴隶与象牙贸易鼎盛。'), g('C', 'Raids; no resistance to the Company.', '袭掠；未抵抗公司。'), g('C', 'White Fathers\' missions (1895).', '白衣神父会传教（1895年）。'), GUNS,
           g('D', 'Harsh rule; vacancy (1896–1898).', '严苛统治；空位（1896—1898年）。'), SLAVE)],
  MPZ: [CC(g('C', 'Grain, cattle and raiding.', '谷物、牛与袭掠。'), g('B', 'Zulu-style regiments; subdued Chewa and Nsenga.', '祖鲁式团营；征服切瓦与恩森加人。'), g('C', 'Nc\'wala first-fruits festival.', '恩奎瓦拉初果节。'),
           g('C', 'Shields and stabbing spears; few guns.', '盾牌与短矛；枪械稀少。'), g('C', 'Inkosi with regimental and village heads.', '因科西与团营及村落首领。'), SLAVE),
        CC(g('C', 'Wiese concession; trade with the Portuguese.', '维泽特许；与葡萄牙人通商。'), g('C', 'Over 4,000 warriors defeated (1898).', '逾四千战士战败（1898年）。'), g('C', 'Nc\'wala and the regimental songs.', '恩奎瓦拉与团营之歌。'),
           g('C', 'Shields and spears against machine guns.', '以盾矛对机枪。'), g('C', 'Refused treaties; Nsingu\'s war party.', '拒绝条约；恩辛古之主战派。'), SLAVE)]}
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
for pid_ in NEWP:
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'spans:', [(s['start'], s['end']) for s in sorted(d.spans(pid_), key=lambda x: int(x['start']))],
          'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD)
