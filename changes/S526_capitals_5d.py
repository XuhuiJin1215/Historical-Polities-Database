"""S526 - Stage 5d: capitals and places (S525 D1-D8 a). Schema v1.29, standards v1.79.
Goal: every year of every polity has at least a map mark (shape, nearest-year shape, circle or pin).

  P   coordinates for the 96 capital places that had none (place.itinerant keeps none: no fixed capital). From the place's
      Wikidata item (P625) where it is the place itself; from the item of the modern settlement on the site or an enwiki
      article otherwise; placed by hand in the region where the site is not located. New column `places.coord_precision`
      (v1.29): empty = the site, `approx` = an approximate or proposed position, `region` = only the region is known.
  C   63 new places and 72 capital rows with the new role `centre` (v1.29, standards v1.79 §7.3: the realm's centre where no
      capital is known, or an itinerant court's heartland) for the 71 polities that had years without any mark.
  O   7 crosswalk rows to `outline`: their Cliopatria shapes lie away from the polity (capital test, S525 §6; the 5d list).
  M   County of Provence (P02068-02..-05): the area figures came from Cliopatria's "Kingdom of Arles" polygons of 1034-1384,
      which lie in Burgundy (label c. 47.05 N, 4.7 E); re-estimated from the county's extent (S525 D6 a).
  W   accepted warnings: 4 rows no longer raised removed; Kota Batu and Bandar Seri Begawan share Q9279 (one capital, two names).
Run from the repo root:  python changes/S526_capitals_5d.py
"""
import csv, os, sys
sys.path.insert(0, 'scripts')
from edit_ops import Data

SES = 'S526'

def num(x):
    """3 decimals (standards §7.3), written as the workbook export writes numbers (no trailing zeros)."""
    return f'{x:.3f}'.rstrip('0').rstrip('.')

