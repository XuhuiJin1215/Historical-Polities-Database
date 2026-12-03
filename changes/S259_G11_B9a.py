"""S259 — S3-G11-B9a: Christian Iberia, the western kingdoms, 718–1620 (standards v1.58; S250 screening, batch plan B9,
split by Xuhui on 2026-11-22 into B9a (this batch) and B9b (Barcelona and the Catalan counties, R4)).
Treats the Kingdom of León (P00304, with Asturias), the Kingdom of Navarre (P00333), the Kingdom of Aragon (P00470) and the Kingdom of
Castile (P00486); tests the County of Aragon (C050), the County of Castile and the two Counties of Portugal (C057) and the Kingdom of
Galicia (C059), adding Galicia under García II (1065–1071). Every legacy ruler row checked against the enwiki lists with an independent
source; re-phasing, dated attributes, present-day codes, per-phase measures, events, the flag check (none attested), unions, records,
crosswalk (Cliopatria v0.21, cloned 2026-11-22) and ratings (rubric v2.1). No administrations (W10: none fits; al-Andalus is B10a).
PROPOSED 2026-11-22 (S259); APPLIED 2026-11-22 (S259; Xuhui approved D1–D6 a). Report notes/sessions/2026-11-22-S259-G11-B9a.md. Templates: changes/S258_G11_B8.py, changes/S257_G11_B7.py.

W11 (revised S199): the script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 León 910–924 and 926–929 (C059): 'a' one polity under a recognised head (S184 R4 a): García I (910–914), then Ordoño II, held León
     with Asturian primacy recognised, and Fruela II (Asturias) and Ordoño II (Galicia) ruled as members; Sancho Ordóñez's Galicia (926–929)
     likewise under Alfonso IV (the joint assembly of 927); the sub-kingdoms recorded i5_v3; Fruela II's row for Asturias 910–924 deleted
     | 'b' the partition reading (S170): the Asturian polity ends in 910 and León, Galicia and Asturias are polities 910–924.
  D2 Galicia 1065–1071 (C059): 'a' a polity: García II received Galicia with the County of Portugal "elevated to the rank of kingdom" and
     the parias of Badajoz and Seville in Ferdinand I's division (1065), until his brothers deposed him (1071) | 'b' recorded `defer`
     with the single-ruler question (X1063).
  D3 Castile's start (C057): 'a' c. 951: Fernán González, count from c. 931 but stripped by Ramiro II (944–947), made the county hereditary
     and autonomous with only nominal fealty after Ramiro's death (951) | 'b' 931 with a dependency gap 944–947 | 'c' 1065 (legacy), the
     county recorded i5_v1.
  D4 County of Aragon (C050): 'a' recorded i5_v3: a Frankish march county whose count was installed by Pamplona (820) and restored only on
     accepting Pamplonese suzerainty (844), absorbed in 922 | 'b' a polity 844–922 as a Pamplonese vassal (Ph2 d).
  D5 Navarre after 1512: 'a' the span kept to 1620: the Albret kings kept Lower Navarre with its own estates, laws and coinage (capital
     lost, territory held, §3.3a; Charles V renounced it in 1530) | 'b' end 1512, Lower Navarre recorded.
  D6 Navarre 1135–1157: 'a' a vassal phase (Ph2 d): García Ramírez declared himself Alfonso VII's vassal (May 1135) and held Zaragoza of
     him | 'b' nominal overlordship (I1), one phase 1134–1234.

Run from the repo root:  python changes/S259_G11_B9a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S259')
DATE = '2026-11-22'
W = 'enwiki'
SE = 'reg.south_europe'
CLIO = 'cliopatria'
LEO, NAV, ARA, CAS = 'P00304', 'P00333', 'P00470', 'P00486'
BCN, CARA, CCAS, FRA, COR, UMA, ALMV, ALMH, TOL, POR = 'P00326', 'P00539', 'P00579', 'P00339', 'P00316', 'P00286', 'P00478', 'P00513', 'P00469', 'P00528'
TAG = ('S3-G11-B9a (S259): ', 'S3-G11-B9a（S259）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
KING, QUEEN, COUNT, PRINCE, REGT = 'title.king', 'title.queen', 'title.count_bojue', 'title.prince', 'title.regent_shezheng'
MON, RIV, RGT, EFF = 'monarch', 'rival_claimant', 'regent', 'effective_ruler'

# ------------------------------------------------------------------ sources (2026-11-22)
S = dict(
    BR_LEON=('britannica_leon_asturias', 'Encyclopaedia Britannica, "Battle of Covadonga", "Ferdinand I" (king of Castile and León), "Bermudo III", "García II" (king of Galicia) and "Spain: The rise of Castile and Aragon" (read through search extracts, S259)',
             'https://www.britannica.com/place/Spain/The-rise-of-Castile-and-Aragon',
             'Covadonga occurred in about 720, Pelayo leading the Asturians; Ferdinand\'s Castilians defeated and killed Bermudo III at Tamarón in 1037 and he had himself crowned in León; Ferdinand divided his lands among his three sons (1065): Alfonso VI León, Sancho II Castile, García II Galicia with a portion of Portugal, king of Galicia 1065–1071; the first two dispossessed the third; Alfonso VII divided his kingdom between Sancho III (Castile) and Ferdinand II (León) in 1157.'),
    BR_CAST=('britannica_castile_fernan_gonzalez', 'Encyclopaedia Britannica, "Fernán González", "Castile" and "Sancho III Garcés" (read through search extracts, S259)', 'https://www.britannica.com/biography/Fernan-Gonzalez',
             'The counties were united by Fernán González (died 970), the first count of all Castile; he made the county hereditary in his family and thus secured a measure of autonomy under the kings of León; he defied Ramiro II and established the foundations for the later independence of Castile; Sancho III secured his own acceptance as count when the child Count García was assassinated (1029).'),
    COL_FG=('columbia_fernan_gonzalez', 'Columbia Encyclopedia, 6th ed., "Fernán González" (encyclopedia.com; read through a search extract, S259)', 'https://www.encyclopedia.com/people/history/spanish-and-portuguese-history-biographies/fernan-gonzalez',
            'As count of Burgos from c. 930 he took advantage of Leonese divisions and the war against the Moors to establish the virtual independence of Castile from León; after c. 950 he styled himself count of Castile.'),
    RAH_FG=('rah_dbe_fernan_gonzalez', 'Real Academia de la Historia, Diccionario Biográfico Español, "Fernán González" (dbe.rah.es; read through a search extract, S259)', 'https://dbe.rah.es/biografias/10986/fernan-gonzalez',
            'The legend of the independence of the county and of Fernán González as its first sovereign count is set aside; his great step to the front of Castilian history came in 931, in the dispute between Alfonso IV and Ramiro II for the throne of León.'),
    BR_NAV=('britannica_navarre', 'Encyclopaedia Britannica, "Kingdom of Navarre" and "Navarra" (read through search extracts, S259)', 'https://www.britannica.com/place/Kingdom-of-Navarre',
            'Former independent kingdom, known until the later 12th century as the Kingdom of Pamplona; about 798 Iñigo Arista established himself as an independent ruler; in 1512 Ferdinand II of Aragon occupied the Spanish portion, formally annexed to the Castilian crown in 1515; the French portion remained a separate kingdom until 1589, when it was united with France.'),
    BR_ARA=('britannica_aragon_petronilla', 'Encyclopaedia Britannica, "Kingdom of Aragon", "Petronilla" and "Ramon Berenguer IV" (read through search extracts, S259)', 'https://www.britannica.com/place/Kingdom-of-Aragon',
            'In 1035 Sancho III of Navarre left to his third son, Ramiro I, the small Pyrenean county of Aragon and established it as an independent kingdom; Alfonso I captured Zaragoza in 1118; Petronila was betrothed in 1137 to Ramon Berenguer IV, who assumed the governance of the kingdom, "ruling prince of Aragon from 1137 to 1162" though he never took the title of king; their son Alfonso II (1162–96) united Aragon and Barcelona.'),
    TAC_LEON=('tacitus_leon', 'Ö. Martinsson, Tacitus Historical Atlas, "Asturias, Galicia and León" (tacitus.nu; read with the web fetch tool, S259)', 'https://tacitus.nu/historical-atlas/regents/iberian/leon.htm',
              'Asturias c. 718–910 (Nepociano 842); Galicia 910–924 Ordoño II, 926–929 Sancho Ordóñez, 982–999 Bermudo II, 1065–1072 García II; the kings of León 910–1230 (the page\'s columns pair imperfectly; read for the years).'),
    TAC_CAST=('tacitus_castile', 'Ö. Martinsson, Tacitus Historical Atlas, "Castile" (tacitus.nu; read with the web fetch tool, S259)', 'https://tacitus.nu/historical-atlas/regents/iberian/castile.htm',
              'Counts: Fernán González 930–944 and 945–970, Assur Fernández 944–945, García Fernández 970–995, Sancho García 995–1017, García Sánchez 1017–1029; kings from Fernando I (1035) to Fernando III (1217–1252).'),
    TAC_NAV=('tacitus_navarre', 'Ö. Martinsson, Tacitus Historical Atlas, "Navarre" (tacitus.nu; read with the web fetch tool, S259)', 'https://tacitus.nu/historical-atlas/regents/iberian/navarre.htm',
             'Kings of Pamplona and Navarre from Íñigo Arista (c. 824–851) to Louis II (1610); García III 994–1000 and Sancho III 1000–1035; García II (García Sánchez I) 925–970.'),
    TAC_ARA=('tacitus_aragon', 'Ö. Martinsson, Tacitus Historical Atlas, "Aragon" (tacitus.nu; read with the web fetch tool, S259)', 'https://tacitus.nu/historical-atlas/regents/iberian/aragon.htm',
             'Kings of Aragon: Ramiro I 1035–1063, Sancho 1063–1094, Pedro I 1094–1104, Alfonso I 1104–1134, Ramiro II 1134–1137, Petronilla 1137–1162; Ramon Berenguer IV "prince".'),
    UNESCO_LEON=('unesco_decreta_leon_1188', 'UNESCO Memory of the World Register, "The Decreta of León of 1188 – The oldest documentary manifestation of the European parliamentary system" (registered 2013; read through a search extract, S259)', 'https://en.unesco.org/memoryoftheworld/registry/251',
                 'Based on the Curia Regia held under Alfonso IX of León (1188–1230), with the institutional presence of the common people beside the king, the church and the nobility in higher-level decision making.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
HER_NAV = 'heraldica_navarre_bearn'


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    """A phase; short/long_ = (reason_en, reason_zh) for the Ph5 exceptions (the note opens with it)."""
    n = abs(int(e) - int(s))
    if n < 10:
        r = short or ('a mandatory boundary (Ph2)', '强制分界（Ph2）')
        nen, nzh = f'Short phase: {r[0]}. ' + nen, f'短阶段：{r[1]}。' + nzh
    if n > 150:
        r = long_ or ('no datable turning point in the period', '期间无可确定年代之转折')
        nen, nzh = f'Long phase: {r[0]}. ' + nen, f'长阶段：{r[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

VASSAL = ('a vassal phase (Ph2 d)', '藩属阶段（Ph2 d）')
UNION = ('a personal union (Ph2)', '君合国（Ph2）')

# ------------------------------------------------------------------ 0. vocabulary (QIDs and coordinates from the English Wikipedia API, 2026-11-22; hand points marked)
def g_(x):
    return f'{float(x):g}'
R_API = 'QID and coordinates from the English Wikipedia API (S259)'
for pid_, lat, lon, q in [('place.oviedo', '43.36', '-5.845', 'Q14317'), ('place.leon', '42.60555556', '-5.57', 'Q15699'), ('place.burgos', '42.35', '-3.70666667', 'Q9580'),
                          ('place.pamplona', '42.81666667', '-1.65', 'Q10282'), ('place.jaca', '42.55', '-0.55', 'Q49581'), ('place.zaragoza', '41.65', '-0.88333333', 'Q10305')]:
    d.set_term('places', pid_, lat=g_(lat), lon=g_(lon), wikidata=q, source=W, reason=R_API)
for id_, en, zh, nen, nzh, men, mzh, cc, lat, lon, q in [
        ('place.cangas_de_onis', 'Cangas de Onís', '坎加斯德奥尼斯', 'Seat of Pelagius and the first Asturian kings (c. 718–774)', '佩拉约与最初诸阿斯图里亚斯王之驻地（约718—774年）', 'Cangas de Onís', '坎加斯德奥尼斯', 'ESP', '43.35', '-5.13333333', 'Q225515'),
        ('place.pravia', 'Pravia', '普拉维亚', 'Seat of Silo and Mauregatus (774–791); hand point, the API gives no coordinates', '西罗与毛雷加托之驻地（774—791年）；坐标为手工定点', 'Pravia', '普拉维亚', 'ESP', '43.4931', '-6.1119', 'Q820469'),
        ('place.huesca', 'Huesca', '韦斯卡', 'Capital of Aragon from its conquest (1096) to the taking of Zaragoza (1118)', '自征服（1096年）至取萨拉戈萨（1118年）为阿拉贡都城', 'Huesca', '韦斯卡', 'ESP', '42.13333333', '-0.41666667', 'Q11967'),
        ('place.santiago_de_compostela', 'Santiago de Compostela', '圣地亚哥-德孔波斯特拉', 'The shrine city of St James; seat of the kings of Galicia', '圣雅各圣地之城；加利西亚诸王之驻地', 'Santiago de Compostela', '圣地亚哥-德孔波斯特拉', 'ESP', '42.87777778', '-8.54444444', 'Q14314'),
        ('place.saint_palais', 'Saint-Palais', '圣帕莱', 'Seat of the chancery and estates of Lower Navarre after 1512 (Saint-Jean-Pied-de-Port to about 1528)', '1512年后下纳瓦拉文书院与等级会议之驻地（约1528年前在圣让-皮耶德波尔）', 'Saint-Palais', '圣帕莱', 'FRA', '43.3292', '-1.0325', 'Q266826')]:
    d.add_term('places', id=id_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=cc, lat=g_(lat), lon=g_(lon), wikidata=q, source=W)
for id_, en, zh, parent, nen, nzh, lvl, iso, glot, q in [
        ('lang.basque', 'Basque', '巴斯克语', '', 'Isolate; the language of most of Navarre and of the Basque lands', '孤立语言；纳瓦拉大部与巴斯克地区之语言', 'language', 'eus', 'basq1248', 'Q8752'),
        ('lang.asturleonese', 'Astur-Leonese', '阿斯图里亚斯-莱昂语', 'lang.romance', 'The Romance of Asturias and León (Old Leonese)', '阿斯图里亚斯与莱昂之罗曼语（古莱昂语）', 'language', 'ast', 'astu1245', 'Q35390'),
        ('lang.galician_portuguese', 'Galician-Portuguese', '加利西亚-葡萄牙语', 'lang.romance', 'The medieval Romance of Galicia and northern Portugal, ancestor of Galician and Portuguese', '加利西亚与葡萄牙北部之中世纪罗曼语，加利西亚语与葡萄牙语之祖', 'stage', '', '', 'Q1072111'),
        ('lang.navarro_aragonese', 'Navarro-Aragonese', '纳瓦拉-阿拉贡语', 'lang.romance', 'The medieval Romance of Navarre and Aragon, the language of the Fuero General de Navarra', '纳瓦拉与阿拉贡之中世纪罗曼语，《纳瓦拉通用法典》之语言', 'stage', '', '', 'Q2736184'),
        ('lang.old_spanish', 'Old Spanish', '古西班牙语', 'lang.romance', 'Old Castilian, the medieval stage of Spanish', '古卡斯蒂利亚语，西班牙语之中世纪阶段', 'stage', 'osp', '', 'Q1088025')]:
    d.add_term('languages', id=id_, en=en, zh=zh, parent=parent, note_en=nen, note_zh=nzh, level=lvl, iso639_3=iso, glottocode=glot, wikidata=q, source=W)

# ------------------------------------------------------------------ 1. polities and spans (names, enwiki and Wikidata checked against the API: article titles, not redirects)
ADD_TIER = ' Evidence tier A (I4 v1.24): first contemporary record '
ADD_TIER_ZH = '证据等级A（I4 v1.24）：最早同时代记载为'
# ---- León (with Asturias; D1 a)
d.set_polity(LEO, source=W + ';' + BR_LEON, enwiki='Kingdom of León', wikidata='Q175276', present_day_codes='ESP;PRT')
d.set_span(LEO, 1, start_precision='circa', end_precision='exact', certainty='probable', source=W + ';' + BR_LEON,
           note_en=TAG[0] + ('The Astur-Leonese kingdom, from Pelagius\' revolt against the Muslim governor of Gijón and Covadonga (718 or 722; Britannica: about 720). '
                             'Elective among the descendants of Pelagius and Peter of Cantabria, hereditary from Ramiro I (842); seats at Cangas de Onís, Pravia and '
                             'Oviedo. Alfonso III was deposed by his sons (910): García I took León with "Asturian primacy recognised", Ordoño II held Galicia and '
                             'Fruela II Asturias under him, and Ordoño and then Fruela succeeded to the whole (914, 924), so the kingdom is one polity under a '
                             'recognised head with the sub-kingdoms as members (S184 R4 a; D1 a; under D1 b the partition reading of S170 would end it in 910); '
                             'likewise Sancho Ordóñez\'s Galicia under Alfonso IV (926–929). Ferdinand I of Castile won León at Tamarón in right of his wife Sancha, '
                             'Bermudo III\'s sister (1037), a change of house (§3.2); his division (1065) gave León to Alfonso VI and split Galicia off (P02137). '
                             'Personal unions with Castile 1037–1065 and 1072–1157. Ends with Ferdinand III\'s accession after Alfonso IX\'s daughters renounced '
                             'their claim (Treaty of Benavente, 11 December 1230), the definitive union with Castile (R1).' + ADD_TIER +
                             'the late 8th century (the charter of Silo, 775; the Asturian chronicles of the 880s).'),
           note_zh=TAG[1] + ('阿斯图里亚斯—莱昂王国，自佩拉约起事反抗希洪之穆斯林总督与科瓦东加之战（718或722年；大英百科：约720年）起算。于佩拉约与坎塔布里亚之彼得后裔中推选，'
                             '自拉米罗一世（842年）起世袭；先后驻坎加斯德奥尼斯、普拉维亚与奥维耶多。阿方索三世为诸子所废（910年）：加西亚一世取莱昂，“阿斯图里亚斯之首要地位仍获承认”，'
                             '奥尔多尼奥二世与弗鲁埃拉二世分领加利西亚与阿斯图里亚斯而居其下，其后奥尔多尼奥与弗鲁埃拉相继承袭全国（914年、924年），故为有公认首领之一政体，诸分国为其成员'
                             '（S184 R4 a；D1 a；依D1 b则按S170分国之读法于910年终止）；阿方索四世治下桑乔·奥多尼斯之加利西亚（926—929年）亦同。卡斯蒂利亚之斐迪南一世凭其妻、贝尔穆多三世之姊桑查之权'
                             '于塔马龙之战取得莱昂（1037年），为王室更替（§3.2）；其分国（1065年）以莱昂予阿方索六世并分出加利西亚（P02137）。1037—1065年与1072—1157年与卡斯蒂利亚为君合国。'
                             '1230年12月11日贝纳文特条约，阿方索九世之女放弃权利，斐迪南三世即位，与卡斯蒂利亚永久合并而止（R1）。' + ADD_TIER_ZH + '8世纪后期（西罗特许状，775年；880年代之阿斯图里亚斯编年史）。'))
# ---- Castile (D3 a: start c. 951)
d.set_polity(CAS, source=W + ';' + BR_CAST, enwiki='Kingdom of Castile', wikidata='Q179293', present_day_codes='ESP', founder_en='Fernán González', founder_zh='费尔南·冈萨雷斯')
d.set_span(CAS, 1, start='951', start_precision='circa', end_precision='exact', certainty='probable', source=W + ';' + BR_CAST + ';' + COL_FG + ';' + RAH_FG,
           note_en=TAG[0] + ('S250 C057. The County of Castile, a march of the Asturian and Leonese kings whose counts they appointed and removed, was reunited by '
                             'Fernán González, count of Castile and Burgos before 931 and of Álava from 931; Ramiro II stripped him of it (944–947: Ansur Fernández for '
                             'the king\'s son Sancho). After Ramiro\'s death (951) he played the Leonese claimants against each other and "slowly solidified a position '
                             'of autonomy, with only nominal fealty due to León" (enwiki); he "made the new county hereditary in his family" (Britannica), "after '
                             'c. 950 he styled himself count of Castile" (Columbia), and his son García Fernández succeeded him (970): counted from c. 951 (D3 a; '
                             'under D3 b from 931 with a gap 944–947, under D3 c from 1065 with the county recorded). The heiress Muniadona\'s husband Sancho III of '
                             'Pamplona governed it (1029–1035, a personal union) for their son Ferdinand, who won León (1037) and was the first to take the royal title '
                             'with Castile; a kingdom for Sancho II from 1065 (v1.19: a phase). Personal unions with León 1037–1065 and 1072–1157. Ends with the '
                             'definitive union with León under Ferdinand III (1230, R1). Nominal start: 931 (Fernán González\'s rule over the reunited counties).'
                             + ADD_TIER + 'the 10th century (the counts\' charters at Arlanza and Cardeña; Ibn Hayyan\'s Muqtabis on the Beni Mamaduna).'),
           note_zh=TAG[1] + ('S250 C057。卡斯蒂利亚伯国本为阿斯图里亚斯与莱昂诸王之边区，伯爵由国王任免；费尔南·冈萨雷斯于931年前为卡斯蒂利亚与布尔戈斯伯爵，931年起兼领阿拉瓦，'
                             '重归统一；拉米罗二世褫夺其伯国（944—947年：安苏尔·费尔南德斯为国王之子桑乔代管）。拉米罗卒（951年）后，其利用莱昂诸争位者相互制衡，“逐步确立自治地位，'
                             '对莱昂仅存名义上之效忠”（英文维基）；其“使新伯国在其家族中世袭”（大英百科），“约950年后自称卡斯蒂利亚伯爵”（哥伦比亚百科），其子加西亚·费尔南德斯继位（970年）：'
                             '自约951年起算（D3 a；依D3 b则自931年起算并于944—947年中断，依D3 c则自1065年起算而伯国另记）。女继承人穆尼亚多娜之夫潘普洛纳之桑乔三世为其子斐迪南代治'
                             '（1029—1035年，君合国）；斐迪南取得莱昂（1037年），首以王号兼领卡斯蒂利亚；1065年起为桑乔二世之王国（v1.19：阶段）。1037—1065年与1072—1157年与莱昂为君合国。'
                             '1230年斐迪南三世时与莱昂永久合并而止（R1）。名义起始：931年（费尔南·冈萨雷斯统治重归统一之诸伯国）。'
                             + ADD_TIER_ZH + '10世纪（阿兰萨与卡德尼亚之伯爵特许状；伊本·哈扬《穆格塔比斯》所记之穆尼亚多娜后裔）。'))
# ---- Navarre (D5 a: to 1620)
d.set_polity(NAV, source=W + ';' + BR_NAV, enwiki='Kingdom of Navarre', wikidata='Q200262', present_day_codes='ESP;FRA')
d.set_span(NAV, 1, start_precision='circa', end_precision='exact', certainty='probable', source=W + ';' + BR_NAV + ';' + HER_NAV,
           note_en=TAG[0] + ('The Kingdom of Pamplona, from Íñigo Arista, elected or declared ruler after the second battle of Roncevaux (824) with the help of the '
                             'Banu Qasi (Britannica dates his rise to about 798; the emirs counted the early kings as rebellious vassals, I1). The Jiménez house was '
                             'enthroned in 905; Sancho III (1000/1004–1035) held hegemony over Christian Spain and ruled Castile (1029–1035). Personal unions with '
                             'Aragon (1076–1134), Champagne (1234–1284), France (1284–1328) and Aragon again under John II (1458–1479); García Ramírez was Alfonso VII\'s '
                             'vassal (1135–1157, D6 a); "King of Navarre" from Sancho VI (1162). Ferdinand II of Aragon conquered Upper Navarre with Pamplona (1512; '
                             'Britannica: annexed to Castile 1515); the Albret kings kept Lower Navarre, a sovereign kingdom with its own estates and laws, which '
                             'Charles V renounced (1530): capital lost, territory held (§3.3a; D5 a, under D5 b the polity would end in 1512). Henry III became king '
                             'of France (1589); ends when Louis XIII united Navarre and Béarn to the crown (edict of October 1620).' + ADD_TIER +
                             'the 9th century (Eulogius of Córdoba\'s letter of 851; the Roda Codex genealogies, 10th century).'),
           note_zh=TAG[1] + ('潘普洛纳王国，自伊尼戈·阿里斯塔于第二次隆塞斯瓦列斯之战（824年）后借巴努·卡西之助被推举或自立为统治者起算（大英百科定其崛起于约798年；诸埃米尔视早期诸王为'
                             '时叛时服之藩属，I1）。希梅内斯家族于905年即位；桑乔三世（1000/1004—1035年）称霸基督教西班牙并统治卡斯蒂利亚（1029—1035年）。与阿拉贡（1076—1134年）、香槟'
                             '（1234—1284年）、法兰西（1284—1328年）及胡安二世时之阿拉贡（1458—1479年）为君合国；加西亚·拉米雷斯为阿方索七世之藩属（1135—1157年，D6 a）；自桑乔六世（1162年）'
                             '称“纳瓦拉国王”。阿拉贡之斐迪南二世征服上纳瓦拉及潘普洛纳（1512年；大英百科：1515年并入卡斯蒂利亚）；阿尔布雷诸王保有下纳瓦拉，为有自身等级会议与法律之主权王国，'
                             '查理五世于1530年放弃之：失首都而保有领土（§3.3a；D5 a，依D5 b则终于1512年）。亨利三世即位为法王（1589年）；1620年10月路易十三敕令将纳瓦拉与贝阿恩并入王室而止。'
                             + ADD_TIER_ZH + '9世纪（科尔多瓦之欧洛吉乌斯851年书信；10世纪罗达抄本之谱系）。'))
d.add_name(NAV, 'official', 'Kingdom of Pamplona', '潘普洛纳王国', start=824, end=1162, source=W + ';' + BR_NAV,
           note_en='The kingdom\'s name until Sancho VI styled himself King of Navarre (1162); "Navarre" in use from the late 10th century', note_zh='桑乔六世自称纳瓦拉国王（1162年）前之国名；“纳瓦拉”之称10世纪后期已见使用')
# ---- Aragon
d.set_polity(ARA, source=W + ';' + BR_ARA, enwiki='Kingdom of Aragon', wikidata='Q199442', present_day_codes='ESP')
d.set_span(ARA, 1, start_precision='exact', end_precision='exact', certainty='certain', source=W + ';' + BR_ARA,
           note_en=TAG[0] + ('From the division of Sancho III\'s realm (1035), when Ramiro I received the county of Aragon (Britannica: "established it as an '
                             'independent kingdom"); he styled himself only Sancho\'s son and held it at first as steward under his brother García III, whose overlordship '
                             'was nominal by the 1040s (Ramiro attacked Navarre at Tafalla, 1043, and took Sobrarbe and Ribagorza, 1044; I1). Kings of Aragon and Pamplona '
                             '1076–1134 (a personal union); Alfonso I took Zaragoza (1118). Ramiro II betrothed his daughter Petronilla to Ramon Berenguer IV of '
                             'Barcelona and withdrew (1137); Ramon ruled as prince of Aragon (a personal union with Barcelona). Ends when their son Alfonso II inherited '
                             'both realms (1162; Petronilla formally abdicated in 1164), the Crown of Aragon (P00539).' + ADD_TIER + '1035 (Ramiro I\'s charters and wills).'),
           note_zh=TAG[1] + ('自桑乔三世分国（1035年）拉米罗一世领阿拉贡伯国起算（大英百科：“立为独立王国”）；其仅自称桑乔之子，初以管领人身份居其兄加西亚三世之下，至1040年代该宗主权已为名义'
                             '（拉米罗于1043年攻纳瓦拉之塔法利亚，1044年取索夫拉韦与里瓦戈萨；I1）。1076—1134年为阿拉贡与潘普洛纳国王（君合国）；阿方索一世取萨拉戈萨（1118年）。拉米罗二世将其女'
                             '佩特罗尼拉许配巴塞罗那之拉蒙·贝伦格尔四世后退隐（1137年）；拉蒙以阿拉贡亲王身份统治（与巴塞罗那为君合国）。1162年二人之子阿方索二世兼承两国（佩特罗尼拉于1164年'
                             '正式逊位），为阿拉贡联合王国（P00539）而止。' + ADD_TIER_ZH + '1035年（拉米罗一世之特许状与遗嘱）。'))

# ---- the add (C059, D2 a): the Kingdom of Galicia under García II
def add(fields, spans, phases, src, why):
    return d.add_polity(fields={'lineage_id': '', 'region_id': SE, 'evidence_tier': 'A', **fields},
                        spans=spans, phases=phases, ratings={}, source=src, reason_en=TAG[0] + why)
GAL = add({'name_en': 'Kingdom of Galicia', 'name_zh': '加利西亚王国', 'qualifier_en': 'García II', 'qualifier_zh': '加西亚二世', 'present_day_codes': 'ESP;PRT',
           'founder_en': 'García II', 'founder_zh': '加西亚二世', 'enwiki': '', 'wikidata': ''},
          [{'start': 1065, 'end': 1071, 'start_precision': 'exact', 'end_precision': 'exact', 'certainty': 'certain', 'source': W + ';' + BR_LEON,
            'note_en': TAG[0] + ('S250 C059, D2 a. In Ferdinand I\'s division of his realms among his sons (December 1065) García II, the youngest, received the county of '
                                 'Galicia "elevated to the rank of kingdom", extending to the Mondego with the County of Portugal, and the parias of the taifas of Badajoz and '
                                 'Seville (Britannica: king of Galicia 1065–1071). He reorganised the sees of Braga, Lamego and Tui and defeated and killed the rebel count of '
                                 'Portugal, Nuno Mendes, at Pedroso (1071), styling himself king of Galicia and Portugal. Ends when Alfonso VI invaded Galicia (May–June 1071) '
                                 'and Sancho II defeated García near Santarém (1071); his brothers held the kingdom jointly, then Alfonso alone. Under D2 b the kingdom '
                                 'would be recorded with the single-ruler question. No enwiki of its own: "Kingdom of Galicia" covers the kingdom from 409 to 1833.'
                                 + ADD_TIER + '1065 (García\'s charters, from his settlement with the bishop of Mondoñedo, 1064).'),
            'note_zh': TAG[1] + ('S250 C059，D2 a。斐迪南一世于1065年12月分其诸国予诸子，幼子加西亚二世得加利西亚伯国，“升为王国”，南至蒙德古河并含葡萄牙伯国，另得巴达霍斯与塞维利亚泰法之贡金'
                                 '（大英百科：1065—1071年为加利西亚国王）。其整顿布拉加、拉梅古与图伊诸主教区，并于佩德罗索击杀叛乱之葡萄牙伯爵努诺·门德斯（1071年），自称加利西亚与葡萄牙国王。'
                                 '1071年5—6月阿方索六世入侵加利西亚，桑乔二世于圣塔伦附近击败加西亚而止；其兄弟先共领王国，后归阿方索独有。依D2 b则王国另记，待单一统治者问题定夺。无单独英文维基条目：'
                                 '“Kingdom of Galicia”涵盖409—1833年之王国。' + ADD_TIER_ZH + '1065年（加西亚之特许状，始于1064年与蒙多涅多主教之协议）。')}],
          [P(1065, 1071, 'García II', '加西亚二世',
             'From Ferdinand I\'s division (1065): the parias of Badajoz and Seville, the restored sees, the murder of the bishop of Santiago (1069) and the battle of Pedroso (1071), until Alfonso VI and Sancho II deposed García (1071).',
             '自斐迪南一世分国（1065年）起：巴达霍斯与塞维利亚之贡金，复设诸主教区，圣地亚哥主教遇刺（1069年），佩德罗索之战（1071年），至阿方索六世与桑乔二世废加西亚（1071年）止。',
             short=('the whole span of a short-lived kingdom (Ph2)', '短命王国之全部时段（Ph2）'))],
          W + ';' + BR_LEON, 'Kingdom of Galicia under García II, 1065–1071 (S250 C059, D2 a)')
assert GAL == 'P02137', GAL

# ------------------------------------------------------------------ 2. rulers deleted (D1 a)
d.delete_ruler('R005574', reason='Fruela II as king of Asturias 910–924: a sub-king under the recognised head of the kingdom (García I, then Ordoño II); recorded with the sub-kingdoms (D1 a, S184 R4 a); his reign over the whole, 924–925, is R006779', source=W + ';' + TAC_LEON)

# ------------------------------------------------------------------ 3. re-phasing (§1a; Ph2 b at the ruling houses as the enwiki lists group them, Ph2 at the personal unions, Ph3 elsewhere)
PH = {}
PH[LEO] = d.rephase(LEO, [
    P(718, 791, 'Pelagius and the first kings', '佩拉约与最初诸王',
      'From Pelagius\' revolt and Covadonga (c. 718): Favila, Alfonso I\'s raids that emptied the Duero valley, Fruela I, Aurelius, Silo at Pravia, Mauregatus and Bermudo I, until Bermudo\'s abdication (791).',
      '自佩拉约起事与科瓦东加之战（约718年）起：法维拉，阿方索一世之袭掠使杜埃罗河谷荒芜，弗鲁埃拉一世，奥雷利奥，驻普拉维亚之西罗，毛雷加托与贝尔穆多一世，至贝尔穆多退位（791年）止。'),
    P(791, 866, 'Alfonso II to Ordoño I', '阿方索二世至奥尔多尼奥一世',
      'From Alfonso II\'s accession (791): the court at Oviedo on the Toledan model, the discovery of the tomb of St James, Nepotian\'s usurpation and Ramiro I (842), the Viking raids, Ordoño I\'s resettlement of León and Astorga, until his death (866).',
      '自阿方索二世即位（791年）起：仿托莱多之奥维耶多宫廷，发现圣雅各之墓，内波西亚诺篡位与拉米罗一世（842年），维京人侵袭，奥尔多尼奥一世重建莱昂与阿斯托加，至其卒（866年）止。'),
    P(866, 910, 'Alfonso III', '阿方索三世',
      'From Alfonso III\'s accession (866): Porto (868) and Coimbra (878), the victory of Polvoraria (878), the resettlement of Zamora (893) and the line of the Duero, the Asturian chronicles, until his sons deposed him (910).',
      '自阿方索三世即位（866年）起：波尔图（868年）与科英布拉（878年），波尔沃拉里亚之胜（878年），重建萨莫拉（893年）与杜埃罗河防线，阿斯图里亚斯编年史，至诸子废之（910年）止。'),
    P(910, 951, 'The seat at León to Ramiro II', '迁驻莱昂至拉米罗二世',
      'From the deposition of Alfonso III (910): García I at León with his brothers as sub-kings in Galicia and Asturias, Ordoño II (914) and Valdejunquera (920), the succession wars of 925–932, Ramiro II and the victory of Simancas (939), until his death (951).',
      '自废阿方索三世（910年）起：加西亚一世驻莱昂，其兄弟为加利西亚与阿斯图里亚斯之分国王，奥尔多尼奥二世（914年）与巴尔德洪克拉之战（920年），925—932年之继承战争，拉米罗二世与西曼卡斯之胜（939年），至其卒（951年）止。'),
    P(951, 1037, 'Civil wars and Almanzor', '内战与曼苏尔',
      'From Ramiro II\'s death (951): Ordoño III, Sancho I and Ordoño IV, Elvira Ramírez\'s regency, Bermudo II and Almanzor\'s campaigns (León, 988; Santiago, 997), Alfonso V and the Fuero de León (1017), Bermudo III and Sancho III\'s occupation of León (1034), until Tamarón (1037).',
      '自拉米罗二世卒（951年）起：奥尔多尼奥三世、桑乔一世与奥尔多尼奥四世，埃尔薇拉·拉米雷斯摄政，贝尔穆多二世与曼苏尔之征伐（莱昂，988年；圣地亚哥，997年），阿方索五世与《莱昂法典》（1017年），贝尔穆多三世与桑乔三世占据莱昂（1034年），至塔马龙之战（1037年）止。'),
    P(1037, 1065, 'Ferdinand I', '斐迪南一世',
      'From Tamarón (1037), when Ferdinand I of Castile won León in his wife\'s right (Ph2 b, the Jiménez house; a personal union with Castile): his coronation (1038), Atapuerca (1054), the parias of the taifas, Viseu and Coimbra (1064), until his death and division (1065).',
      '自塔马龙之战（1037年）卡斯蒂利亚之斐迪南一世凭其妻之权取得莱昂（Ph2 b，希梅内斯家族；与卡斯蒂利亚为君合国）起：加冕（1038年），阿塔普埃尔卡之战（1054年），诸泰法之贡金，维塞乌与科英布拉（1064年），至其卒并分国（1065年）止。'),
    P(1065, 1072, 'Alfonso VI\'s first reign', '阿方索六世第一次在位',
      'From Ferdinand I\'s division (1065): León without Galicia, the war of the brothers (Llantada, 1068), the deposition of García II (1071), until Golpejera and Sancho II\'s coronation at León (January 1072).',
      '自斐迪南一世分国（1065年）起：失加利西亚之莱昂，兄弟之战（兰塔达，1068年），废加西亚二世（1071年），至戈尔佩赫拉之战与桑乔二世于莱昂加冕（1072年1月）止。',
      short=('a mandatory boundary (Ph2: the division of 1065 and the union of 1072)', '强制分界（Ph2：1065年分国与1072年联合）')),
    P(1072, 1126, 'Alfonso VI and Urraca', '阿方索六世与乌拉卡',
      'From the union with Castile (1072): Sancho II\'s murder at Zamora, Alfonso VI\'s conquest of Toledo (1085), Sagrajas (1086) and Uclés (1108), the title of emperor, Urraca\'s marriage to Alfonso I of Aragon and the civil wars, until her death (1126).',
      '自与卡斯蒂利亚联合（1072年）起：桑乔二世于萨莫拉遇刺，阿方索六世征服托莱多（1085年），萨格拉哈斯（1086年）与乌克莱斯（1108年）之战，皇帝称号，乌拉卡嫁阿拉贡之阿方索一世与内战，至其卒（1126年）止。'),
    P(1126, 1157, 'Alfonso VII the Emperor', '皇帝阿方索七世',
      'From Alfonso VII\'s accession (1126; Ph2 b, the house of Burgundy): his imperial coronation at León (1135), the homage of Navarre, Barcelona and Toulouse, Portugal\'s independence (1143), Almería (1147), until his death and division (1157).',
      '自阿方索七世即位（1126年；Ph2 b，勃艮第家族）起：于莱昂加冕为皇帝（1135年），纳瓦拉、巴塞罗那与图卢兹称臣，葡萄牙独立（1143年），阿尔梅里亚（1147年），至其卒并分国（1157年）止。'),
    P(1157, 1230, 'Ferdinand II and Alfonso IX', '斐迪南二世与阿方索九世',
      'From Alfonso VII\'s division (1157): Ferdinand II\'s wars with Castile and Portugal, the military orders, Alfonso IX\'s Cortes of León (1188), the conquests of Cáceres, Mérida and Badajoz (1227–1230), until the union with Castile under Ferdinand III (1230).',
      '自阿方索七世分国（1157年）起：斐迪南二世与卡斯蒂利亚及葡萄牙之战，骑士团，阿方索九世之莱昂议会（1188年），征服卡塞雷斯、梅里达与巴达霍斯（1227—1230年），至斐迪南三世时与卡斯蒂利亚联合（1230年）止。')],
    source=W + ';' + BR_LEON)
PH[CAS] = d.rephase(CAS, [
    P(951, 1029, 'The hereditary counts', '世袭诸伯爵',
      'From Ramiro II\'s death (951): Fernán González between the Leonese claimants and Pamplona, García Fernández (970) and the charter of Castrojeriz (974), Sancho García\'s fueros and his war with Almanzor (Cervera, 1000), the child García Sánchez, until his murder at León (1029).',
      '自拉米罗二世卒（951年）起：费尔南·冈萨雷斯周旋于莱昂诸争位者与潘普洛纳之间，加西亚·费尔南德斯（970年）与卡斯特罗赫里斯特许状（974年），桑乔·加西亚之法典及其与曼苏尔之战（塞韦拉，1000年），幼主加西亚·桑切斯，至其于莱昂遇刺（1029年）止。'),
    P(1029, 1037, 'Sancho III and Count Ferdinand', '桑乔三世与斐迪南伯爵',
      'From García Sánchez\'s murder (1029): Sancho III of Pamplona governed Castile in his wife Muniadona\'s right with their son Ferdinand as count (a personal union with Navarre to 1035), until Ferdinand won León at Tamarón (1037).',
      '自加西亚·桑切斯遇刺（1029年）起：潘普洛纳之桑乔三世凭其妻穆尼亚多娜之权治卡斯蒂利亚，以其子斐迪南为伯爵（至1035年与纳瓦拉为君合国），至斐迪南于塔马龙之战取得莱昂（1037年）止。',
      short=('a mandatory boundary (Ph2 b: the Jiménez house)', '强制分界（Ph2 b：希梅内斯家族）')),
    P(1037, 1065, 'Ferdinand I, king of León and Castile', '莱昂与卡斯蒂利亚国王斐迪南一世',
      'From Tamarón (1037): Castile in personal union with León, Atapuerca (1054) and the lands won from Navarre, the parias, until Ferdinand\'s division (1065).',
      '自塔马龙之战（1037年）起：卡斯蒂利亚与莱昂为君合国，阿塔普埃尔卡之战（1054年）与得自纳瓦拉之地，诸泰法之贡金，至斐迪南分国（1065年）止。'),
    P(1065, 1072, 'Sancho II', '桑乔二世',
      'From Ferdinand I\'s division (1065): the war of the three Sanchos (1067), Llantada (1068) and Golpejera (1072), with Rodrigo Díaz as his alférez, until Sancho\'s coronation at León (January 1072).',
      '自斐迪南一世分国（1065年）起：三桑乔之战（1067年），兰塔达（1068年）与戈尔佩赫拉（1072年）之战，以罗德里戈·迪亚斯为掌旗官，至桑乔于莱昂加冕（1072年1月）止。',
      short=('a mandatory boundary (Ph2: the division of 1065 and the union of 1072)', '强制分界（Ph2：1065年分国与1072年联合）')),
    P(1072, 1126, 'Alfonso VI and Urraca', '阿方索六世与乌拉卡',
      'From the union with León (1072): the kingdom of Toledo (1085), Sagrajas (1086), the Cid\'s Valencia, Uclés (1108), Urraca and the Aragonese war, until her death (1126).',
      '自与莱昂联合（1072年）起：托莱多王国（1085年），萨格拉哈斯之战（1086年），熙德之巴伦西亚，乌克莱斯之战（1108年），乌拉卡与对阿拉贡之战，至其卒（1126年）止。'),
    P(1126, 1157, 'Alfonso VII', '阿方索七世',
      'From Alfonso VII\'s accession (1126; Ph2 b, the house of Burgundy): the empire (1135), the translators of Toledo, Calatrava and Almería (1147), until his division (1157).',
      '自阿方索七世即位（1126年；Ph2 b，勃艮第家族）起：帝国（1135年），托莱多翻译家，卡拉特拉瓦与阿尔梅里亚（1147年），至其分国（1157年）止。'),
    P(1157, 1230, 'Sancho III to Ferdinand III', '桑乔三世至斐迪南三世',
      'From Alfonso VII\'s division (1157): Alfonso VIII\'s minority and the Lara regency, Cuenca (1177), Alarcos (1195), Las Navas de Tolosa (1212), Henry I, Berengaria and Ferdinand III, until the union with León (1230).',
      '自阿方索七世分国（1157年）起：阿方索八世幼冲与拉腊家族摄政，昆卡（1177年），阿拉尔科斯（1195年），拉斯纳瓦斯德托洛萨（1212年），恩里克一世、贝伦格拉与斐迪南三世，至与莱昂联合（1230年）止。')],
    source=W + ';' + BR_CAST)
PH[NAV] = d.rephase(NAV, [
    P(824, 905, 'The Íñiguez kings of Pamplona', '伊尼格斯家族之潘普洛纳诸王',
      'From Íñigo Arista\'s rise (c. 824): the alliance with the Banu Qasi, the Cordoban campaigns, García Íñiguez and Fortún Garcés, until a coalition of neighbours enthroned Sancho Garcés (905).',
      '自伊尼戈·阿里斯塔崛起（约824年）起：与巴努·卡西结盟，科尔多瓦之征伐，加西亚·伊尼格斯与福尔图恩·加尔塞斯，至邻邦联盟拥立桑乔·加尔塞斯（905年）止。'),
    P(905, 1000, 'The early Jiménez kings', '早期希梅内斯诸王',
      'From Sancho I\'s accession (905): Nájera and La Rioja, Valdejunquera (920), Aragon joined to the crown (922), Jimeno Garcés and Queen Toda, García Sánchez I, Sancho II and Almanzor, until García Sánchez II\'s death (c. 1000).',
      '自桑乔一世即位（905年）起：纳赫拉与拉里奥哈，巴尔德洪克拉之战（920年），阿拉贡并入王国（922年），希梅诺·加尔塞斯与托达王后，加西亚·桑切斯一世，桑乔二世与曼苏尔，至加西亚·桑切斯二世卒（约1000年）止。'),
    P(1000, 1035, 'Sancho III the Great', '桑乔三世大王',
      'From Sancho III\'s accession (1000/1004): Ribagorza and Sobrarbe, the rule of Castile (1029), the occupation of León (1034) and his hegemony as "king of the Spains", until his death and division (1035).',
      '自桑乔三世即位（1000/1004年）起：里瓦戈萨与索夫拉韦，统治卡斯蒂利亚（1029年），占据莱昂（1034年），称霸为“诸西班牙之王”，至其卒并分国（1035年）止。'),
    P(1035, 1076, 'García III and Sancho IV', '加西亚三世与桑乔四世',
      'From the division of 1035: García III at Nájera, Calahorra (1045) and Atapuerca (1054), Sancho IV and the parias of Zaragoza, until his murder at Peñalén (1076).',
      '自1035年分国起：加西亚三世驻纳赫拉，卡拉奥拉（1045年）与阿塔普埃尔卡之战（1054年），桑乔四世与萨拉戈萨之贡金，至其于佩尼亚伦遇害（1076年）止。'),
    P(1076, 1134, 'The kings of Aragon and Pamplona', '阿拉贡与潘普洛纳诸王',
      'From the election of Sancho Ramírez (1076; a personal union with Aragon, La Rioja lost to Castile): Peter I, Alfonso I the Battler, Tudela (1119), until Alfonso\'s death after Fraga (1134).',
      '自推举桑乔·拉米雷斯（1076年；与阿拉贡为君合国，拉里奥哈失于卡斯蒂利亚）起：佩德罗一世，“战士”阿方索一世，图德拉（1119年），至阿方索于弗拉加之败后卒（1134年）止。', ),
    P(1134, 1157, 'García Ramírez the Restorer', '复国者加西亚·拉米雷斯',
      'From the Navarrese nobles\' election of García Ramírez (1134): the pact of Vadoluengo with Ramiro II, his homage to Alfonso VII (May 1135) and Zaragoza held of him, the wars with Aragon, Sancho VI (1150), until Alfonso VII\'s death (1157).',
      '自纳瓦拉贵族推举加西亚·拉米雷斯（1134年）起：与拉米罗二世之瓦多卢恩戈协定，向阿方索七世称臣（1135年5月）并受封萨拉戈萨，与阿拉贡之战，桑乔六世（1150年），至阿方索七世卒（1157年）止。'),
    P(1157, 1234, 'Sancho VI and Sancho VII', '桑乔六世与桑乔七世',
      'From Alfonso VII\'s death (1157): Sancho VI as King of Navarre (1162) and his fueros, the loss of Álava and Gipuzkoa (1200), Sancho VII at Las Navas de Tolosa (1212), until his death (1234).',
      '自阿方索七世卒（1157年）起：桑乔六世称纳瓦拉国王（1162年）及其法典，失阿拉瓦与吉普斯夸（1200年），桑乔七世与拉斯纳瓦斯德托洛萨之战（1212年），至其卒（1234年）止。'),
    P(1234, 1284, 'The house of Champagne', '香槟家族',
      'From Theobald I\'s accession (1234; a personal union with Champagne): the Fuero General, Theobald II\'s crusade, Henry I, the infant Joan I and the regencies of Blanche of Artois and Philip III of France, the Navarrería war (1276), until Joan\'s marriage to the future Philip IV (1284).',
      '自蒂博一世即位（1234年；与香槟为君合国）起：《纳瓦拉通用法典》，蒂博二世之十字军，恩里克一世，幼主胡安娜一世与阿图瓦的布兰奇及法王腓力三世之摄政，纳瓦雷里亚之战（1276年），至胡安娜嫁未来之腓力四世（1284年）止。'),
    P(1284, 1328, 'Under the kings of France', '法兰西诸王治下',
      'From Joan I\'s marriage to Philip IV (1284; a personal union with France): government by French governors, Louis I, John I, Philip II and Charles I, until the Navarrese assembly invited Joan II (1328).',
      '自胡安娜一世嫁腓力四世（1284年；与法兰西为君合国）起：由法国总督治理，路易一世、约翰一世、腓力二世与查理一世，至纳瓦拉议会迎立胡安娜二世（1328年）止。'),
    P(1328, 1425, 'The house of Évreux', '埃夫勒家族',
      'From Joan II\'s accession (1328): Philip III, Charles II the Bad in the Hundred Years\' War, the Black Death, Charles III the Noble, the palace of Olite and the Privilege of Union of Pamplona (1423), until his death (1425).',
      '自胡安娜二世即位（1328年）起：腓力三世，“恶人”查理二世参与百年战争，黑死病，“贵人”查理三世，奥利特宫与潘普洛纳联合特权（1423年），至其卒（1425年）止。'),
    P(1425, 1479, 'Blanche I and John II', '布兰卡一世与胡安二世',
      'From Blanche I\'s accession with John II (1425): the Navarrese civil war with Charles, Prince of Viana (1451–1455), John II king of Aragon too (1458, a personal union), the Agramontese and Beaumontese, until his death (1479).',
      '自布兰卡一世与胡安二世即位（1425年）起：与维亚纳亲王查理之纳瓦拉内战（1451—1455年），胡安二世兼为阿拉贡国王（1458年，君合国），阿格拉蒙特派与博蒙特派，至其卒（1479年）止。'),
    P(1479, 1512, 'The houses of Foix and Albret', '富瓦与阿尔布雷家族',
      'From Eleanor\'s brief reign and Francis Phoebus (1479): Madeleine of France\'s regency, Catherine and John III with Béarn, the factions and the treaties with France and Castile, until Ferdinand II of Aragon conquered Upper Navarre (1512).',
      '自莱昂诺尔短暂在位与弗朗西斯·菲比斯（1479年）起：法兰西的马德莱娜摄政，卡特琳娜与胡安三世兼领贝阿恩，派系与对法国及卡斯蒂利亚之条约，至阿拉贡之斐迪南二世征服上纳瓦拉（1512年）止。'),
    P(1512, 1589, 'Lower Navarre', '下纳瓦拉',
      'From the conquest of Upper Navarre (1512): Catherine and John III\'s failed recoveries (1512, 1516, 1521), Henry II and Charles V\'s renunciation (1530), Joanna III\'s Reformation and Leizarraga\'s Basque New Testament (1571), Henry III, until he became king of France (1589).',
      '自上纳瓦拉被征服（1512年）起：卡特琳娜与胡安三世收复未果（1512、1516、1521年），恩里克二世与查理五世放弃之（1530年），胡安娜三世之宗教改革与莱萨拉加之巴斯克语新约（1571年），恩里克三世，至其即位为法王（1589年）止。'),
    P(1589, 1620, 'Navarre and France', '纳瓦拉与法兰西',
      'From Henry III\'s accession in France as Henry IV (1589; a personal union): Louis XIII, until his edict united Navarre and Béarn to the crown (1620).',
      '自恩里克三世即位为法王亨利四世（1589年；君合国）起：路易十三，至其敕令将纳瓦拉与贝阿恩并入王室（1620年）止。')],
    source=W + ';' + BR_NAV)
PH[ARA] = d.rephase(ARA, [
    P(1035, 1076, 'Ramiro I and Sancho Ramírez', '拉米罗一世与桑乔·拉米雷斯',
      'From the division of 1035: Ramiro I\'s gains of Sobrarbe and Ribagorza (1044), his death at Graus (1063), Sancho Ramírez, the papal fief (1068) and Barbastro, until he became king of Pamplona (1076).',
      '自1035年分国起：拉米罗一世取索夫拉韦与里瓦戈萨（1044年），战死于格劳斯（1063年），桑乔·拉米雷斯，教宗封地（1068年）与巴尔瓦斯特罗，至其为潘普洛纳国王（1076年）止。'),
    P(1076, 1134, 'The kings of Aragon and Pamplona', '阿拉贡与潘普洛纳诸王',
      'From Sancho Ramírez\'s election at Pamplona (1076; a personal union with Navarre): Huesca (1096), Alfonso I\'s conquest of Zaragoza (1118), Cutanda (1120) and the Andalusian raid (1125), until his death after Fraga (1134).',
      '自桑乔·拉米雷斯于潘普洛纳被推举（1076年；与纳瓦拉为君合国）起：韦斯卡（1096年），阿方索一世征服萨拉戈萨（1118年），库坦达之战（1120年）与远征安达卢斯（1125年），至其于弗拉加之败后卒（1134年）止。'),
    P(1134, 1137, 'Ramiro II the Monk', '修士拉米罗二世',
      'From the succession crisis of 1134: Ramiro II taken from the cloister, Zaragoza lost to Alfonso VII and regained, the Bell of Huesca, until the betrothal of Petronilla and his withdrawal (1137).',
      '自1134年继承危机起：拉米罗二世出修院即位，萨拉戈萨失于阿方索七世后复得，韦斯卡之钟，至许配佩特罗尼拉并退隐（1137年）止。',
      short=('a mandatory boundary (Ph2: the unions with Navarre and with Barcelona)', '强制分界（Ph2：与纳瓦拉及与巴塞罗那之联合）')),
    P(1137, 1162, 'Petronilla and Ramon Berenguer IV', '佩特罗尼拉与拉蒙·贝伦格尔四世',
      'From Ramiro II\'s withdrawal (1137): Ramon Berenguer IV as prince of Aragon (a personal union with Barcelona), Tortosa (1148), Lleida and Fraga (1149), the treaty of Tudilén (1151), until his death and Alfonso II\'s succession (1162).',
      '自拉米罗二世退隐（1137年）起：拉蒙·贝伦格尔四世为阿拉贡亲王（与巴塞罗那为君合国），托尔托萨（1148年），莱里达与弗拉加（1149年），图迪伦条约（1151年），至其卒与阿方索二世继位（1162年）止。')],
    source=W + ';' + BR_ARA)
for pid_ in (GAL,):
    PH[pid_] = [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))]

# ------------------------------------------------------------------ 4. RULERS: every legacy row against the enwiki lists (a source on every row)
LIST = {LEO: 'List of Asturian monarchs" and "List of monarchs of León', CAS: 'List of Castilian counts" and "List of Castilian monarchs',
        NAV: 'List of Navarrese monarchs', ARA: 'List of Aragonese monarchs', GAL: 'García II of Galicia'}
LIST_ZH = {LEO: '阿斯图里亚斯君主列表”与“莱昂君主列表', CAS: '卡斯蒂利亚伯爵列表”与“卡斯蒂利亚君主列表', NAV: '纳瓦拉君主列表', ARA: '阿拉贡君主列表', GAL: '加利西亚之加西亚二世'}
SRC = {LEO: W + ';' + TAC_LEON, CAS: W + ';' + TAC_CAST, NAV: W + ';' + TAC_NAV, ARA: W + ';' + TAC_ARA, GAL: W + ';' + BR_LEON}
def yr(s, e, sp, ep):
    a = ('fl. ' if sp == 'floruit' else 'c. ' if sp == 'circa' else '') + (str(s) if s != '' else '?')
    b = ('c. ' if ep == 'circa' else '') + (str(e) if e != '' else '?')
    return a if (s == e and sp == 'floruit') else f'{a}–{b}'
def yr_zh(s, e, sp, ep):
    a = ('约' if sp in ('floruit', 'circa') else '') + (f'{s}年' if s != '' else '？')
    b = ('约' if ep == 'circa' else '') + (f'{e}年' if e != '' else '？')
    return a + ('在位' if sp == 'floruit' else '') if (s == e and sp == 'floruit') else f'{a}—{b}'
X = 'exact'
# (legacy ruler_id or None, polity, role, title, name_en, name_zh, start, end, start_precision, end_precision, certainty, comment_en, comment_zh[, extra source])
ROWS = [
    # --- León (Asturias to 910)
    ('R005561', LEO, MON, KING, 'Pelagius', '佩拉约', 718, 737, 'circa', X, PR, 'by tradition the first king, elected princeps; Covadonga 718 or 722 (Britannica: about 720)', '传统上之首位国王，被推为首领；科瓦东加之战718或722年（大英百科：约720年）', BR_LEON),
    ('R005562', LEO, MON, KING, 'Favila', '法维拉', 737, 739, X, X, C, 'son of Pelagius; killed by a bear', '佩拉约之子；为熊所杀'),
    ('R005563', LEO, MON, KING, 'Alfonso I', '阿方索一世', 739, 757, X, X, C, 'husband of Pelagius\' daughter Ermesinda', '佩拉约之女埃尔梅辛达之夫'),
    ('R005564', LEO, MON, KING, 'Fruela I', '弗鲁埃拉一世', 757, 768, X, X, C, 'assassinated by his own men', '为部下所杀'),
    ('R005565', LEO, MON, KING, 'Aurelius', '奥雷利奥', 768, 774, X, X, C, 'elected by the nobility; seat at San Martín', '由贵族推选；驻圣马丁'),
    ('R005566', LEO, MON, KING, 'Silo', '西罗', 774, 783, X, X, C, 'husband of Adosinda; seat at Pravia', '阿多辛达之夫；驻普拉维亚'),
    ('R005567', LEO, MON, KING, 'Alfonso II', '阿方索二世', 783, 783, X, X, C, 'first elected on Silo\'s death and overthrown by Mauregatus', '西罗卒后首次被推选，为毛雷加托所推翻'),
    ('R005568', LEO, MON, KING, 'Mauregatus', '毛雷加托', 783, 789, X, X, C, 'illegitimate son of Alfonso I, seized the throne', '阿方索一世之私生子，夺取王位'),
    ('R005569', LEO, MON, KING, 'Bermudo I', '贝尔穆多一世', 788, 791, X, X, C, '788/789–791, elected by the palatine officials; abdicated after a defeat (791)', '788/789—791年，由宫廷官员推选；战败后退位（791年）'),
    ('R005570', LEO, MON, KING, 'Alfonso II', '阿方索二世', 791, 842, X, X, C, 'elected again (791); the court at Oviedo', '再度被推选（791年）；奥维耶多宫廷'),
    (None, LEO, RIV, KING, 'Nepotian', '内波西亚诺', 842, 842, X, X, PR, 'count of the palace who seized the throne in Ramiro I\'s absence; deposed, blinded and imprisoned', '宫廷伯爵，趁拉米罗一世不在时夺位；被废、刺瞎并囚禁'),
    ('R005571', LEO, MON, KING, 'Ramiro I', '拉米罗一世', 842, 850, X, X, C, 'Alfonso II\'s designated heir; the monarchy hereditary from him', '阿方索二世指定之继承人；自其起王位世袭'),
    ('R005572', LEO, MON, KING, 'Ordoño I', '奥尔多尼奥一世', 850, 866, X, X, C, '', ''),
    ('R005573', LEO, MON, KING, 'Alfonso III', '阿方索三世', 866, 910, X, X, C, 'deposed by his sons (910); died 20 December 910', '为诸子所废（910年）；910年12月20日卒'),
    ('R006777', LEO, MON, KING, 'García I', '加西亚一世', 910, 914, X, X, C, 'eldest son; king at León, his brothers ruling Galicia and Asturias under him (D1 a)', '长子；驻莱昂为王，其兄弟于其下分治加利西亚与阿斯图里亚斯（D1 a）'),
    ('R006778', LEO, MON, KING, 'Ordoño II', '奥尔多尼奥二世', 914, 924, X, X, C, 'king in Galicia from 910 (a sub-king, D1 a); king of León from 914', '910年起为加利西亚之王（分国王，D1 a）；914年起为莱昂国王'),
    ('R006779', LEO, MON, KING, 'Fruela II', '弗鲁埃拉二世', 924, 925, X, X, C, 'king in Asturias from 910 (a sub-king, D1 a); elected by the magnates (924); died of leprosy (925)', '910年起为阿斯图里亚斯之王（分国王，D1 a）；为显贵推选（924年）；死于麻风（925年）'),
    ('R006780', LEO, MON, KING, 'Alfonso Fróilaz', '阿方索·弗罗伊拉斯', 925, 926, X, X, PR, 'son of Fruela II; deposed within a year by his cousins', '弗鲁埃拉二世之子；一年内为其堂兄弟所废'),
    (None, LEO, RIV, KING, 'Sancho Ordóñez', '桑乔·奥多尼斯', 925, 926, X, X, PR, 'seized León (925) and was driven out by his brother Alfonso IV; crowned at Santiago and ruled Galicia by agreement with Alfonso (926–929; a sub-king, D1 a)', '夺取莱昂（925年），为其弟阿方索四世所逐；于圣地亚哥加冕，依与阿方索之协议统治加利西亚（926—929年；分国王，D1 a）'),
    ('R006781', LEO, MON, KING, 'Alfonso IV', '阿方索四世', 925, 931, X, X, C, 'son of Ordoño II; abdicated for his brother Ramiro (931)', '奥尔多尼奥二世之子；让位于其弟拉米罗（931年）'),
    ('R006782', LEO, MON, KING, 'Ramiro II', '拉米罗二世', 931, 951, X, X, C, 'victor at Simancas (939); died January 951 (the list: 950)', '西曼卡斯之战胜者（939年）；951年1月卒（列表作950年）'),
    ('R006783', LEO, MON, KING, 'Ordoño III', '奥尔多尼奥三世', 951, 956, X, X, C, '', ''),
    ('R006784', LEO, MON, KING, 'Sancho I the Fat', '桑乔一世', 956, 958, X, X, C, 'deposed by the nobles and Fernán González', '为贵族与费尔南·冈萨雷斯所废'),
    ('R006785', LEO, MON, KING, 'Ordoño IV the Wicked', '奥尔多尼奥四世', 958, 960, X, X, C, 'raised by the nobles; expelled when Sancho returned with Cordoban and Navarrese help', '由贵族拥立；桑乔借科尔多瓦与纳瓦拉之助返回后被逐'),
    ('R006786', LEO, MON, KING, 'Sancho I the Fat', '桑乔一世', 960, 966, X, X, C, 'restored; poisoned (966)', '复位；遭毒杀（966年）'),
    (None, LEO, RGT, REGT, 'Elvira Ramírez', '埃尔薇拉·拉米雷斯', 966, 975, X, 'circa', PR, 'aunt of Ramiro III, regent with the title of queen, then the queen mother Teresa Ansúrez', '拉米罗三世之姑母，以女王称号摄政，继由太后特蕾莎·安苏雷斯摄政'),
    ('R006787', LEO, MON, KING, 'Ramiro III', '拉米罗三世', 966, 984, X, X, C, 'king at five; deposed by Bermudo II (984); died 985', '五岁即位；为贝尔穆多二世所废（984年）；985年卒'),
    ('R006788', LEO, MON, KING, 'Bermudo II the Gouty', '贝尔穆多二世', 982, 999, X, X, C, 'proclaimed king in Galicia by its nobles (982), king of León from 984', '为加利西亚贵族拥立为王（982年），984年起为莱昂国王'),
    (None, LEO, RGT, REGT, 'Menendo González', '梅嫩多·冈萨雷斯', 999, 1008, X, X, PR, 'count of Portugal and tutor of Alfonso V, regent with the queen mother Elvira García until his death (1008)', '葡萄牙伯爵、阿方索五世之导师，与太后埃尔薇拉·加西亚共同摄政至其卒（1008年）'),
    ('R006789', LEO, MON, KING, 'Alfonso V', '阿方索五世', 999, 1028, X, X, C, 'the Fuero de León (1017)', '《莱昂法典》（1017年）'),
    ('R006790', LEO, MON, KING, 'Bermudo III', '贝尔穆多三世', 1028, 1037, X, X, C, 'driven into Galicia by Sancho III (1034); killed at Tamarón (4 September 1037)', '为桑乔三世逐往加利西亚（1034年）；1037年9月4日战死于塔马龙'),
    ('R006791', LEO, MON, KING, 'Ferdinand I the Great', '费尔南多一世', 1037, 1065, X, X, C, 'count of Castile from 1029; king of León in his wife Sancha\'s right (crowned 1038); died 24 December 1065', '1029年起为卡斯蒂利亚伯爵；凭其妻桑查之权为莱昂国王（1038年加冕）；1065年12月24日卒', BR_LEON),
    ('R006792', LEO, MON, KING, 'Alfonso VI', '阿方索六世', 1065, 1072, X, X, C, 'first reign; defeated at Golpejera and exiled to Toledo (1072)', '第一次在位；戈尔佩赫拉之战败后流亡托莱多（1072年）'),
    ('R006793', LEO, MON, KING, 'Sancho II', '桑乔二世', 1072, 1072, X, X, C, 'king of Castile; crowned at León (12 January 1072); assassinated at Zamora (6 October 1072)', '卡斯蒂利亚国王；于莱昂加冕（1072年1月12日）；于萨莫拉遇刺（1072年10月6日）'),
    ('R006794', LEO, MON, KING, 'Alfonso VI', '阿方索六世', 1072, 1109, X, X, C, 'second reign; Toledo (1085); styled emperor of all Spain', '第二次在位；托莱多（1085年）；自称全西班牙皇帝'),
    ('R006795', LEO, MON, QUEEN, 'Urraca', '乌拉卡', 1109, 1126, X, X, C, 'married Alfonso I of Aragon (1109), who ruled with her until their separation; her son Alfonso VII crowned king of Galicia (1111)', '嫁阿拉贡之阿方索一世（1109年），二人共治至分离；其子阿方索七世加冕为加利西亚国王（1111年）'),
    ('R006796', LEO, MON, KING, 'Alfonso VII', '阿方索七世', 1126, 1157, X, X, C, 'crowned emperor at León (1135)', '于莱昂加冕为皇帝（1135年）'),
    ('R006797', LEO, MON, KING, 'Ferdinand II', '费尔南多二世', 1157, 1188, X, X, C, '', ''),
    ('R006798', LEO, MON, KING, 'Alfonso IX', '阿方索九世', 1188, 1230, X, X, C, 'the Cortes of León (1188)', '莱昂议会（1188年）', UNESCO_LEON),
    ('R006799', LEO, MON, QUEEN, 'Sancha', '桑查', 1230, 1230, X, X, DI, 'with her sister Dulce heir by Alfonso IX\'s will (September–December 1230); both renounced at Benavente for Ferdinand III', '与其妹杜尔塞依阿方索九世遗嘱为继承人（1230年9—12月）；二人于贝纳文特放弃权利予斐迪南三世'),
    ('R006800', LEO, MON, QUEEN, 'Dulce', '杜尔塞', 1230, 1230, X, X, DI, 'with her sister Sancha heir by Alfonso IX\'s will (September–December 1230); both renounced at Benavente for Ferdinand III', '与其姊桑查依阿方索九世遗嘱为继承人（1230年9—12月）；二人于贝纳文特放弃权利予斐迪南三世'),
    # --- Castile
    (None, CAS, MON, COUNT, 'Fernán González', '费尔南·冈萨雷斯', 951, 970, 'circa', X, C, 'count of Castile and Burgos from c. 931, deposed by Ramiro II 944–947; counted from c. 951 (D3 a)', '约931年起为卡斯蒂利亚与布尔戈斯伯爵，944—947年为拉米罗二世所废；自约951年起算（D3 a）', BR_CAST),
    (None, CAS, MON, COUNT, 'García Fernández', '加西亚·费尔南德斯', 970, 995, X, X, C, 'captured by Cordoban raiders and died at Medinaceli (995)', '为科尔多瓦袭兵所俘，卒于梅迪纳塞利（995年）'),
    (None, CAS, MON, COUNT, 'Sancho García', '桑乔·加西亚', 995, 1017, X, X, C, 'the Good Fueros; had rebelled against his father with Almanzor\'s support', '“良法者”；曾借曼苏尔之助反叛其父'),
    (None, CAS, MON, COUNT, 'García Sánchez', '加西亚·桑切斯', 1017, 1029, X, X, C, 'a minor at his accession; murdered at León (1029)', '即位时年幼；于莱昂遇刺（1029年）'),
    (None, CAS, EFF, KING, 'Sancho III the Great', '桑乔三世', 1029, 1035, X, X, C, 'king of Pamplona; governed Castile in his wife Muniadona\'s right, never count (a personal union)', '潘普洛纳国王；凭其妻穆尼亚多娜之权治理卡斯蒂利亚，未曾为伯爵（君合国）', BR_CAST),
    (None, CAS, MON, COUNT, 'Ferdinand I the Great', '费尔南多一世', 1029, 1037, X, X, C, 'son of Sancho III and Muniadona, count under his father; from 1035 nominally under León', '桑乔三世与穆尼亚多娜之子，于其父之下为伯爵；1035年起名义上从属莱昂'),
    (None, CAS, MON, KING, 'Ferdinand I the Great', '费尔南多一世', 1037, 1065, X, X, C, 'king of León from 1037, the first to take the royal title with Castile (the count list keeps him count of Castile to 1065)', '1037年起为莱昂国王，首以王号兼领卡斯蒂利亚（伯爵列表记其至1065年仍为卡斯蒂利亚伯爵）', BR_LEON),
    ('R008088', CAS, MON, KING, 'Sancho II', '桑乔二世', 1065, 1072, X, X, C, 'king of León too from January 1072; assassinated at Zamora (6 October 1072)', '1072年1月起兼为莱昂国王；于萨莫拉遇刺（1072年10月6日）'),
    ('R008089', CAS, MON, KING, 'Alfonso VI', '阿方索六世', 1072, 1109, X, X, C, '', ''),
    ('R008090', CAS, MON, QUEEN, 'Urraca', '乌拉卡', 1109, 1126, X, X, C, 'her husband Alfonso I of Aragon held much of Castile until 1114', '其夫阿拉贡之阿方索一世至1114年据有卡斯蒂利亚大部'),
    ('R008091', CAS, MON, KING, 'Alfonso VII', '阿方索七世', 1126, 1157, X, X, C, '', ''),
    ('R008092', CAS, MON, KING, 'Sancho III', '桑乔三世', 1157, 1158, X, X, C, '', ''),
    (None, CAS, RGT, REGT, 'Manrique Pérez de Lara', '曼里克·佩雷斯·德拉拉', 1158, 1164, X, X, PR, 'regent for Alfonso VIII until his death in battle at Huete (1164)', '为阿方索八世摄政，至其战死于韦特（1164年）'),
    (None, CAS, RGT, REGT, 'Nuño Pérez de Lara', '努尼奥·佩雷斯·德拉拉', 1164, 1169, X, X, PR, 'regent for Alfonso VIII', '为阿方索八世摄政'),
    ('R008093', CAS, MON, KING, 'Alfonso VIII', '阿方索八世', 1158, 1214, X, X, C, 'king at two; Las Navas de Tolosa (1212)', '二岁即位；拉斯纳瓦斯德托洛萨之战（1212年）'),
    (None, CAS, RGT, REGT, 'Berengaria', '贝伦格拉', 1214, 1215, X, X, C, 'regent for her brother Henry I by their mother\'s will', '依其母遗嘱为其弟恩里克一世摄政'),
    (None, CAS, RGT, REGT, 'Álvaro Núñez de Lara', '阿尔瓦罗·努涅斯·德拉拉', 1215, 1217, X, X, C, 'given custody of Henry I and the government by the council of Burgos (1215)', '由布尔戈斯会议授以恩里克一世之监护与政务（1215年）'),
    ('R008094', CAS, MON, KING, 'Henry I', '恩里克一世', 1214, 1217, X, X, C, 'killed by a falling tile at Palencia (6 June 1217)', '于帕伦西亚为坠瓦所伤致死（1217年6月6日）'),
    ('R008095', CAS, MON, QUEEN, 'Berengaria', '贝伦格拉', 1217, 1217, X, X, C, 'queen on Henry\'s death (6 June 1217); proclaimed her son Ferdinand king (31 August 1217), read as an abdication though she kept her influence (the legacy row ran to 1230)', '恩里克卒后为女王（1217年6月6日）；宣布其子斐迪南为王（1217年8月31日），一般视为逊位，然仍保有影响（旧数据延至1230年）'),
    ('R008096', CAS, MON, KING, 'Ferdinand III', '费尔南多三世', 1217, 1230, X, X, C, 'king of León too from 1230 (Crown of Castile)', '1230年起兼为莱昂国王（卡斯蒂利亚联合王国）'),
    # --- Navarre
    ('R006093', NAV, MON, KING, 'Íñigo Arista', '伊尼戈·阿里斯塔', 824, 852, 'circa', X, PR, 'c. 824–851/852; elected or declared ruler after the second Roncevaux with Banu Qasi support (Britannica: about 798)', '约824—851/852年；第二次隆塞斯瓦列斯之战后借巴努·卡西之助被推举或自立（大英百科：约798年）', BR_NAV),
    ('R006094', NAV, MON, KING, 'García Íñiguez', '加西亚·伊尼格斯', 852, 882, X, X, PR, '851/852–882', '851/852—882年'),
    ('R006095', NAV, MON, KING, 'Fortún Garcés', '福尔图恩·加尔塞斯', 882, 905, X, X, C, 'deposed by a coalition of neighbours (905); died 922', '为邻邦联盟所废（905年）；922年卒'),
    ('R006096', NAV, MON, KING, 'Sancho I Garcés', '桑乔一世', 905, 925, X, X, C, 'first of the Jiménez kings', '希梅内斯家族首位国王'),
    ('R006097', NAV, MON, KING, 'Jimeno Garcés', '希梅诺·加尔塞斯', 925, 931, X, X, PR, 'brother of Sancho I, king with his nephew García as joint ruler from 928 at the latest; died 931/933', '桑乔一世之弟，至迟928年起与其侄加西亚共治；931/933年卒'),
    ('R006098', NAV, MON, KING, 'García Sánchez I', '加西亚·桑切斯一世', 931, 970, X, X, C, 'under the tutelage of his mother Toda at first (Tacitus: 925–970)', '初由其母托达监护（塔西佗图集：925—970年）'),
    ('R006099', NAV, MON, KING, 'Sancho II Garcés Abarca', '桑乔二世', 970, 994, X, X, C, '', ''),
    ('R006100', NAV, MON, KING, 'García Sánchez II', '加西亚·桑切斯二世', 994, 1000, X, 'circa', DI, '994–1000/1004 (the list); 994–1000 (Tacitus); the legacy row ended in 1004', '994—1000/1004年（列表）；994—1000年（塔西佗图集）；旧数据止于1004年'),
    ('R006101', NAV, MON, KING, 'Sancho III the Great', '桑乔三世', 1000, 1035, 'circa', X, PR, '1000 (Britannica, Tacitus) or 1004 (the list), a minor at first; hegemony over Christian Spain, Castile from 1029', '1000年（大英百科、塔西佗图集）或1004年（列表），初年幼；称霸基督教西班牙，1029年起领卡斯蒂利亚', BR_NAV),
    ('R006102', NAV, MON, KING, 'García Sánchez III', '加西亚·桑切斯三世', 1035, 1054, X, X, C, 'killed at Atapuerca (1 September 1054)', '战死于阿塔普埃尔卡（1054年9月1日）'),
    ('R006103', NAV, MON, KING, 'Sancho IV Garcés', '桑乔四世', 1054, 1076, X, X, C, 'murdered at Peñalén by his siblings (4 June 1076)', '于佩尼亚伦为其兄弟姊妹所害（1076年6月4日）'),
    ('R006104', NAV, MON, KING, 'Sancho V Ramírez', '桑乔五世', 1076, 1094, X, X, C, 'king of Aragon from 1063, chosen in Pamplona (1076)', '1063年起为阿拉贡国王，于潘普洛纳被推举（1076年）'),
    ('R006105', NAV, MON, KING, 'Peter I', '彼得一世', 1094, 1104, X, X, C, '', ''),
    ('R006106', NAV, MON, KING, 'Alfonso I the Battler', '阿方索一世', 1104, 1134, X, X, C, 'died after Fraga (7 September 1134)', '弗拉加之败后卒（1134年9月7日）'),
    ('R006107', NAV, MON, KING, 'García Ramírez the Restorer', '加西亚·拉米雷斯', 1134, 1150, X, X, C, 'elected by the Navarrese nobles (1134); Alfonso VII\'s vassal from May 1135', '为纳瓦拉贵族推举（1134年）；1135年5月起为阿方索七世之藩属'),
    ('R006108', NAV, MON, KING, 'Sancho VI the Wise', '桑乔六世', 1150, 1194, X, X, C, 'styled King of Navarre from 1162', '1162年起称纳瓦拉国王'),
    ('R006109', NAV, MON, KING, 'Sancho VII the Strong', '桑乔七世', 1194, 1234, X, X, C, 'at Las Navas de Tolosa (1212)', '参与拉斯纳瓦斯德托洛萨之战（1212年）'),
    ('R006110', NAV, MON, KING, 'Theobald I', '提奥巴尔德一世', 1234, 1253, X, X, C, 'count of Champagne, nephew of Sancho VII', '香槟伯爵，桑乔七世之外甥', HER_NAV),
    ('R006111', NAV, MON, KING, 'Theobald II', '提奥巴尔德二世', 1253, 1270, X, X, C, 'died at Trapani on crusade (1270)', '十字军途中卒于特拉帕尼（1270年）'),
    ('R006112', NAV, MON, KING, 'Henry I', '亨利一世', 1270, 1274, X, X, C, '', ''),
    ('R006113', NAV, MON, QUEEN, 'Joan I', '胡安娜一世', 1274, 1305, X, X, C, 'an infant at her accession; married the future Philip IV of France (1284)', '即位时尚在襁褓；嫁未来之法王腓力四世（1284年）'),
    (None, NAV, RGT, REGT, 'Blanche of Artois', '阿图瓦的布兰奇', 1274, 1275, X, X, PR, 'regent for her daughter Joan I; handed the regency to Philip III of France', '为其女胡安娜一世摄政；后将摄政权交予法王腓力三世'),
    (None, NAV, RGT, REGT, 'Philip III of France', '法兰西的腓力三世', 1275, 1284, X, X, PR, 'governed Navarre through his governors for his son\'s betrothed, Joan I (the Navarrería war, 1276)', '为其子之未婚妻胡安娜一世，经总督治理纳瓦拉（纳瓦雷里亚之战，1276年）'),
    ('R006114', NAV, MON, KING, 'Philip I', '菲利普一世', 1284, 1305, X, X, C, 'Philip IV of France, in his wife\'s right', '即法王腓力四世，凭其妻之权', HER_NAV),
    ('R006115', NAV, MON, KING, 'Louis I', '路易一世', 1305, 1316, X, X, C, 'Louis X of France', '即法王路易十世'),
    (None, NAV, MON, KING, 'John I the Posthumous', '遗腹子约翰一世', 1316, 1316, X, X, C, 'John I of France, king for five days (15–20 November 1316); not in the legacy rows', '即法王约翰一世，在位五日（1316年11月15—20日）；旧数据未列'),
    ('R006116', NAV, MON, KING, 'Philip II', '菲利普二世', 1316, 1322, X, X, C, 'Philip V of France', '即法王腓力五世'),
    ('R006117', NAV, MON, KING, 'Charles I', '查理一世', 1322, 1328, X, X, C, 'Charles IV of France', '即法王查理四世'),
    ('R006118', NAV, MON, KING, 'Philip III', '菲利普三世', 1328, 1343, X, X, C, 'Philip of Évreux, in his wife\'s right; died at Jerez (1343)', '埃夫勒的菲利普，凭其妻之权；卒于赫雷斯（1343年）'),
    ('R006119', NAV, MON, QUEEN, 'Joan II', '胡安娜二世', 1328, 1349, X, X, C, 'daughter of Louis X, invited by the general assembly (1328)', '路易十世之女，由议会迎立（1328年）'),
    ('R006120', NAV, MON, KING, 'Charles II the Bad', '查理二世', 1349, 1387, X, X, C, '', ''),
    ('R006121', NAV, MON, KING, 'Charles III the Noble', '查理三世', 1387, 1425, X, X, C, 'the Privilege of Union of Pamplona (1423)', '潘普洛纳联合特权（1423年）'),
    ('R006122', NAV, MON, QUEEN, 'Blanche I', '布兰卡一世', 1425, 1441, X, X, C, '', ''),
    ('R006123', NAV, MON, KING, 'John II', '胡安二世', 1425, 1479, X, X, C, 'in his wife\'s right to 1441, then de facto to his death (20 January 1479); king of Aragon from 1458', '至1441年凭其妻之权，此后事实在位至其卒（1479年1月20日）；1458年起为阿拉贡国王'),
    ('R006124', NAV, RIV, KING, 'Charles IV', '查理四世', 1441, 1461, X, X, C, 'Charles, Prince of Viana, king de jure by his mother\'s will against his father; the Navarrese civil war (1451–1455)', '维亚纳亲王查理，依其母遗嘱为法理上之国王而与其父相争；纳瓦拉内战（1451—1455年）'),
    ('R006125', NAV, RIV, QUEEN, 'Blanche II', '布兰卡二世', 1461, 1464, X, X, C, 'heir de jure, imprisoned by her father and Eleanor; died at Orthez (1464)', '法理上之继承人，为其父与莱昂诺尔所囚；卒于奥尔泰兹（1464年）'),
    (None, NAV, MON, QUEEN, 'Eleanor', '莱昂诺尔', 1479, 1479, X, X, C, 'queen from her father\'s death to her own (12 February 1479); his lieutenant in Navarre from 1455; not in the legacy rows', '自其父卒至其本人卒（1479年2月12日）为女王；1455年起为其父之纳瓦拉总督；旧数据未列'),
    ('R006126', NAV, MON, KING, 'Francis Phoebus', '弗朗西斯·福布斯', 1479, 1483, X, X, C, '', ''),
    (None, NAV, RGT, REGT, 'Madeleine of France', '法兰西的马德莱娜', 1479, 1494, X, X, C, 'regent for her children Francis Phoebus and Catherine', '为其子女弗朗西斯·菲比斯与卡特琳娜摄政'),
    ('R006127', NAV, MON, QUEEN, 'Catherine', '卡特琳娜', 1483, 1517, X, X, C, 'lost Upper Navarre (1512); reigned in Lower Navarre and Béarn', '失上纳瓦拉（1512年）；统治下纳瓦拉与贝阿恩'),
    ('R006128', NAV, MON, KING, 'John III', '胡安三世', 1484, 1516, X, X, C, 'in his wife\'s right', '凭其妻之权'),
    ('R006129', NAV, MON, KING, 'Henry II', '亨利二世', 1517, 1555, X, X, C, 'king of Lower Navarre; Charles V renounced it (1530)', '下纳瓦拉国王；查理五世放弃之（1530年）', HER_NAV),
    ('R006130', NAV, MON, KING, 'Antoine', '安托万', 1555, 1562, X, X, C, 'in his wife\'s right', '凭其妻之权'),
    ('R006131', NAV, MON, QUEEN, 'Joanna III', '胡安娜三世', 1555, 1572, X, X, C, '', ''),
    ('R006132', NAV, MON, KING, 'Henry III', '亨利三世', 1572, 1610, X, X, C, 'Henry IV of France from 1589', '1589年起为法王亨利四世'),
    ('R006133', NAV, MON, KING, 'Louis II', '路易二世', 1610, 1620, X, X, C, 'Louis XIII of France; united Navarre to the crown (1620)', '即法王路易十三；将纳瓦拉并入王室（1620年）', HER_NAV),
    # --- Aragon
    ('R007891', ARA, MON, KING, 'Ramiro I', '拉米罗一世', 1035, 1063, X, X, C, 'held Aragon at first as steward under his brother García III and styled himself only Sancho\'s son, called king by others; killed at Graus (1063)', '初以管领人身份居其兄加西亚三世之下，仅自称桑乔之子，他人称之为王；战死于格劳斯（1063年）', BR_ARA),
    ('R007892', ARA, MON, KING, 'Sancho Ramírez', '桑乔·拉米雷斯', 1063, 1094, X, X, C, 'king of Pamplona from 1076', '1076年起为潘普洛纳国王'),
    ('R007893', ARA, MON, KING, 'Peter I', '佩德罗一世', 1094, 1104, X, X, C, 'took Huesca (1096)', '取韦斯卡（1096年）'),
    ('R007894', ARA, MON, KING, 'Alfonso I', '阿方索一世', 1104, 1134, X, X, C, 'the Battler; took Zaragoza (1118)', '“战士”；取萨拉戈萨（1118年）', BR_ARA),
    ('R007895', ARA, MON, KING, 'Ramiro II', '拉米罗二世', 1134, 1137, X, X, C, 'withdrew to San Pedro of Huesca (13 November 1137), keeping the royal title to his death (1157)', '退隐韦斯卡之圣佩德罗修道院（1137年11月13日），至其卒（1157年）保有王号'),
    (None, ARA, EFF, PRINCE, 'Ramon Berenguer IV', '拉蒙·贝伦格尔四世', 1137, 1162, X, X, C, 'count of Barcelona, prince of Aragon (princeps Aragonensis) by the betrothal of 1137, never king', '巴塞罗那伯爵，依1137年婚约为阿拉贡亲王，始终未称王', BR_ARA),
    ('R007896', ARA, MON, QUEEN, 'Petronilla', '佩特罗尼拉', 1137, 1162, X, X, C, 'queen as an infant; formally abdicated in 1164 (the list), her son Alfonso II holding both realms from 1162 (Crown of Aragon)', '襁褓中即位；1164年正式逊位（列表），其子阿方索二世自1162年起兼领两国（阿拉贡联合王国）'),
    # --- Galicia (D2 a)
    (None, GAL, MON, KING, 'García II', '加西亚二世', 1065, 1071, X, X, C, 'youngest son of Ferdinand I; styled king of Galicia and Portugal; imprisoned by Alfonso VI (1073) until his death (1090)', '斐迪南一世之幼子；自称加利西亚与葡萄牙国王；为阿方索六世所囚（1073年）至卒（1090年）')]
LEG = {r['ruler_id'] for p in (LEO, NAV, ARA, CAS) for r in d.rulers(p)}
assert len(LEG) == 93, len(LEG)
USED, N_ADD, N_SET = set(), 0, 0
for row in ROWS:
    rid, pol, role, title, en, zh, s, e, sp, ep, cert, cen, czh = row[:13]
    src = SRC[pol] + (';' + row[13] if len(row) > 13 else '')
    rng, rng_zh = yr(s, e, sp, ep), yr_zh(s, e, sp, ep)
    nen = f'enwiki "{LIST[pol]}": {rng}' + (f'; {cen}' if cen else '')
    nzh = f'英文维基“{LIST_ZH[pol]}”：{rng_zh}' + (f'；{czh}' if czh else '')
    f = dict(role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep,
             is_acting='false', certainty=cert, note_en=nen, note_zh=nzh)
    if rid:
        assert rid in LEG and rid not in USED, rid
        assert next(r for r in d.t['rulers'] if r['ruler_id'] == rid)['polity_id'] == pol, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid); N_SET += 1
    else:
        d.add_ruler(pol, source=src, **f); N_ADD += 1
assert USED == LEG, sorted(LEG - USED)

# ------------------------------------------------------------------ 5. attributes (§7): legacy undated rows replaced by dated rows
for pid_ in (LEO, NAV, ARA, CAS):
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=T, src=W, sp='', ep=''):
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src,
                    start_precision=sp, end_precision=ep)
# León
A(LEO, 'ethnic_group', 'eth.hispano_roman', 'ruling', 718, 1230, 'The Astur-Leonese kings and nobility of Hispano-Gothic tradition', '具西班牙—哥特传统之阿斯图里亚斯—莱昂诸王与贵族', sp='circa')
A(LEO, 'ethnic_group', 'eth.visigoth', 'ruling', 718, 910, 'The Gothic descent claimed for the Asturian kings by the chronicles of Alfonso III (Neo-Gothic ideology)', '阿方索三世诸编年史为阿斯图里亚斯诸王所称之哥特血统（新哥特意识）', cert=DI, primary=F, sp='circa')
A(LEO, 'language', 'lang.latin', 'official', 718, 1230, 'Latin, the language of the charters, laws and chronicles', '拉丁语，特许状、法律与编年史之语言', sp='circa')
A(LEO, 'language', 'lang.asturleonese', 'majority', 718, 1230, 'Astur-Leonese Romance of Asturias and León', '阿斯图里亚斯与莱昂之阿斯图里亚斯—莱昂罗曼语', cert=PR, primary=F, sp='circa')
A(LEO, 'language', 'lang.galician_portuguese', 'major', 718, 1230, 'Galician-Portuguese of Galicia and the County of Portugal', '加利西亚与葡萄牙伯国之加利西亚—葡萄牙语', cert=PR, primary=F, sp='circa')
A(LEO, 'religion', 'rel.catholicism', 'official', 718, 1230, 'Latin Christianity; the Mozarabic rite until the Roman rite was imposed (1080); the shrine of St James at Compostela', '拉丁基督教；行莫扎拉布礼仪至改行罗马礼仪（1080年）；孔波斯特拉之圣雅各圣地', sp='circa')
A(LEO, 'capital', 'place.cangas_de_onis', 'seat', 718, 774, 'Cangas de Onís (San Martín under Aurelius)', '坎加斯德奥尼斯（奥雷利奥时驻圣马丁）', cert=PR, sp='circa')
A(LEO, 'capital', 'place.pravia', 'seat', 774, 791, 'Pravia, under Silo and Mauregatus', '普拉维亚，西罗与毛雷加托时期', cert=PR, primary=F)
A(LEO, 'capital', 'place.oviedo', 'seat', 791, 910, 'Oviedo, from Alfonso II', '奥维耶多，自阿方索二世起', primary=F)
A(LEO, 'capital', 'place.leon', 'seat', 910, 1230, 'León, from García I (the court\'s move may date from Ordoño II)', '莱昂，自加西亚一世起（王廷迁移或始于奥尔多尼奥二世）', primary=F)
A(LEO, 'government_type', 'gov.mon', '', 718, 1230, 'Elective, from Ramiro I (842) hereditary, monarchy; the curia regia with town representatives from 1188', '选举制、自拉米罗一世（842年）起世袭之君主制；1188年起王室会议有城镇代表', sp='circa')
# Castile
A(CAS, 'ethnic_group', 'eth.hispano_roman', 'ruling', 951, 1230, 'The Castilian counts and kings and their nobility', '卡斯蒂利亚诸伯爵、国王及其贵族', sp='circa')
A(CAS, 'language', 'lang.latin', 'official', 951, 1230, 'Latin, the language of the charters and fueros', '拉丁语，特许状与法典之语言', sp='circa')
A(CAS, 'language', 'lang.old_spanish', 'predominant', 951, 1230, 'Old Castilian Romance (Basque in the north-east)', '古卡斯蒂利亚罗曼语（东北部有巴斯克语）', cert=PR, primary=F, sp='circa')
A(CAS, 'religion', 'rel.catholicism', 'official', 951, 1230, 'Latin Christianity; the archbishopric of Toledo restored (1086)', '拉丁基督教；恢复托莱多大主教区（1086年）', sp='circa')
A(CAS, 'capital', 'place.burgos', 'seat', 951, 1230, 'Burgos, "head of Castile"', '布尔戈斯，“卡斯蒂利亚之首”', sp='circa')
A(CAS, 'capital', 'place.toledo', 'secondary', 1085, 1230, 'Toledo, the old Visigothic capital, from Alfonso VI\'s conquest', '托莱多，西哥特旧都，自阿方索六世征服起', primary=F)
A(CAS, 'government_type', 'gov.mon', '', 951, 1230, 'Hereditary county, from 1037 royal; the curia with town representatives from the 1180s', '世袭伯国，1037年起为王国；1180年代起会议有城镇代表', sp='circa')
# Navarre
A(NAV, 'ethnic_group', 'eth.basque', 'ruling', 824, 1234, 'The Basque kings of the Íñiguez and Jiménez houses', '伊尼格斯与希梅内斯家族之巴斯克诸王', sp='circa')
A(NAV, 'ethnic_group', 'eth.french', 'ruling', 1234, 1620, 'Kings of French houses (Champagne, Capet, Évreux, Foix, Albret, Bourbon; John II of the Castilian Trastámara, 1425–1479)', '法兰西诸家族之国王（香槟、卡佩、埃夫勒、富瓦、阿尔布雷、波旁；1425—1479年为卡斯蒂利亚特拉斯塔马拉家族之胡安二世）', primary=F)
A(NAV, 'language', 'lang.latin', 'official', 824, 1512, 'Latin in the charters, beside Romance from the 13th century', '特许状用拉丁语，13世纪起与罗曼语并用', sp='circa')
A(NAV, 'language', 'lang.navarro_aragonese', 'official', 1200, 1512, 'Navarrese Romance, the language of the Fuero General and of the chancery', '纳瓦拉罗曼语，《纳瓦拉通用法典》与文书院之语言', cert=PR, primary=F, sp='circa')
A(NAV, 'language', 'lang.french', 'official', 1512, 1620, 'French and Béarnese in the Albret chancery of Lower Navarre', '下纳瓦拉阿尔布雷文书院用法语与贝阿恩语', cert=PR, primary=F)
A(NAV, 'language', 'lang.basque', 'majority', 824, 1620, 'Basque, the language of most Navarrese', '巴斯克语，多数纳瓦拉人之语言', cert=PR, primary=F, sp='circa')
A(NAV, 'religion', 'rel.catholicism', 'official', 824, 1620, 'Latin Christianity; Joanna III favoured the Reformation, Louis XIII restored Catholic worship (1620)', '拉丁基督教；胡安娜三世扶持宗教改革，路易十三恢复天主教礼拜（1620年）', sp='circa')
A(NAV, 'capital', 'place.pamplona', 'seat', 824, 1512, 'Pamplona (Nájera a royal seat under García III; Olite under Charles III)', '潘普洛纳（加西亚三世时纳赫拉为王驻地；查理三世时奥利特）', sp='circa')
A(NAV, 'capital', 'place.saint_palais', 'seat', 1512, 1620, 'Saint-Palais in Lower Navarre (Saint-Jean-Pied-de-Port to about 1528)', '下纳瓦拉之圣帕莱（约1528年前为圣让-皮耶德波尔）', cert=PR, primary=F)
A(NAV, 'capital', 'place.pau', 'secondary', 1512, 1620, 'Pau in Béarn, the Albret kings\' residence', '贝阿恩之波城，阿尔布雷诸王之驻地', primary=F)
A(NAV, 'government_type', 'gov.mon', '', 824, 1620, 'Hereditary monarchy, from the 13th century bound by the Fuero General and the Cortes', '世袭君主制，13世纪起受《纳瓦拉通用法典》与议会约束', sp='circa')
# Aragon
A(ARA, 'ethnic_group', 'eth.hispano_roman', 'ruling', 1035, 1162, 'The kings of the Jiménez house and the Aragonese nobility', '希梅内斯家族诸王与阿拉贡贵族')
A(ARA, 'language', 'lang.latin', 'official', 1035, 1162, 'Latin', '拉丁语')
A(ARA, 'language', 'lang.navarro_aragonese', 'predominant', 1035, 1162, 'Aragonese Romance', '阿拉贡罗曼语', cert=PR, primary=F)
A(ARA, 'religion', 'rel.catholicism', 'official', 1035, 1162, 'Latin Christianity; the Roman rite from 1071; a papal fief from 1068', '拉丁基督教；1071年起行罗马礼仪；1068年起为教宗封地')
A(ARA, 'capital', 'place.jaca', 'seat', 1035, 1096, 'Jaca', '哈卡')
A(ARA, 'capital', 'place.huesca', 'seat', 1096, 1118, 'Huesca, from its conquest', '韦斯卡，自征服起', primary=F)
A(ARA, 'capital', 'place.zaragoza', 'seat', 1118, 1162, 'Zaragoza, from Alfonso I\'s conquest', '萨拉戈萨，自阿方索一世征服起', primary=F)
A(ARA, 'government_type', 'gov.mon', '', 1035, 1162, 'Hereditary monarchy of the Jiménez house', '希梅内斯家族之世袭君主制')
# Galicia
A(GAL, 'ethnic_group', 'eth.hispano_roman', 'ruling', 1065, 1071, 'The king and the Galician and Portuguese nobility', '国王与加利西亚及葡萄牙贵族')
A(GAL, 'language', 'lang.latin', 'official', 1065, 1071, 'Latin', '拉丁语')
A(GAL, 'language', 'lang.galician_portuguese', 'predominant', 1065, 1071, 'Galician-Portuguese', '加利西亚—葡萄牙语', cert=PR, primary=F)
A(GAL, 'religion', 'rel.catholicism', 'official', 1065, 1071, 'Latin Christianity; the restored sees of Braga, Lamego and Tui', '拉丁基督教；复设布拉加、拉梅古与图伊主教区')
A(GAL, 'capital', 'place.santiago_de_compostela', 'seat', 1065, 1071, 'Santiago de Compostela', '圣地亚哥—德孔波斯特拉', cert=PR)
A(GAL, 'government_type', 'gov.mon', '', 1065, 1071, 'Monarchy of a son of Ferdinand I', '斐迪南一世之子之君主制')

# ------------------------------------------------------------------ 6. names, relations and unions
d.add_name(CAS, 'historiographic', 'County of Castile', '卡斯蒂利亚伯国', start=951, end=1037, source=W + ';' + BR_CAST,
           note_en='The county before Ferdinand I took the royal title (v1.19: a phase); the count list keeps the comital title to 1065', note_zh='斐迪南一世称王前之伯国（v1.19：阶段）；伯爵列表记伯爵称号至1065年')
for args, kw in [
        ((CAS, LEO, 'split_from'), dict(start='951', certainty=PR, source=W + ';' + BR_CAST, note_en='Fernán González\'s county became hereditary and autonomous after Ramiro II\'s death', note_zh='拉米罗二世卒后费尔南·冈萨雷斯之伯国世袭自治')),
        ((ARA, NAV, 'split_from'), dict(start='1035', certainty=C, source=W + ';' + BR_ARA, note_en='Ramiro I received the county of Aragon in Sancho III\'s division', note_zh='桑乔三世分国时拉米罗一世得阿拉贡伯国')),
        ((GAL, LEO, 'split_from'), dict(start='1065', certainty=C, source=W + ';' + BR_LEON, note_en='Ferdinand I\'s division gave Galicia to García II', note_zh='斐迪南一世分国以加利西亚予加西亚二世')),
        ((GAL, LEO, 'merged_into'), dict(start='1071', certainty=C, source=W + ';' + BR_LEON, note_en='Alfonso VI and Sancho II deposed García II; Alfonso held Galicia from 1072', note_zh='阿方索六世与桑乔二世废加西亚二世；1072年起归阿方索')),
        ((NAV, CAS, 'vassal_of'), dict(start='1135', end='1157', certainty=PR, source=W + ';' + BR_NAV, note_en='García Ramírez declared himself Alfonso VII\'s vassal and held Zaragoza of him (Ph2 d, D6 a)', note_zh='加西亚·拉米雷斯自称阿方索七世之藩属并受封萨拉戈萨（Ph2 d，D6 a）')),
        ((NAV, FRA, 'merged_into'), dict(start='1620', certainty=C, source=W + ';' + HER_NAV, note_en='Louis XIII\'s edict united Navarre and Béarn to the crown of France', note_zh='路易十三敕令将纳瓦拉与贝阿恩并入法兰西王室'))]:
    d.add_relation(*args, **kw)
UN = []
for name_en, name_zh, members, src, nen, nzh in [
        ('Navarre and Castile (Sancho III)', '纳瓦拉与卡斯蒂利亚（桑乔三世）', [(NAV, 1029, 1035), (CAS, 1029, 1035)], W + ';' + BR_CAST,
         'Sancho III of Pamplona governed Castile in his wife Muniadona\'s right after her brother\'s murder (1029) until his death (1035).', '潘普洛纳之桑乔三世于其妻穆尼亚多娜之弟遇刺（1029年）后凭其妻之权治理卡斯蒂利亚，至其卒（1035年）。'),
        ('León and Castile (Ferdinand I)', '莱昂与卡斯蒂利亚（斐迪南一世）', [(LEO, 1037, 1065), (CAS, 1037, 1065)], W + ';' + BR_LEON,
         'Ferdinand I, count of Castile, won León at Tamarón in his wife\'s right (1037) and divided his realms at his death (1065).', '卡斯蒂利亚伯爵斐迪南一世凭其妻之权于塔马龙之战取得莱昂（1037年），至其卒（1065年）分其诸国。'),
        ('Aragon and Navarre (the kings of Aragon and Pamplona)', '阿拉贡与纳瓦拉（阿拉贡与潘普洛纳诸王）', [(ARA, 1076, 1134), (NAV, 1076, 1134)], W + ';' + BR_ARA,
         'After the murder of Sancho IV (1076) the Navarrese chose Sancho Ramírez of Aragon; he, Peter I and Alfonso I held both kingdoms until Alfonso\'s death (1134).', '桑乔四世遇害（1076年）后纳瓦拉人推举阿拉贡之桑乔·拉米雷斯；其与佩德罗一世、阿方索一世兼领两国，至阿方索卒（1134年）。'),
        ('Aragon and Barcelona (Ramon Berenguer IV)', '阿拉贡与巴塞罗那（拉蒙·贝伦格尔四世）', [(ARA, 1137, 1162), (BCN, 1137, 1162)], W + ';' + BR_ARA,
         'Ramon Berenguer IV, count of Barcelona, ruled Aragon as prince from his betrothal to Petronilla (1137) until his death (1162), when their son Alfonso II inherited both (Crown of Aragon).', '巴塞罗那伯爵拉蒙·贝伦格尔四世自与佩特罗尼拉订婚（1137年）起以亲王身份统治阿拉贡，至其卒（1162年），其子阿方索二世兼承两国（阿拉贡联合王国）。'),
        ('Navarre and the Crown of Aragon (John II)', '纳瓦拉与阿拉贡联合王国（胡安二世）', [(NAV, 1458, 1479), (CARA, 1458, 1479)], W + ';' + TAC_NAV,
         'John II, king of Navarre in his wife Blanche\'s right and then de facto, inherited the Crown of Aragon from his brother Alfonso V (1458) and held both until his death (1479).', '胡安二世先凭其妻布兰卡之权、后事实上为纳瓦拉国王，自其兄阿方索五世继承阿拉贡联合王国（1458年），兼领两国至其卒（1479年）。')]:
    UN.append(d.add_union(name_en, name_zh, members, source=src, note_en=nen, note_zh=nzh))

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase (areas in thousand km²)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
G = dict(am='gis', ac='probable', asrc=CLIO)
def M(a, ay, aen, azh, p, py, pen, pzh, am='estimate', ac='disputed', asrc=W, pm='estimate', pc='disputed', psrc=W):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}); rough estimate.',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）；粗略估计。')
MEAS = {
  LEO: [M(78.7, 760, 'Cliopatria "Kingdom of Asturias" 755–824', 'Cliopatria“Kingdom of Asturias”755—824年', 0.25, 760, 'the Cantabrian kingdom', '坎塔布里亚山区王国', **G),
        M(123.1, 850, 'Cliopatria "Kingdom of Asturias" 825–869, with Galicia and the Leonese frontier', 'Cliopatria“Kingdom of Asturias”825—869年，含加利西亚与莱昂边区', 0.4, 850, 'Asturias, Galicia and the frontier', '阿斯图里亚斯、加利西亚与边区', **G),
        M(128.7, 890, 'Cliopatria "Kingdom of Asturias" 878–910, to the Duero and Coimbra', 'Cliopatria“Kingdom of Asturias”878—910年，至杜埃罗河与科英布拉', 0.5, 890, 'the kingdom of Alfonso III', '阿方索三世之王国', **G),
        M(134.2, 935, 'Cliopatria "Kingdom of León" 926–946 (Galicia and Asturias drawn apart 911–925)', 'Cliopatria“Kingdom of León”926—946年（911—925年加利西亚与阿斯图里亚斯分绘）', 0.7, 935, 'the kingdom', '王国', **G),
        M(144.1, 975, 'Cliopatria "Kingdom of León" 961–989', 'Cliopatria“Kingdom of León”961—989年', 0.8, 975, 'the kingdom', '王国', **G),
        M(133.3, 1043, 'Cliopatria "Kingdom of León" 1040–1045 (without Castile)', 'Cliopatria“Kingdom of León”1040—1045年（不含卡斯蒂利亚）', 0.85, 1043, 'León with Galicia and Asturias', '莱昂连同加利西亚与阿斯图里亚斯', **G),
        M(69.0, 1068, 'Cliopatria "Kingdom of León" 1066–1071 (Galicia apart)', 'Cliopatria“Kingdom of León”1066—1071年（加利西亚另绘）', 0.5, 1068, 'León without Galicia', '不含加利西亚之莱昂', **G),
        M(150, 1100, 'León with Galicia and Asturias; Cliopatria draws the union as "Kingdom of Castile" (201.8–257.2)', '莱昂连同加利西亚与阿斯图里亚斯；Cliopatria将联合王国绘为“Kingdom of Castile”（201.8—257.2）', 1.0, 1100, 'the Leonese kingdom', '莱昂王国'),
        M(155, 1140, 'León with Galicia, Asturias and the Extremadura; Cliopatria\'s "Kingdom of León" 1126–1138 (192.5) draws more of the union', '莱昂连同加利西亚、阿斯图里亚斯与埃斯特雷马杜拉；Cliopatria“Kingdom of León”1126—1138年（192.5）绘入联合王国更多部分', 1.1, 1140, 'the Leonese kingdom', '莱昂王国'),
        M(127.0, 1195, 'Cliopatria "Kingdom of León" 1188–1201', 'Cliopatria“Kingdom of León”1188—1201年', 1.0, 1195, 'the kingdom', '王国', **G)],
  CAS: [M(39.9, 985, 'Cliopatria "Kingdom of Castile" 961–1009 (the county)', 'Cliopatria“Kingdom of Castile”961—1009年（伯国）', 0.3, 985, 'the county', '伯国', **G),
        M(40, 1032, 'the county (Cliopatria 40.0 in 1010–1027; no snapshot for 1028–1039)', '伯国（Cliopatria 1010—1027年为40.0；1028—1039年无快照）', 0.32, 1032, 'the county', '伯国'),
        M(34.3, 1043, 'Cliopatria "Kingdom of Castile" 1040–1045 (Castile alone)', 'Cliopatria“Kingdom of Castile”1040—1045年（仅卡斯蒂利亚）', 0.3, 1043, 'the county', '伯国', **G),
        M(43.2, 1068, 'Cliopatria "Kingdom of Castile" 1066–1071', 'Cliopatria“Kingdom of Castile”1066—1071年', 0.35, 1068, 'the kingdom', '王国', **G),
        M(110, 1100, 'Castile with the kingdom of Toledo from 1085; Cliopatria draws the whole union', '卡斯蒂利亚连同1085年起之托莱多王国；Cliopatria绘出整个联合王国', 0.8, 1100, 'Castile and Toledo', '卡斯蒂利亚与托莱多'),
        M(120, 1145, 'Castile and Toledo to the Tagus frontier; Cliopatria "Kingdom of Castile" 1139–1146 (187.5) includes León', '卡斯蒂利亚与托莱多至塔霍河边境；Cliopatria“Kingdom of Castile”1139—1146年（187.5）含莱昂', 0.9, 1145, 'Castile and Toledo', '卡斯蒂利亚与托莱多'),
        M(106.4, 1180, 'Cliopatria "Kingdom of Castile" 1169–1187', 'Cliopatria“Kingdom of Castile”1169—1187年', 1.0, 1180, 'the kingdom', '王国', **G)],
  NAV: [M(15.4, 840, 'Cliopatria "Kingdom of Pamplona" 825–849', 'Cliopatria“Kingdom of Pamplona”825—849年', 0.1, 840, 'the Pamplona basin', '潘普洛纳盆地', **G),
        M(20, 960, 'Pamplona with Aragon (922) and La Rioja; Cliopatria draws no layer', '潘普洛纳连同阿拉贡（922年）与拉里奥哈；Cliopatria未绘', 0.15, 960, 'the kingdom', '王国'),
        M(30, 1020, 'Navarre, Aragon, Sobrarbe and Ribagorza (Castile counted apart)', '纳瓦拉、阿拉贡、索夫拉韦与里瓦戈萨（卡斯蒂利亚另计）', 0.25, 1020, 'Sancho III\'s kingdom', '桑乔三世之王国'),
        M(22, 1050, 'Navarre with La Rioja, Álava and Bureba; Aragon apart', '纳瓦拉连同拉里奥哈、阿拉瓦与布雷瓦；阿拉贡另计', 0.18, 1050, 'the kingdom', '王国'),
        M(12, 1100, 'Pamplona without La Rioja and Álava', '不含拉里奥哈与阿拉瓦之潘普洛纳', 0.12, 1100, 'the kingdom', '王国'),
        M(22.2, 1145, 'Cliopatria "Kingdom of Navarre" 1139–1201', 'Cliopatria“Kingdom of Navarre”1139—1201年', 0.15, 1145, 'the kingdom', '王国', **G),
        M(10.1, 1210, 'Cliopatria "Kingdom of Navarre" 1202–1284, after the loss of Álava and Gipuzkoa', 'Cliopatria“Kingdom of Navarre”1202—1284年，失阿拉瓦与吉普斯夸后', 0.12, 1210, 'the kingdom', '王国', **G),
        M(10.1, 1260, 'Cliopatria "Kingdom of Navarre" 1202–1284', 'Cliopatria“Kingdom of Navarre”1202—1284年', 0.13, 1260, 'the kingdom', '王国', **G),
        M(10, 1300, 'the kingdom; Cliopatria draws no layer for 1285–1332', '王国；Cliopatria 1285—1332年未绘', 0.14, 1300, 'the kingdom', '王国'),
        M(9.7, 1400, 'Cliopatria "Kingdom of Navarre" 1375–1421', 'Cliopatria“Kingdom of Navarre”1375—1421年', 0.12, 1400, 'after the Black Death', '黑死病之后', **G),
        M(9.7, 1426, 'Cliopatria "Kingdom of Navarre" 1422–1428', 'Cliopatria“Kingdom of Navarre”1422—1428年', 0.13, 1426, 'the kingdom', '王国', **G),
        M(10.5, 1500, 'the kingdom with Lower Navarre; Cliopatria draws no layer', '连同下纳瓦拉之王国；Cliopatria未绘', 0.15, 1500, 'the kingdom', '王国'),
        M(1.3, 1550, 'Lower Navarre, the merindad north of the Pyrenees', '下纳瓦拉，比利牛斯山以北之梅林达', 0.03, 1550, 'Lower Navarre', '下纳瓦拉'),
        M(1.3, 1600, 'Lower Navarre', '下纳瓦拉', 0.032, 1600, 'Lower Navarre', '下纳瓦拉')],
  ARA: [M(10.1, 1050, 'Cliopatria "Kingdom of Aragon" 1046–1084, with Sobrarbe and Ribagorza', 'Cliopatria“Kingdom of Aragon”1046—1084年，含索夫拉韦与里瓦戈萨', 0.06, 1050, 'the Pyrenean kingdom', '比利牛斯山区王国', **G),
        M(25.7, 1115, 'Cliopatria "Kingdom of Aragon" 1111–1125 (Navarre apart)', 'Cliopatria“Kingdom of Aragon”1111—1125年（纳瓦拉另计）', 0.15, 1115, 'Aragon with Huesca and Zaragoza', '阿拉贡连同韦斯卡与萨拉戈萨', **G),
        M(40, 1135, 'Aragon with Zaragoza and the Ebro, without Navarre; Cliopatria "Kingdom of Aragon" 1126–1138 (100.6) draws the union', '阿拉贡连同萨拉戈萨与埃布罗河谷，不含纳瓦拉；Cliopatria“Kingdom of Aragon”1126—1138年（100.6）绘出联合王国', 0.2, 1135, 'the kingdom', '王国'),
        M(37.8, 1145, 'Cliopatria "Kingdom of Aragon" 1139–1151', 'Cliopatria“Kingdom of Aragon”1139—1151年', 0.2, 1145, 'the kingdom', '王国', **G)],
  GAL: [M(90.3, 1068, 'Cliopatria "Kingdom of Galicia" 1066–1071, with the County of Portugal to the Mondego', 'Cliopatria“Kingdom of Galicia”1066—1071年，含至蒙德古河之葡萄牙伯国', 0.45, 1068, 'Galicia and northern Portugal', '加利西亚与葡萄牙北部', **G)]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
OURS = set()
ALL = (LEO, CAS, NAV, ARA, GAL)
for pid_ in ALL:
    if any(r['scope_id'] == pid_ for r in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    rows = ph_rows(pid_)
    assert len(rows) == len(MEAS[pid_]), (pid_, len(rows), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows, MEAS[pid_]):
        assert s <= int(v[6]) <= e and s <= int(v[1]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer or estimate in successive phases).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（相继阶段之同一图层或估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 8. events (§4a): non-derived phase boundaries, starts and ends, main wars; existing events linked
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'certain')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
PH_, ST_, EN_ = 'phase', 'start', 'end'
EVS = [
    # León
    ('Battle of Covadonga', '科瓦东加之战', 'evt.battle', 718, 722, [(LEO, 'party', ST_), (UMA, 'affected', '')], 'Pelagius\' Asturians defeated a Muslim force at Covadonga (718 or 722; Britannica: about 720), the traditional beginning of the kingdom.', '佩拉约所率阿斯图里亚斯人于科瓦东加击败穆斯林军队（718或722年；大英百科：约720年），传统上视为王国之始。', {'wikidata': 'Q957186', 'certainty': PR, 'source': W + ';' + BR_LEON}),
    ('Accession of Alfonso II of Asturias', '阿斯图里亚斯之阿方索二世即位', 'evt.succession', 791, 791, [(LEO, 'party', PH_)], 'Bermudo I abdicated after a defeat and the palatine officials elected Alfonso II, who made Oviedo the seat of the kingdom.', '贝尔穆多一世战败后退位，宫廷官员推选阿方索二世，其以奥维耶多为王国驻地。', {}),
    ('Accession of Alfonso III of Asturias', '阿斯图里亚斯之阿方索三世即位', 'evt.succession', 866, 866, [(LEO, 'party', PH_)], 'Alfonso III succeeded his father Ordoño I (866), briefly expelled by Count Fruela of Galicia.', '阿方索三世继其父奥尔多尼奥一世（866年），一度为加利西亚伯爵弗鲁埃拉所逐。', {}),
    ('Deposition of Alfonso III', '废黜阿方索三世', 'evt.coup', 910, 910, [(LEO, 'party', PH_)], 'Alfonso III\'s sons forced him to abdicate (910); García I reigned at León, Ordoño II in Galicia and Fruela II in Asturias under him.', '阿方索三世诸子迫其退位（910年）；加西亚一世驻莱昂为王，奥尔多尼奥二世与弗鲁埃拉二世于其下分治加利西亚与阿斯图里亚斯。', {}),
    ('Battle of Valdejunquera', '巴尔德洪克拉之战', 'evt.battle', 920, 920, [(LEO, 'party', ''), (NAV, 'party', ''), (COR, 'party', '')], 'Abd al-Rahman III defeated Ordoño II and Sancho I Garcés of Pamplona (26 July 920).', '阿卜杜勒-拉赫曼三世击败奥尔多尼奥二世与潘普洛纳之桑乔一世（920年7月26日）。', {'wikidata': 'Q1511005'}),
    ('Battle of Simancas', '西曼卡斯之战', 'evt.battle', 939, 939, [(LEO, 'party', ''), (COR, 'party', ''), (NAV, 'party', '')], 'Ramiro II, with the Navarrese and the Castilian counts, defeated Abd al-Rahman III\'s army at Simancas (August 939).', '拉米罗二世偕纳瓦拉人与卡斯蒂利亚诸伯爵于西曼卡斯击败阿卜杜勒-拉赫曼三世之军（939年8月）。', {'wikidata': 'Q1518266'}),
    ('Death of Ramiro II of León', '莱昂之拉米罗二世之死', 'evt.succession', 951, 951, [(LEO, 'party', PH_), (CAS, 'party', ST_)], 'Ramiro II died (January 951); in the succession struggles of Ordoño III, Sancho I and Ordoño IV Fernán González made Castile an autonomous hereditary county.', '拉米罗二世卒（951年1月）；于奥尔多尼奥三世、桑乔一世与奥尔多尼奥四世之争位中，费尔南·冈萨雷斯使卡斯蒂利亚成为自治世袭伯国。', {'source': W + ';' + BR_CAST}),
    ('Sack of Santiago de Compostela', '圣地亚哥-德孔波斯特拉之劫', 'evt.invasion', 997, 997, [(LEO, 'affected', ''), (COR, 'party', '')], 'Almanzor sacked Santiago de Compostela and carried its bells to Córdoba (August 997).', '曼苏尔劫掠圣地亚哥—德孔波斯特拉，将其钟运往科尔多瓦（997年8月）。', {'wikidata': 'Q3328613'}),
    ('Fuero de León', '莱昂法典', 'evt.reform', 1017, 1017, [(LEO, 'party', '')], 'Alfonso V\'s council at León issued the Fuero de León (1017, dated 1017 or 1020), the kingdom\'s general law and the city\'s charter.', '阿方索五世之莱昂会议颁布《莱昂法典》（1017年，或作1020年），为王国通法与城市特许状。', {'certainty': PR}),
    ('Assassination of García Sánchez of Castile', '卡斯蒂利亚之加西亚·桑切斯遇刺', 'evt.assassination', 1029, 1029, [(CAS, 'party', PH_), (NAV, 'party', '')], 'The young count was murdered at León by the Vela exiles (1029); Sancho III of Pamplona took Castile in his wife\'s right.', '年轻之伯爵于莱昂为贝拉家族流亡者所杀（1029年）；潘普洛纳之桑乔三世凭其妻之权取得卡斯蒂利亚。', {'source': W + ';' + BR_CAST}),
    ('Death of Sancho III of Pamplona', '潘普洛纳之桑乔三世之死', 'evt.partition', 1035, 1035, [(NAV, 'party', PH_), (ARA, 'party', ST_), (CAS, 'party', '')], 'Sancho III died (18 October 1035); Navarre went to García III, Castile to Ferdinand, Aragon to Ramiro I and Sobrarbe and Ribagorza to Gonzalo.', '桑乔三世卒（1035年10月18日）；纳瓦拉归加西亚三世，卡斯蒂利亚归斐迪南，阿拉贡归拉米罗一世，索夫拉韦与里瓦戈萨归贡萨洛。', {'source': W + ';' + BR_ARA}),
    ('Battle of Tamarón', '塔马龙之战', 'evt.battle', 1037, 1037, [(LEO, 'party', PH_), (CAS, 'party', PH_), (NAV, 'party', '')], 'Ferdinand of Castile and García III of Navarre defeated and killed Bermudo III (4 September 1037); Ferdinand became king of León.', '卡斯蒂利亚之斐迪南与纳瓦拉之加西亚三世击败并杀死贝尔穆多三世（1037年9月4日）；斐迪南成为莱昂国王。', {'wikidata': 'Q3544388', 'source': W + ';' + BR_LEON}),
    ('Battle of Atapuerca', '阿塔普埃尔卡之战', 'evt.battle', 1054, 1054, [(NAV, 'party', ''), (CAS, 'party', ''), (LEO, 'party', '')], 'Ferdinand I defeated and killed his brother García III of Navarre and took La Bureba (1 September 1054).', '斐迪南一世击败并杀死其兄纳瓦拉之加西亚三世，取拉布雷瓦（1054年9月1日）。', {'wikidata': 'Q1219645'}),
    ('Division of Ferdinand I\'s realms', '斐迪南一世分国', 'evt.partition', 1065, 1065, [(LEO, 'party', PH_), (CAS, 'party', PH_), (GAL, 'party', ST_)], 'At Ferdinand I\'s death (24 December 1065) Sancho II received Castile, Alfonso VI León and García II Galicia with the County of Portugal.', '斐迪南一世卒（1065年12月24日），桑乔二世得卡斯蒂利亚，阿方索六世得莱昂，加西亚二世得加利西亚与葡萄牙伯国。', {'source': W + ';' + BR_LEON}),
    ('Battle of Pedroso', '佩德罗索之战', 'evt.battle', 1071, 1071, [(GAL, 'party', '')], 'García II defeated and killed the rebel count of Portugal, Nuno Mendes (January 1071).', '加西亚二世击败并杀死叛乱之葡萄牙伯爵努诺·门德斯（1071年1月）。', {'wikidata': 'Q2889598'}),
    ('Deposition of García II of Galicia', '废黜加利西亚之加西亚二世', 'evt.invasion', 1071, 1071, [(GAL, 'affected', EN_), (LEO, 'party', ''), (CAS, 'party', '')], 'Alfonso VI invaded Galicia (May–June 1071) and Sancho II defeated García near Santarém; García fled to Seville.', '阿方索六世入侵加利西亚（1071年5—6月），桑乔二世于圣塔伦附近击败加西亚；加西亚逃往塞维利亚。', {'source': W + ';' + BR_LEON}),
    ('Battle of Golpejera', '戈尔佩赫拉之战', 'evt.battle', 1072, 1072, [(CAS, 'party', PH_), (LEO, 'party', PH_)], 'Sancho II of Castile defeated and captured Alfonso VI (January 1072) and was crowned king of León.', '卡斯蒂利亚之桑乔二世击败并俘获阿方索六世（1072年1月），加冕为莱昂国王。', {'wikidata': 'Q1243260'}),
    ('Assassination of Sancho II at Zamora', '桑乔二世于萨莫拉遇刺', 'evt.assassination', 1072, 1072, [(CAS, 'party', ''), (LEO, 'party', '')], 'Sancho II was killed besieging his sister Urraca at Zamora (6 October 1072); Alfonso VI returned to rule both kingdoms.', '桑乔二世围攻其姊乌拉卡于萨莫拉时遇刺（1072年10月6日）；阿方索六世返国兼领两国。', {}),
    ('Assassination of Sancho IV at Peñalén', '桑乔四世于佩尼亚伦遇害', 'evt.assassination', 1076, 1076, [(NAV, 'party', PH_), (ARA, 'party', PH_), (CAS, 'party', '')], 'Sancho IV of Pamplona was pushed from a cliff at Peñalén by his siblings (4 June 1076); the Navarrese chose Sancho Ramírez of Aragon and Alfonso VI took La Rioja.', '潘普洛纳之桑乔四世于佩尼亚伦为其兄弟姊妹推落悬崖（1076年6月4日）；纳瓦拉人推举阿拉贡之桑乔·拉米雷斯，阿方索六世取拉里奥哈。', {}),
    ('Siege of Toledo (1085)', '托莱多之围（1085年）', 'evt.siege', 1084, 1085, [(LEO, 'party', ''), (CAS, 'party', ''), (TOL, 'affected', '')], 'Alfonso VI took Toledo, the old Visigothic capital, from its taifa king (25 May 1085).', '阿方索六世自泰法国王手中取托莱多，西哥特旧都（1085年5月25日）。', {'wikidata': 'Q18008716'}),
    ('Battle of Sagrajas', '萨格拉哈斯之战', 'evt.battle', 1086, 1086, [(LEO, 'party', ''), (CAS, 'party', ''), (ALMV, 'party', '')], 'The Almoravid Yusuf ibn Tashfin and the taifa kings defeated Alfonso VI near Badajoz (23 October 1086).', '穆拉比特王朝之优素福·本·塔舒芬与诸泰法国王于巴达霍斯附近击败阿方索六世（1086年10月23日）。', {'wikidata': 'Q392538'}),
    ('Conquest of Zaragoza (1118)', '征服萨拉戈萨（1118年）', 'evt.siege', 1118, 1118, [(ARA, 'party', ''), (NAV, 'party', ''), (ALMV, 'affected', '')], 'Alfonso I the Battler took Zaragoza from the Almoravids (18 December 1118) and made it his capital.', '“战士”阿方索一世自穆拉比特王朝手中取萨拉戈萨（1118年12月18日），定为都城。', {'wikidata': 'Q28501135', 'source': W + ';' + BR_ARA}),
    ('Death of Urraca of León and Castile', '莱昂与卡斯蒂利亚之乌拉卡之死', 'evt.succession', 1126, 1126, [(LEO, 'party', PH_), (CAS, 'party', PH_)], 'Queen Urraca died (8 March 1126) and her son Alfonso VII, of the house of Burgundy, succeeded in León and Castile.', '乌拉卡女王卒（1126年3月8日），其子勃艮第家族之阿方索七世继位为莱昂与卡斯蒂利亚国王。', {}),
    ('Succession crisis of 1134', '1134年继承危机', 'evt.succession', 1134, 1134, [(ARA, 'party', PH_), (NAV, 'party', PH_)], 'Alfonso I died after his defeat at Fraga (7 September 1134) leaving his kingdoms to the military orders; the Aragonese raised his brother Ramiro II and the Navarrese García Ramírez.', '阿方索一世于弗拉加战败后卒（1134年9月7日），遗嘱将诸国留予骑士团；阿拉贡人拥立其弟拉米罗二世，纳瓦拉人拥立加西亚·拉米雷斯。', {}),
    ('Imperial coronation of Alfonso VII', '阿方索七世加冕为皇帝', 'evt.congress', 1135, 1135, [(LEO, 'party', ''), (CAS, 'party', ''), (NAV, 'party', '')], 'At a council in León Alfonso VII was crowned emperor of Spain (26 May 1135), with García Ramírez of Navarre among his vassals.', '阿方索七世于莱昂会议加冕为西班牙皇帝（1135年5月26日），纳瓦拉之加西亚·拉米雷斯为其封臣之一。', {}),
    ('Betrothal of Petronilla and withdrawal of Ramiro II', '佩特罗尼拉订婚与拉米罗二世退隐', 'evt.succession', 1137, 1137, [(ARA, 'party', PH_), (BCN, 'party', '')], 'By the marriage contract of Barbastro (11 August 1137) Petronilla was betrothed to Ramon Berenguer IV, to whom Ramiro II transferred authority at El Castellar (13 November 1137).', '依巴尔瓦斯特罗婚约（1137年8月11日）佩特罗尼拉许配拉蒙·贝伦格尔四世，拉米罗二世于埃尔卡斯特利亚尔将权力移交予之（1137年11月13日）。', {'source': W + ';' + BR_ARA}),
    ('Division of Alfonso VII\'s realms', '阿方索七世分国', 'evt.partition', 1157, 1157, [(LEO, 'party', PH_), (CAS, 'party', PH_), (NAV, 'party', PH_)], 'At Alfonso VII\'s death (21 August 1157) Sancho III received Castile and Ferdinand II León; the imperial overlordship over Navarre lapsed.', '阿方索七世卒（1157年8月21日），桑乔三世得卡斯蒂利亚，斐迪南二世得莱昂；对纳瓦拉之帝国宗主权随之终止。', {'source': W + ';' + BR_LEON}),
    ('Death of Ramon Berenguer IV', '拉蒙·贝伦格尔四世之死', 'evt.succession', 1162, 1162, [(ARA, 'party', EN_), (BCN, 'party', ''), (CARA, 'party', ST_)], 'Ramon Berenguer IV died at Borgo San Dalmazzo (6 August 1162); his son Alfonso II inherited Barcelona and Aragon, the Crown of Aragon.', '拉蒙·贝伦格尔四世卒于博尔戈圣达尔马佐（1162年8月6日）；其子阿方索二世继承巴塞罗那与阿拉贡，是为阿拉贡联合王国。', {'source': W + ';' + BR_ARA}),
    ('Cortes of León of 1188', '1188年莱昂议会', 'evt.congress', 1188, 1188, [(LEO, 'party', '')], 'Alfonso IX\'s curia at San Isidoro with elected town representatives issued the Decreta, "the oldest documentary manifestation of the European parliamentary system" (UNESCO).', '阿方索九世于圣伊西多罗召开有民选城镇代表之王室会议，颁布《法令》，“欧洲议会制度最古老之文献表现”（联合国教科文组织）。', {'wikidata': 'Q3773985', 'source': W + ';' + UNESCO_LEON}),
    ('Battle of Alarcos', '阿拉尔科斯之战', 'evt.battle', 1195, 1195, [(CAS, 'party', ''), (ALMH, 'party', '')], 'The Almohad caliph Abu Yusuf Yaqub al-Mansur routed Alfonso VIII at Alarcos (18 July 1195).', '穆瓦希德哈里发阿布·优素福·雅库布·曼苏尔于阿拉尔科斯大败阿方索八世（1195年7月18日）。', {'wikidata': 'Q1481920'}),
    ('Battle of Las Navas de Tolosa', '拉斯纳瓦斯德托洛萨之战', 'evt.battle', 1212, 1212, [(CAS, 'party', ''), (NAV, 'party', ''), (CARA, 'party', ''), (ALMH, 'party', '')], 'Alfonso VIII of Castile, Sancho VII of Navarre and Peter II of Aragon broke the Almohad army of al-Nasir (16 July 1212).', '卡斯蒂利亚之阿方索八世、纳瓦拉之桑乔七世与阿拉贡之佩德罗二世击溃穆瓦希德哈里发纳西尔之军（1212年7月16日）。', {'wikidata': 'Q219697'}),
    ('Treaty of Benavente', '贝纳文特条约', 'evt.unification', 1230, 1230, [(LEO, 'party', EN_), (CAS, 'party', EN_), (CCAS, 'party', ST_)], 'Alfonso IX\'s daughters Sancha and Dulce renounced León to Ferdinand III of Castile (11 December 1230): the definitive union of Castile and León.', '阿方索九世之女桑查与杜尔塞将莱昂让予卡斯蒂利亚之斐迪南三世（1230年12月11日）：卡斯蒂利亚与莱昂永久合并。', {'wikidata': 'Q5781191'}),
    # Navarre
    ('Second Battle of Roncevaux Pass', '第二次隆塞斯瓦列斯之战', 'evt.battle', 824, 824, [(NAV, 'party', ST_)], 'The Basques with the Banu Qasi destroyed a Frankish expedition under Counts Aeblus and Aznar (824); Íñigo Arista became ruler at Pamplona.', '巴斯克人联合巴努·卡西歼灭埃布卢斯与阿斯纳尔二伯爵所率法兰克远征军（824年）；伊尼戈·阿里斯塔成为潘普洛纳之统治者。', {'wikidata': 'Q4872202', 'certainty': PR}),
    ('Enthronement of Sancho I Garcés', '桑乔一世·加尔塞斯即位', 'evt.coup', 905, 905, [(NAV, 'party', PH_)], 'A coalition of neighbours (Alfonso III and the counts of Pallars) forced Fortún Garcés into a monastery and enthroned Sancho Garcés of the Jiménez house (905).', '邻邦联盟（阿方索三世与帕利亚尔斯诸伯爵）迫福尔图恩·加尔塞斯入修道院，拥立希梅内斯家族之桑乔·加尔塞斯（905年）。', {}),
    ('Accession of Sancho III of Pamplona', '潘普洛纳之桑乔三世即位', 'evt.succession', 1000, 1000, [(NAV, 'party', PH_)], 'Sancho III succeeded García Sánchez II as a minor (1000; 1004 in the list).', '桑乔三世年幼继加西亚·桑切斯二世（1000年；列表作1004年）。', {'certainty': PR, 'source': W + ';' + BR_NAV}),
    ('Marriage of Joan I of Navarre and Philip of France', '纳瓦拉之胡安娜一世与法兰西之腓力成婚', 'evt.succession', 1284, 1284, [(NAV, 'party', PH_), (FRA, 'party', '')], 'Joan I married the future Philip IV of France (16 August 1284), who ruled Navarre as Philip I in her right.', '胡安娜一世嫁未来之法王腓力四世（1284年8月16日），其凭妻权以菲利普一世之名统治纳瓦拉。', {'source': W + ';' + HER_NAV}),
    ('Accession of Joan II of Navarre', '纳瓦拉之胡安娜二世即位', 'evt.succession', 1328, 1328, [(NAV, 'party', PH_)], 'On Charles IV\'s death the Navarrese assembly invited Joan II, daughter of Louis X, and her husband Philip of Évreux (1328).', '查理四世卒，纳瓦拉议会迎立路易十世之女胡安娜二世及其夫埃夫勒的菲利普（1328年）。', {}),
    ('Accession of Blanche I and John II of Navarre', '纳瓦拉之布兰卡一世与胡安二世即位', 'evt.succession', 1425, 1425, [(NAV, 'party', PH_)], 'Charles III died (8 September 1425) and his daughter Blanche succeeded with her husband John of Aragon.', '查理三世卒（1425年9月8日），其女布兰卡与其夫阿拉贡的胡安继位。', {}),
    ('Navarrese Civil War (1451–1455)', '纳瓦拉内战（1451—1455年）', 'evt.civil_war', 1451, 1455, [(NAV, 'party', '')], 'Charles, Prince of Viana, and the Beaumontese fought John II and the Agramontese for the crown; Charles was defeated at Aibar (1451).', '维亚纳亲王查理与博蒙特派为王位与胡安二世及阿格拉蒙特派交战；查理于艾瓦尔战败（1451年）。', {'wikidata': 'Q1584610'}),
    ('Death of John II of Aragon and Navarre', '阿拉贡与纳瓦拉之胡安二世之死', 'evt.succession', 1479, 1479, [(NAV, 'party', PH_), (CARA, 'party', '')], 'John II died (20 January 1479); Navarre passed to his daughter Eleanor and, at her death three weeks later, to her grandson Francis Phoebus, Aragon to Ferdinand II.', '胡安二世卒（1479年1月20日）；纳瓦拉归其女莱昂诺尔，三周后莱昂诺尔卒，传其孙弗朗西斯·菲比斯，阿拉贡归斐迪南二世。', {}),
    ('Spanish conquest of Iberian Navarre', '西班牙征服伊比利亚纳瓦拉', 'evt.invasion', 1512, 1524, [(NAV, 'affected', PH_), (CARA, 'party', ''), (CCAS, 'party', '')], 'The Duke of Alba took Pamplona for Ferdinand II of Aragon (July 1512); Navarre south of the Pyrenees was annexed to Castile (1515) and the recovery attempts failed (1512, 1516, 1521–1524).', '阿尔瓦公爵为阿拉贡之斐迪南二世攻取潘普洛纳（1512年7月）；比利牛斯山以南之纳瓦拉并入卡斯蒂利亚（1515年），收复之举均告失败（1512、1516、1521—1524年）。', {'wikidata': 'Q3312328', 'source': W + ';' + BR_NAV}),
    ('Henry III of Navarre becomes king of France', '纳瓦拉之亨利三世即位为法王', 'evt.succession', 1589, 1589, [(NAV, 'party', PH_), (FRA, 'party', '')], 'On Henry III of France\'s murder (2 August 1589) Henry III of Navarre succeeded as Henry IV of France.', '法王亨利三世遇刺（1589年8月2日），纳瓦拉之亨利三世继位为法王亨利四世。', {'source': W + ';' + HER_NAV})]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    kw = dict(kw); src = kw.pop('source', W)
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw))
d.link_event('E04526', NAV, 'party', PH_, source=W + ';' + HER_NAV)
d.link_event('E04536', NAV, 'affected', EN_, source=W + ';' + HER_NAV)

# ------------------------------------------------------------------ 9. flags (§7c, strict): none attested for any of the five

# ------------------------------------------------------------------ 10. administrations (W10): none (al-Andalus and its governors before 718 belong to B10a)

# ------------------------------------------------------------------ 11. records (exclusions.csv; D1 a, D4 a; C050, C057, C059)
XS = []
for name_en, name_zh, s, e, sp, ep, outcome, rel, src, ren, rzh in [
        ('Leonese sub-kingdoms of Galicia and Asturias (910–929)', '莱昂之加利西亚与阿斯图里亚斯分国（910—929年）', 910, 929, '', '', 'i5_v3', LEO, W + ';' + TAC_LEON,
         'Tested (S259, screening C059; D1 a): after Alfonso III\'s deposition Ordoño II ruled Galicia (910–914) and Fruela II Asturias (910–924) under García I at León, "Asturian primacy" being recognised and Fruela "subordinate to the king of León"; both later succeeded to the whole. Sancho Ordóñez ruled Galicia (926–929) by agreement with Alfonso IV, presiding with him over an assembly of the whole kingdom (927). Members of one realm under a recognised head (S184 R4 a), without external action of their own (V3).',
         '已检验（S259，筛选C059；D1 a）：阿方索三世被废后，奥尔多尼奥二世（910—914年）与弗鲁埃拉二世（910—924年）分治加利西亚与阿斯图里亚斯，居莱昂之加西亚一世之下，“阿斯图里亚斯之首要地位”获承认，弗鲁埃拉“从属于莱昂国王”；二人后皆承袭全国。桑乔·奥多尼斯依与阿方索四世之协议统治加利西亚（926—929年），并与之共同主持全国大会（927年）。为有公认首领之一国之成员（S184 R4 a），无自身对外行动（V3）。'),
        ('County of Aragon (809–922)', '阿拉贡伯国（809—922年）', 809, 922, '', '', 'i5_v3', NAV, W,
         'Tested (S259, screening C050; D4 a): a Frankish march county around Jaca under Aznar Galíndez I (809–820); García the Bad was installed as a vassal by Pamplona (820), and Galindo Aznárez I was restored only on accepting Íñigo Arista\'s suzerainty (844); his heirs married into Pamplona and the Banu Qasi and the county was absorbed into the Pamplonese crown at Galindo Aznárez II\'s death (922), governed by royal appointees. Under D4 b it would be a polity 844–922 as a Pamplonese vassal (Ph2 d).',
         '已检验（S259，筛选C050；D4 a）：哈卡一带之法兰克边区伯国，阿斯纳尔·加林德斯一世治下（809—820年）；“坏人”加西亚由潘普洛纳立为藩属（820年），加林多·阿斯纳雷斯一世仅于接受伊尼戈·阿里斯塔宗主权后复位（844年）；其后嗣与潘普洛纳及巴努·卡西联姻，加林多·阿斯纳雷斯二世卒（922年）后伯国并入潘普洛纳王国，由国王任命之伯爵治理。依D4 b则844—922年为潘普洛纳藩属之政体（Ph2 d）。'),
        ('First County of Portugal (868–1071)', '第一葡萄牙伯国（868—1071年）', 868, 1071, '', '', 'i5_v3', LEO, W,
         'Tested (S259, screening C057): Vímara Peres was made count of the land between the Limia and the Douro by Alfonso III after taking Porto (868); his house held the county by inheritance (Gonzalo Menéndez styled himself magnus dux), but within the Leonese kingdom and, in its divisions, Galicia: its counts served as royal armigers and regents (Menendo González) and made no war or treaty of their own, until García II killed the rebel Nuno Mendes at Pedroso (1071).',
         '已检验（S259，筛选C057）：维马拉·佩雷斯取波尔图（868年）后受阿方索三世封为利马河与杜罗河间之伯爵；其家族世袭伯国（贡萨洛·梅嫩德斯自称“大公”），然始终在莱昂王国内，分国时在加利西亚：其伯爵任国王掌旗官与摄政（梅嫩多·冈萨雷斯），无自身之战争与条约，至加西亚二世于佩德罗索击杀叛乱之努诺·门德斯（1071年）。'),
        ('Second County of Portugal (1096–1128)', '第二葡萄牙伯国（1096—1128年）', 1096, 1128, '', '', 'i5_v3', POR, W,
         'Tested (S259, screening C057): Alfonso VI granted Portugal and Coimbra to his son-in-law Henry of Burgundy (1096); Henry\'s widow Theresa ruled for Afonso Henriques, briefly styling herself queen, until Urraca defeated her (1121) and forced her into feudal subservience to León. The county counts as a polity only from Afonso Henriques\' victory at São Mamede (1128), the start of the Kingdom of Portugal (P00528).',
         '已检验（S259，筛选C057）：阿方索六世以葡萄牙与科英布拉授予其婿勃艮第的亨利（1096年）；亨利之遗孀特蕾莎为阿方索·恩里克斯执政，一度自称女王，至乌拉卡击败之（1121年）并迫其对莱昂称臣。伯国仅自阿方索·恩里克斯于圣马梅德之胜（1128年）起方为政体，即葡萄牙王国（P00528）之始。')]:
    XS.append(d.add_exclusion(name_en=name_en, name_zh=name_zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep, region_id=SE, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren, reason_zh=rzh))

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21, cloned 2026-11-22)
for pid_, name, rel, q, nen, nzh in [
        (LEO, 'Kingdom of Asturias', 'contains', 'Q231392', 'Snapshots 724–925 (78.3 to 128.7 thousand km²; 911–925 only Asturias, 29.4, with León and Galicia drawn apart)', '快照724—925年（7.83万至12.87万平方公里；911—925年仅绘阿斯图里亚斯，2.94万，莱昂与加利西亚另绘）'),
        (LEO, 'Kingdom of León', 'contains', 'Q175276', 'Snapshots 911–1235 with gaps (59.6 to 192.5; date_check: no layer 1034–1039, 1046–1065 or 1072–1125, when Cliopatria draws the union as "Kingdom of Castile"; continues to 1235, the polity ends 1230)', '快照911—1235年，有缺（5.96万至19.25万；date_check：1034—1039、1046—1065与1072—1125年无图层，其时Cliopatria将联合王国绘为“Kingdom of Castile”；延至1235年，本政权止于1230年）'),
        (LEO, 'Kingdom of Galicia', 'contains', 'Q303421', 'Snapshots 911–921, 1034–1039 and 1111–1125 (46.2 to 90.2) are Galicia within León (D1 a); 1066–1071 is P02137', '快照911—921、1034—1039与1111—1125年（4.62万至9.02万）为莱昂境内之加利西亚（D1 a）；1066—1071年为P02137'),
        (GAL, 'Kingdom of Galicia', 'part', 'Q303421', 'Snapshot 1066–1071 (90.3 thousand km²); the layer\'s other snapshots are Galicia within León', '快照1066—1071年（9.03万平方公里）；该图层其余快照为莱昂境内之加利西亚'),
        (CAS, 'Kingdom of Castile', 'same', 'Q179293', 'Snapshots 961–1235 (34.3 to 257.2 thousand km²; date_check: Cliopatria starts in 961, the polity c. 951; 1046–1065 and 1072–1125 draw Ferdinand I\'s and Alfonso VI\'s whole realms; continues to 1235)', '快照961—1235年（3.43万至25.72万平方公里；date_check：Cliopatria始于961年，本政权约951年；1046—1065与1072—1125年绘斐迪南一世与阿方索六世之全境；延至1235年）'),
        (NAV, 'Kingdom of Pamplona', 'contains', 'Q200262', 'Snapshots 825–865 (15.4 to 15.7 thousand km²); no layer 866–1138', '快照825—865年（1.54万至1.57万平方公里）；866—1138年无图层'),
        (NAV, 'Kingdom of Navarre', 'contains', 'Q200262', 'Snapshots 1139–1428 with gaps (22.2 to 9.7 thousand km²; date_check: no layer 1285–1332 or after 1428; Lower Navarre 1512–1620 not drawn)', '快照1139—1428年，有缺（2.22万至0.97万平方公里；date_check：1285—1332年及1428年后无图层；1512—1620年之下纳瓦拉未绘）'),
        (ARA, 'Kingdom of Aragon', 'same', 'Q199442', 'Snapshots 1015–1168 (2.5 to 100.6 thousand km²; date_check: Cliopatria starts in 1015 with Ramiro\'s lands under Sancho III and continues to 1168; 1126–1138 draws the union with Navarre)', '快照1015—1168年（0.25万至10.06万平方公里；date_check：Cliopatria始于1015年桑乔三世治下拉米罗之领地，延至1168年；1126—1138年绘出与纳瓦拉之联合）')]:
    d.set_crosswalk(pid_, name, relation=rel, wikidata=q, note_en=nen, note_zh=nzh, source=CLIO)

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
# Anchors compared: Western Qin (no. 6: C C C C C C, a typical small state); Kamakura shogunate 1221–1274 (no. 5: C B B C B C);
# Kingdom of Benin 1440–1600 (no. 18: B B B B B B); Republic of Venice 1205–1508 (no. 21: A B A B A B).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LTD = ('C', 'Limited evidence; a typical small state of its age assumed (G5).', '证据有限；按同期典型小国评定（G5）。')
NT = g('C', 'Standard techniques of the region.', '本区域通行技术。')
ORD = g('C', 'Ordinary for its time.', '同时代一般水平。')
RT = {
  LEO: [CC(LTD, g('C', 'Covadonga and Alfonso I\'s raids into the Duero valley.', '科瓦东加之战与阿方索一世袭掠杜埃罗河谷。'), g('C', 'Little surviving work before Alfonso II.', '阿方索二世前遗存甚少。'), NT,
           g('C', 'Elective kingship with usurpations.', '选举王位，间有篡夺。'), LTD),
        CC(g('C', 'Pastoral and farming economy of the mountains.', '山区畜牧与农业经济。'), g('C', 'Held off the emirate\'s raids and the Vikings.', '抵御埃米尔国之袭掠与维京人。'),
           g('B', 'Asturian pre-Romanesque (Naranco) and the cult of St James.', '阿斯图里亚斯前罗马式建筑（纳兰科）与圣雅各崇拜。'), NT, g('C', 'A court on the Toledan model; hereditary from 842.', '仿托莱多之宫廷；842年起世袭。'), ORD),
        CC(g('C', 'Resettlement to the Duero opened new land.', '向杜埃罗河之移民开拓新地。'), g('B', 'Took Porto, Coimbra and Zamora; won at Polvoraria.', '取波尔图、科英布拉与萨莫拉；胜于波尔沃拉里亚。'),
           g('B', 'The Asturian chronicles and the Victory Cross.', '阿斯图里亚斯编年史与胜利十字架。'), NT, g('C', 'Strong king, deposed by his sons.', '强君，终为诸子所废。'), ORD),
        CC(g('C', 'Frontier resettlement continued.', '边区移民持续。'), g('B', 'Simancas (939) checked the caliphate.', '西曼卡斯之战（939年）遏制哈里发国。'), g('C', 'Mozarabic churches and scriptoria.', '莫扎拉布式教堂与抄经坊。'), NT,
           g('C', 'Sub-kings and succession wars.', '分国王与继承战争。'), ORD),
        CC(g('C', 'War and tribute to Córdoba.', '战争与向科尔多瓦纳贡。'), g('D', 'Almanzor sacked León and Santiago.', '曼苏尔劫掠莱昂与圣地亚哥。'), g('B', 'Mozarabic Beatus manuscripts and the Fuero de León.', '莫扎拉布式《贝亚图斯》抄本与《莱昂法典》。'), NT,
           g('D', 'Depositions, regencies and rival kings.', '废立、摄政与对立君主。'), ORD),
        CC(g('B', 'Parias from the taifas filled the treasury.', '诸泰法之贡金充实国库。'), g('B', 'Atapuerca and the conquest of Coimbra.', '阿塔普埃尔卡之战与征服科英布拉。'), g('B', 'San Isidoro and early Romanesque.', '圣伊西多罗与早期罗马式建筑。'), NT,
           g('B', 'A strong king over two crowns.', '统驭两国之强君。'), ORD),
        CC(g('C', 'Parias shared with his brothers.', '贡金为诸兄弟所分。'), g('C', 'War between the brothers.', '兄弟间之战争。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('D', 'Fratricidal war and exile.', '兄弟相残与流亡。'), ORD),
        CC(g('B', 'Parias, Toledo and the pilgrim road.', '贡金、托莱多与朝圣之路。'), g('B', 'Took Toledo but lost Sagrajas and Uclés.', '取托莱多，然败于萨格拉哈斯与乌克莱斯。'),
           g('B', 'Romanesque Santiago cathedral and Cluniac reform.', '罗马式圣地亚哥主教座堂与克吕尼改革。'), NT, g('C', 'Urraca\'s reign torn by civil war.', '乌拉卡之世内战不已。'), ORD),
        CC(g('B', 'Towns and trade on the pilgrim road.', '朝圣路上之城镇与贸易。'), g('B', 'Almería (1147) and the Tagus frontier held.', '阿尔梅里亚（1147年）与守住塔霍河边境。'), g('B', 'Toledo\'s translators and the Romanesque.', '托莱多翻译家与罗马式建筑。'), NT,
           g('B', 'Imperial overlordship over the Christian kings.', '对诸基督教国王之帝国宗主权。'), ORD),
        CC(g('C', 'Wool and towns, behind Castile.', '羊毛与城镇，逊于卡斯蒂利亚。'), g('B', 'Took Cáceres, Mérida and Badajoz.', '取卡塞雷斯、梅里达与巴达霍斯。'), g('B', 'Salamanca\'s schools and León cathedral begun.', '萨拉曼卡学院与莱昂主教座堂始建。'), NT,
           g('A', 'The Cortes of 1188, the oldest record of European parliamentarism (UNESCO).', '1188年议会，欧洲议会制最古之记录（联合国教科文组织）。'),
           g('B', 'The Decreta guaranteed home, property and appeal to justice.', '《法令》保障住宅、财产与司法申诉。'))],
  CAS: [CC(g('C', 'Frontier farming and herding.', '边区农牧。'), g('C', 'Fought Córdoba; a count captured (995).', '与科尔多瓦交战；一伯爵被俘（995年）。'), g('C', 'Monasteries of Arlanza and Cardeña.', '阿兰萨与卡德尼亚修道院。'), NT,
           g('C', 'Hereditary counts with local fueros.', '世袭伯爵与地方法典。'), g('C', 'Peasant knights by the Castrojeriz charter.', '依卡斯特罗赫里斯特许状之农民骑士。')),
        CC(LTD, g('C', 'Under Sancho III\'s protection.', '受桑乔三世保护。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('C', 'Ruled by the Navarrese king for his son.', '由纳瓦拉国王为其子代治。'), LTD),
        CC(g('B', 'Parias from the taifas.', '诸泰法之贡金。'), g('B', 'Atapuerca and the lands won from Navarre.', '阿塔普埃尔卡之战与得自纳瓦拉之地。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('B', 'United with León under a strong king.', '于强君之下与莱昂联合。'), ORD),
        CC(g('C', 'Parias from Zaragoza.', '萨拉戈萨之贡金。'), g('B', 'Won the brothers\' war with the Cid as alférez.', '以熙德为掌旗官赢得兄弟之战。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('C', 'A short reign ended by murder.', '短暂在位，以遇刺告终。'), ORD),
        CC(g('B', 'Toledo and the parias.', '托莱多与贡金。'), g('B', 'Took Toledo; the Cid\'s Valencia.', '取托莱多；熙德之巴伦西亚。'), g('B', 'Toledo\'s Arabic learning opened to the Latins.', '托莱多之阿拉伯学术向拉丁世界开放。'), NT,
           g('C', 'Civil war under Urraca.', '乌拉卡时之内战。'), ORD),
        CC(g('B', 'Toledo\'s markets and the frontier towns.', '托莱多之市场与边境城镇。'), g('B', 'Calatrava and Almería.', '卡拉特拉瓦与阿尔梅里亚。'), g('B', 'The School of Translators of Toledo.', '托莱多翻译学院。'),
           g('B', 'Arabic science and astronomy translated at Toledo.', '托莱多翻译阿拉伯科学与天文学。'), g('B', 'Imperial overlordship.', '帝国宗主权。'), ORD),
        CC(g('B', 'Wool, Burgos merchants and resettled towns.', '羊毛、布尔戈斯商人与新建城镇。'), g('A', 'Las Navas de Tolosa (1212) broke the Almohads.', '拉斯纳瓦斯德托洛萨之战（1212年）击溃穆瓦希德王朝。'),
           g('B', 'The studium of Palencia and Las Huelgas.', '帕伦西亚学院与拉斯韦尔加斯修道院。'), g('B', 'The Toledo translations continued.', '托莱多翻译延续。'), g('B', 'Survived a long regency; towns at the curia.', '历经长期摄政；城镇参与王室会议。'), ORD)],
  NAV: [CC(LTD, g('C', 'With the Banu Qasi against the Franks and Córdoba.', '联合巴努·卡西对抗法兰克与科尔多瓦。'), g('C', 'Little surviving work.', '遗存甚少。'), NT, g('C', 'Kings dependent on their Muslim kin.', '诸王倚赖其穆斯林姻亲。'), LTD),
        CC(g('C', 'Mountain farming and the Rioja.', '山区农业与拉里奥哈。'), g('C', 'Lost Valdejunquera; won the Rioja.', '败于巴尔德洪克拉；得拉里奥哈。'), g('B', 'The Codex Vigilanus and San Millán.', '《维吉拉抄本》与圣米扬修道院。'), NT, g('C', 'Stable kings under Queen Toda.', '托达王后时诸王稳定。'), ORD),
        CC(g('C', 'The first Navarrese coinage.', '纳瓦拉首批铸币。'), g('B', 'Hegemony over Castile, León and the Pyrenean counties.', '称霸卡斯蒂利亚、莱昂与比利牛斯诸伯国。'), g('B', 'Cluniac monasteries and the pilgrim road.', '克吕尼修道院与朝圣之路。'), NT,
           g('B', '"King of the Spains", ruling several realms.', '“诸西班牙之王”，兼治数国。'), ORD),
        CC(g('C', 'Parias from Zaragoza.', '萨拉戈萨之贡金。'), g('C', 'Defeated at Atapuerca.', '败于阿塔普埃尔卡。'), g('C', 'Santa María la Real of Nájera.', '纳赫拉之圣玛丽亚王家修道院。'), NT, g('C', 'A king murdered by his siblings.', '国王为兄弟姊妹所害。'), ORD),
        CC(g('C', 'Pilgrim towns with Frankish settlers (Estella).', '有法兰克移民之朝圣城镇（埃斯特利亚）。'), g('B', 'Shared in Huesca, Zaragoza and Tudela.', '参与取韦斯卡、萨拉戈萨与图德拉。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('C', 'Ruled by the Aragonese kings.', '由阿拉贡诸王统治。'), ORD),
        CC(g('C', 'Ordinary economy.', '经济一般。'), g('C', 'Wars with Aragon.', '与阿拉贡之战。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('D', 'A vassal king of Alfonso VII.', '阿方索七世之藩属国王。'), ORD),
        CC(g('C', 'Town fueros and pilgrim trade.', '城镇法典与朝圣贸易。'), g('C', 'Lost Álava and Gipuzkoa; shared in Las Navas.', '失阿拉瓦与吉普斯夸；参与拉斯纳瓦斯之战。'), g('C', 'Romanesque of Estella and Sangüesa.', '埃斯特利亚与桑格萨之罗马式建筑。'), NT, g('C', 'Kings of Navarre bound by fueros.', '受法典约束之纳瓦拉国王。'), ORD),
        CC(g('C', 'Ordinary economy.', '经济一般。'), g('C', 'A crusade to Tunis (1270).', '十字军远征突尼斯（1270年）。'), g('B', 'Theobald I, a celebrated trouvère.', '蒂博一世，著名之游吟诗人。'), NT,
           g('B', 'The Fuero General bound the king by oath.', '《纳瓦拉通用法典》以誓约约束国王。'), ORD),
        CC(g('C', 'Ordinary economy.', '经济一般。'), g('C', 'No notable campaigns.', '无重要战事。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('D', 'Absentee kings ruling through governors.', '国王不在国内，经总督治理。'), ORD),
        CC(g('C', 'Ordinary economy; the Black Death.', '经济一般；黑死病。'), g('C', 'Charles II in the Hundred Years\' War.', '查理二世参与百年战争。'), g('B', 'The palace of Olite and Pamplona cathedral\'s Gothic.', '奥利特宫与潘普洛纳主教座堂之哥特式建筑。'), NT,
           g('C', 'Cortes and the Privilege of Union (1423).', '议会与联合特权（1423年）。'), ORD),
        CC(g('C', 'Ordinary economy.', '经济一般。'), g('D', 'Civil war between king and heir.', '国王与王储之内战。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('D', 'Usurpation and civil war.', '篡位与内战。'), g('D', 'Factional war of Agramontese and Beaumontese.', '阿格拉蒙特派与博蒙特派之派系战争。')),
        CC(g('C', 'Ordinary economy.', '经济一般。'), g('D', 'Lost Upper Navarre to Ferdinand II.', '上纳瓦拉失于斐迪南二世。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('D', 'Minority kings and factions.', '幼主与派系。'), ORD),
        CC(g('C', 'A small mountain land.', '山区小邦。'), g('D', 'Failed to recover Upper Navarre.', '收复上纳瓦拉未果。'), g('B', 'Leizarraga\'s Basque New Testament (1571).', '莱萨拉加之巴斯克语新约（1571年）。'), NT, g('C', 'Own estates and laws under the Albrets.', '阿尔布雷家族治下有自身等级会议与法律。'), ORD),
        CC(g('C', 'A small mountain land.', '山区小邦。'), g('C', 'No notable campaigns of its own.', '无自身重要战事。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('D', 'An absentee king of France.', '不在国内之法王。'), ORD)],
  ARA: [CC(LTD, g('B', 'Took Sobrarbe and Ribagorza; Barbastro.', '取索夫拉韦与里瓦戈萨；巴尔瓦斯特罗。'), g('C', 'Jaca cathedral, early Romanesque.', '哈卡主教座堂，早期罗马式建筑。'), NT, g('C', 'A petty king, steward at first.', '小王，初为管领人。'), LTD),
        CC(g('C', 'The Ebro valley won.', '得埃布罗河谷。'), g('A', 'Took Huesca and Zaragoza, won Cutanda and raided Andalusia.', '取韦斯卡与萨拉戈萨，胜于库坦达并远征安达卢斯。'), g('C', 'Ordinary output.', '文化产出一般。'), NT,
           g('C', 'Warrior kings over two realms.', '统治两国之武王。'), ORD),
        CC(g('C', 'Ordinary economy.', '经济一般。'), g('D', 'Zaragoza lost for a time to Alfonso VII.', '萨拉戈萨一度失于阿方索七世。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('D', 'A monk-king in a succession crisis.', '继承危机中之修士国王。'), ORD),
        CC(g('C', 'Ordinary economy.', '经济一般。'), g('B', 'Tortosa, Lleida and Fraga taken.', '取托尔托萨、莱里达与弗拉加。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('B', 'A dynastic union that kept each realm\'s institutions.', '保存各国制度之王朝联合。'), ORD)],
  GAL: [CC(g('C', 'Parias from Badajoz and Seville.', '巴达霍斯与塞维利亚之贡金。'), g('C', 'Won at Pedroso, then lost the kingdom.', '胜于佩德罗索，旋失王国。'), g('C', 'Ordinary output.', '文化产出一般。'), NT, g('D', 'Royal authority slipped; a bishop murdered.', '王权旁落；主教遇刺。'), ORD)]}
SRC_R = {LEO: W + ';' + BR_LEON, CAS: W + ';' + BR_CAST, NAV: W + ';' + BR_NAV, ARA: W + ';' + BR_ARA, GAL: W + ';' + BR_LEON}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in ALL:
    rows = ph_rows(pid_)
    assert len(rows) == len(RT[pid_]), (pid_, len(rows), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows, RT[pid_]):
        rate(sid, gr, SRC_R[pid_])
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 14. nominal years asserted (standards v1.44, V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
for pid_ in ALL:
    print(pid_, 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| unions', UN)
