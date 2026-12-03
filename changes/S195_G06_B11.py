"""S195 — S3-G06-B11: the caliphates and early Islamic Arabia (the Prophet's state at Medina and the Rashidun caliphate, the Umayyads, the
Abbasids and the restored Abbasid caliphate, the Ziyadids, the Qarmatians of Bahrayn; adds the Zubayrid caliphate, the Najdat emirate, the Julandid
kings of Oman, the first and second Ibadi imamates, the Yu'firids, the Banu Ukhaidhir and the Wajihids), 622–1258.
PROPOSAL 2026-11-17 (not yet applied). Report notes/sessions/2026-11-17-S195-G06-B11.md. Template: changes/S194_G06_B10.py.
West Asia Rules R1–R8 (standards v1.51). Batch size: 37 phases under the defaults (W1 guide about 45); about 105 ruler rows researched (64 legacy, 41 new).

Switches (recommendation first; see the report):
  D1 Muhammad's state at Medina and the Rashidun caliphate: 'a' one polity from 622 (Abu Bakr was chosen by the community at Medina, the
     state's own process, §3.2; the caliph's title is not a new state form, v1.19); P00267 folded into P00273 | 'b' two polities (legacy).
  D2 The Umayyad start: 'a' 658 (the Syrians swore allegiance to Mu'awiya as caliph after the arbitration, April/May 658, and Amr took Egypt;
     a rival caliphate with its own army and revenue) | 'b' 661 (Hasan's abdication; legacy).
  D3 Two rival states of the Second Fitna not screened in S184: 'a' added (the Zubayrid caliphate 683–692; the Najdat emirate c. 685–693) |
     'b' recorded 'defer' for a later screen.
  D4 The Ziyadid start: 'a' 866 (Ibrahim ibn Muhammad kept the revenues and took royal trappings; before then the house governed Tihama for the
     caliph) | 'b' 819 (Muhammad ibn Ziyad's appointment and conquest; legacy).
  D5 The Julandid kings of Oman (S184 C123): 'a' added c. 630–c. 700 (an autonomous kingdom under nominal caliphal suzerainty, conquered by
     al-Hajjaj's generals) | 'b' recorded i5_v1 (representatives of the Medinan government).
  D6 The Banu Ukhaidhir's end (S184 C135): 'a' c. 1051 (last attested by Nasir-i Khusraw; Qarmatian suzerainty after 928 a phase) |
     'b' 928 (the later amirs recorded i5_v1 under the Qarmatians).
  D7 The Wajihids of Sohar (S184 C138, test): 'a' added c. 926–962 | 'b' recorded i5_v1 (the Mukramids are recorded i5_v1 either way).
  D8 The Yu'firid gap: 'a' 956–963 (no Yu'firid ruler: the Zaydi imam and then the Hamdani chief Ibn al-Dahhak held Sanaa; the house restored
     by al-Asmar Yusuf) | 'b' one span 847–997.

Run from the repo root:  python changes/S195_G06_B11.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8')
SW = {k: os.environ.get(f'S195_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5, A6, A7, A8 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S195')
DATE = '2026-11-17'
W = 'enwiki'
WA = 'reg.west_asia'
MED, RASH, UMAY, ABB, ABR, ZIY, QARM = 'P00267', 'P00273', 'P00286', 'P00313', 'P01402', 'P00330', 'P00370'
BYZ, BUY, NAJH, UYUN, MONG, FAT, SAS, DAB = 'P00176', 'P00406', 'P00460', 'P00491', 'P00561', 'P00385', 'P00158', 'P00276'
LEG = [RASH, UMAY, ABB, ABR, ZIY, QARM] + ([] if A1 else [MED])
TAG = ('S3-G06-B11 (S195): ', 'S3-G06-B11（S195）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')
UM_START = 658 if A2 else 661
ZI_START = 866 if A4 else 819

BSIF, BZIY, BYAF, BZUB, BOSJ, BADG, RAWS, SALW, QOMU, IRCA, BABB, METM = (
    'britannica_siffin', 'britannica_ziyadids', 'britannica_banu_yafur', 'britannica_ibn_zubayr', 'bosworth_nid_julanda', 'badger_imams_oman',
    'alrawas_early_islamic_oman', 'alsalimi_wajihids', 'hiq_ukhaidhir_2025', 'iranica_carmatians', 'britannica_abbasids', 'metmuseum_abbasid_art')

# ------------------------------------------------------------------ sources (independent sources read 2026-11-17, through search extracts)
for args in [
        (BSIF, 'Encyclopaedia Britannica, "Battle of Ṣiffīn" (read through a search extract)', 'https://www.britannica.com/event/Battle-of-Siffin', DATE,
         'Read through a search extract: Ṣiffīn (May–July 657) ended in the arbitration of Adhruḥ (February 658–January 659), which undermined the authority of ʿAlī; '
         'in May 658 Muʿāwiyah was proclaimed caliph by some of his Syrian supporters, and his authority began to expand into Iraq and the Hejaz.'),
        (BZIY, 'Encyclopaedia Britannica, "Ziyādid dynasty" (read through a search extract)', 'https://www.britannica.com/topic/Ziyadid-dynasty', DATE,
         'Read through a search extract: Muslim dynasty that ruled Yemen in the period 819–1018 from its capital at Zabīd; the interior remained under ʿAbbāsid control, '
         'and the Banū Yaʿfur set up an independent dynasty there in 859 and forced the Ziyādī ruler Ibrāhīm ibn Muḥammad (859–902) to cede territory.'),
        (BYAF, 'Encyclopaedia Britannica, "Banu Yafur" (read through a search extract)', 'https://www.britannica.com/topic/Banu-Yafur', DATE,
         'Read through a search extract: the Banū Yaʿfur, lords north of Sanaa, expelled the Ziyādid governor and ruled independently from 861 to 997.'),
        (BZUB, 'Encyclopaedia Britannica, "ʿAbd Allāh ibn al-Zubayr" (read through a search extract)', 'https://www.britannica.com/biography/Abd-Allah-ibn-al-Zubayr', DATE,
         'Read through a search extract: leader of a rebellion against the Umayyad dynasty; in 683 Yazīd died and the besieging army withdrew; Ibn al-Zubayr was left in peace '
         'until 692, when ʿAbd al-Malik sent an army to Mecca; Mecca was again besieged and Ibn al-Zubayr was killed (November 692).'),
        (BOSJ, 'C. E. Bosworth, The New Islamic Dynasties (1996), no. 51 "The Āl al-Julandā" (read through a search extract of a copy)', 'https://erenow.org/postclassical/new-islamic-dynasties-chronological-genealogical-manual/52.php', DATE,
         'Read through a search extract: Saʿīd and Sulaymān b. ʿAbbād b. ʿAbd b. al-Julandā, joint rulers, abandoned Oman during the caliphate of ʿAbd al-Malik; 131–3/748–51 '
         'al-Julandā b. Masʿūd, first Ibāḍī imam in Oman; with the extension of Arab-Muslim control the Julandā chiefs became representatives of the Medinan government, but '
         'an expedition under al-Ḥajjāj ejected the brothers, who fled to East Africa.'),
        (BADG, 'Salīl ibn Razīq, History of the Imâms and Seyyids of ʿOmân, trans. G. P. Badger (Hakluyt Society 1871), qdl.qa (read through a search extract)', 'https://www.qdl.qa/en/archive/81055/vdc_100023697835.0x00002f', DATE,
         'Read through a search extract: Mujjaah, returning a second time with 5,000 cavalry, took possession of the country and treated it as a vanquished province; el-Hajjaj '
         'placed it under a governor of his own selection; about A.D. 751 the people elected a sovereign of their own, Julanda bin Masʿud, "the first of the rightful Imams of ʿOman".'),
        (RAWS, 'I. A. A. al-Rawas, Early Islamic Oman (ca. 622/280–893): a political history, PhD thesis, Durham University 1990 (contents read through a search extract)', 'https://etheses.durham.ac.uk/id/eprint/1497/1/1497.pdf', DATE,
         'Read through a search extract of the contents: the rise of the second Ibadi imamate, 177/793; the imamate of Muhammad b. Abi ʿAffan; the imamate of ʿAbd al-Malik b. '
         'Humayd (208–226/823–840); the imamate of al-Muhanna b. Jayfar (226–237/840–851); the civil war and the collapse of the imamate.'),
        (SALW, 'A. al-Salimi, "The Wajīhids of Oman", Proceedings of the Seminar for Arabian Studies 39 (2009) (abstract read through a search extract, ibadica.org)', 'https://kerko.ibadica.org/bibliography/6KJC4QV5', DATE,
         'Read through a search extract of the abstract: the downfall of the imamate in 280/893 began clashes between Ibadi ideology and the family dynasties of the Omani provinces; '
         'the Wajīhids\' rule in the 4th/10th century brought fundamental changes in politics and commerce; relations with Baghdad, the Būyids and the Qarmatians; coins.'),
        (QOMU, 'R. Chegini, study of the Ukhaidari state, History of Islam (Baqir al-Olum University) 26/3 (2025) (abstract read through a search extract)', 'https://hiq.bou.ac.ir/article_79633.html?lang=en', DATE,
         'Read through a search extract of the abstract: the Ukhaidari state was the first Shiite state in central Arabia; Ismaʿil b. Yusuf al-Ukhaidir\'s uprising held Mecca '
         'for fifty days in 251 AH; after his death his brother Muhammad al-Ukhaidir went to al-Yamama and chose the city of Khidrima; internal conflicts and outside threats '
         'led to its gradual collapse.'),
        (IRCA, 'W. Madelung, "Carmatians", Encyclopaedia Iranica (read through a search extract)', 'https://www.iranicaonline.org/articles/carmatians-ismailis', DATE,
         'Read through a search extract: by 286/899 Abū Saʿīd had brought under submission a large part of Bahrain, causing considerable alarm in Baghdad.'),
        (BABB, 'Encyclopaedia Britannica, "ʿAbbasid caliphate" (read through a search extract)', 'https://www.britannica.com/topic/Abbasid-caliphate', DATE,
         'Read through a search extract: second of the two great dynasties of the caliphate; it overthrew the Umayyad caliphate in 750 and reigned until it was destroyed by the '
         'Mongol invasion in 1258; the defeat of Marwān II at the Great Zab (750) led to the proclamation of al-Saffāḥ.'),
        (METM, 'S. Yalman, "The Art of the Abbasid Period (750–1258)", Heilbrunn Timeline of Art History, Metropolitan Museum of Art (read through a search extract)', 'https://www.metmuseum.org/essays/the-art-of-the-abbasid-period-750-1258', DATE,
         'Read through a search extract: Baghdad founded in 762; Samarra replaced it as capital for a brief period (836–92); after the Buyids (945) and the Seljuqs (1055) took Baghdad '
         'the caliphs retained little more than moral and spiritual influence; a brief revival under al-Nāṣir (1180–1225) and al-Mustanṣir.')]:
    d.add_source(*args)

def P(s, e, en, zh, nen, nzh):
    if abs(int(e) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    if abs(int(e) - int(s)) + 1 > 150 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Long phase: ' + nen, '长阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SP(s, e, src, en, zh, cert='probable', sp='circa', ep='circa', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': (TAG[0] if tag else '') + en, 'note_zh': (TAG[1] if tag else '') + zh}

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API; hand points marked)
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.kufa', 'Kufa', '库法', 'Kufa, Najaf', '纳杰夫省库法', 'IRQ', '32.030', '44.400', 'Q186234', 'Garrison city founded in 638; Ali\'s capital and the first Abbasid seat', '638年所建之驻军城；阿里之都与阿拔斯初都'),
        ('place.samarra', 'Samarra', '萨迈拉', 'Samarra, Saladin', '萨拉赫丁省萨迈拉', 'IRQ', '34.198', '43.874', 'Q170047', 'Abbasid capital 836–892', '836—892年阿拔斯之都'),
        ('place.shibam_kawkaban', 'Shibam Kawkaban', '希巴姆-考卡班', 'Shibam Kawkaban, Al Mahwit', '迈赫维特省希巴姆-考卡班', 'YEM', '15.497', '43.903', 'Q1570798', 'Stronghold of the Yu\'firids (hand point, approximate: the API gives none)', '尤菲尔家之据点（手定坐标，约略：API无坐标）'),
        ('place.sohar', 'Sohar', '苏哈尔', 'Sohar, North Al Batinah', '北巴提奈省苏哈尔', 'OMN', '24.347', '56.709', 'Q943270', 'Chief port of Oman; seat of the Wajihids (hand point: the API gives none)', '阿曼主要港口；瓦吉赫家之驻地（手定坐标：API无坐标）'),
        ('place.al_khidrima', 'Al-Khidrima', '希德里马', 'near Al-Kharj, Riyadh Province', '利雅得省哈尔吉附近', 'SAU', '24.15', '47.30', '', 'Capital of the Banu Ukhaidhir in al-Yamama (hand point, approximate: near al-Kharj; no article)', '叶麻麦乌海迪尔家之都（手定坐标，约略：哈尔吉附近；无条目）')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W, note_en=nen, note_zh=nzh)
for pid_, lat, lon, qid in (('place.mecca', '21.422', '39.823', 'Q5806'), ('place.medina', '24.470', '39.610', 'Q35484'), ('place.baghdad', '33.315', '44.366', 'Q1530'),
                            ('place.zabid', '14.200', '43.317', 'Q138986'), ('place.nizwa', '22.933', '57.533', 'Q1915327'), ('place.qatif', '26.556', '49.996', 'Q847660'),
                            ('place.harran', '36.871', '39.025', 'Q199547')):
    d.set_term('places', pid_, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S195)')
d.add_term('titles', id='title.amir_al_umara', en='Amir al-umara', zh='大埃米尔', parent='', gender='m', rank_note='',
           note_en='"Commander of commanders": the military regents of the Abbasid caliphs, 936–946; kept untranslated (A.4)', note_zh='“众埃米尔之长”：936—946年阿拔斯哈里发之军事摄政；保留原称（A.4）', source=W)
d.add_term('religions', id='rel.zaydi_islam', en='Zaydi Islam', zh='伊斯兰教（栽德派）', parent='rel.shia_islam', level='branch', wikidata='', source=W,
           note_en='The Zaydi school of Shia Islam', note_zh='什叶派之栽德派')
if A3:
    d.add_term('religions', id='rel.najdi_islam', en='Najdi Kharijism', zh='伊斯兰教（纳吉达派）', parent='rel.islam', level='branch', wikidata='', source=W,
               note_en='The Najdat, a Kharijite sect of al-Yamama and Bahrayn (685–693)', note_zh='纳吉达派，叶麻麦与巴林之哈瓦利吉派分支（685—693年）')

# ------------------------------------------------------------------ 1. adds
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]
ZUB = NAJ = JUL = WAJ = None
if A3:
    ZB_EN = ('Not screened in S184; added in S195 D3 a. The caliphate of Abd Allah ibn al-Zubayr, grandson of Abu Bakr, at Mecca. Starts in 683, when he declared himself caliph '
             'after Yazid I\'s death and the withdrawal of the Syrian army from Mecca; after Mu\'awiya II\'s death (684) he was recognised in most provinces (the Hejaz, Iraq, '
             'Egypt, parts of Syria and Khurasan), and his brother Mus\'ab governed Iraq. Marwan I took Egypt (685), Mukhtar and the Najdat held Kufa and eastern Arabia for a time, '
             'and Abd al-Malik defeated Mus\'ab at Maskin (691). Ends in 692, when al-Hajjaj besieged Mecca and Ibn al-Zubayr was killed. ' + T_A[0]
             + 'the silver dirhams struck in his name in Fars (690/91).')
    ZB_ZH = ('S184未筛选；S195 D3 a增补。阿布·伯克尔外孙阿卜杜拉·本·祖拜尔于麦加之哈里发国。以683年为始：时雅兹德一世卒、叙利亚军撤离麦加，其自立为哈里发；穆阿维叶二世卒（684年）后多数行省承认之'
             '（汉志、伊拉克、埃及、叙利亚部分与呼罗珊），其弟穆斯阿卜治伊拉克。马尔万一世取埃及（685年），穆赫塔尔与纳吉达派一度据库法与阿拉伯东部，阿卜杜勒·马利克于麦斯金败穆斯阿卜（691年）。'
             '692年哈贾吉围麦加、伊本·祖拜尔战死而终。' + T_A[1] + '法尔斯以其名打制之银币（690/91年）。')
    ZUB = add('zub', {'evidence_tier': 'A', 'present_day_codes': 'SAU;IRQ;IRN;EGY', 'name_en': 'Zubayrid Caliphate', 'name_zh': '祖拜尔哈里发国', 'qualifier_en': '', 'qualifier_zh': '',
                      'enwiki': 'Abd Allah ibn al-Zubayr', 'wikidata': '', 'founder_en': 'Abd Allah ibn al-Zubayr', 'founder_zh': '阿卜杜拉·本·祖拜尔'},
              [SP(683, 692, 'enwiki;' + BZUB, ZB_EN, ZB_ZH, sp='exact', ep='exact')],
              [P(683, 692, 'Caliphate of Ibn al-Zubayr', '伊本·祖拜尔之哈里发国',
                 'The whole polity: from Ibn al-Zubayr\'s proclamation at Mecca (683): recognition in most provinces, the loss of Egypt (685) and Iraq (691), until his death in the siege of Mecca (692).',
                 '整个政权：自伊本·祖拜尔于麦加称哈里发（683年）起：多数行省承认，失埃及（685年）与伊拉克（691年），至其于麦加之围中战死（692年）止。')],
              'enwiki;' + BZUB, TAG[0] + 'not screened in S184 (D3 a)')
    NJ_EN = ('Not screened in S184; added in S195 D3 a. The Kharijite emirate of the Najdat in al-Yamama and Bahrayn. Starts c. 685, when the Kharijites of al-Yamama, who had '
             'seized the Umayyad estate of Jawn al-Khadarim under Abu Talut (684), elected Najda ibn Amir of the Banu Hanifa; he defeated the Zubayrid army sent from Basra (686), '
             'made Qatif his headquarters, took Oman for a few months, and received the allegiance and tribute of Sanaa, Hadramawt and Ta\'if (687); Abd al-Malik offered him the '
             'governorship of al-Yamama for recognition, which he refused. Abu Fudayk killed Najda (691/2) and defeated an Umayyad expedition. Ends c. 693, when a second Umayyad '
             'army defeated and killed Abu Fudayk. ' + T_A[0] + 'al-Tabari\'s annals, from reports of the time (borderline under rule 2).')
    NJ_ZH = ('S184未筛选；S195 D3 a增补。叶麻麦与巴林之哈瓦利吉派纳吉达酋长国。以约685年为始：时曾于阿布·塔卢特领导下夺取倭马亚之焦恩·哈达里姆庄园（684年）之叶麻麦哈瓦利吉派推举哈尼法部之纳吉达·本·阿米尔；'
             '其败巴士拉所遣之祖拜尔军（686年），以卡提夫为驻地，一度取阿曼数月，并受萨那、哈德拉毛与塔伊夫之效忠与贡赋（687年）；阿卜杜勒·马利克许以叶麻麦总督之职求其承认，遭拒。阿布·福代克杀纳吉达（691/2年）'
             '并败倭马亚之一次远征。约693年倭马亚第二次出兵败杀阿布·福代克而终。' + T_A[1] + '塔巴里编年史，据当时之报道（依规则2为临界）。')
    NAJ = add('naj', {'evidence_tier': 'A', 'present_day_codes': 'SAU;BHR;QAT', 'name_en': 'Najdat emirate', 'name_zh': '纳吉达酋长国', 'qualifier_en': '', 'qualifier_zh': '',
                      'enwiki': 'Najdat', 'wikidata': '', 'founder_en': 'Najda ibn Amir al-Hanafi', 'founder_zh': '纳吉达·本·阿米尔·哈奈菲'},
              [SP(685, 693, W, NJ_EN, NJ_ZH)],
              [P(685, 693, 'Najda and Abu Fudayk', '纳吉达与阿布·福代克',
                 'The whole polity: from Najda\'s election in al-Yamama (c. 685): Qatif, the tribute of Yemen and Hadramawt, until Abu Fudayk\'s defeat by the Umayyads (c. 693).',
                 '整个政权：自纳吉达于叶麻麦被推举（约685年）起：卡提夫，也门与哈德拉毛之贡赋，至阿布·福代克为倭马亚所败（约693年）止。')],
              W, TAG[0] + 'not screened in S184 (D3 a)')
if A5:
    JU_EN = ('S184 C123 (first part; S195 D5 a). The kingdom of the Julanda family of the Azd in Oman. Starts c. 630, when the brothers Jayfar and Abd, sons of al-Julanda, who '
             'governed the interior, accepted Islam after Muhammad\'s letter brought by Amr ibn al-As and, with the Azd, expelled the Sasanian governor Maskan from Sohar. Abd swore '
             'fealty to Abu Bakr (632), and Medina\'s commanders helped the Julanda defeat Laqit ibn Malik at Dibba in the Ridda wars; the Julanda paid the alms tax but kept their '
             'kingship, army and succession (Bosworth: representatives of the Medinan government; enwiki: Oman remained outside direct Umayyad rule). Abbad ibn Abd and his sons Sa\'id '
             'and Sulayman lost Oman to Najda\'s lieutenant Atiyya for a few months (686) and won it back. Ends c. 700, when al-Hajjaj\'s generals Mujja\'a ibn Si\'r and Abd al-Rahman ibn '
             'Sulayman, after two defeats, drove the brothers to East Africa and Oman became an Umayyad province. Nominal start: 6th century (the Julanda ruled the Azd of the interior '
             'under the Sasanian governor at Sohar). ' + T_A[0] + 'Muhammad\'s letter to Jayfar and Abd (later copies, borderline).')
    JU_ZH = ('S184 C123（第一部分；S195 D5 a）。阿曼阿兹德部朱兰达家之王国。以约630年为始：时治理内地之朱兰达二子贾伊法尔与阿卜德接阿慕尔·本·阿斯所携穆罕默德之信而奉伊斯兰教，并与阿兹德部逐萨珊总督马斯坎出苏哈尔。'
             '阿卜德向阿布·伯克尔宣誓效忠（632年），麦地那诸将助朱兰达于迪巴败拉基特·本·马利克（叛教战争）；朱兰达缴天课而保有王位、军队与继承（博斯沃思：麦地那政府之代表；英文维基：阿曼不在倭马亚直接统治之下）。'
             '阿卜德之子阿巴德及其子赛义德与苏莱曼一度失阿曼于纳吉达部将阿蒂亚数月（686年），旋复之。约700年哈贾吉之将穆贾阿·本·希尔与阿卜杜勒-拉赫曼·本·苏莱曼两败之后驱二兄弟至东非，阿曼成为倭马亚行省而终。'
             '名义起始：6世纪（朱兰达于苏哈尔萨珊总督之下统治内地之阿兹德部）。' + T_A[1] + '穆罕默德致贾伊法尔与阿卜德之信（后世抄本，临界）。')
    JUL = add('jul', {'evidence_tier': 'A', 'present_day_codes': 'OMN;ARE', 'name_en': 'Julandid dynasty', 'name_zh': '朱兰达王朝', 'qualifier_en': '', 'qualifier_zh': '',
                      'enwiki': 'History of Oman', 'wikidata': '', 'founder_en': 'Jayfar and Abd', 'founder_zh': '贾伊法尔与阿卜德'},
              [SP(630, 700, 'enwiki;' + BOSJ + ';' + BADG, JU_EN, JU_ZH, cert='disputed')],
              [P(630, 700, 'Julandid kings of Oman', '阿曼朱兰达诸王',
                 'The whole polity: from the expulsion of the Sasanian governor (c. 630): conversion, the Ridda wars and caliphal suzerainty, until al-Hajjaj\'s conquest (c. 700).',
                 '整个政权：自逐萨珊总督（约630年）起：改宗，叛教战争与哈里发宗主权，至哈贾吉之征服（约700年）止。')],
              'enwiki;' + BOSJ, TAG[0] + 'S184 C123 (D5 a)')
IM1_EN = ('S184 C123 (second part). The first Ibadi imamate of Oman. Starts in 749, when the Ibadi ulama elected al-Julanda ibn Mas\'ud, grandson of Jayfar, as imam during the '
          'Ibadi revolt and the fall of the Umayyads; he put down his Julandi rivals and defeated the Sufrite Kharijites at Julfar. Ends in 751, when the Abbasid army of Khazim ibn '
          'Khuzayma killed him in battle at Julfar and Oman returned to caliphal governors. The second imamate (793) followed after 42 years, more than the 25-year limit (§3.3), and '
          'is a polity of its own. ' + T_A[0] + 'al-Tabari\'s annals (the Abbasid campaign of 751).')
IM1_ZH = ('S184 C123（第二部分）。阿曼第一伊巴德伊玛目国。以749年为始：时值伊巴德派起事与倭马亚衰亡，伊巴德派学者推举贾伊法尔之孙朱兰达·本·马斯乌德为伊玛目；其平朱兰达家敌对一支，并于朱尔法尔败苏夫里派哈瓦利吉人。'
          '751年阿拔斯之哈齐姆·本·胡宰马军于朱尔法尔战杀之，阿曼复归哈里发总督而终。第二伊玛目国（793年）在42年之后，逾25年之限（§3.3），自为一政权。' + T_A[1] + '塔巴里编年史（751年阿拔斯之役）。')
IM1 = add('im1', {'evidence_tier': 'A', 'present_day_codes': 'OMN;ARE', 'name_en': 'Imamate of Oman', 'name_zh': '阿曼伊玛目国', 'qualifier_en': 'first imamate', 'qualifier_zh': '第一伊玛目国',
                  'enwiki': 'Al-Julanda bin Masud', 'wikidata': '', 'founder_en': 'Al-Julanda ibn Mas\'ud', 'founder_zh': '朱兰达·本·马斯乌德'},
          [SP(749, 751, 'enwiki;' + BADG + ';' + BOSJ, IM1_EN, IM1_ZH, sp='exact', ep='exact')],
          [P(749, 751, 'Imamate of al-Julanda ibn Mas\'ud', '朱兰达·本·马斯乌德之伊玛目国',
             'The whole polity: from al-Julanda\'s election (749): the war with his kinsmen and the Sufrites, until his death at Julfar (751).',
             '整个政权：自朱兰达当选（749年）起：与族人及苏夫里派之战，至其战死于朱尔法尔（751年）止。')],
          'enwiki;' + BADG, TAG[0] + 'S184 C123 (the first imamate)')
IM2_EN = ('S184 C123 (third part). The second Ibadi imamate of Oman, with its capital at Nizwa. Starts in 793, when the scholar Musa ibn Abi Jabir and the tribal leaders, after '
          'expelling the Abbasid governors, chose the Basran Muhammad ibn Abi Affan as imam; they deposed him after two years and elected al-Warith ibn Ka\'b. The imams were elected '
          'and could be deposed by the ulama; al-Salt ibn Malik reigned 34 years (851–886) until a faction deposed him, and civil war followed between the tribal factions. Ends in '
          '893, when Muhammad ibn Nur, the Abbasid governor of Bahrayn, invited by one faction, took Nizwa and killed the imam Azzan ibn Tamim; Oman returned to Abbasid governors. '
          'Later imamates (from 897) are tested in their batches (S184). ' + T_A[0] + 'al-Tabari and al-Mas\'udi (Muhammad ibn Nur\'s campaign, 893).')
IM2_ZH = ('S184 C123（第三部分）。阿曼第二伊巴德伊玛目国，都奈兹瓦。以793年为始：时学者穆萨·本·阿比·贾比尔与诸部首领逐阿拔斯总督后推巴士拉人穆罕默德·本·阿比·阿凡为伊玛目；两年后废之，推瓦里斯·本·卡布。'
          '伊玛目由学者推举并可被废；萨勒特·本·马利克在位34年（851—886年），为一派所废，诸部派系遂起内战。893年巴林之阿拔斯总督穆罕默德·本·努尔应一派之请取奈兹瓦、杀伊玛目阿赞·本·塔米姆，阿曼复归阿拔斯总督而终。'
          '其后之伊玛目国（897年起）于各自批次检验（S184）。' + T_A[1] + '塔巴里与马苏迪（穆罕默德·本·努尔之役，893年）。')
IM2 = add('im2', {'evidence_tier': 'A', 'present_day_codes': 'OMN;ARE', 'name_en': 'Imamate of Oman', 'name_zh': '阿曼伊玛目国', 'qualifier_en': 'second imamate', 'qualifier_zh': '第二伊玛目国',
                  'enwiki': 'Imamate of Oman', 'wikidata': '', 'founder_en': 'Muhammad ibn Abi Affan', 'founder_zh': '穆罕默德·本·阿比·阿凡'},
          [SP(793, 893, 'enwiki;' + RAWS + ';' + BADG, IM2_EN, IM2_ZH, sp='exact', ep='exact')],
          [P(793, 851, 'Muhammad ibn Abi Affan to al-Muhanna', '穆罕默德·本·阿比·阿凡至穆汉纳',
             'From the election of Muhammad ibn Abi Affan (793): the elected imams of Nizwa under Musa ibn Abi Jabir\'s settlement, until al-Salt ibn Malik (851).',
             '自穆罕默德·本·阿比·阿凡当选（793年）起：穆萨·本·阿比·贾比尔之制度下奈兹瓦之民选伊玛目，至萨勒特·本·马利克（851年）止。'),
           P(851, 893, 'Al-Salt ibn Malik and the civil war', '萨勒特·本·马利克与内战',
             'From al-Salt ibn Malik\'s election (851): his long imamate, his deposition (886) and the war of the factions, until Muhammad ibn Nur\'s conquest (893).',
             '自萨勒特·本·马利克当选（851年）起：其长久在位，被废（886年）与派系战争，至穆罕默德·本·努尔之征服（893年）止。')],
          'enwiki;' + RAWS, TAG[0] + 'S184 C123 (the second imamate)')
YU_EN = ('S184 C132. The Yu\'firid dynasty of the Hiwali clan of Himyar, lords of Shibam Kawkaban and Sanaa. Starts in 847, when Yu\'fir ibn Abd al-Rahman took the highlands between '
         'Sa\'da and Ta\'izz and Sanaa after the Abbasid governor Himyar ibn al-Harith fled (Britannica dates their independence to 859 or 861). The emirs recited the khutba for the '
         'Abbasids, and Muhammad ibn Yu\'fir received a diploma from the caliph (873) and paid formal deference to the Ziyadids. Ibrahim murdered his father and uncle in the mosque of '
         'Shibam (892 or 882); revolts drove the family from Sanaa for a time. The Zaydi imam al-Hadi (901) and the Fatimid da\'is Ibn Hawshab and Ali ibn al-Fadl (905) contested Sanaa, '
         'and As\'ad ibn Ibrahim held out at Shibam and in the Jawf until he retook Sanaa (916). ' + (
         'The first span ends in 956, when the family feuds let the Zaydi imam al-Mukhtar take Sanaa and the Hamdani chief Ibn al-Dahhak then rule it, acknowledging the Ziyadids. ' if A8 else
         'After 956 the Zaydi imam al-Mukhtar and the Hamdani chief Ibn al-Dahhak held Sanaa until al-Asmar Yusuf restored Abdallah ibn Qahtan (963). Ends in 997, when Abdallah died; '
         'the authority of the house in Sanaa then vanished. ') + T_A[0] + 'al-Hamdani (10th century) and the Abbasid diploma of 873.')
YU_ZH = ('S184 C132。希姆叶尔部希瓦利氏之尤菲尔王朝，希巴姆-考卡班与萨那之主。以847年为始：时阿拔斯总督希姆叶尔·本·哈里斯出逃，尤菲尔·本·阿卜杜勒-拉赫曼取萨达与塔伊兹之间山区及萨那（不列颠百科作859或861年独立）。'
         '诸埃米尔以阿拔斯之名诵呼图白，穆罕默德·本·尤菲尔受哈里发之敕书（873年），并对齐亚德家行形式上之尊奉。易卜拉欣于希巴姆清真寺弑其父与叔（892或882年）；叛乱一度逐其家出萨那。'
         '栽德派伊玛目哈迪（901年）与法蒂玛宣教师伊本·豪沙卜、阿里·本·法德勒（905年）争萨那，阿斯阿德·本·易卜拉欣坚守希巴姆与焦夫，至复取萨那（916年）。' + (
         '第一存续区间止于956年：时家族内讧，栽德派伊玛目穆赫塔尔取萨那，其后哈姆丹部首领伊本·达哈克统治之并奉齐亚德家。' if A8 else
         '956年后栽德派伊玛目穆赫塔尔与哈姆丹部首领伊本·达哈克据萨那，至阿斯马尔·优素福复立阿卜杜拉·本·盖赫坦（963年）。997年阿卜杜拉卒而终，此后本家于萨那之权威消失。') + T_A[1] + '哈姆达尼（10世纪）与873年阿拔斯之敕书。')
YU2_EN = ('After a gap (956–963: the Zaydi imam al-Mukhtar and then the Hamdani chief Ibn al-Dahhak held Sanaa), al-Asmar Yusuf, a chief of Khawlan, installed Abdallah ibn Qahtan of '
          'the house (963): the same house after seven years. Abdallah sacked Zabid (989) and transferred the khutba from the Abbasids to the Fatimids. Ends in 997, when he died; the '
          'authority of the house in Sanaa then vanished, although the clan is named in the chronicles until 1280.')
YU2_ZH = ('经中断（956—963年：栽德派伊玛目穆赫塔尔与哈姆丹部首领伊本·达哈克先后据萨那）后，豪兰部首领阿斯马尔·优素福立本家之阿卜杜拉·本·盖赫坦（963年）：同一家族于七年后复位。阿卜杜拉劫掠宰比德（989年），'
          '并改以法蒂玛之名诵呼图白。997年其卒而终，此后本家于萨那之权威消失，虽编年史至1280年仍见其族。')
YU_PH = [P(847, 905, 'Yu\'fir to As\'ad ibn Ibrahim', '尤菲尔至阿斯阿德·本·易卜拉欣',
           'From the conquest of Sanaa (847): the Abbasid diploma (873), Shibam as the seat, the murders of 892 and the first Zaydi and Fatimid attacks, until the fall of Sanaa to Ali ibn al-Fadl (905).',
           '自取萨那（847年）起：阿拔斯敕书（873年），以希巴姆为驻地，892年之弑杀与栽德派、法蒂玛派之初次进攻，至萨那陷于阿里·本·法德勒（905年）止。'),
         P(905, 956 if A8 else 963, 'The struggle for Sanaa', '萨那之争',
           'From the fall of Sanaa to the Fatimid da\'is (905): As\'ad ibn Ibrahim at Shibam, his recovery of Sanaa (916) and the feuds after his death (944), until ' + ('the loss of Sanaa (956).' if A8 else 'Abdallah ibn Qahtan (963).'),
           '自萨那陷于法蒂玛宣教师（905年）起：阿斯阿德·本·易卜拉欣守希巴姆，复取萨那（916年），其卒（944年）后之内讧，至' + ('失萨那（956年）止。' if A8 else '阿卜杜拉·本·盖赫坦（963年）止。')),
         P(963, 997, 'Abdallah ibn Qahtan', '阿卜杜拉·本·盖赫坦',
           ('The whole second span: ' if A8 else 'From Abdallah ibn Qahtan\'s installation (963): ') + 'the sack of Zabid (989) and the turn to the Fatimids, until his death (997).',
           ('第二存续区间全部：' if A8 else '自阿卜杜拉·本·盖赫坦被立（963年）起：') + '劫掠宰比德（989年）与转奉法蒂玛，至其卒（997年）止。')]
YUF = add('yuf', {'evidence_tier': 'A', 'present_day_codes': 'YEM', 'name_en': 'Yu\'firid dynasty', 'name_zh': '尤菲尔王朝', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Yu\'firids', 'wikidata': 'Q614141', 'founder_en': 'Yu\'fir ibn Abd al-Rahman', 'founder_zh': '尤菲尔·本·阿卜杜勒-拉赫曼'},
          ([SP(847, 956, 'enwiki;' + BYAF, YU_EN, YU_ZH, cert='disputed', sp='exact', ep='exact'), SP(963, 997, 'enwiki;' + BYAF, YU2_EN, YU2_ZH, tag=False, sp='exact', ep='exact')] if A8 else
           [SP(847, 997, 'enwiki;' + BYAF, YU_EN, YU_ZH, cert='disputed', sp='exact', ep='exact')]),
          YU_PH, 'enwiki;' + BYAF, TAG[0] + 'S184 C132' + (' (D8 a: gap 956–963)' if A8 else ' (D8 b)'))
UK_EN = ('S184 C135. The Alid emirate of the Banu Ukhaidhir in al-Yamama, with its capital at al-Khidrima near al-Kharj. Starts c. 867, when Muhammad ibn Yusuf al-Ukhaidhir, a '
         'Hasanid whose brother Isma\'il had held Mecca for fifty days (865), fled the Abbasid forces to al-Yamama and with the Banu Hanifa set up an amirate outside caliphal control. '
         'His grandson Isma\'il joined the Qarmatians in taking Kufa (925) but was killed fighting them (928); ' + (
         'the amirate then probably acknowledged the Qarmatians. Nasir-i Khusraw (1051) found Zaydi emirs with 300 to 400 horsemen still ruling al-Yamama. Ends c. 1051, at its last '
         'attestation; the Banu Kilab later took the country (S195 D6 a). ' if A6 else
         'ends in 928: the amirate then became subordinate to the Qarmatians, and the later amirs (attested to 1051) are recorded i5_v1 (S195 D6 b). ')
         + 'Precision circa, certainty disputed (Madelung, EI2). ' + T_A[0] + 'al-Tabari and al-Mas\'udi (Muhammad\'s flight to al-Yamama).')
UK_ZH = ('S184 C135。叶麻麦乌海迪尔家之阿里后裔酋长国，都哈尔吉附近之希德里马。以约867年为始：时哈桑后裔穆罕默德·本·优素福·乌海迪尔（其兄伊斯玛仪曾据麦加五十日，865年）避阿拔斯军至叶麻麦，与哈尼法部建立哈里发控制之外之酋长国。'
         '其孙伊斯玛仪随卡尔马特人取库法（925年），后与之交战而死（928年）；' + (
         '此后酋长国或奉卡尔马特人为宗主。纳西尔·霍斯陆（1051年）见栽德派埃米尔以三四百骑仍统治叶麻麦。约1051年其最后见于记载而终；其后基拉卜部据其地（S195 D6 a）。' if A6 else
         '928年终止：此后酋长国隶属卡尔马特人，后世埃米尔（见于记载至1051年）记为i5_v1（S195 D6 b）。')
         + '精度约数，确定性有争议（马德隆，《伊斯兰百科全书》第二版）。' + T_A[1] + '塔巴里与马苏迪（穆罕默德逃往叶麻麦）。')
UKH = add('ukh', {'evidence_tier': 'A', 'present_day_codes': 'SAU', 'name_en': 'Ukhaidhirid dynasty', 'name_zh': '乌海迪尔王朝', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Banu Ukhaidhir', 'wikidata': 'Q3818153', 'founder_en': 'Muhammad ibn Yusuf al-Ukhaidhir', 'founder_zh': '穆罕默德·本·优素福·乌海迪尔'},
          [SP(867, 1051 if A6 else 928, 'enwiki;' + QOMU, UK_EN, UK_ZH, cert='disputed', ep='circa' if A6 else 'exact')],
          [P(867, 928, 'Muhammad ibn Yusuf to Isma\'il', '穆罕默德·本·优素福至伊斯玛仪',
             ('From Muhammad ibn Yusuf\'s arrival in al-Yamama (c. 867): ' if A6 else 'The whole polity: from Muhammad ibn Yusuf\'s arrival in al-Yamama (c. 867): ')
             + 'the amirate at al-Khidrima and the alliance with the Qarmatians, until Isma\'il\'s death in battle with them (928).',
             ('自穆罕默德·本·优素福至叶麻麦（约867年）起：' if A6 else '整个政权：自穆罕默德·本·优素福至叶麻麦（约867年）起：') + '希德里马之酋长国与卡尔马特同盟，至伊斯玛仪与之交战而死（928年）止。')]
          + ([P(928, 1051, 'Under Qarmatian suzerainty', '卡尔马特宗主下',
                'From al-Hasan\'s succession after the battle of 928: the amirate probably subordinate to the Qarmatians, until its last attestation (1051).',
                '自928年之战后哈桑继位起：酋长国或隶属卡尔马特人，至其最后见于记载（1051年）止。')] if A6 else []),
          'enwiki;' + QOMU, TAG[0] + 'S184 C135 (D6 the end)')
if A7:
    WJ_EN = ('S184 C138 (tested; S195 D7 a). The Wajihid dynasty of Sohar, possibly the Bani Sama of Tawam (al-Buraimi) named in al-Tabari for 893/4. Starts c. 926, when the coins '
             'show Yusuf ibn Wajih ruling coastal Oman (by 929 in the narrative sources). The Wajihids recognised the Qarmatians and the Abbasids in turn, fought the Ibadi imams of the '
             'interior, made Sohar the chief port of the Gulf of Oman, and attacked Basra by sea (943, 951/2). Ends c. 962, when Umar ibn Yusuf was killed by his mawla Nafi\'; '
             'anarchy followed until the Buyids made Oman a province (967). Nominal end: 965 (coins struck in Umar\'s name). ' + T_A[0] + 'the Wajihid coins (from 926/929).')
    WJ_ZH = ('S184 C138（检验；S195 D7 a）。苏哈尔之瓦吉赫王朝，或即塔巴里893/4年所载塔瓦姆（布赖米）之萨马家。以约926年为始：钱币显示优素福·本·瓦吉赫统治阿曼沿海（叙事史料作929年）。瓦吉赫家先后奉卡尔马特人与阿拔斯为宗主，'
             '与内地伊巴德伊玛目交战，使苏哈尔成为阿曼湾主要港口，并两度自海路攻巴士拉（943、951/2年）。约962年乌马尔·本·优素福为其释奴纳菲所杀而终；其后混乱，至白益王朝以阿曼为行省（967年）。'
             '名义终止：965年（以乌马尔之名打制之钱币）。' + T_A[1] + '瓦吉赫家钱币（926/929年起）。')
    WAJ = add('waj', {'evidence_tier': 'A', 'present_day_codes': 'OMN;ARE', 'name_en': 'Wajihid dynasty', 'name_zh': '瓦吉赫王朝', 'qualifier_en': '', 'qualifier_zh': '',
                      'enwiki': 'Wajihids', 'wikidata': 'Q7960710', 'founder_en': 'Yusuf ibn Wajih', 'founder_zh': '优素福·本·瓦吉赫'},
              [SP(926, 962, 'enwiki;' + SALW, WJ_EN, WJ_ZH, cert='disputed')],
              [P(926, 962, 'Wajihid Sohar', '瓦吉赫家之苏哈尔',
                 'The whole polity: from Yusuf ibn Wajih\'s first coins (c. 926): Sohar\'s trade, the Basra campaigns (943, 951/2), until Umar ibn Yusuf\'s murder (c. 962).',
                 '整个政权：自优素福·本·瓦吉赫之初铸币（约926年）起：苏哈尔之贸易，巴士拉之役（943、951/2年），至乌马尔·本·优素福遇害（约962年）止。')],
              'enwiki;' + SALW, TAG[0] + 'S184 C138 (D7 a)')

# ------------------------------------------------------------------ 1b. names
NAMES = [(UMAY, 'historiographic', 'Umayyads', '倭马亚家', '', '', 'After the ruling clan of Quraysh', '依古莱什部之执政氏族'),
         (ABB, 'historiographic', 'Abbasids', '阿拔斯家', '', '', 'After the ruling house, descended from al-Abbas', '依其王室，出自阿拔斯'),
         (QARM, 'historiographic', 'Abu Sa\'idis', '阿布·赛义德家', '', '', 'After the founder; the name the sources of Bahrayn use for the state', '依其创立者；巴林史料对其国之称'),
         (IM2, 'historiographic', 'Second Ibadi imamate', '第二伊巴德伊玛目国', '', '', 'The numbering of Omani historiography', '阿曼史学之编号')]
if A1:
    NAMES.append((RASH, 'historiographic', 'First Islamic state', '第一个伊斯兰国家', '622', '632', 'The state of Muhammad at Medina (enwiki "First Islamic state")', '穆罕默德于麦地那之国家（英文维基“First Islamic state”）'))
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. fields, spans and re-phasing of the existing polities
def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=(TAG[0] if tag else '') + en, note_zh=(TAG[1] if tag else '') + zh, drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

# The Prophet's state and the Rashidun caliphate (P00267, P00273; D1)
if A1:
    d.merge(RASH, MED, reason_en='S195 D1 a: Abu Bakr was chosen by the community at Medina, the state\'s own process (§3.2), and the caliph\'s title is no new state form (v1.19); '
            'Muhammad\'s state at Medina is the first phase of the Rashidun caliphate', reason_zh='S195 D1 a：阿布·伯克尔由麦地那社群推选，属国家自身程序（§3.2），哈里发称号非新国家形态（v1.19）；穆罕默德于麦地那之国家为正统哈里发国之首阶段', source=W)
    d.join_spans(RASH, source=W, reason='S195 D1 a: one polity from 622')
RA_EN = (('The state of Muhammad at Medina and of his successors, the Rashidun caliphs. Starts in 622, when Muhammad, invited to arbitrate between the clans of Medina, came there '
          'with his followers (the Hijra) and was accepted as its leader under the Constitution of Medina (enwiki "First Islamic state"). He fought Mecca (Badr 624, the Trench 627), '
          'took it in 630 and received the submission of most Arab tribes. After his death (632) the community at Medina chose Abu Bakr as caliph, his successor: the same state with '
          'its own process of succession (§3.2; S195 D1 a); historiography begins the Rashidun caliphate here. ' if A1 else
          'The Rashidun caliphate. Starts in 632, when the community at Medina chose Abu Bakr as caliph (successor) of Muhammad (S195 D1 b; Muhammad\'s state is P00267). ')
         + 'Abu Bakr won the Ridda wars; Umar\'s armies took Syria (the Yarmuk, 636), Iraq (al-Qadisiyya, 636) and Egypt (640–642) and broke the Sasanian empire (Nahavand, 642); '
         'Uthman\'s reign saw the conquest of Fars and Khurasan and the official recension of the Qur\'an. Uthman\'s murder (656) began the First Fitna: Ali moved to Kufa, Mu\'awiya '
         'held Syria' + (' and was proclaimed caliph there (658)' if A2 else '') + ', and the Kharijites broke away after the arbitration. Ends in 661, when Ali was assassinated '
         'and his son Hasan abdicated in favour of Mu\'awiya. ' + T_A[0] + ('the Constitution of Medina and the Qur\'an (later copies), and the Greek and Syriac chronicles of the conquests (from 634).' if A1 else
         'the Greek and Syriac records of the conquests (Doctrina Jacobi, 634; Thomas the Presbyter, 640).'))
RA_ZH = (('穆罕默德及其继承者正统哈里发于麦地那之国家。以622年为始：时穆罕默德应邀调解麦地那诸氏族之争，率追随者迁往（希吉拉），依《麦地那宪章》被奉为领袖（英文维基“First Islamic state”）。其与麦加交战（624年白德尔、627年壕沟），'
          '630年取麦加，多数阿拉伯部落归附。其卒（632年）后麦地那社群推阿布·伯克尔为哈里发（继承者）：同一国家依其自身程序继承（§3.2；S195 D1 a）；史学以正统哈里发国始于此。' if A1 else
          '正统哈里发国。以632年麦地那社群推阿布·伯克尔为穆罕默德之哈里发（继承者）为始（S195 D1 b；穆罕默德之国家为P00267）。')
         + '阿布·伯克尔胜叛教战争；欧麦尔之军取叙利亚（636年雅尔穆克）、伊拉克（636年卡迪西亚）与埃及（640—642年），破萨珊帝国（642年纳哈万德）；奥斯曼时征服法尔斯与呼罗珊，并定《古兰经》官方本。'
         '奥斯曼遇害（656年）开第一次内战：阿里移驻库法，穆阿维叶据叙利亚' + ('并于其地被拥为哈里发（658年）' if A2 else '') + '，仲裁之后哈瓦利吉派分离。661年阿里遇刺、其子哈桑让位于穆阿维叶而终。'
         + T_A[1] + ('《麦地那宪章》与《古兰经》（后世抄本），及征服时期之希腊与叙利亚编年史（634年起）。' if A1 else '征服时期之希腊与叙利亚记载（634年《雅各布训言》，640年长老托马斯）。'))
d.set_polity(RASH, enwiki='Rashidun Caliphate', wikidata='Q12490507', founder_en='Muhammad' if A1 else 'Abu Bakr', founder_zh='穆罕默德' if A1 else '阿布·伯克尔',
             present_day_codes='SAU;YEM;OMN;ARE;QAT;BHR;KWT;IRQ;SYR;JOR;ISR;PSE;LBN;EGY;LBY;IRN;AFG;TKM;AZE;ARM;GEO;TUR', source=W + ';' + BSIF)
SPN(RASH, 1, 'enwiki;' + BSIF, RA_EN, RA_ZH, start=622 if A1 else 632, end=661, start_precision='exact', end_precision='exact', certainty='certain' if not A1 else 'probable')
RA_PH = ([P(622, 632, 'Muhammad at Medina', '穆罕默德于麦地那',
            'From the Hijra (622): the Constitution of Medina, the wars with Mecca and its surrender (630), and the submission of the tribes, until Muhammad\'s death (632).',
            '自希吉拉（622年）起：《麦地那宪章》，与麦加之战及其归降（630年），诸部归附，至穆罕默德卒（632年）止。')] if A1 else []) + [
         P(632, 644, 'Abu Bakr and Umar', '阿布·伯克尔与欧麦尔',
           'From Abu Bakr\'s election (632): the Ridda wars and the conquest of Syria, Iraq, Egypt and western Iran, the diwan and the garrison cities, until Umar\'s murder (644).',
           '自阿布·伯克尔当选（632年）起：叛教战争与征服叙利亚、伊拉克、埃及及伊朗西部，迪万与驻军城，至欧麦尔遇害（644年）止。'),
         P(644, 656, 'Uthman', '奥斯曼',
           'From Uthman\'s election by the council (644): the conquest of Fars, Khurasan and Ifriqiya, the first fleet and the recension of the Qur\'an, until his murder (656).',
           '自奥斯曼经议会当选（644年）起：征服法尔斯、呼罗珊与伊弗里基叶，首支舰队与《古兰经》定本，至其遇害（656年）止。'),
         P(656, 661, 'First Fitna', '第一次内战',
           'From Uthman\'s murder (656): Ali\'s caliphate at Kufa, the battles of the Camel and Siffin, the arbitration and the Kharijites, until Ali\'s death and Hasan\'s abdication (661).',
           '自奥斯曼遇害（656年）起：阿里于库法之哈里发统治，骆驼之战与隋芬之战，仲裁与哈瓦利吉派，至阿里卒与哈桑让位（661年）止。')]
rp(RASH, RA_PH, src='enwiki;' + BSIF)
if not A1:
    ME_EN = ('The state of Muhammad at Medina (enwiki "First Islamic state"). Starts in 622, when Muhammad came to Medina with his followers (the Hijra) and was accepted as its leader '
             'under the Constitution of Medina; he fought Mecca, took it in 630 and received the submission of most Arab tribes. Ends with his death in 632; the Rashidun caliphate '
             '(P00273) follows (S195 D1 b). ' + T_A[0] + 'the Constitution of Medina and the Qur\'an (later copies).')
    ME_ZH = ('穆罕默德于麦地那之国家（英文维基“First Islamic state”）。以622年穆罕默德率追随者迁往麦地那（希吉拉）、依《麦地那宪章》被奉为领袖为始；其与麦加交战，630年取之，多数阿拉伯部落归附。632年其卒而终；'
             '正统哈里发国（P00273）继之（S195 D1 b）。' + T_A[1] + '《麦地那宪章》与《古兰经》（后世抄本）。')
    d.set_polity(MED, enwiki='First Islamic state', wikidata='Q76821846', present_day_codes='SAU', source=W)
    SPN(MED, 1, W, ME_EN, ME_ZH, start=622, end=632, start_precision='exact', end_precision='exact', certainty='probable')
    rp(MED, [P(622, 632, 'Muhammad at Medina', '穆罕默德于麦地那',
               'The whole polity: from the Hijra (622): the Constitution of Medina, the wars with Mecca and its surrender (630), until Muhammad\'s death (632).',
               '整个政权：自希吉拉（622年）起：《麦地那宪章》，与麦加之战及其归降（630年），至穆罕默德卒（632年）止。')])

# Umayyad Caliphate (P00286; D2)
UM_EN = ('The caliphate of the Umayyad clan of Quraysh, with its capital at Damascus. ' + (
         'Starts in 658, when, after the arbitration of Adhruh, the Syrians swore allegiance to Mu\'awiya, governor of Syria, as caliph (April/May 658) and his ally Amr ibn al-As took '
         'Egypt from Ali\'s governor: a rival caliphate with its own army and revenue (Britannica: proclaimed caliph in May 658; S195 D2 a). After Ali\'s death Hasan abdicated (661, '
         '"the year of unity") and Mu\'awiya was acknowledged throughout the caliphate. ' if A2 else
         'Starts in 661, when Hasan abdicated and Mu\'awiya, governor of Syria, was acknowledged as caliph throughout the caliphate ("the year of unity"; S195 D2 b). Nominal start: '
         '658 (the Syrians\' oath of allegiance to Mu\'awiya as caliph after the arbitration). ')
         + 'Mu\'awiya made the succession hereditary (Yazid I). The Second Fitna (683–692): after Mu\'awiya II\'s death the Umayyads kept only part of Syria; Marwan I of the Marwanid '
         'branch was elected at Jabiya (684), and Abd al-Malik reunited the caliphate (692), arabised the administration and struck the first Islamic coins (696–697). Under al-Walid I '
         'the armies reached Spain, Sindh and Transoxiana; Hisham\'s reign saw the defeats on the frontiers and the Berber revolt (740). After al-Walid II\'s murder (744) the Third Fitna '
         'and the Abbasid revolution in Khurasan (747) followed. Ends in 750, when the Abbasids defeated Marwan II at the Zab; Umayyad rule continued in al-Andalus (P00316). '
         + T_A[0] + 'the Greek inscription of Mu\'awiya at Hammat Gader (662/3) and the dated papyri and coins.')
UM_ZH = ('古莱什部倭马亚氏族之哈里发国，都大马士革。' + (
         '以658年为始：时阿兹鲁赫仲裁之后，叙利亚人向叙利亚总督穆阿维叶宣誓奉其为哈里发（658年4/5月），其盟友阿慕尔·本·阿斯自阿里之总督手中取埃及：拥有自身军队与税收之对立哈里发国（不列颠百科：658年5月被拥为哈里发；S195 D2 a）。'
         '阿里卒后哈桑让位（661年，“统一之年”），穆阿维叶为全哈里发国所承认。' if A2 else
         '以661年哈桑让位、叙利亚总督穆阿维叶为全哈里发国所承认为始（“统一之年”；S195 D2 b）。名义起始：658年（仲裁后叙利亚人向穆阿维叶宣誓奉其为哈里发）。')
         + '穆阿维叶使继承世袭化（雅兹德一世）。第二次内战（683—692年）：穆阿维叶二世卒后倭马亚仅存叙利亚一部；马尔万家之马尔万一世于贾比亚被推举（684年），阿卜杜勒·马利克重新统一哈里发国（692年），'
         '使行政阿拉伯化并铸首批伊斯兰钱币（696—697年）。瓦利德一世时大军抵西班牙、信德与河中；希沙姆时边境屡败，柏柏尔起事（740年）。瓦利德二世遇害（744年）后第三次内战与呼罗珊阿拔斯革命（747年）继起。'
         '750年阿拔斯家于大扎卜河败马尔万二世而终；倭马亚之统治于安达卢斯延续（P00316）。' + T_A[1] + '哈马特加德尔之穆阿维叶希腊文铭文（662/3年）与纪年纸草及钱币。')
d.set_polity(UMAY, enwiki='Umayyad Caliphate', wikidata='Q8575586', present_day_codes='SYR;LBN;JOR;ISR;PSE;IRQ;SAU;YEM;OMN;ARE;QAT;BHR;KWT;EGY;LBY;TUN;DZA;MAR;ESP;PRT;IRN;AFG;PAK;TKM;UZB;TJK;AZE;ARM;GEO;TUR', source=W + ';' + BSIF)
SPN(UMAY, 1, 'enwiki;' + BSIF, UM_EN, UM_ZH, start=UM_START, end=750, start_precision='exact', end_precision='exact', certainty='probable')
UM_PH = [P(UM_START, 683, 'Sufyanid caliphate', '苏富扬家哈里发国',
           ('From the Syrians\' oath to Mu\'awiya (658): the rival caliphate during the First Fitna, the year of unity (661), ' if A2 else 'From the year of unity (661): ')
           + 'Mu\'awiya\'s rule through the Syrian tribes, the sieges of Constantinople and Yazid I\'s succession, until Yazid I\'s death (683).',
           ('自叙利亚人向穆阿维叶宣誓（658年）起：第一次内战中之对立哈里发国，统一之年（661年），' if A2 else '自统一之年（661年）起：') + '穆阿维叶倚叙利亚诸部统治，围攻君士坦丁堡与雅兹德一世继位，至雅兹德一世卒（683年）止。'),
         P(683, 692, 'Second Fitna', '第二次内战',
           'From Yazid I\'s death (683): Mu\'awiya II, Ibn al-Zubayr\'s caliphate, Marwan I\'s election at Jabiya and Marj Rahit (684), until Abd al-Malik\'s victory at Mecca (692).',
           '自雅兹德一世卒（683年）起：穆阿维叶二世，伊本·祖拜尔之哈里发国，马尔万一世于贾比亚当选与马尔吉拉希特之战（684年），至阿卜杜勒·马利克于麦加获胜（692年）止。'),
         P(692, 724, 'Abd al-Malik to Yazid II', '阿卜杜勒·马利克至雅兹德二世',
           'From the end of the Second Fitna (692): the Dome of the Rock, Arabic administration and coinage, the conquests of Spain, Sindh and Transoxiana, until Hisham\'s accession (724).',
           '自第二次内战结束（692年）起：圆顶清真寺，阿拉伯语行政与钱币，征服西班牙、信德与河中，至希沙姆即位（724年）止。'),
         P(724, 744, 'Reign of Hisham', '希沙姆时期',
           'From Hisham\'s accession (724): frontier defeats in Transoxiana, Gaul and Khazaria, the Berber revolt (740) and fiscal centralisation, until al-Walid II\'s murder (744).',
           '自希沙姆即位（724年）起：河中、高卢与可萨边境之败，柏柏尔起事（740年）与财政集中，至瓦利德二世遇害（744年）止。'),
         P(744, 750, 'Third Fitna and the Abbasid revolution', '第三次内战与阿拔斯革命',
           'From the murder of al-Walid II (744): Yazid III, Marwan II at Harran, the Kharijite risings and Abu Muslim\'s revolt in Khurasan (747), until the Zab (750).',
           '自瓦利德二世遇害（744年）起：雅兹德三世，马尔万二世于哈兰，哈瓦利吉起事与呼罗珊阿布·穆斯林之乱（747年），至扎卜河之战（750年）止。')]
rp(UMAY, UM_PH, src='enwiki;' + BSIF)

# Abbasid Caliphate (P00313); the anchor phase P00313-02 (rubric #10, 810–861) is kept as 809–861
AB_EN = ('The caliphate of the Abbasid house, descended from Muhammad\'s uncle al-Abbas. Starts in 750, when the Khurasani army of the revolution defeated Marwan II at the Zab and '
         'al-Saffah, proclaimed at Kufa (749), became caliph (Britannica). Al-Mansur founded Baghdad (762); Harun al-Rashid\'s death led to the war of his sons (811–813) and '
         'al-Ma\'mun\'s return to Baghdad (819); al-Mu\'tasim built Samarra for his Turkic guard (836). After al-Mutawakkil\'s murder (861) four caliphs rose and fell in the Anarchy '
         'at Samarra; al-Muwaffaq ruled for his brother al-Mu\'tamid and crushed the Zanj (883); al-Mu\'tadid moved back to Baghdad (892). Provinces broke away (Tahirids, Saffarids, '
         'Samanids, Tulunids), the Qarmatians sacked Mecca (930), and from 936 the amirs al-umara governed in the caliph\'s name. Ends in 945, when the Buyid Mu\'izz al-Dawla took '
         'Baghdad (he entered it in December 945 or on 17 January 946) and deposed al-Mustakfi. Nominal end: 1152 (the caliphs kept their title and religious authority under the Buyids '
         'and the Seljuks until al-Muqtafi\'s restoration, P01402). ' + T_A[0] + 'the dated coins and papyri of al-Saffah (from 750).')
AB_ZH = ('阿拔斯家之哈里发国，出自穆罕默德之叔阿拔斯。以750年为始：时革命之呼罗珊军于扎卜河败马尔万二世，于库法被拥立（749年）之萨法赫成为哈里发（不列颠百科）。曼苏尔建巴格达（762年）；哈伦·拉希德卒后诸子相争（811—813年），'
         '马蒙返巴格达（819年）；穆阿台西姆为其突厥禁军建萨迈拉（836年）。穆塔瓦基勒遇害（861年）后萨迈拉无政府时期四位哈里发相继废立；穆瓦法格为其兄穆阿台米德执政，平赞吉之乱（883年）；穆阿台迪德迁回巴格达（892年）。'
         '诸省分离（塔希尔、萨法尔、萨曼、图伦），卡尔马特人劫掠麦加（930年），936年起大埃米尔以哈里发之名执政。945年白益家穆仪兹·道拉取巴格达（945年12月或946年1月17日入城）并废穆斯塔克菲而终。'
         '名义终止：1152年（哈里发于白益与塞尔柱治下保有称号与宗教权威，至穆克塔菲复国，P01402）。' + T_A[1] + '萨法赫之纪年钱币与纸草（750年起）。')
d.set_polity(ABB, enwiki='Abbasid Caliphate', wikidata='Q12536', present_day_codes='IRQ;IRN;SYR;LBN;JOR;ISR;PSE;SAU;YEM;OMN;ARE;QAT;BHR;KWT;EGY;LBY;TUN;DZA;AFG;PAK;TKM;UZB;TJK;AZE;ARM;GEO;TUR', source=W + ';' + BABB)
SPN(ABB, 1, 'enwiki;' + BABB, AB_EN, AB_ZH, start=750, end=945, start_precision='exact', end_precision='exact', certainty='certain')
AB_PH = [P(750, 786, 'Al-Saffah to al-Hadi', '萨法赫至哈迪',
           'From the victory at the Zab (750): the purge of the Umayyads, the founding of Baghdad (762) and the vizierate of the Barmakids\' forerunners, until Harun al-Rashid\'s accession (786).',
           '自扎卜河之胜（750年）起：清除倭马亚家，建巴格达（762年），至哈伦·拉希德即位（786年）止。'),
         P(786, 809, 'Harun al-Rashid', '哈伦·拉希德',
           'From Harun al-Rashid\'s accession (786): the Barmakid viziers to their fall (803), the wars with Byzantium and the division of the succession, until his death (809).',
           '自哈伦·拉希德即位（786年）起：巴尔马克家维齐尔至其倒台（803年），对拜占庭之战与继承之分配，至其卒（809年）止。'),
         P(809, 861, 'Al-Amin to al-Mutawakkil', '阿明至穆塔瓦基勒',
           'From al-Amin\'s accession (809): the Fourth Fitna, al-Ma\'mun\'s House of Wisdom and the mihna, Samarra and the Turkic guard, until al-Mutawakkil\'s murder (861).',
           '自阿明即位（809年）起：第四次内战，马蒙之智慧宫与米哈奈，萨迈拉与突厥禁军，至穆塔瓦基勒遇害（861年）止。'),
         P(861, 870, 'Anarchy at Samarra', '萨迈拉无政府时期',
           'From al-Mutawakkil\'s murder (861): the Turkic generals made and unmade four caliphs and tax collection lapsed, until al-Mu\'tamid\'s accession (870).',
           '自穆塔瓦基勒遇害（861年）起：突厥将领废立四位哈里发，税收废弛，至穆阿台米德即位（870年）止。'),
         P(870, 892, 'Al-Mu\'tamid and al-Muwaffaq', '穆阿台米德与穆瓦法格',
           'From al-Mu\'tamid\'s accession (870): his brother al-Muwaffaq\'s regency, the Zanj war (to 883), the Saffarids and the Tulunids, until al-Mu\'tadid\'s accession (892).',
           '自穆阿台米德即位（870年）起：其弟穆瓦法格摄政，赞吉之战（至883年），萨法尔与图伦，至穆阿台迪德即位（892年）止。'),
         P(892, 908, 'Al-Mu\'tadid and al-Muktafi', '穆阿台迪德与穆克塔菲',
           'From al-Mu\'tadid\'s accession (892): the return to Baghdad, the recovery of Jazira, Syria and Egypt (905), until al-Muktafi\'s death (908).',
           '自穆阿台迪德即位（892年）起：迁回巴格达，收复贾兹拉、叙利亚与埃及（905年），至穆克塔菲卒（908年）止。'),
         P(908, 936, 'Al-Muqtadir to al-Radi', '穆克台迪尔至拉迪',
           'From al-Muqtadir\'s accession (908): the vizier factions, Mu\'nis al-Muzaffar, the Qarmatian invasions and the sack of Mecca (930), until the first amir al-umara (936).',
           '自穆克台迪尔即位（908年）起：维齐尔派系，穆尼斯·穆扎法尔，卡尔马特人入侵与劫掠麦加（930年），至首任大埃米尔（936年）止。'),
         P(936, 945, 'The amirs al-umara', '大埃米尔时期',
           'Short phase: from Ibn Ra\'iq\'s appointment as amir al-umara (936), who took over the government from the caliph, and his successors Bajkam and Tuzun, until the Buyid conquest (945).',
           '短阶段：自伊本·拉伊格受任大埃米尔（936年）、自哈里发手中接掌政府起，及其继任者巴吉卡姆与图尊，至白益征服（945年）止。')]
rp(ABB, AB_PH, src='enwiki;' + BABB)
assert 'P00313-02' in PH[ABB], PH[ABB]

# Restored Abbasid Caliphate (P01402)
AR_EN = ('The Abbasid caliphate restored as a state in Iraq. Starts in 1152, when after Sultan Mas\'ud\'s death (October 1152) al-Muqtafi (caliph from 1136), with his own army, '
         'took Wasit and al-Hilla and expelled the Seljuk Turks from Iraq; the failed Seljuk siege of Baghdad (1157) confirmed it (alternative dates 1157; enwiki infobox 1165). '
         'Restored after more than two centuries: a new polity (§3.3). Al-Nasir (1180–1225) extended caliphal rule into Khuzestan and western Iran after the fall of the Seljuks '
         'of Iraq (1194) and reorganised the futuwwa orders; al-Mustansir founded the Mustansiriya (1234). Ends in 1258, when Hulagu\'s Mongol army sacked Baghdad and put '
         'al-Musta\'sim to death. Nominal end: 1517 (the Abbasid shadow caliphs at Cairo under the Mamluks, 1261–1517). ' + T_A[0] + 'the dated coins and chronicles of al-Muqtafi\'s reign.')
AR_ZH = ('阿拔斯哈里发国于伊拉克复为国家。以1152年为始：时苏丹马斯乌德卒（1152年10月）后，穆克塔菲（1136年起为哈里发）以自身军队取瓦西特与希拉，逐塞尔柱突厥人出伊拉克；1157年塞尔柱围巴格达不克，确认其独立'
         '（他说1157年；英文维基信息框作1165年）。两百余年后复国：新政权（§3.3）。纳西尔（1180—1225年）于伊拉克塞尔柱灭亡（1194年）后将哈里发统治扩至胡齐斯坦与伊朗西部，并整顿富图瓦团；穆斯坦绥尔建穆斯坦绥里耶学院（1234年）。'
         '1258年旭烈兀之蒙古军劫掠巴格达、处死穆斯台绥姆而终。名义终止：1517年（马穆鲁克治下开罗之阿拔斯傀儡哈里发，1261—1517年）。' + T_A[1] + '穆克塔菲时期之纪年钱币与编年史。')
d.set_polity(ABR, enwiki='Abbasid Caliphate', present_day_codes='IRQ;IRN', source=W)
SPN(ABR, 1, 'enwiki;' + METM, AR_EN, AR_ZH, start=1152, end=1258, start_precision='exact', end_precision='exact', certainty='disputed')
rp(ABR, [P(1152, 1180, 'Al-Muqtafi to al-Mustadi', '穆克塔菲至穆斯塔迪',
           'From the expulsion of the Seljuks (1152): the caliph\'s own army, the Seljuk siege of Baghdad (1157) and caliphal rule over central Iraq, until al-Nasir\'s accession (1180).',
           '自逐塞尔柱人（1152年）起：哈里发自有之军队，塞尔柱围巴格达（1157年）与哈里发统治伊拉克中部，至纳西尔即位（1180年）止。'),
         P(1180, 1225, 'Reign of al-Nasir', '纳西尔时期',
           'From al-Nasir\'s accession (1180): the end of the Seljuks of Iraq (1194), Khuzestan and the futuwwa, the rivalry with the Khwarazmshahs, until his death (1225).',
           '自纳西尔即位（1180年）起：伊拉克塞尔柱之灭（1194年），胡齐斯坦与富图瓦，与花剌子模沙之争，至其卒（1225年）止。'),
         P(1225, 1258, 'Al-Zahir to al-Musta\'sim', '扎希尔至穆斯台绥姆',
           'From al-Zahir\'s accession (1225): al-Mustansir and the Mustansiriya, the Mongol threat, until the sack of Baghdad (1258).',
           '自扎希尔即位（1225年）起：穆斯坦绥尔与穆斯坦绥里耶学院，蒙古之威胁，至巴格达之劫（1258年）止。')], src='enwiki;' + METM)

# Ziyadid dynasty (P00330; D4)
ZI_EN = ('The Ziyadid dynasty of Zabid in the Tihama, descended from Ziyad ibn Abihi. ' + (
         'Starts in 866, when after al-Musta\'in\'s violent end Ibrahim ibn Muhammad kept the tax revenues for himself and adopted royal trappings while still reciting the khutba for '
         'the Abbasids (S195 D4 a; Cliopatria also starts in 866). Nominal start: 819 (Muhammad ibn Ziyad, sent by al-Ma\'mun with Khurasani troops, won the Tihama and founded Zabid '
         'as the caliph\'s amir; Britannica dates the dynasty 819–1018). ' if A4 else
         'Starts in 819, when Muhammad ibn Ziyad, sent by al-Ma\'mun with Khurasani troops, won the Tihama and was appointed amir of Yemen; he founded Zabid (Britannica: 819–1018; '
         'S195 D4 b). His son Ibrahim kept the revenues and adopted royal trappings from 866. ')
         + 'The Yu\'firids took the highlands (847); the Qarmatians sacked Zabid (904). Abu\'l-Jaysh Ishaq\'s long reign (904–981) was a revival, with revenues of a million dinars '
         'in 976. After 981 mamluk regents held power (al-Husayn ibn Salama to 1012, then the eunuch Marjan). Ends in 1018, when the last Ziyadid was murdered and the Abyssinian '
         'slave Nafis took the royal titles; Najah founded the Najahid dynasty (1022). Kay\'s chronology (enwiki) is used; Bosworth\'s differs for 896–911. ' + T_A[0] + 'the Ziyadid dinars of Zabid.')
ZI_ZH = ('帖哈麦宰比德之齐亚德王朝，出自齐亚德·本·阿比希。' + (
         '以866年为始：时穆斯台因横死之后，易卜拉欣·本·穆罕默德自留税收、用王者仪仗，仍以阿拔斯之名诵呼图白（S195 D4 a；Cliopatria亦始于866年）。名义起始：819年（穆罕默德·本·齐亚德受马蒙之命率呼罗珊军取帖哈麦，'
         '以哈里发之埃米尔身份建宰比德；不列颠百科作819—1018年）。' if A4 else
         '以819年为始：时穆罕默德·本·齐亚德受马蒙之命率呼罗珊军取帖哈麦，受任也门埃米尔；其建宰比德（不列颠百科：819—1018年；S195 D4 b）。其子易卜拉欣自866年起自留税收、用王者仪仗。')
         + '尤菲尔家取山区（847年）；卡尔马特人劫掠宰比德（904年）。阿布勒·贾伊什·伊斯哈格长久在位（904—981年）为中兴，976年岁入百万第纳尔。981年后马穆鲁克摄政执政（侯赛因·本·萨拉马至1012年，其后宦官马尔詹）。'
         '1018年末代齐亚德君主遇害、阿比西尼亚奴隶纳菲斯称王而终；纳贾赫建纳贾赫王朝（1022年）。采凯伊之年代（英文维基）；博斯沃思于896—911年有异。' + T_A[1] + '宰比德之齐亚德家第纳尔。')
d.set_polity(ZIY, enwiki='Ziyadid dynasty', wikidata='Q207017', founder_en='Ibrahim ibn Muhammad' if A4 else 'Muhammad ibn Ziyad', founder_zh='易卜拉欣·本·穆罕默德' if A4 else '穆罕默德·本·齐亚德',
             present_day_codes='YEM;SAU', source=W + ';' + BZIY)
SPN(ZIY, 1, 'enwiki;' + BZIY, ZI_EN, ZI_ZH, start=ZI_START, end=1018, start_precision='exact', end_precision='exact', certainty='probable')
rp(ZIY, ([] if A4 else [P(819, 866, 'Muhammad ibn Ziyad and the Abbasid amirate', '穆罕默德·本·齐亚德与阿拔斯之埃米尔职',
                           'From Muhammad ibn Ziyad\'s conquest of the Tihama (819): Zabid founded as the caliph\'s amirate, until Ibrahim kept the revenues (866).',
                           '自穆罕默德·本·齐亚德取帖哈麦（819年）起：以哈里发埃米尔辖地建宰比德，至易卜拉欣自留税收（866年）止。')]) + [
         P(866, 981, 'Ibrahim ibn Muhammad to Abu\'l-Jaysh', '易卜拉欣·本·穆罕默德至阿布勒·贾伊什',
           ('From Ibrahim\'s retention of the revenues (866): ' if A4 else 'From Ibrahim\'s retention of the revenues (866): ') + 'the loss of the highlands, the Qarmatian sack of Zabid (904) and Abu\'l-Jaysh\'s revival, until his death (981).',
           '自易卜拉欣自留税收（866年）起：失山区，卡尔马特人劫掠宰比德（904年）与阿布勒·贾伊什之中兴，至其卒（981年）止。'),
         P(981, 1018, 'The mamluk regents', '马穆鲁克摄政时期',
           'From Abu\'l-Jaysh\'s death (981): the Ziyadids as figureheads under al-Husayn ibn Salama and Marjan, the Yu\'firid sack of Zabid (989), until the last Ziyadid\'s murder (1018).',
           '自阿布勒·贾伊什卒（981年）起：齐亚德家为侯赛因·本·萨拉马与马尔詹之傀儡，尤菲尔家劫掠宰比德（989年），至末代齐亚德君主遇害（1018年）止。')], src='enwiki;' + BZIY)

# Qarmatians (P00370)
QA_EN = ('The Qarmatian state of Bahrayn (eastern Arabia), founded by the Isma\'ili missionary Abu Sa\'id al-Jannabi of Jannaba in Fars. Starts in 899, when his Bedouin following had '
         'brought most of Bahrayn under submission (Iranica) and he took Hajar and al-Ahsa, which he made his capital; in the split of 899 the Qarmatians rejected the Fatimid claim. '
         'Abu Tahir ousted his elder brother Sa\'id (923), raided Iraq, nearly took Baghdad (927), sacked Mecca and carried off the Black Stone (930); for decades the Qarmatians took '
         'tribute from Baghdad and the pilgrims. From 944 Abu Tahir\'s brothers ruled jointly; after Abu Ya\'qub Yusuf\'s death (977) six grandsons of Abu Sa\'id ruled together '
         '(al-sada al-ru\'asa), while al-Hasan al-A\'sam commanded the army. The state shrank to the oases after its defeats (974, 976) and the loss of the islands (1058). Ends in 1077, '
         'when Abdallah ibn Ali al-Uyuni, with Seljuk help, took al-Ahsa after a long siege. ' + T_A[0] + 'al-Tabari (Abu Sa\'id\'s conquests, 899–900).')
QA_ZH = ('巴林（阿拉伯东部）之卡尔马特国，由法尔斯贾纳巴之伊斯玛仪派宣教师阿布·赛义德·贾纳比所建。以899年为始：时其贝都因追随者已使巴林大部归附（伊朗百科全书），其取哈杰尔与哈萨并以之为都；899年分裂中卡尔马特派拒法蒂玛之主张。'
         '阿布·塔希尔逐其兄赛义德（923年），侵伊拉克，几取巴格达（927年），劫掠麦加并携走黑石（930年）；数十年间卡尔马特人向巴格达与朝觐者征贡。944年起阿布·塔希尔诸兄弟共治；阿布·亚古卜·优素福卒（977年）后阿布·赛义德之六孙共治'
         '（诸领袖），哈桑·阿萨姆统军。屡败（974、976年）与失诸岛（1058年）后国土缩至绿洲。1077年阿卜杜拉·本·阿里·乌尤尼借塞尔柱之助久围后取哈萨而终。' + T_A[1] + '塔巴里（阿布·赛义德之征服，899—900年）。')
d.set_polity(QARM, enwiki='Qarmatians', wikidata='Q138803', present_day_codes='SAU;BHR;QAT;KWT;ARE', source=W + ';' + IRCA)
SPN(QARM, 1, 'enwiki;' + IRCA, QA_EN, QA_ZH, start=899, end=1077, start_precision='exact', end_precision='exact', certainty='probable')
rp(QARM, [P(899, 923, 'Abu Sa\'id and Sa\'id', '阿布·赛义德与赛义德',
            'From the conquest of Hajar and al-Ahsa (899): the state of Abu Sa\'id, the break with the Fatimids and the raids on the pilgrim routes, until Abu Tahir ousted Sa\'id (923).',
            '自取哈杰尔与哈萨（899年）起：阿布·赛义德之国，与法蒂玛决裂，劫掠朝觐路线，至阿布·塔希尔逐赛义德（923年）止。'),
          P(923, 977, 'Abu Tahir and his brothers', '阿布·塔希尔及其兄弟',
            'From Abu Tahir\'s seizure of power (923): the invasions of Iraq, the sack of Mecca (930), the tribute of Baghdad and the joint rule of his brothers, until Abu Ya\'qub Yusuf\'s death (977).',
            '自阿布·塔希尔掌权（923年）起：侵伊拉克，劫掠麦加（930年），巴格达之贡与诸兄弟共治，至阿布·亚古卜·优素福卒（977年）止。'),
          P(977, 1077, 'Council of the six sayyids', '六领袖共治时期',
            'From the joint rule of six grandsons of Abu Sa\'id (977): the loss of tribute, the islands (1058) and the coast, until the Uyunid conquest of al-Ahsa (1077).',
            '自阿布·赛义德六孙共治（977年）起：失贡赋，失诸岛（1058年）与海岸，至乌尤尼家取哈萨（1077年）止。')], src='enwiki;' + IRCA)

# ------------------------------------------------------------------ 3. RULERS
USED, DROP = set(), set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title='title.caliph', role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='',
      src=W, lst=('enwiki', '英文维基')):
    if e == '' and s != '':
        ep = 'unknown'
    if s == '' and e != '':
        sp = 'unknown'
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp, end_precision=ep,
             is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid, row(rid)['polity_id'])
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def FL(pid, en, zh, y, x_en='', x_zh='', cert='disputed', src=W, alt_en='', alt_zh='', rid=None, title='title.king', role='monarch', y2=None, lst=('enwiki', '英文维基')):
    return R(pid, rid, en, zh, y, y if y2 is None else y2, sp='floruit', ep='floruit', cert=cert, x_en=x_en, x_zh=x_zh, src=src, alt_en=alt_en, alt_zh=alt_zh, title=title, role=role, lst=lst)
def DEL(rid, why):
    d.delete_ruler(rid, reason=why, source=W); DROP.add(rid)
CA, AM, IM, ER, RC = 'title.caliph', 'title.amir_aimier', 'title.imam', 'effective_ruler', 'rival_claimant'
LC = ('enwiki "List of caliphs"', '英文维基“哈里发列表”')

# --- the Prophet and the Rashidun (enwiki "List of caliphs", "Hasan ibn Ali")
R(RASH if A1 else MED, 'R004830', 'Muhammad', '穆罕默德', 622, 632, 'title.prophet', cert='certain', lst=('enwiki "First Islamic state"', '英文维基“First Islamic state”'),
  x_en='leader of Medina from the Hijra (September 622) to his death (8 June 632)', x_zh='自希吉拉（622年9月）至其卒（632年6月8日）为麦地那之领袖')
for rid, en, zh, s, e, xe, xz in [('R004891', 'Abu Bakr', '阿布·伯克尔', 632, 634, '8 June 632 – 23 August 634', '632年6月8日—634年8月23日'),
                                  ('R004892', 'Umar', '欧麦尔', 634, 644, '23 August 634 – 6 November 644; styled amir al-mu\'minin', '634年8月23日—644年11月6日；称信士的长官'),
                                  ('R004893', 'Uthman', '奥斯曼', 644, 656, '6 November 644 – 17 June 656; murdered', '644年11月6日—656年6月17日；遇害'),
                                  ('R004894', 'Ali', '阿里', 656, 661, '17 June 656 – 28 January 661; assassinated at Kufa', '656年6月17日—661年1月28日；于库法遇刺')]:
    R(RASH, rid, en, zh, s, e, cert='certain', lst=LC, x_en=xe, x_zh=xz)
R(RASH, 'R004895', 'Hasan ibn Ali', '哈桑·本·阿里', 661, 661, cert='certain', lst=('enwiki "Hasan ibn Ali"', '英文维基“哈桑·本·阿里”'),
  x_en='acclaimed at Kufa after Ali\'s death (January 661); abdicated in favour of Mu\'awiya (August 661); not counted in enwiki\'s list of caliphs', x_zh='阿里卒后于库法被拥立（661年1月）；让位于穆阿维叶（661年8月）；英文维基哈里发列表不计')

# --- Umayyads (enwiki "List of caliphs")
R(UMAY, 'R005063', 'Mu\'awiya I', '穆阿维叶一世', UM_START, 680, cert='certain', src='enwiki;' + BSIF, lst=LC,
  x_en=('caliph to the Syrians from April/May 658 (Britannica: May 658); acknowledged everywhere from 28 July 661; died 27 April 680' if A2 else '28 July 661 – 27 April 680; caliph to the Syrians from 658'),
  x_zh=('658年4/5月起为叙利亚人之哈里发（不列颠百科：658年5月）；661年7月28日起普遍承认；680年4月27日卒' if A2 else '661年7月28日—680年4月27日；658年起为叙利亚人之哈里发'))
for rid, en, zh, s, e, xe, xz in [
        ('R005064', 'Yazid I', '雅兹德一世', 680, 683, '27 April 680 – 11 November 683', '680年4月27日—683年11月11日'),
        ('R005065', 'Mu\'awiya II', '穆阿维叶二世', 683, 684, '11 November 683 – June 684', '683年11月11日—684年6月'),
        ('R005066', 'Marwan I', '马尔万一世', 684, 685, 'June 684 (elected at Jabiya) – 12 April 685; first of the Marwanid branch', '684年6月（贾比亚当选）—685年4月12日；马尔万支之首'),
        ('R005067', 'Abd al-Malik', '阿卜杜勒·马利克', 685, 705, '12 April 685 – 8 October 705', '685年4月12日—705年10月8日'),
        ('R005068', 'Al-Walid I', '瓦利德一世', 705, 715, '8 October 705 – 23 February 715', '705年10月8日—715年2月23日'),
        ('R005069', 'Sulayman', '苏莱曼', 715, 717, '23 February 715 – 22 September 717', '715年2月23日—717年9月22日'),
        ('R005070', 'Umar II', '欧麦尔二世', 717, 720, '22 September 717 – 4 February 720', '717年9月22日—720年2月4日'),
        ('R005071', 'Yazid II', '雅兹德二世', 720, 724, '4 February 720 – 26 January 724', '720年2月4日—724年1月26日'),
        ('R005072', 'Hisham', '希沙姆', 724, 743, '26 January 724 – 6 February 743', '724年1月26日—743年2月6日'),
        ('R005073', 'Al-Walid II', '瓦利德二世', 743, 744, '6 February 743 – 17 April 744; murdered', '743年2月6日—744年4月17日；遇害'),
        ('R005074', 'Yazid III', '雅兹德三世', 744, 744, '17 April – 4 October 744', '744年4月17日—10月4日'),
        ('R005075', 'Ibrahim ibn al-Walid', '易卜拉欣·本·瓦利德', 744, 744, '4 October – 4 December 744 (about two months)', '744年10月4日—12月4日（约两月）'),
        ('R005076', 'Marwan II', '马尔万二世', 744, 750, '4 December 744 – 25 January 750 (the Zab); killed in Egypt, August 750', '744年12月4日—750年1月25日（扎卜河）；750年8月于埃及被杀')]:
    R(UMAY, rid, en, zh, s, e, cert='certain', lst=LC, x_en=xe, x_zh=xz)

# --- Zubayrids and the Najdat (D3 a)
if A3:
    R(ZUB, None, 'Abd Allah ibn al-Zubayr', '阿卜杜拉·本·祖拜尔', 683, 692, cert='certain', src='enwiki;' + BZUB, lst=('enwiki "Abd Allah ibn al-Zubayr"', '英文维基“阿卜杜拉·本·祖拜尔”'),
      x_en='proclaimed caliph at Mecca after Yazid I\'s death (683); killed in the siege of Mecca (October/November 692)', x_zh='雅兹德一世卒后于麦加称哈里发（683年）；于麦加之围中战死（692年10/11月）')
    LN = ('enwiki "Najda ibn Amir al-Hanafi", "Al-Yamama"', '英文维基“纳吉达·本·阿米尔·哈奈菲”、“叶麻麦”')
    R(NAJ, None, 'Najda ibn Amir al-Hanafi', '纳吉达·本·阿米尔·哈奈菲', 685, 691, 'title.amir_al_muminin', sp='circa', ep='circa', lst=LN,
      x_en='elected by the Kharijites of al-Yamama (685); killed by his partisans (691/2); called commander of the faithful by his followers', x_zh='为叶麻麦哈瓦利吉派所推（685年）；为其党人所杀（691/2年）；其追随者称之为信士的长官')
    R(NAJ, None, 'Abu Fudayk', '阿布·福代克', 691, 693, 'title.amir_al_muminin', sp='circa', ep='circa', lst=LN,
      x_en='Najda\'s deputy and murderer; defeated one Umayyad expedition; killed by a second (692 or 693)', x_zh='纳吉达之副手及弑者；败倭马亚一次远征；为第二次远征所杀（692或693年）')

# --- Abbasids (enwiki "List of caliphs"; "Amir al-umara")
AB = [('R005665', 'Al-Saffah', '萨法赫', 750, 754, '750 (proclaimed at Kufa in 749) – 8 June 754', '750年（749年于库法被拥立）—754年6月8日'),
      ('R005666', 'Al-Mansur', '曼苏尔', 754, 775, '10 June 754 – October 775', '754年6月10日—775年10月'),
      ('R005667', 'Al-Mahdi', '迈赫迪', 775, 785, 'October 775 – August 785', '775年10月—785年8月'),
      ('R005668', 'Al-Hadi', '哈迪', 785, 786, 'August 785 – 14 September 786', '785年8月—786年9月14日'),
      ('R005669', 'Harun al-Rashid', '哈伦·拉希德', 786, 809, '14 September 786 – 24 March 809', '786年9月14日—809年3月24日'),
      ('R005670', 'Al-Amin', '阿明', 809, 813, '24 March 809 – 25 September 813; killed in the civil war', '809年3月24日—813年9月25日；死于内战'),
      ('R005671', 'Al-Ma\'mun', '马蒙', 813, 833, '25 September 813 – 9 August 833', '813年9月25日—833年8月9日'),
      ('R005672', 'Al-Mu\'tasim', '穆阿台西姆', 833, 842, '9 August 833 – 5 January 842', '833年8月9日—842年1月5日'),
      ('R005673', 'Al-Wathiq', '瓦西格', 842, 847, '5 January 842 – 10 August 847', '842年1月5日—847年8月10日'),
      ('R005674', 'Al-Mutawakkil', '穆塔瓦基勒', 847, 861, '10 August 847 – 11 December 861; murdered', '847年8月10日—861年12月11日；遇害'),
      ('R005675', 'Al-Muntasir', '蒙台绥尔', 861, 862, '11 December 861 – 7 June 862', '861年12月11日—862年6月7日'),
      ('R005676', 'Al-Musta\'in', '穆斯台因', 862, 866, '8 June 862 – 24 January 866', '862年6月8日—866年1月24日'),
      ('R005677', 'Al-Mu\'tazz', '穆阿台兹', 866, 869, '25 January 866 – 13 July 869', '866年1月25日—869年7月13日'),
      ('R005678', 'Al-Muhtadi', '穆赫台迪', 869, 870, '22 July 869 – 21 June 870', '869年7月22日—870年6月21日'),
      ('R005679', 'Al-Mu\'tamid', '穆阿台米德', 870, 892, '21 June 870 – 14 October 892; power with his brother al-Muwaffaq', '870年6月21日—892年10月14日；权在其弟穆瓦法格'),
      ('R005680', 'Al-Mu\'tadid', '穆阿台迪德', 892, 902, '15 October 892 – 5 April 902', '892年10月15日—902年4月5日'),
      ('R005681', 'Al-Muktafi', '穆克塔菲', 902, 908, '5 April 902 – 13 August 908', '902年4月5日—908年8月13日'),
      ('R005682', 'Al-Muqtadir', '穆克台迪尔', 908, 932, '13 August 908 – 31 October 932; al-Qahir\'s two-day usurpation (929) and Ibn al-Mu\'tazz\'s one day (908) under a month', '908年8月13日—932年10月31日；卡希尔两日之篡（929年）与伊本·穆阿台兹一日（908年）均不足一月'),
      ('R005685', 'Al-Qahir', '卡希尔', 932, 934, '31 October 932 – 24 April 934; deposed and blinded', '932年10月31日—934年4月24日；被废并刺瞎'),
      ('R005686', 'Al-Radi', '拉迪', 934, 940, '24 April 934 – 13 December 940', '934年4月24日—940年12月13日'),
      ('R005687', 'Al-Muttaqi', '穆台基', 940, 944, '15 December 940 – 26 August 944; deposed and blinded by Tuzun', '940年12月15日—944年8月26日；为图尊所废并刺瞎'),
      ('R005688', 'Al-Mustakfi', '穆斯塔克菲', 944, 945, 'September 944 – 29 January 946 (deposed by Mu\'izz al-Dawla); clipped to the span', '944年9月—946年1月29日（为穆仪兹·道拉所废）；按存续区间截止')]
for rid, en, zh, s, e, xe, xz in AB:
    R(ABB, rid, en, zh, s, e, cert='certain', src='enwiki;' + BABB, lst=LC, x_en=xe, x_zh=xz)
DEL('R005683', 'al-Qahir\'s first, two-day caliphate (929) lasted under a month (A.3); noted on al-Muqtadir\'s row')
DEL('R005684', 'al-Muqtadir\'s reign 908–932 is one tenure (enwiki "List of caliphs"); merged into R005682')
R(ABB, None, 'Ibrahim ibn al-Mahdi', '易卜拉欣·本·迈赫迪', 817, 819, role=RC, cert='probable', lst=('enwiki "Ibrahim ibn al-Mahdi"', '英文维基“易卜拉欣·本·迈赫迪”'),
  x_en='proclaimed caliph at Baghdad against al-Ma\'mun (July 817); gave up when al-Ma\'mun approached (819)', x_zh='于巴格达称哈里发以对抗马蒙（817年7月）；马蒙临近时放弃（819年）')
R(ABB, None, 'Al-Muwaffaq', '穆瓦法格', 870, 891, 'title.regent', role=ER, cert='probable', lst=('enwiki "Al-Muwaffaq"', '英文维基“穆瓦法格”'),
  alt_en='Abu Ahmad Talha', alt_zh='阿布·艾哈迈德·塔勒哈', x_en='brother of al-Mu\'tamid; regent and commander who held the government and crushed the Zanj; died 2 June 891', x_zh='穆阿台米德之弟；执掌政府、平赞吉之乱之摄政与统帅；891年6月2日卒')
LAU = ('enwiki "Amir al-umara"', '英文维基“大埃米尔”')
for en, zh, s, e, xe, xz in [('Muhammad ibn Ra\'iq', '穆罕默德·本·拉伊格', 936, 938, 'appointed November 936; deposed by Bajkam, 9 September 938', '936年11月受任；938年9月9日为巴吉卡姆所废'),
                             ('Bajkam', '巴吉卡姆', 938, 941, '13 September 938 – 21 April 941 (killed by Kurdish brigands)', '938年9月13日—941年4月21日（为库尔德盗匪所杀）'),
                             ('Kurankij', '库兰基吉', 941, 941, '1 July – 16 September 941', '941年7月1日—9月16日'),
                             ('Muhammad ibn Ra\'iq', '穆罕默德·本·拉伊格', 941, 942, 'second tenure, September 941 – 13 February 942 (murdered by the Hamdanids)', '第二任，941年9月—942年2月13日（为哈姆丹家所杀）'),
                             ('Nasir al-Dawla', '纳西尔·道拉', 942, 943, '18 February 942 – 11 May 943; the Hamdanid ruler of Mosul', '942年2月18日—943年5月11日；摩苏尔之哈姆丹家统治者'),
                             ('Tuzun', '图尊', 943, 945, 'May 943 – August/September 945 (died)', '943年5月—945年8/9月（卒）'),
                             ('Muhammad ibn Shirzad', '穆罕默德·本·希尔扎德', 945, 945, 'Tuzun\'s secretary, from August/September 945 until the Buyids entered Baghdad (17 January 946); clipped to the span', '图尊之书记，945年8/9月起至白益家入巴格达（946年1月17日）；按存续区间截止')]:
    R(ABB, None, en, zh, s, e, 'title.amir_al_umara', role=ER, cert='probable', lst=LAU, x_en=xe, x_zh=xz)

# --- restored Abbasids
for rid, en, zh, s, e, xe, xz in [('R005697', 'Al-Muqtafi', '穆克塔菲', 1152, 1160, 'caliph from 17 September 1136; ruler of the restored state from 1152; died 12 March 1160', '1136年9月17日起为哈里发；1152年起为复国之统治者；1160年3月12日卒'),
                                  ('R005698', 'Al-Mustanjid', '穆斯坦吉德', 1160, 1170, '12 March 1160 – 18 December 1170', '1160年3月12日—1170年12月18日'),
                                  ('R005699', 'Al-Mustadi', '穆斯塔迪', 1170, 1180, '18 December 1170 – 27 March 1180', '1170年12月18日—1180年3月27日'),
                                  ('R005700', 'Al-Nasir', '纳西尔', 1180, 1225, '27 March 1180 – 5 October 1225', '1180年3月27日—1225年10月5日'),
                                  ('R005701', 'Al-Zahir', '扎希尔', 1225, 1226, '5 October 1225 – 10 July 1226', '1225年10月5日—1226年7月10日'),
                                  ('R005702', 'Al-Mustansir', '穆斯坦绥尔', 1226, 1242, '10 July 1226 – 5 December 1242', '1226年7月10日—1242年12月5日'),
                                  ('R005703', 'Al-Musta\'sim', '穆斯台绥姆', 1242, 1258, '5 December 1242 – 20 February 1258 (put to death by Hulagu)', '1242年12月5日—1258年2月20日（为旭烈兀所杀）')]:
    R(ABR, rid, en, zh, s, e, cert='certain', src='enwiki;' + METM, lst=LC, x_en=xe, x_zh=xz)

# --- Ziyadids (enwiki "Ziyadid dynasty", Kay's list; Bosworth's variant noted)
LZ = ('enwiki "Ziyadid dynasty" (Kay)', '英文维基“齐亚德王朝”（凯伊）')
if A4:
    DEL('R006073', 'Muhammad ibn Ziyad governed for the caliph; the Ziyadids start in 866 (S195 D4 a); named in the span note')
else:
    R(ZIY, 'R006073', 'Muhammad ibn Ziyad', '穆罕默德·本·齐亚德', 819, 859, AM, sp='exact', ep='circa', src='enwiki;' + BZIY, lst=LZ, x_en='amir of Yemen for al-Ma\'mun; came to Yemen in 818', x_zh='马蒙之也门埃米尔；818年至也门')
R(ZIY, 'R006074', 'Ibrahim ibn Muhammad', '易卜拉欣·本·穆罕默德', ZI_START, 902, AM, sp='exact' if A4 else 'circa', ep='circa', cert='disputed', src='enwiki;' + BZIY, lst=LZ,
  x_en='succeeded c. 859; kept the revenues from 866; Bosworth: 859–896', x_zh='约859年继位；866年起自留税收；博斯沃思：859—896年')
R(ZIY, 'R006075', 'Ibn Ziyad', '伊本·齐亚德', 902, 904, AM, sp='circa', ep='circa', cert='disputed', lst=LZ, x_en='son of Ibrahim; Bosworth lists Ziyad ibn Ibrahim 896–902 and Ibn Ziyad 902–911', x_zh='易卜拉欣之子；博斯沃思作齐亚德·本·易卜拉欣896—902年、伊本·齐亚德902—911年')
R(ZIY, 'R006076', 'Abu\'l-Jaysh Ishaq', '阿布勒·贾伊什·伊斯哈格', 904, 981, AM, sp='circa', ep='exact', cert='disputed', lst=LZ, alt_en='Ishaq ibn Ibrahim', alt_zh='伊斯哈格·本·易卜拉欣',
  x_en='brother of Ibn Ziyad; Bosworth: from 911', x_zh='伊本·齐亚德之弟；博斯沃思：911年起')
R(ZIY, 'R006077', 'Abdallah ibn Ishaq', '阿卜杜拉·本·伊斯哈格', 981, 1012, AM, ep='circa', cert='disputed', lst=LZ, alt_en='Ziyad ibn Ishaq', alt_zh='齐亚德·本·伊斯哈格',
  x_en='son of Abu\'l-Jaysh; a figurehead under the mamluk regents', x_zh='阿布勒·贾伊什之子；马穆鲁克摄政下之傀儡')
R(ZIY, 'R006078', 'Ibrahim', '易卜拉欣', 1012, 1018, AM, sp='circa', cert='disputed', lst=LZ, alt_en='Abdallah', alt_zh='阿卜杜拉',
  x_en='a kinsman (the name is given as Ibrahim or Abdallah); murdered in 1018', x_zh='族人（名作易卜拉欣或阿卜杜拉）；1018年遇害')
R(ZIY, None, 'Al-Husayn ibn Salama', '侯赛因·本·萨拉马', 981, 1012, 'title.regent', role=ER, sp='circa', cert='disputed', lst=LZ,
  x_en='mamluk regent who held real power after Abu\'l-Jaysh; restored the realm after the Yu\'firid sack (989); died 1012', x_zh='阿布勒·贾伊什之后掌实权之马穆鲁克摄政；尤菲尔家劫掠（989年）后恢复疆域；1012年卒')
R(ZIY, None, 'Marjan', '马尔詹', 1012, 1018, 'title.wazir', role=ER, cert='disputed', lst=LZ,
  x_en='eunuch slave of al-Husayn ibn Salama, vizier; overthrown by Najah (1022) after Nafis\' usurpation', x_zh='侯赛因·本·萨拉马之宦官奴隶，维齐尔；纳菲斯篡位后为纳贾赫所推翻（1022年）')

# --- Qarmatians (enwiki "Qarmatians" with Daftary; "Abu Sa'id al-Jannabi", "Abu Tahir al-Jannabi")
LQ = ('enwiki "Qarmatians" (Daftary), "Abu Sa\'id al-Jannabi"', '英文维基“卡尔马特派”（达夫塔里）、“阿布·赛义德·贾纳比”')
R(QARM, 'R006694', 'Abu Sa\'id al-Jannabi', '阿布·赛义德·贾纳比', 899, 913, AM, src='enwiki;' + IRCA, lst=LQ, x_en='active in Bahrayn from the 880s (the list says 894); assassinated June/July 913', x_zh='880年代起活动于巴林（列表作894年）；913年6/7月遇刺')
R(QARM, 'R006695', 'Abu\'l-Qasim Sa\'id al-Jannabi', '阿布勒·卡西姆·赛义德·贾纳比', 913, 923, AM, lst=LQ, x_en='eldest son of Abu Sa\'id; ousted by his brother Abu Tahir (923)', x_zh='阿布·赛义德长子；为其弟阿布·塔希尔所逐（923年）')
R(QARM, 'R006696', 'Abu Tahir al-Jannabi', '阿布·塔希尔·贾纳比', 923, 944, AM, lst=('enwiki "Abu Tahir al-Jannabi"', '英文维基“阿布·塔希尔·贾纳比”'), alt_en='Sulayman ibn al-Hasan', alt_zh='苏莱曼·本·哈桑',
  x_en='handed power for 80 days to the supposed mahdi Abu\'l-Fadl al-Isfahani (931), whom he then had killed', x_zh='曾将权力交予所谓马赫迪阿布勒·法德勒·伊斯法哈尼80日（931年），后杀之')
R(QARM, 'R006697', 'Abu Mansur Ahmad', '阿布·曼苏尔·艾哈迈德', 944, 970, AM, lst=LQ, x_en='brother of Abu Tahir, ruling jointly with his brothers; died 970, probably poisoned', x_zh='阿布·塔希尔之兄弟，与诸兄弟共治；970年卒，或遭毒杀')
DEL('R006698', 'al-Hasan al-A\'sam commanded the Qarmatian forces abroad; the state was ruled by his uncles and then the council of six (Daftary in enwiki)')
R(QARM, 'R006699', 'Abu\'l-Qasim Sa\'id al-Jannabi', '阿布勒·卡西姆·赛义德·贾纳比', 970, 972, AM, lst=LQ, x_en='the eldest brother again pre-eminent (second tenure); died 972', x_zh='长兄复居首位（第二任）；972年卒')
R(QARM, 'R006700', 'Abu Ya\'qub Yusuf', '阿布·亚古卜·优素福', 972, 977, AM, lst=LQ, x_en='last surviving son of Abu Sa\'id; after his death six grandsons ruled jointly', x_zh='阿布·赛义德最后在世之子；其卒后六孙共治')

# --- Yu'firids (enwiki "Yu'firids", after Smith)
LY = ('enwiki "Yu\'firids" (Smith)', '英文维基“尤菲尔王朝”（史密斯）')
R(YUF, None, 'Yu\'fir ibn Abd al-Rahman', '尤菲尔·本·阿卜杜勒-拉赫曼', 847, 872, AM, cert='probable', src='enwiki;' + BYAF, lst=LY, x_en='left affairs to his son in 872; instigated the murders of 892', x_zh='872年交政于其子；唆使892年之弑杀')
R(YUF, None, 'Muhammad ibn Yu\'fir', '穆罕默德·本·尤菲尔', 872, 892, AM, cert='disputed', lst=LY, x_en='received a caliphal diploma (873); murdered by his son in 892 (or 882)', x_zh='受哈里发敕书（873年）；892年（或882年）为其子所杀')
FL(YUF, 'Abd al-Qahir ibn Ahmad', '阿卜杜勒-卡希尔·本·艾哈迈德', 892, title=AM, lst=LY, x_en='nephew of Muhammad; briefly in power', x_zh='穆罕默德之侄；短暂掌权')
R(YUF, None, 'Ibrahim ibn Muhammad', '易卜拉欣·本·穆罕默德', 892, 898, AM, ep='circa', cert='disputed', lst=LY, x_en='murdered his father; alternative dates 882–886', x_zh='弑其父；他说882—886年')
R(YUF, None, 'As\'ad ibn Ibrahim', '阿斯阿德·本·易卜拉欣', 898, 944, AM, sp='circa', cert='probable', lst=LY, x_en='held Shibam and the Jawf against the Fatimid da\'is; retook Sanaa (916)', x_zh='据希巴姆与焦夫抗法蒂玛宣教师；复取萨那（916年）')
R(YUF, None, 'Muhammad ibn Ibrahim', '穆罕默德·本·易卜拉欣', 944, 956, AM, cert='probable', lst=LY, x_en='brother of As\'ad; the family feuds lost Sanaa (956)', x_zh='阿斯阿德之弟；家族内讧失萨那（956年）')
R(YUF, None, 'Abdallah ibn Qahtan', '阿卜杜拉·本·盖赫坦', 963, 997, AM, cert='probable', src='enwiki;' + BYAF, lst=LY, x_en='installed by al-Asmar Yusuf of Khawlan; sacked Zabid (989) and turned to the Fatimids', x_zh='为豪兰部阿斯马尔·优素福所立；劫掠宰比德（989年）并转奉法蒂玛')

# --- Banu Ukhaidhir (enwiki "Banu Ukhaidhir", after Madelung)
LU = ('enwiki "Banu Ukhaidhir" (Madelung)', '英文维基“乌海迪尔家”（马德隆）')
R(UKH, None, 'Muhammad ibn Yusuf al-Ukhaidhir', '穆罕默德·本·优素福·乌海迪尔', 867, '', AM, sp='circa', cert='probable', src='enwiki;' + QOMU, lst=LU, x_en='founder; succeeded by his son Yusuf (no dates; not entered, A.2)', x_zh='创立者；其子优素福继位（无年代；不录，A.2）')
R(UKH, None, 'Isma\'il ibn Yusuf', '伊斯玛仪·本·优素福', '', 928, AM, cert='probable', lst=LU, x_en='helped the Qarmatians take Kufa (925); killed with several kinsmen fighting them (928)', x_zh='助卡尔马特人取库法（925年）；与其交战，与数名族人同死（928年）')
if A6:
    R(UKH, None, 'Al-Hasan ibn Yusuf', '哈桑·本·优素福', 928, '', AM, cert='disputed', lst=LU, x_en='brother of Isma\'il (enwiki\'s list; the text calls him Isma\'il\'s son); his son Ahmad and later Abu\'l-Muqallid Ja\'far\'s line are not dated (A.2)',
      x_zh='伊斯玛仪之弟（英文维基列表；正文作其子）；其子艾哈迈德及其后阿布勒·穆卡利德·贾法尔一系无年代（A.2）')

# --- Julandids, the imamates, the Wajihids
if A5:
    LJ = ('enwiki "Battle of Dibba", "Najda ibn Amir al-Hanafi", "Mujja\'a ibn Si\'r"; Bosworth', '英文维基“迪巴之战”、“纳吉达·本·阿米尔·哈奈菲”、“穆贾阿·本·希尔”；博斯沃思')
    FL(JUL, 'Jayfar ibn al-Julanda', '贾伊法尔·本·朱兰达', 630, x_en='co-ruler with his brother Abd; received Muhammad\'s letter', x_zh='与其弟阿卜德共治；接穆罕默德之信', src='enwiki;' + BOSJ, lst=LJ, y2=632)
    FL(JUL, 'Abd ibn al-Julanda', '阿卜德·本·朱兰达', 630, x_en='co-ruler; swore fealty to Abu Bakr at Medina (632)', x_zh='共治者；于麦地那向阿布·伯克尔宣誓效忠（632年）', src='enwiki;' + BOSJ, lst=LJ, y2=632)
    FL(JUL, 'Abbad ibn Abd', '阿巴德·本·阿卜德', 686, x_en='chieftain of Oman when Najda\'s lieutenant Atiyya took it (686)', x_zh='纳吉达部将阿蒂亚取阿曼时（686年）之首领', lst=LJ)
    FL(JUL, 'Sa\'id ibn Abbad', '赛义德·本·阿巴德', 686, x_en='joint ruler with his brother Sulayman; retook Oman from the Najdat; fled to East Africa (c. 700)', x_zh='与其弟苏莱曼共治；自纳吉达派手中复取阿曼；逃往东非（约700年）', src='enwiki;' + BOSJ, lst=LJ, y2=700)
    FL(JUL, 'Sulayman ibn Abbad', '苏莱曼·本·阿巴德', 686, x_en='joint ruler; defeated al-Hajjaj\'s land army before fleeing to East Africa (c. 700)', x_zh='共治者；败哈贾吉之陆军，后逃往东非（约700年）', src='enwiki;' + BOSJ, lst=LJ, y2=700)
R(IM1, None, 'Al-Julanda ibn Mas\'ud', '朱兰达·本·马斯乌德', 749, 751, IM, cert='probable', src='enwiki;' + BADG, lst=('enwiki "Al-Julanda bin Masud"', '英文维基“朱兰达·本·马斯乌德”'),
  x_en='elected by the Ibadi ulama (749); killed at Julfar by the Abbasid army (751); Ibn Razik dates his election to about 751', x_zh='为伊巴德派学者所推（749年）；于朱尔法尔为阿拔斯军所杀（751年）；伊本·拉齐格作约751年当选')
LO = ('enwiki "List of rulers of Oman"', '英文维基“阿曼统治者列表”')
for en, zh, s, e, xe, xz in [('Muhammad ibn Abi Affan', '穆罕默德·本·阿比·阿凡', 793, 801, 'a Basran chosen as imam; deposed after about two years (the list gives his successor from 801)', '被推为伊玛目之巴士拉人；约两年后被废（列表以其继任者始于801年）'),
                             ('Al-Warith ibn Ka\'b', '瓦里斯·本·卡布', 801, 807, 'of the Yahmad; drowned in a flood', '叶赫马德部人；溺于洪水'),
                             ('Ghassan ibn Abd Allah', '加桑·本·阿卜杜拉', 807, 824, 'of the Yahmad', '叶赫马德部人'),
                             ('Abd al-Malik ibn Humayd', '阿卜杜勒-马利克·本·胡梅德', 824, 840, 'of the Azd; al-Rawas: 823–840', '阿兹德部人；拉瓦斯：823—840年'),
                             ('Al-Muhanna ibn Jayfar', '穆汉纳·本·贾伊法尔', 840, 851, 'of the Yahmad', '叶赫马德部人'),
                             ('Al-Salt ibn Malik', '萨勒特·本·马利克', 851, 886, 'the longest-reigning imam of medieval Oman; deposed (886)', '中世纪阿曼在位最久之伊玛目；被废（886年）'),
                             ('Rashid ibn al-Nazar', '拉希德·本·纳扎尔', 886, 890, 'elected by the faction that deposed al-Salt', '废萨勒特之一派所推'),
                             ('Azzan ibn Tamim', '阿赞·本·塔米姆', 890, 893, 'killed by Muhammad ibn Nur\'s army (May 893)', '为穆罕默德·本·努尔之军所杀（893年5月）')]:
    R(IM2, None, en, zh, s, e, IM, cert='probable', src='enwiki;' + RAWS, lst=LO, x_en=xe, x_zh=xz)
if A7:
    LW = ('enwiki "Wajihids" (numismatic list)', '英文维基“瓦吉赫王朝”（钱币年表）')
    R(WAJ, None, 'Yusuf ibn Wajih', '优素福·本·瓦吉赫', 926, 945, AM, sp='circa', ep='circa', cert='disputed', src='enwiki;' + SALW, lst=LW, x_en='926/929–945 on the coins; al-Salimi: 926–952', x_zh='钱币作926/929—945年；萨利米：926—952年')
    FL(WAJ, 'Muhammad ibn Yusuf', '穆罕默德·本·优素福', 945, title=AM, lst=LW, x_en='al-Salimi: co-ruler with his father 942–951', x_zh='萨利米：942—951年与其父共治')
    R(WAJ, None, 'Umar ibn Yusuf', '乌马尔·本·优素福', 950, 962, AM, sp='circa', ep='circa', cert='disputed', lst=LW, x_en='killed by his mawla Nafi\' (962); coins in his name to 965', x_zh='为其释奴纳菲所杀（962年）；以其名打制之钱币至965年')

# ------------------------------------------------------------------ 4. attributes (§7)
LEGA = [RASH, UMAY, ABB, ABR, ZIY, QARM] + ([] if A1 else [MED])
for pid in LEGA:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def spans_of(pid):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W, sp='circa', ep='circa'):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=ep).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def att_rng(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    first = True
    for a, b in spans_of(pid):
        lo, hi = max(a, s), min(b, e)
        if lo <= hi:
            att(pid, attr, val, role, lo, hi, primary if first else 'false', nen, nzh, cert, src)
            first = False
def whole(pid):
    sp = spans_of(pid); return sp[0][0], sp[-1][1]
ABS, DUAL, THEO, ELEC = 'gov.mon.absolute', 'gov.mon.dual', 'gov.theocracy', 'gov.mon.elective'
def std(pid, rel, rel_note, lang_note, eth=('eth.arab', 'The ruling house, Arab', '执政家族，阿拉伯人')):
    s_, e_ = whole(pid)
    att_rng(pid, 'religion', rel, 'official', s_, e_, 'true', *rel_note)
    att_rng(pid, 'language', 'lang.classical_arabic', 'official', s_, e_, 'true', *lang_note)
    att_rng(pid, 'ethnic_group', eth[0], 'ruling', s_, e_, 'true', eth[1], eth[2])
AR_L = ('Arabic, the language of the court and of record', '阿拉伯语，宫廷与文书之语言')
# Rashidun (and the Prophet's state)
s_, e_ = whole(RASH)
if A1:
    att(RASH, 'government_type', THEO, '', 622, 632, 'true', 'The Prophet as ruler of the community of Medina (Constitution of Medina)', '先知为麦地那社群之统治者（《麦地那宪章》）', sp='exact', ep='exact')
att(RASH, 'government_type', ELEC, '', 632, 661, 'false' if A1 else 'true', 'Caliphs chosen by acclamation or a council of the Companions (shura)', '哈里发由众人拥立或圣门弟子议会（舒拉）推选', sp='exact', ep='exact')
att(RASH, 'capital', 'place.medina', 'seat', s_, 656, 'true', 'Medina', '麦地那', sp='exact', ep='exact')
att(RASH, 'capital', 'place.kufa', 'seat', 656, 661, 'false', 'Kufa, Ali\'s seat from 656', '库法，656年起阿里之驻地', sp='exact', ep='exact')
std(RASH, 'rel.islam', ('Islam', '伊斯兰教'), AR_L)
if not A1:
    att(MED, 'government_type', THEO, '', 622, 632, 'true', 'The Prophet as ruler of the community of Medina', '先知为麦地那社群之统治者', sp='exact', ep='exact')
    att(MED, 'capital', 'place.medina', 'seat', 622, 632, 'true', 'Medina', '麦地那', sp='exact', ep='exact')
    std(MED, 'rel.islam', ('Islam', '伊斯兰教'), AR_L)
# Umayyads
att(UMAY, 'government_type', ABS, '', UM_START, 750, 'true', 'Hereditary caliphate', '世袭哈里发制', sp='exact', ep='exact')
att(UMAY, 'capital', 'place.damascus', 'seat', UM_START, 744, 'true', 'Damascus', '大马士革', sp='exact', ep='exact')
att(UMAY, 'capital', 'place.harran', 'seat', 744, 750, 'false', 'Harran, Marwan II\'s seat', '哈兰，马尔万二世之驻地', sp='exact', ep='exact')
std(UMAY, 'rel.sunni_islam', ('Islam (the tradition later called Sunni)', '伊斯兰教（后世所称之逊尼派传统）'), ('Arabic; Greek and Middle Persian in the diwans until the reforms of 697–700', '阿拉伯语；697—700年改革以前迪万兼用希腊语与中古波斯语'),
    ('eth.arab', 'The Umayyad clan of Quraysh', '古莱什部倭马亚氏族'))
att(UMAY, 'language', 'lang.middle_persian', 'official', UM_START, 700, 'false', 'Middle Persian in the eastern diwans until about 700', '东部迪万用中古波斯语至约700年', cert='probable')
# Abbasids
for s, e, g_, n_ in [(750, 870, ABS, ('Hereditary caliphate with the diwans and the vizierate', '世袭哈里发制，设迪万与维齐尔')),
                     (870, 892, DUAL, ('The caliph beside the regent al-Muwaffaq, who held the government and the army', '哈里发之外，摄政穆瓦法格执掌政府与军队')),
                     (892, 936, ABS, ('Hereditary caliphate with the vizierate', '世袭哈里发制，设维齐尔')),
                     (936, 945, DUAL, ('The caliph beside the amir al-umara, who held the government', '哈里发之外，大埃米尔执掌政府'))]:
    att(ABB, 'government_type', g_, '', s, e, 'true' if s == 750 else 'false', *n_, sp='exact', ep='exact')
for s, e, p_, n_ in [(750, 762, 'place.kufa', ('Kufa and the nearby al-Hashimiyya', '库法及其附近之哈希米亚')), (762, 836, 'place.baghdad', ('Baghdad, founded by al-Mansur', '巴格达，曼苏尔所建')),
                     (836, 892, 'place.samarra', ('Samarra', '萨迈拉')), (892, 945, 'place.baghdad', ('Baghdad again from al-Mu\'tadid', '穆阿台迪德起复都巴格达'))]:
    att(ABB, 'capital', p_, 'seat', s, e, 'true' if s == 750 else 'false', *n_, sp='exact', ep='exact')
std(ABB, 'rel.sunni_islam', ('Sunni Islam (the mihna of 833–848 enforced Mu\'tazilite doctrine)', '逊尼派伊斯兰教（833—848年米哈奈强行穆阿台齐勒派教义）'), AR_L, ('eth.arab', 'The Abbasid house of Quraysh', '古莱什部阿拔斯家'))
att(ABR, 'government_type', ABS, '', 1152, 1258, 'true', 'Hereditary caliphate ruling Iraq with its own army', '以自有军队统治伊拉克之世袭哈里发制', sp='exact', ep='exact')
att(ABR, 'capital', 'place.baghdad', 'seat', 1152, 1258, 'true', 'Baghdad', '巴格达', sp='exact', ep='exact')
std(ABR, 'rel.sunni_islam', ('Sunni Islam', '逊尼派伊斯兰教'), AR_L, ('eth.arab', 'The Abbasid house', '阿拔斯家'))
# Ziyadids
att(ZIY, 'government_type', ABS, '', ZI_START, 981, 'true', 'Hereditary amirate under nominal Abbasid suzerainty', '奉阿拔斯为名义宗主之世袭埃米尔制', sp='exact', ep='exact')
att(ZIY, 'government_type', DUAL, '', 981, 1018, 'false', 'Ziyadid figureheads beside mamluk regents', '齐亚德傀儡君主与马穆鲁克摄政并立', sp='exact', ep='exact')
att(ZIY, 'capital', 'place.zabid', 'seat', ZI_START, 1018, 'true', 'Zabid', '宰比德', sp='exact', ep='exact')
std(ZIY, 'rel.sunni_islam', ('Sunni Islam', '逊尼派伊斯兰教'), AR_L)
# Qarmatians
att(QARM, 'government_type', THEO, '', 899, 1077, 'true', 'The Abu Sa\'idi house ruling a Qarmatian community awaiting the mahdi; jointly by brothers from 944 and by a council of six grandsons from 977', '阿布·赛义德家统治候马赫迪之卡尔马特社群；944年起诸兄弟共治，977年起六孙议会共治', sp='exact', ep='exact')
att(QARM, 'capital', 'place.al_ahsa', 'seat', 899, 1077, 'true', 'Al-Ahsa (al-Mu\'miniyya)', '哈萨（穆米尼耶）', sp='exact', ep='exact')
std(QARM, 'rel.ismaili_islam', ('Qarmatian Isma\'ilism, rejecting the Fatimid imams', '卡尔马特派伊斯玛仪派，不承认法蒂玛伊玛目'), AR_L, ('eth.persian', 'The Abu Sa\'idi house, of Persian origin and arabised', '阿布·赛义德家，波斯出身而阿拉伯化'))
att(QARM, 'ethnic_group', 'eth.arab', 'major', 899, 1077, 'false', 'The Bedouin tribes (Kilab, Uqayl) of the army', '军中之贝都因部落（基拉卜、欧盖勒）')
# adds
G2 = ('Hereditary amirate under nominal caliphal suzerainty', '奉哈里发为名义宗主之世袭埃米尔制')
if A3:
    att(ZUB, 'government_type', ABS, '', 683, 692, 'true', 'Caliphate by acclamation at Mecca', '于麦加被拥立之哈里发制', sp='exact', ep='exact')
    att(ZUB, 'capital', 'place.mecca', 'seat', 683, 692, 'true', 'Mecca', '麦加', sp='exact', ep='exact')
    std(ZUB, 'rel.islam', ('Islam', '伊斯兰教'), AR_L, ('eth.arab', 'Ibn al-Zubayr of the Asad clan of Quraysh', '古莱什部阿萨德氏族之伊本·祖拜尔'))
    att(NAJ, 'government_type', THEO, '', 685, 693, 'true', 'An elected Kharijite leader as commander of the faithful', '民选之哈瓦利吉派领袖为信士的长官')
    att(NAJ, 'capital', 'place.qatif', 'seat', 686, 693, 'true', 'Qatif, Najda\'s headquarters from 686', '卡提夫，686年起纳吉达之驻地', cert='probable')
    std(NAJ, 'rel.najdi_islam', ('Najdi Kharijism', '纳吉达派哈瓦利吉主义'), AR_L, ('eth.arab', 'The Banu Hanifa of al-Yamama', '叶麻麦之哈尼法部'))
if A5:
    att(JUL, 'government_type', ABS, '', 630, 700, 'true', 'Hereditary joint kingship of the Julanda brothers under caliphal suzerainty', '哈里发宗主下朱兰达兄弟之世袭共治王权')
    att(JUL, 'capital', 'place.nizwa', 'seat', 630, 700, 'true', 'The interior of Oman (Nizwa)', '阿曼内地（奈兹瓦）', cert='disputed')
    std(JUL, 'rel.islam', ('Islam from c. 630', '约630年起奉伊斯兰教'), AR_L, ('eth.arab', 'The Julanda family of the Azd', '阿兹德部朱兰达家'))
att(IM1, 'government_type', THEO, '', 749, 751, 'true', 'An imam elected by the Ibadi ulama', '伊巴德派学者推举之伊玛目', sp='exact', ep='exact')
att(IM1, 'capital', 'place.sohar', 'seat', 749, 751, 'true', 'Sohar', '苏哈尔', cert='disputed', sp='exact', ep='exact')
std(IM1, 'rel.ibadi_islam', ('Ibadi Islam', '伊巴德派伊斯兰教'), AR_L, ('eth.arab', 'Al-Julanda of the Azd', '阿兹德部之朱兰达'))
att(IM2, 'government_type', THEO, '', 793, 893, 'true', 'Imams elected and deposed by the Ibadi ulama and tribal leaders', '伊巴德派学者与诸部首领推举并可罢免之伊玛目', sp='exact', ep='exact')
att(IM2, 'capital', 'place.nizwa', 'seat', 793, 893, 'true', 'Nizwa', '奈兹瓦', sp='exact', ep='exact')
std(IM2, 'rel.ibadi_islam', ('Ibadi Islam', '伊巴德派伊斯兰教'), AR_L, ('eth.arab', 'Imams of the Azd and the Yahmad', '阿兹德部与叶赫马德部之伊玛目'))
s_, e_ = whole(YUF)
att_rng(YUF, 'government_type', ABS, '', s_, e_, 'true', *G2)
att(YUF, 'capital', 'place.sanaa', 'seat', 847, 872, 'true', 'Sanaa', '萨那', sp='exact', ep='exact')
att(YUF, 'capital', 'place.shibam_kawkaban', 'seat', 872, 916, 'false', 'Shibam Kawkaban, preferred by Muhammad ibn Yu\'fir and held through the Fatimid wars', '希巴姆-考卡班，穆罕默德·本·尤菲尔所取，法蒂玛战争期间坚守', sp='exact', ep='exact')
att_rng(YUF, 'capital', 'place.sanaa', 'seat', 916, e_, 'false', 'Sanaa again', '复都萨那')
att_rng(YUF, 'religion', 'rel.sunni_islam', 'official', s_, 989, 'true', 'Sunni Islam; the khutba for the Abbasids', '逊尼派伊斯兰教；以阿拔斯之名诵呼图白')
att_rng(YUF, 'religion', 'rel.ismaili_islam', 'official', 989, e_, 'false', 'Abdallah ibn Qahtan turned to the Fatimids', '阿卜杜拉·本·盖赫坦转奉法蒂玛', cert='disputed')
att_rng(YUF, 'language', 'lang.classical_arabic', 'official', s_, e_, 'true', *AR_L)
att_rng(YUF, 'ethnic_group', 'eth.arab', 'ruling', s_, e_, 'true', 'The Hiwali clan of Himyar', '希姆叶尔部希瓦利氏')
s_, e_ = whole(UKH)
att(UKH, 'government_type', ABS, '', s_, e_, 'true', 'Hereditary amirate of an Alid house', '阿里后裔家族之世袭埃米尔制')
att(UKH, 'capital', 'place.al_khidrima', 'seat', s_, e_, 'true', 'Al-Khidrima', '希德里马', cert='disputed')
std(UKH, 'rel.zaydi_islam', ('Zaydi Shia Islam (Nasir-i Khusraw)', '栽德派什叶伊斯兰教（纳西尔·霍斯陆）'), AR_L, ('eth.arab', 'A Hasanid house with the Banu Hanifa', '哈桑后裔家族与哈尼法部'))
if A7:
    att(WAJ, 'government_type', ABS, '', 926, 962, 'true', 'Hereditary amirate recognising the Qarmatians or the Abbasids in turn', '先后奉卡尔马特人或阿拔斯之世袭埃米尔制')
    att(WAJ, 'capital', 'place.sohar', 'seat', 926, 962, 'true', 'Sohar', '苏哈尔')
    std(WAJ, 'rel.islam', ('Islam (the Wajihids opposed the Ibadi imams)', '伊斯兰教（瓦吉赫家与伊巴德伊玛目对立）'), AR_L)

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'])))]
EPOP = ('Population: estimate (order of magnitude; no census survives).', '人口：估计（数量级；无户口存世）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh):
    return (a, ay, am, asrc, ac, p, py, 'estimate', W, 'disputed', aen + ' ' + EPOP[0], azh + EPOP[1])
def E(a, ay, p, aen, azh):
    return M(a, ay, 'estimate', W, 'disputed', p, ay, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh)
def G(a, ay, p, name, yrs, aen='', azh='', cert='probable'):
    return M(a, ay, 'gis', CLIO, cert, p, ay, f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”{yrs.replace("–", "—")}年多边形，{a:g}千平方公里。' + azh)
RC_, UC_, AC_, ZC_, QC_ = 'Rashidun Caliphate', 'Umayyad Caliphate', 'Abbasid Caliphate', 'Ziyadid dynasty', 'Qarmatians'
MEAS = {
    RASH: ([E(700, 630, 1.5, 'the Hejaz and the tribes in alliance after the surrender of Mecca (no Cliopatria polygon before 633).', '麦加归降后之汉志及结盟诸部（633年前无Cliopatria多边形）。')] if A1 else [])
          + [G(4395.3, 642, 18.0, RC_, '641–643'), G(7090.1, 650, 22.0, RC_, '647–655'),
             G(6521.5, 658, 20.0, RC_, '656–660', 'Without Syria (Cliopatria gives Mu\'awiya\'s Syria separately).', '不含叙利亚（Cliopatria另列穆阿维叶之叙利亚）。')],
    UMAY: [G(6926.3, 670, 25.0, UC_, '666–673'), G(5836.3, 686, 22.0, UC_, '682–691', 'Cliopatria\'s polygon for the years of the Second Fitna (generous to the Umayyads).', 'Cliopatria第二次内战年间之多边形（于倭马亚偏宽）。'),
           G(8712.6, 713, 30.0, UC_, '710–717'), G(9878.6, 735, 33.0, UC_, '732–740'), G(9838.2, 745, 32.0, UC_, '741–749')],
    ABB: [G(8140.4, 770, 30.0, AC_, '768–777'), G(8138.0, 795, 32.0, AC_, '783–799'), G(7867.5, 850, 33.0, AC_, '850–859'), G(7434.7, 867, 31.0, AC_, '866–869'),
          G(4946.2, 880, 26.0, AC_, '878–883'), G(2448.7, 902, 20.0, AC_, '900–910'), G(2820.6, 930, 20.0, AC_, '926–935'), G(2112.8, 940, 16.0, AC_, '936–946')],
    ABR: [E(150, 1170, 2.0, 'central and southern Iraq from Tikrit to Basra (no Cliopatria polygon before 1202).', '自提克里特至巴士拉之伊拉克中南部（1202年前无Cliopatria多边形）。'),
          G(168.4, 1203, 2.5, AC_, '1202–1205', 'Iraq with Khuzestan under al-Nasir.', '纳西尔时之伊拉克及胡齐斯坦。'), G(168.2, 1240, 2.5, AC_, '1216–1249')],
    ZIY: ([E(150, 840, 0.8, 'the Tihama under the caliph\'s amir (no Cliopatria polygon before 866).', '哈里发埃米尔辖下之帖哈麦（866年前无Cliopatria多边形）。')] if not A4 else [])
         + [G(215.4, 900, 1.0, ZC_, '866–1039', 'Includes Hadramawt and the south claimed by Umara (generous).', '含乌马拉所言之哈德拉毛与南部（偏宽）。'),
            G(215.4, 1000, 1.0, ZC_, '866–1039')],
    QARM: [G(64.9, 910, 0.3, QC_, '899–969'), G(64.9, 950, 0.4, QC_, '899–969'), G(6.7, 1000, 0.15, QC_, '980–1065', 'The oases of al-Ahsa only.', '仅哈萨诸绿洲。')]}
if A3:
    MEAS[ZUB] = [E(2500, 687, 10.0, 'the Hejaz, Iraq and Iran under Mus\'ab and the Zubayrid governors (Cliopatria gives these years to the Umayyads).', '穆斯阿卜与祖拜尔诸总督治下之汉志、伊拉克与伊朗（Cliopatria将此数年归倭马亚）。')]
    MEAS[NAJ] = [E(500, 688, 0.5, 'al-Yamama and Bahrayn with tributary Yemen and Hadramawt.', '叶麻麦与巴林，并纳贡之也门与哈德拉毛。')]
if A5:
    MEAS[JUL] = [E(140, 660, 0.3, 'Oman between the Hajar mountains and the coast.', '哈杰尔山与海岸之间之阿曼。')]
MEAS[IM1] = [E(115, 750, 0.3, 'Oman from Sohar to the interior.', '自苏哈尔至内地之阿曼。')]
MEAS[IM2] = [E(150, 820, 0.35, 'Oman with Nizwa and the coast.', '奈兹瓦与沿海之阿曼。'), E(150, 870, 0.35, 'as before.', '同前。')]
MEAS[YUF] = [E(65, 880, 0.6, 'the highlands from Sa\'da to Ta\'izz.', '自萨达至塔伊兹之山区。'), E(35, 930, 0.35, 'Shibam, the Jawf and later Sanaa.', '希巴姆、焦夫及后之萨那。'), E(45, 980, 0.5, 'Sanaa and its highlands.', '萨那及其山区。')]
MEAS[UKH] = [E(45, 900, 0.1, 'al-Khidrima and the oases of al-Yamama.', '希德里马与叶麻麦诸绿洲。')] + ([E(35, 1000, 0.08, 'as before.', '同前。')] if A6 else [])
if A7:
    MEAS[WAJ] = [E(45, 940, 0.25, 'coastal Oman round Sohar.', '苏哈尔周围之阿曼沿海。')]
NEW = [x for x in (ZUB, NAJ, JUL, IM1, IM2, YUF, UKH, WAJ) if x]
GRADED = [RASH, UMAY, ABB, ABR, ZIY, QARM] + ([] if A1 else [MED]) + NEW
if not A1:
    MEAS[MED] = [E(700, 630, 1.5, 'the Hejaz and the tribes in alliance after the surrender of Mecca.', '麦加归降后之汉志及结盟诸部。')]
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
for pid in GRADED:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 6. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
C = dict(start_precision='circa', end_precision='circa')
RM = RASH if A1 else MED
ev('Hijra', '希吉拉', 'evt.constitution', 622, 622, [(RM, 'party', 'start')],
   'Muhammad and his followers moved from Mecca to Medina, where he was accepted as leader under the Constitution of Medina.', '穆罕默德与其追随者自麦加迁往麦地那，依《麦地那宪章》被奉为领袖。', certainty='certain')
ev('Battle of Badr', '白德尔之战', 'evt.battle', 624, 624, [(RM, 'party', '')], 'The Muslims of Medina defeated a larger Meccan force.', '麦地那穆斯林败人数更多之麦加军。', certainty='certain')
ev('Conquest of Mecca', '征服麦加', 'evt.invasion', 630, 630, [(RM, 'party', '')], 'Mecca surrendered to Muhammad; most Arab tribes then submitted.', '麦加向穆罕默德投降；此后多数阿拉伯部落归附。', certainty='certain')
ev('Ridda wars', '叛教战争', 'evt.war', 632, 633, [(RASH, 'party', ''), (JUL, 'party', '')],
   'Abu Bakr\'s generals subdued the tribes that broke away after Muhammad\'s death, among them Laqit ibn Malik in Oman (Dibba).', '阿布·伯克尔诸将平定穆罕默德卒后叛离之诸部，其中有阿曼之拉基特·本·马利克（迪巴）。')
ev('Battle of the Yarmuk', '雅尔穆克之战', 'evt.battle', 636, 636, [(RASH, 'party', ''), (BYZ, 'party', '')], 'The Rashidun army destroyed the Byzantine field army; Syria was lost to Byzantium.', '正统哈里发军歼拜占庭野战军；拜占庭失叙利亚。', certainty='certain')
ev('Muslim conquest of Egypt', '穆斯林征服埃及', 'evt.invasion', 640, 642, [(RASH, 'party', ''), (BYZ, 'party', '')], 'Amr ibn al-As took Egypt; Alexandria surrendered (641/2).', '阿慕尔·本·阿斯取埃及；亚历山大城投降（641/2年）。', certainty='certain')
ev('Murder of Uthman', '奥斯曼遇害', 'evt.assassination', 656, 656, [(RASH, 'affected', 'phase')], 'Rebels from Egypt and Iraq killed the caliph Uthman at Medina, beginning the First Fitna.', '来自埃及与伊拉克之叛者于麦地那杀哈里发奥斯曼，第一次内战遂起。', certainty='certain')
ev('Battle of Siffin', '隋芬之战', 'evt.battle', 657, 657, [(RASH, 'party', '')], 'Ali and Mu\'awiya fought to a stalemate on the Euphrates and agreed to arbitration.', '阿里与穆阿维叶于幼发拉底河畔相持，同意仲裁。', src='enwiki;' + BSIF, certainty='certain')
ev('Arbitration of Adhruh', '阿兹鲁赫仲裁', 'evt.congress', 658, 659, [(RASH, 'party', ''), (UMAY if A2 else None, 'party', 'start')],
   'The arbiters failed to settle the conflict; the Syrians then proclaimed Mu\'awiya caliph (May 658).', '仲裁者未能解决冲突；叙利亚人遂拥穆阿维叶为哈里发（658年5月）。', src='enwiki;' + BSIF)
ev('Abdication of Hasan', '哈桑让位', 'evt.succession', 661, 661, [(RASH, 'affected', 'end'), (UMAY, 'party', '' if A2 else 'start')],
   'After Ali\'s assassination his son Hasan made peace with Mu\'awiya and gave up the caliphate ("the year of unity").', '阿里遇刺后其子哈桑与穆阿维叶媾和并放弃哈里发之位（“统一之年”）。', certainty='certain')
ev('Battle of Karbala', '卡尔巴拉之战', 'evt.battle', 680, 680, [(UMAY, 'party', '')], 'Yazid I\'s troops killed Husayn ibn Ali and his companions.', '雅兹德一世之军杀侯赛因·本·阿里及其同伴。', certainty='certain')
ev('Siege of Mecca (683)', '麦加之围（683年）', 'evt.siege', 683, 683, [(UMAY, 'party', ''), (ZUB, 'party', 'start')],
   'The Syrian army besieged Ibn al-Zubayr in Mecca and withdrew on news of Yazid I\'s death; Ibn al-Zubayr then declared himself caliph.', '叙利亚军围伊本·祖拜尔于麦加，闻雅兹德一世卒而撤；伊本·祖拜尔遂自称哈里发。', src='enwiki;' + BZUB)
ev('Battle of Marj Rahit', '马尔吉拉希特之战', 'evt.battle', 684, 684, [(UMAY, 'party', ''), (ZUB, 'party', '')], 'Marwan I and the Kalb defeated the pro-Zubayrid Qays near Damascus.', '马尔万一世与卡勒卜部于大马士革附近败亲祖拜尔之盖斯部。')
ev('Battle of Maskin', '麦斯金之战', 'evt.battle', 691, 691, [(UMAY, 'party', ''), (ZUB, 'party', '')], 'Abd al-Malik defeated and killed Mus\'ab ibn al-Zubayr and took Iraq.', '阿卜杜勒·马利克败杀穆斯阿卜·本·祖拜尔并取伊拉克。')
ev('Siege of Mecca (692)', '麦加之围（692年）', 'evt.siege', 692, 692, [(UMAY, 'party', 'phase'), (ZUB, 'affected', 'end')],
   'Al-Hajjaj besieged Mecca; Ibn al-Zubayr was killed and the Second Fitna ended.', '哈贾吉围麦加；伊本·祖拜尔战死，第二次内战结束。', src='enwiki;' + BZUB, certainty='certain')
ev('Umayyad defeat of Abu Fudayk', '倭马亚败阿布·福代克', 'evt.battle', 692, 693, [(UMAY, 'party', ''), (NAJ, 'affected', 'end')],
   'A second Umayyad army from Basra defeated and killed the Najdat leader Abu Fudayk in Bahrayn.', '倭马亚自巴士拉第二次出兵于巴林败杀纳吉达派首领阿布·福代克。', **C)
ev('Coinage reform of Abd al-Malik', '阿卜杜勒·马利克之币制改革', 'evt.reform', 696, 697, [(UMAY, 'party', '')], 'Abd al-Malik struck the first aniconic Islamic dinars and dirhams and arabised the diwans.', '阿卜杜勒·马利克铸首批无像伊斯兰第纳尔与迪尔汗，并使迪万阿拉伯化。')
ev('Umayyad conquest of Oman', '倭马亚征服阿曼', 'evt.invasion', 700, 700, [(UMAY, 'party', ''), (JUL, 'affected', 'end')],
   'After two defeats al-Hajjaj\'s generals Mujja\'a ibn Si\'r and Abd al-Rahman ibn Sulayman drove the Julandid brothers to East Africa.', '两败之后哈贾吉之将穆贾阿·本·希尔与阿卜杜勒-拉赫曼·本·苏莱曼驱朱兰达兄弟至东非。', src='enwiki;' + BADG, certainty='disputed', **C)
ev('Umayyad conquest of Hispania', '倭马亚征服西班牙', 'evt.invasion', 711, 718, [(UMAY, 'party', '')], 'Tariq ibn Ziyad and Musa ibn Nusayr destroyed the Visigothic kingdom.', '塔里克·本·齐亚德与穆萨·本·努赛尔灭西哥特王国。', certainty='certain')
ev('Siege of Constantinople (717–718)', '君士坦丁堡之围（717—718年）', 'evt.siege', 717, 718, [(UMAY, 'party', ''), (BYZ, 'party', '')], 'Maslama\'s army and fleet failed before Constantinople.', '马斯拉马之陆军与舰队攻君士坦丁堡失败。', certainty='certain')
ev('Berber Revolt', '柏柏尔起事', 'evt.revolt', 740, 743, [(UMAY, 'affected', '')], 'Kharijite Berbers rose in the Maghreb and destroyed the Syrian army sent against them.', '马格里布哈瓦利吉派柏柏尔人起事，歼前来镇压之叙利亚军。')
ev('Battle of the Zab', '扎卜河之战', 'evt.battle', 750, 750, [(UMAY, 'affected', 'end'), (ABB, 'party', 'start')], 'The Abbasid army defeated Marwan II on the Great Zab.', '阿拔斯军于大扎卜河败马尔万二世。', src='enwiki;' + BABB, certainty='certain')
ev('Battle of Julfar', '朱尔法尔之战', 'evt.battle', 751, 751, [(IM1, 'affected', 'end'), (ABB, 'party', '')], 'The Abbasid army of Khazim ibn Khuzayma killed the imam al-Julanda ibn Mas\'ud.', '阿拔斯之哈齐姆·本·胡宰马军杀伊玛目朱兰达·本·马斯乌德。')
ev('Founding of Baghdad', '巴格达之建立', 'evt.reform', 762, 766, [(ABB, 'party', '')], 'Al-Mansur built the round city of Baghdad as his capital.', '曼苏尔建圆城巴格达为都。', certainty='certain')
ev('Fourth Fitna', '第四次内战', 'evt.civil_war', 811, 819, [(ABB, 'party', '')], 'The war between al-Amin and al-Ma\'mun and the troubles in Iraq until al-Ma\'mun entered Baghdad (819).', '阿明与马蒙之战及伊拉克之乱，至马蒙入巴格达（819年）。', certainty='certain')
ev('Sack of Amorium', '劫掠阿莫里乌姆', 'evt.siege', 838, 838, [(ABB, 'party', ''), (BYZ, 'party', '')], 'Al-Mu\'tasim took and destroyed Amorium in Anatolia.', '穆阿台西姆攻陷并毁安纳托利亚之阿莫里乌姆。', certainty='certain')
ev('Assassination of al-Mutawakkil', '穆塔瓦基勒遇刺', 'evt.assassination', 861, 861, [(ABB, 'affected', 'phase')], 'Turkic officers murdered al-Mutawakkil at Samarra with his son al-Muntasir\'s connivance.', '突厥军官于萨迈拉杀穆塔瓦基勒，其子蒙台绥尔默许。', certainty='certain')
ev('Zanj Rebellion', '赞吉之乱', 'evt.revolt', 869, 883, [(ABB, 'affected', '')], 'East African slaves in the marshes of Basra rose and held lower Iraq until al-Muwaffaq crushed them.', '巴士拉沼泽之东非奴隶起事，据下伊拉克至穆瓦法格平之。', certainty='certain')
ev('Muhammad ibn Nur\'s conquest of Oman', '穆罕默德·本·努尔征服阿曼', 'evt.invasion', 893, 893, [(IM2, 'affected', 'end'), (ABB, 'party', '')],
   'The Abbasid governor of Bahrayn took Nizwa and killed the imam Azzan ibn Tamim.', '巴林之阿拔斯总督取奈兹瓦、杀伊玛目阿赞·本·塔米姆。')
ev('Qarmatian sack of Mecca', '卡尔马特人劫掠麦加', 'evt.siege', 930, 930, [(QARM, 'party', ''), (ABB, 'affected', '')], 'Abu Tahir\'s Qarmatians massacred pilgrims at Mecca and carried off the Black Stone (returned 952).', '阿布·塔希尔之卡尔马特人于麦加屠杀朝觐者并携走黑石（952年归还）。', certainty='certain')
ev('Buyid conquest of Baghdad', '白益征服巴格达', 'evt.invasion', 945, 945, [(ABB, 'affected', 'end'), (BUY, 'party', '')],
   'Mu\'izz al-Dawla entered Baghdad (December 945 or 17 January 946) and deposed al-Mustakfi; the caliphs kept only their religious authority.', '穆仪兹·道拉入巴格达（945年12月或946年1月17日）并废穆斯塔克菲；哈里发仅存宗教权威。', src='enwiki;' + METM)
ev('Yu\'firid sack of Zabid', '尤菲尔家劫掠宰比德', 'evt.siege', 989, 989, [(YUF, 'party', ''), (ZIY, 'affected', '')], 'Abdallah ibn Qahtan invested and plundered Zabid.', '阿卜杜拉·本·盖赫坦围攻并劫掠宰比德。')
ev('Fatimid da\'is take Sanaa', '法蒂玛宣教师取萨那', 'evt.invasion', 905, 905, [(YUF, 'affected', 'phase')], 'Ibn Hawshab and Ali ibn al-Fadl took Sanaa; As\'ad ibn Ibrahim withdrew to Shibam and the Jawf.', '伊本·豪沙卜与阿里·本·法德勒取萨那；阿斯阿德·本·易卜拉欣退守希巴姆与焦夫。')
ev('Qarmatian sack of Zabid', '卡尔马特人劫掠宰比德', 'evt.siege', 904, 904, [(ZIY, 'affected', '')], 'Isma\'ili forces sacked Zabid.', '伊斯玛仪派军劫掠宰比德。')
ev('Rule of the six sayyids', '六领袖共治', 'evt.succession', 977, 977, [(QARM, 'party', 'phase')], 'After Abu Ya\'qub Yusuf\'s death six grandsons of Abu Sa\'id ruled the Qarmatian state jointly.', '阿布·亚古卜·优素福卒后阿布·赛义德之六孙共治卡尔马特国。')
ev('Siege of al-Ahsa', '哈萨之围', 'evt.siege', 1076, 1077, [(QARM, 'affected', 'end'), (UYUN, 'party', '')], 'Abdallah ibn Ali al-Uyuni, with Seljuk troops, forced the Qarmatians of al-Ahsa to surrender.', '阿卜杜拉·本·阿里·乌尤尼借塞尔柱军迫哈萨之卡尔马特人投降。', **C)
ev('Seljuk siege of Baghdad (1157)', '塞尔柱围巴格达（1157年）', 'evt.siege', 1157, 1157, [(ABR, 'party', '')], 'Sultan Muhammad II besieged Baghdad and failed against al-Muqtafi\'s troops.', '苏丹穆罕默德二世围巴格达，为穆克塔菲之军所拒。')
ev('Siege of Baghdad (1258)', '巴格达之围（1258年）', 'evt.siege', 1258, 1258, [(ABR, 'affected', 'end'), (MONG, 'party', '')], 'Hulagu\'s Mongol army took and sacked Baghdad and put al-Musta\'sim to death.', '旭烈兀之蒙古军攻陷并劫掠巴格达，处死穆斯台绥姆。', src='enwiki;' + BABB, certainty='certain')
if A6:
    ev('Battle of the Ukhaidhirids and the Qarmatians', '乌海迪尔家与卡尔马特人之战', 'evt.battle', 928, 928, [(UKH, 'affected', 'phase'), (QARM, 'party', '')],
       'Isma\'il ibn Yusuf and several of his family were killed fighting the Qarmatians.', '伊斯玛仪·本·优素福与其族人数名与卡尔马特人交战而死。')
else:
    ev('Battle of the Ukhaidhirids and the Qarmatians', '乌海迪尔家与卡尔马特人之战', 'evt.battle', 928, 928, [(UKH, 'affected', 'end'), (QARM, 'party', '')],
       'Isma\'il ibn Yusuf and several of his family were killed fighting the Qarmatians; the amirate became subordinate to them.', '伊斯玛仪·本·优素福与其族人数名与卡尔马特人交战而死；酋长国自此隶属之。')
if A7:
    ev('Wajihid attacks on Basra', '瓦吉赫家攻巴士拉', 'evt.war', 943, 952, [(WAJ, 'party', ''), (BUY, 'party', '')],
       'The Wajihid fleet took al-Ubulla (943) but was destroyed by the Baridis; a second attack with the Qarmatians (951/2) was beaten by Mu\'izz al-Dawla\'s vizier al-Muhallabi.', '瓦吉赫舰队取乌布拉（943年）而为巴里迪家所毁；与卡尔马特人二度来攻（951/2年）为穆仪兹·道拉之维齐尔穆哈拉比所败。')
if A5:
    ev('Najdat occupation of Oman', '纳吉达派占领阿曼', 'evt.invasion', 686, 686, [(JUL, 'affected', ''), (NAJ, 'party', '')],
       'Najda\'s lieutenant Atiyya took Oman from Abbad ibn Abd and his sons for a few months; Sa\'id and Sulayman then killed his deputy and recovered it.', '纳吉达部将阿蒂亚自阿巴德·本·阿卜德父子手中取阿曼数月；其后赛义德与苏莱曼杀其副手而复之。')

# ------------------------------------------------------------------ 7. records (exclusions.csv)
REC = [dict(name_en='Buyid governors of Oman (the Mukramids)', name_zh='白益王朝之阿曼总督（穆克拉姆家）', start=967, end=1051, outcome='i5_v1', related_polity_id=BUY, source=W,
            reason_en='Tested (S184 C138): after the Wajihids the Buyids made Oman a province (967); the Mukramid house governed Sohar for them until the mid-11th century (Piacentini\'s "Daylami interlude", 967–1051): governors appointed by the Buyid amirs (V1) (S195)',
            reason_zh='经检验（S184 C138）：瓦吉赫家之后白益家以阿曼为行省（967年）；穆克拉姆家为其治苏哈尔至11世纪中叶（皮亚琴蒂尼所称“德莱木插曲”，967—1051年）：白益埃米尔所任命之总督（V1）（S195）')]
if not A3:
    REC += [dict(name_en='Zubayrid caliphate', name_zh='祖拜尔哈里发国', start=683, end=692, outcome='defer', related_polity_id=UMAY, source='enwiki;' + BZUB,
                 reason_en='Not screened in S184: Abd Allah ibn al-Zubayr\'s caliphate at Mecca, recognised in most provinces 684–691; left for a later screen (S195 D3 b)',
                 reason_zh='S184未筛选：阿卜杜拉·本·祖拜尔于麦加之哈里发国，684—691年多数行省承认；留待日后筛选（S195 D3 b）'),
            dict(name_en='Najdat emirate', name_zh='纳吉达酋长国', start=685, end=693, outcome='defer', related_polity_id=UMAY, source=W,
                 reason_en='Not screened in S184: the Kharijite state of Najda ibn Amir in al-Yamama and Bahrayn; left for a later screen (S195 D3 b)',
                 reason_zh='S184未筛选：纳吉达·本·阿米尔于叶麻麦与巴林之哈瓦利吉国家；留待日后筛选（S195 D3 b）')]
if not A5:
    REC.append(dict(name_en='Julandid kings of Oman', name_zh='阿曼朱兰达诸王', start=630, end=700, outcome='i5_v1', related_polity_id=RASH, source='enwiki;' + BOSJ,
                    reason_en='S184 C123 (first part): with the extension of Muslim control the Julanda chiefs became representatives of the Medinan government (Bosworth) and paid the alms tax; recorded i5_v1 (S195 D5 b)',
                    reason_zh='S184 C123（第一部分）：穆斯林控制扩展后朱兰达首领成为麦地那政府之代表（博斯沃思）并缴天课；记为i5_v1（S195 D5 b）'))
if not A6:
    REC.append(dict(name_en='Ukhaidhirid amirs under the Qarmatians', name_zh='卡尔马特宗主下之乌海迪尔埃米尔', start=928, end=1051, outcome='i5_v1', related_polity_id=QARM, source=W,
                    reason_en='After Isma\'il ibn Yusuf\'s death in battle with the Qarmatians (928) the amirate became subordinate to them; the amirs are attested to 1051 (S195 D6 b)',
                    reason_zh='伊斯玛仪·本·优素福与卡尔马特人交战而死（928年）后酋长国隶属之；埃米尔见于记载至1051年（S195 D6 b）'))
if not A7:
    REC.append(dict(name_en='Wajihids of Sohar', name_zh='苏哈尔之瓦吉赫家', start=926, end=962, outcome='i5_v1', related_polity_id=QARM, source='enwiki;' + SALW,
                    reason_en='S184 C138 (tested): the Wajihids recognised the Qarmatians and the Abbasids in turn; recorded i5_v1 (S195 D7 b)',
                    reason_zh='S184 C138（检验）：瓦吉赫家先后奉卡尔马特人与阿拔斯为宗主；记为i5_v1（S195 D7 b）'))
for r in REC:
    d.add_exclusion(start_precision='circa', end_precision='circa', region_id=WA, **r)

# ------------------------------------------------------------------ 8. administrations (W10): none — the lands pass to polities in the data (the Umayyads, Abbasids, Buyids, Uyunids, Najahids, Mongols)

# ------------------------------------------------------------------ 9. relations
REL = [(RASH, UMAY, 'merged_into', 661, '', 'Hasan abdicated in favour of Mu\'awiya.', '哈桑让位于穆阿维叶。', 'certain'),
       (UMAY, ABB, 'merged_into', 750, '', 'The Abbasid revolution overthrew the Umayyads.', '阿拔斯革命推翻倭马亚家。', 'certain'),
       (ABB, BUY, 'merged_into', 945, '', 'The Buyids took Baghdad; the caliphs kept their title under them.', '白益家取巴格达；哈里发于其下保留称号。', 'certain'),
       (ABR, MONG, 'merged_into', 1258, '', 'Hulagu\'s Mongols conquered Baghdad.', '旭烈兀之蒙古军征服巴格达。', 'certain'),
       (ZIY, ABB, 'vassal_of', ZI_START, 945, 'The khutba was recited for the Abbasids.', '以阿拔斯之名诵呼图白。', 'probable'),
       (ZIY, NAJH, 'succeeded_by', '', '', 'Najah, a slave of the Ziyadid court, founded the Najahid dynasty (1022).', '齐亚德宫廷奴隶纳贾赫建纳贾赫王朝（1022年）。', 'probable'),
       (QARM, UYUN, 'merged_into', 1077, '', 'The Uyunids took al-Ahsa.', '乌尤尼家取哈萨。', 'probable'),
       (YUF, ABB, 'vassal_of', 847, 945, 'The Yu\'firids recited the khutba for the Abbasids; caliphal diploma 873.', '尤菲尔家以阿拔斯之名诵呼图白；873年哈里发敕书。', 'probable'),
       (YUF, FAT, 'vassal_of', 989, 997, 'Abdallah ibn Qahtan transferred the khutba to the Fatimids.', '阿卜杜拉·本·盖赫坦改以法蒂玛之名诵呼图白。', 'disputed'),
       (IM1, ABB, 'merged_into', 751, '', 'The Abbasid army killed the imam at Julfar.', '阿拔斯军于朱尔法尔杀伊玛目。', 'probable'),
       (IM2, ABB, 'merged_into', 893, '', 'Muhammad ibn Nur conquered Oman for the caliph.', '穆罕默德·本·努尔为哈里发征服阿曼。', 'probable')]
if A1:
    pass
else:
    REL.append((MED, RASH, 'succeeded_by', 632, '', 'The community chose Abu Bakr as caliph.', '社群推阿布·伯克尔为哈里发。', 'certain'))
if A2:
    REL.append((UMAY, RASH, 'split_from', 658, '', 'Mu\'awiya was proclaimed caliph by the Syrians.', '叙利亚人拥穆阿维叶为哈里发。', 'probable'))
if A3:
    REL += [(ZUB, UMAY, 'split_from', 683, '', 'Ibn al-Zubayr declared himself caliph after Yazid I\'s death.', '雅兹德一世卒后伊本·祖拜尔自称哈里发。', 'certain'),
            (ZUB, UMAY, 'merged_into', 692, '', 'Abd al-Malik\'s army took Mecca.', '阿卜杜勒·马利克之军取麦加。', 'certain'),
            (NAJ, ZUB, 'split_from', 685, '', 'The Kharijites of al-Yamama broke with Ibn al-Zubayr.', '叶麻麦哈瓦利吉派与伊本·祖拜尔决裂。', 'probable'),
            (NAJ, UMAY, 'merged_into', 693, '', 'The Umayyads defeated Abu Fudayk.', '倭马亚败阿布·福代克。', 'probable')]
if A5:
    REL += [(JUL, RASH, 'vassal_of', 630, 661, 'The Julanda accepted Islam and paid the alms tax to Medina.', '朱兰达奉伊斯兰教并向麦地那缴天课。', 'probable'),
            (JUL, UMAY, 'vassal_of', 661, 700, 'Nominal Umayyad suzerainty; Oman outside direct Umayyad rule.', '倭马亚名义宗主；阿曼不在倭马亚直接统治之下。', 'disputed'),
            (JUL, UMAY, 'merged_into', 700, '', 'Al-Hajjaj\'s generals conquered Oman.', '哈贾吉诸将征服阿曼。', 'probable')]
    if not A1:
        REL[-3] = (JUL, RASH, 'vassal_of', 632, 661, 'Abd swore fealty to Abu Bakr and the Julanda paid the alms tax.', '阿卜德向阿布·伯克尔宣誓效忠，朱兰达缴天课。', 'probable')
        REL.append((JUL, MED, 'vassal_of', 630, 632, 'The Julanda accepted Islam and Muhammad\'s agent Amr ibn al-As.', '朱兰达奉伊斯兰教并接纳穆罕默德之使者阿慕尔·本·阿斯。', 'probable'))
if A6:
    REL.append((UKH, QARM, 'vassal_of', 928, 1051, 'The amirate probably acknowledged the Qarmatians after 928.', '928年后酋长国或奉卡尔马特人为宗主。', 'disputed'))
else:
    REL.append((UKH, QARM, 'merged_into', 928, '', 'The amirate became subordinate to the Qarmatians.', '酋长国隶属卡尔马特人。', 'disputed'))
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-17); flags: none attested (§7c strict)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(RASH, 'Rashidun Caliphate', 'same', 'Q12490507', f'Snapshots 633–665 (2,543–7,090 thousand km²); the data has {622 if A1 else 632}–661 (date_check: Cliopatria starts at 633 and runs to 665)',
   f'快照633—665年（254.3万至709万平方公里）；本数据为{622 if A1 else 632}—661年（date_check：Cliopatria始于633年，延至665年）')
if not A1:
    pass
CW(UMAY, 'Umayyad Caliphate', 'same', 'Q8575586', f'Snapshots 656–756 (387–9,879 thousand km²; 656–660 Mu\'awiya\'s Syria; 751–756 the Andalusian remnant); the data has {UM_START}–750 (date_check: Cliopatria starts at 656 and runs to 756)',
   f'快照656—756年（38.7万至987.9万平方公里；656—660年为穆阿维叶之叙利亚，751—756年为安达卢斯残部）；本数据为{UM_START}—750年（date_check：Cliopatria始于656年，延至756年）')
CW(ABB, 'Abbasid Caliphate', 'part', 'Q12536', 'The years 750–945 of Cliopatria\'s "Abbasid Caliphate" (750–1259; 2,113–8,151 thousand km² to 946, then 1,428–1,577 thousand km² for 947–969 and 168 thousand km² from 1202)',
   'Cliopatria“Abbasid Caliphate”（750—1259年；至946年为211.3万至815.1万平方公里，947—969年为142.8万至157.7万，1202年起为16.8万）之750—945年部分')
CW(ABR, 'Abbasid Caliphate', 'part', 'Q12536', 'The years 1152–1258 of Cliopatria\'s "Abbasid Caliphate" (snapshots 1202–1259, 168 thousand km²; none for 1152–1201)',
   'Cliopatria“Abbasid Caliphate”之1152—1258年部分（快照1202—1259年，16.8万平方公里；1152—1201年无）')
CW(ZIY, 'Ziyadid dynasty', 'same', 'Q207017', f'Snapshots 866–1138 (215.4 thousand km² to 1055, then 140.6, 134.9 and 8.3); the data has {ZI_START}–1018 (date_check: Cliopatria runs to 1138)',
   f'快照866—1138年（至1055年为21.54万平方公里，其后14.06万、13.49万与0.83万）；本数据为{ZI_START}—1018年（date_check：Cliopatria延至1138年）')
CW(QARM, 'Qarmatians', 'same', 'Q138803', 'Snapshots 899–1071 (64.9 thousand km² to 979, then 6.7); the data has 899–1077 (date_check: Cliopatria stops at 1071)',
   '快照899—1071年（至979年为6.49万平方公里，其后0.67万）；本数据为899—1077年（date_check：Cliopatria止于1071年）')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #10 Abbasid Caliphate 810–861 (kept on P00313-02,
#     grades and lines as in the rubric), #11 Ottoman Empire, #13 Mongol Empire, #9 Achaemenid Empire, #6 Western Qin (typical small state).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def le(grade_, en, zh):
    return g(grade_, 'Limited evidence; ' + en, '证据有限；' + zh)
SCo = g('C', 'Ordinary for medieval Arabia.', '中世纪阿拉伯半岛之一般水平。')
GC = g('C', 'Hereditary rule with a small court.', '世袭统治，宫廷规模小。')
CU = g('C', 'Ordinary output in the regional tradition.', '地区传统中之一般成就。')
TC = g('C', 'The usual technology of its region.', '本地区通行之技术。')
TRI = g('C', 'Local wars only.', '仅有地方战事。')
CB = g('B', 'Irrigated Iraq and Egypt, the Indian Ocean and caravan trade.', '灌溉之伊拉克与埃及，印度洋与商队贸易。')
TB = g('B', 'Qanats, dams and paper; the techniques of the conquered empires.', '坎儿井、水坝与纸张；被征服诸帝国之技术。')
SB = g('B', 'Stipends from the diwan; towns prosper, slaves and dhimmis below.', '迪万之俸给；城镇繁荣，奴隶与齐米居下。')
RT = {}
RT[RASH] = ([CC(le('C', 'the oasis and caravan economy of the Hejaz.', '汉志之绿洲与商队经济。'), g('B', 'Won Badr and the Trench; Mecca surrendered (630).', '胜白德尔与壕沟；麦加投降（630年）。'),
                g('A', 'The Qur\'an and a new religion that united Arabia.', '《古兰经》与统一阿拉伯之新宗教。'), TC, g('B', 'The Constitution of Medina and the tribal treaties.', '《麦地那宪章》与部落条约。'),
                g('B', 'Alms tax (zakat) for the poor of the community.', '济社群贫者之天课。'))] if A1 else []) + [
    CC(CB, g('S', 'Broke Byzantium (the Yarmuk) and the Sasanians (al-Qadisiyya, Nahavand) within a decade.', '十年内破拜占庭（雅尔穆克）与萨珊（卡迪西亚、纳哈万德）。'),
       g('A', 'The Qur\'an and Arabic carried from Egypt to Iran.', '《古兰经》与阿拉伯语传至埃及与伊朗。'), TB, g('A', 'Umar\'s diwan, the garrison cities and the governors.', '欧麦尔之迪万、驻军城与总督。'), SB),
    CC(CB, g('A', 'Took Fars, Khurasan and Ifriqiya; the first Arab fleet.', '取法尔斯、呼罗珊与伊弗里基叶；首支阿拉伯舰队。'), g('A', 'The official recension of the Qur\'an.', '《古兰经》官方定本。'), TB,
       g('B', 'Nepotism and provincial discontent.', '任人唯亲与诸省不满。'), SB),
    CC(g('B', 'Revenues divided by the civil war.', '内战分割税收。'), g('C', 'Muslim armies fought each other at the Camel and Siffin.', '穆斯林军于骆驼与隋芬自相交战。'), g('B', 'The schism of the Shi\'a and the Kharijites.', '什叶派与哈瓦利吉派之分裂。'), TB,
       g('D', 'Civil war split the caliphate in two.', '内战使哈里发国一分为二。'), g('C', 'War and the Kharijite risings.', '战争与哈瓦利吉起事。'))]
if not A1:
    RT[MED] = [CC(le('C', 'the oasis and caravan economy of the Hejaz.', '汉志之绿洲与商队经济。'), g('B', 'Won Badr and the Trench; Mecca surrendered (630).', '胜白德尔与壕沟；麦加投降（630年）。'),
                  g('A', 'The Qur\'an and a new religion that united Arabia.', '《古兰经》与统一阿拉伯之新宗教。'), TC, g('B', 'The Constitution of Medina and the tribal treaties.', '《麦地那宪章》与部落条约。'),
                  g('B', 'Alms tax (zakat) for the poor of the community.', '济社群贫者之天课。'))]
UA = g('A', 'The Mediterranean and Indian Ocean trade under one fiscal system.', '地中海与印度洋贸易统于一财政体系。')
RT[UMAY] = [CC(UA, g('A', 'Besieged Constantinople and took Ifriqiya and Khurasan.', '围君士坦丁堡，取伊弗里基叶与呼罗珊。'), g('B', 'Greek and Persian traditions beside Arabic.', '希腊与波斯传统与阿拉伯并存。'), TB,
               g('A', 'Mu\'awiya\'s Syrian army and hereditary succession.', '穆阿维叶之叙利亚军与世袭继承。'), SB),
            CC(g('B', 'Revenue cut by the civil war.', '内战削减税收。'), g('B', 'Fought the Zubayrids, Mukhtar and the Kharijites.', '与祖拜尔家、穆赫塔尔及哈瓦利吉派交战。'), g('B', 'Arabic poetry and the early sects.', '阿拉伯诗歌与早期教派。'), TB,
               g('C', 'Three caliphs in two years; most provinces lost for a time.', '两年三易哈里发；多数行省一度失去。'), g('C', 'Civil war and sieges of the holy cities.', '内战与圣城之围。')),
            CC(g('S', 'The first Islamic coinage circulating from Spain to the Indus.', '首批伊斯兰钱币流通自西班牙至印度河。'), g('S', 'Conquered Spain, Sindh and Transoxiana.', '征服西班牙、信德与河中。'),
               g('A', 'The Dome of the Rock and the Great Mosque of Damascus.', '圆顶清真寺与大马士革大清真寺。'), TB, g('A', 'Arabic administration and al-Hajjaj\'s governorate of the East.', '阿拉伯语行政与哈贾吉之东方总督府。'), SB),
            CC(UA, g('B', 'Defeats at the Defile, Tours and in the Berber revolt.', '败于山口、图尔与柏柏尔起事。'), g('A', 'Desert palaces and the Umayyad court culture.', '沙漠宫殿与倭马亚宫廷文化。'), TB,
               g('A', 'Hisham\'s fiscal centralisation.', '希沙姆之财政集中。'), SB),
            CC(g('B', 'Revenue lost to rebellion.', '税收因叛乱流失。'), g('C', 'Lost to the Abbasids at the Zab.', '于扎卜河败于阿拔斯家。'), CU, TB, g('D', 'Four caliphs and civil war in six years.', '六年四易哈里发并内战。'),
               g('C', 'Civil war across the provinces.', '诸省内战。'))]
if A3:
    RT[ZUB] = [CC(g('B', 'The revenues of Iraq under Mus\'ab.', '穆斯阿卜治下伊拉克之税收。'), g('B', 'Held Iraq against Mukhtar and Syria for years.', '多年据伊拉克以抗穆赫塔尔与叙利亚。'), CU, TC,
                  g('C', 'Nominal recognition beyond the Hejaz.', '汉志以外仅名义承认。'), g('C', 'Civil war and sieges of Mecca.', '内战与麦加之围。'))]
    RT[NAJ] = [CC(le('C', 'oases, estates and tribute.', '绿洲、庄园与贡赋。'), g('B', 'Beat a Zubayrid army; took tribute from Yemen and Hadramawt.', '败祖拜尔军；取也门与哈德拉毛之贡。'), CU, TC,
                  g('C', 'An elected leader killed by his followers.', '民选领袖为追随者所杀。'), SCo)]
AS_ = g('A', 'Hospitals, waqf and the urban water supply of Baghdad.', '医院、瓦克夫与巴格达城市供水。')
RT[ABB] = [CC(g('A', 'Baghdad on the trade routes from the Atlantic to China.', '巴格达居自大西洋至中国之商路。'), g('A', 'Won the Zab and Talas (751).', '胜扎卜河与怛罗斯（751年）。'), g('A', 'Baghdad and the beginnings of the translation movement.', '巴格达与翻译运动之肇始。'),
              g('A', 'Paper-making at Baghdad (from 794 at the latest) and canal irrigation.', '巴格达造纸（至迟794年起）与运河灌溉。'), g('A', 'The vizierate and the diwans.', '维齐尔制与诸迪万。'), g('B', 'Stipends and the waqf; heavy taxation of the Sawad.', '俸给与瓦克夫；萨瓦德重税。')),
           CC(g('S', 'Baghdad the largest market of western Eurasia; the dinar and dirham.', '巴格达为欧亚西部最大市场；第纳尔与迪尔汗。'), g('A', 'Campaigns into Anatolia; Byzantium paid tribute.', '远征安纳托利亚；拜占庭纳贡。'),
              g('A', 'Court poetry, law schools and the early translations.', '宫廷诗歌、法学派与早期译述。'), g('A', 'Paper mills and observatories.', '造纸作坊与天文台。'), g('A', 'The Barmakid vizierate.', '巴尔马克家之维齐尔制。'), g('A', 'The bimaristan of Baghdad and waqf.', '巴格达医院与瓦克夫。')),
           CC(g('S', 'Baghdad was the centre of a trade and currency system from the Atlantic to China (dinar and dirham).', '巴格达为自大西洋至中国的贸易与货币体系中心（第纳尔、迪尔汗）。'),
              g('B', 'Largely defensive in this phase; the Amorium campaign (838) was a raid, not a conquest.', '本阶段以守为主；阿莫里乌姆之役（838年）属袭掠而非征服。'),
              g('S', 'The House of Wisdom translated and extended Greek, Persian and Indian learning for the Islamic world and medieval Europe.', '智慧宫翻译并发展希腊、波斯、印度学术，惠及伊斯兰世界与中世纪欧洲。'),
              g('A', 'Paper mills, al-Khwarizmi\'s algebra and astronomy at the world frontier.', '造纸作坊、花拉子米代数学与天文学处于世界前沿。'),
              g('A', 'Diwan bureaucracy and the vizierate; the Turkic guards of Samarra later undermined it.', '迪万官僚与维齐尔制度；萨迈拉突厥禁军其后削弱中央。'),
              g('A', 'Hospitals (bimaristans), urban water supply and charitable endowments (waqf).', '医院（比马里斯坦）、城市供水与宗教慈善基金（瓦克夫）。')),
           CC(g('B', 'Tax collection lapsed; the treasury empty.', '税收废弛；国库空虚。'), g('C', 'Turkic factions fought each other at Samarra.', '突厥派系于萨迈拉相争。'), g('A', 'Al-Kindi and the scholars of Baghdad.', '铿迪与巴格达学者。'),
              g('A', 'Samarra\'s lustre ware and astronomy.', '萨迈拉之虹彩陶与天文学。'), g('D', 'Four caliphs made and murdered by the guards.', '四位哈里发为禁军所立所弑。'), g('B', 'Hospitals and waqf in Baghdad.', '巴格达之医院与瓦克夫。')),
           CC(g('B', 'The Sawad wasted by the Zanj war.', '萨瓦德为赞吉之战所毁。'), g('B', 'Crushed the Zanj after fourteen years.', '十四年后平赞吉。'), g('A', 'Al-Tabari, al-Bukhari and the scholars of the age.', '塔巴里、布哈里及当世学者。'),
              g('A', 'Lustre ceramics and Samarra architecture.', '虹彩陶与萨迈拉建筑。'), g('B', 'Al-Muwaffaq\'s regency held the core.', '穆瓦法格摄政保住核心。'), g('C', 'The Zanj war devastated lower Iraq.', '赞吉之战毁下伊拉克。')),
           CC(g('B', 'Recovered revenues of Syria and Egypt.', '收复叙利亚与埃及之税收。'), g('A', 'Retook Jazira, Syria and Egypt (905).', '复取贾兹拉、叙利亚与埃及（905年）。'), g('A', 'Baghdad\'s scholarship (al-Tabari).', '巴格达之学术（塔巴里）。'),
              g('A', 'Baghdad\'s paper and instruments.', '巴格达之纸张与仪器。'), g('B', 'A brief recovery of central control.', '中央控制短暂恢复。'), AS_),
           CC(g('B', 'Revenue farmed out and the treasury in crisis.', '税收包出，国库危机。'), g('C', 'Lost to the Qarmatians, who sacked Mecca.', '败于卡尔马特人，后者劫掠麦加。'), g('A', 'Al-Razi and the hospitals of Baghdad.', '拉齐与巴格达医院。'),
              g('A', 'Medicine and astronomy at the world frontier.', '医学与天文学处于世界前沿。'), g('C', 'Viziers and generals in rapid rotation.', '维齐尔与将领更替频繁。'), AS_),
           CC(g('C', 'Iraq\'s revenues fought over by the amirs.', '诸埃米尔争夺伊拉克税收。'), g('C', 'Amirs fought each other; the Buyids took Baghdad.', '诸埃米尔相争；白益取巴格达。'), CU, g('B', 'The Baghdad tradition continues.', '巴格达传统延续。'),
              g('D', 'The caliph a figurehead under rival amirs.', '哈里发为相争诸埃米尔之傀儡。'), g('C', 'Disorder in Baghdad.', '巴格达动乱。'))]
RT[ABR] = [CC(g('B', 'The Sawad and Baghdad\'s markets.', '萨瓦德与巴格达之市场。'), g('B', 'Repelled the Seljuk siege (1157).', '击退塞尔柱之围（1157年）。'), g('A', 'Baghdad\'s madrasas and the Hanbali scholars.', '巴格达之经学院与罕百里学者。'), TB,
              g('B', 'The caliph\'s own army and viziers.', '哈里发自有之军队与维齐尔。'), g('B', 'Waqf, hospitals and madrasas.', '瓦克夫、医院与经学院。')),
           CC(g('B', 'Baghdad\'s trade and Khuzestan.', '巴格达贸易与胡齐斯坦。'), g('B', 'Took Khuzestan and parts of western Iran.', '取胡齐斯坦与伊朗西部部分地区。'), g('A', 'The futuwwa orders and al-Nasir\'s patronage.', '富图瓦团与纳西尔之庇护。'), TB,
              g('A', 'Al-Nasir\'s long reign and caliphal diplomacy.', '纳西尔之长久在位与哈里发外交。'), g('B', 'Waqf, hospitals and madrasas.', '瓦克夫、医院与经学院。')),
           CC(g('B', 'Baghdad\'s trade.', '巴格达贸易。'), g('C', 'Fell to the Mongols (1258).', '亡于蒙古（1258年）。'), g('A', 'The Mustansiriya madrasa (1234).', '穆斯坦绥里耶学院（1234年）。'), TB,
              g('B', 'A small state run by viziers.', '由维齐尔主持之小国。'), g('B', 'Waqf, hospitals and madrasas.', '瓦克夫、医院与经学院。'))]
ZT = g('B', 'Red Sea and Indian trade through the Tihama ports.', '经帖哈麦诸港之红海与印度贸易。')
RT[ZIY] = ([CC(ZT, g('B', 'Won the Tihama from the tribes.', '自诸部手中取帖哈麦。'), CU, TC, g('C', 'The caliph\'s amir.', '哈里发之埃米尔。'), SCo)] if not A4 else []) + [
    CC(ZT, g('C', 'Lost the highlands; Zabid sacked (904).', '失山区；宰比德遭劫（904年）。'), CU, TC, GC, SCo),
    CC(g('B', 'Revenues of a million dinars in 976 (Umara).', '976年岁入百万第纳尔（乌马拉）。'), g('C', 'Zabid sacked by the Yu\'firids (989).', '宰比德为尤菲尔家所劫（989年）。'), CU, TC, g('C', 'Figurehead amirs under mamluk regents.', '马穆鲁克摄政下之傀儡埃米尔。'),
       g('B', 'Wells, canals and roads of al-Husayn ibn Salama.', '侯赛因·本·萨拉马之井、渠与道路。'))]
RT[QARM] = [CC(g('B', 'Date estates of al-Ahsa and Qatif.', '哈萨与卡提夫之椰枣庄园。'), g('B', 'Raided the pilgrim routes and Basra.', '劫掠朝觐路线与巴士拉。'), CU, TC, g('C', 'A missionary\'s state with a council.', '宣教师之国，设议会。'), SCo),
            CC(g('B', 'Tribute from Baghdad and the pilgrims.', '巴格达与朝觐者之贡赋。'), g('A', 'Nearly took Baghdad (927) and sacked Mecca (930).', '几取巴格达（927年），劫掠麦加（930年）。'), CU, TC, g('C', 'Joint rule of the brothers.', '兄弟共治。'),
               g('B', 'Interest-free loans and tax exemptions for the community (Nasir-i Khusraw).', '社群之无息借贷与免税（纳西尔·霍斯陆）。')),
            CC(g('C', 'Thirty thousand slaves on the estates; tribute lost.', '庄园奴隶三万；贡赋丧失。'), g('C', 'Lost the islands and the coast.', '失诸岛与海岸。'), CU, TC, g('C', 'A council of six sayyids.', '六领袖议会。'),
               g('B', 'Loans without interest and tax exemptions (Nasir-i Khusraw, 1051).', '无息借贷与免税（纳西尔·霍斯陆，1051年）。'))]
if A5:
    RT[JUL] = [CC(le('C', 'Oman\'s oases, copper and Sohar\'s trade.', '阿曼之绿洲、铜与苏哈尔之贸易。'), g('C', 'Beat Laqit at Dibba and twice repelled al-Hajjaj.', '于迪巴败拉基特，两度击退哈贾吉。'), CU, TC, GC, SCo)]
RT[IM1] = [CC(le('C', 'Oman\'s oases and Sohar.', '阿曼之绿洲与苏哈尔。'), g('C', 'Beat the Sufrites; fell to the Abbasids.', '败苏夫里派；亡于阿拔斯。'), CU, TC, g('C', 'An elected imam.', '民选伊玛目。'), SCo)]
RT[IM2] = [CC(g('C', 'Falaj irrigation and Sohar\'s trade.', '法拉吉灌溉与苏哈尔贸易。'), TRI, g('B', 'The Ibadi scholarship of Nizwa.', '奈兹瓦之伊巴德学术。'), TC, g('B', 'Imams elected and checked by the ulama.', '学者推举并制衡之伊玛目。'), SCo),
           CC(g('C', 'Falaj irrigation and Sohar\'s trade.', '法拉吉灌溉与苏哈尔贸易。'), g('C', 'Factional war; fell to Muhammad ibn Nur.', '派系战争；亡于穆罕默德·本·努尔。'), g('B', 'The Ibadi scholarship of Nizwa.', '奈兹瓦之伊巴德学术。'), TC,
              g('C', 'The deposition of al-Salt led to civil war.', '萨勒特被废引发内战。'), g('C', 'Civil war among the tribes.', '诸部内战。'))]
YC = g('C', 'Highland farming and Sanaa\'s markets.', '山区农业与萨那市场。')
RT[YUF] = [CC(YC, TRI, CU, TC, GC, SCo), CC(YC, g('C', 'Lost Sanaa to the Fatimid da\'is; held Shibam.', '失萨那于法蒂玛宣教师；守希巴姆。'), CU, TC, g('C', 'Family feuds.', '家族内讧。'), SCo),
           CC(YC, g('C', 'Sacked Zabid (989).', '劫掠宰比德（989年）。'), CU, TC, GC, SCo)]
RT[UKH] = [CC(le('C', 'the oases of al-Yamama; emigration.', '叶麻麦之绿洲；人口外流。'), TRI, CU, TC, GC, SCo)] + ([CC(le('C', 'the oases of al-Yamama.', '叶麻麦之绿洲。'), g('C', 'Three or four hundred horsemen (Nasir-i Khusraw).', '三四百骑（纳西尔·霍斯陆）。'), CU, TC, GC, SCo)] if A6 else [])
if A7:
    RT[WAJ] = [CC(g('B', 'Sohar the chief port of the Gulf of Oman.', '苏哈尔为阿曼湾主要港口。'), g('C', 'Two failed attacks on Basra.', '两度攻巴士拉失败。'), CU, TC, GC, SCo)]
RSRC = {RASH: 'enwiki;' + BSIF, UMAY: 'enwiki;' + BSIF, ABB: 'enwiki;' + BABB, ABR: 'enwiki;' + METM, ZIY: 'enwiki;' + BZIY, QARM: 'enwiki;' + IRCA, IM1: 'enwiki;' + BADG,
        IM2: 'enwiki;' + RAWS, YUF: 'enwiki;' + BYAF, UKH: 'enwiki;' + QOMU}
for k_, v_ in ((ZUB, 'enwiki;' + BZUB), (NAJ, W), (JUL, 'enwiki;' + BOSJ), (WAJ, 'enwiki;' + SALW), (None if A1 else MED, W)):
    if k_:
        RSRC[k_] = v_
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid in GRADED:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        rate(sid, gr, RSRC[pid])
for pid in GRADED:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (standards v1.44, V46); Wikidata requests for adds without a QID
import nominal_labels
for pid in GRADED:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
