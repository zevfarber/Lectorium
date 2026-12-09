# §175–180 (Hrozný 1922 pp. 134–137, KBo VI 26 obv. II 17–41), modern notation
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from compile import U

TITLE = '𒊭 𒄞𒀳𒇲 𒅆𒅆𒋗'
TITLE_READ = 'ŠA GU₄.APIN.LAL ŠI-IM-ŠU'
ABOUT = ('The Hittite Laws, second tablet, §175–180: a free woman who marries a herdsman, the price of skilled men, '
         'and the opening of the great price list: oxen, cows, calves, sheep, goats, horses, mules and donkeys, each '
         'with its price in silver. §176 (a bull kept in a pen, and the price of craftsmen) is left out: some of its '
         'signs and words cannot yet be read with confidence. Where a number on the tablet is unclear, the note says '
         'so.')

UNITS = [
 U(175, 17, 'ták-ku {LÚ}SIPA.UDU na-aš-ma {LÚ}AGRIG MUNUS-an <EL-LI-TAM> da-a-i / '
            'na-aš na-aš-šu MU.2.KAM na-aš-ma <I-NA> MU.4.KAM GÉME e-eš-zi / '
            '<Ù> DUMU.MEŠ-<ŠU> i[š]-ḫu-na-a-an-zi iš-ḫu-uz-zi-ia-aš-ša / '
            '<Ú-UL> ku-iš-ki e-ip-zi',
   col='II',
   l='If a-shepherd or an-estate-steward a-woman free takes, she either in-the-2nd-year or in-the-4th-year a-slave '
     'becomes; and her-children they-bind(?), and-a-belt not anyone seizes.',
   i='If a shepherd or an estate steward marries a free woman, she becomes a slave after two years or after four. '
     'Her children are bound(?), and no one takes hold of the belt.',
   n='LÚ SIPA.UDU “shepherd of sheep”; LÚ AGRIG “estate steward” (Hrozný read the sign as IGI+DUB, “mixer of '
     'ointments”). EL-LI-TAM is Akkadian “free” (feminine). These men were probably bound to an estate, and a wife '
     'came to share their status. The last sentence, about the children and a belt (išḫuzziya-), is not '
     'understood; Hrozný guessed that a belt marked a bondsman.'),
 U(177, 27, 'ták-ku {LÚ}MUŠEN.DÙ-a[n] [pár]-na-nu-wa-an-ta-an ku-iš-ki wa-a-ši / '
            '25 G[Í]N KÙ.BABB[AR] pa-a-i ták-ku LÚ-an na-aš-ma MUNUS-an / '
            'dam-pu-u-pí-i[n] ku-iš-ki wa-a-ši 20 GÍN KÙ.BABBAR pa-a-i',
   col='II',
   l='If a-bird-man trained(?) anyone buys, 25 shekels of-silver he-gives. If a-man or a-woman untrained anyone '
     'buys, 20 shekels of-silver he-gives.',
   i='If anyone buys a trained bird-catcher, he pays twenty-five shekels of silver. If anyone buys an untrained man '
     'or woman, he pays twenty shekels of silver.',
   n='LÚ MUŠEN.DÙ is a bird-catcher or augur, one who reads omens from birds (Hrozný read ḪU.KAK, the same signs, '
     'as “fowler”). parnanuwantan “trained”(?) is uncertain. dampupi- “untrained, unskilled”. wāši “he buys”: '
     'from here on the tablet is a list of prices.'),
 U(178, 30, '<ŠA> GU₄.APIN.LAL 15 GÍN KÙ.BABBAR <ŠI-IM-ŠU> <ŠA> 1 GU₄.MAḪ 10 GÍN KÙ.BABBAR <ŠI-IM-ŠU> / '
            '<ŠA> 1 GU₄.ÁB.GAL 7 GÍN KÙ.BABBAR <ŠI-IM-ŠU> 1 GU₄.APIN.LAL 1 GU₄.ÁB / '
            'i-ú-ga-aš-š[a] [5] GÍN KÙ.BABBAR <ŠI-IM-ŠU> nu <ŠA> 1 GU₄ ša-ú-i-ti-iš-ta-aš / '
            '4 GÍN KÙ.BABBAR pa-a-i ták-ku GU₄.ÁB ar-ma-aḫ-ḫa-an-ti / '
            '8 GÍN KÙ.BABBAR <Š[A]> 1 AMAR 2 GÍN KÙ.BABBAR <ŠI-IM-ŠU> 1 ANŠE.KUR.RA.NITA / '
            '1 ANŠE.KUR.RA.MUNUS.AL.L[A]L <ŠA> 1 ANŠE.NITA 1 ANŠE.MUNUS.AL.LAL <ŠI-IM-ŠU> <QA-TAM-MA>-pát',
   col='II',
   l='Of a-plough-ox 15 shekels of-silver its-price; of 1 bull 10 shekels of-silver its-price; of 1 big-cow 7 '
     'shekels of-silver its-price; 1 plough-ox, 1 cow, and-a-yearling, 5 shekels of-silver its-price; and for 1 '
     'weanling ox 4 shekels of-silver he-gives; if a-cow pregnant, 8 shekels of-silver; of 1 calf 2 shekels '
     'of-silver its-price; 1 stallion, 1 mare, of 1 he-donkey, 1 she-donkey, its-price likewise-just.',
   i='The price of a plough-ox is fifteen shekels of silver; of a bull, ten; of a full-grown cow, seven. A yearling '
     'plough-ox or cow costs five shekels, and for a weanling one gives four. A pregnant cow costs eight shekels; a '
     'calf, two. A stallion, a mare, a he-donkey and a she-donkey are priced in the same way.',
   n='ŠA … ŠI-IM-ŠU is Akkadian “of … its price” (šīmšu). GU₄.ÁB.GAL “big cow”, AMAR “calf”, NITA “male”. Hrozný '
     'was unsure whether the plough-ox’s price is 15 or 12, and the yearlings’ price is partly broken (he read '
     '[2]+3). armaḫḫanti “pregnant”.'),
 U(179, 36, 'ták-ku 1 UDU 1 GÍN KÙ.BABBAR <[Š]I-IM-ŠU> <ŠA> 3 ÚZ 2 GÍN KÙ.BABBAR <ŠI-IM-ŠU> / '
            '<ŠA> 2 SILA₄ 1 GÍN KÙ.BABBAR <Š[I-I]M-ŠU-NU> <ŠA> 2 MÁŠ.TUR ½ GÍN <ŠI-IM-ŠU>',
   col='II',
   l='If 1 sheep, 1 shekel of-silver its-price; of 3 goats 2 shekels of-silver its-price; of 2 lambs 1 shekel '
     'of-silver their-price; of 2 kids ½ shekel its-price.',
   i='A sheep costs one shekel of silver; three goats, two shekels; two lambs, one shekel; two kids, half a shekel.',
   n='ÚZ “she-goat”, SILA₄ “lamb”, MÁŠ.TUR “kid” (MÁŠ “goat” + TUR “small”). ŠI-IM-ŠU-NU “their price”; the scribe '
     'twice wrote “its price” where “their” is meant.'),
 U(180, 38, 'ták-ku 1 ANŠE.KUR.RA tu-ri-ia-u-aš 20 GÍN KÙ.BABBAR <ŠI-IM-ŠU> / '
            '<ŠA> 1 ANŠE.GÌR.NUN.NA 1 MA.NA KÙ.BABBAR <ŠI-IM-ŠU> <ŠA> 1 ANŠE.KUR.RA / '
            '14 GÍN KÙ.BABBAR <ŠI-IM-ŠU> <ŠA> 1 ANŠE.KUR.RA.NITA i-ú-ga-aš 10 GÍN KÙ.BABBAR <ŠI-IM-ŠU> / '
            '<ŠA> 1 ANŠE.KUR.RA.MUNUS.AL.LAL i-ú-ga-aš 15 GÍN KÙ.BABBAR <ŠI-IM-ŠU>',
   col='II',
   l='If 1 horse of-harnessing, 20 shekels of-silver its-price; of 1 mule 1 mina of-silver its-price; of 1 horse 14 '
     'shekels of-silver its-price; of 1 stallion a-yearling 10 shekels of-silver its-price; of 1 mare a-yearling '
     '15 shekels of-silver its-price.',
   i='A draught horse costs twenty shekels of silver; a mule, one mina; a horse, fourteen shekels; a yearling '
     'stallion, ten shekels; a yearling mare, fifteen shekels.',
   n='The mule is by far the most valuable animal on the list (a mina is forty shekels). Hrozný thought the '
     'draught horse’s price might be 30 rather than 20.'),
]
