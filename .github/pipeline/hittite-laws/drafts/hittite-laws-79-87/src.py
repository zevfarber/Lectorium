# §79–87 (Hrozný 1922 pp. 64–70, KBo VI 3 rev. IV 6–23), modern notation
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from compile import U

TITLE = '𒁖𒆪 𒋚'
TITLE_READ = 'ták-ku ŠAḪ'
ABOUT = ('The Hittite Laws, §79–87: oxen in another man’s field, and pigs and dogs. Oxen that wander into a field may '
         'be worked by the field’s owner for one day, until the stars come out, and must then be driven home. Then '
         'come prices for pigs (fattened, of the courtyard, pregnant) and for killing a pig or a shepherd’s dog. '
         '§85 (stealing piglets) is left out: its payment is broken in this tablet and only partly kept in the copy.')

PARN = 'pár-na-aš-še-e-a šu-wa-a-i-iz-zi'
UNITS = [
 U(79, 6, '[ták-k]u GU₄.ḪI.A A.ŠÀ-ni pa-a-an-zi <BE-EL> A.ŠÀ ú-e-mi-ia-zi / '
          '[UD].1.KAM tu-u-ri-ia-zi ku-it-ma-na-aš-ta MUL.MEŠ ú-wa-an-zi / '
          '[n]a-aš EGIR-pa iš-ḫi-iš-ši pí-en-na-i',
   col='IV',
   l='If oxen into-a-field go, the-owner of-the-field finds-(them); a-day one he-harnesses-(them); until the-stars '
     'come, then-them back to-its-owner he-drives.',
   i='If oxen go into a field and the field’s owner finds them, he may harness them for one day, until the stars '
     'come out. Then he drives them back to their owner.',
   n='UD 1.KAM “one day” (UD “day”, KAM marks a counted number). kuitman “while, until”; MUL.MEŠ “the stars”. '
     'iš-ḫi-iš-ši “to its owner”: Hrozný notes the scribe wrote “his” where “their” is meant. pennai “he drives '
     '(away)”. The first word UD is restored from the duplicate KBo VI 2.'),
 U(80, 9, '[tá]k-ku UDU-un <A-NA> UR.BAR.RA ku-iš-ki pí-eš-ši-iz-zi iš-ḫa-aš-ši-iš / '
          '{[U]ZU}Ì da-a-i a-pa-a-ša-az KUŠ UDU da-a-i',
   col='IV',
   l='If a-sheep to-a-wolf anyone throws, its-owner the-fat-meat takes, and-he-for-himself the-hide of-the-sheep '
     'takes.',
   i='If anyone throws a sheep to a wolf, its owner takes the meat, and the other man takes the sheepskin.',
   n='A-NA is Akkadian “to”. UZU (raised) marks meat; Ì is “fat, oil”, so UZU.Ì is the fat meat. KUŠ “hide”. '
     'Hrozný took pešsizzi as “snatches (from) a wolf”; most later readers take it as throwing the sheep to the '
     'wolf, which fits the owner keeping the meat and the other man getting only the hide.'),
 U(81, 11, 'ták-ku ŠAḪ.ŠE ku-iš-ki ta-a-i-iz-zi ka-ru-ú 1 MA.NA KÙ.BABBAR pí-eš-kir / '
           'ki-nu-na 12 GÍN KÙ.BABBAR pa-a-i ' + PARN,
   col='IV',
   l='If a-fattened-pig anyone steals, formerly 1 mina of-silver they-gave; now 12 shekels of-silver he-gives, '
     'and-to-his-house he-looks.',
   i='If anyone steals a fattened pig, they used to give one mina of silver. Now he shall pay twelve shekels of '
     'silver; and he shall be answerable with his house.',
   n='ŠAḪ “pig”; the second sign (ŠE “grain”) marks a grain-fed, fattened animal (read ŠAḪ.NIGA today). '
     'A mina (MA.NA) is 40 shekels in the Hittite reckoning.'),
 U(82, 13, 'ták-ku ŠAḪ ḫi-la-an-na-aš ku-iš-ki ta-a-i-iz-zi 6 GÍN KÙ.[BABBAR] / '
           'pa-a-i pár-na-aš-še-e-a šu-wa-a-iz-[z]i',
   col='IV',
   l='If a-pig of-the-courtyard anyone steals, 6 shekels of-silver he-gives, and-to-his-house he-looks.',
   i='If anyone steals a courtyard pig, he shall pay six shekels of silver; and he shall be answerable with his '
     'house.',
   n='ḫilannaš “of the courtyard” (ḫila- “court, yard”): a pig kept about the house rather than fattened.'),
 U(83, 15, 'ták-ku ŠAḪ ar-ma-an-da-an ku-iš-ki ta-a-i-iz-zi 6 GÍN KÙ.[BABBAR pa-a-i] / '
           '<Ù> ŠAḪ.TUR kap-pu-u-an-zi <A-NA> 2 ŠAḪ.TUR PA ŠE pa-a-i pár-n[a-aš-še-e-a šu-wa-a]-i-iz-zi',
   col='IV',
   l='If a-sow pregnant anyone steals, 6 shekels of-silver he-gives; and the-piglets they-count: for 2 piglets '
     'a-PA of-barley he-gives, and-to-his-house he-looks.',
   i='If anyone steals a pregnant sow, he shall pay six shekels of silver, and the piglets are counted: for every '
     'two piglets he gives one PA of barley; and he shall be answerable with his house.',
   n='ŠAḪ.TUR “piglet” (TUR “small”). kappuwanzi “they count”. PA is a measure of grain; ŠE “barley”. The unborn '
     'piglets are valued as well as the sow.'),
 U(84, 17, 'ták-ku ŠAḪ ar-ma-an-da-an ku-iš-ki wa-al-aḫ-zi na-aš a-ki <A-[WA-ZU]> <[QA-TAM-M]A>-pát',
   col='IV',
   l='If a-sow pregnant anyone strikes and-it dies, its-matter likewise-just.',
   i='If anyone strikes a pregnant sow and it dies, the case is the same.',
   n='The same payment as for stealing a pregnant sow (§83).'),
 U(86, 19, 'ták-ku ŠAḪ še-e-li-ia na-aš-ma A.ŠÀ-ni {GIŠ}KIRI₆-ni pa-i[z-zi ta š]e-e-li-ia-aš / '
           'iš-ḫa-a-aš A.ŠÀ-na-aš {GIŠ}KIRI₆-aš wa-al-aḫ-zi na-aš a-ki na-an iš-ḫi-iš-ši / '
           'EGIR-pa pa-a-i ták-ku-an <Ú-UL>-ma pa-a-i na-aš {LÚ}NÍ.ZU-aš ki-i-ša',
   col='IV',
   l='If a-pig onto-a-grain-heap or into-a-field, into-a-garden goes, and the-owner of-the-grain-heap, of-the-field, '
     'of-the-garden strikes-(it) and-it dies, it to-its-owner back he-gives; if-it not however he-gives, he '
     'a-thief becomes.',
   i='If a pig goes onto a grain heap, into a field or into a garden, and the owner of the heap, field or garden '
     'strikes it and it dies, he shall give it back to its owner. If he does not give it back, he becomes a thief.',
   n='šēli “grain heap” (Hrozný guessed “meadow” or “vineyard”). GIŠ.KIRI₆ “garden, orchard” (Hrozný read GIŠ.SAR, '
     'the same sign). The owner of the land may kill a trespassing pig but may not keep the carcass.'),
 U(87, 22, 'ták-ku UR.GI₇ {LÚ}SIPA-aš ku-iš-ki wa-al-aḫ-zi na-aš a-ki 20 GÍN KÙ.BABBAR pa-a-i / ' + PARN,
   col='IV',
   l='If the-dog of-a-shepherd anyone strikes and-it dies, 20 shekels of-silver he-gives, and-to-his-house he-looks.',
   i='If anyone strikes a shepherd’s dog and it dies, he shall pay twenty shekels of silver; and he shall be '
     'answerable with his house.',
   n='UR.GI₇ “dog” (Hrozný read UR.KU, the same signs). LÚ SIPA “shepherd”. The sheepdog is priced far above an '
     'ordinary dog (§89: one shekel).'),
]
