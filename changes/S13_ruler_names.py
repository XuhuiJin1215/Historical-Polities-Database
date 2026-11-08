"""S13 — Stage 2.3: bracketed ruler names (approved by Xuhui, S13; schema v1.3).

Every bracket leaves the name columns:
  A  Sinosphere designations (temple / posthumous / conventional names)  -> alt_name_zh   (personal name stays the main name)
  B  other alternative names (regnal numbers and names, personal names, epithets) -> alt_name_en / alt_name_zh
  C  peerage titles held in office -> alt_name_en / alt_name_zh
  D  notes that were inside names (restored, usurper, non-dynastic, faction …) -> note_en / note_zh
Mechanical moves are logged without a source; rows with corrections (manual proposals M below, reviewed in
notes/review/2.3-ruler-names.csv) are logged with source enwiki.

Run from the repo root:  python changes/S13_ruler_names.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

br = re.compile(r'\s*[\(（]([^\)）]*)[\)）]\s*')
ROMAN = {'一': 'I', '二': 'II', '三': 'III', '四': 'IV', '五': 'V', '六': 'VI', '七': 'VII', '八': 'VIII', '九': 'IX', '十': 'X'}
# notes, not names: their bracket text is dropped from the alternative-name columns
CLEAR = {'R001136', 'R003170', 'R003172', 'R006057', 'R010048', 'R010049', 'R010050', 'R013750', 'R013751', 'R015781',
         'R015782', 'R015785', 'R015786', 'R015912', 'R002232', 'R003851', 'R004438', 'R004496', 'R004510', 'R004737',
         'R004739', 'R004740', 'R004741'}
M={
'R000385':dict(name_en='Ben-Hadad II',alt_en='Hadadezer',name_zh='便哈达二世',alt_zh='哈大以谢',comment='ZH held only the alternative name'),
'R001136':dict(name_en='Sin-shumu-lishir',name_zh='辛·苏穆·利希尔',note_en='Usurper',note_zh='篡位者'),
'R002232':dict(name_zh='小盖乌斯·马略',comment='Chinese convention for "the Younger"'),
'R003170':dict(name_en='Rudrasimha I',note_en='Second reign (restored)',note_zh='第二次在位（复位）'),
'R003172':dict(name_en='Jivadaman',note_en='Second reign (restored)',note_zh='第二次在位（复位）'),
'R003198':dict(name_en='Animal Headdress',alt_en="K'inich Ehb'",name_zh='动物头饰',alt_zh='基尼奇·埃布',comment='ZH held only the alternative name; ZH main name is a new translation, check'),
'R003211':dict(name_en='Animal Skull',alt_en="K'inich Waaw",name_zh='动物头骨',alt_zh='基尼奇·瓦乌',comment='as above'),
'R003844':dict(name_en='Sky Witness',alt_en='Uhut Chan',name_zh='天空见证者',alt_zh='乌胡特·昌',comment='ZH alternative name is a new transliteration, check'),
'R003846':dict(name_en='Scroll Serpent',alt_en="Uk'ay Kaan",name_zh='卷轴蛇',alt_zh='乌卡伊·卡安',comment='as above'),
'R003851':dict(name_zh='尤克努姆·琴二世大帝',comment='ZH reordered to match EN "Yuknoom Ch\'een II the Great"; half-width bracket'),
'R004438':dict(name_zh='特克潘卡尔钦',comment='check: ZH had "(二世)" but EN has no numeral'),
'R004496':dict(name_zh='诺森布里亚的奥斯维乌',comment='ZH mirrors EN "Oswiu of Northumbria"'),
'R004510':dict(name_zh='威塞克斯的埃格伯特'),
'R004737':dict(name_zh='麦西亚的奥法'),
'R004739':dict(name_zh='麦西亚的科恩武尔夫'),
'R004740':dict(name_zh='麦西亚的凯奥尔武尔夫'),
'R004741':dict(name_zh='麦西亚的贝奥尔恩武尔夫'),
'R006057':dict(name_en='Unnamed son of Domagoj',name_zh='多马哥伊之子',note_en='Name unknown',note_zh='其名不详'),
'R006124':dict(name_en='Charles IV',alt_en='Prince of Viana',name_zh='查理四世',alt_zh='维亚纳亲王'),
'R009803':dict(comment='EN main name is the regnal title here, unlike R009800–02; kept as in the source'),
'R010048':dict(name_en='Iyasu',name_zh='伊亚苏',note_en='Non-dynastic',note_zh='非王朝世系'),
'R010049':dict(name_en='Baeda Maryam',name_zh='拜达·玛利亚姆',note_en='Non-dynastic',note_zh='非王朝世系'),
'R010050':dict(name_en='Tekle Haymanot',name_zh='特克莱·海马诺特',note_en='Non-dynastic',note_zh='非王朝世系'),
'R012968':dict(alt_en='Girishawardhana, Brawijaya III',alt_zh='吉里什瓦尔达纳·布拉维贾亚三世'),
'R005593':dict(name_en='Rakai Panangkaran',alt_en='Dyah Pancapana',name_zh='拉凯·帕南卡兰',alt_zh='达雅·潘查帕纳',comment='main name = most common name (A.5); ZH alternative is a new transliteration'),
'R005595':dict(alt_zh='拉凯·瓦拉克',comment='ZH alternative is a new transliteration'),
'R005598':dict(name_en='Rakai Pikatan',alt_en='Dyah Saladu',name_zh='拉凯·皮卡坦',alt_zh='达雅·萨拉杜',comment='main name = most common name (A.5); ZH alternative is a new transliteration'),
'R013535':dict(name_en='Shah Brunei',alt_en='Abdul Jalilul Akbar',name_zh='沙·文莱',alt_zh='阿卜杜勒·贾利勒·阿克巴',comment='ZH held only the alternative name'),
'R013736':dict(alt_en='Nkondo'),
'R013750':dict(name_en='Manuel Afonso Nzinga an Elenke',name_zh='曼努埃尔·阿丰索·恩津加·安·埃伦克',note_en='Ruled from Kibangu',note_zh='据基班古'),
'R013751':dict(name_en='Manuel Afonso Nzinga an Elenke',name_zh='曼努埃尔·阿丰索·恩津加·安·埃伦克',note_en='Ruled from São Salvador',note_zh='据圣萨尔瓦多'),
'R013754':dict(name_en='Manuel II',alt_en='Mpanzu a Nimi',name_zh='曼努埃尔二世',alt_zh='姆潘祖·阿·尼米'),
'R013757':dict(name_en='Pedro V',alt_en='Ntivila a Nkanga',name_zh='佩德罗五世',alt_zh='恩蒂维拉·阿·恩坎加',comment='ZH "乌苏尔帕" (≈ usurper) dropped; check'),
'R013768':dict(alt_en='Ndongo'),
'R013769':dict(alt_en='Elelo'),
'R015621':dict(alt_zh='马洛巴·孔科拉'),
'R015781':dict(name_en='Zhabdrung Thutul',note_en='Thimphu faction',note_zh='廷布派'),
'R015782':dict(name_en='Chagpa Sangye',note_en='Punakha faction',note_zh='普那卡派'),
'R015785':dict(name_en='Kunga Palden',note_en='Punakha faction',note_zh='普那卡派'),
'R015786':dict(name_en='Sherab Tharchin',note_en='Thimphu faction',note_zh='廷布派'),
'R015877':dict(alt_en='Sabun'),
'R015911':dict(name_en='Umar wuld Mukhtar',alt_en='wuld Kumba',alt_zh='坤巴之子'),
'R015912':dict(name_en='Umar wuld Mukhtar',name_zh='奥马尔·瓦尔德·穆赫塔尔',note_en='Distinct from the earlier Umar wuld Mukhtar ("wuld Kumba")',note_zh='与前任奥马尔·瓦尔德·穆赫塔尔（坤巴之子）不同',comment='check whether "(2nd)" meant a second reign or a second ruler of the name'),
'R016134':dict(name_en='Opoku Ware',alt_en='Katakyie',comment='EN epithet moved to alternative name'),
'R016678':dict(name_en='Keoni Ana',alt_en='John Young II',name_zh='基奥尼·安娜',alt_zh='小约翰·扬',comment='ZH "约翰·安娜" was a mix of the two names'),
# peerages: EN alternative name filled from the Chinese, with the title held while in office
'R019364':dict(alt_en='Earl of Hopetoun'),'R019374':dict(alt_en='Earl of Dudley'),'R019385':dict(alt_en='Baron Stonehaven',alt_zh='斯通黑文男爵',comment='created Viscount only in 1938; check'),
'R019397':dict(alt_en='Duke of Gloucester'),'R019403':dict(alt_en='Viscount Dunrossil'),'R019404':dict(alt_en='Viscount De L\'Isle'),
'R019537':dict(alt_en='Baron Plunket'),'R019541':dict(alt_en='Earl of Liverpool'),'R019543':dict(alt_en='Earl of Liverpool'),
'R019544':dict(alt_en='Viscount Jellicoe',alt_zh='杰利科子爵',comment='Viscount in 1920–24 (Earl only from 1925)'),
'R019549':dict(alt_en='Baron Bledisloe',alt_zh='布莱迪斯洛男爵',comment='ZH "比德斯洛勋爵" corrected'),
'R019552':dict(alt_en='Viscount Galway',alt_zh='加尔韦子爵',comment='8th Viscount Galway; ZH said earl'),
'R019563':dict(alt_en='Viscount Cobham'),
'R021389':dict(name_en='William Hare',alt_en='5th Earl of Listowel',alt_zh='第五代利斯托厄尔伯爵'),
'R018655':dict(name_en='Camillo Benso'),
}

d = Data('.', session='S13')
n_mech = n_fix = 0
for r in list(d.t['rulers']):
    me, mz = br.search(r['name_en']), br.search(r['name_zh'])
    if not me and not mz and not r['name_en'].startswith('['):
        continue
    rid = r['ruler_id']
    p = dict(name_en=br.sub(' ', r['name_en']).strip() if me else r['name_en'], alt_name_en=me.group(1) if me else '',
             name_zh=br.sub('', r['name_zh']).strip() if mz else r['name_zh'], alt_name_zh=mz.group(1) if mz else '')
    p['name_en'] = re.sub(r'\s+"[^"]+"$', '', p['name_en']).strip()
    m = re.search(r'拉玛(.)世', p['alt_name_zh'])
    if m and not p['alt_name_en']:
        p['alt_name_en'] = 'Rama ' + ROMAN[m.group(1)]
    m = re.search(r'布拉维贾亚(.)世$', p['alt_name_zh'])
    if m and not p['alt_name_en']:
        p['alt_name_en'] = 'Brawijaya ' + ROMAN[m.group(1)]
    if rid == 'R012963':
        p['alt_name_en'] = 'Rajasanagara'
    if rid in CLEAR:
        p['alt_name_en'] = p['alt_name_zh'] = ''
    if rid in M:
        for k, v in M[rid].items():
            if k == 'comment':
                continue
            k = {'alt_en': 'alt_name_en', 'alt_zh': 'alt_name_zh'}.get(k, k)
            if k in ('note_en', 'note_zh') and r[k]:
                v = r[k] + '; ' + v
            p[k] = v
        d.rename_ruler(rid, source='enwiki', reason='bracketed text moved; reviewed (S13)', **p)
        n_fix += 1
    else:
        d.rename_ruler(rid, reason='bracketed text moved to alt_name (S13)', **p)
        n_mech += 1
print(f'{n_mech} mechanical, {n_fix} reviewed rows')
d.save()
