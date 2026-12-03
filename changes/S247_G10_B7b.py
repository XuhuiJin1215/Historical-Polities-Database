"""S247 — S3-G10-B7b: the eastern and southern great fiefs of France (standards v1.57; S239 R1 a). Adds the County of Toulouse, the
County of Flanders, the Duchy of Burgundy under the Richardine and Robertian dukes and the Capetian duchy (D5 a), the County of
Champagne; tests Béarn (D6 a: added), Lorraine after the Treaty of Nuremberg (D7 a: three polities, §3.3) and Sedan (D8 a: added);
records Stanisław's Lorraine (1737–1766); re-checks France's measures against the B7b starts (Burgundy before 1032, Champagne's
start and end, Béarn in the Foix layer, Lorraine in the demesne layer) and re-grades the phases whose area moves; personal unions,
dated attributes, per-phase measures (Cliopatria v0.21, cloned 2026-11-20), events, crosswalk and ratings.
PROPOSED 2026-11-20 (S247). Report notes/sessions/2026-11-20-S247-G10-B7b.md. Template: changes/S246_G10_B7a.py.

W11 (revised S199): this script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Toulouse's start: 'a' 849 (Fredelo, then his brother Raymond I: the house of Rouergue held the county by its own succession, with
     Humfrid's seizure 863–865 and Bernard Plantevelue's grant, 877–886 in the enwiki list, as contested years) | 'b' c. 886 (Odo).
  D2 Toulouse's end: 'a' 1249 (Raymond VII's death; Alphonse of Poitiers, the king's brother, held it by the Treaty of Paris as a
     member of the crown; nominal end 1271) | 'b' 1271.
  D3 Champagne's start: 'a' 1022 (Odo II of Blois inherited Troyes and Meaux; the standards row) | 'b' 956 (the Herbertian counts).
  D4 Champagne's end: 'a' 1314 (Louis X's accession; Champagne in personal union with France from 1284, as Navarre, U0002) | 'b' 1284.
  D5 Burgundy before 1032: 'a' added as its own polity, c. 880–1004 (Richard the Justiciar's duchy, held by his line and by marriage
     by the Robertian dukes; the royal years 1004–1032 exceed the 25-year limit of §3.3) | 'b' recorded `i1`.
  D6 Béarn (S239 C079): 'a' added 1347–1620 (Gaston Fébus held it "from God"; own estates, law, army and diplomacy; unions with Navarre
     1479–1620 and France 1589–1620) | 'b' recorded `i1`.
  D7 Lorraine after 1542 (S239 C086): 'a' three polities under §3.3 (1542–1634, 1661–1670, 1697–1737: the French occupations of
     1634–1661 and 1670–1697 each exceed 25 years) | 'b' one polity with two gaps (needs a §3.3 amendment) | 'c' recorded.
  D8 Sedan (S239 C088): 'a' added 1560–1642 (sovereign principality with its own fortress, coinage, laws and treaties; war with
     Louis XIII at La Marfée, 1641) | 'b' recorded `i1` with the sovereign enclaves (X0969).

Run from the repo root:  python changes/S247_G10_B7b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S247')
DATE = '2026-11-20'
W = 'enwiki'
WE = 'reg.west_europe'
CLIO = 'cliopatria'
FRA, NAV, HRE, TRIP = 'P00339', 'P00333', 'P00338', 'P00506'
TAG = ('S3-G10-B7b (S247): ', 'S3-G10-B7b（S247）：')

# ------------------------------------------------------------------ sources (search extracts read 2026-11-20)
B_TOU, EB_TOU, TAC_TOU, B_GUY, LAR_PH4, B_FLA, B_CHA, TAC_CHA, B_BUR, B_PHR, HER_NAV, ENC_LOR, EBS_LOR, SEN_SED = (
    'britannica_toulouse_county', 'eb1911_counts_toulouse', 'tacitus_toulouse', 'britannica_guy_flanders', 'larousse_philippe_iv',
    'britannica_flanders', 'britannica_champagne', 'tacitus_champagne', 'britannica_burgundy_history', 'britannica_philip_rouvres',
    'heraldica_navarre_bearn', 'encyclopedia_com_lorraine', 'ebsco_lorraine', 'senat_sedan_sovereignty')
for args in [
        (B_TOU, 'Encyclopaedia Britannica, "Toulouse (medieval county, France)" and "Raymond VII" (read through search extracts, S247)',
         'https://www.britannica.com/place/Toulouse-medieval-county-France', DATE,
         'Raymond VII (d. 1249) left the countship to his son-in-law Alphonse of Poitiers, on whose death in 1271 it was annexed to the French crown.'),
        (EB_TOU, 'Encyclopaedia Britannica (11th edition), "Counts of Toulouse" (wehd.com transcription; read through a search extract, S247)',
         'https://wehd.com/bios/Counts_of_Toulouse.html', DATE,
         'From Raymond I the counts were the greatest lords in southern France; on the death of Alphonse and Joan in 1271 the inheritance lapsed to the crown.'),
        (TAC_TOU, 'Tacitus Historical Atlas, "Counts of Toulouse" (tacitus.nu; read through a search extract, S247)',
         'https://www.tacitus.nu/historical-atlas/regents/france/toulouse.htm', DATE,
         'The county became hereditary in the house of Rouergue in the middle of the 9th century and was de facto independent until the Albigensian crusade.'),
        (B_GUY, 'Encyclopaedia Britannica, "Guy, count of Flanders" (read through a search extract, S247)', 'https://britannica.com/biography/Guy-count-of-Flanders', DATE,
         'Philip IV invaded and conquered Flanders in 1300; Guy and his sons were taken to Paris and Flanders was ruled as a French dependency until the Treaty of Athis-sur-Orge (1305).'),
        (LAR_PH4, 'Larousse, Encyclopédie, "Philippe IV le Bel" (read through a search extract, S247)', 'https://www.larousse.fr/encyclopedie/personnage/wd/137969', DATE,
         'In May–June 1301 Philip the Fair visited the Flemish towns and named Jacques de Châtillon governor of the county; Châtillon fell at Courtrai (1302).'),
        (B_FLA, 'Encyclopaedia Britannica, "Flanders (medieval principality)" (read through search extracts, S247)',
         'https://britannica.com/place/Flanders-medieval-principality-and-historical-region-Europe', DATE,
         'Baldwin I married Charles the Bald\'s daughter in 862 and was appointed count of Flanders; Louis II died in 1384 leaving Flanders to his daughter Margaret, whose husband Philip the Bold succeeded.'),
        (B_CHA, 'Encyclopaedia Britannica, "Champagne" (history; read through search extracts, S247)', 'https://www.britannica.com/print/article/105130', DATE,
         'The conflict between the counts and the kings ended in 1284 with Joan\'s marriage to the future Philip IV; when her son became Louis X in 1314, Champagne was united to the crown.'),
        (TAC_CHA, 'Tacitus Historical Atlas, "Champagne" (tacitus.nu; read through a search extract, S247)', 'https://tacitus.nu/historical-atlas/regents/france/champagne.htm', DATE,
         'The de facto independence of Champagne closed when the heiress married the heir to the French throne (1284); it was united with the royal domain in 1314.'),
        (B_BUR, 'Encyclopaedia Britannica, "Burgundy: History" (read through a search extract, S247)', 'https://www.britannica.com/place/Burgundy/History', DATE,
         'The duchy formed in 1032, though smaller than its 10th-century predecessor, remained in the Capetian family until 1361, when John II reunited it with the crown domain.'),
        (B_PHR, 'Encyclopaedia Britannica, "Philip I, duke of Burgundy" (read through a search extract, S247)', 'https://britannica.com/biography/Philip-I-duke-of-Burgundy', DATE,
         'Philip of Rouvres, last Capetian duke (1349–61); his mother Joan of Boulogne, later wife of John II, ruled his lands during his minority until her death in 1360.'),
        (HER_NAV, 'F. Velde, "France, Navarre, Béarn and Andorra" (heraldica.org; read through a search extract, S247)', 'https://heraldica.org/topics/france/navarre.htm', DATE,
         'Louis XIII united and incorporated the crown and state of Navarre and the state and sovereignty of Béarn by an edict of October 1620, registered at Pau on 20 October.'),
        (ENC_LOR, 'Encyclopedia of the Early Modern World, "Lorraine, Duchy of" (encyclopedia.com; read through a search extract, S247)',
         'https://encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/lorraine-duchy', DATE,
         'The Treaty of Nuremberg (August 1542) recognised Lorraine\'s independence for imperial taxes; excepting the 1660s, French occupation lasted from 1634 to 1697, when Louis XIV restored the duchy.'),
        (EBS_LOR, 'EBSCO Research Starters, "Lorraine Becomes Part of France" (read through a search extract, S247)', 'https://www.ebsco.com/research-starters/law/lorraine-becomes-part-france', DATE,
         'The Treaty of Vienna installed Stanisław I as duke, the duchy to revert to the French crown at his death (1766); French troops occupied Lorraine 1670–1697.'),
        (SEN_SED, 'Archives du Sénat, fonds 3FPM0132, inventory of memoirs on the principality of Sedan and its sovereignty (1584, 1641, 1643; read through a search extract, S247)',
         'https://archives.senat.fr/pdf/GdSite/Registres_des_archives/FR_SENAT_3FPM0132_partie1.pdf', DATE,
         'Memoirs touching the principality of Sedan and its sovereignty (1584), against it, and on the sovereignty of Sedan and Raucourt (1643).')]:
    d.add_source(*args)


def P(s, e, en, zh, nen, nzh):
    n = abs((int(e) if e != '' else 2026) - int(s))
    if n < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    if n > 150 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Long phase: ' + nen, '长阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the English Wikipedia API, 2026-11-20)
for pid, en, zh, nen, nzh, men, mzh, c, lat, lon, q in [
        ('place.bruges', 'Bruges', '布鲁日', 'Seat of the counts of Flanders', '佛兰德伯爵之驻地', 'Bruges', '布鲁日', 'BEL', '51.2093', '3.2247', 'Q12994'),
        ('place.ghent', 'Ghent', '根特', 'Castle of the counts of Flanders (Gravensteen)', '佛兰德伯爵之城堡（伯爵城堡）', 'Ghent', '根特', 'BEL', '51.0536', '3.7253', 'Q1296'),
        ('place.troyes', 'Troyes', '特鲁瓦', 'Seat of the counts of Champagne', '香槟伯爵之驻地', 'Troyes', '特鲁瓦', 'FRA', '48.2997', '4.0792', 'Q5489'),
        ('place.dijon', 'Dijon', '第戎', 'Seat of the dukes of Burgundy', '勃艮第公爵之驻地', 'Dijon', '第戎', 'FRA', '47.3167', '5.0167', 'Q7003'),
        ('place.pau', 'Pau', '波城', 'Capital of the sovereign principality of Béarn from 1464', '1464年起为贝阿恩主权公国之首都', 'Pau', '波城', 'FRA', '43.3', '-0.37', 'Q132671'),
        ('place.orthez', 'Orthez', '奥尔泰兹', 'Seat of the viscounts of Béarn (Moncade castle)', '贝阿恩子爵之驻地（蒙卡德城堡）', 'Orthez', '奥尔泰兹', 'FRA', '43.4883', '-0.7708', 'Q244248'),
        ('place.nancy', 'Nancy', '南锡', 'Capital of the dukes of Lorraine', '洛林公爵之首都', 'Nancy', '南锡', 'FRA', '48.6936', '6.1846', 'Q40898'),
        ('place.luneville', 'Lunéville', '吕内维尔', 'Residence of the dukes of Lorraine during the French occupation of Nancy (1702–1714)', '法军占据南锡期间（1702—1714年）洛林公爵之驻地',
         'Lunéville', '吕内维尔', 'FRA', '48.5894', '6.5017', 'Q208794'),
        ('place.sedan', 'Sedan', '色当', 'Château and capital of the princes of Sedan', '色当王公之城堡与首都', 'Sedan', '色当', 'FRA', '49.7034', '4.9388', 'Q184371')]:
    d.add_term('places', id=pid, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=c, lat=lat, lon=lon, wikidata=q, source=W)
d.add_term('titles', id='title.viscount_zijue', en='Viscount', zh='子爵', gender='m', source=W)
d.add_term('titles', id='title.viscountess', en='Viscountess', zh='女子爵', gender='f', source=W)
COUNT, COUNTESS, DUKE, DUCHESS, REGENT_N, QREGENT = 'title.count_bojue', 'title.countess', 'title.duke_gongjue', 'title.duchess', 'title.regent_shezheng', 'title.queen_regent'
VISC, VISCESS, PRINCE, PRINCESS = 'title.viscount_zijue', 'title.viscountess', 'title.prince_wanggong', 'title.princess_nvwanggong'

# ------------------------------------------------------------------ 1. adds (S239 R1 a; D1–D8 a)
def ADD(fields, spans, phases, src, why, codes='FRA'):
    base = {'region_id': WE, 'lineage_id': '', 'qualifier_en': '', 'qualifier_zh': '', 'present_day_codes': codes, 'evidence_tier': 'A'}
    base.update(fields)
    return d.add_polity(fields=base, spans=spans, phases=phases, ratings={}, source=src, reason_en=TAG[0] + why)
def SP(s, e, sp, ep, cert, src, en, zh, tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': (TAG[0] if tag else '') + en, 'note_zh': (TAG[1] if tag else '') + zh}

# ---- County of Toulouse 849–1215, 1216–1249 (D1 a, D2 a)
TOU_PH = [
    P(849, 924, 'Counts of the house of Rouergue', '鲁埃格家族诸伯爵',
      'From Charles the Bald\'s grant of Toulouse to Fredelo (849): his brother Raymond I and Raymond\'s sons held Toulouse, Rouergue and Quercy against Humfrid of Gothia (863–865) and Bernard Plantevelue; Odo and Raymond II, until Raymond II\'s death (924).',
      '自秃头查理以图卢兹授弗雷德洛（849年）起：其弟雷蒙一世及雷蒙诸子据图卢兹、鲁埃格与凯尔西，抵御哥特侯洪弗里德（863—865年）与贝尔纳·普朗特韦吕；厄德与雷蒙二世，至雷蒙二世卒（924年）止。'),
    P(924, 1037, 'Raymond Pons to William Taillefer', '自雷蒙·蓬斯至削铁者威廉',
      'From Raymond III Pons (924), who defeated the Hungarians (924) and styled himself prince of Aquitaine: little-known counts of the mid-10th century and William III Taillefer, who married Emma of Provence, until his death (1037).',
      '自雷蒙三世·蓬斯（924年）起，其击败匈牙利人（924年）并自称阿基坦亲王：10世纪中叶事迹少传之诸伯爵，及娶普罗旺斯之埃玛之削铁者纪尧姆三世，至其卒（1037年）止。'),
    P(1037, 1105, 'Pons, William IV and Raymond of Saint-Gilles', '蓬斯、纪尧姆四世与圣吉勒的雷蒙',
      'From Pons (1037): William IV held Toulouse and his brother Raymond Saint-Gilles and the march of Provence; Raymond IV, sole count from 1094 with Rouergue, led the southern army of the First Crusade, until his death before Tripoli (1105).',
      '自蓬斯（1037年）起：纪尧姆四世据图卢兹，其弟雷蒙据圣吉勒与普罗旺斯边区；雷蒙四世1094年起独为伯爵并领鲁埃格，率第一次十字军南路大军，至其卒于的黎波里城下（1105年）止。'),
    P(1105, 1194, 'Bertrand, Alfonso Jordan and Raymond V', '贝特朗、阿方斯·茹尔丹与雷蒙五世',
      'From Bertrand (1105), count of Tripoli from 1109: William IX of Aquitaine held Toulouse twice (1098–1101, 1114–1119); Alfonso Jordan and Raymond V, patron of the troubadours, fought Aquitaine, Barcelona and Henry II (homage 1173), until Raymond V\'s death (1194).',
      '自1109年起兼为的黎波里伯爵之贝特朗（1105年）起：阿基坦之纪尧姆九世两度据图卢兹（1098—1101、1114—1119年）；阿方斯·茹尔丹与游吟诗人之赞助者雷蒙五世与阿基坦、巴塞罗那及亨利二世交战（1173年效忠），至雷蒙五世卒（1194年）止。'),
    P(1194, 1215, 'Raymond VI and the Albigensian Crusade', '雷蒙六世与阿尔比十字军',
      'From Raymond VI (1194): the Cathar church spread in his lands; after the murder of the legate (1208) the Albigensian Crusade took Béziers and Carcassonne (1209), defeated Raymond and Peter II of Aragon at Muret (1213), until the crusaders entered Toulouse (1215).',
      '自雷蒙六世（1194年）起：清洁派教会于其领地蔓延；教皇使节遇害（1208年）后，阿尔比十字军取贝济耶与卡尔卡松（1209年），于米雷败雷蒙与阿拉贡之佩德罗二世（1213年），至十字军入图卢兹（1215年）止。'),
    P(1216, 1249, 'Raymond VI and Raymond VII after the crusade', '十字军之后之雷蒙六世与雷蒙七世',
      'From Raymond VII\'s capture of Beaucaire (1216): Toulouse retaken (1217) and Simon de Montfort killed before it (1218); Louis VIII\'s crusade (1226), the Treaty of Paris (1229), Raymond VII\'s rising with Henry III (1242), until his death (1249).',
      '自雷蒙七世攻取博凯尔（1216年）起：收复图卢兹（1217年），西蒙·德·蒙福尔战死城下（1218年）；路易八世之十字军（1226年），巴黎条约（1229年），雷蒙七世联合亨利三世起兵（1242年），至其卒（1249年）止。')]
TOU = ADD({'name_en': 'County of Toulouse', 'name_zh': '图卢兹伯国', 'enwiki': 'County of Toulouse', 'wikidata': 'Q1334322', 'founder_en': 'Fredelo', 'founder_zh': '弗雷德洛'},
          [SP(849, 1215, 'exact', 'exact', 'probable', W + ';' + TAC_TOU + ';' + EB_TOU, (
              'S239 C046; R1 a (a lay peerage; the fiefs count from formation); D1 a. From Charles the Bald\'s grant of Toulouse to Fredelo of Rouergue '
              '(849), whose brother Raymond I and his descendants held it by their own succession; Humfrid of Gothia\'s seizure (863–865) and Bernard '
              'Plantevelue\'s royal grant (877–886 in the enwiki list; other lists give Odo from 872) are contested years, not a change of polity, since '
              'the house kept Rouergue and Quercy. The counts ruled Toulouse, Rouergue, Quercy, Albi and from 1094 the march of Provence, with their own '
              'wars and alliances (Aquitaine, Barcelona and Aragon, England). Interrupted (1215) when the Albigensian crusaders under Simon de Montfort '
              'entered Toulouse; the Fourth Lateran Council and Philip II gave him the county (1215–1216), an outsider installed by a crusade (V1). '
              'Evidence tier A.'), (
              'S239 C046；R1 a（世俗贵族院爵领；大封国自形成起计）；D1 a。始于秃头查理以图卢兹授鲁埃格之弗雷德洛（849年），其弟雷蒙一世及其后裔以自身继承据之；哥特侯洪弗里德之夺取'
              '（863—865年）与贝尔纳·普朗特韦吕之王授（英文维基列表作877—886年；他表作厄德自872年起）为有争之年，非政权更替，因家族仍据鲁埃格与凯尔西。诸伯统治图卢兹、鲁埃格、凯尔西、'
              '阿尔比，1094年起兼领普罗旺斯边区，自有战争与同盟（阿基坦、巴塞罗那与阿拉贡、英格兰）。1215年阿尔比十字军在西蒙·德·蒙福尔率领下入图卢兹，政权中断；第四次拉特兰会议与'
              '腓力二世将伯国授予蒙福尔（1215—1216年），系十字军自外扶立之人（V1）。证据等级A。')),
           SP(1216, 1249, 'exact', 'exact', 'certain', W + ';' + B_TOU + ';' + EB_TOU, (
              'After a gap (1215–1216: Simon de Montfort, installed by the Albigensian crusade, held the county), Raymond VII, son and heir of Raymond VI, '
              'landed at Marseille and took Beaucaire (24 August 1216) in the march of Provence that the Lateran Council had reserved to him; Raymond VI '
              're-entered Toulouse (September 1217) and Montfort was killed besieging it (1218); his son Amaury renounced the county (1224). Louis VIII\'s '
              'crusade (1226) and the Treaty of Paris (1229) left Raymond VII the county of Toulouse, his heiress Joan to marry Alphonse of Poitiers. '
              'Ends 1249: at Raymond VII\'s death the county passed to Alphonse, the king\'s brother, who governed it from Paris with Poitou as a member of '
              'the crown (S184 R4 a reading; D2 a). Nominal end: 1271 (Alphonse and Joan died and the county was annexed to the crown).'), (
              '经中断（1215—1216年：阿尔比十字军扶立之西蒙·德·蒙福尔据伯国）后，雷蒙六世之子与继承人雷蒙七世于马赛登陆，取拉特兰会议为其保留之普罗旺斯边区之博凯尔（1216年8月24日）；'
              '雷蒙六世重入图卢兹（1217年9月），蒙福尔围城时战死（1218年）；其子阿莫里放弃伯国（1224年）。路易八世之十字军（1226年）与巴黎条约（1229年）使雷蒙七世保有图卢兹伯国，其女继承人'
              '让娜须嫁普瓦捷的阿方斯。1249年终：雷蒙七世卒，伯国归国王之弟阿方斯，其与普瓦图一并自巴黎治理，为王室之成员（S184 R4 a之解读；D2 a）。名义终止：1271年（阿方斯与让娜卒，伯国并入王室）。'), tag=False)],
          TOU_PH, W + ';' + TAC_TOU, 'County of Toulouse 849–1215, 1216–1249 (R1 a; D1 a, D2 a)')

# ---- County of Flanders 862–1300, 1302–1384
FLA_PH = [
    P(862, 965, 'Baldwin I to Arnulf I', '自鲍德温一世至阿努尔夫一世',
      'From Baldwin I\'s marriage to Judith, daughter of Charles the Bald (862): the margraves fortified Ghent and Bruges against the Norse; Baldwin II took the Boulonnais and Ternois, Arnulf I held Artois and Ostrevant, until his death (964) and his grandson\'s succession (965).',
      '自鲍德温一世娶秃头查理之女朱迪丝（862年）起：诸边侯于根特与布鲁日筑城抵御北欧人；鲍德温二世取布洛涅与泰鲁阿讷地区，阿努尔夫一世据阿图瓦与奥斯特勒旺，至其卒（964年）及其孙继位（965年）止。'),
    P(965, 1071, 'Arnulf II to Arnulf III', '自阿努尔夫二世至阿努尔夫三世',
      'From Arnulf II (965), a minor: Baldwin IV took imperial Valenciennes and Zeeland in fief (Imperial Flanders); Baldwin V was guardian of Philip I of France (1060–1067) and father-in-law of William the Conqueror, until Arnulf III fell at Cassel (1071).',
      '自幼年继位之阿努尔夫二世（965年）起：鲍德温四世自帝国受封瓦朗谢讷与泽兰（帝国佛兰德）；鲍德温五世为法王腓力一世之监护人（1060—1067年）及征服者威廉之岳父，至阿努尔夫三世战殁于卡塞勒（1071年）止。'),
    P(1071, 1128, 'Robert the Frisian to William Clito', '自弗里斯兰人罗贝尔至克利托威廉',
      'From Robert the Frisian\'s victory at Cassel (1071): Robert II on the First Crusade; Baldwin VII and Charles the Good, murdered in Bruges (1127); William Clito, imposed by Louis VI, was resisted by the towns, until his death (1128).',
      '自弗里斯兰人罗贝尔胜于卡塞勒（1071年）起：罗贝尔二世参加第一次十字军；鲍德温七世与于布鲁日遇刺之好人查理（1127年）；路易六世所扶立之克利托威廉遭诸城抵制，至其卒（1128年）止。'),
    P(1128, 1191, 'House of Alsace', '阿尔萨斯家族',
      'From Thierry of Alsace (1128), recognised by the towns and by Louis VI: four crusades; Philip of Alsace held Vermandois by marriage (1167–1185), built Gravelines and Nieuwpoort and was guardian of Philip II, until his death at Acre (1191).',
      '自为诸城与路易六世所承认之阿尔萨斯的蒂埃里（1128年）起：四度参加十字军；阿尔萨斯的腓力以婚姻领韦尔芒杜瓦（1167—1185年），建格拉沃利讷与纽波特，为腓力二世之监护人，至其卒于阿卡（1191年）止。'),
    P(1191, 1244, 'Hainaut counts and Joan of Constantinople', '埃诺系伯爵与君士坦丁堡的让娜',
      'From Margaret I and Baldwin VIII (1191), who lost Artois to France: Baldwin IX became Latin emperor (1204); Joan\'s husband Ferrand of Portugal was captured at Bouvines (1214) and held to 1227, Joan ruling alone, until her death (1244).',
      '自失阿图瓦于法国之玛格丽特一世与鲍德温八世（1191年）起：鲍德温九世成为拉丁皇帝（1204年）；让娜之夫葡萄牙的费朗于布汶被俘（1214年），被囚至1227年，让娜独治，至其卒（1244年）止。'),
    P(1244, 1300, 'Margaret II and Guy of Dampierre', '玛格丽特二世与当皮埃尔的居伊',
      'From Margaret II (1244): the war of the Flanders and Hainaut succession, decided by Louis IX for the Dampierres (1246, 1256); Guy of Dampierre allied with Edward I (1297) against Philip IV, until the French conquest (1300).',
      '自玛格丽特二世（1244年）起：佛兰德与埃诺继承战争，路易九世裁定归当皮埃尔家族（1246、1256年）；当皮埃尔的居伊联合爱德华一世（1297年）对抗腓力四世，至法国征服（1300年）止。'),
    P(1302, 1346, 'Courtrai to Louis of Nevers', '自科特赖克至讷韦尔的路易',
      'From the Battle of the Golden Spurs (1302): the Treaty of Athis-sur-Orge (1305) and the loss of Walloon Flanders (1312); Louis of Nevers, restored by Philip VI at Cassel (1328), and the revolt of Jacob van Artevelde, until Louis fell at Crécy (1346).',
      '自金马刺之役（1302年）起：阿蒂斯-絮尔-奥尔日条约（1305年）与失瓦隆佛兰德（1312年）；腓力六世于卡塞勒复其位（1328年）之讷韦尔的路易与雅各布·范·阿特维尔德之起事，至路易战殁于克雷西（1346年）止。'),
    P(1346, 1384, 'Louis of Male', '马勒的路易',
      'From Louis of Male (1346): he gained Mechelen and Antwerp (1357) and Artois and the Free County of Burgundy (1382), married his heiress to Philip the Bold (1369); the Ghent revolt and Roosebeke (1382), until his death (1384).',
      '自马勒的路易（1346年）起：取梅赫伦与安特卫普（1357年），得阿图瓦与勃艮第自由伯国（1382年），以其女继承人嫁大胆腓力（1369年）；根特起事与罗斯贝克之役（1382年），至其卒（1384年）止。')]
FLA = ADD({'name_en': 'County of Flanders', 'name_zh': '佛兰德伯国', 'enwiki': 'County of Flanders', 'wikidata': 'Q157070', 'founder_en': 'Baldwin I', 'founder_zh': '鲍德温一世'},
          [SP(862, 1300, 'exact', 'exact', 'certain', W + ';' + B_FLA + ';' + B_GUY, (
              'S239 C047; R1 a (a lay peerage, identified in 1224). From Baldwin I\'s marriage to Judith, daughter of Charles the Bald (862), after which '
              'the king appointed him count; his descendants and their heirs by marriage (the houses of Flanders, Alsace, Hainaut and Dampierre) ruled with '
              'their own wars, alliances and towns, holding Imperial Flanders, Zeeland and later Namur of the Empire. Interrupted when Philip IV, who had '
              'declared the county annexed (1297), conquered it and took Guy of Dampierre and his sons prisoner (May 1300); the king ruled it through his '
              'governor Jacques de Châtillon. Evidence tier A.'), (
              'S239 C047；R1 a（世俗贵族院爵领，1224年可考）。始于鲍德温一世娶秃头查理之女朱迪丝（862年），其后国王任其为伯爵；其后裔及以婚姻继承者（佛兰德、阿尔萨斯、埃诺与当皮埃尔诸家族）'
              '自有战争、同盟与城市而统治，并自帝国领有帝国佛兰德、泽兰及其后之那慕尔。1297年宣布兼并伯国之腓力四世于1300年5月征服之，俘当皮埃尔的居伊及其诸子，政权中断；国王经其总督雅克·德·沙蒂永统治。证据等级A。')),
           SP(1302, 1384, 'exact', 'exact', 'certain', W + ';' + B_GUY + ';' + LAR_PH4, (
              'After a gap (1300–1302: Philip IV annexed the county and governed it through Jacques de Châtillon), the Bruges Matins (18 May 1302) and the '
              'victory of the Flemish towns at Courtrai (11 July 1302) restored the count\'s government under Guy\'s sons John and Guy of Namur and his '
              'grandson William of Jülich; the Treaty of Athis-sur-Orge (1305) recognised Robert of Béthune, who had led it in his father\'s name. '
              'Ends 1384: Louis of Male\'s death left Flanders, Artois and the Free County to his daughter Margaret and her husband Philip the Bold, duke of '
              'Burgundy; the county continues as part of the Burgundian State (S239 R5 a, set in B8).'), (
              '经中断（1300—1302年：腓力四世兼并伯国并经雅克·德·沙蒂永治理）后，布鲁日晨祷（1302年5月18日）与佛兰德诸城于科特赖克之胜（1302年7月11日）在居伊之子那慕尔的约翰与居伊及其孙'
              '于利希的纪尧姆率领下恢复伯爵之政府；阿蒂斯-絮尔-奥尔日条约（1305年）承认曾以其父之名主事之贝蒂讷的罗贝尔。1384年终：马勒的路易卒，佛兰德、阿图瓦与自由伯国归其女玛格丽特及其夫勃艮第公爵'
              '大胆腓力；伯国此后为勃艮第国家之一部（S239 R5 a，于B8确定）。'), tag=False)],
          FLA_PH, W + ';' + B_FLA, 'County of Flanders 862–1300, 1302–1384 (R1 a)', codes='BEL;FRA;NLD')

# ---- Duchy of Burgundy (Richardine and Robertian dukes) c. 880–1004 (D5 a)
BUE_PH = [
    P(880, 923, 'Richard the Justiciar and Rudolph', '司法者理查与鲁道夫',
      'From Richard\'s countship of Autun (880): he gathered the counties west of the Saône, defeated the Norse at Chartres (911) and was styled duke of Burgundy (918); his son Rudolph succeeded (921), until his election as king of the Franks (923).',
      '自理查任欧坦伯爵（880年）起：其聚合索恩河以西诸伯国，于沙特尔败北欧人（911年），称勃艮第公爵（918年）；其子鲁道夫继位（921年），至其被选为法兰克国王（923年）止。'),
    P(923, 956, 'Hugh the Black and Gilbert', '黑于格与吉尔贝',
      'From Hugh the Black (923), Richard\'s younger son, while Rudolph was king: Hugh the Great of the Robertians tried to subject the duchy (from 943) but kept it separate; Gilbert of Autun, until his death (956).',
      '自理查之幼子黑于格（923年）起，其时鲁道夫为王：罗贝尔家族之大于格试图使公国从属（943年起），终使其保持分立；欧坦的吉尔贝，至其卒（956年）止。'),
    P(956, 1004, 'Robertian dukes', '罗贝尔家族诸公',
      'From Otto (956), Hugh the Great\'s son and Gilbert\'s son-in-law: Otto and Henry the Venerable, brothers of Hugh Capet, maintained the duchy\'s independence; Henry\'s adopted heir Otto-William fought Robert II for it, until the king took the duchy (1004).',
      '自大于格之子、吉尔贝之女婿奥托（956年）起：于格·卡佩之弟奥托与可敬者亨利保持公国之独立；亨利之养子继承人奥托-威廉与罗贝尔二世相争，至国王取公国（1004年）止。')]
BUE = ADD({'name_en': 'Duchy of Burgundy', 'name_zh': '勃艮第公国', 'qualifier_en': 'Richardine and Robertian dukes', 'qualifier_zh': '理查家族与罗贝尔家族诸公',
           'founder_en': 'Richard the Justiciar', 'founder_zh': '司法者理查'},
          [SP(880, 1004, 'circa', 'exact', 'probable', W + ';' + B_BUR, (
              'S239 C066 (the earlier dukes tested); R1 a (the fiefs count from formation); D5 a. Richard the Justiciar, count of Autun from 880, gathered '
              'the counties of the western Burgundian lands into a duchy and was styled dux Burgundiae by 918; his line (Rudolph, king 923–936, and Hugh '
              'the Black) and, through Gilbert\'s daughter, the Robertian brothers of Hugh Capet (Otto 956–965, Henry the Venerable 965–1002) held it by '
              'their own succession and "maintained the duchy\'s independence" (enwiki); Britannica calls the duchy of 1032 "smaller than its 10th-century '
              'predecessor". The appanage reading (S184 R4 a) does not apply: Henry inherited from his brother, not by royal grant. Ends 1004: on Henry\'s '
              'death (1002) Robert II took the duchy from his adopted heir Otto-William by war (Dijon only in 1016) and held it as royal domain until he '
              'granted it to his son Henry (1016); the Capetian duchy of 1032 is a polity of its own (28 years, §3.3). No enwiki article or QID for this '
              'period alone. Evidence tier A.'), (
              'S239 C066（检验较早之诸公）；R1 a（大封国自形成起计）；D5 a。880年起为欧坦伯爵之司法者理查将勃艮第西部诸伯国聚为公国，918年前已称勃艮第公爵；其世系（鲁道夫，923—936年为王，'
              '及黑于格）与经吉尔贝之女而继之于格·卡佩之兄弟（奥托956—965年、可敬者亨利965—1002年）以自身继承据之，并“保持公国之独立”（英文维基）；不列颠百科称1032年之公国“小于其10世纪之前身”。'
              '采邑解读（S184 R4 a）不适用：亨利继承自其兄，非王授。1004年终：亨利卒（1002年）后，罗贝尔二世以战争自其养子继承人奥托-威廉手中夺取公国（第戎迟至1016年），作为王领据有，至授予其子'
              '亨利（1016年）；1032年之卡佩系公国另为政权（相隔28年，§3.3）。此时期无专门之英文维基条目或QID。证据等级A。'))],
          BUE_PH, W + ';' + B_BUR, 'Duchy of Burgundy (Richardine and Robertian dukes) c. 880–1004 (R1 a; D5 a)')

# ---- County of Champagne 1022–1314 (D3 a, D4 a)
CHA_PH = [
    P(1022, 1089, 'Odo II and the counts of Troyes and Meaux', '厄德二世与特鲁瓦及莫城伯爵',
      'From Odo II of Blois\'s inheritance of Troyes and Meaux (1022): he sought the crowns of Italy and Burgundy and fell at Bar (1037); his son Stephen and grandson Odo held Troyes and Meaux, which Theobald of Blois reunited with Blois (1066), until his death (1089).',
      '自布卢瓦的厄德二世继承特鲁瓦与莫城（1022年）起：其谋取意大利与勃艮第王位，战殁于巴尔（1037年）；其子艾蒂安与其孙厄德领特鲁瓦与莫城，布卢瓦的蒂博将之与布卢瓦重新合并（1066年），至其卒（1089年）止。'),
    P(1089, 1152, 'Hugh and Theobald II', '于格与蒂博二世',
      'From the division of Theobald\'s lands (1089): Hugh, count of Troyes, first styled himself count of Champagne and joined the Templars (1125); his nephew Theobald II united Champagne with Blois and Meaux and founded the fairs, until his death (1152).',
      '自蒂博领地之分割（1089年）起：特鲁瓦伯爵于格首称香槟伯爵并加入圣殿骑士团（1125年）；其侄蒂博二世合香槟与布卢瓦、莫城，开创集市，至其卒（1152年）止。'),
    P(1152, 1201, 'Henry the Liberal and his sons', '慷慨者亨利及其诸子',
      'From Henry the Liberal (1152): a palace, chancery and accounts at Troyes made Champagne a territorial state; Marie of France\'s court of Chrétien de Troyes; Henry II became king of Jerusalem (1192), and Theobald III, until his death (1201).',
      '自慷慨者亨利（1152年）起：特鲁瓦之宫殿、文书院与账簿使香槟成为领土国家；法兰西的玛丽之宫廷有克雷蒂安·德·特鲁瓦；亨利二世成为耶路撒冷国王（1192年），及蒂博三世，至其卒（1201年）止。'),
    P(1201, 1274, 'Theobald IV and the kings of Navarre', '蒂博四世与纳瓦拉诸王',
      'From Theobald IV\'s posthumous birth (1201), under Blanche of Navarre\'s regency: the War of the Succession of Champagne (1216–1222); Theobald inherited Navarre (1234) and led the Barons\' Crusade; Theobald V and Henry III, until Henry\'s death (1274).',
      '自蒂博四世遗腹而生（1201年）、纳瓦拉的布兰卡摄政起：香槟继承战争（1216—1222年）；蒂博继承纳瓦拉（1234年）并率男爵十字军；蒂博五世与亨利三世，至亨利卒（1274年）止。'),
    P(1274, 1314, 'Joan and the union with France', '让娜与法国共主',
      'From Joan (1274), a child under her mother\'s and Edmund of Lancaster\'s regency: her marriage to the future Philip IV (1284) joined Champagne to the French crown in personal union; she led an army against the count of Bar (1297); Louis, until his accession as Louis X (1314).',
      '自处其母与兰开斯特的埃德蒙摄政下之幼女让娜（1274年）起：其嫁未来之腓力四世（1284年），使香槟与法国王室成为君合国；其率军抗巴尔伯爵（1297年）；路易，至其即位为路易十世（1314年）止。')]
CHA = ADD({'name_en': 'County of Champagne', 'name_zh': '香槟伯国', 'enwiki': 'County of Champagne', 'wikidata': 'Q546266', 'founder_en': 'Odo II of Blois', 'founder_zh': '布卢瓦的厄德二世'},
          [SP(1022, 1314, 'exact', 'exact', 'certain', W + ';' + B_CHA + ';' + TAC_CHA, (
              'S239 C064; R1 a (a lay peerage, identified in 1216); D3 a, D4 a. From Odo II of Blois\'s inheritance of the counties of Troyes and Meaux from '
              'the Herbertian counts (1022), the start set by the I5 row; the house of Blois held Troyes and Meaux with Blois and Chartres together or in '
              'branches (1037–1066, 1089–1125) until Henry the Liberal (1152), under whom the county "emerged as a distinct political entity" (Evergates). '
              'The Herbertian counts of Troyes and Meaux (956–1022), a branch of Vermandois, are among the minor counties (X0963). From 1234 its counts '
              'were kings of Navarre (personal union, §3.2); Joan\'s marriage to the future Philip IV (1284) made a personal union with France (U0002, '
              'with Navarre), Champagne keeping its own administration and the Grands Jours of Troyes. Ends 1314: her son Louis, count from 1305, became '
              'king as Louis X and the county was united to the crown. Nominal end: 1361 (John II formally united Champagne and Brie to the crown). '
              'Evidence tier A.'), (
              'S239 C064；R1 a（世俗贵族院爵领，1216年可考）；D3 a，D4 a。始于布卢瓦的厄德二世自赫伯特系伯爵继承特鲁瓦与莫城二伯国（1022年），此起点依I5表；布卢瓦家族或合或分（1037—1066、1089—1125年）'
              '兼领特鲁瓦、莫城与布卢瓦、沙特尔，至慷慨者亨利（1152年），伯国于其时“成为独立之政治实体”（埃弗盖茨）。特鲁瓦与莫城之赫伯特系伯爵（956—1022年）为韦尔芒杜瓦之支系，列于小伯国（X0963）。'
              '1234年起其伯爵兼为纳瓦拉国王（君合国，§3.2）；让娜嫁未来之腓力四世（1284年），与法国成君合国（U0002，与纳瓦拉同），香槟仍自有行政与特鲁瓦大审院。1314年终：1305年起为伯爵之其子路易'
              '即位为路易十世，伯国并入王室。名义终止：1361年（约翰二世正式将香槟与布里并入王室）。证据等级A。'))],
          CHA_PH, W + ';' + B_CHA, 'County of Champagne 1022–1314 (R1 a; D3 a, D4 a)')

# ---- Duchy of Burgundy (Capetian dukes) 1032–1361
BUC_PH = [
    P(1032, 1103, 'Robert I to Odo I', '自罗贝尔一世至厄德一世',
      'From Henry I\'s grant of the duchy to his brother Robert (1032), to hold in freehold and pass to his heirs: the dukes restored the ducal demesne amid the castellans and Cluny\'s immunity; Hugh I abdicated for Cluny (1079), Odo I, until his death on crusade (1103).',
      '自亨利一世以公国授其弟罗贝尔（1032年），永久领有并传其后嗣起：诸公于城堡主与克吕尼豁免权之间恢复公爵领地；于格一世退位入克吕尼（1079年），厄德一世，至其卒于十字军途中（1103年）止。'),
    P(1103, 1218, 'Hugh II to Odo III', '自于格二世至厄德三世',
      'From Hugh II (1103): Cîteaux and the Cistercian expansion in the duchy; Hugh III fought Philip II (1186) and died at Acre (1192); Odo III fought at Bouvines for the king, until his death (1218).',
      '自于格二世（1103年）起：熙笃会与其于公国之扩展；于格三世与腓力二世交战（1186年），卒于阿卡（1192年）；厄德三世为国王战于布汶，至其卒（1218年）止。'),
    P(1218, 1315, 'Hugh IV to Hugh V', '自于格四世至于格五世',
      'From Hugh IV (1218), under Alice of Vergy\'s regency: he bought Chalon and Auxonne (1237) and the title of king of Thessalonica (1266); Robert II, chamberlain of France; Hugh V, until his death (1315).',
      '自于格四世（1218年，韦尔吉的阿利克丝摄政）起：购得沙隆与欧索讷（1237年）及帖撒罗尼迦国王称号（1266年）；法国侍从长罗贝尔二世；于格五世，至其卒（1315年）止。'),
    P(1315, 1361, 'Odo IV and Philip of Rouvres', '厄德四世与鲁夫尔的腓力',
      'From Odo IV (1315): he gained Artois and the Free County by marriage (1330); the Black Death; his grandson Philip of Rouvres succeeded as a child under Joan of Boulogne and John II, until his death without heirs (1361).',
      '自厄德四世（1315年）起：以婚姻得阿图瓦与自由伯国（1330年）；黑死病；其孙鲁夫尔的腓力幼年继位，由布洛涅的让娜与约翰二世监护，至其无嗣而卒（1361年）止。')]
BUC = ADD({'name_en': 'Duchy of Burgundy', 'name_zh': '勃艮第公国', 'qualifier_en': 'Capetian dukes', 'qualifier_zh': '卡佩系诸公',
           'enwiki': 'Duchy of Burgundy', 'wikidata': 'Q4712', 'founder_en': 'Robert I', 'founder_zh': '罗贝尔一世'},
          [SP(1032, 1361, 'exact', 'exact', 'certain', W + ';' + B_BUR + ';' + B_PHR, (
              'S239 C066; R1 a (the premier lay peer). From Henry I\'s grant of the duchy to his brother Robert (1032) "to enjoy the freehold thereof" and pass '
              'it to his heirs; the younger Capetian line ruled it with its own courts, coinage, wars and crusades (Hugh III against Philip II, 1186; '
              'Thessalonica, 1266), loyal in its foreign policy to the kings (Britannica). The earlier duchy (c. 880–1004) is its own polity (D5 a). '
              'John II governed the duchy for his stepson Philip of Rouvres (1350–1360), a guardianship within the house, not a gap. Ends 1361: Philip '
              'died without heirs and the duchy passed to John II by proximity of blood; John granted it to his son Philip the Bold as an appanage (1363), '
              'the beginning of the Burgundian State (S239 R5 a, set in B8). Evidence tier A.'), (
              'S239 C066；R1 a（首席世俗贵族）。始于亨利一世以公国授其弟罗贝尔（1032年），“永久领有”并传其后嗣；卡佩幼支自有法庭、铸币、战争与十字军（于格三世抗腓力二世，1186年；帖撒罗尼迦，1266年），'
              '外交上忠于诸王（不列颠百科）。较早之公国（约880—1004年）另为政权（D5 a）。约翰二世为其继子鲁夫尔的腓力治理公国（1350—1360年），为家族内之监护，非中断。1361年终：腓力无嗣而卒，'
              '公国依血缘归约翰二世；约翰以之为采邑授其子大胆腓力（1363年），勃艮第国家自此始（S239 R5 a，于B8确定）。证据等级A。'))],
          BUC_PH, W + ';' + B_BUR, 'Duchy of Burgundy (Capetian dukes) 1032–1361 (R1 a)')

# ---- Principality of Béarn 1347–1620 (D6 a)
BEA_PH = [
    P(1347, 1391, 'Gaston Fébus', '加斯东·费布斯',
      'From Gaston III Fébus\'s declaration at Orthez that he held Béarn "from God and from no man in the world" (25 September 1347): neutral in the Hundred Years\' War, he defeated Armagnac at Launac (1362) and refused homage to the Black Prince; the census of 1385, until his death (1391).',
      '自加斯东三世·费布斯于奥尔泰兹宣称其领贝阿恩“受之于上帝，不受之于世上任何人”（1347年9月25日）起：于百年战争中中立，于洛纳克败阿马尼亚克（1362年），拒向黑太子效忠；1385年户口清册，至其卒（1391年）止。'),
    P(1391, 1479, 'Lords of the houses of Foix-Castelbon and Grailly', '富瓦-卡斯泰尔邦与格拉伊家族诸领主',
      'From Matthew of Castelbon (1391): Isabella and Archambaud of Grailly, John I and Gaston IV, who married the heiress of Navarre; Pau made the capital (1464); Francis Phoebus under Madeleine of France\'s regency, until he inherited Navarre (1479).',
      '自卡斯泰尔邦的马蒂厄（1391年）起：伊莎贝拉与格拉伊的阿尔尚博、让一世及娶纳瓦拉女继承人之加斯东四世；以波城为首都（1464年）；法兰西的玛德莱娜摄政下之弗朗索瓦·菲比斯，至其继承纳瓦拉（1479年）止。'),
    P(1479, 1572, 'Union with Navarre', '与纳瓦拉共主',
      'From Francis Phoebus\'s accession in Navarre (1479): Catherine and John of Albret lost Upper Navarre to Ferdinand of Aragon (1512); Henry I ruled Béarn with Lower Navarre; Jeanne III outlawed Catholic worship (1571), until her death (1572).',
      '自弗朗索瓦·菲比斯即纳瓦拉王位（1479年）起：卡特琳与阿尔布雷的让失上纳瓦拉于阿拉贡之斐迪南（1512年）；亨利一世合治贝阿恩与下纳瓦拉；让娜三世禁止天主教礼拜（1571年），至其卒（1572年）止。'),
    P(1572, 1620, 'Henry III and Louis XIII', '亨利三世与路易十三',
      'From Henry III (1572), king of France from 1589, who kept Béarn and Navarre apart from the French domain and governed them through his sister Catherine: the Estates and courts sat in Occitan; Louis XIII\'s edict of 1616 was ignored, until his march on Pau and the Edict of Union (1620).',
      '自亨利三世（1572年）起，其1589年起为法国国王，使贝阿恩与纳瓦拉独立于法国王领之外并经其妹卡特琳治理：三级会议与法庭用奥克语；路易十三1616年之敕令被置之不理，至其进军波城并颁合并敕令（1620年）止。')]
BEA = ADD({'name_en': 'Principality of Béarn', 'name_zh': '贝阿恩公国', 'enwiki': 'Viscounty of Béarn', 'wikidata': 'Q3137677', 'founder_en': 'Gaston Fébus', 'founder_zh': '加斯东·费布斯'},
          [SP(1347, 1620, 'exact', 'exact', 'certain', W + ';' + HER_NAV, (
              'S239 C079 (tested on I1); D6 a. From Gaston III Fébus\'s declaration to Philip VI\'s envoy at Orthez (25 September 1347) that he held Béarn '
              '"from God and from no man in the world", homage being done for Foix alone; the lords of Béarn kept their own estates, courts and laws (the '
              'Fors), coinage, army and diplomacy between France, England, Aragon and Castile, styled themselves lords (from 1364) and sovereigns, and made '
              'Pau their capital (1464). From 1479 in personal union with Navarre (§3.2), and from Henry III\'s accession as Henry IV (1589) with France; '
              'Henry kept Béarn and Lower Navarre apart from the crown domain (1607). Foix and the other French fiefs of the house count to France. Ends '
              '1620: Louis XIII entered Pau with an army and incorporated Béarn and Navarre by the Edict of Union (October 1620). Nominal start: c. 870 '
              '(the first attested viscount, Gaston son of Centule; Béarn was held of Gascony, Aquitaine and the English kings until 1347). Evidence tier A.'), (
              'S239 C079（以I1检验）；D6 a。始于加斯东三世·费布斯于奥尔泰兹向腓力六世使者宣称其领贝阿恩“受之于上帝，不受之于世上任何人”（1347年9月25日），唯就富瓦效忠；贝阿恩领主自有三级会议、'
              '法庭与法律（习惯法典）、铸币、军队，并于法国、英格兰、阿拉贡与卡斯蒂利亚之间自行外交，自1364年起称领主并称主权者，以波城为首都（1464年）。1479年起与纳瓦拉为君合国（§3.2），亨利三世即位为'
              '亨利四世（1589年）后亦与法国共主；亨利使贝阿恩与下纳瓦拉独立于王领之外（1607年）。家族之富瓦及其他法国封地计入法国。1620年终：路易十三率军入波城，以合并敕令（1620年10月）并入贝阿恩与'
              '纳瓦拉。名义起始：约870年（最早可考之子爵，桑蒂勒之子加斯东；1347年前贝阿恩受封于加斯科涅、阿基坦与英格兰诸王）。证据等级A。'))],
          BEA_PH, W + ';' + HER_NAV, 'Principality of Béarn 1347–1620 (I1; D6 a)')
d.add_name(BEA, 'alternative', 'Viscounty of Béarn', '贝阿恩子爵领', start=1347, end=1620, source=W,
           note_en='The title of its lords before Gaston Fébus styled himself lord (dominus) of Béarn (1364)', note_zh='加斯东·费布斯自称贝阿恩领主（1364年）以前其领主之称号')

# ---- Duchy of Lorraine 1542–1634, 1661–1670, 1697–1737 (D7 a: three polities, §3.3)
LO1_PH = [
    P(1542, 1608, 'Antoine, Francis I and Charles III', '安托万、弗朗索瓦一世与查理三世',
      'From the Treaty of Nuremberg (1542): Charles III succeeded as a child (1545); Henry II of France took Metz, Toul and Verdun and the young duke to his court (1552–1559); Charles built the new town of Nancy, the university of Pont-à-Mousson (1572) and joined the Catholic League, until his death (1608).',
      '自纽伦堡条约（1542年）起：查理三世幼年继位（1545年）；法王亨利二世取梅斯、图勒与凡尔登，并将幼公携往其宫廷（1552—1559年）；查理建南锡新城、蓬塔穆松大学（1572年）并加入天主教同盟，至其卒（1608年）止。'),
    P(1608, 1634, 'Henry II and Charles IV', '亨利二世与查理四世',
      'From Henry II (1608): his daughter Nicole was set aside by the Estates for Charles IV (1625), who joined the Emperor in the Thirty Years\' War; Louis XIII invaded (1632) and took Nancy (September 1633), until Charles IV\'s abdication and the French occupation (1634).',
      '自亨利二世（1608年）起：三级会议废其女妮科尔而立查理四世（1625年），其于三十年战争中附皇帝；路易十三入侵（1632年）并取南锡（1633年9月），至查理四世退位与法国占领（1634年）止。')]
LO1 = ADD({'name_en': 'Duchy of Lorraine', 'name_zh': '洛林公国', 'qualifier_en': 'after the Treaty of Nuremberg', 'qualifier_zh': '纽伦堡条约之后',
           'enwiki': 'Duchy of Lorraine', 'wikidata': 'Q155019', 'founder_en': 'Antoine', 'founder_zh': '安托万'},
          [SP(1542, 1634, 'exact', 'exact', 'certain', W + ';' + ENC_LOR, (
              'S239 C086 (tested singly, outside the HRE filter); D7 a. From the Treaty of Nuremberg (26 August 1542), by which Charles V recognised Lorraine '
              'as a free duchy outside the Empire\'s jurisdiction, the duke still paying certain imperial taxes; the dukes of the house of Lorraine kept '
              'their own Estates, courts, coinage and army, and made war and treaties on their own account (Charles III in the Catholic League; Charles IV '
              'with the Emperor). Ends 1634: Louis XIII took Nancy (September 1633), Charles IV abdicated (January 1634) and his brother fled, and France '
              'governed the duchy until 1661; restored after 27 years, the duchy of 1661 is a new polity (§3.3). Nominal start: 959 (the duchy of Upper '
              'Lorraine, a principality of the Empire below the HRE filter before 1542, X0965). Evidence tier A.'), (
              'S239 C086（于神圣罗马帝国筛选之外单独检验）；D7 a。始于纽伦堡条约（1542年8月26日），查理五世承认洛林为帝国管辖以外之自由公国，公爵仍缴若干帝国赋税；洛林家族诸公自有三级会议、'
              '法庭、铸币与军队，并自行战争与缔约（查理三世加入天主教同盟；查理四世附皇帝）。1634年终：路易十三取南锡（1633年9月），查理四世退位（1634年1月），其弟出逃，法国治理公国至1661年；'
              '27年后复国之1661年公国为新政权（§3.3）。名义起始：959年（上洛林公国；1542年前为帝国诸侯国，未达帝国筛选，X0965）。证据等级A。'))],
          LO1_PH, W + ';' + ENC_LOR, 'Duchy of Lorraine 1542–1634 (I1; D7 a)')
LO2 = ADD({'name_en': 'Duchy of Lorraine', 'name_zh': '洛林公国', 'qualifier_en': 'Charles IV\'s restoration', 'qualifier_zh': '查理四世复国',
           'founder_en': 'Charles IV', 'founder_zh': '查理四世'},
          [SP(1661, 1670, 'exact', 'exact', 'probable', W + ';' + ENC_LOR, (
              'S239 C086; D7 a. The Treaty of Vincennes (28 February 1661) restored Charles IV to Lorraine after 27 years of French rule (§3.3: a new polity, '
              'linked to the duchy of 1542–1634 by restoration_of), on hard terms: the fortifications of Nancy razed, a French military road through the '
              'duchy, Marsal surrendered (1663); by the Treaty of Montmartre (1662) he named Louis XIV his heir, then disowned it. He kept his own army, '
              'courts and diplomacy. Ends 1670: Louis XIV occupied the duchy (August 1670) to stop his alliance with the Emperor and the Dutch; the dukes '
              'lived in exile as imperial generals until 1697. Evidence tier A.'), (
              'S239 C086；D7 a。万塞讷条约（1661年2月28日）于法国统治27年后使查理四世复归洛林（§3.3：新政权，以restoration_of连至1542—1634年之公国），条件苛刻：拆毁南锡城防，法军道路穿越公国，'
              '交出马尔萨勒（1663年）；依蒙马特条约（1662年）其立路易十四为继承人，后又否认。其仍自有军队、法庭与外交。1670年终：路易十四占领公国（1670年8月），以阻其与皇帝及荷兰结盟；诸公流亡为帝国将领'
              '至1697年。证据等级A。'))],
          [P(1661, 1670, 'Charles IV\'s restoration', '查理四世复国',
             'From the Treaty of Vincennes (1661): Charles IV returned to a dismantled Nancy, ceded the military road and Marsal, and bargained his succession with Louis XIV (Montmartre, 1662), until the French invasion (1670).',
             '自万塞讷条约（1661年）起：查理四世返回城防已毁之南锡，割让军道与马尔萨勒，并与路易十四交易其继承（蒙马特，1662年），至法军入侵（1670年）止。')],
          W + ';' + ENC_LOR, 'Duchy of Lorraine 1661–1670 (I1; D7 a)')
LO3 = ADD({'name_en': 'Duchy of Lorraine', 'name_zh': '洛林公国', 'qualifier_en': 'Leopold and Francis III', 'qualifier_zh': '利奥波德与弗朗索瓦三世',
           'founder_en': 'Leopold', 'founder_zh': '利奥波德'},
          [SP(1697, 1737, 'exact', 'exact', 'certain', W + ';' + ENC_LOR + ';' + EBS_LOR, (
              'S239 C086; D7 a. The Peace of Ryswick returned the duchy to Leopold, Charles IV\'s great-nephew (30 October 1697), after 27 years of French '
              'occupation (§3.3: a new polity, linked to the duchy of 1661–1670 by restoration_of). Leopold rebuilt the administration and stayed neutral '
              'in the War of the Spanish Succession, keeping his government at Lunéville while France held Nancy (1702–1714), not a gap. Ends 1737: by '
              'the preliminaries of Vienna (1735) Francis III exchanged Lorraine for Tuscany (9 July 1737) and Stanisław Leszczyński received it for life '
              'under a French chancellor, the duchy to revert to France at his death (recorded, X1003). Nominal end: 1766 (Stanisław died and Lorraine '
              'was annexed to France). Evidence tier A.'), (
              'S239 C086；D7 a。法军占领27年后，里斯维克和约将公国归还查理四世之侄孙利奥波德（1697年10月30日）（§3.3：新政权，以restoration_of连至1661—1670年之公国）。利奥波德重建行政，'
              '于西班牙王位继承战争中中立，法国据南锡期间（1702—1714年）其政府驻吕内维尔，非中断。1737年终：依维也纳初步和约（1735年），弗朗索瓦三世以洛林换托斯卡纳（1737年7月9日），斯坦尼斯瓦夫·'
              '莱什琴斯基于法国大臣治下终身领之，其卒后公国归法国（另录，X1003）。名义终止：1766年（斯坦尼斯瓦夫卒，洛林并入法国）。证据等级A。'))],
          [P(1697, 1737, 'Leopold and Francis III', '利奥波德与弗朗索瓦三世',
             'From the Peace of Ryswick (1697): Leopold the Good restored the duchy\'s laws and finances, held his court at Lunéville during the French occupation of Nancy (1702–1714); Francis III, until he exchanged Lorraine for Tuscany (1737).',
             '自里斯维克和约（1697年）起：好人利奥波德恢复公国之法律与财政，法国占据南锡期间（1702—1714年）于吕内维尔设廷；弗朗索瓦三世，至其以洛林换托斯卡纳（1737年）止。')],
          W + ';' + ENC_LOR + ';' + EBS_LOR, 'Duchy of Lorraine 1697–1737 (I1; D7 a)')

# ---- Principality of Sedan 1560–1642 (D8 a)
SED_PH = [
    P(1560, 1591, 'La Marck princes', '拉马克家族诸王公',
      'From Henri-Robert de La Marck\'s declaration of independence (1560): Sedan became a refuge of French Protestants after Vassy (1562) and founded its Academy (1579); Guillaume-Robert and Charlotte, until Charlotte\'s marriage to Henri de La Tour d\'Auvergne (1591).',
      '自亨利-罗贝尔·德·拉马克宣布独立（1560年）起：瓦西屠杀（1562年）后色当成为法国新教徒之避难所，并创设学院（1579年）；纪尧姆-罗贝尔与夏洛特，至夏洛特嫁亨利·德·拉图尔·多韦涅（1591年）止。'),
    P(1591, 1642, 'La Tour d\'Auvergne princes', '拉图尔·多韦涅家族诸王公',
      'From Henri de La Tour d\'Auvergne (1591): campaigns in Luxembourg with the Dutch (1593, 1595); Henry IV\'s expedition (1606) and a royal garrison by agreement; Frédéric-Maurice defeated the royal army at La Marfée (1641), until he ceded Sedan to save his life (1642).',
      '自亨利·德·拉图尔·多韦涅（1591年）起：与荷兰共同征战卢森堡（1593、1595年）；亨利四世之远征（1606年）及依协议驻扎之王军；弗雷德里克-莫里斯于拉马尔费败王军（1641年），至其为保性命割让色当（1642年）止。')]
SED = ADD({'name_en': 'Principality of Sedan', 'name_zh': '色当公国', 'enwiki': 'Principality of Sedan', 'wikidata': 'Q1483480', 'founder_en': 'Henri-Robert de La Marck', 'founder_zh': '亨利-罗贝尔·德·拉马克'},
          [SP(1560, 1642, 'exact', 'exact', 'probable', W + ';' + SEN_SED, (
              'S239 C088 (tested on I1 and V3); D8 a. The lords of Sedan of the house of La Marck asserted sovereignty between the 1520s and the 1580s by '
              'taking the princely title, minting coin, legislating and making treaties; Henri-Robert declared Sedan independent of France (1560). The princes '
              'held the fortress of Sedan with their own garrison (about 4,000 men in 1641), courts and coinage, made war and alliances on their own account '
              '(with the Dutch in Luxembourg, 1593 and 1595; with Spain and the Empire against Louis XIII, 1641), though they were also French grandees and '
              'marshals; their sovereignty was disputed in French memoirs (1584, 1643). Henry IV\'s expedition (1606) left a royal garrison by agreement, not '
              'a gap (I2 T2 exception). Ends 1642: after the Cinq-Mars conspiracy Frédéric-Maurice ceded Sedan\'s sovereignty to Louis XIII for his life; a '
              'royal governor ruled from 1642. Nominal start: 1424 (Eberhard II von der Mark built the château and styled himself lord of Sedan). '
              'Evidence tier A.'), (
              'S239 C088（以I1与V3检验）；D8 a。拉马克家族之色当领主于1520至1580年代间以称王公、铸币、立法与缔约主张主权；亨利-罗贝尔宣布色当独立于法国（1560年）。诸王公以自有驻军（1641年约四千人）、'
              '法庭与铸币据色当要塞，自行战争与结盟（1593与1595年与荷兰共征卢森堡；1641年联合西班牙与帝国抗路易十三），然亦为法国显贵与元帅；其主权于法方备忘录中有争议（1584、1643年）。亨利四世之远征'
              '（1606年）留下依协议驻扎之王军，非中断（I2 T2之例外）。1642年终：五月侯阴谋之后，弗雷德里克-莫里斯为保性命将色当主权让予路易十三；1642年起由王室总督治理。名义起始：1424年（埃伯哈德'
              '二世·冯·德·马克建城堡并自称色当领主）。证据等级A。'))],
          SED_PH, W + ';' + SEN_SED, 'Principality of Sedan 1560–1642 (I1; D8 a)')
NEWP = [TOU, FLA, BUE, CHA, BUC, BEA, LO1, LO2, LO3, SED]
assert NEWP == ['P02087', 'P02088', 'P02089', 'P02090', 'P02091', 'P02092', 'P02093', 'P02094', 'P02095', 'P02096'], NEWP

# ------------------------------------------------------------------ 2. RULERS (every row from the enwiki list of the polity; a source on every row)
def R(pid, en, zh, s, e, title, role='monarch', *, cert='certain', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基'),
      acting='false', sp='exact', ep=None):
    if ep is None:
        ep = 'exact' if e != '' else ''
    f = dict(certainty=cert, start_precision=sp, end_precision=ep, is_acting=acting, alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    return d.add_ruler(pid, source=src, name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, **f)
MON, RIV, REG = 'monarch', 'rival_claimant', 'regent'
def NEW(pid, rows, src, lst, title):
    for x in rows:
        en, zh, s, e, cert, xe, xz, *rest = x
        kw = dict(next((a for a in rest if isinstance(a, dict)), {}))
        alt = [a for a in rest if not isinstance(a, dict)]
        ro = kw.pop('role', MON)
        R(pid, en, zh, s, e, kw.pop('title', title), ro, cert=cert, x_en=xe, x_zh=xz, src=kw.pop('src', src), lst=lst,
          alt_en=alt[0] if alt else '', alt_zh=alt[1] if alt else '', **kw)
C, PR, DI = 'certain', 'probable', 'disputed'
CI = {'sp': 'circa'}

# ---- Toulouse: enwiki "Count of Toulouse" (list of counts)
LTO = ('enwiki "Count of Toulouse" (list of counts)', '英文维基“图卢兹伯爵”（伯爵列表）')
NEW(TOU, [
    ('Fredelo', '弗雷德洛', 849, 852, PR, 'son of Fulcoald of Rouergue; count of Toulouse by Charles the Bald\'s grant when the city surrendered (849); the list gives 844–852', '鲁埃格的富尔科尔德之子；城降时（849年）依秃头查理之授予为图卢兹伯爵；列表作844—852年'),
    ('Raymond I', '雷蒙一世', 852, 863, PR, 'brother of Fredelo, count of Quercy and Rouergue; ancestor of all the later counts', '弗雷德洛之弟，凯尔西与鲁埃格伯爵；后世诸伯之祖'),
    ('Humfrid', '洪弗里德', 863, 865, PR, 'margrave of Gothia; seized Toulouse, count by conquest', '哥特侯；夺取图卢兹，以征服为伯爵', {'role': RIV}),
    ('Bernard II', '贝尔纳二世', 865, 872, DI, 'son of Raymond I; killed in 872 (the list gives 865–877)', '雷蒙一世之子；872年遇害（列表作865—877年）', 'Bernard the Calf', '小牛贝尔纳'),
    ('Bernard Plantevelue', '贝尔纳·普朗特韦吕', 872, 886, DI, 'count of Auvergne; held the title by royal grant (the list gives 877–886)', '奥弗涅伯爵；依王授持此称号（列表作877—886年）', {'role': RIV}),
    ('Odo', '厄德', 872, 918, DI, 'son of Raymond I; the list gives 886–918, his own article 872–918/919', '雷蒙一世之子；列表作886—918年，其本人条目作872—918/919年'),
    ('Raymond II', '雷蒙二世', 918, 924, C, 'son of Odo; count of Rouergue before 898', '厄德之子；898年前为鲁埃格伯爵'),
    ('Raymond III Pons', '雷蒙三世·蓬斯', 924, 950, PR, 'defeated the Hungarians (924); styled himself prince of Aquitaine', '击败匈牙利人（924年）；自称阿基坦亲王', 'Raymond Pons', '雷蒙·蓬斯', {'ep': 'circa'}),
    ('Raymond', '雷蒙', 950, 961, DI, 'one of the counts recent research places between Raymond Pons and William III; numbering disputed', '近年研究置于雷蒙·蓬斯与纪尧姆三世之间之诸伯之一；序号有争议', {'sp': 'circa'}),
    ('Hugh', '于格', 961, 972, DI, 'count of the mid-10th century identified by recent research', '近年研究所考之10世纪中叶伯爵', {'sp': 'circa', 'ep': 'circa'}),
    ('Raymond', '雷蒙', 972, 978, DI, 'count of the mid-10th century identified by recent research', '近年研究所考之10世纪中叶伯爵', {'sp': 'circa'}),
    ('William III', '纪尧姆三世', 978, 1037, C, 'married Emma of Provence', '娶普罗旺斯的埃玛', 'William Taillefer', '削铁者纪尧姆'),
    ('Pons', '蓬斯', 1037, 1061, C, '', ''),
    ('William IV', '纪尧姆四世', 1061, 1094, C, 'resigned Toulouse to his brother Raymond (1094)', '1094年将图卢兹让予其弟雷蒙'),
    ('Raymond IV', '雷蒙四世', 1094, 1105, C, 'count of Saint-Gilles and Rouergue, marquis of Provence; led the southern army of the First Crusade; died before Tripoli', '圣吉勒与鲁埃格伯爵，普罗旺斯侯爵；率第一次十字军南路大军；卒于的黎波里城下', 'Raymond of Saint-Gilles', '圣吉勒的雷蒙'),
    ('Philippa', '菲利帕', 1098, 1101, PR, 'daughter of William IV, barred by her grandfather\'s will; claimed Toulouse with her husband William IX of Aquitaine while Raymond IV was on crusade', '纪尧姆四世之女，其祖父遗嘱排除其继承；趁雷蒙四世东征，与其夫阿基坦之纪尧姆九世主张图卢兹', {'title': COUNTESS, 'role': RIV}),
    ('William IX', '纪尧姆九世', 1098, 1101, PR, 'duke of Aquitaine; held Toulouse for his wife Philippa', '阿基坦公爵；为其妻菲利帕据图卢兹', 'William the Troubadour', '游吟诗人纪尧姆', {'role': RIV}),
    ('Bertrand', '贝特朗', 1105, 1112, C, 'son of Raymond IV; left for the East (1108) and was count of Tripoli from 1109', '雷蒙四世之子；1108年东行，1109年起为的黎波里伯爵'),
    ('Alfonso Jordan', '阿方斯·茹尔丹', 1112, 1148, C, 'son of Raymond IV, born at Mont Pèlerin (1103); duke of Narbonne and marquis of Provence', '雷蒙四世之子，生于朝圣者山（1103年）；纳博讷公爵与普罗旺斯侯爵'),
    ('William IX', '纪尧姆九世', 1114, 1117, PR, 'duke of Aquitaine; invaded Toulouse again with Philippa during Alfonso Jordan\'s minority; Alfonso regained it in 1117', '阿基坦公爵；趁阿方斯·茹尔丹年幼与菲利帕再度入侵图卢兹；阿方斯1117年收复', 'William the Troubadour', '游吟诗人纪尧姆', {'role': RIV}),
    ('Raymond V', '雷蒙五世', 1148, 1194, C, 'patron of the troubadours; did homage to Henry II for Toulouse (1173)', '游吟诗人之赞助者；就图卢兹向亨利二世效忠（1173年）'),
    ('Alfonso II', '阿方斯二世', 1148, 1175, PR, 'brother of Raymond V, co-count (the list gives 1148–1175/1189)', '雷蒙五世之弟，共为伯爵（列表作1148—1175/1189年）', {'ep': 'circa'}),
    ('Raymond VI', '雷蒙六世', 1194, 1215, C, 'excommunicated (1208); defeated at Muret (1213); deposed by the Fourth Lateran Council (1215)', '被绝罚（1208年）；败于米雷（1213年）；为第四次拉特兰会议所废（1215年）'),
    ('Raymond VI', '雷蒙六世', 1216, 1222, C, 'returned from Aragon; re-entered Toulouse (12 September 1217)', '自阿拉贡返回；重入图卢兹（1217年9月12日）'),
    ('Simon de Montfort', '西蒙·德·蒙福尔', 1216, 1218, C, 'leader of the Albigensian Crusade; invested by Philip II (1216); killed besieging Toulouse (25 June 1218)', '阿尔比十字军首领；获腓力二世授封（1216年）；围攻图卢兹时战死（1218年6月25日）', {'role': RIV}),
    ('Amaury de Montfort', '阿莫里·德·蒙福尔', 1218, 1224, C, 'son of Simon; renounced the county to Louis VIII (1224)', '西蒙之子；将伯国让予路易八世（1224年）', {'role': RIV}),
    ('Raymond VII', '雷蒙七世', 1222, 1249, C, 'took Beaucaire (1216) for his father; Treaty of Paris (1229); died 27 September 1249', '为其父取博凯尔（1216年）；巴黎条约（1229年）；1249年9月27日卒')],
    W + ';' + TAC_TOU, LTO, COUNT)

# ---- Flanders: enwiki "Count of Flanders" (list of counts)
LFL = ('enwiki "Count of Flanders" (list of counts)', '英文维基“佛兰德伯爵”（伯爵列表）')
NEW(FLA, [
    ('Baldwin I', '鲍德温一世', 862, 879, C, 'margrave (marchio); married Judith, daughter of Charles the Bald', '边侯；娶秃头查理之女朱迪丝', 'Baldwin Iron Arm', '铁臂鲍德温', {'src': W + ';' + B_FLA}),
    ('Baldwin II', '鲍德温二世', 879, 918, C, 'son of Baldwin I and Judith; died 10 September 918', '鲍德温一世与朱迪丝之子；918年9月10日卒', 'Baldwin the Bald', '秃头鲍德温'),
    ('Arnulf I', '阿努尔夫一世', 918, 964, C, 'died 27 March 964', '964年3月27日卒', 'Arnulf the Great', '大阿努尔夫'),
    ('Baldwin III', '鲍德温三世', 958, 962, C, 'ruled jointly with his father Arnulf I', '与其父阿努尔夫一世共治'),
    ('Arnulf II', '阿努尔夫二世', 965, 987, C, 'grandson of Arnulf I, a minor at his accession; died 30 March 987', '阿努尔夫一世之孙，即位时年幼；987年3月30日卒'),
    ('Baldwin IV', '鲍德温四世', 988, 1035, C, 'took Valenciennes and Zeeland in fief from the Emperor (Imperial Flanders)', '自皇帝受封瓦朗谢讷与泽兰（帝国佛兰德）', 'Baldwin the Bearded', '大胡子鲍德温'),
    ('Baldwin V', '鲍德温五世', 1035, 1067, C, 'guardian of Philip I of France (1060–1067)', '法王腓力一世之监护人（1060—1067年）', 'Baldwin of Lille', '里尔的鲍德温'),
    ('Baldwin VI', '鲍德温六世', 1067, 1070, C, 'also count of Hainaut by marriage to Richilde', '以娶里希尔德兼为埃诺伯爵'),
    ('Arnulf III', '阿努尔夫三世', 1070, 1071, C, 'killed at Cassel (22 February 1071)', '战殁于卡塞勒（1071年2月22日）'),
    ('Robert I', '罗贝尔一世', 1071, 1093, C, 'son of Baldwin V; won Flanders at Cassel', '鲍德温五世之子；于卡塞勒取得佛兰德', 'Robert the Frisian', '弗里斯兰人罗贝尔'),
    ('Robert II', '罗贝尔二世', 1093, 1111, C, 'went on the First Crusade', '参加第一次十字军', 'Robert of Jerusalem', '耶路撒冷的罗贝尔'),
    ('Baldwin VII', '鲍德温七世', 1111, 1119, C, '', '', 'Baldwin Hapkin', '斧头鲍德温'),
    ('Charles I', '查理一世', 1119, 1127, C, 'son of Canute IV of Denmark, designated by Baldwin VII; murdered in Bruges (2 March 1127)', '丹麦克努特四世之子，鲍德温七世所指定；于布鲁日遇刺（1127年3月2日）', 'Charles the Good', '好人查理'),
    ('William Clito', '克利托威廉', 1127, 1128, C, 'great-grandson of Baldwin V, designated by Louis VI (investiture); killed at Aalst (28 July 1128)', '鲍德温五世之曾孙，为路易六世所指定（授封）；战殁于阿尔斯特（1128年7月28日）'),
    ('Thierry', '蒂埃里', 1128, 1168, C, 'grandson of Robert I, chosen by the towns and recognised by Louis VI', '罗贝尔一世之外孙，为诸城所选并获路易六世承认', 'Thierry of Alsace', '阿尔萨斯的蒂埃里'),
    ('Philip I', '腓力一世', 1168, 1191, C, 'count of Vermandois by marriage (1167–1185); died at Acre (1 August 1191)', '以婚姻为韦尔芒杜瓦伯爵（1167—1185年）；卒于阿卡（1191年8月1日）', 'Philip of Alsace', '阿尔萨斯的腓力'),
    ('Margaret I', '玛格丽特一世', 1191, 1194, C, 'daughter of Thierry; died 15 November 1194', '蒂埃里之女；1194年11月15日卒', {'title': COUNTESS}),
    ('Baldwin VIII', '鲍德温八世', 1191, 1194, C, 'count of Hainaut, count of Flanders by marriage to Margaret I', '埃诺伯爵，以娶玛格丽特一世为佛兰德伯爵'),
    ('Baldwin IX', '鲍德温九世', 1194, 1205, C, 'Latin emperor of Constantinople (1204); captured at Adrianople (1205)', '君士坦丁堡拉丁皇帝（1204年）；于阿德里安堡被俘（1205年）', 'Baldwin of Constantinople', '君士坦丁堡的鲍德温'),
    ('Philip of Namur', '那慕尔的腓力', 1202, 1212, PR, 'brother of Baldwin IX, regent during his absence and Joan\'s minority', '鲍德温九世之弟，于其出征及让娜年幼时摄政', {'title': REGENT_N, 'role': REG}),
    ('Joan', '让娜', 1205, 1244, C, 'daughter of Baldwin IX; ruled alone while her husband was a prisoner (1214–1227); died 5 December 1244', '鲍德温九世之女；其夫被囚期间独治（1214—1227年）；1244年12月5日卒', 'Joan of Constantinople', '君士坦丁堡的让娜', {'title': COUNTESS}),
    ('Ferdinand', '费朗', 1212, 1233, C, 'infante of Portugal, count by marriage to Joan; captured at Bouvines (1214) and held until 1227', '葡萄牙王子，以娶让娜为伯爵；于布汶被俘（1214年），被囚至1227年', 'Ferrand of Portugal', '葡萄牙的费朗'),
    ('Thomas', '托马', 1237, 1244, C, 'count by marriage to Joan', '以娶让娜为伯爵', 'Thomas of Savoy', '萨伏依的托马'),
    ('Margaret II', '玛格丽特二世', 1244, 1278, C, 'sister of Joan; abdicated in favour of her son Guy (29 December 1278)', '让娜之妹；让位于其子居伊（1278年12月29日）', 'Margaret of Constantinople', '君士坦丁堡的玛格丽特', {'title': COUNTESS}),
    ('William II', '纪尧姆二世', 1247, 1251, C, 'son of Margaret II, co-count; awarded Flanders by Louis IX (1246)', '玛格丽特二世之子，共为伯爵；路易九世判归佛兰德（1246年）', 'William of Dampierre', '当皮埃尔的纪尧姆'),
    ('Guy', '居伊', 1251, 1300, C, 'co-count with his mother, sole count from 1278; allied with Edward I (1297); captured by the French (May 1300)', '与其母共为伯爵，1278年起独为伯爵；联合爱德华一世（1297年）；为法军所俘（1300年5月）', 'Guy of Dampierre', '当皮埃尔的居伊', {'src': W + ';' + B_GUY}),
    ('Guy', '居伊', 1302, 1305, C, 'count in captivity after Courtrai; his sons John and Guy of Namur and grandson William of Jülich led the county; died at Compiègne (7 March 1305)', '科特赖克之役后于囚中为伯爵；其子那慕尔的约翰与居伊及其孙于利希的纪尧姆主事；卒于贡比涅（1305年3月7日）', 'Guy of Dampierre', '当皮埃尔的居伊', {'src': W + ';' + B_GUY}),
    ('Robert III', '罗贝尔三世', 1305, 1322, C, 'son of Guy, to whom his father had resigned the government (1299); also count of Nevers', '居伊之子，其父曾将政务让予之（1299年）；兼为讷韦尔伯爵', 'Robert of Béthune', '贝蒂讷的罗贝尔'),
    ('Louis I', '路易一世', 1322, 1346, C, 'grandson of Robert III; restored by Philip VI at Cassel (1328); killed at Crécy (26 August 1346)', '罗贝尔三世之孙；腓力六世于卡塞勒复其位（1328年）；战殁于克雷西（1346年8月26日）', 'Louis of Nevers', '讷韦尔的路易'),
    ('Louis II', '路易二世', 1346, 1384, C, 'also count of Artois and Burgundy from 1382; died 30 January 1384', '1382年起兼为阿图瓦与勃艮第伯爵；1384年1月30日卒', 'Louis of Male', '马勒的路易', {'src': W + ';' + B_FLA})],
    W, LFL, COUNT)

# ---- Burgundy c. 880–1004: enwiki "Duke of Burgundy" (Bosonid and Robertian lists)
LBU = ('enwiki "Duke of Burgundy" (list of dukes)', '英文维基“勃艮第公爵”（公爵列表）')
NEW(BUE, [
    ('Richard', '理查', 880, 921, C, 'count of Autun from 880; styled dux Burgundiae by 918; died 1 September 921', '880年起为欧坦伯爵；918年前已称勃艮第公爵；921年9月1日卒', 'Richard the Justiciar', '司法者理查', CI),
    ('Rudolph', '鲁道夫', 921, 923, C, 'son of Richard; king of the Franks 923–936', '理查之子；923—936年为法兰克国王', 'Rudolph of France', '法兰西的鲁道夫'),
    ('Hugh', '于格', 923, 952, C, 'son of Richard; resisted Hugh the Great\'s claim to the duchy (943)', '理查之子；抵制大于格对公国之主张（943年）', 'Hugh the Black', '黑于格'),
    ('Gilbert', '吉尔贝', 952, 956, PR, 'count of Autun and Chalon, the principal count of the duchy after Hugh the Black', '欧坦与沙隆伯爵，黑于格之后公国之首要伯爵', 'Gilbert of Chalon', '沙隆的吉尔贝'),
    ('Otto', '奥托', 956, 965, C, 'son of Hugh the Great, duke by marriage to Gilbert\'s daughter Liutgard', '大于格之子，以娶吉尔贝之女柳特加德为公爵'),
    ('Henry', '亨利', 965, 1002, C, 'brother of Otto and of Hugh Capet; died 15 October 1002', '奥托与于格·卡佩之弟；1002年10月15日卒', 'Henry the Venerable', '可敬者亨利'),
    ('Otto-William', '奥托-威廉', 1002, 1004, PR, 'stepson and adopted heir of Henry; count of Burgundy and Mâcon; lost the duchy to Robert II\'s war', '亨利之继子与养子继承人；勃艮第伯爵与马孔伯爵；于罗贝尔二世之战中失公国'),
    ('Robert', '罗贝尔', 1002, 1004, C, 'Robert II of France, Henry\'s nephew, claimant as overlord and nearest kin; took the duchy by 1004 (Dijon 1016)', '法王罗贝尔二世，亨利之侄，以宗主与最近亲属主张；1004年前取得公国（第戎1016年）', 'Robert II of France', '法王罗贝尔二世', {'role': RIV})],
    W + ';' + B_BUR, LBU, DUKE)

# ---- Champagne: enwiki "Count of Champagne" (counts of Troyes and Meaux, counts of Champagne)
LCH = ('enwiki "Count of Champagne" (counts of Troyes and Meaux; counts of Champagne)', '英文维基“香槟伯爵”（特鲁瓦与莫城伯爵；香槟伯爵）')
NEW(CHA, [
    ('Odo II', '厄德二世', 1022, 1037, C, 'count of Blois, Chartres and Tours from 1004; inherited Troyes and Meaux (1022); killed at Bar (15 November 1037)', '1004年起为布卢瓦、沙特尔与图尔伯爵；继承特鲁瓦与莫城（1022年）；战殁于巴尔（1037年11月15日）', 'Odo II of Blois', '布卢瓦的厄德二世'),
    ('Stephen II', '艾蒂安二世', 1037, 1047, C, 'count of Troyes and Meaux (the list gives 1048)', '特鲁瓦与莫城伯爵（列表作1048年）'),
    ('Odo', '厄德', 1047, 1066, C, 'count of Troyes and Meaux; lost them to his uncle and became count of Aumale in Normandy', '特鲁瓦与莫城伯爵；失之于其叔，成为诺曼底之欧马勒伯爵', 'Odo of Troyes', '特鲁瓦的厄德'),
    ('Theobald I', '蒂博一世', 1066, 1089, C, 'count of Blois (Theobald III), reunited Troyes and Meaux with Blois', '布卢瓦伯爵（蒂博三世），将特鲁瓦与莫城与布卢瓦重新合并', 'Theobald III of Blois', '布卢瓦的蒂博三世'),
    ('Odo V', '厄德五世', 1089, 1093, C, 'son of Theobald I, count of Troyes', '蒂博一世之子，特鲁瓦伯爵'),
    ('Hugh', '于格', 1093, 1125, C, 'count of Troyes, the first to use the title count of Champagne; joined the Templars (1125)', '特鲁瓦伯爵，首用香槟伯爵称号；加入圣殿骑士团（1125年）', 'Hugh of Champagne', '香槟的于格'),
    ('Theobald II', '蒂博二世', 1125, 1152, C, 'count of Blois (Theobald IV) and Meaux, count of Champagne from 1125; founded the fairs', '布卢瓦（蒂博四世）与莫城伯爵，1125年起为香槟伯爵；创设集市', 'Theobald the Great', '伟大的蒂博'),
    ('Henry I', '亨利一世', 1152, 1181, C, 'built the palace and chancery of Troyes; died 16 March 1181', '建特鲁瓦宫殿与文书院；1181年3月16日卒', 'Henry the Liberal', '慷慨者亨利'),
    ('Marie of France', '法兰西的玛丽', 1181, 1187, C, 'widow of Henry I, regent for her son Henry II', '亨利一世之遗孀，为其子亨利二世摄政', {'title': REGENT_N, 'role': REG}),
    ('Henry II', '亨利二世', 1181, 1197, C, 'king of Jerusalem (1192)', '耶路撒冷国王（1192年）'),
    ('Marie of France', '法兰西的玛丽', 1190, 1197, C, 'regent while Henry II was in the Holy Land', '亨利二世在圣地期间摄政', {'title': REGENT_N, 'role': REG}),
    ('Theobald III', '蒂博三世', 1197, 1201, C, 'died 24 May 1201 before the birth of his son', '1201年5月24日卒于其子出生之前'),
    ('Blanche of Navarre', '纳瓦拉的布兰卡', 1201, 1222, C, 'widow of Theobald III, regent for her son Theobald IV; won the War of the Succession of Champagne', '蒂博三世之遗孀，为其子蒂博四世摄政；赢得香槟继承战争', {'title': REGENT_N, 'role': REG}),
    ('Theobald IV', '蒂博四世', 1201, 1253, C, 'born posthumously; king of Navarre from 1234 (Theobald I); trouvère', '遗腹而生；1234年起为纳瓦拉国王（蒂博一世）；行吟诗人', 'Theobald the Troubadour', '游吟诗人蒂博'),
    ('Theobald V', '蒂博五世', 1253, 1270, C, 'king of Navarre (Theobald II)', '纳瓦拉国王（蒂博二世）'),
    ('Henry III', '亨利三世', 1270, 1274, C, 'king of Navarre (Henry I)', '纳瓦拉国王（亨利一世）', 'Henry the Fat', '胖子亨利'),
    ('Blanche of Artois', '阿图瓦的布兰卡', 1274, 1284, C, 'widow of Henry III, regent for her daughter Joan', '亨利三世之遗孀，为其女让娜摄政', {'title': REGENT_N, 'role': REG}),
    ('Edmund', '埃德蒙', 1276, 1284, C, 'earl of Lancaster, second husband of Blanche, regent and "palatine count of Champagne and Brie"', '兰开斯特伯爵，布兰卡之第二任丈夫，摄政，称“香槟与布里宫伯”', 'Edmund Crouchback', '驼背埃德蒙', {'title': REGENT_N, 'role': REG}),
    ('Joan', '让娜', 1274, 1305, C, 'countess in her own right and queen of Navarre; married the future Philip IV (16 August 1284)', '以本身权利为女伯爵兼纳瓦拉女王；嫁未来之腓力四世（1284年8月16日）', 'Joan I of Navarre', '纳瓦拉的让娜一世', {'title': COUNTESS}),
    ('Philip', '腓力', 1284, 1305, C, 'count by marriage to Joan; king of France from 1285 (Philip IV)', '以娶让娜为伯爵；1285年起为法国国王（腓力四世）', 'Philip IV of France', '法王腓力四世'),
    ('Louis', '路易', 1305, 1314, C, 'son of Joan and Philip IV; king of France from 29 November 1314 (Louis X), when the county was united to the crown', '让娜与腓力四世之子；1314年11月29日即位为法国国王（路易十世），伯国并入王室', 'Louis X of France', '法王路易十世', {'src': W + ';' + B_CHA})],
    W + ';' + B_CHA, LCH, COUNT)

# ---- Burgundy 1032–1361: enwiki "Duke of Burgundy" (House of Burgundy)
NEW(BUC, [
    ('Robert I', '罗贝尔一世', 1032, 1076, C, 'younger son of Robert II of France; received the duchy as a settlement with his brother Henry I', '法王罗贝尔二世之幼子；以与其兄亨利一世之和解得公国', 'Robert the Old', '老罗贝尔'),
    ('Hugh I', '于格一世', 1076, 1079, C, 'grandson of Robert I; abdicated to become a monk of Cluny', '罗贝尔一世之孙；退位为克吕尼修士'),
    ('Odo I', '厄德一世', 1079, 1103, C, 'brother of Hugh I; died on crusade (23 March 1103)', '于格一世之弟；卒于十字军途中（1103年3月23日）', 'Odo Borel', '红发厄德'),
    ('Hugh II', '于格二世', 1103, 1143, C, '', '', 'Hugh the Peaceful', '和平者于格'),
    ('Odo II', '厄德二世', 1143, 1162, C, '', ''),
    ('Hugh III', '于格三世', 1162, 1192, C, 'invaded by Philip II (1186); died at Acre (25 August 1192)', '遭腓力二世入侵（1186年）；卒于阿卡（1192年8月25日）'),
    ('Odo III', '厄德三世', 1192, 1218, C, 'fought for Philip II at Bouvines (1214)', '于布汶为腓力二世作战（1214年）'),
    ('Alice of Vergy', '韦尔吉的阿利克丝', 1218, 1229, PR, 'widow of Odo III, regent for her son Hugh IV', '厄德三世之遗孀，为其子于格四世摄政', {'title': REGENT_N, 'role': REG}),
    ('Hugh IV', '于格四世', 1218, 1272, C, 'bought Chalon and Auxonne (1237); titular king of Thessalonica (1266)', '购得沙隆与欧索讷（1237年）；名义帖撒罗尼迦国王（1266年）'),
    ('Robert II', '罗贝尔二世', 1272, 1306, C, 'the list gives 1271; chamberlain of France', '列表作1271年；法国侍从长'),
    ('Agnes of France', '法兰西的阿涅丝', 1306, 1311, PR, 'widow of Robert II, regent for her son Hugh V', '罗贝尔二世之遗孀，为其子于格五世摄政', {'title': REGENT_N, 'role': REG}),
    ('Hugh V', '于格五世', 1306, 1315, C, 'died 9 May 1315', '1315年5月9日卒'),
    ('Odo IV', '厄德四世', 1315, 1350, C, 'count of Burgundy and Artois by marriage (1330); died 3 April 1350 (Britannica dates Philip\'s accession 1349)', '以婚姻为勃艮第与阿图瓦伯爵（1330年）；1350年4月3日卒（不列颠百科作腓力1349年即位）'),
    ('Philip I', '腓力一世', 1350, 1361, C, 'grandson of Odo IV; declared of age in 1360; died 21 November 1361', '厄德四世之孙；1360年宣布成年；1361年11月21日卒', 'Philip of Rouvres', '鲁夫尔的腓力', {'src': W + ';' + B_PHR}),
    ('Joan of Boulogne', '布洛涅的让娜', 1350, 1360, C, 'mother of Philip, regent with her second husband John II of France (married February 1350); died 1360', '腓力之母，与其第二任丈夫法王约翰二世（1350年2月成婚）共同摄政；1360年卒', {'title': REGENT_N, 'role': REG, 'src': W + ';' + B_PHR})],
    W + ';' + B_BUR, LBU, DUKE)

# ---- Béarn: enwiki "Viscounts of Béarn" (list; Francis Phoebus from 1472 and Louis XIII 1610–1620 completed from "Viscounty of Béarn")
LBE = ('enwiki "Viscounts of Béarn" and "Viscounty of Béarn"', '英文维基“贝阿恩子爵”与“贝阿恩子爵领”')
NEW(BEA, [
    ('Gaston III', '加斯东三世', 1347, 1391, C, 'count of Foix, viscount from 1343 (Gaston X of Béarn); declared Béarn held "from God" (1347); lord of Béarn from 1364', '富瓦伯爵，1343年起为子爵（贝阿恩之加斯东十世）；宣称贝阿恩“受之于上帝”（1347年）；1364年起称贝阿恩领主', 'Gaston Fébus', '加斯东·费布斯'),
    ('Matthew', '马蒂厄', 1391, 1398, C, 'viscount of Castelbon, cousin of Gaston', '卡斯泰尔邦子爵，加斯东之堂侄', 'Matthew of Castelbon', '卡斯泰尔邦的马蒂厄'),
    ('Isabella', '伊莎贝拉', 1398, 1428, C, 'sister of Matthew, countess of Foix; ruled with her husband Archambaud and then their son John', '马蒂厄之妹，富瓦女伯爵；与其夫阿尔尚博及其子让共治', 'Isabella of Foix', '富瓦的伊莎贝拉', {'title': VISCESS}),
    ('Archambaud', '阿尔尚博', 1398, 1412, C, 'captal de Buch, ruler by marriage to Isabella', '布赫领主，以娶伊莎贝拉而统治', 'Archambaud of Grailly', '格拉伊的阿尔尚博'),
    ('John I', '让一世', 1412, 1436, C, 'son of Isabella and Archambaud; count of Foix and Bigorre', '伊莎贝拉与阿尔尚博之子；富瓦与比戈尔伯爵', 'John of Foix', '富瓦的让'),
    ('Gaston IV', '加斯东四世', 1436, 1472, C, 'married Eleanor, heiress of Navarre', '娶纳瓦拉女继承人埃莉诺'),
    ('Francis Phoebus', '弗朗索瓦·菲比斯', 1472, 1483, C, 'grandson of Gaston IV (the list gives 1479–1483); king of Navarre from 1479', '加斯东四世之孙（列表作1479—1483年）；1479年起为纳瓦拉国王'),
    ('Madeleine of France', '法兰西的玛德莱娜', 1472, 1494, PR, 'sister of Louis XI, mother of Francis Phoebus and Catherine, regent for both', '路易十一之妹，弗朗索瓦·菲比斯与卡特琳之母，为二人摄政', {'title': REGENT_N, 'role': REG}),
    ('Catherine', '卡特琳', 1483, 1517, C, 'sister of Francis Phoebus, queen of Navarre', '弗朗索瓦·菲比斯之妹，纳瓦拉女王', 'Catherine of Navarre', '纳瓦拉的卡特琳', {'title': VISCESS}),
    ('John', '让', 1484, 1516, C, 'ruler by marriage to Catherine; king of Navarre (John III); lost Upper Navarre (1512)', '以娶卡特琳而统治；纳瓦拉国王（约翰三世）；失上纳瓦拉（1512年）', 'John of Albret', '阿尔布雷的让'),
    ('Henry I', '亨利一世', 1517, 1555, C, 'son of Catherine, king of Navarre (Henry II)', '卡特琳之子，纳瓦拉国王（亨利二世）', 'Henry II of Navarre', '纳瓦拉的亨利二世'),
    ('Joan', '让娜', 1555, 1572, C, 'daughter of Henry I, queen of Navarre; outlawed Catholic worship in Béarn', '亨利一世之女，纳瓦拉女王；于贝阿恩禁止天主教礼拜', 'Jeanne d\'Albret', '让娜·达尔布雷', {'title': VISCESS}),
    ('Antoine', '安托万', 1555, 1562, C, 'Antoine of Bourbon, ruler by marriage to Joan; killed at the siege of Rouen (1562)', '波旁的安托万，以娶让娜而统治；于鲁昂之围战死（1562年）', 'Antoine of Navarre', '纳瓦拉的安托万'),
    ('Henry II', '亨利二世', 1572, 1610, C, 'king of Navarre (Henry III) and from 1589 of France (Henry IV); kept Béarn apart from the French crown', '纳瓦拉国王（亨利三世），1589年起为法国国王（亨利四世）；使贝阿恩独立于法国王室之外', 'Henry IV of France', '法王亨利四世'),
    ('Catherine of Bourbon', '波旁的卡特琳', 1589, 1599, PR, 'sister of Henry, his regent in Béarn and Navarre until her marriage', '亨利之妹，其于贝阿恩与纳瓦拉之摄政，至其出嫁', {'title': REGENT_N, 'role': REG}),
    ('Louis I', '路易一世', 1610, 1620, C, 'Louis XIII of France; incorporated Béarn by the Edict of Union (October 1620)', '法王路易十三；以合并敕令并入贝阿恩（1620年10月）', 'Louis XIII of France', '法王路易十三', {'src': W + ';' + HER_NAV})],
    W, LBE, VISC)

# ---- Lorraine: enwiki "Duke of Lorraine" (House of Lorraine)
LLO = ('enwiki "Duke of Lorraine" (list of dukes)', '英文维基“洛林公爵”（公爵列表）')
NEW(LO1, [
    ('Antoine', '安托万', 1542, 1544, C, 'duke from 1508 (the span starts in 1542); died 14 June 1544', '1508年起为公爵（政权自1542年起计）；1544年6月14日卒', 'Antoine the Good', '好人安托万'),
    ('Francis I', '弗朗索瓦一世', 1544, 1545, C, 'died 12 June 1545', '1545年6月12日卒'),
    ('Christina of Denmark', '丹麦的克里斯蒂娜', 1545, 1552, C, 'widow of Francis I, regent for her son Charles III with Nicholas of Vaudémont; removed by Henry II of France (1552)', '弗朗索瓦一世之遗孀，与沃代蒙的尼古拉共为其子查理三世摄政；为法王亨利二世所逐（1552年）', {'title': REGENT_N, 'role': REG}),
    ('Nicholas of Vaudémont', '沃代蒙的尼古拉', 1545, 1559, PR, 'uncle of Charles III, co-regent, sole regent from 1552 while the duke was at the French court', '查理三世之叔，共同摄政，1552年起公爵居于法国宫廷期间独任摄政', {'title': REGENT_N, 'role': REG}),
    ('Charles III', '查理三世', 1545, 1608, C, 'built the new town of Nancy; died 14 May 1608', '建南锡新城；1608年5月14日卒', 'Charles the Great', '伟大的查理'),
    ('Henry II', '亨利二世', 1608, 1624, C, 'died 31 July 1624', '1624年7月31日卒', 'Henry the Good', '好人亨利'),
    ('Nicole', '妮科尔', 1624, 1625, C, 'daughter of Henry II, set aside by the Estates of Lorraine (25 November 1625)', '亨利二世之女，为洛林三级会议所废（1625年11月25日）', {'title': DUCHESS}),
    ('Francis II', '弗朗索瓦二世', 1625, 1625, C, 'brother of Henry II; abdicated within days for his son Charles IV', '亨利二世之弟；数日内让位于其子查理四世'),
    ('Charles IV', '查理四世', 1625, 1634, C, 'abdicated for his brother (19 January 1634) and fought as an imperial and Spanish general', '让位于其弟（1634年1月19日），为帝国与西班牙将领作战'),
    ('Nicholas II', '尼古拉二世', 1634, 1634, C, 'Nicholas Francis, brother of Charles IV; fled into exile and resigned (1 April 1634)', '尼古拉·弗朗索瓦，查理四世之弟；出逃流亡并让位（1634年4月1日）', 'Nicholas Francis', '尼古拉·弗朗索瓦')],
    W + ';' + ENC_LOR, LLO, DUKE)
NEW(LO2, [('Charles IV', '查理四世', 1661, 1670, C, 'restored by the Treaty of Vincennes; in exile again from 1670, died 18 September 1675', '依万塞讷条约复位；1670年起再度流亡，1675年9月18日卒')], W + ';' + ENC_LOR, LLO, DUKE)
NEW(LO3, [
    ('Leopold', '利奥波德', 1697, 1729, C, 'duke from 1690 in exile, restored by the Peace of Ryswick (30 October 1697); died 27 March 1729', '1690年起流亡中为公爵，依里斯维克和约复位（1697年10月30日）；1729年3月27日卒', 'Leopold the Good', '好人利奥波德'),
    ('Francis III', '弗朗索瓦三世', 1729, 1737, C, 'exchanged Lorraine for Tuscany (9 July 1737); Holy Roman Emperor from 1745', '以洛林换托斯卡纳（1737年7月9日）；1745年起为神圣罗马皇帝', 'Francis Stephen', '弗朗茨·斯特凡', {'src': W + ';' + EBS_LOR})],
    W + ';' + ENC_LOR, LLO, DUKE)

# ---- Sedan: enwiki "Principality of Sedan" (princes 1560–1642)
LSE = ('enwiki "Principality of Sedan" (princes of Sedan)', '英文维基“色当公国”（色当王公）')
NEW(SED, [
    ('Henri-Robert', '亨利-罗贝尔', 1560, 1574, C, 'lord of Sedan from 1556; declared Sedan independent (1560); a Huguenot', '1556年起为色当领主；宣布色当独立（1560年）；胡格诺派', 'Henri-Robert de La Marck', '亨利-罗贝尔·德·拉马克'),
    ('Guillaume-Robert', '纪尧姆-罗贝尔', 1574, 1588, C, 'son of Henri-Robert, a minor at his accession; died 11 January 1588', '亨利-罗贝尔之子，即位时年幼；1588年1月11日卒', 'Guillaume-Robert de La Marck', '纪尧姆-罗贝尔·德·拉马克'),
    ('Charlotte', '夏洛特', 1588, 1594, C, 'sister of Guillaume-Robert; married Henri de La Tour d\'Auvergne (1591) and left him her lands', '纪尧姆-罗贝尔之妹；嫁亨利·德·拉图尔·多韦涅（1591年）并遗其领地', 'Charlotte de La Marck', '夏洛特·德·拉马克', {'title': PRINCESS}),
    ('Henri', '亨利', 1591, 1623, C, 'prince by marriage to Charlotte and then by her will; marshal of France', '以娶夏洛特、继依其遗嘱为王公；法国元帅', 'Henri de La Tour d\'Auvergne', '亨利·德·拉图尔·多韦涅'),
    ('Elisabeth of Nassau', '拿骚的伊丽莎白', 1623, 1626, PR, 'widow of Henri, regent for her son Frédéric-Maurice, a minor', '亨利之遗孀，为其年幼之子弗雷德里克-莫里斯摄政', {'title': REGENT_N, 'role': REG, 'ep': 'circa'}),
    ('Frédéric-Maurice', '弗雷德里克-莫里斯', 1623, 1642, C, 'won at La Marfée (1641); ceded Sedan\'s sovereignty to Louis XIII (1642)', '胜于拉马尔费（1641年）；将色当主权让予路易十三（1642年）', 'Frédéric-Maurice de La Tour d\'Auvergne', '弗雷德里克-莫里斯·德·拉图尔·多韦涅')],
    W + ';' + SEN_SED, LSE, PRINCE)

# ------------------------------------------------------------------ 3. attributes (§7); rows are cut at the gaps (V10), primary on the longest piece (V8)
d.add_term('places', id='place.autun', en='Autun', zh='欧坦', note_en='Seat of Richard the Justiciar, count of Autun and duke of Burgundy', note_zh='欧坦伯爵兼勃艮第公爵司法者理查之驻地',
           modern_en='Autun', modern_zh='欧坦', country='FRA', lat='46.9517', lon='4.2994', wikidata='Q190827', source=W)
F, T, N_ = 'false', 'true', None
def A(pid, attr, val, role, s, e, nen='', nzh='', cert='probable', src=W, primary=None):
    sps = sorted(d.spans(pid), key=lambda x: int(x['start']))
    lo = s if s is not None else int(sps[0]['start'])
    hi = e if e is not None else int(sps[-1]['end'])
    pieces = [(max(lo, int(x['start'])), min(hi, int(x['end']))) for x in sps if max(lo, int(x['start'])) < min(hi, int(x['end']))]
    longest = max(pieces, key=lambda p: p[1] - p[0])
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh).items() if v}
    has_primary = any(r['polity_id'] == pid and r['attribute'] == attr and r['is_primary'] == T for r in d.t['polity_attributes'])
    pr = primary if primary is not None else (F if has_primary else T)
    for p in pieces:
        d.add_attribute(pid, attr, val, role, start=p[0], end=p[1], is_primary=pr if p == longest else F, source=src, **kw)
CATH, PROT, OFF, GT, REL, LANG, ETH, CAP = 'rel.catholicism', 'rel.protestantism', 'official', 'government_type', 'religion', 'language', 'ethnic_group', 'capital'
FEUD, ABS, MON_ = 'gov.mon.feudal', 'gov.mon.absolute', 'gov.mon'
LAT, FRE, OCC, DUT, GER = 'lang.latin', 'lang.french', 'lang.old_occitan', 'lang.dutch', 'lang.german'
def FIEF(pid, gt_en, gt_zh, rel_en, rel_zh):
    A(pid, GT, FEUD, '', N_, N_, gt_en, gt_zh, cert='certain')
    A(pid, REL, CATH, OFF, N_, N_, rel_en, rel_zh, cert='certain')
# Toulouse
FIEF(TOU, 'Comital rule over viscounts and castellans of Toulouse, Albi, Quercy and Rouergue; the consuls of Toulouse from 1152', '伯爵统治图卢兹、阿尔比、凯尔西与鲁埃格之子爵与城堡主；1152年起有图卢兹执政官',
     'Catholic; the Cathar church spread in the 12th century and was suppressed by the crusade and the Inquisition (from 1233)', '天主教；清洁派教会于12世纪蔓延，为十字军与宗教裁判所（1233年起）所镇压')
A(TOU, ETH, 'eth.occitan', 'ruling', N_, N_, 'The house of Rouergue (Raymondines)', '鲁埃格家族（雷蒙家族）', cert='certain')
A(TOU, LANG, LAT, OFF, N_, N_, 'Latin', '拉丁语', cert='certain', primary=T)
A(TOU, LANG, OCC, OFF, 1100, N_, 'Occitan in charters from the 12th century; the language of the troubadours', '12世纪起特许状用奥克语；游吟诗人之语言')
A(TOU, CAP, 'place.toulouse', 'seat', N_, N_, 'Toulouse (the Château Narbonnais); Saint-Gilles under Raymond IV', '图卢兹（纳博讷城堡）；雷蒙四世时为圣吉勒', cert='certain')
# Flanders
FIEF(FLA, 'Comital rule through castellans and bailiffs; the great towns (Ghent, Bruges, Ypres) and from the 14th century the Four Members shared in government', '伯爵经由城堡主与巴伊统治；大城市（根特、布鲁日、伊珀尔）及14世纪起之四成员共享政务',
     'Catholic; the dioceses of Thérouanne, Tournai and Arras; Saint-Bertin, Saint-Bavo and Saint-Peter of Ghent', '天主教；泰鲁阿讷、图尔奈与阿拉斯教区；圣贝尔坦、圣巴夫与根特圣彼得修道院')
A(FLA, ETH, 'eth.flemish', 'ruling', N_, 1244, 'The counts of the houses of Flanders, Alsace and Hainaut', '佛兰德、阿尔萨斯与埃诺家族诸伯', cert='probable')
A(FLA, ETH, 'eth.french', 'ruling', 1244, N_, 'The house of Dampierre', '当皮埃尔家族', cert='certain')
A(FLA, LANG, LAT, OFF, N_, N_, 'Latin', '拉丁语', cert='certain', primary=T)
A(FLA, LANG, FRE, OFF, 1221, N_, 'French in comital acts from the early 13th century', '13世纪初起伯爵文书用法语')
A(FLA, LANG, DUT, 'majority', N_, N_, 'Middle Dutch (Flemish), spoken in the county and used by the towns from the 13th century', '中古荷兰语（佛拉芒语），伯国通行，13世纪起为诸城所用')
A(FLA, CAP, 'place.bruges', 'seat', N_, N_, 'Bruges (the Burg); the counts also resided at Ghent (Gravensteen) and Lille', '布鲁日（城堡区）；伯爵亦居于根特（伯爵城堡）与里尔', cert='certain')
A(FLA, CAP, 'place.ghent', 'secondary', N_, N_, 'Ghent, the counts\' castle of the Gravensteen (1180)', '根特，伯爵城堡（1180年）', cert='certain')
# Burgundy c. 880–1004
FIEF(BUE, 'Ducal rule over the counts of Autun, Dijon, Chalon, Auxerre and Nevers, many held by the duke himself through viscounts', '公爵统治欧坦、第戎、沙隆、欧塞尔与讷韦尔诸伯爵，多由公爵本人经子爵领有',
     'Catholic; Cluny founded (910) and the reform of Saint-Bénigne of Dijon', '天主教；克吕尼修道院创立（910年）与第戎圣贝尼涅修道院之改革')
A(BUE, ETH, 'eth.frank', 'ruling', N_, N_, 'The Bosonid (Richardine) and Robertian houses, Frankish', '博松（理查）家族与罗贝尔家族，法兰克世家', cert='certain')
A(BUE, LANG, LAT, OFF, N_, N_, 'Latin', '拉丁语', cert='certain')
A(BUE, CAP, 'place.autun', 'seat', N_, 956, 'Autun, Richard\'s county', '欧坦，理查之伯国', primary=T)
A(BUE, CAP, 'place.dijon', 'seat', 956, N_, 'Dijon and Beaune under the Robertian dukes', '罗贝尔家族诸公时为第戎与博讷')
# Champagne
FIEF(CHA, 'Comital rule through about thirty castellanies and from the 13th century bailiffs; chancery and accounts at Troyes from Henry the Liberal', '伯爵经由约三十个城堡区、13世纪起经由巴伊统治；慷慨者亨利起于特鲁瓦设文书院与账房',
     'Catholic; Clairvaux (1115) and the Cistercians; the archbishopric of Reims and the bishoprics of Troyes and Châlons', '天主教；明谷修道院（1115年）与熙笃会；兰斯大主教区与特鲁瓦、沙隆主教区')
A(CHA, ETH, 'eth.french', 'ruling', N_, N_, 'The house of Blois-Champagne', '布卢瓦-香槟家族', cert='certain')
A(CHA, LANG, LAT, OFF, N_, N_, 'Latin', '拉丁语', cert='certain', primary=T)
A(CHA, LANG, FRE, OFF, 1230, N_, 'French in comital acts from about 1230', '约1230年起伯爵文书用法语')
A(CHA, CAP, 'place.troyes', 'seat', N_, N_, 'Troyes (the comital palace); Provins was a second residence', '特鲁瓦（伯爵宫殿）；普罗万为第二驻地', cert='certain')
# Burgundy 1032–1361
FIEF(BUC, 'Ducal rule over the counts and lords west of the Saône; baillis and a ducal council from the 13th century', '公爵统治索恩河以西之伯爵与领主；13世纪起设巴伊与公爵议会',
     'Catholic; Cluny, Cîteaux (1098) and the bishopric of Langres', '天主教；克吕尼、熙笃（1098年）与朗格勒主教区')
A(BUC, ETH, 'eth.french', 'ruling', N_, N_, 'The Capetian house of Burgundy', '卡佩系勃艮第家族', cert='certain')
A(BUC, LANG, LAT, OFF, N_, N_, 'Latin', '拉丁语', cert='certain', primary=T)
A(BUC, LANG, FRE, OFF, 1250, N_, 'French in ducal acts from the mid-13th century', '13世纪中叶起公爵文书用法语')
A(BUC, CAP, 'place.dijon', 'seat', N_, N_, 'Dijon (the ducal palace)', '第戎（公爵宫殿）', cert='certain')
# Béarn
A(BEA, GT, FEUD, '', N_, N_, 'Lordship with the Cour Majour and the Estates of Béarn; the sovereign\'s council and from 1519 a sovereign council at Pau', '设大法庭与贝阿恩三级会议之领主政体；主权者之议会，1519年起于波城设主权议会', cert='probable')
A(BEA, REL, CATH, OFF, N_, 1571, 'Catholic until Jeanne III\'s ordinances', '让娜三世颁令前为天主教', cert='certain', primary=T)
A(BEA, REL, PROT, OFF, 1571, N_, 'Reformed (Calvinist) by Jeanne III\'s ecclesiastical ordinances (1571); Catholic worship partly restored by Henry (1599)', '依让娜三世之教会法令（1571年）为归正宗（加尔文宗）；亨利部分恢复天主教礼拜（1599年）', cert='certain')
A(BEA, ETH, 'eth.occitan', 'ruling', N_, 1555, 'The houses of Foix, Grailly and Albret', '富瓦、格拉伊与阿尔布雷家族', cert='certain', primary=T)
A(BEA, ETH, 'eth.french', 'ruling', 1555, N_, 'The house of Bourbon', '波旁家族', cert='certain')
A(BEA, LANG, OCC, OFF, N_, N_, 'Béarnese Occitan, required by law in the courts and used by the Estates', '贝阿恩奥克语，法律规定用于法庭，三级会议亦用之', cert='certain')
A(BEA, CAP, 'place.orthez', 'seat', N_, 1464, 'Orthez (the Moncade castle)', '奥尔泰兹（蒙卡德城堡）', cert='certain', primary=F)
A(BEA, CAP, 'place.pau', 'seat', 1464, N_, 'Pau, proclaimed capital in 1464', '波城，1464年定为首都', cert='certain', primary=T)
# Lorraine
for pid, s_, e_, gt, gen, gzh in [(LO1, N_, N_, FEUD, 'Ducal rule with the Estates General of Lorraine (until 1629) and the bailliages of Nancy, Vosges and Germany', '公爵统治，设洛林三级会议（至1629年）及南锡、孚日与德意志诸巴伊区'),
                                   (LO2, N_, N_, ABS, 'Ducal rule without the Estates; the duke\'s council', '无三级会议之公爵统治；公爵议会'),
                                   (LO3, N_, N_, ABS, 'Ducal rule through the council of state and the Cour souveraine; the Code Léopold (1701)', '经由国务会议与最高法院之公爵统治；《利奥波德法典》（1701年）')]:
    A(pid, GT, gt, '', s_, e_, gen, gzh, cert='probable')
    A(pid, REL, CATH, OFF, N_, N_, 'Catholic; the university of Pont-à-Mousson (1572), a centre of the Counter-Reformation', '天主教；蓬塔穆松大学（1572年），反宗教改革之中心', cert='certain')
    A(pid, ETH, 'eth.french', 'ruling', N_, N_, 'The house of Lorraine (Vaudémont)', '洛林家族（沃代蒙）', cert='certain')
    A(pid, LANG, FRE, OFF, N_, N_, 'French', '法语', cert='certain', primary=T)
    A(pid, LANG, GER, OFF, N_, N_, 'German in the bailliage of Germany (German Lorraine)', '德意志巴伊区（德语洛林）用德语')
A(LO1, CAP, 'place.nancy', 'seat', N_, N_, 'Nancy (the ducal palace)', '南锡（公爵宫殿）', cert='certain')
A(LO2, CAP, 'place.nancy', 'seat', N_, N_, 'Nancy, its fortifications razed', '南锡，城防已拆毁', cert='certain')
A(LO3, CAP, 'place.nancy', 'official', N_, N_, 'Nancy, the capital', '南锡，首都', cert='certain', primary=T)
A(LO3, CAP, 'place.luneville', 'seat', 1702, N_, 'Lunéville, the court and government from the French occupation of Nancy (1702)', '吕内维尔，自法军占据南锡（1702年）起为宫廷与政府驻地', cert='certain', primary=F)
# Sedan
A(SED, GT, MON_, '', N_, N_, 'A sovereign principality: the prince\'s council, a sovereign court and the town\'s fortress', '主权公国：王公议会、最高法庭与城中要塞', cert='probable')
A(SED, REL, PROT, OFF, N_, N_, 'Reformed (Huguenot); the Academy of Sedan (1579) trained pastors', '归正宗（胡格诺派）；色当学院（1579年）培养牧师', cert='certain')
A(SED, ETH, 'eth.french', 'ruling', N_, N_, 'The houses of La Marck and La Tour d\'Auvergne', '拉马克与拉图尔·多韦涅家族', cert='certain')
A(SED, LANG, FRE, OFF, N_, N_, 'French', '法语', cert='certain')
A(SED, CAP, 'place.sedan', 'seat', N_, N_, 'Sedan (the château)', '色当（城堡）', cert='certain')

# ------------------------------------------------------------------ 4. measures (§7b): one row per graded phase (Cliopatria v0.21, cloned 2026-11-20)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), d._end(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), d._end(p['end'])))]
GAP = lambda name, yrs, a: (f'Area: Cliopatria "{name}" {yrs}, {a:g} thousand km².', f'面积：Cliopatria“{name}”{yrs}年，{a:g}千平方公里。')
EST = lambda a, en, zh: (f'Area: about {a:g} thousand km² ({en}); estimate.', f'面积：约{a:g}千平方公里（{zh}）；估计。')
def M(a, ay, am, asrc, acert, aen, azh, p, py, pen, pzh, pcert='disputed', psrc=W):
    return (a, ay, am, asrc, acert, p, py, 'estimate', psrc, pcert,
            aen + f' Population: about {p:g} million in {py} ({pen}); rough estimate.', azh + f'人口：{py}年约{p:g}百万（{pzh}）；粗略估计。')
NOCL = 'Cliopatria draws no layer before 990'
MEAS = {
    TOU: [M(21, 900, 'estimate', CLIO, 'disputed', *EST(21, f'the county with Rouergue and Quercy, as drawn from 990; {NOCL}', '伯国连同鲁埃格与凯尔西，按990年起所绘；Cliopatria 990年前无图层'), 0.35, 900, 'Toulouse, Rouergue and Quercy', '图卢兹、鲁埃格与凯尔西'),
          M(21.4, 1000, 'gis', CLIO, 'probable', *GAP('County of Toulouse', '990–1027', 21.4), 0.45, 1000, 'the county', '伯国'),
          M(21.4, 1050, 'gis', CLIO, 'probable', *GAP('County of Toulouse', '1040–1065', 21.4), 0.5, 1050, 'the county without Saint-Gilles', '不含圣吉勒之伯国'),
          M(52.9, 1160, 'gis', CLIO, 'probable', *GAP('County of Toulouse', '1152–1187', 52.9), 1, 1160, 'Toulouse with Rouergue, Saint-Gilles and the march of Provence', '图卢兹连同鲁埃格、圣吉勒与普罗旺斯边区'),
          M(52.8, 1200, 'gis', CLIO, 'probable', *GAP('County of Toulouse', '1188–1205', 52.8), 1.1, 1200, 'before the crusade', '十字军之前'),
          M(48.2, 1240, 'gis', CLIO, 'probable', *GAP('County of Toulouse', '1236–1240', 48.2), 0.8, 1240, 'after the crusade and the Treaty of Paris', '十字军与巴黎条约之后')],
    FLA: [M(15, 920, 'estimate', CLIO, 'disputed', *EST(15, f'the coastal pagi with Ghent and the Boulonnais; {NOCL}', '沿海诸县连同根特与布洛涅地区；Cliopatria 990年前无图层'), 0.23, 920, 'early Flanders', '早期佛兰德'),
          M(17.6, 1030, 'gis', CLIO, 'probable', *GAP('County of Flanders', '1010–1151', 17.6), 0.35, 1030, 'Flanders with Artois', '佛兰德连同阿图瓦'),
          M(17.6, 1100, 'gis', CLIO, 'probable', *GAP('County of Flanders', '1010–1151', 17.6), 0.45, 1100, 'Flanders with Artois', '佛兰德连同阿图瓦'),
          M(36.8, 1170, 'gis', CLIO, 'probable', *GAP('County of Flanders', '1169–1187', 36.8) , 0.7, 1170, 'Flanders, Artois and Vermandois', '佛兰德、阿图瓦与韦尔芒杜瓦'),
          M(9.2, 1200, 'gis', CLIO, 'disputed', *GAP('County of Flanders', '1188–1215', 9.2), 0.55, 1200, 'Flanders without Artois', '不含阿图瓦之佛兰德'),
          M(14.7, 1265, 'gis', CLIO, 'probable', *GAP('County of Flanders', '1260–1271', 14.7), 0.7, 1265, 'Flanders', '佛兰德'),
          M(11.5, 1310, 'gis', CLIO, 'probable', *GAP('County of Flanders', '1305–1325', 11.5), 0.75, 1310, 'Flanders without Walloon Flanders after 1312', '1312年后不含瓦隆佛兰德之佛兰德'),
          M(25, 1360, 'gis', CLIO, 'probable', *GAP('County of Flanders', '1333–1374', 25.0), 0.65, 1360, 'after the Black Death; with Mechelen and Antwerp from 1357', '黑死病之后；1357年起连同梅赫伦与安特卫普')],
    BUE: [M(31.6, 918, 'estimate', CLIO, 'disputed', *EST(31.6, f'Richard\'s ducatus, taken from Cliopatria\'s "Duchy of Burgundy" of 1003–1009; {NOCL}', '理查之公国，取Cliopatria“Duchy of Burgundy”1003—1009年之范围；Cliopatria 990年前无图层'), 0.35, 918, 'the duchy', '公国'),
          M(31.6, 950, 'estimate', CLIO, 'disputed', *EST(31.6, 'as drawn for 1003–1009', '按1003—1009年所绘'), 0.38, 950, 'the duchy', '公国'),
          M(31.6, 1003, 'gis', CLIO, 'probable', *GAP('Duchy of Burgundy', '1003–1009', 31.6), 0.4, 1000, 'the duchy', '公国')],
    CHA: [M(27.5, 1025, 'gis', CLIO, 'probable', *GAP('County of Champagne', '1003–1027', 27.5), 0.4, 1025, 'Troyes and Meaux with the lesser lordships; Blois and Chartres count to the kingdom', '特鲁瓦与莫城连同小领地；布卢瓦与沙特尔计入王国'),
          M(25.2, 1110, 'gis', CLIO, 'probable', *GAP('County of Champagne', '1094–1125', 25.2), 0.5, 1110, 'Troyes, Bar-sur-Aube and Vitry', '特鲁瓦、奥布河畔巴尔与维特里'),
          M(25.2, 1180, 'gis', CLIO, 'probable', *GAP('County of Champagne', '1152–1205', 25.2), 0.63, 1180, 'Champagne and Brie', '香槟与布里'),
          M(25.2, 1230, 'gis', CLIO, 'probable', *GAP('County of Champagne', '1216–1259', 25.2), 0.7, 1230, 'Champagne and Brie at the height of the fairs', '集市鼎盛时之香槟与布里'),
          M(25.3, 1280, 'gis', CLIO, 'probable', *GAP('County of Champagne', '1279–1284', 25.3), 0.7, 1280, 'Champagne and Brie', '香槟与布里')],
    BUC: [M(18, 1050, 'estimate', CLIO, 'disputed', *EST(18, 'the duchy west of the Saône; Cliopatria draws it only for 1010–1017 (18.2) and as part of the royal demesne to 1055', '索恩河以西之公国；Cliopatria仅于1010—1017年绘出（18.2），1055年前绘入王领'), 0.32, 1050, 'the duchy', '公国'),
          M(18, 1150, 'estimate', CLIO, 'disputed', *EST(18, 'the duchy west of the Saône; no Cliopatria layer 1018–1384', '索恩河以西之公国；Cliopatria 1018—1384年无图层'), 0.38, 1150, 'the duchy', '公国'),
          M(22, 1280, 'estimate', CLIO, 'disputed', *EST(22, 'the duchy with Chalon and Auxonne, bought in 1237', '公国连同1237年购得之沙隆与欧索讷'), 0.45, 1280, 'the duchy', '公国'),
          M(22, 1340, 'estimate', CLIO, 'disputed', *EST(22, 'the duchy; Artois and the Free County, held in union, are not counted', '公国；以共主所领之阿图瓦与自由伯国不计'), 0.42, 1350, 'after the Black Death', '黑死病之后')],
    BEA: [M(3.8, 1385, 'gis', CLIO, 'probable', *GAP('County of Béarn', '1385–1406', 3.8), 0.06, 1385, 'from Gaston Fébus\'s census of hearths (1385)', '据加斯东·费布斯之户口清册（1385年）'),
          M(3.8, 1420, 'gis', CLIO, 'probable', *GAP('County of Béarn', '1407–1449', 3.8), 0.07, 1420, 'Béarn', '贝阿恩'),
          M(3.8, 1500, 'estimate', CLIO, 'probable', *EST(3.8, 'Béarn as drawn for 1385–1452; Lower Navarre is the kingdom\'s', '贝阿恩，按1385—1452年所绘；下纳瓦拉属王国'), 0.1, 1500, 'Béarn', '贝阿恩'),
          M(3.8, 1600, 'estimate', CLIO, 'probable', *EST(3.8, 'Béarn as drawn for 1385–1452', '贝阿恩，按1385—1452年所绘'), 0.15, 1600, 'Béarn', '贝阿恩')],
    LO1: [M(17.2, 1580, 'gis', CLIO, 'probable', *GAP('Duchy of Lorraine', '1556–1587', 17.2), 0.4, 1580, 'Lorraine and Bar', '洛林与巴尔'),
          M(17.4, 1620, 'gis', CLIO, 'probable', *GAP('Duchy of Lorraine', '1609–1631', 17.4), 0.45, 1620, 'before the Thirty Years\' War reached Lorraine', '三十年战争波及洛林之前')],
    LO2: [M(17.3, 1665, 'gis', CLIO, 'probable', *GAP('Duchy of Lorraine', '1659–1669', 17.3), 0.25, 1665, 'after the war and the plague of 1635, which cost nearly half the population', '战争与1635年瘟疫之后，人口损失近半')],
    LO3: [M(17.5, 1720, 'gis', CLIO, 'probable', *GAP('Duchy of Lorraine', '1713–1733', 17.5), 0.42, 1720, 'Lorraine and Bar under Leopold', '利奥波德治下之洛林与巴尔')],
    SED: [M(0.3, 1580, 'estimate', W, 'disputed', *EST(0.3, 'Sedan, Raucourt and about twenty villages; no Cliopatria layer', '色当、罗库尔与约二十个村庄；Cliopatria无图层'), 0.015, 1580, 'the town of Sedan and its villages', '色当城及其村庄'),
          M(0.3, 1630, 'estimate', W, 'disputed', *EST(0.3, 'Sedan, Raucourt and about twenty villages', '色当、罗库尔与约二十个村庄'), 0.025, 1630, 'the town grown with Protestant refugees', '因新教难民而扩大之城')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
for pid in NEWP:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[6]) <= e and s <= int(v[1]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v)

# ---- France's measures re-checked against the B7b starts (S246 §2; the area grade follows, so the phases are re-graded with their S246 grades)
CF = '(Kingdom of France)'
FRA_FIX = {
    'P00339-09': (427.4, 922, 'derived', 'disputed',
                  'Area: Cliopatria "West Franks" 922–925 (498.7) less Flanders and Toulouse (about 40) and the duchy of Burgundy (31.6, as Cliopatria draws it for 1003–1009; D5 a); Normandy is drawn apart.',
                  '面积：Cliopatria“West Franks”922—925年（498.7）减去佛兰德与图卢兹（约40）及勃艮第公国（31.6，按Cliopatria 1003—1009年所绘；D5 a）；诺曼底另绘。'),
    'P00339-10': (162, 1022, 'derived', 'probable',
                  f'Area: Cliopatria\'s "{CF}" composite of 1018–1027 (418.8), read for 1022, when Odo II took Troyes and Meaux, less Normandy (37.9), Aquitaine (105.6), Brittany (37.2), Anjou (9.8), Toulouse (21.4), Flanders (17.6) and Champagne (27.5); the royal duchy of Burgundy (1004–1032), drawn inside the demesne, and the minor counties count to the kingdom.',
                  f'面积：Cliopatria“{CF}”合成实体1018—1027年（418.8），取1022年（厄德二世得特鲁瓦与莫城之年），减去诺曼底（37.9）、阿基坦（105.6）、布列塔尼（37.2）、安茹（9.8）、图卢兹（21.4）、佛兰德（17.6）与香槟（27.5）；绘入王领之王室勃艮第公国（1004—1032年）与小伯国计入王国。'),
    'P00339-05': (373.4, 1320, 'derived', 'probable',
                  f'Area: Cliopatria\'s "{CF}" composite of 1314–1325 (461.8), read for 1320, after Champagne was united to the crown (1314; D4 a), less Guyenne (9.8), Brittany (37.4), Flanders (11.5), Provence (20.8) and the Dauphiné (9.0).',
                  f'面积：Cliopatria“{CF}”合成实体1314—1325年（461.8），取1320年（香槟1314年并入王室之后；D4 a），减去吉耶讷（9.8）、布列塔尼（37.4）、佛兰德（11.5）、普罗旺斯（20.8）与多菲内（9.0）。'),
    'P00339-06': (394.4, 1453, 'derived', 'probable',
                  f'Area: Cliopatria\'s "{CF}" composite of 1453–1458 (532.9) less Brittany (37.4), the Burgundian lands (97.3; the Burgundian State, B8) and Béarn (3.8, inside the "County of Foix" layer; D6 a).',
                  f'面积：Cliopatria“{CF}”合成实体1453—1458年（532.9）减去布列塔尼（37.4）、勃艮第诸领（97.3；勃艮第国家，B8）与贝阿恩（3.8，含于“County of Foix”图层；D6 a）。'),
    'P00339-15': (665.5, 1715, 'derived', 'probable',
                  f'Area: Cliopatria\'s "{CF}" composite of 1713–1717 (683.0, with New France 147.1 and French India 17.8) less the duchy of Lorraine (17.5, drawn inside the demesne; D7 a).',
                  f'面积：Cliopatria“{CF}”合成实体1713—1717年（683.0，含新法兰西147.1与法属印度17.8）减去洛林公国（17.5，绘入王领；D7 a）。'),
    'P00339-08': (765.8, 1755, 'derived', 'probable',
                  f'Area: Cliopatria\'s "{CF}" composite of 1752–1756 (783.3, with New France 244.4 and French India) less Stanisław\'s Lorraine (17.5), which counts to no polity (§7b: a ruler installed by the patron, X1003).',
                  f'面积：Cliopatria“{CF}”合成实体1752—1756年（783.3，含新法兰西244.4与法属印度）减去斯坦尼斯瓦夫之洛林（17.5），其不计入任何政权（§7b：扶植者所立之统治者，X1003）。')}
OLD = {r['scope_id']: dict(r) for r in d.t['ratings'] if r['scope_id'] in FRA_FIX}
OLDM = {r['scope_id']: dict(r) for r in d.t['measures'] if r['scope_id'] in FRA_FIX}
for sid, (a, ay, meth, cert, en, zh) in FRA_FIX.items():
    m = OLDM[sid]
    pen = m['note_en'][m['note_en'].index(' Population:'):]
    pzh = m['note_zh'][m['note_zh'].index('人口：'):]
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=str(ay), area_method=meth, area_source=CLIO, area_certainty=cert,
                  note_en=en + pen, note_zh=zh + pzh, source=CLIO, reason='S247: re-checked against the B7b starts')
    o = OLD[sid]
    keep = {k: o[k] for k in o if k.split('_why')[0] in ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')}
    d.set_rating(sid, source=o['source'] if o.get('source') else W, rated_on=o['rated_on'], **keep)

# ------------------------------------------------------------------ 5. personal unions (§3.2 v1.15, v1.23)
U_NC = d.add_union('Navarre and Champagne (house of Blois-Champagne)', '纳瓦拉与香槟（布卢瓦-香槟家族）', [(NAV, 1234, 1284), (CHA, 1234, 1284)], source=W,
                   note_en='Theobald IV of Champagne inherited Navarre from his uncle Sancho VII (1234); Theobald V, Henry III and Joan held both until Joan\'s marriage to the future Philip IV (1284), when the kingdom and the county joined France\'s union (U0002).',
                   note_zh='香槟的蒂博四世自其舅桑乔七世继承纳瓦拉（1234年）；蒂博五世、亨利三世与让娜兼领二地，至让娜嫁未来之腓力四世（1284年），王国与伯国并入与法国之共主（U0002）。')
d.add_union_member('U0002', CHA, 1284, 1314, note_en='Joan\'s county of Champagne, held with France by Philip IV and then by Louis X, until Louis became king (1314; D4 a)',
                   note_zh='让娜之香槟伯国，先后由腓力四世与路易十世与法国共主，至路易即位（1314年；D4 a）', source=W + ';' + B_CHA)
U_NB = d.add_union('Navarre and Béarn (houses of Foix, Albret and Bourbon)', '纳瓦拉与贝阿恩（富瓦、阿尔布雷与波旁家族）', [(NAV, 1479, 1620), (BEA, 1479, 1620)], source=W + ';' + HER_NAV,
                   note_en='Francis Phoebus, lord of Béarn, inherited Navarre (1479); after the Spanish conquest of Upper Navarre (1512) the Albret kings ruled Lower Navarre with Béarn, and Henry III became Henry IV of France (1589); Louis XIII incorporated both (1620).',
                   note_zh='贝阿恩领主弗朗索瓦·菲比斯继承纳瓦拉（1479年）；西班牙征服上纳瓦拉（1512年）后，阿尔布雷诸王合治下纳瓦拉与贝阿恩，亨利三世即位为法王亨利四世（1589年）；路易十三将二者并入（1620年）。')
d.add_union_member('U0003', BEA, 1589, 1620, note_en='Henry IV and Louis XIII held Béarn apart from the French domain until the Edict of Union (1620)',
                   note_zh='亨利四世与路易十三使贝阿恩独立于法国王领之外，至合并敕令（1620年）', source=W + ';' + HER_NAV)
U_TT = d.add_union('Toulouse and Tripoli (Raymond IV and Bertrand)', '图卢兹与的黎波里（雷蒙四世与贝特朗）',
                   [(TOU, 1102, 1105), (TRIP, 1102, 1105), (TOU, 1109, 1112), (TRIP, 1109, 1112)], source=W,
                   note_en='Raymond IV of Toulouse began the county of Tripoli (siege from 1102, Mont Pèlerin); his son Bertrand took Tripoli (1109) and held it with Toulouse until his death (1112). Alfonso Jordan, count of Tripoli 1105–1109, was not yet count of Toulouse.',
                   note_zh='图卢兹的雷蒙四世开创的黎波里伯国（1102年起围城，朝圣者山）；其子贝特朗取的黎波里（1109年），与图卢兹兼领至其卒（1112年）。1105—1109年为的黎波里伯爵之阿方斯·茹尔丹其时尚非图卢兹伯爵。')
U_FL = d.add_union('Flanders and the Latin Empire (Baldwin IX)', '佛兰德与拉丁帝国（鲍德温九世）', [(FLA, 1204, 1205), ('P00559', 1204, 1205)], source=W,
                   note_en='Baldwin IX of Flanders was elected Latin emperor of Constantinople (May 1204) and captured at Adrianople (April 1205).',
                   note_zh='佛兰德的鲍德温九世被选为君士坦丁堡拉丁皇帝（1204年5月），于阿德里安堡被俘（1205年4月）。')
U_CJ = d.add_union('Champagne and Jerusalem (Henry II)', '香槟与耶路撒冷（亨利二世）', [(CHA, 1192, 1197), ('P00501', 1192, 1197)], source=W,
                   note_en='Henry II of Champagne married Queen Isabella I and ruled the kingdom of Jerusalem from Acre (1192–1197), never crowned; his mother Marie governed Champagne.',
                   note_zh='香槟的亨利二世娶伊莎贝拉一世女王，自阿卡统治耶路撒冷王国（1192—1197年），未加冕；其母玛丽治理香槟。')

# ------------------------------------------------------------------ 6. relations
for pid, y, en, zh in [(TOU, 1249, 'Passed to Alphonse of Poitiers, the king\'s brother (1249), and annexed at his death (1271)', '归国王之弟普瓦捷的阿方斯（1249年），其卒后并入（1271年）'),
                       (BUE, 1004, 'Taken by Robert II after the war with Otto-William', '与奥托-威廉之战后为罗贝尔二世所取'),
                       (CHA, 1314, 'United to the crown at Louis X\'s accession', '路易十世即位时并入王室'),
                       (BUC, 1361, 'Reverted to John II at Philip of Rouvres\' death', '鲁夫尔的腓力卒后归约翰二世'),
                       (BEA, 1620, 'Edict of Union', '合并敕令'),
                       (SED, 1642, 'Ceded by Frédéric-Maurice de La Tour d\'Auvergne', '弗雷德里克-莫里斯·德·拉图尔·多韦涅割让')]:
    d.add_relation(pid, FRA, 'merged_into', start=y, certainty='certain', source=W, note_en=en, note_zh=zh)
d.add_relation(LO2, LO1, 'restoration_of', start='', certainty='certain', source=W + ';' + ENC_LOR,
               note_en='The same duke and house restored after 27 years of French rule (§3.3: over the 25-year limit)', note_zh='法国统治27年后同一公爵与家族复位（§3.3：超过25年之限）')
d.add_relation(LO3, LO2, 'restoration_of', start='', certainty='certain', source=W + ';' + ENC_LOR,
               note_en='The house restored by the Peace of Ryswick after 27 years of French occupation (§3.3)', note_zh='法国占领27年后依里斯维克和约复位之家族（§3.3）')
d.add_relation(BUC, BUE, 'claims_succession_of', start='', certainty='probable', source=W + ';' + B_BUR,
               note_en='The Capetian duchy granted by Henry I (1032) in the lands of the earlier duchy, after 28 years of royal rule', note_zh='亨利一世于较早公国之地授予之卡佩系公国（1032年），其间王室统治28年')

# ------------------------------------------------------------------ 7. events (§4a): starts, ends and gaps; existing events linked, not duplicated
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'certain')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
PH_ = 'phase'
d.link_event('E00003', FLA, 'party', '', source=W)               # Hundred Years' War (1337–1453)
d.link_event('E00003', BEA, 'party', '', source=W)
d.link_event('E04503', FLA, 'party', '', source=W)               # Battle of Bouvines (1214)
d.link_event('E04503', BUC, 'party', '', source=W)
d.link_event('E04047', LO1, 'party', '', source=W)               # Thirty Years' War (1618–1648)
d.link_event('E04047', SED, 'party', '', source=W)
d.link_event('E04511', LO1, 'party', '', source=W)               # French Wars of Religion (1562–1598)
d.link_event('E04511', BEA, 'party', '', source=W)
d.link_event('E04511', SED, 'party', '', source=W)
d.link_event('E04249', LO3, 'affected', '', source=W)            # War of the Spanish Succession (1701–1714)
EVS = [
    ('Surrender of Toulouse to Charles the Bald', '图卢兹向秃头查理投降', 'evt.siege', 849, 849, [(TOU, 'party', 'start'), (FRA, 'party', '')],
     'Toulouse, held for Pepin II of Aquitaine, opened its gates to Charles the Bald, who gave the county to Fredelo of Rouergue.', '为阿基坦的丕平二世据守之图卢兹向秃头查理开城，查理以伯国授鲁埃格的弗雷德洛。', {'source': W + ';' + TAC_TOU}),
    ('Marriage of Baldwin Iron Arm and Judith', '铁臂鲍德温与朱迪丝之婚姻', 'evt.succession', 862, 862, [(FLA, 'party', 'start'), (FRA, 'party', '')],
     'Judith, daughter of Charles the Bald and widow of two kings of Wessex, eloped with Count Baldwin; the pope reconciled them with the king, who appointed Baldwin to Flanders.',
     '秃头查理之女、两位威塞克斯国王之遗孀朱迪丝与鲍德温伯爵私奔；教皇使之与国王和解，国王任鲍德温领佛兰德。', {'source': W + ';' + B_FLA}),
    ('Richard the Justiciar becomes count of Autun', '司法者理查任欧坦伯爵', 'evt.succession', 880, 880, [(BUE, 'party', 'start')],
     'Richard, brother of Boso of Provence, received the county of Autun and began to gather the counties of western Burgundy into a duchy.', '普罗旺斯的博松之弟理查得欧坦伯国，开始将勃艮第西部诸伯国聚为公国。', {'start_precision': 'circa'}),
    ('War of the Burgundian succession', '勃艮第继承战争', 'evt.war', 1002, 1005, [(BUE, 'affected', 'end'), (FRA, 'party', '')],
     'On Duke Henry\'s death (1002) Robert II claimed the duchy against Henry\'s adopted heir Otto-William and conquered it by 1005; Dijon held out until 1016.',
     '亨利公爵卒（1002年）后，罗贝尔二世与亨利之养子继承人奥托-威廉争夺公国，至1005年征服之；第戎坚守至1016年。'),
    ('Odo II inherits Troyes and Meaux', '厄德二世继承特鲁瓦与莫城', 'evt.succession', 1022, 1022, [(CHA, 'party', 'start')],
     'On the death of Stephen I, the last Herbertian count, his cousin Odo II of Blois took the counties of Troyes and Meaux despite King Robert II.', '赫伯特系末代伯爵艾蒂安一世卒，其表亲布卢瓦的厄德二世不顾国王罗贝尔二世而取特鲁瓦与莫城二伯国。', {'source': W + ';' + B_CHA, 'start_precision': 'circa'}),
    ('Grant of the duchy of Burgundy to Robert', '以勃艮第公国授罗贝尔', 'evt.succession', 1032, 1032, [(BUC, 'party', 'start'), (FRA, 'party', '')],
     'Henry I, who had fought his brother Robert for the throne, granted him the duchy of Burgundy in freehold, to pass to his heirs.', '曾与其弟罗贝尔争位之亨利一世以勃艮第公国永久授之，传其后嗣。', {'source': W + ';' + B_BUR}),
    ('Albigensian Crusade', '阿尔比十字军', 'evt.war', 1209, 1229, [(TOU, 'party', ''), (FRA, 'party', '')],
     'Called by Innocent III against the Cathars after the murder of the legate Peter of Castelnau (1208): Béziers sacked (1209), Muret (1213), Simon de Montfort count of Toulouse (1215), Louis VIII\'s crusade (1226), ended by the Treaty of Paris (1229).',
     '使节卡斯泰尔诺的彼得遇害（1208年）后，英诺森三世号召讨伐清洁派：洗劫贝济耶（1209年），米雷之役（1213年），西蒙·德·蒙福尔为图卢兹伯爵（1215年），路易八世之十字军（1226年），以巴黎条约告终（1229年）。'),
    ('Crusaders enter Toulouse', '十字军入图卢兹', 'evt.invasion', 1215, 1215, [(TOU, 'affected', 'end')],
     'After Muret the crusaders under Simon de Montfort and Prince Louis entered Toulouse (May 1215); the Fourth Lateran Council gave Simon Raymond VI\'s lands (November 1215).',
     '米雷之役后，十字军在西蒙·德·蒙福尔与路易王子率领下入图卢兹（1215年5月）；第四次拉特兰会议将雷蒙六世之领地授予西蒙（1215年11月）。'),
    ('Siege of Beaucaire', '博凯尔之围', 'evt.siege', 1216, 1216, [(TOU, 'party', 'start')],
     'Raymond VII, landing at Marseille, besieged the crusader garrison of Beaucaire from May and took the castle on 24 August 1216, the first recovery of the house of Toulouse.',
     '雷蒙七世于马赛登陆，自5月起围攻博凯尔之十字军守军，1216年8月24日取城堡，为图卢兹家族之首次收复。', {'start_month': '8', 'start_day': '24'}),
    ('Treaty of Paris (1229)', '巴黎条约（1229年）', 'evt.treaty', 1229, 1229, [(TOU, 'party', ''), (FRA, 'party', '')],
     'Raymond VII ceded the eastern half of his lands to the crown and the Venaissin to the pope, razed the walls of Toulouse and betrothed his heiress Joan to Alphonse of Poitiers (12 April 1229).',
     '雷蒙七世将其领地东半割予王室、维奈桑割予教皇，拆毁图卢兹城墙，并将其女继承人让娜许配普瓦捷的阿方斯（1229年4月12日）。', {'start_month': '4', 'start_day': '12'}),
    ('Theobald of Champagne inherits Navarre', '香槟的蒂博继承纳瓦拉', 'evt.succession', 1234, 1234, [(CHA, 'party', ''), (NAV, 'party', '')],
     'Theobald IV of Champagne succeeded his maternal uncle Sancho VII as king of Navarre (Theobald I).', '香槟的蒂博四世继其舅桑乔七世为纳瓦拉国王（蒂博一世）。'),
    ('French annexation of Flanders', '法国兼并佛兰德', 'evt.annexation', 1300, 1300, [(FLA, 'affected', 'end'), (FRA, 'party', '')],
     'At the end of the truce (January 1300) Charles of Valois overran Flanders; Guy of Dampierre and his sons surrendered (May 1300) and Philip IV ruled the county through Jacques de Châtillon.',
     '休战期满（1300年1月），瓦卢瓦的查理席卷佛兰德；当皮埃尔的居伊及其诸子投降（1300年5月），腓力四世经雅克·德·沙蒂永统治伯国。', {'source': W + ';' + B_GUY + ';' + LAR_PH4}),
    ('Battle of the Golden Spurs', '金马刺之役', 'evt.battle', 1302, 1302, [(FLA, 'party', 'start'), (FRA, 'party', '')],
     'The militias of the Flemish towns under William of Jülich and Guy of Namur destroyed the French knights at Courtrai (11 July 1302), after the Bruges Matins (18 May).',
     '佛兰德诸城民兵在于利希的纪尧姆与那慕尔的居伊率领下于科特赖克歼灭法国骑士（1302年7月11日），此前有布鲁日晨祷（5月18日）。', {'source': W + ';' + B_GUY, 'start_month': '7', 'start_day': '11'}),
    ('Battle of Cassel (1328)', '卡塞勒之役（1328年）', 'evt.battle', 1328, 1328, [(FLA, 'party', ''), (FRA, 'party', '')],
     'Philip VI crushed the rebels of maritime Flanders under Nicolaas Zannekin (23 August 1328) and restored Count Louis of Nevers.', '腓力六世击溃尼古拉斯·赞内金率领之滨海佛兰德叛军（1328年8月23日），恢复讷韦尔的路易伯爵之位。', {'start_month': '8', 'start_day': '23'}),
    ('Declaration of Orthez', '奥尔泰兹宣言', 'evt.independence', 1347, 1347, [(BEA, 'party', 'start'), (FRA, 'party', '')],
     'Gaston III Fébus told Philip VI\'s envoy at Orthez that he did homage for Foix but held Béarn "from God and from no man in the world" (25 September 1347).',
     '加斯东三世·费布斯于奥尔泰兹告知腓力六世之使者：其为富瓦效忠，而贝阿恩“受之于上帝，不受之于世上任何人”（1347年9月25日）。', {'start_month': '9', 'start_day': '25'}),
    ('Battle of Launac', '洛纳克之役', 'evt.battle', 1362, 1362, [(BEA, 'party', '')],
     'Gaston Fébus defeated and captured John I of Armagnac and his allies (5 December 1362), whose ransoms enriched him.', '加斯东·费布斯击败并俘获阿马尼亚克的让一世及其盟友（1362年12月5日），以其赎金致富。', {'start_month': '12', 'start_day': '5'}),
    ('Death of Philip of Rouvres', '鲁夫尔的腓力之死', 'evt.succession', 1361, 1361, [(BUC, 'affected', 'end'), (FRA, 'party', '')],
     'The last Capetian duke died of plague at fifteen (21 November 1361); John II took the duchy by proximity of blood and gave it to his son Philip the Bold (1363).', '末代卡佩系公爵十五岁死于瘟疫（1361年11月21日）；约翰二世依血缘取公国，并授其子大胆腓力（1363年）。',
     {'source': W + ';' + B_PHR, 'start_month': '11', 'start_day': '21'}),
    ('Death of Louis of Male', '马勒的路易之死', 'evt.succession', 1384, 1384, [(FLA, 'affected', 'end')],
     'Louis II died (30 January 1384), leaving Flanders, Artois, Nevers and the Free County to his daughter Margaret and her husband Philip the Bold, duke of Burgundy.', '路易二世卒（1384年1月30日），将佛兰德、阿图瓦、讷韦尔与自由伯国遗其女玛格丽特及其夫勃艮第公爵大胆腓力。',
     {'source': W + ';' + B_FLA, 'start_month': '1', 'start_day': '30'}),
    ('Treaty of Nuremberg (1542)', '纽伦堡条约（1542年）', 'evt.treaty', 1542, 1542, [(LO1, 'party', 'start'), (HRE, 'party', '')],
     'Charles V and Duke Antoine agreed that Lorraine was a free and non-incorporable duchy outside the jurisdiction of the Empire, the duke paying part of the imperial taxes (26 August 1542).',
     '查理五世与安托万公爵议定洛林为帝国管辖以外之自由且不可并合之公国，公爵缴纳部分帝国赋税（1542年8月26日）。', {'source': W + ';' + ENC_LOR, 'start_month': '8', 'start_day': '26'}),
    ('Sedan declares its independence', '色当宣布独立', 'evt.independence', 1560, 1560, [(SED, 'party', 'start')],
     'Henri-Robert de La Marck and his wife Françoise de Bourbon, converts to the Reformed faith, declared Sedan independent of France.', '皈依归正宗之亨利-罗贝尔·德·拉马克及其妻波旁的弗朗索瓦丝宣布色当独立于法国。'),
    ('Edict of Union of Béarn and Navarre', '贝阿恩与纳瓦拉合并敕令', 'evt.unification', 1620, 1620, [(BEA, 'affected', 'end'), (NAV, 'affected', ''), (FRA, 'party', '')],
     'Louis XIII marched into Béarn, restored Catholic worship and by the edict registered at Pau (20 October 1620) united Béarn and Navarre to the crown, with a single Parlement at Pau.',
     '路易十三进军贝阿恩，恢复天主教礼拜，并以于波城登记之敕令（1620年10月20日）将贝阿恩与纳瓦拉并入王室，于波城设统一之高等法院。', {'source': W + ';' + HER_NAV, 'start_month': '10', 'start_day': '20'}),
    ('French occupation of Lorraine (1633)', '法国占领洛林（1633年）', 'evt.invasion', 1633, 1634, [(LO1, 'affected', 'end'), (FRA, 'party', '')],
     'Louis XIII took Nancy (September 1633); Charles IV abdicated (January 1634) and his brother Nicholas Francis fled, and France governed the duchy until 1661.', '路易十三取南锡（1633年9月）；查理四世退位（1634年1月），其弟尼古拉·弗朗索瓦出逃，法国治理公国至1661年。', {'source': W + ';' + ENC_LOR}),
    ('Battle of La Marfée', '拉马尔费之役', 'evt.battle', 1641, 1641, [(SED, 'party', ''), (FRA, 'party', '')],
     'The Count of Soissons, Frédéric-Maurice de La Tour d\'Auvergne and the imperial general Lamboy defeated the royal army near Sedan (6 July 1641); Soissons was killed.', '苏瓦松伯爵、弗雷德里克-莫里斯·德·拉图尔·多韦涅与帝国将领兰博伊于色当附近击败王军（1641年7月6日）；苏瓦松战死。', {'start_month': '7', 'start_day': '6'}),
    ('Cession of Sedan', '色当之割让', 'evt.annexation', 1642, 1642, [(SED, 'affected', 'end'), (FRA, 'party', '')],
     'Arrested for the Cinq-Mars conspiracy, Frédéric-Maurice ceded the sovereignty of Sedan to Louis XIII for his life; Abraham Fabert became governor.', '因五月侯阴谋被捕之弗雷德里克-莫里斯为保性命将色当主权让予路易十三；亚伯拉罕·法贝尔任总督。', {'source': W + ';' + SEN_SED}),
    ('Treaty of Vincennes (1661)', '万塞讷条约（1661年）', 'evt.treaty', 1661, 1661, [(LO2, 'party', 'start'), (FRA, 'party', '')],
     'Louis XIV restored Lorraine to Charles IV on condition that the fortifications of Nancy be razed and a French military road cross the duchy (28 February 1661).', '路易十四以拆毁南锡城防、法军道路穿越公国为条件将洛林归还查理四世（1661年2月28日）。', {'start_month': '2', 'start_day': '28'}),
    ('French occupation of Lorraine (1670)', '法国占领洛林（1670年）', 'evt.invasion', 1670, 1670, [(LO2, 'affected', 'end'), (FRA, 'party', '')],
     'Louis XIV\'s troops under Créqui occupied Lorraine (August 1670) to forestall Charles IV\'s alliance with the Emperor and the Dutch Republic.', '路易十四之军在克雷基率领下占领洛林（1670年8月），以阻查理四世与皇帝及荷兰共和国结盟。', {'source': W + ';' + EBS_LOR}),
    ('Peace of Ryswick', '里斯维克和约', 'evt.treaty', 1697, 1697, [(LO3, 'party', 'start'), (FRA, 'party', ''), (HRE, 'party', '')],
     'The treaties ending the Nine Years\' War (September–October 1697) returned Lorraine and Bar to Leopold, Louis XIV keeping Strasbourg and Saarlouis.', '结束九年战争之诸条约（1697年9—10月）将洛林与巴尔归还利奥波德，路易十四保留斯特拉斯堡与萨尔路易。', {'source': W + ';' + ENC_LOR}),
    ('Exchange of Lorraine for Tuscany', '洛林与托斯卡纳之交换', 'evt.treaty', 1737, 1737, [(LO3, 'affected', 'end'), (FRA, 'party', '')],
     'Under the preliminaries of Vienna (1735), Francis III ceded Lorraine to Stanisław Leszczyński for life, with reversion to France, and received Tuscany (9 July 1737).', '依维也纳初步和约（1735年），弗朗索瓦三世将洛林让予斯坦尼斯瓦夫·莱什琴斯基终身领有、其后归法国，而得托斯卡纳（1737年7月9日）。',
     {'source': W + ';' + EBS_LOR, 'start_month': '7', 'start_day': '9'})]
EV_IDS = []
for x in EVS:
    en, zh, typ, s, e, links, nen, nzh, *kw = x
    kw = dict(kw[0]) if kw else {}
    src = kw.pop('source', W)
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw))

# ------------------------------------------------------------------ 8. flags (§7c, strict): none for the B7b polities (notes in s247_flag_check.py)

# ------------------------------------------------------------------ 9. Cliopatria crosswalk (v0.21, cloned 2026-11-20)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(TOU, 'County of Toulouse', 'same', 'Q1334322', 'Snapshots 990–1249 (1.1 to 52.9 thousand km²; none 1216–1219 or 1227–1235, when Montfort\'s and the crown\'s lands are drawn with France)',
   '快照990—1249年（1.1至52.9千平方公里；1216—1219年与1227—1235年无图层，其时蒙福尔与王室之地与法国合绘）')
CW(FLA, 'County of Flanders', 'same', 'Q157070', 'Snapshots 990–1384 (9.2 to 36.8 thousand km²; 1169–1187 with Vermandois; none 1300–1302)',
   '快照990—1384年（9.2至36.8千平方公里；1169—1187年连同韦尔芒杜瓦；1300—1302年无图层）')
CW(BUE, 'Duchy of Burgundy', 'part', 'Q4712', 'Snapshots 1003–1017 (31.6, 18.2 thousand km²): the duchy at Henry\'s death and in the war of succession; the rows from 1385 are the Burgundian State (B8)',
   '快照1003—1017年（31.6、18.2千平方公里）：亨利卒时及继承战争中之公国；1385年起各行为勃艮第国家（B8）')
CW(CHA, 'County of Champagne', 'same', 'Q546266', 'Snapshots 990–1284 (25.1 to 27.5 thousand km²; 990–1021 the Herbertian counties, X0963; none 1028–1039 and 1066–1093, when the Blois lands are drawn as one)',
   '快照990—1284年（25.1至27.5千平方公里；990—1021年为赫伯特系伯国，X0963；1028—1039年与1066—1093年无图层，其时布卢瓦诸领合绘）')
CW(BEA, 'County of Béarn', 'same', 'Q213763', 'Snapshots 1385–1452 (3.8 thousand km²); after 1452 Béarn is drawn inside the "County of Foix" layer',
   '快照1385—1452年（3.8千平方公里）；1452年后贝阿恩绘入“County of Foix”图层')
CW(LO1, 'Duchy of Lorraine', 'part', 'Q155019', 'Snapshots 1542–1635 (17.2–17.4 thousand km²); the rows before 1542 are the imperial duchy (X0965)', '快照1542—1635年（17.2—17.4千平方公里）；1542年前各行为帝国公国（X0965）')
CW(LO2, 'Duchy of Lorraine', 'part', 'Q155019', 'Snapshots 1659–1672 (17.3 thousand km²; date_check: the layer runs on through the French occupations)', '快照1659—1672年（17.3千平方公里；date_check：图层延续至法国占领期）')
CW(LO3, 'Duchy of Lorraine', 'part', 'Q155019', 'Snapshots 1700–1733 (17.5 thousand km²); the rows 1748–1768 are Stanisław\'s duchy (X1003)', '快照1700—1733年（17.5千平方公里）；1748—1768年各行为斯坦尼斯瓦夫之公国（X1003）')

# ------------------------------------------------------------------ 10. records (exclusions.csv)
XR = []
def X(**kw):
    XR.append(d.add_exclusion(region_id=WE, source=kw.pop('source', W), **kw))
X(name_en='Duchy of Lorraine under Stanisław Leszczyński (1737–1766)', name_zh='斯坦尼斯瓦夫·莱什琴斯基治下之洛林公国（1737—1766年）', start=1737, end=1766,
  start_precision='exact', end_precision='exact', outcome='i2_t3', related_polity_id=LO3, source=W + ';' + EBS_LOR,
  reason_en=('Recorded (S239 C086; D7 a): by the preliminaries of Vienna (1735) France and Austria gave Lorraine for life to the deposed king of Poland, '
             'an outsider installed by the patron (T3, I5 V1), with reversion to France; by the secret declaration of Meudon (1736) he left the government '
             'and revenue to a French chancellor, Antoine-Martin de La Galaizière (T2). The territory counts to no polity (§7b). Lorraine was annexed at his death (1766). `i2_t3`.'),
  reason_zh=('记录（S239 C086；D7 a）：依维也纳初步和约（1735年），法、奥将洛林终身授予被废之波兰国王，系扶植者所立之外人（T3，I5 V1），其后归法国；依默东秘密声明（1736年），其将政务与'
             '岁入交予法国大臣安托万-马丁·德·拉加莱济埃尔（T2）。其领土不计入任何政权（§7b）。其卒后洛林被兼并（1766年）。`i2_t3`。'))
assert XR == ['X1003'], XR

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
# Anchors compared: the Republic of Venice (rubric §5 no. 21), Kamakura (no. 5); for consistency the B7a fiefs (S246: Normandy, Aquitaine,
# Brittany, Anjou) and France's phases.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of medieval Western Europe.', '中世纪西欧通行之技术。')
TE = g('C', 'The usual technology of early modern Western Europe.', '近代早期西欧通行之技术。')
SC = g('C', 'Ordinary for its time: manorial farming, recurrent dearth and war.', '同时代一般水平：庄园农业，时有饥荒与战争。')
EM = g('C', 'Manorial agriculture with local markets and little coin.', '庄园农业，地方市场，少有货币。')
GF = g('C', 'Princely rule through counts and castellans with their own courts.', '经由自有法庭之伯爵与城堡主实行诸侯统治。')
LE = g('C', 'Limited evidence; monastic foundations.', '证据有限；修道院之创建。')
RT = {}
RT[TOU] = [
    CC(EM, g('C', 'Held Toulouse against Pepin II\'s partisans, Humfrid and the Norse.', '抵御丕平二世党羽、洪弗里德与北欧人而守图卢兹。'), LE, TC, GF, SC),
    CC(EM, g('C', 'Defeated the Hungarians (924); otherwise local wars.', '击败匈牙利人（924年）；余为地方战争。'), g('C', 'Limited evidence; Romanesque Saint-Sernin begun later.', '证据有限；罗马式圣塞尔南教堂稍后始建。'), TC, GF, SC),
    CC(g('B', 'Toulouse and Saint-Gilles grew on the pilgrim and Mediterranean routes.', '图卢兹与圣吉勒因朝圣与地中海商路而兴。'),
       g('B', 'Raymond IV led the largest southern army of the First Crusade.', '雷蒙四世率第一次十字军最大之南路大军。'),
       g('B', 'Saint-Sernin of Toulouse, a great Romanesque pilgrimage church.', '图卢兹圣塞尔南，宏伟之罗马式朝圣教堂。'), TC, GF, SC),
    CC(g('B', 'Toulouse a major town; the consulate (1152) and Mediterranean trade.', '图卢兹为大城；执政官制（1152年）与地中海贸易。'),
       g('C', 'Wars with Aquitaine, Barcelona and Henry II; held Toulouse in 1159.', '与阿基坦、巴塞罗那及亨利二世交战；1159年守住图卢兹。'),
       g('A', 'The courts of Raymond V, centre of troubadour poetry.', '雷蒙五世之宫廷，游吟诗歌之中心。'), TC,
       g('C', 'Loose rule over powerful viscounts (Trencavel) and towns.', '对强大子爵（特伦卡韦尔）与城市之松散统治。'), SC),
    CC(g('B', 'Prosperous Languedoc towns and the cloth trade.', '繁荣之朗格多克诸城与布匹贸易。'),
       g('D', 'Defeated at Muret (1213) and overrun by the crusade.', '败于米雷（1213年），为十字军所蹂躏。'),
       g('B', 'Troubadours and the Cathar church.', '游吟诗人与清洁派教会。'), TC,
       g('D', 'The count could not hold his vassals or defend the county.', '伯爵不能约束其封臣，亦不能保卫伯国。'),
       g('D', 'Massacre of Béziers (1209) and the burning of Cathars.', '贝济耶屠杀（1209年）与焚烧清洁派。')),
    CC(g('C', 'Recovery hindered by war and the confiscations of 1229.', '战争与1229年之没收阻碍复苏。'),
       g('C', 'Retook Toulouse (1217); lost to Louis VIII and in 1242.', '收复图卢兹（1217年）；败于路易八世及1242年。'),
       g('B', 'University of Toulouse founded (1229); bastides built.', '图卢兹大学创立（1229年）；建新城。'), TC,
       g('C', 'Raymond VII rebuilt comital rule under royal terms.', '雷蒙七世于王室条件下重建伯爵统治。'),
       g('D', 'The Inquisition (1233) and the war\'s devastation.', '宗教裁判所（1233年）与战争之破坏。'))]
RT[FLA] = [
    CC(EM, g('B', 'Built the Flemish castles against the Norse and took the Boulonnais and Artois.', '筑佛兰德诸堡抵御北欧人，取布洛涅与阿图瓦。'), LE, TC, GF, SC),
    CC(g('B', 'Cloth towns began to grow: Ghent, Bruges, Ypres.', '织布城市开始兴起：根特、布鲁日、伊珀尔。'),
       g('B', 'Baldwin IV and V fought the Emperor and won Imperial Flanders.', '鲍德温四世与五世与皇帝交战，得帝国佛兰德。'), LE, TC,
       g('B', 'Strong comital authority; Baldwin V guardian of the king of France.', '伯爵权威强固；鲍德温五世为法王之监护人。'), SC),
    CC(g('B', 'Bruges and Ghent cloth exported across Europe.', '布鲁日与根特之布匹远销欧洲。'),
       g('B', 'Robert II a leader of the First Crusade.', '罗贝尔二世为第一次十字军首领之一。'),
       g('B', 'Galbert of Bruges\' chronicle of the murder of Charles the Good.', '布鲁日的加尔贝尔记好人查理遇刺之编年史。'), TC,
       g('C', 'The murder of 1127 and the towns\' revolt against William Clito.', '1127年之刺杀与诸城反克利托威廉之起事。'), SC),
    CC(g('A', 'Flanders the leading cloth producer of the north; new ports Gravelines and Nieuwpoort.', '佛兰德为北方首要之织布中心；新港格拉沃利讷与纽波特。'),
       g('B', 'Thierry\'s four crusades; Philip held Vermandois.', '蒂埃里四度东征；腓力领韦尔芒杜瓦。'),
       g('B', 'Chrétien de Troyes\' Perceval written for Philip of Alsace.', '克雷蒂安·德·特鲁瓦为阿尔萨斯的腓力撰《珀西瓦尔》。'),
       g('B', 'Dykes and drainage of the coastal plain.', '沿海平原之堤坝与排水。'),
       g('B', 'Comital bailiffs and the charters of the towns.', '伯爵巴伊与诸城特许状。'), SC),
    CC(g('A', 'Flemish cloth and the Bruges market at the centre of northern trade.', '佛兰德布匹与布鲁日市场居北方贸易之中心。'),
       g('C', 'Defeated at Bouvines (1214).', '败于布汶（1214年）。'),
       g('B', 'Beguinages founded under Joan; the Fourth Crusade\'s Latin emperor.', '让娜治下创建贝居安会院；第四次十字军之拉丁皇帝。'), TC,
       g('C', 'Long minority and the count\'s captivity (1214–1227).', '长期幼主与伯爵被囚（1214—1227年）。'), SC),
    CC(g('A', 'Bruges the chief market of northern Europe; Italian merchants and the Hanse.', '布鲁日为北欧首要市场；意大利商人与汉萨。'),
       g('C', 'Succession war with the Avesnes; overrun by Philip IV.', '与阿韦讷家族之继承战争；为腓力四世所征服。'),
       g('B', 'Jacob van Maerlant\'s Middle Dutch works.', '雅各布·范·梅兰特之中古荷兰语著作。'),
       g('B', 'Cloth-finishing crafts and the Bruges harbour at Damme.', '布匹整理工艺与布鲁日之达默港。'),
       g('C', 'Conflict between the count and the town patriciates.', '伯爵与城市贵族之冲突。'), SC),
    CC(g('A', 'Bruges the hub of northern trade; Venetian and Genoese galleys from 1314.', '布鲁日为北方贸易枢纽；1314年起有威尼斯与热那亚商船。'),
       g('B', 'Town militias beat the French knights at Courtrai (1302).', '城市民兵于科特赖克击败法国骑士（1302年）。'),
       g('B', 'Flemish Gothic belfries and cloth halls.', '佛兰德哥特式钟楼与布匹会馆。'), TC,
       g('C', 'Peasant revolt of maritime Flanders crushed at Cassel (1328).', '滨海佛兰德农民起义于卡塞勒被镇压（1328年）。'),
       g('C', 'Indemnities of Athis and the 1315–1317 famine.', '阿蒂斯条约之赔款与1315—1317年饥荒。')),
    CC(g('B', 'Cloth industry declining before English competition; Bruges still great.', '织布业因英格兰竞争而衰退；布鲁日仍为大埠。'),
       g('C', 'Defeated by Ghent (1382), restored by France at Roosebeke.', '为根特所败（1382年），法国于罗斯贝克复其位。'),
       g('B', 'Jan van Ruusbroec and the Brabant–Flemish mystics.', '扬·范·鲁斯布鲁克与布拉班特—佛兰德神秘主义者。'), TC,
       g('C', 'The Ghent war (1379–1385) and recurrent town revolts.', '根特战争（1379—1385年）与屡发之城市起事。'),
       g('C', 'Black Death and civil war.', '黑死病与内战。'))]
RT[BUE] = [
    CC(EM, g('B', 'Richard defeated the Norse at Chartres (911) and protected the duchy.', '理查于沙特尔败北欧人（911年），保卫公国。'),
       g('B', 'Cluny founded (910) in the duchy.', '克吕尼修道院于公国境内创立（910年）。'), TC,
       g('B', 'Richard gave the counties law and order (McKitterick).', '理查使诸伯国有法有序（麦基特里克）。'), SC),
    CC(EM, g('C', 'Wars with Hugh the Great and the Hungarians.', '与大于格及匈牙利人交战。'), g('B', 'Cluny under Odo and Majolus began its reform network.', '奥多与马约卢斯治下之克吕尼开始其改革网络。'), TC, GF, SC),
    CC(EM, g('C', 'Lost the duchy in the war of 1002–1005.', '于1002—1005年之战中失公国。'), g('B', 'William of Volpiano\'s reform of Saint-Bénigne of Dijon.', '沃尔皮亚诺的威廉改革第戎圣贝尼涅修道院。'), TC, GF, SC)]
RT[CHA] = [
    CC(EM, g('B', 'Odo II fought for the crowns of Italy and Burgundy.', '厄德二世争夺意大利与勃艮第王位。'), LE, TC, GF, SC),
    CC(g('B', 'Theobald II founded the Champagne fairs.', '蒂博二世开创香槟集市。'), g('C', 'Wars with Louis VI and Louis VII (Vitry, 1143).', '与路易六世及路易七世交战（维特里，1143年）。'),
       g('A', 'Clairvaux (1115) and Bernard; the Templars founded by Hugh of Payns.', '明谷（1115年）与伯纳德；帕扬的于格创立圣殿骑士团。'), TC, GF, SC),
    CC(g('A', 'The fairs of Troyes, Provins, Lagny and Bar the clearing-house of Europe.', '特鲁瓦、普罗万、拉尼与巴尔之集市为欧洲之结算中心。'),
       g('C', 'Crusading counts; no major wars at home.', '东征之伯爵；境内无大战。'),
       g('A', 'Chrétien de Troyes and Marie of France\'s court.', '克雷蒂安·德·特鲁瓦与法兰西的玛丽之宫廷。'), TC,
       g('A', 'Chancery, accounts and castellanies made a territorial state.', '文书院、账簿与城堡区使之成为领土国家。'), SC),
    CC(g('A', 'The fairs at their height; Provins one of the largest towns of France.', '集市臻于鼎盛；普罗万为法国最大城镇之一。'),
       g('C', 'War of the Succession (1216–1222); the Barons\' Crusade.', '继承战争（1216—1222年）；男爵十字军。'),
       g('B', 'Theobald IV\'s trouvère songs; Villehardouin and Joinville.', '蒂博四世之行吟歌谣；维尔阿杜安与茹安维尔。'), TC,
       g('B', 'Bailiffs and an efficient comital bureaucracy.', '巴伊与高效之伯爵官僚。'), SC),
    CC(g('B', 'The fairs began to decline at the end of the century.', '集市于世纪末开始衰落。'), g('C', 'Joan repelled the count of Bar (1297).', '让娜击退巴尔伯爵（1297年）。'),
       g('B', 'Joan founded the Collège de Navarre (1305).', '让娜创立纳瓦拉学院（1305年）。'), TC,
       g('B', 'The Grands Jours of Troyes kept beside royal officials.', '特鲁瓦大审院与王室官员并存。'), SC)]
RT[BUC] = [
    CC(EM, g('C', 'Robert I\'s private wars; Odo I died on crusade.', '罗贝尔一世之私战；厄德一世卒于东征。'),
       g('A', 'Cluny III, the largest church of Christendom (begun 1088).', '克吕尼第三教堂，基督教世界最大之教堂（1088年始建）。'), TC,
       g('C', 'The dukes rebuilt a demesne reduced by grants.', '诸公重建因授地而缩小之领地。'), SC),
    CC(g('B', 'Wine, the Saône trade and Cistercian granges.', '葡萄酒、索恩河贸易与熙笃会农庄。'), g('C', 'Hugh III defeated by Philip II (1186).', '于格三世为腓力二世所败（1186年）。'),
       g('A', 'Cîteaux and Bernard; the Cistercian order spread across Europe.', '熙笃与伯纳德；熙笃会遍及欧洲。'), TC, GF, SC),
    CC(g('B', 'Dijon\'s commune and the Burgundian wine trade.', '第戎公社与勃艮第葡萄酒贸易。'), g('C', 'Crusades and royal service.', '东征与为王效力。'),
       g('B', 'Burgundian Gothic (Notre-Dame of Dijon).', '勃艮第哥特式（第戎圣母院）。'), TC,
       g('B', 'Baillis, a ducal council and the Parlement of Beaune.', '巴伊、公爵议会与博讷高等法院。'), SC),
    CC(g('C', 'The Black Death and the Hundred Years\' War.', '黑死病与百年战争。'), g('C', 'Odo IV served Philip VI; English raids (1359–1360).', '厄德四世为腓力六世效力；英军袭扰（1359—1360年）。'),
       LE, TC, g('C', 'A long minority under the king\'s guardianship.', '国王监护下之长期幼主。'), g('D', 'Plague and the English ransom of 1360.', '瘟疫与1360年英军勒索之赎金。'))]
RT[BEA] = [
    CC(g('B', 'Pastoral wealth and the ransoms of Launac made Fébus rich.', '畜牧之富与洛纳克之赎金使费布斯富有。'),
       g('B', 'Defeated Armagnac at Launac (1362); kept Béarn neutral.', '于洛纳克败阿马尼亚克（1362年）；使贝阿恩中立。'),
       g('A', 'Gaston Fébus\'s Livre de chasse; Froissart at Orthez (1388).', '加斯东·费布斯之《狩猎之书》；弗鲁瓦萨尔访奥尔泰兹（1388年）。'),
       g('B', 'Castles of Montaner, Pau and Orthez.', '蒙塔内尔、波城与奥尔泰兹诸城堡。'),
       g('B', 'A census of hearths (1385) and a strong sovereign administration.', '户口清册（1385年）与强固之主权行政。'), SC),
    CC(g('C', 'Small pastoral economy.', '小规模畜牧经济。'), g('C', 'Wars of the house of Foix in Gascony and Navarre.', '富瓦家族于加斯科涅与纳瓦拉之战事。'), LE, TC,
       g('B', 'The Estates and the Fors; Pau the capital (1464).', '三级会议与习惯法典；以波城为首都（1464年）。'), SC),
    CC(g('C', 'Small pastoral economy.', '小规模畜牧经济。'), g('C', 'Lost Upper Navarre to Aragon (1512).', '失上纳瓦拉于阿拉贡（1512年）。'),
       g('B', 'Marguerite of Navarre\'s court at Pau; the Heptaméron.', '纳瓦拉的玛格丽特之波城宫廷；《七日谈》。'), TC,
       g('B', 'Sovereign council (1519); Occitan the language of law.', '主权议会（1519年）；奥克语为法律语言。'), SC),
    CC(g('C', 'Small pastoral economy.', '小规模畜牧经济。'), g('C', 'Huguenot base in the Wars of Religion.', '宗教战争中之胡格诺派基地。'),
       g('B', 'The Calvinist academy of Orthez.', '奥尔泰兹之加尔文宗学院。'), TE,
       g('C', 'Ruled from Paris through a regent.', '经摄政自巴黎统治。'), g('C', 'Religious conflict after 1569.', '1569年后之宗教冲突。'))]
RT[LO1] = [
    CC(g('B', 'Salt and the Nancy market; a stable coinage.', '盐业与南锡市场；稳定之货币。'), g('C', 'Kept out of the Habsburg–Valois wars; League contingents.', '置身于哈布斯堡—瓦卢瓦战争之外；天主教同盟之部队。'),
       g('B', 'University of Pont-à-Mousson (1572); the new town of Nancy.', '蓬塔穆松大学（1572年）；南锡新城。'), TE,
       g('B', 'Estates General and bailliage courts.', '三级会议与巴伊区法庭。'), SC),
    CC(g('B', 'Prosperity before the war.', '战前之繁荣。'), g('D', 'Charles IV\'s army beaten; Nancy taken (1633).', '查理四世之军战败；南锡失陷（1633年）。'),
       g('A', 'Jacques Callot and Georges de La Tour.', '雅克·卡洛与乔治·德·拉图尔。'), TE,
       g('C', 'The Estates set Nicole aside; the duke ruled alone from 1629.', '三级会议废妮科尔；1629年起公爵独治。'), SC)]
RT[LO2] = [CC(g('D', 'A country ruined by war and plague.', '为战争与瘟疫摧残之国。'), g('C', 'A small army; the military road ceded to France.', '小规模军队；向法国割让军道。'),
              LE, TE, g('C', 'A dismantled capital and a contested succession.', '城防已毁之首都与有争议之继承。'), g('D', 'Lorraine had lost nearly half its population.', '洛林人口损失近半。'))]
RT[LO3] = [CC(g('B', 'Leopold\'s recovery: repopulation, manufactures and roads.', '利奥波德之复兴：人口回升、工场与道路。'), g('C', 'Neutral in the War of the Spanish Succession.', '于西班牙王位继承战争中中立。'),
              g('B', 'The château of Lunéville; an academy of painting.', '吕内维尔城堡；绘画学院。'), TE,
              g('B', 'The Code Léopold (1701) and a reformed administration.', '《利奥波德法典》（1701年）与改革之行政。'), SC)]
RT[SED] = [
    CC(g('C', 'Cloth and arms manufacture in a small town.', '小城之织布与兵器制造。'), g('C', 'A fortress garrison; small campaigns.', '要塞驻军；小规模战事。'),
       g('B', 'The Academy of Sedan (1579), a Huguenot centre of learning.', '色当学院（1579年），胡格诺派学术中心。'), TE, g('C', 'A small sovereign principality.', '小型主权公国。'), SC),
    CC(g('C', 'Cloth manufacture grew with refugees.', '织布业随难民而增长。'), g('B', 'Beat the royal army at La Marfée (1641).', '于拉马尔费击败王军（1641年）。'),
       g('B', 'Pierre Du Moulin and the Academy.', '皮埃尔·迪穆兰与学院。'), TE, g('C', 'Princes entangled in French noble revolts.', '王公卷入法国贵族叛乱。'), SC)]
RSRC = {TOU: W + ';' + TAC_TOU, FLA: W + ';' + B_FLA, BUE: W + ';' + B_BUR, CHA: W + ';' + B_CHA, BUC: W + ';' + B_BUR, BEA: W + ';' + HER_NAV,
        LO1: W + ';' + ENC_LOR, LO2: W + ';' + ENC_LOR, LO3: W + ';' + ENC_LOR, SED: W + ';' + SEN_SED}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid in NEWP:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        rate(sid, gr, RSRC[pid])
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (standards v1.44, V46); rulers inside spans
import nominal_labels
for pid in NEWP:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
print('adds:', NEWP)
print('phases:', {p: [x['phase_id'] for x in d.phases(p)] for p in NEWP})
print('unions:', U_NC, U_NB, U_TT, U_FL, U_CJ, 'records:', XR, 'events:', EV_IDS)