# place_id: (lat, lon, qid or '', precision '', 'approx', 'region', basis)
# basis: 'wd' = Wikidata P625 of the QID; 'wdx:Qnnn' = P625 of another item (a nearby settlement or the site), QID not stored;
#        'enwiki:Title' = enwiki coordinates; 'hand' = placed by hand in the region named in the note
P = {
 'place.afughal':        (30.900, -9.550, '', 'region', 'hand: Haha region, south of Essaouira'),
 'place.akkad':          (33.100, 44.100, '', 'region', 'enwiki:Akkadian Empire (coordinates of the article)'),
 'place.al_ahsa':        (25.429, 49.622, 'Q311341', 'approx', 'wd'),
 'place.alula':          (11.965, 50.756, 'Q448076', '', 'wd'),
 'place.ardara':         (40.622, 8.810, 'Q390138', '', 'wd'),
 'place.attilas_court':  (46.900, 20.200, '', 'region', 'hand: Great Hungarian Plain east of the Tisza'),
 'place.bandar_seri_begawan': (4.890, 114.942, 'Q9279', '', 'enwiki:Bandar Seri Begawan'),
 'place.beitian':        (41.300, 69.300, '', 'region', 'hand: middle Syr Darya near Tashkent (Pulleyblank)'),
 'place.birgi':          (38.255, 28.065, 'Q2220449', '', 'wd'),
 'place.birnin_lalle':   (14.429, 6.763, 'Q737042', 'approx', 'wd'),
 'place.birnin_zamfara': (13.200, 6.400, '', 'region', 'hand: east of Isa, Sokoto State'),
 'place.bono_manso':     (7.701, -1.846, '', '', 'enwiki:Bono Manso'),
 'place.bougoula':       (10.783, -6.917, 'Q2553533', 'approx', 'wd'),
 'place.boulebane':      (14.275, -12.456, 'Q25272384', '', 'wd'),
 'place.buali':          (-4.656, 11.811, 'Q48989691', '', 'wd'),
 'place.chigu':          (42.450, 77.300, '', 'region', 'hand: Issyk-Kul basin'),
 'place.culhuacan':      (19.340, -99.108, '', '', 'wdx:Q11159224'),
 'place.danyang_chu':    (33.138, 111.482, '', 'approx', 'wdx:Q1237536 (Xichuan County)'),
 'place.diangounte':     (14.545, -9.513, 'Q2688657', '', 'wd'),
 'place.dutsi':          (12.780, 6.790, '', 'approx', 'hand: Zurmi, Zamfara State'),
 'place.ekallatum':      (35.500, 43.250, '', 'region', 'hand: Tigris just north of Assur'),
 'place.fez':            (34.043, -5.003, 'Q80985', '', 'wd'),
 'place.gaya':           (11.888, 3.447, 'Q766896', '', 'wd'),
 'place.gbara':          (9.150, 6.100, '', 'region', 'hand: Nupe country north of Bida'),
 'place.georgetown':     (6.801, -58.155, 'Q10717', '', 'enwiki:Georgetown, Guyana'),
 'place.goran_rami':     (13.550, 6.250, '', 'region', 'hand: near Sabon Birni, Sokoto State'),
 'place.gorkha':         (28.000, 84.633, 'Q262223', '', 'wd'),
 'place.hail':           (27.517, 41.683, 'Q675568', '', 'wd'),
 'place.hanoi':          (21.025, 105.841, 'Q1858', '', 'wd'),
 'place.hargeisa':       (9.561, 44.067, 'Q168652', '', 'enwiki:Hargeisa'),
 'place.harper':         (4.367, -7.717, 'Q1019486', '', 'wd'),
 'place.iligh':          (29.800, -9.000, '', 'region', 'hand: Tazerwalt, western Anti-Atlas'),
 'place.kamianka':       (47.479, 34.423, 'Q4211418', '', 'wd'),
 'place.kandapurpura':   (16.463, 107.585, '', 'region', 'hand: Huế area'),
 'place.kano':           (12.000, 8.517, 'Q182984', '', 'wd'),
 'place.kansala':        (12.536, -14.195, 'Q137710528', '', 'wd'),
 'place.katsina':        (12.989, 7.601, 'Q937487', '', 'wd'),
 'place.kingston':       (17.971, -76.793, 'Q34692', '', 'wd'),
 'place.kong':           (9.151, -4.610, 'Q1781511', '', 'wd'),
 'place.kukiya':         (14.958, 0.696, 'Q98116474', '', 'wd'),
 'place.kuku':           (36.550, 4.330, '', 'region', 'hand: Aït Yahia, Greater Kabylia'),
 'place.kummanni':       (38.000, 36.000, '', 'region', 'enwiki:Kizzuwatna (coordinates of the article)'),
 'place.lulami':         (12.200, 3.400, '', 'region', 'hand: Dendi, on the Niger in south-western Niger'),
 'place.maghas':         (43.500, 44.500, '', 'region', 'hand: central North Caucasus (Alania)'),
 'place.mapungubwe_hill':(-22.193, 29.239, '', '', 'wdx:Q98085401'),
 'place.maradi':         (13.500, 7.100, 'Q664550', '', 'wd'),
 'place.marubishti':     (33.500, 48.000, '', 'region', 'hand: Luristan'),
 'place.mascara':        (35.400, 0.133, 'Q545707', '', 'wd'),
 'place.matsnaberd':     (40.520, 46.080, '', 'region', 'hand: Dashkasan district'),
 'place.mboul':          (15.807, -15.453, 'Q16542167', 'approx', 'wd'),
 'place.memphis':        (29.845, 31.251, 'Q5715', '', 'wd'),
 'place.merida':         (20.967, -89.624, 'Q165204', '', 'enwiki:Mérida, Yucatán'),
 'place.milot':          (19.605, -72.219, 'Q1257589', '', 'wd'),
 'place.moroni':         (-11.704, 43.254, 'Q3901', '', 'wd'),
 'place.nassau':         (25.078, -77.339, 'Q2467', '', 'wd'),
 'place.nay_pyi_taw':    (19.748, 96.115, 'Q37400', '', 'wd'),
 'place.ndiourbel':      (16.500, -15.600, '', 'region', 'hand: north bank of the lower Senegal'),
 'place.niani':          (11.380, -8.384, 'Q3339489', 'approx', 'wd'),
 'place.njimi':          (14.100, 15.300, '', 'region', 'hand: Kanem, north-east of Lake Chad'),
 'place.nsheng':         (-4.840, 21.570, '', 'approx', 'wdx:Q2977263 (Mweka)'),
 'place.nupeko':         (9.000, 6.000, '', 'region', 'hand: Nupe country on the Niger'),
 'place.nyala':          (12.050, 24.883, 'Q851576', '', 'wd'),
 'place.onondaga_village':(42.978, -76.198, '', 'approx', 'wdx:Q3708556 (Town of Onondaga)'),
 'place.orefonde':       (16.045, -13.727, 'Q16542458', '', 'wd'),
 'place.ormon_korgon':   (42.753, 78.995, '', 'approx', 'wdx:Q20628885 (San-Tash)'),
 'place.ouara':          (14.227, 20.672, 'Q1974522', '', 'wd'),
 'place.perim':          (36.173, 53.268, 'Q2633317', 'approx', 'wd'),
 'place.priyangu':       (22.860, 87.360, '', 'region', 'wdx:Q5522018 (Garbeta, the proposed site)'),
 'place.qala_chwalan':   (35.850, 45.550, '', 'region', 'hand: Sharbazher, north of Sulaymaniyah'),
 'place.rabouni':        (27.475, -8.087, 'Q19831044', '', 'wd'),
 'place.sais':           (30.965, 30.768, 'Q381038', '', 'wd'),
 'place.san_jose':       (9.933, -84.080, 'Q3070', '', 'enwiki:San José, Costa Rica'),
 'place.santo_domingo':  (18.463, -69.936, 'Q34820', '', 'wd'),
 'place.sharabhapura':   (21.600, 81.900, '', 'region', 'hand: Raipur–Bilaspur area'),
 'place.sigal':          (30.960, 61.860, '', 'region', 'hand: lower Helmand (Sistan)'),
 'place.sokoto':         (13.062, 5.234, 'Q336350', '', 'wd'),
 'place.suktimati':      (25.480, 80.330, '', 'region', 'hand: Banda district'),
 'place.tadaliza':       (18.000, 8.500, '', 'region', 'hand: Aïr Mountains'),
 'place.tamasna':        (33.200, -7.600, '', 'region', 'hand: Atlantic plain between the Bou Regreg and the Oum Er-Rbia'),
 'place.taqali':         (11.850, 31.050, '', 'region', 'hand: north-eastern Nuba Mountains'),
 'place.tarhuntassa':    (36.867, 33.167, '', 'region', 'wdx:Q1068171 (the land of Tarḫuntašša)'),
 'place.tarim':          (16.050, 49.000, 'Q1014010', '', 'wd'),
 'place.timbo':          (10.633, -11.833, 'Q7804739', '', 'wd'),
 'place.tollan_xicocotitlan': (20.064, -99.341, 'Q568672', '', 'wd'),
 'place.toon':           (9.500, 44.200, '', 'region', 'hand: west of Hargeisa'),
 'place.turkistan':      (43.302, 68.269, 'Q848638', '', 'wd'),
 'place.turra':          (13.300, 24.300, '', 'region', 'hand: northern Jebel Marra'),
 'place.turunku':        (10.831, 7.666, '', 'approx', 'wdx:Q94749761 (Turunku ward)'),
 'place.tzintzuntzan':   (19.624, -101.574, 'Q14237615', '', 'wd'),
 'place.uri':            (14.600, 24.300, '', 'region', 'hand: northern Darfur'),
 'place.victoria':       (-4.624, 55.454, 'Q3940', '', 'wd'),
 'place.virapura':       (11.564, 108.989, '', 'region', 'wdx:Q19013 (Phan Rang)'),
 'place.vushtrri':       (42.822, 20.967, 'Q911241', '', 'wd'),
 'place.wassukanni':     (36.800, 40.100, '', 'region', 'hand: upper Khabur (Tell Fakhariya, the likely site)'),
 'place.yuanchuan':      (35.847, 104.111, '', 'approx', 'wdx:Q1339965 (Yuzhong County)'),
 'place.zuba':           (9.096, 7.213, 'Q106514690', '', 'wd'),
}

