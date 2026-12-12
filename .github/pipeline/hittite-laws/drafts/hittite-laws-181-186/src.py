# §181, 185–186 (Hrozný 1922 pp. 136–143, KBo VI 26 obv. II 42–47, rev. III 9–19), modern notation
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from compile import U

TITLE = '𒊭 𒃷 𒄑𒃾'
TITLE_READ = 'ŠA IKU GIŠ.GEŠTIN'
ABOUT = ('The Hittite Laws, second tablet, §181–186: more of the price list. Young horses, copper, oils, butter, '
         'honey and cheese; a vineyard; hides of cattle, sheep and goats; and meat, where a buyer of carcasses '
         'pays in live sheep. §182 (garments), §183 (grain and fields) and §184 are left out: lines in them are '
         'broken on this tablet. Where the scribe miscopied a sign, the corrected reading is shown and the '
         'tablet’s own reading is given in the note.')

KB = 'KÙ.BABBAR'
UNITS = [
 U(181, 42, '<ŠA> 1 ANŠE.KUR.RA.NITA <Ù> <ŠA> 1 ANŠE.KUR.RA.MUNUS.AL.LAL ša-ú-i-ti-iš-ta-aš / '
            '4 GÍN ' + KB + ' <ŠI-IM-ŠU> 4 MA.NA URUDU 1 GÍN ' + KB + ' <ŠI-IM-ŠU> / '
            '<ŠA> 1 zi-mi-it-ta-ni Ì.DÙG.GA 2 GÍN ' + KB + ' <ŠA> 1 zi-mi-it-ta-[ni] / '
            'Ì.ŠAḪ 1 GÍN ' + KB + ' <ŠA> 1 zi-mi-it-ta-ni Ì.NUN 1 GÍN ' + KB + ' / '
            '<ŠA> 1 zi-mi-id-da-ni LÀL 1 GÍN ' + KB + ' <ŠA> 2 GA.KIN.AG [1] [GÍN] [' + KB + '] / '
            '<ŠA> 3 IM.ZU 1 GÍN ' + KB + ' <ŠI-IM-ŠU>',
   col='II',
   l='Of 1 stallion and of 1 mare weanlings, 4 shekels of-silver its-price; 4 minas of-copper, 1 shekel of-silver '
     'its-price; of 1 zimittani of-fine-oil, 2 shekels of-silver; of 1 zimittani of-lard, 1 shekel of-silver; of 1 '
     'zimittani of-butter, 1 shekel of-silver; of 1 zimiddani of-honey, 1 shekel of-silver; of 2 cheeses, 1 '
     'shekel of-silver; of 3 rennets(?), 1 shekel of-silver its-price.',
   i='A weanling stallion or mare costs four shekels of silver. Four minas of copper cost one shekel. A zimittani '
     'of fine oil costs two shekels; of lard, one shekel; of butter, one shekel; of honey, one shekel. Two cheeses '
     'cost one shekel, and three rennets(?) one shekel.',
   n='zimittani is a measure for liquids, size unknown. Ì.DÙG.GA “sweet oil”, Ì.ŠAḪ “lard”, Ì.NUN “butter”, '
     'LÀL “honey” (Hrozný notes a slip in the sign), GA.KIN.AG “cheese” (GA “milk”). IM.ZU is Hrozný’s reading '
     '“leaven”; it may be rennet for cheese-making. The price of the cheese is restored from the duplicate.'),
 U(185, 9, '<ŠA> 1 IKU {GIŠ}KIRI₆ {GIŠ}GEŠTIN 1 MA.NA ' + KB + ' <ŠI-IM-ŠU> / '
           '<ŠA> KUŠ GU₄.GAL 1 GÍN ' + KB + ' <ŠA> 5 KUŠ GU₄ ša-ú-i-ti-iš-ta-aš / '
           '1 GÍN ' + KB + ' <ŠA> 10 KUŠ AMAR 1 GÍN ' + KB + ' <ŠA> KUŠ UDU / '
           'wa-ar-ḫu-iš 1 GÍN ' + KB + ' <ŠA> 10 KUŠ UDU ḫa-ru-up-ti 1 GÍN ' + KB + ' / '
           '<ŠA> 4 KUŠ ÚZ 1 GÍN ' + KB + ' <ŠA> 15 KUŠ ÚZ wa-al-li / '
           '1 GÍN ' + KB + ' <ŠA> 20 KUŠ SILA₄ 1 GÍN ' + KB + ' <ŠA> 20 KUŠ MÁŠ.TUR / '
           '1 GÍN ' + KB + ' 2 GU₄.GAL UZU-<ŠU-NU> ku-iš wa-a-ši 1 UDU pa-a-i',
   col='III',
   l='Of 1 iku of-vineyard 1 mina of-silver its-price; of the-hide of-a-big-ox 1 shekel of-silver; of 5 hides of-oxen '
     'weanlings 1 shekel of-silver; of 10 hides of-calves 1 shekel of-silver; of the-hide of-a-sheep woolly 1 '
     'shekel of-silver; of 10 hides of-sheep plucked 1 shekel of-silver; of 4 hides of-goats 1 shekel of-silver; '
     'of 15 hides of-goats plucked(?) 1 shekel of-silver; of 20 hides of-lambs 1 shekel of-silver; of 20 hides '
     'of-kids 1 shekel of-silver. 2 big-oxen their-meat who buys, 1 sheep he-gives.',
   i='An iku of vineyard costs one mina of silver. The hide of a full-grown ox costs one shekel; five hides of '
     'weanling calves, one shekel; ten calf hides, one shekel. A woolly sheepskin costs one shekel; ten plucked '
     'sheepskins, one shekel; four goat hides, one shekel; fifteen plucked(?) goat hides, one shekel; twenty lamb '
     'hides, one shekel; twenty kid hides, one shekel. Whoever buys the meat of two full-grown oxen gives one '
     'sheep.',
   n='IKU is a measure of area, about a third of a hectare. KUŠ “hide”. warḫuiš “rough, woolly”; ḫarupti '
     '“plucked” (the wool torn off); walli is uncertain. The tablet writes “oxen” where “calves” (AMAR) is meant '
     'and “mina” where “shekel” is meant in the line for ten calf hides; both are corrected here. UZU-ŠU-NU '
     '“their meat” (UZU “meat”, Akkadian -šunu “their”).'),
 U(186, 16, '<ŠA> 2 GU₄ i-ú-ga-aš-ša-aš UZU-<ŠU-NU> k[u]-iš wa-a-ši 1 UDU pa-a-i / '
            '5 GU₄ ša-ú-i-ti-iš-ta-aš UZU-<[ŠU-N]U> ku-iš wa-a-ši 1 UDU pa-a-i / '
            '<ŠA> 10 UZU AMAR 1 UDU pa-a-i <Š[A]> 10 [UZU] UDU 1 UDU pa-a-i / '
            '<ŠA> 20 UZU SILA₄ 1 UDU pa-a-i <Š[A]> [20] [U]ZU MÁŠ.TUR ku-iš-ki wa-a-ši 1 UDU pa-a-i',
   col='III',
   l='Of 2 oxen yearlings their-meat who buys, 1 sheep he-gives; 5 oxen weanlings their-meat who buys, 1 sheep '
     'he-gives; of 10 meats of-calves 1 sheep he-gives; of 10 meats of-sheep 1 sheep he-gives; of 20 meats '
     'of-lambs 1 sheep he-gives; of 20 meats of-kids (if) anyone buys, 1 sheep he-gives.',
   i='Whoever buys the meat of two yearling oxen gives one sheep; of five weanling oxen, one sheep; of ten calves, '
     'one sheep; of ten sheep, one sheep; of twenty lambs, one sheep; and whoever buys the meat of twenty kids gives '
     'one sheep.',
   n='Carcass meat was cheap next to the living animal: ten dead sheep for one live one. Hrozný suspected that '
     '“2 yearlings” is a slip for 3.'),
]
