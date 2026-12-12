# §187, 189–190, 193–195 (Hrozný 1922 pp. 142–147, KBo VI 26 rev. III 20–53), modern notation
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from compile import U

TITLE = '𒄷𒌨𒆠𒅋'
TITLE_READ = 'ḫu-u-ur-ki-il'
ABOUT = ('The Hittite Laws, second tablet, §187–195: forbidden unions. The code calls them ḫurkel, an abomination: '
         'intercourse with an animal, with one’s mother, daughter or son, with a brother’s living wife, or with a '
         'woman and her daughter or sister. Some unions are declared no offence. A widow is taken by her husband’s '
         'brother, then by his father (the custom of levirate marriage). These laws are frank; they are translated '
         'as written. §188 (the animal’s name is lost), §191 and §192 (lines erased by the scribe) are left out.')

UNITS = [
 U(187, 20, 'ták-ku LÚ-iš GU₄-aš kat-ta [wa-aš-t]a-i ḫu-u-ur-ki-il a-ki-aš / '
            'LUGAL-an a-aš-ki ú-wa-t[e-ez-z]i ku-en-zi-ma-an LUGAL-uš / '
            'ḫu-iš-n[u]-zi-i[a-an] [LUGAL-u]š LUGAL-i-ma-aš <Ú-UL> ti-ia-iz-zi',
   col='III',
   l='If a-man with-a-cow sins: an-abomination; he-dies. To-the-king’s gate they-bring-(him); kills-him-either '
     'the-king, spares-him-or the-king; to-the-king however he not approaches.',
   i='If a man has intercourse with a cow, it is an abomination, and he shall die. They bring him to the king’s '
     'court; the king may have him killed or may spare him. But he shall not come near the king.',
   n='katta waštai “sins with” (literally “sins down with”). ḫurkel “abomination”, a capital offence (Hrozný: '
     '“punishment”). The case goes to the king, who alone may pardon. The guilty man is unclean and may not '
     'approach the king in person. Hrozný notes that GU₄ covers ox, bull and cow alike.'),
 U(189, 26, '[ták-ku LÚ-i]š a-pí-e-e[l-p]í an-na-ša-aš kat-ta wa-aš-ta-i / '
            'ḫ[u]-u-[u]r-k[i]-il ták-ku [LÚ-iš] DUMU.MUNUS-aš kat-ta wa-aš-ta-i / '
            'ḫ[u]-u-[u]r-k[i]-il ták-ku LÚ-[iš] [D]UMU.NITA-aš kat-ta wa-aš-ta-i ḫu-u-ur-ki-il',
   col='III',
   l='If a-man with-his-own mother sins: an-abomination. If a-man with-a-daughter sins: an-abomination. If a-man '
     'with-a-son sins: an-abomination.',
   i='If a man has intercourse with his own mother, it is an abomination. If a man has intercourse with his '
     'daughter, it is an abomination. If a man has intercourse with his son, it is an abomination.',
   n='apēl-pát annašaš “of his very own mother”. DUMU.MUNUS “daughter”, DUMU.NITA “son” (Hrozný read TUR.SAL and '
     'TUR.UŠ).'),
 U(190, 29, 't[á]k-[k]u-uš-ša-an <EL-LUM>-iš-ti ti-an-zi LÚ-ma MUNUS-TUM <Ú-UL> ḫa-ra-a-tar / '
            'ták-ku LÚ-aš {MUNUS}an-na-wa-la-na-aš-ša kat-ta wa-aš-ta-i / '
            '<Ú-UL> ḫa-ra-tar ták-ku ad-d[a]-aš-ši-iš-ša TI-an-za ḫu-u-ur-ki-il',
   col='III',
   l='If-they freely(?) come, man or woman, not an-offence. If a-man with-a-stepmother-too sins, not an-offence; '
     'if his-father-however living, an-abomination.',
   i='If they come together freely(?), man and woman, it is no offence. If a man has intercourse with his '
     'stepmother, it is no offence; but if his father is still alive, it is an abomination.',
   n='The first sentence is uncertain. Hrozný read EL-ište “freely”, from the Akkadian word for “free”; later '
     'scholars read the passage differently, and its sense is disputed. ḫaratar “offence”. annawalana- '
     '“stepmother” (Hrozný: “mother-in-law”). TI-anza “living” (TI “life”).'),
 U(193, 40, 'ták-ku LÚ-iš MUNUS-an ḫar-zi ta LÚ-iš a-ki DAM-<SÚ> / '
            'ŠEŠ-<ŠU> da-a-i ta-an <A-BU-ŠU> da-a-i / '
            'm[a]-a-a[n] t[a]-a-a[n] <A-BU-ŠU>-ia a-ki MUNUS-na-an-na / '
            'ku-in ḫar-ta 1 ŠEŠ-<ŠU> da-a-i <Ú-UL> ḫa-ra-tar',
   col='III',
   l='If a-man a-woman has, and the-man dies, his-wife his-brother takes; then-her his-father takes. When '
     'a-second-time his-father-too dies, and-the-woman whom he-had, 1 brother-of-his takes: not an-offence.',
   i='If a man has a wife and the man dies, his brother takes his widow, and then his father takes her. When the '
     'father too dies, one of the father’s brothers takes the woman he had. It is no offence.',
   n='This is levirate marriage: a widow passes to her dead husband’s kin. ŠEŠ “brother” (Hrozný read AḪU). '
     'A-BU-ŠU is Akkadian “his father”. Hrozný noted that the word “brother” in the second line may have been '
     'erased by the scribe.'),
 U(194, 44, 'ták-ku {LÚ}<EL-LAM> GÉME.ḪI.A-uš an-na-ni-ku-uš an-na-aš-ma-an-na / '
            'ú-en-zi <Ú-UL> ḫa-ra-tar ták-ku a-ra-u-wa-an-ni-in / '
            '<AT-ḪU-Ú-TIM> še-eš-kán-zi <Ú-UL> ḫa-ra-tar / '
            'ták-ku GÉME-aš na-aš-ma {MUNUS}KAR.KID-aš kat-ta at-ta-aš / '
            '<Ù> DUMU-<ŠU> še-eš-kán-zi <Ú-UL> ḫa-ra-tar',
   col='III',
   l='If a-man free slave-women sisters and-their-mother sleeps-with: not an-offence. If a-free-woman brothers '
     'sleep-with: not an-offence. If with-a-slave-woman or with-a-prostitute the-father and his-son sleep: '
     'not an-offence.',
   i='If a free man sleeps with slave women who are sisters, and with their mother, it is no offence. If brothers '
     'sleep with a free woman, it is no offence. If a father and his son sleep with a slave woman or a prostitute, '
     'it is no offence.',
   n='annanekuš “sisters (by the same mother)”, annaš-man-a “and their mother”. arawanni- “free (woman)”. '
     'AT-ḪU-Ú-TIM is Akkadian “brothers”. MUNUS KAR.KID “prostitute” (Hrozný read KAR.LIL). šeškanzi “they sleep '
     '(with)”. Hrozný read the first word of the second sentence differently; the reading here follows the '
     'duplicate.'),
 U(195, 49, 'ták-ku LÚ-aš <MA-ḪAR> DAM <A-ḪI-ŠU> še-eš-ki-iz-zi <A-ḪU-ŠU>-ma / '
            'ḫu-u-iš-wa-an-za ḫu-u-ur-ki-il ták-ku LÚ-aš / '
            '{MUNUS}a-ra-u-wa-an-ni-in ḫar-zi ta DUMU.MUNUS-ši-ia ša-li-ga / '
            'ḫu-u-ur-ki-il ták-ku DUMU.MUNUS-<ZA> ḫar-zi ta an-ni-iš-ši / '
            'na-aš-ma NIN-iš-ši ša-li-i-ga ḫu-u-ur-ki-el',
   col='III',
   l='If a-man with the-wife of-his-brother sleeps, his-brother-however living: an-abomination. If a-man a-free-woman '
     'has, and with-her-daughter-too he-lies: an-abomination. If a-daughter he-has, and with-her-mother or '
     'with-her-sister he-lies: an-abomination.',
   i='If a man sleeps with his brother’s wife while his brother is alive, it is an abomination. If a man has a free '
     'woman as wife and also lies with her daughter, it is an abomination. If he has the daughter as wife and lies '
     'with her mother or her sister, it is an abomination.',
   n='MA-ḪAR “with, before”, A-ḪI-ŠU “of his brother”, A-ḪU-ŠU “his brother”: Akkadian. šaliga “he lies with”. '
     'DUMU.MUNUS-ZA “daughter” with the Hittite object ending. NIN “sister” (Hrozný: SAL+KU, the same sign). '
     'Compare the brother’s widow of §193: once the brother is dead, the same union is lawful.'),
]