# New places: id -> (en, zh, modern_en, modern_zh, country, lat, lon, qid, precision, basis)
NEWP = {
 'place.jiu_valley':      ('Jiu valley', '日乌河谷', 'Gorj and Dolj, Oltenia', '奥尔特尼亚', 'ROU', 45.000, 23.300, '', 'region', 'hand'),
 'place.nyanza_rwanda':   ('Nyanza', '尼扬扎', 'Nyanza', '尼扬扎', 'RWA', -2.337, 29.795, '', 'approx', 'wdx:Q2632821'),
 'place.muramvya':        ('Muramvya', '穆拉姆维亚', 'Muramvya', '穆拉姆维亚', 'BDI', -3.250, 29.600, 'Q557529', '', 'wd'),
 'place.west_guizhou':    ('North-western Guizhou', '黔西北', 'Bijie, Guizhou', '贵州毕节', 'CHN', 27.000, 104.800, '', 'region', 'hand'),
 'place.makimuku':        ('Makimuku', '缠向', 'Sakurai, Nara', '奈良县樱井市', 'JPN', 34.546, 135.835, '', 'approx', 'wdx:Q17174404'),
 'place.xar_moron':       ('Xar Moron valley', '西拉木伦河流域', 'Chifeng, Inner Mongolia', '内蒙古赤峰', 'CHN', 43.300, 118.800, '', 'region', 'hand'),
 'place.laoha_valley':    ('Laoha River valley', '老哈河流域', 'Chifeng, Inner Mongolia', '内蒙古赤峰', 'CHN', 42.000, 118.800, '', 'region', 'hand'),
 'place.north_tianshan':  ('Northern foothills of the Tianshan', '天山北麓', 'Xinjiang', '新疆', 'CHN', 44.300, 87.000, '', 'region', 'hand'),
 'place.west_mongolia':   ('Western Mongolia', '蒙古西部', 'Khovd and Uvs', '科布多与乌布苏', 'MNG', 48.000, 91.500, '', 'region', 'hand'),
 'place.zavkhan':         ('Western Khalkha', '喀尔喀西部', 'Zavkhan', '扎布汗', 'MNG', 48.000, 96.500, '', 'region', 'hand'),
 'place.kherlen':         ('Kherlen valley', '克鲁伦河流域', 'Khentii and Dornod', '肯特与东方省', 'MNG', 47.500, 112.500, '', 'region', 'hand'),
 'place.uvs_lake':        ('Uvs Lake basin', '乌布苏湖盆地', 'Uvs', '乌布苏省', 'MNG', 50.300, 92.700, '', 'region', 'hand'),
 'place.turgai':          ('Turgai steppe', '图尔盖草原', 'Kostanay Region', '科斯塔奈州', 'KAZ', 50.000, 64.000, '', 'region', 'hand'),
 'place.emba_ural':       ('Between the Emba and the Ural', '恩巴河与乌拉尔河之间', 'Aktobe and Atyrau', '阿克托别与阿特劳', 'KAZ', 48.000, 55.000, '', 'region', 'hand'),
 'place.se_sumatra':      ('South-eastern Sumatra', '苏门答腊东南部', 'Jambi and South Sumatra', '占碑与南苏门答腊', 'IDN', -2.500, 104.000, '', 'region', 'hand'),
 'place.central_java_coast': ('North coast of Central Java', '中爪哇北岸', 'Pekalongan to Jepara', '北加浪岸至哲帕拉', 'IDN', -6.850, 110.200, '', 'region', 'enwiki:Kalingga kingdom'),
 'place.bandon_bay':      ('Bay of Bandon', '万伦湾', 'Surat Thani', '素叻他尼', 'THA', 9.150, 99.330, '', 'region', 'hand'),
 'place.songkhla':        ('Songkhla', '宋卡', 'Songkhla', '宋卡', 'THA', 7.206, 100.597, 'Q795595', 'approx', 'wd'),
 'place.hoshiarpur':      ('Hoshiarpur', '霍希亚布尔', 'Hoshiarpur', '霍希亚布尔', 'IND', 31.532, 75.917, 'Q928349', 'approx', 'wd'),
 'place.aparanta':        ('Aparanta', '阿波兰多', 'Northern Konkan', '北康坎', 'IND', 19.500, 73.000, '', 'region', 'hand'),
 'place.mekala_hills':    ('Mekala hills', '梅卡拉山', 'Amarkantak', '阿默尔根达格', 'IND', 22.670, 81.750, '', 'region', 'hand'),
 'place.raigama':         ('Raigama', '赖加马', 'Bandaragama, Kalutara District', '卡卢特勒县班达拉加马', 'LKA', 6.710, 80.000, '', 'region', 'hand'),
 'place.enkomi':          ('Enkomi', '恩科米', 'Enkomi', '恩科米', 'CYP', 35.166, 33.870, 'Q22987223', 'approx', 'wd'),
 'place.atuna':           ('Atuna', '阿图纳', 'Kayseri and Niğde', '开塞利与尼代', 'TUR', 38.762, 35.005, '', 'region', 'enwiki:Atuna (state)'),
 'place.wadi_markha':     ('Wadi Markha', '马尔哈河谷', 'Shabwah', '舍卜沃省', 'YEM', 14.800, 46.500, '', 'region', 'hand'),
 'place.kabarda':         ('Kabarda', '卡巴尔达', 'Kabardino-Balkaria', '卡巴尔达-巴尔卡尔', 'RUS', 43.500, 43.600, '', 'region', 'hand'),
 'place.bohemia':         ('Bohemia', '波希米亚', 'Bohemia', '波希米亚', 'CZE', 50.000, 14.400, '', 'region', 'hand'),
 'place.peene_oder':      ('Peene and lower Oder', '佩讷河与奥得河下游', 'Western Pomerania', '西波美拉尼亚', 'DEU', 53.700, 13.500, '', 'region', 'hand'),
 'place.rethra':          ('Rethra', '雷特拉', 'Near the Tollensesee', '托伦塞湖附近', 'DEU', 53.450, 13.200, '', 'region', 'enwiki:Rethra'),
 'place.sarospatak':      ('Sárospatak', '沙罗什保陶克', 'Sárospatak', '沙罗什保陶克', 'HUN', 48.319, 21.567, '', '', 'hand'),
 'place.pembrokeshire':   ('Pembrokeshire', '彭布罗克郡', 'Pembrokeshire', '彭布罗克郡', 'GBR', 51.850, -4.900, '', 'region', 'hand'),
 'place.tintagel':        ('Tintagel', '廷塔杰尔', 'Tintagel', '廷塔杰尔', 'GBR', 50.668, -4.761, 'Q934922', '', 'wd'),
 'place.korce_plain':     ('Korçë plain', '科尔察平原', 'Korçë County', '科尔察州', 'ALB', 40.620, 20.780, '', 'region', 'hand'),
 'place.atbara_confluence': ('Atbara confluence', '阿特巴拉河口', 'River Nile State', '尼罗河州', 'SDN', 17.200, 33.900, '', 'region', 'hand'),
 'place.aures':           ('Aurès', '奥雷斯山区', 'Aurès Mountains', '奥雷斯山', 'DZA', 35.200, 6.500, '', 'region', 'hand'),
 'place.dorsale':         ('Tunisian Dorsal', '突尼斯山脊', 'Kasserine and Siliana', '卡塞林与锡勒亚奈', 'TUN', 35.700, 9.200, '', 'region', 'hand'),
 'place.hodna':           ('Hodna', '霍德纳', 'Hodna basin', '霍德纳盆地', 'DZA', 35.600, 4.600, '', 'region', 'hand'),
 'place.hoggar':          ('Hoggar Mountains', '阿哈加尔山', 'Tamanrasset Province', '塔曼拉塞特省', 'DZA', 23.300, 5.600, '', 'region', 'enwiki:Kel Ahaggar'),
 'place.aleg':            ('Aleg', '阿莱格', 'Aleg', '阿莱格', 'MRT', 17.052, -13.915, 'Q986384', 'approx', 'wd'),
 'place.geneina':         ('Geneina', '朱奈纳', 'Geneina', '朱奈纳', 'SDN', 13.450, 22.450, 'Q311309', '', 'wd'),
 'place.uele_rungu':      ('Uele (Rungu)', '韦莱（伦古）', 'Haut-Uélé', '上韦莱省', 'COD', 3.233, 27.800, '', 'region', 'wdx:Q3513567'),
 'place.gumma_land':      ('Gumma', '古马', 'Jimma Zone', '吉马地区', 'ETH', 8.050, 36.350, '', 'region', 'hand'),
 'place.konta_land':      ('Konta', '孔塔', 'Konta', '孔塔', 'ETH', 7.050, 36.800, '', 'region', 'enwiki:Kingdom of Konta'),
 'place.tarcha':          ('Tarcha', '塔尔恰', 'Tarcha', '塔尔恰', 'ETH', 7.150, 37.167, 'Q127625265', 'approx', 'wd'),
 'place.mbarara':         ('Mbarara', '姆巴拉拉', 'Mbarara', '姆巴拉拉', 'UGA', -0.613, 30.658, 'Q731039', 'approx', 'wd'),
 'place.unyamwezi':       ('Unyamwezi', '尼亚姆韦齐', 'Tabora Region', '塔波拉省', 'TZA', -5.300, 32.700, '', 'region', 'hand'),
 'place.ekwendeni':       ('Ekwendeni', '埃克文代尼', 'Ekwendeni', '埃克文代尼', 'MWI', -11.400, 33.867, 'Q1022523', 'approx', 'wd'),
 'place.ntcheu_highlands': ('Ntcheu highlands', '恩切乌高地', 'Ntcheu', '恩切乌', 'MWI', -14.800, 34.600, '', 'region', 'hand'),
 'place.ankarana':        ('Ankarana', '安卡拉纳', 'Ambilobe', '安比卢贝', 'MDG', -13.200, 49.050, '', 'region', 'wdx:Q457534'),
 'place.rwenzori':        ('Rwenzori Mountains', '鲁文佐里山', 'Kasese and Bundibugyo', '卡塞塞与本迪布焦', 'UGA', 0.350, 29.950, '', 'region', 'hand'),
 'place.manica_highlands': ('Manica highlands', '马尼卡高原', 'Manica Province', '马尼卡省', 'MOZ', -19.000, 33.400, '', 'region', 'hand'),
 'place.kasama_area':     ('Kasama area', '卡萨马一带', 'Kasama District', '卡萨马县', 'ZMB', -10.212, 31.178, '', 'region', 'wdx:Q600893'),
 'place.thembuland':      ('Thembuland', '滕布兰', 'Eastern Cape', '东开普省', 'ZAF', -31.800, 27.900, '', 'region', 'hand'),
 'place.qawukeni':        ('Qawukeni', '卡武凯尼', 'Near Lusikisiki', '卢西基西基附近', 'ZAF', -31.368, 29.576, '', 'approx', 'wdx:Q993220 (Lusikisiki)'),
 'place.maputaland':      ('Maputaland', '马普塔兰', 'Southern Maputo Province', '马普托省南部', 'MOZ', -26.600, 32.600, '', 'region', 'hand'),
 'place.tsate':           ('Tsate', '察特', 'Leolo Mountains', '莱奥洛山', 'ZAF', -24.600, 29.980, '', 'region', 'hand'),
 'place.soutpansberg':    ('Soutpansberg', '苏特潘斯山', 'Vhembe', '文贝', 'ZAF', -22.950, 30.000, '', 'region', 'hand'),
 'place.vaalkop':         ('Vaalkop', '瓦尔科普', 'Near Piet Retief', '彼得雷蒂夫附近', 'ZAF', -26.950, 30.850, '', 'region', 'enwiki:Klein Vrystaat'),
 'place.berbice_river':   ('Berbice River', '伯比斯河', 'East Berbice-Corentyne', '东伯比斯-科兰太因', 'GUY', 6.000, -57.700, '', 'region', 'hand'),
 'place.leuvuco':         ('Leuvucó', '莱乌武科', 'Near Victorica, La Pampa', '拉潘帕省维多利卡附近', 'ARG', -36.217, -65.434, '', 'region', 'wdx:Q2272570 (Victorica)'),
 'place.bayano_river':    ('Bayano River', '巴亚诺河', 'Panamá Este', '巴拿马东', 'PAN', 9.100, -78.700, '', 'region', 'hand'),
 'place.narragansett_country': ('Narragansett country', '纳拉甘西特人领地', 'Rhode Island', '罗得岛州', 'USA', 41.409, -71.668, '', 'region', 'enwiki:Narragansett people'),
 'place.esmeraldas_coast': ('Esmeraldas coast', '埃斯梅拉达斯沿岸', 'Esmeraldas Province', '埃斯梅拉达斯省', 'ECU', 0.950, -79.650, '', 'region', 'hand'),
}
# Capital rows: (polity, place, role, [(start, end), ...] or None = every span, certainty, source)
CENTRES = [
 ('P00588', 'place.jiu_valley', 'centre', None, 'probable', 'enwiki'),
 ('P00594', 'place.nyanza_rwanda', 'centre', None, 'probable', 'enwiki'),
 ('P00850', 'place.muramvya', 'centre', None, 'probable', 'enwiki'),
 ('P01372', 'place.junnar', 'centre', None, 'probable', 'enwiki'),
 ('P01448', 'place.west_guizhou', 'centre', None, 'probable', 'enwiki'),
 ('P01451', 'place.makimuku', 'centre', None, 'disputed', 'enwiki'),
 ('P01454', 'place.xar_moron', 'centre', None, 'probable', 'enwiki'),
 ('P01470', 'place.north_tianshan', 'centre', None, 'probable', 'enwiki'),
 ('P01497', 'place.xar_moron', 'centre', None, 'probable', 'enwiki'),
 ('P01509', 'place.laoha_valley', 'centre', None, 'probable', 'enwiki'),
 ('P00689', 'place.west_mongolia', 'centre', [(1399, 1634)], 'probable', 'enwiki'),
 ('P01369', 'place.turgai', 'centre', None, 'probable', 'enwiki'),
 ('P01545', 'place.zavkhan', 'centre', None, 'probable', 'enwiki'),
 ('P01546', 'place.kherlen', 'centre', None, 'probable', 'enwiki'),
 ('P01547', 'place.uvs_lake', 'centre', None, 'probable', 'enwiki'),
 ('P01796', 'place.emba_ural', 'centre', None, 'probable', 'enwiki'),
 ('P01582', 'place.se_sumatra', 'centre', None, 'probable', 'enwiki'),
 ('P01584', 'place.central_java_coast', 'centre', None, 'probable', 'enwiki'),
 ('P01585', 'place.muaro_jambi', 'centre', None, 'probable', 'enwiki'),
 ('P01599', 'place.bandon_bay', 'centre', None, 'probable', 'enwiki'),
 ('P01601', 'place.songkhla', 'centre', None, 'disputed', 'enwiki'),
 ('P01668', 'place.bharatpur', 'centre', None, 'probable', 'enwiki'),
 ('P01669', 'place.hoshiarpur', 'centre', None, 'probable', 'enwiki'),
 ('P01683', 'place.aparanta', 'centre', None, 'probable', 'enwiki'),
 ('P01694', 'place.mekala_hills', 'centre', None, 'probable', 'enwiki'),
 ('P01763', 'place.saidu_sharif', 'centre', None, 'probable', 'enwiki'),
 ('P01771', 'place.raigama', 'centre', None, 'probable', 'enwiki'),
 ('P01836', 'place.enkomi', 'centre', None, 'disputed', 'enwiki'),
 ('P01866', 'place.atuna', 'centre', None, 'probable', 'enwiki'),
 ('P01871', 'place.wadi_markha', 'centre', None, 'probable', 'enwiki'),
 ('P01883', 'place.xanthos', 'centre', None, 'probable', 'enwiki'),
 ('P01888', 'place.susa', 'centre', None, 'probable', 'enwiki'),
 ('P02019', 'place.kabarda', 'centre', None, 'probable', 'enwiki'),
 ('P02032', 'place.bohemia', 'centre', None, 'probable', 'enwiki'),
 ('P02037', 'place.peene_oder', 'centre', None, 'probable', 'enwiki'),
 ('P02039', 'place.rethra', 'centre', None, 'probable', 'enwiki'),
 ('P02059', 'place.sarospatak', 'centre', None, 'probable', 'enwiki'),
 ('P02074', 'place.pembrokeshire', 'centre', None, 'probable', 'enwiki'),
 ('P02075', 'place.tintagel', 'centre', None, 'probable', 'enwiki'),
 ('P02118', 'place.korce_plain', 'centre', None, 'disputed', 'enwiki'),
 ('P02119', 'place.durres', 'centre', None, 'probable', 'enwiki'),
 ('P02228', 'place.atbara_confluence', 'centre', None, 'probable', 'enwiki'),
 ('P02234', 'place.aures', 'centre', None, 'probable', 'enwiki'),
 ('P02235', 'place.dorsale', 'centre', None, 'probable', 'enwiki'),
 ('P02236', 'place.hodna', 'centre', None, 'probable', 'enwiki'),
 ('P02254', 'place.hoggar', 'centre', None, 'probable', 'enwiki'),
 ('P02270', 'place.aleg', 'centre', None, 'probable', 'enwiki'),
 ('P02326', 'place.geneina', 'centre', None, 'probable', 'enwiki'),
 ('P02328', 'place.uele_rungu', 'centre', None, 'probable', 'enwiki'),
 ('P02348', 'place.gumma_land', 'centre', None, 'probable', 'enwiki'),
 ('P02350', 'place.konta_land', 'centre', None, 'probable', 'enwiki'),
 ('P02351', 'place.tarcha', 'centre', None, 'probable', 'enwiki'),
 ('P02359', 'place.mbarara', 'centre', None, 'probable', 'enwiki'),
 ('P02362', 'place.unyamwezi', 'centre', None, 'probable', 'enwiki'),
 ('P02363', 'place.ekwendeni', 'centre', None, 'probable', 'enwiki'),
 ('P02364', 'place.ntcheu_highlands', 'centre', None, 'probable', 'enwiki'),
 ('P02366', 'place.ankarana', 'centre', None, 'probable', 'enwiki'),
 ('P02369', 'place.rwenzori', 'centre', None, 'probable', 'enwiki'),
 ('P02372', 'place.manica_highlands', 'centre', None, 'probable', 'enwiki'),
 ('P02379', 'place.kasama_area', 'centre', None, 'probable', 'enwiki'),
 ('P02383', 'place.thembuland', 'centre', None, 'probable', 'enwiki'),
 ('P02384', 'place.qawukeni', 'centre', None, 'probable', 'enwiki'),
 ('P02385', 'place.maputaland', 'centre', None, 'probable', 'enwiki'),
 ('P02387', 'place.tsate', 'centre', None, 'probable', 'enwiki'),
 ('P02388', 'place.soutpansberg', 'centre', None, 'probable', 'enwiki'),
 ('P02395', 'place.vaalkop', 'centre', None, 'probable', 'enwiki'),
 ('P02417', 'place.berbice_river', 'centre', None, 'probable', 'enwiki'),
 ('P02423', 'place.leuvuco', 'centre', None, 'probable', 'enwiki'),
 ('P02461', 'place.bayano_river', 'centre', None, 'probable', 'enwiki'),
 ('P02468', 'place.narragansett_country', 'centre', None, 'probable', 'enwiki'),
 ('P02477', 'place.esmeraldas_coast', 'centre', None, 'probable', 'enwiki'),
]

