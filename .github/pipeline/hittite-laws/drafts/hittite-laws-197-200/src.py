# §197–200 (Hrozný 1922 pp. 148–151, KBo VI 26 rev. IV 6–31), modern notation
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from compile import U

TITLE = '𒁖𒆪 𒇽𒀸 𒊩𒀭'
TITLE_READ = 'ták-ku LÚ-aš MUNUS-an'
ABOUT = ('The Hittite Laws, second tablet, §197–200: the last laws. A woman seized in the mountains and a woman '
         'seized at home; a husband who finds his wife with a lover may kill them both, or bring them to the king, '
         'who decides. Unions with animals, some capital and some not. The code ends with the fee for an apprentice '
         'craftsman. §196 (slaves’ unions) is left out: its verb is lost on this tablet. The duplicate tablet ends '
         'with the note “Tablet 2: If a vine. Finished.”')

UNITS = [
 U(197, 6, 'ták-ku LÚ-aš MUNUS-an ḪUR.SAG-i e-ip-zi LÚ-na-aš wa-aš-túl na-aš a-ki / '
           'ták-ku É-ri-ma e-ip-zi MUNUS-na-aš wa-aš-ta-iš MUNUS-za / '
           'a-ki ták-ku-uš LÚ-iš ú-e-mi-ia-zi / '
           'tu-uš ku-e[n]-zi ḫa-ra-a-tar-še-it NU.GÁL',
   col='IV',
   l='If a-man a-woman in-the-mountains seizes, the-man’s sin, and-he dies. If in-the-house however he-seizes, '
     'the-woman’s sin; the-woman dies. If-them the-husband finds, and-them he-kills, his-offence there-is-not.',
   i='If a man seizes a woman in the mountains, the crime is the man’s, and he shall die. But if he seizes her in '
     'a house, the crime is the woman’s, and the woman shall die. If her husband finds them and kills them, he has '
     'committed no offence.',
   n='ḪUR.SAG “mountain” (Hrozný read ḪAR.SAG). waštul “sin, crime”. The law reasons that in the open country '
     'no one could hear the woman cry out, while in a house she could have called for help. Hrozný notes that '
     'the scribe first forgot the word for “man” and then squeezed it in. LÚ-iš here is the husband.'),
 U(198, 10, 'ták-ku-uš <A-NA> KÁ É.G[AL] ú-wa-te-ez-zi nu te-ez-zi / '
            'DAM-<TI>-<IA> le-e a-ki n[u] DAM-<SÚ> ḫu-iš-nu-zi / '
            '{LÚ}pu-pu-un-na ḫu-iš-[n]u-zi ta SAG.DU-<SÚ> / '
            'wa-aš-ši-e-iz-zi ták-ku [t]e-ez-zi 2-pát ak-kán-du / '
            'ta ḫu-ur-ki-in ḫa-l[i]-en-zi ku-en-zi-uš / '
            'LUGAL-uš ḫu-u-iš-nu-zi-ia-aš LUGAL-uš',
   col='IV',
   l='If-them to the-gate of-the-palace he-brings, and says: “My-wife let not die,” and his-wife he-spares, '
     'the-lover-too he-spares, and his-head he-veils. If he-says: “Both-just let-them-die,” then the-wheel(?) '
     'they-…; kills-them the-king, spares-them the-king.',
   i='If he brings them to the palace gate and says, “Let my wife not die,” and spares his wife, he must spare the '
     'lover too, and he veils his head. If he says, “Let them both die,” they … the wheel(?), and the king has them '
     'killed or the king spares them.',
   n='KÁ É.GAL “gate of the palace” (É.GAL “great house”). DAM-TI-IA is Akkadian aššatiya “my wife”; lē “not” '
     'with aki “dies” is a wish. LÚ pupu- “lover, adulterer”. The husband cannot pardon one and punish the other. '
     'waššiezzi “he clothes, veils”: perhaps a mark of disgrace (Hrozný: “marks his head”). ḫurkin ḫalienzi is not '
     'understood; Hrozný took it as “they receive punishment”.'),
 U(199, 16, 'ták-ku ŠAḪ UR.GI₇-aš kat-ta [k]u-iš-ki wa-aš-ta-i a-ki-aš / '
            '<A-NA> KÁ É.GAL-<LIM> ú-wa-te-ez-zi ku-en-zi-uš / '
            'LUGAL-uš ḫu-iš-nu-zi-ia-aš LUGAL-uš LUGAL-i-ma-aš <Ú-UL> / '
            'ti-i-iz-zi ták-ku GU₄-uš LÚ-ni wa-at-ku-zi / '
            'GU₄-uš a-ki LÚ-aš-ša <Ú-UL> a[-ki] 1 UDU LÚ-na-aš / '
            'ka-a-aš-ša-aš ḫu-it-ti-ia-a[n-t]a na-an-kán ku-na-an-zi / '
            'ták-ku ŠAḪ-aš LÚ-ni wa-at-ku-z[i] <Ú-UL> ḫa-ra-a-tar',
   col='IV',
   l='If with-a-pig, with-a-dog anyone sins, he-dies. To the-gate of-the-palace they-bring-(him); kills-them the-king, '
     'spares-them the-king; to-the-king however he not approaches. If an-ox onto-a-man leaps, the-ox dies, and-the-man '
     'not dies; 1 sheep of-the-man in-place(?) they-drag, and-it they-kill. If a-pig onto-a-man leaps, not an-offence.',
   i='If anyone has intercourse with a pig or a dog, he shall die. They bring him to the palace gate, and the king '
     'may have him killed or may spare him; but he shall not come near the king. If an ox leaps on a man, the ox '
     'dies, but the man does not: a sheep is dragged off in the man’s place and killed. If a pig leaps on a man, it '
     'is no offence.',
   n='É.GAL.LIM is the palace with the Akkadian genitive ending. watkuzi “leaps (on)”. When the animal is the '
     'one at fault, the man is only made clean by a substitute sheep (compare §167). The pig is treated '
     'differently, perhaps because it was held to be unclean anyway.'),
 U(200, 23, 'ták-ku LÚ-aš ANŠE.KUR.RA-i na-aš-ma ANŠE.GÌR.NUN.NA kat-ta / '
            'wa-aš-ta-i <Ú-UL> ḫa-ra-tar LUGAL-i-ma-aš <Ú-UL> ti-iz-zi / '
            '{LÚ}SANGA-ša <Ú-UL> ki-i-ša',
   col='IV',
   l='If a-man with-a-horse or with-a-mule sins, not an-offence; to-the-king however he not approaches, '
     'and-a-priest not he-becomes.',
   i='If a man has intercourse with a horse or a mule, it is no offence. But he shall not come near the king, and '
     'he shall not become a priest.',
   n='The man is not put to death, but he is barred from the king’s presence and from the priesthood. The tablet '
     'writes LUGAL-uš-aš; Hrozný took it as a slip for LUGAL-i-ma-aš, as in §187 and §199. LÚ SANGA “priest” '
     '(Hrozný read SANGU). The law goes on about a foreign woman, but the lines are broken and are left out.'),
 U(200, 27, 'ták-ku DUMU-an <U[M-MI-A-AN]> ku-iš-ki pa-a-i na-aš-šu {LÚ}NAGAR n[a-aš-ma {LÚ}BAḪAR] / '
              'n[a]-aš-[ma {LÚ}UŠ.BAR] na-aš-šu {LÚ}AŠGAB na-aš-ma {LÚ}TÚG n[a-aš-ma {LÚ}SIMUG].A-aš / '
              '6 GÍN KÙ.BABBAR pa-a-i',
   col='IV',
   l='If a-son to-be-trained anyone gives, either a-carpenter or a-potter or a-weaver, either a-leather-worker or '
     'a-fuller or a-smith, 6 shekels of-silver he-gives.',
   i='If anyone gives his son to be trained, whether as a carpenter, a potter, a weaver, a leather-worker, a fuller '
     'or a smith, he shall pay six shekels of silver.',
   n='The last law of the code, numbered §200 B: an apprentice’s fee. UM-MI-A-AN is Akkadian ummiānum “craftsman, '
     'master”: the boy goes to a master. NAGAR “carpenter”, BAḪAR “potter”, UŠ.BAR “weaver”, AŠGAB “leather-worker”, '
     'TÚG “clothes, fuller”, SIMUG “smith”. The broken names are restored from the list in §176, as Hrozný did. A '
     'final clause, about the master’s fee if the boy is well taught, is too broken to read.'),
]
