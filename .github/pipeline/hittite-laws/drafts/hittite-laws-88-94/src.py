# §88–94 (Hrozný 1922 pp. 70–72, KBo VI 3 rev. IV 24–41), modern notation
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from compile import U

TITLE = '𒁖𒆪 𒉏𒇳'
TITLE_READ = 'ták-ku NIM.LÀL'
ABOUT = ('The Hittite Laws, §88–94: dogs, bees and burglary. The price of a dog depends on its work; a dog that eats '
         'lard may be killed and the lard taken from its belly with no compensation owed. Stolen bees and hives are '
         'paid for in silver. Then burglary: a free man or a slave caught before he gets into the house, and a free '
         'man who steals from a house, who must give back what he took and pay according to how much it was. '
         'Several words in these laws are restored, faded, from the duplicate tablet KBo VI 2, as Hrozný did.')

PARN = 'pár-na-aš-še-e-a šu-wa-a-i-iz-zi'
UNITS = [
 U(88, 24, 'ták-ku {LÚ}UR.GI₇-aš UR.GI₇-an ku-iš-ki wa-al-aḫ-zi na-aš a-ki 12 GÍN KÙ.BABBAR / '
           'pa-a-i ' + PARN,
   col='IV',
   l='If of-a-dog-man the-dog anyone strikes and-it dies, 12 shekels of-silver he-gives, and-to-his-house he-looks.',
   i='If anyone strikes a dog-keeper’s dog and it dies, he shall pay twelve shekels of silver; and he shall be '
     'answerable with his house.',
   n='LÚ UR.GI₇ “dog-man”: a keeper or trainer of dogs, perhaps a huntsman. Hrozný flagged the dog sign as unusual '
     'here.'),
 U(89, 26, 'ták-ku UR.GI₇ ḫi-la-an-na-aš ku-iš-ki wa-al-aḫ-zi na-aš a-ki 1 GÍN KÙ.BABBAR pa-a-i',
   col='IV',
   l='If a-dog of-the-courtyard anyone strikes and-it dies, 1 shekel of-silver he-gives.',
   i='If anyone strikes a yard dog and it dies, he shall pay one shekel of silver.'),
 U(90, 27, 'ták-ku UR.GI₇-aš Ì.ŠAḪ ka-ra-ap-pí <BE-E[L]> Ì.ŠAḪ ú-i-mi-ia na-an-kán ku-en-zi / '
           'na-aš-ta Ì-an šar-ḫu-wa-an-ta-az-še-it K[A]R-iz-zi šar-ni-ik-zi-il NU.GÁL',
   col='IV',
   l='If a-dog lard devours, the-owner of-the-lard finds-(it), and-it he-kills; then the-lard from-its-belly '
     'he-takes-out; compensation there-is-not.',
   i='If a dog eats lard and the owner of the lard finds it, he may kill it and take the lard out of its belly. '
     'There is no compensation.',
   n='Ì.ŠAḪ “pig fat, lard” (Ì “fat” + ŠAḪ “pig”). The tablet writes ú-i-mi-ia and leaves off the ending -zi '
     '“he finds” (the duplicate has it). šarḫuwantazšet “from its belly”. šarnikzil “compensation”, and NU.GÁL '
     '“there is not”: the dog’s owner cannot claim for his dog.'),
 U(91, 29, '[ták-ku] N[I]M.L[À]L.[Ḫ]I.A-an kam-ma-ri ku-iš-ki ta-a-i-iz-zi ka-ru-ú / '
           '[1 MA.NA KÙ.BABBAR] [pí]-[e]š-kir ki-nu-na 5 GÍN KÙ.BABBAR pa-a-i pár-na-aš-še-e-a šu-wa-a-iz-zi',
   col='IV',
   l='If bees in-a-swarm anyone steals, formerly 1 mina of-silver they-gave; now 5 shekels of-silver he-gives, '
     'and-to-his-house he-looks.',
   i='If anyone steals bees in a swarm, they used to pay one mina of silver. Now he shall pay five shekels of '
     'silver; and he shall be answerable with his house.',
   n='NIM.LÀL “bee” (NIM “fly” + LÀL “honey”: the honey-fly). kammari “in a swarm” or “in a hive” (Hrozný: '
     '“hive”). The old price is restored from the duplicate.'),
 U(92, 31, 'ták-k[u 2 É NIM.LÀL ták-k]u 3 É NIM.L[À]L ku-iš-ki ta-a-i-iz-zi / '
           'ka-ru-ú <BU-BU-ÚT-TA-NU-UM> <ŠA> NI[M.LÀL k]i-nu-na 6 GÍN KÙ.BABBAR pa-a-i / '
           'ták-ku É NIM.LÀL ku-iš-ki ta-a-i-[iz-zi ták-]ku <I-NA> <LÌB-BI> NIM.LÀL / '
           'NU.GÁL 3 GÍN KÙ.BABBAR pa-a-i',
   col='IV',
   l='If 2 houses of-bees, if 3 houses of-bees anyone steals, formerly the-stinging(?) of bees; now 6 shekels '
     'of-silver he-gives. If a-house of-bees anyone steals, if in-the-inside bees there-are-not, 3 shekels '
     'of-silver he-gives.',
   i='If anyone steals two or three beehives, formerly (the penalty was) to be stung by bees(?). Now he shall pay six '
     'shekels of silver. If anyone steals a beehive with no bees inside, he shall pay three shekels of silver.',
   n='É NIM.LÀL “house of bees”, a hive. The Akkadian word BU-BU-ÚT-TA-NU-UM is obscure; Hrozný guessed “food (prey) '
     'of the bees”, and a punishment by bee-stings is a common guess today. Either way, the old penalty was bodily '
     'and the new one is silver. I-NA LÌB-BI “in the inside” is Akkadian. The opening “two hives” is restored.'),
 U(93, 35, 'ták-ku LÚ-an <EL-LAM> ta-pí-eš-ni ap-pa-a[n-zi an-da-š]a-an pár-na na-a-ú-i / '
           '[p]a-iz-zi 12 GÍN KÙ.BABBAR pa-a-i ták-ku ÌR-a[n ta-pí-eš-n]i ap-pa-an-zi / '
           '[a]n-da-aš-ša-an pár-na na-a-ú-i pa-iz-zi 6 [GÍN KÙ.BABBAR] pa-a-i',
   col='IV',
   l='If a-man free at-the-outset(?) they-seize, in into-the-house not-yet he-goes, 12 shekels of-silver he-gives. '
     'If a-slave at-the-outset(?) they-seize, in into-the-house not-yet he-goes, 6 shekels of-silver he-gives.',
   i='If a free man is caught in the act, before he has got into the house, he shall pay twelve shekels of '
     'silver. If a slave is caught in the act, before he has got into the house, he shall pay six shekels of '
     'silver.',
   n='tapešni is uncertain: Hrozný guessed “in a storeroom”; it may mean “at the outset”, i.e. caught before the '
     'break-in was done. nāwi “not yet”. ÌR “slave” (Hrozný read IR). The numeral for the slave is partly broken '
     'here; the duplicate has 6.'),
 U(94, 38, '[t]ák-ku LÚ-<LUM> <EL-LUM> É-ir ta-a-i-iz-zi nu [ša-ku-wa-aš-ša]r-pát [pa-a-i] / '
           '[k]a-ru-ú ta-ia-zi-la-aš 1 MA.NA KÙ.BABBAR p[í-eš-kir ki-nu-na 12] GÍN KÙ.BABBAR / '
           '[pa]-a-i ták-ku me-ik-ki ta-a-i-e-iz-zi me-ik-k[i-še iš-ḫi-an-zi] / '
           '[tá]k-ku te-pu ta-a-i-iz-zi te-pu-uš-ši iš-ḫi-ia-a[n-zi pár-na-aš-še-e-a šu-wa-a]-iz-zi',
   col='IV',
   l='If a-man free a-house steals, then whole-just he-gives; formerly for-theft 1 mina of-silver they-gave, now '
     '12 shekels of-silver he-gives. If much he-steals, much on-him they-impose; if little he-steals, little '
     'on-him they-impose, and-to-his-house he-looks.',
   i='If a free man burgles a house, he shall give back in full what he took. For the theft they used to pay one '
     'mina of silver; now he shall pay twelve shekels. If he steals much, they impose much on him; if he steals '
     'little, they impose little; and he shall be answerable with his house.',
   n='É-ir “a house”: the Sumerian word-sign with the Hittite ending of parna- “house” (here per-). mekki “much”, '
     'tepu “little”; išḫianzi “they bind, impose (a fine)”. Many words in this law are restored, faded, from the '
     'duplicate KBo VI 2.'),
]