# --- P: coordinates for the 96 capital places without them (place.itinerant stays without: no fixed capital) ---
def part_P(d):
    if not any(r['source_id'] == 'wikidata' for r in d.t['sources']):
        d.add_source('wikidata', 'Wikidata, the free knowledge base (Wikimedia Foundation): item coordinates (P625)',
                     'https://www.wikidata.org/', accessed='2026-12-14')
    for pid_, (lat, lon, q, prec, basis) in P.items():
        t = next(r for r in d.t['vocab/places'] if r['id'] == pid_)
        assert not t['lat'], pid_
        src = 'wikidata' if basis.startswith('wd') else 'enwiki'
        f = {'lat': num(lat), 'lon': num(lon)}
        if q and not t['wikidata']:
            f['wikidata'] = q
        if prec:
            f['coord_precision'] = prec
        d.set_term('places', pid_, source=src, reason=f'5d coordinates; {basis}', **f)

# --- C: new places and the realm-centre rows (role `centre`, v1.29) for polities with no pin in some years ---
def part_C(d):
    for pid_, (en, zh, men, mzh, cc, lat, lon, q, prec, basis) in NEWP.items():
        f = dict(id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=num(lat), lon=num(lon))
        if q: f['wikidata'] = q
        if prec: f['coord_precision'] = prec
        d.add_term('places', source='wikidata' if basis.startswith('wd') else 'enwiki', **f)
    for pol, place, role, yrs, cert, src in CENTRES:
        spans = yrs or [(int(s['start']), int(s['end']) if s['end'] else '') for s in d.spans(pol)]
        assert not [r for r in d.attributes(pol, 'capital') if r['value_id'] == place]
        first = not d.attributes(pol, 'capital')          # V8: one primary row; the centre is primary when it is the only capital
        for k, (a, b) in enumerate(spans):
            d.add_attribute(pol, 'capital', place, role, source=src, start=a, end=b, certainty=cert, is_primary='true' if first and k == 0 else 'false',
                            start_precision='circa', end_precision='circa' if b != '' else '')

