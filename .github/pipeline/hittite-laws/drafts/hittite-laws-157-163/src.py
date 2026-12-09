# §157–163 (Hrozný 1922 pp. 122–127, KBo VI 26 obv. I 1–27), modern notation
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from compile import U

TITLE = '𒁖𒆪 𒀀𒋼𒌍'
TITLE_READ = 'ták-ku a-te-eš'
ABOUT = ('The Hittite Laws, second tablet (“If a vine”), §157–163: hire and wages, canals, and sick animals. The '
         'second tablet is kept less well than the first; this part follows the tablet KBo VI 26 in Hrozný’s '
         'edition. Hire of bronze and copper tools by the month, the hire of a yoke of oxen, a smith’s wage, the '
         'fine for diverting a canal, and the duty to warn a neighbour when one’s animals have fallen sick. §158 and '
         '§160 are left out: words in them are lost. Hrozný’s readings of this tablet were often guesses, and later '
         'scholarship has changed many of them; the notes say where.')

UNITS = [
 U(157, 1, 'ták-[ku] a-te-eš UD.KA.BAR <ŠA> 1 MA.NA KI.LÁ.BI <A-NA> ITU.1.KAM / '
           '1 GÍN KÙ.BABBAR ku-uš-ša-ni-eš-ši-it ták-ku {URUDU}a-te-eš / '
           '<ŠA> ½ MA.NA KI.LÁ.BI <A-NA> ITU.1.KAM ½ GÍN KÙ.BABBAR / '
           'ku-uš-ša-ni-iš-ši-it ták-ku ta-pu-ul-li <ŠA> 1 MA.NA / '
           'KI.LÁ.BI <A-NA> ITU.1.KAM ½ GÍN KÙ.BABBAR ku-uš-ša-ni-iš-ši-it',
   col='I',
   l='If an-axe of-bronze whose 1 mina its-weight, for 1 month 1 shekel of-silver its-hire. If a-copper axe whose '
     '½ mina its-weight, for 1 month ½ shekel of-silver its-hire. If a-tapulli-tool whose 1 mina its-weight, for '
     '1 month ½ shekel of-silver its-hire.',
   i='If a bronze axe weighs one mina, its hire is one shekel of silver a month. If a copper axe weighs half a mina, '
     'its hire is half a shekel a month. If a tapulli-tool weighs one mina, its hire is half a shekel a month.',
   n='This tablet opens a price list. ateš is an axe (Hrozný guessed “dish”). UD.KA.BAR “bronze” (read ZABAR); '
     'URUDU (raised) marks copper objects. ŠA … KI.LÁ.BI is Akkadian and Sumerian for “whose weight is”: KI.LÁ '
     '“weight”, -BI “its”. kuššanišset “its hire”. tapulli is a tool of unknown shape.'),
 U(159, 11, 'ták-ku <ṢI-IM-TUM> G[U₄.Ḫ]I.A [k]u-iš-ki tu-u-ri-ia-zi / '
            '½ PA ŠE ku-uš-ša-[ni-i]š-ši-it',
   col='I',
   l='If a-yoke of-oxen anyone harnesses, ½ PA of-barley its-hire.',
   i='If anyone harnesses a yoke of oxen, the hire is half a PA of barley.',
   n='ṢI-IM-TUM is Akkadian ṣimdum “a team, a yoke”. This seems to be the day rate for a borrowed team.'),
 U(161, 16, 'ták-ku {URUDU}a-te-eš <ŠA> 1 MA.NA KI.LÁ.BI a-ni-ia-zi / 1 PA ŠE ku-uš-ša-ni-iš-ši-it',
   col='I',
   l='If a-copper axe whose 1 mina its-weight he-makes, 1 PA of-barley his-wage.',
   i='If a smith makes a copper axe weighing one mina, his wage is one PA of barley.',
   n='aniyazi “he makes, works”. The law before this one, about a smith’s wage for a larger vessel, is broken '
     'and left out; this one completes it.'),
 U(162, 18, 'ták-ku PA₅-an EGIR-an ar-ḫa ku-iš-ki na-a-i 1 GÍN KÙ.BABBAR / '
            'pa-a-i ták-ku PA₅-an EGIR-iz-zi-az ku-iš-ki / '
            'ša-ra-a [n]a-a-i ta la-ar-pu-ut-ta ták-ku kat-ta-an-na / '
            'da-a-i na-aš a-pí-e-el',
   col='I',
   l='If a-canal back away anyone turns, 1 shekel of-silver he-gives. If a-canal from-behind(?) anyone up turns, '
     'then …(?); if down-too he-takes, it his.',
   i='If anyone diverts a canal, he shall pay one shekel of silver. If anyone turns a canal upward from behind, '
     'the meaning of the next word is unknown; but if he also takes it downward, it is his.',
   n='PA₅ “canal” (Hrozný read PÀ). EGIR-an arḫa nāi “turns away back”, i.e. diverts the water. The rest of the '
     'law is unclear: Hrozný doubted the reading EGIR-izziaz “from behind”, and the word larputta is not '
     'understood. A duplicate tablet adds a law here that is too broken to read.'),
 U(163, 22, 'ták-ku šu-up-pa-la-aš-še-it ku-e-el-ka ši-e-ú-ni-iḫ-ta / '
            'ta-at pár-ku-nu-zi na-at ar-ḫa pí-en-na-i / '
            'i-šu-wa-na-al-li-ma-kán i-šu-wa-an da-a-i / '
            'a-ri-iš-ši-ma-at <Ú-UL> te-ez-zi {LÚ}a-ra-aš-ša / '
            '<Ú-UL> ša-ak-ki šu-up-pa-la-aš-še-it pí-en-na-i / '
            'na-at a-ki šar-ni-ik-zi-il',
   col='I',
   l='If his-animals of-someone are-god-struck, and-them he-cleans, and-them away he-drives, and-on-the-refuse-heap '
     'the-refuse he-puts, to-his-colleague but-it not he-tells, and-the-colleague not knows, his-animals he-drives, '
     'and-they die: compensation.',
   i='If someone’s animals fall sick and he purifies them and drives them off, and puts the refuse on the refuse '
     'heap, but does not tell his neighbour, and the neighbour, not knowing, drives his own animals there and they '
     'die, there shall be compensation.',
   n='šuppala- “animals, livestock”. šiuniyaḫta “has been struck by a god”: struck by disease. išuwan is the '
     'refuse or dung of the sick animals, and išuwanalli the place it is thrown. ara- “colleague, neighbour”. '
     'Hrozný took the law for one about an orphaned young animal; the reading followed here is the later one. '
     'šarnikzil “compensation”: the careless owner pays.'),
]
