# §164–167 (Hrozný 1922 pp. 126–129, KBo VI 26 obv. I 28–45), modern notation
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from compile import U

TITLE = '𒁖𒆪 𒆰𒉌 𒊺𒅕'
TITLE_READ = 'ták-ku NUMUN-ni še-ir'
ABOUT = ('The Hittite Laws, second tablet, §164–167: two offences against the sacred. A man who goes to seize '
         'property and starts a quarrel, breaking the offering bread or opening the wine vessel, must pay animals, '
         'bread and beer and purify the house. A man who sows his seed over another man’s sown field once died '
         'for it, dragged apart by two teams of oxen; now sheep die in his place, and the first sower reaps the '
         'field. Parts of these laws are hard to understand, and the notes say where.')

UNITS = [
 U(164, 28, 'ták-ku ap-pa-at-ri-wa-an-zi ku-iš-k[i p]a-iz-zi / '
            'ta šu-ul-la-tar i-e-iz-z[i n]a-aš-šu {NINDA}ḫar-ši-in / '
            'na-aš-ma {GIŠ}GEŠTIN iš-pa-an-du-zi k[i-n]u-zi',
   col='I',
   l='If to-seize anyone goes, and a-quarrel he-makes, either the-thick-bread or the-wine libation-vessel he-opens,',
   i='If anyone goes to seize someone’s property and starts a quarrel, and either breaks the offering bread or opens '
     'the wine for the libation,',
   n='appatriwanzi “to seize, to impound” (compare §76). šullatar “quarrel”. NINDA ḫaršin: NINDA (raised) marks '
     'bread; ḫarši- is a thick loaf used in offerings (Hrozný read NÍG.ARA-šin, “fine flour”). išpanduzi “libation '
     'vessel”; kinuzi “he opens, breaks”. The sentence runs on into the next law. An a- before the first word '
     'seems to have been erased.'),
 U(165, 31, 'ta 1 UDU 10 NINDA.ḪI.A 1 {DUG}KA.GAG pa-a-i t[a É]-<SÚ> EGIR-pa / '
            'šu-up-pí-ia-aḫ-ḫi ku-it-ma-an MU.KAM-z[a] me-e-ḫu-ni a-ri / '
            'ta É-iš-ši SAG.KI-za ḫar-zi',
   col='I',
   l='then 1 sheep, 10 breads, 1 jug-of-beer he-gives, and his-house again he-purifies. Until the-year to-its-time '
     'arrives, and his-house with-the-forehead(?) he-holds.',
   i='he shall give one sheep, ten loaves and one jug of beer, and purify the house again. Until the year has come '
     'round, he keeps away from his house(?).',
   n='DUG KA.GAG is a jug of beer (DUG marks a vessel). šuppiyaḫḫi “he makes pure”: the broken offering has made '
     'the house unclean. MU.KAM-za mēḫuni ari “the year arrives at its time”. The last clause, “holds with the '
     'forehead to his house”, is not understood; Hrozný took it to mean that he finds his house safe a year later.'),
 U(166, 34, 'ták-ku NUMUN-ni še-ir NUMUN-an ku-iš-ki šu-ú-ni-iz-zi / '
            'GÚ-<SÚ> {GIŠ}APIN-an še-ir te-iz-z[i t]a <ṢI-IM-TI> GU₄.ḪI.A / '
            'tu-ri-ia-an-zi ki-e-el me-n[e]-eš-ši-it du-wa-a-an / '
            'ki-e-el-la me-ne-eš-ši-it du-wa-a-an / '
            'ne-e-ia-an-zi LÚ.MEŠ a-ki GU₄.ḪI.A-ia ak-kán-zi / '
            '<Ù> A.ŠÀ-<LAM> ka-ru-ú-pát ku-iš šu-ú-ni-it / '
            'ta-az a-pa-a-aš da-a-i ka-ru-ú ki-iš-ša-an e-eš-šir',
   col='I',
   l='If on-seed seed anyone sows, his-neck on the-plough they-put, and teams of-oxen they-harness; of-this its-face '
     'to-here, and-of-this its-face to-there they-turn; the-man dies, and-the-oxen die. And the-field first-just '
     'who sowed, that-one for-himself takes. Formerly thus they-did.',
   i='If anyone sows seed over another man’s seed, they put a plough on his neck and harness two teams of oxen, '
     'turning one team this way and the other that way. The man dies and the oxen die. And the one who sowed the '
     'field first takes it for himself. That is what they used to do.',
   n='NUMUN “seed”, šuniezzi “he sows”. GÚ-SÚ “his neck” (Akkadian -šu, Hrozný wrote GÚ.ZU). The punishment '
     'tears the man apart between two teams pulling in opposite directions (kēl … kella “of this one … of that '
     'one”, menešsit “its face”, duwan “this way, that way”). A.ŠÀ-LAM is Akkadian eqlam “the field”. Hrozný’s '
     'tezzi “he puts” is uncertain.'),
 U(167, 41, 'ki-nu-na 1 UDU LÚ-na-aš ka-aš-ša-aš-ša-aš ḫu-it-ti-an-ta / '
            '2 UDU.ḪI.A GU₄.ḪI.A ka-aš-ša-aš-ša-aš ḫu-u-it-ti-an-ta 30 NINDA.ḪI.A / '
            '3 {DUG}KA.GAG pa-a-i ta a-ap-pa šu-up-pí-ia-aḫ-ḫi / '
            '<Ù> A.ŠÀ-<LAM> ka-ru-ú-pát ku-iš šu-ú-ni-e-it / '
            'ta-az a-pa-a-aš wa-ar-aš-zi',
   col='I',
   l='Now 1 sheep of-the-man in-place(?) they-drag, 2 sheep of-the-oxen in-place(?) they-drag; 30 breads, 3 jugs-of-beer '
     'he-gives, and again he-purifies. And the-field first-just who sowed, that-one for-himself reaps.',
   i='Now a sheep is dragged off in place of the man, and two sheep in place of the oxen. He gives thirty loaves and '
     'three jugs of beer and purifies (the field) again. And the one who sowed the field first reaps it.',
   n='The old death penalty is replaced by a substitute: sheep die in the man’s and the oxen’s place. The word '
     'kaššaššaš, taken here as “in place of”, is uncertain, and Hrozný thought its middle sign might be ta. '
     'ḫuittiyanta “they drag”. waršzi “he reaps, harvests” (Hrozný: “he cultivates”).'),
]