# --- O: crosswalk rows whose shapes lie away from the polity -> outline (the 5d capital-outside-shape list) ---
OUTLINE = {
    ('P00018', 'Sixteenth Dynasty of Egypt'): 'drawn in Lower Egypt (the Hyksos-vassal reading); the dynasty here is the Theban one',
    ('P00047', 'Cai'): 'drawn about 160 km north of Shangcai, in the land of Zheng',
    ('P00271', 'Kashmir'): 'the shapes lie in Ladakh and miss the Kashmir valley (Srinagar 180 km away)',
    ('P00278', 'Frisia Kingdom'): 'drawn in Swabia (label 48.0 N, 8.7 E); Magna Frisia stays',
    ('P00758', 'Kingdom of Lunda'): 'drawn in the lower Congo (label 6.2 S, 14.7 E), 650 km from Musumba',
    ('P01075', 'Polish Armed Forces'): 'the 1918 shape is the I Corps area in Belarus, not the Republic',
    ('P01538', 'Tümed'): 'the shapes are Altan Khan\'s raiding range and the Kokonor, not the Tümed lands at Hohhot',
}
def part_O(d):
    for (pid, name), why in OUTLINE.items():
        r = next(x for x in d.t['crosswalk_cliopatria'] if x['polity_id'] == pid and x['cliopatria_name'] == name)
        assert r['draw'] == 'fill', (pid, name)
        d.set_crosswalk(pid, name, relation=r['relation'], draw='outline', wikidata=r['wikidata'], release=r['release'],
                        note_en=r['note_en'], note_zh=r['note_zh'], source='cliopatria')
        d._note('note', pid, f'{name!r} -> outline: {why}', 'cliopatria')

