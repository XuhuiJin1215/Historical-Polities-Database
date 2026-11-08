"""S15 — Stage 2.4, regional pass G01 East Asia, batch B2: Qin to the Northern and Southern dynasties, Korea's Three
Kingdoms, early Japan and the steppe (221 BCE – 580).

Spans checked against English Wikipedia. Rules applied: §3.3 (restorations; criterion 4: regimes that historiography
treats as distinct, such as Western/Eastern Han or Former/Later Chouchi, stay separate), §3.3a (gaps), I2 (puppet states
excluded), I5 V1 (rulers appointed by an overlord do not qualify). Pending Xuhui's choice: Xiongnu after 46/48.

Run from the repo root:  python changes/S15_G01_B2.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S15')
W = 'enwiki'

# ---- Qin, Chu–Han, Han, Xin ---------------------------------------------------------------------------------
d.set_span('P00119', end=-206, source=W, note_en='Ziying surrendered to Liu Bang in 206 BCE', note_zh='前206年子婴降刘邦')
d.set_ruler('R002780', start=-221, source=W, reason='as emperor from 221 BCE; his reign as king of Qin (246–221) is under the Qin state (A.7)')
d.set_span('P00121', source=W)
d.set_span('P00122', start=-204, source=W, note_en='Founded by Zhao Tuo after the fall of Qin (204 BCE)', note_zh='秦亡后赵佗建国（前204年）')
d.set_span('P00124', source=W, note_en='Empire proclaimed 202 BCE (Liu Bang king of Han from 206 BCE)', note_zh='前202年称帝（刘邦自前206年为汉王）')
d.set_span('P00144', source=W)
d.set_span('P00146', source=W)
d.set_span('P00147', source=W)
d.add_name('P00124', 'historiographic', 'Former Han', '前汉', source=W)
d.add_name('P00147', 'historiographic', 'Later Han', '后汉', source=W)
d.add_lineage('Han', '汉', ['P00124', 'P00147'], source=W,
              note_en='Western and Eastern Han: same house, but a distinct regime after the Xin interregnum (R3; §3.3 criterion 4)',
              note_zh='西汉与东汉：同一皇族，新朝之后为不同政权（R3；§3.3 第4条）')

# ---- Xiongnu (option b: continues to 91), Wiman Chosŏn, Korea's Three Kingdoms, Yamato -------------------------------
d.set_span('P00120', start_precision='circa', end=91, source=W,
           note_en='Touman, first recorded chanyu (c. 220 BCE). Split in 48: the Southern Xiongnu submitted to Han; the northern court '
                   'continues this polity until the Northern Chanyu was routed at the Altai Mountains in 91',
           note_zh='头曼，首位见于记载的单于（约前220年）。48年分裂：南匈奴附汉；北庭延续本政权，至91年北单于败于金微山')
d.add_name('P00120', 'historiographic', 'Northern Xiongnu', '北匈奴', start=48, end=91, source=W)
d.add_ruler('P00120', role='monarch', title_id='title.chanyu', name_en='Punu', name_zh='蒲奴', start=46, end=83,
            end_precision='circa', source=W, reason='Northern Xiongnu chanyu (option b)')
d.add_ruler('P00120', role='monarch', title_id='title.chanyu', name_en='Youliu', name_zh='优留', start=83, end=87,
            start_precision='circa', source=W, reason='Northern Xiongnu chanyu; killed by the Xianbei in 87')
d.add_ruler('P00120', role='monarch', title_id='title.chanyu', name_en='Northern Chanyu', name_zh='北单于', start=88, end=91,
            certainty='disputed', source=W, reason='Personal name not recorded; routed at the Altai Mountains in 91',
            note_en='Personal name not recorded', note_zh='名字不详')
d.set_span('P00127', source=W)
for pid in ('P00139', 'P00141', 'P00143'):
    d.set_span(pid, certainty='disputed', source=W, note_en='Traditional founding date (Samguk sagi)', note_zh='传统建国年代（《三国史记》）')
d.set_polity('P00141', present_day_codes='CHN;PRK', source=W)
d.add_name('P00141', 'alternative', 'Goryeo', '高丽', source=W, note_en='Name used from the 5th century', note_zh='5世纪起使用的国号')
d.add_name('P00139', 'historiographic', 'Unified Silla', '统一新罗', start=668, end=935, source=W)
d.set_span('P00160', start_precision='century', certainty='disputed', source=W,
           note_en='Beginnings of the Yamato kingship (3rd century) are traditional; the 710 boundary is reviewed with Japan in B3',
           note_zh='大和王权的起始（3世纪）为传统说法；710年的分界在B3与日本一并复核')
d.add_name('P00160', 'alternative', 'Wa', '倭', source=W)

# ---- Three Kingdoms, Jin ----------------------------------------------------------------------------------
for pid in ('P00154', 'P00156', 'P00157', 'P00161', 'P00171'):
    d.set_span(pid, source=W)
d.add_name('P00154', 'alternative', 'Cao Wei', '曹魏', source=W)
d.add_name('P00156', 'alternative', 'Shu', '蜀', source=W)
d.add_name('P00157', 'alternative', 'Sun Wu', '孙吴', source=W)
d.set_ruler('R003436', start=266, source=W, reason='emperor from 266 (king of Jin under Wei from 265) (A.7)')
d.add_lineage('Jin', '晋', ['P00161', 'P00171'], source=W, note_en='Western and Eastern Jin (R3)', note_zh='西晋与东晋（R3）')

# ---- Sixteen Kingdoms and neighbours ----------------------------------------------------------------------
for pid in ('P00169', 'P00172', 'P00177', 'P00179', 'P00180', 'P00185', 'P00187', 'P00189', 'P00193', 'P00194',
            'P00201', 'P00202', 'P00190'):
    d.set_span(pid, source=W)
d.set_span('P00167', source=W)
d.add_name('P00167', 'official', 'Han', '汉', start=304, end=319, source=W)
d.add_name('P00167', 'official', 'Zhao', '赵', start=319, end=329, source=W)
d.add_name('P00167', 'historiographic', 'Former Zhao', '前赵', source=W)
d.set_span('P00168', source=W)
d.set_ruler('R003529', start=304, source=W, reason='Li Xiong proclaimed King of Chengdu in 304 (A.7)')
d.add_name('P00168', 'official', 'Cheng', '成', start=304, end=338, source=W)
d.add_name('P00168', 'official', 'Han', '汉', start=338, end=347, source=W)
d.set_span('P00170', source=W, note_en='Counted from the fall of Western Jin (317); the Zhang family governed Liang from 301 as Jin officials',
           note_zh='自西晋灭亡（317年）起算；张氏自301年起以晋官身份治理凉州')
d.set_span('P00186', certainty='disputed', source=W,
           note_en='End: Murong (Gao) Yun, enthroned 407, is counted here as the last Later Yan ruler; some count him as the first of Northern Yan',
           note_zh='终年：407年即位的慕容（高）云在此计为后燕末主；亦有将其计为北燕首位君主者')
d.set_span('P00203', source=W)
d.set_span('P00192', source=W, note_en='404–408: Tufa Rutan submitted to Later Qin but kept his army and territory: not a gap (§3.3a)',
           note_zh='404–408年：秃发傉檀臣服后秦但保有军队与领土，不计为中断（§3.3a）')
d.add_gap('P00188', last_year=400, resume_year=409, source=W,
          reason_en='Qifu Qiangui surrendered to Later Qin (400) and re-established Western Qin himself (409); continues under §3.3',
          note_en='Re-established 409', note_zh='409年复国')
d.set_span('P00200', end=460, certainty='disputed', source=W,
           note_en='After Northern Wei took Guzang (439) the Juqu brothers held Jiuquan and Dunhuang, then ruled from Gaochang until the '
                   'Rouran conquest in 460 ("Northern Liang of Gaochang"); some historians end the state in 439. Duan Ye\'s rule '
                   '(397–401), ended by the Juqu coup, is not part of this polity (R2)',
           note_zh='北魏攻克姑臧（439年）后，沮渠兄弟据酒泉、敦煌，后据高昌至460年为柔然所灭（"高昌北凉"）；亦有史家以439年为终。'
                   '段业时期（397–401年）因沮渠氏政变而终，不属本政权（R2）')
d.add_ruler('P00200', role='monarch', title_id='title.king_wang', name_en='Juqu Wuhui', name_zh='沮渠无讳', start=442, end=444,
            source=W, reason='Prince of Hexi at Gaochang (held Jiuquan and Dunhuang from 440)')
d.add_ruler('P00200', role='monarch', title_id='title.king_wang', name_en='Juqu Anzhou', name_zh='沮渠安周', start=444, end=460,
            source=W, reason='Prince of Hexi at Gaochang until the Rouran conquest')
d.add_name('P00200', 'historiographic', 'Northern Liang of Gaochang', '高昌北凉', start=442, end=460, source=W)

# ---- Chouchi: Former and Later Chouchi are distinct in historiography (§3.3 criterion 4) -------------------------
d.add_gap('P00165', last_year=371, resume_year=385, source=W,
          reason_en='Conquered by Former Qin (371); restored by Yang Ding, a distant member of the ruling line (385)')
later_chouchi = d.split('P00165', 385, link=None,
    new={'name_en': 'Later Chouchi', 'name_zh': '后仇池', 'founder_en': 'Yang Ding', 'founder_zh': '杨定'},
    old={'name_en': 'Former Chouchi', 'name_zh': '前仇池'},
    reason_en='Historiography distinguishes Former Chouchi (296–371) and Later Chouchi (385–443) (§3.3 criterion 4)',
    reason_zh='史学上区分前仇池（296–371）与后仇池（385–443）（§3.3 第4条）', source=W)
d.add_relation(later_chouchi, 'P00165', 'restoration_of', source=W)
d.add_lineage('Chouchi', '仇池', ['P00165', later_chouchi], source=W)

# ---- Gaochang: kings appointed by the Rouran and Gaoche do not qualify (I5 V1) ------------------------------------
d.set_span('P00219', start=501, source=W,
           note_en='Qu dynasty (501–640), chosen by the people of Gaochang. Earlier kings (Kan from 460, Zhang from c. 488) were '
                   'appointed by the Rouran and the Gaoche (I5 V1); Ma Ru (496–501) is a separate house (R2)',
           note_zh='麹氏王朝（501–640年），由高昌人推立。此前阚氏（460年起）、张氏（约488年起）为柔然、高车所立（I5 V1）；'
                   '马儒（496–501年）为另一家族（R2）')
for rid, who in (('R004255', 'Kan Bozhou'), ('R004256', 'Kan Yicheng'), ('R004257', 'Kan Shougui'), ('R004258', 'Zhang Mengming'),
                 ('R004259', 'Ma Ru')):
    d.delete_ruler(rid, source=W, reason=f'{who} reigned before the Qu dynasty; earlier kings were appointed by overlords (I5 V1) or of another house (R2)')
d.set_ruler('R004260', start=501, source=W, reason='Qu Jia chosen as king in 501')
d.set_polity('P00219', founder_en='Qu Jia', founder_zh='麹嘉', source=W)

# ---- Tuyuhun ----------------------------------------------------------------------------------------------
d.set_span('P00164', end=663, certainty='disputed', source=W,
           note_en='Murong Nuohebo abandoned Tuyuhun for Tang territory in 663; Tibet held the country thereafter (also dated 670 or 672)',
           note_zh='663年慕容诺曷钵弃国入唐，其地为吐蕃所有（亦有670年或672年之说）')
d.set_ruler('R003497', end=663, source=W, reason='left Tuyuhun for Tang territory in 663; khan in exile until 688')

# ---- Southern and Northern dynasties --------------------------------------------------------------------------
for pid in ('P00208', 'P00224', 'P00233', 'P00254', 'P00238', 'P00239', 'P00243', 'P00253'):
    d.set_span(pid, source=W)
d.add_name('P00208', 'alternative', 'Liu Song', '刘宋', source=W)
d.add_name('P00224', 'alternative', 'Xiao Qi', '萧齐', source=W)
d.add_name('P00190', 'alternative', 'Tuoba Wei', '拓跋魏', source=W)
d.add_name('P00190', 'alternative', 'Yuan Wei', '元魏', start=496, end=535, source=W)
d.remove_polity('P00252', source=W,
                reason_en='Western Liang (555–587) was a puppet state of Western Wei, Northern Zhou and Sui, with a garrison at Jiangling (I2)',
                reason_zh='西梁（555–587年）为西魏、北周、隋的傀儡政权，江陵设有驻军（I2）')

# ---- relations and lineages -------------------------------------------------------------------------------
for a, b in (('P00119', 'P00121'), ('P00121', 'P00124'), ('P00124', 'P00144'), ('P00144', 'P00147'), ('P00147', 'P00154'),
             ('P00154', 'P00161'), ('P00161', 'P00171'), ('P00171', 'P00208'), ('P00208', 'P00224'), ('P00224', 'P00233'),
             ('P00233', 'P00254'), ('P00238', 'P00243'), ('P00239', 'P00253'), ('P00186', 'P00203')):
    d.add_relation(a, b, 'succeeded_by', source=W)
d.add_relation('P00156', 'P00147', 'claims_succession_of', source=W)
d.add_relation('P00167', 'P00124', 'claims_succession_of', source=W)
d.add_relation('P00190', 'P00169', 'restoration_of', source=W, note_en='Tuoba Gui, grandson of the last Dai ruler, restored the state in 386 and renamed it Wei',
               note_zh='代王什翼犍之孙拓跋珪于386年复国，改国号为魏')
d.add_relation('P00238', 'P00190', 'split_from', start=534, source=W)
d.add_relation('P00239', 'P00190', 'split_from', start=535, source=W)
d.add_relation('P00186', 'P00177', 'restoration_of', source=W)
d.add_relation('P00185', 'P00177', 'restoration_of', source=W)
d.add_relation('P00193', 'P00186', 'split_from', start=398, source=W)
d.add_lineage('Northern Wei', '北魏', ['P00169', 'P00190', 'P00238', 'P00239'], source=W,
              note_en='Tuoba Dai, Northern Wei and its eastern and western successors', note_zh='拓跋代、北魏及东西魏')

d.save()
