# §57–64 (Hrozný 1922 pp. 50–56, KBo VI 3 rev. III 26–48), modern notation
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from compile import U

TITLE = '𒁖𒆪 𒄞𒈤'
TITLE_READ = 'ták-ku GU₄.MAḪ'
ABOUT = ('The Hittite Laws, §57–64: stolen and branded livestock. A bull, a stallion, a ram: the law first defines '
         'the animal by age (a weanling or a yearling is not yet a bull; a two-year-old is), then sets the payment '
         'in animals of each age. Twice the code records that the old fine of thirty head has been halved. An animal '
         'found and re-branded (“cleaned”) costs seven head. The prices are paid in kind, the way a herding society '
         'counted wealth.')

PARN = 'pár-na-aš-še-e-a šu-wa-a-iz-zi'
UNITS = [
 U(57, 26, 'ták-ku GU₄.MAḪ ku-iš-ki ta-ia-az-zi ták-ku GU₄ ša-ú-i-ti-iš-za <Ú-UL> GU₄.M[AḪ-aš] / '
           'ták-ku GU₄ i-ú-ga-aš <Ú-UL> GU₄.MAḪ-aš ták-ku GU₄ ta-a-i-ú-ga-aš a-pa-a-aš GU₄.MA[Ḫ-aš] / '
           'ka-ru-ú 30 GU₄.ḪI.A pí-eš-kir ki-nu-na 15 GU₄.ḪI.A pa-a-i 5 ta-a-i-ú-ga-aš / '
           '5 GU₄ i-ú-ga-aš 5 GU₄ ša-a-ú-i-ti-iš-za pa-a-i ' + PARN,
   col='III',
   l='If a-bull anyone steals — if the-ox a-weanling, not a-bull; if the-ox a-yearling, not a-bull; if the-ox '
     'a-two-year-old, that-one a-bull — formerly 30 cattle they-gave; now 15 cattle he-gives: 5 two-year-olds, '
     '5 oxen yearlings, 5 oxen weanlings he-gives, and-to-his-house he-looks.',
   i='If anyone steals a bull — if it is a weanling, it is not a bull; if it is a yearling, it is not a bull; if it '
     'is a two-year-old, that is a bull — they used to give thirty cattle. Now he shall give fifteen cattle: five '
     'two-year-olds, five yearlings and five weanlings; and he shall be answerable with his house.',
   n='The ages: šāwitišza “weanling” (literally “of this year”), iugaš “yearling” (“one-yoke”, an animal old enough '
     'to be yoked), tāiugaš “two-year-old” (“two-yoke”). GU₄.MAḪ “bull” is GU₄ “ox” + MAḪ “great”. The same '
     'formerly-thirty, now-fifteen rule returns for the stallion and the ram.'),
 U(58, 30, 'ták-ku ANŠE.KUR.RA.MAḪ ku-iš-ki da-i-e-iz-zi ták-ku ša-ú-i-ti-iš-za <Ú-UL> / '
           'ANŠE.KUR.RA.MAḪ ták-ku i-ú-ga-aš <Ú-UL> ANŠE.KUR.RA.MAḪ [ták-k]u ta-a-ú-ga-aš a-pa-a-aš ANŠE.KUR.RA.MAḪ-aš / '
           'ka-ru-ú 30 ANŠE.KUR.RA.MEŠ pí-eš-kir ki-nu-na 15 ANŠE.KUR.RA.ḪI.A pa-a-i 5 ANŠE.KUR.RA.ḪI.A / '
           'ta-a-i-ú-ga-aš 5 ANŠE.KUR.RA ša-a-ú-i-ti-uš-za pa-a-i / ' + PARN,
   col='III',
   l='If a-stallion anyone steals — if a-weanling, not a-stallion; if a-yearling, not a-stallion; if a-two-year-old, '
     'that-one a-stallion — formerly 30 horses they-gave; now 15 horses he-gives: 5 horses two-year-olds, 5 horses '
     'weanlings he-gives, and-to-his-house he-looks.',
   i='If anyone steals a stallion — if it is a weanling, it is not a stallion; if it is a yearling, it is not a '
     'stallion; if it is a two-year-old, that is a stallion — they used to give thirty horses. Now he shall give '
     'fifteen horses: five two-year-olds and five weanlings; and he shall be answerable with his house.',
   n='ANŠE.KUR.RA “horse” is literally “donkey of the mountains” (ANŠE “donkey”, KUR.RA “mountain land”), the '
     'Sumerian way of naming the horse when it arrived from the east. This copy lists only two of the three age '
     'groups; the third (five yearlings) seems to have been skipped by the scribe.'),
 U(59, 35, 'ták-ku UDU <A-LUM> ku-iš-ki [t]a-a-i-iz-zi ka-ru-ú 30 UDU.ḪI.A pí-eš-kir ki-n[u-n]a [15] UDU.ḪI.A pa-a-i / '
           '5 UDU.SÍG.MUNUS 5 UDU.NITA 5 UDU.AŠ.MUNUS.GÀR pa-a-i ' + PARN,
   col='III',
   l='If a-ram anyone steals, formerly 30 sheep they-gave; now [15] sheep he-gives: 5 ewes, 5 wethers, 5 lambs '
     'he-gives, and-to-his-house he-looks.',
   i='If anyone steals a ram, they used to give thirty sheep. Now he shall give fifteen sheep: five ewes, five '
     'wethers and five lambs; and he shall be answerable with his house.',
   n='UDU “sheep”. Hrozný read the word for “ram” as A-LUM (now read differently); UDU.SÍG.MUNUS “ewe” (“wool-sheep, '
     'female”), UDU.NITA “male sheep”. The third group, UDU.AŠ.MUNUS.GÀR, is a young animal, probably lambs.'),
 U(60, 37, 'ták-ku GU₄.MAḪ ku-iš-ki ú-e-mi-e-iz-zi ta-an pár-ku-nu-zi iš-ḫa-aš-š[i-ša-an ka-ni-iš-zi] / '
           '7 GU₄.ḪI.A pa-a-i 2 GU₄ MU.2|MU_min 3 GU₄ MU.1|MU_diš 2 GU₄ ša-ú-i-ti-iš-za pa-a-i / ' + PARN,
   col='III',
   l='If a-bull anyone finds and-it cleans, its-owner [recognizes-it], 7 cattle he-gives: 2 oxen two-years-old, '
     '3 oxen one-year-old, 2 oxen weanlings he-gives, and-to-his-house he-looks.',
   i='If anyone finds a bull and removes its brand, and its owner recognizes it, he shall give seven cattle: two '
     'two-year-olds, three yearlings and two weanlings; and he shall be answerable with his house.',
   n='parkunuzi “he cleans” the animal: he removes the owner’s mark to pass it off as his own. MU.2 and MU.1 '
     '(“year 2”, “year 1”) give the ages; Hrozný notes that the numerals are written with horizontal wedges here. '
     'Hrozný printed ša(!) for the first sign of šāwitišza.'),
 U(61, 40, 'ták-ku ANŠE.KUR.RA.MAḪ ku-iš-ki ú-e-mi-ia-az-zi ta-an pár-ku-nu-zi iš-ḫa-[aš-ši-ša-an] / '
           'ka-ni-iš-zi 7 ANŠE.KUR.RA.MEŠ pa-a-i 2 ANŠE.KUR.RA MU.2|MU_min 3 ANŠE.KUR.RA MU.[1]|MU_diš / '
           '2 ša-ú-i-ti-iš-za pa-a-i ' + PARN,
   col='III',
   l='If a-stallion anyone finds and-it cleans, its-owner recognizes-it, 7 horses he-gives: 2 horses two-years-old, '
     '3 horses one-year-old, 2 weanlings he-gives, and-to-his-house he-looks.',
   i='If anyone finds a stallion and removes its brand, and its owner recognizes it, he shall give seven horses: two '
     'two-year-olds, three yearlings and two weanlings; and he shall be answerable with his house.'),
 U(62, 43, 'ták-ku UDU <A-LUM> ku-iš-ki ú-e-mi-ia-az-zi ta-an pár-ku-nu-zi iš-ḫa-aš-š[i-ša-an] / '
           'ka-ni-iš-zi 7 UDU.ḪI.A pa-a-i 2 UDU.SÍG.[MUNUS] 3 UDU.NITA 2 AŠ.MUNUS.GÀR pa-a-i / ' + PARN,
   col='III',
   l='If a-ram anyone finds and-it cleans, its-owner recognizes-it, 7 sheep he-gives: 2 ewes, 3 wethers, 2 lambs '
     'he-gives, and-to-his-house he-looks.',
   i='If anyone finds a ram and removes its brand, and its owner recognizes it, he shall give seven sheep: two ewes, '
     'three wethers and two lambs; and he shall be answerable with his house.'),
 U(63, 46, 'ták-ku GU₄.APIN.LAL ku-iš-ki da-a-i-iz-zi ka-ru-ú 15 GU₄.ḪI.A pí-eš-kir ki-nu-[n]a 1[0] GU₄.ḪI.A / '
           'pa-a-i 3 GU₄ MU.2|MU_min 3 GU₄ MU.1|MU_diš 4 ša-ú-i-ti-iš-za pa-a-i ' + PARN,
   col='III',
   l='If a-plough-ox anyone steals, formerly 15 cattle they-gave; now 10 cattle he-gives: 3 oxen two-years-old, '
     '3 oxen one-year-old, 4 weanlings he-gives, and-to-his-house he-looks.',
   i='If anyone steals a plough-ox, they used to give fifteen cattle. Now he shall give ten cattle: three '
     'two-year-olds, three yearlings and four weanlings; and he shall be answerable with his house.',
   n='GU₄.APIN.LAL “plough-ox”: GU₄ “ox”, APIN “plough”, LAL “bound (to)”. A trained draught animal was worth '
     'less in this code than a breeding bull.'),
 U(64, 48, 'ták-ku ANŠE.KUR.RA tu-u-ri-ia-u-wa-aš ku-iš-ki ta-a-i-iz-zi [u]d-dàr-še-it <QA-TAM-MA>-pát',
   col='III',
   l='If a-horse of-harnessing anyone steals, its-matter likewise-just.',
   i='If anyone steals a draught horse, the case is the same.',
   n='turiyawaš “of harnessing” (turiya- “to harness”). uddaršet “its matter” (uttar “word, matter”) with '
     'QA-TAM-MA “likewise”: the rule of §63 applies.'),
]