# --- M: County of Provence areas (S525 D6 a) ---
PROV = {
 'P02068-02': ('23.8', '1100',
   'Area: estimate for 1100, about 23.8 thousand km² (all Provence between the Rhône, the Alps and the sea, before the partition of 1125; Cliopatria\'s "Kingdom of Arles" of these years lies in Burgundy). Population: estimate for 1100, about 350,000 (rough order of magnitude).',
   '面积：1100年估计，约2.38万平方公里（1125年分割前罗讷河、阿尔卑斯山与海之间的整个普罗旺斯；同期Cliopatria“Kingdom of Arles”位于勃艮第）。人口：1100年估计，约35万（粗略量级）。'),
 'P02068-03': ('17.5', '1200',
   'Area: estimate for 1200, about 17.5 thousand km² (the county south of the Durance after the partition of 1125 with Toulouse; Forcalquier separate). Population: estimate for 1200, about 450,000 (rough order of magnitude).',
   '面积：1200年估计，约1.75万平方公里（1125年与图卢兹分割后迪朗斯河以南的伯国；福卡尔基耶另立）。人口：1200年估计，约45万（粗略量级）。'),
 'P02068-04': ('23', '1300',
   'Area: estimate for 1300, about 23 thousand km² (Provence with Forcalquier, without the papal Comtat Venaissin and the principality of Orange). Population: estimate for 1300, about 500,000 (before the Black Death; rough order of magnitude).',
   '面积：1300年估计，约2.3万平方公里（普罗旺斯连同福卡尔基耶，不含教廷的孔塔韦奈桑与奥朗日公国）。人口：1300年估计，约50万（黑死病之前；粗略量级）。'),
 'P02068-05': ('23', '1383',
   'Area: estimate for 1383, about 23 thousand km² (as in 1300, without Avignon, sold to the papacy in 1348; Nice passed to Savoy in 1388). Population: estimate for 1383, about 300,000 (after the plagues; rough order of magnitude).',
   '面积：1383年估计，约2.3万平方公里（同1300年，不含1348年售予教廷的阿维尼翁；尼斯于1388年归萨伏依）。人口：1383年估计，约30万（瘟疫之后；粗略量级）。'),
}
def part_M(d):
    for sc, (a, y, en, zh) in PROV.items():
        d.set_measure(sc, source='enwiki', reason='the Cliopatria "Kingdom of Arles" polygons of 1034-1384 lie in Burgundy (S525 §6)',
                      area_kkm2=a, area_year=y, area_method='estimate', area_source='enwiki', area_certainty='disputed',
                      note_en=en, note_zh=zh)
    r = next(x for x in d.t['crosswalk_cliopatria'] if x['polity_id'] == 'P02068' and x['cliopatria_name'] == 'Kingdom of Arles')
    d.set_crosswalk('P02068', 'Kingdom of Arles', relation='part', wikidata=r['wikidata'], release=r['release'],
                    note_en='The 1034–1384 rows (18.2 to 21.0 thousand km²) lie in Burgundy (label near 47° N), not in Provence; none for 961–1033 or 1385–1481',
                    note_zh='1034—1384年各行（1.82万至2.1万平方公里）位于勃艮第（标注点约北纬47度），并非普罗旺斯；961—1033年与1385—1481年无图',
                    source='cliopatria')

# --- W: accepted warnings ---
def part_W():
    p = 'docs/accepted-warnings.csv'
    with open(p, encoding='utf-8', newline='') as f:
        txt = f.read()
    nl = '\r\n' if '\r\n' in txt else '\n'
    lines = txt.split(nl)
    drop = {f'V43,place.{x},no coordinates,' for x in ('bono_manso', 'culhuacan', 'njimi', 'onondaga_village')}
    keep = [l for l in lines if not any(l.startswith(x) for x in drop)]
    assert len(keep) == len(lines) - 4
    i = next(k for k, l in enumerate(keep) if l.startswith('V43,place.ulaanbaatar,'))
    keep.insert(i + 1, 'V43,place.kota_batu,also on,"an earlier name and site of the same capital as place.bandar_seri_begawan: separate terms by design (names by period), one Wikidata item",S526')
    with open(p, 'w', encoding='utf-8', newline='') as f:
        f.write(nl.join(keep))

d = Data('.', session=SES)
part_P(d); part_C(d); part_O(d); part_M(d)
d.save()
part_W()
