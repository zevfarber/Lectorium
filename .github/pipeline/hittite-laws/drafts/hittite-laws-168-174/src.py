# §168–174 (Hrozný 1922 pp. 128–132, KBo VI 26 obv. I 46–53, II 1–16), modern notation
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from compile import U

TITLE = '𒁖𒆪 𒀀𒊮 𒍠𒀭'
TITLE_READ = 'ták-ku A.ŠÀ ZAG-an'
ABOUT = ('The Hittite Laws, second tablet, §168–174: boundaries, sorcery and the king’s court. Breaking a field’s '
         'boundary costs land and an offering; a buyer who moves a boundary must break bread to the Sun-god. Killing '
         'a snake while speaking another man’s name, a spell, costs a mina of silver, and a slave dies for it. '
         'Defying a judgement of the king or of a dignitary is punished with ruin or death. §171 (a mother who '
         'disowns her son) is left out: this copy has several scribal slips that make it hard to read. Some words '
         'are restored, faded, from the duplicate KBo VI 13, as Hrozný did.')

UNITS = [
 U(168, 46, 'ták-ku A.ŠÀ-an ZAG-an ku-iš-ki maš-ši-ia 1 ag-ga-la-an / '
            'pí-en-na-a-i <BE-EL> A.ŠÀ A.ŠÀ 1 gi-pí-eš-šar kar-aš-zi / '
            'ta-az da-a-i ZAG-an-na ku-iš maš-ši-ia 1 UDU 10 NINDA.ḪI.A / '
            '1 {DUG}KA.GAG pa-a-i ta A.ŠÀ-<LAM> EGIR-pa šu-up-pí-ia-aḫ-ḫi',
   col='I',
   l='If of-a-field the-boundary anyone breaks, 1 furrow he-drives-across, the-owner of-the-field of-field 1 '
     'gipeššar cuts and-for-himself takes; and-the-boundary who breaks, 1 sheep, 10 breads, 1 jug-of-beer gives, '
     'and the-field again he-purifies.',
   i='If anyone breaks a field’s boundary and drives one furrow across it, the owner of the field cuts off one '
     'gipeššar of the other man’s land and takes it for himself. And the one who broke the boundary gives one '
     'sheep, ten loaves and one jug of beer, and purifies the field again.',
   n='ZAG “boundary”. maššiya “breaks, violates” (Hrozný took it for “consecrates”). aggala- “furrow” (Hrozný: '
     '“a sacrificer”). gipeššar is a measure of length and area. The broken boundary also needs a ritual: the '
     'boundary stones were sacred.'),
 U(169, 50, 'ták-ku A.ŠÀ-<L[AM]> [ku-i]š-[k]i wa-a-ši [ta] [ZAG-an] [maš-ši-ia] / '
            '{NINDA}ḫar-ši-i[n] [da-a-i] [ta-an] [{d}UTU-i] [maš-ši-ia] [nu] [te-ez-zi] / '
            '{GIŠ}e-[el-zi-mi-it-wa] [ták-na-a] [ar-ši-ik-ki-it] / '
            'ki-iš-š[a-an te-ez-zi {d}UTU-uš {d}U-aš <Ú-UL> šu-ul-la-tar]',
   col='I',
   l='If a-field anyone buys and the-boundary breaks, thick-bread he-takes and-it to-the-Sun-god breaks and says: '
     '“My-scales(?) in-the-ground you-planted.” Thus he-says: “Sun-god, Storm-god: not a-quarrel.”',
   i='If anyone buys a field and breaks its boundary, he takes a thick loaf and breaks it to the Sun-god, and '
     'says: “You have set my scales(?) in the ground.” And he says this: “O Sun-god, O Storm-god, there is no '
     'quarrel.”',
   n='The raised d (for DINGIR “god”) marks a god’s name: UTU is the Sun-god, U (read IŠKUR or Tarḫunna) the '
     'Storm-god. elzimit “my scales”(?) is uncertain; the words seem to be a formula declaring the new boundary '
     'fair before the gods. Hrozný read UTU as the Sun-goddess and took šullatar here as “choice”. Most of this '
     'law is restored from the duplicate KBo VI 13, where it is whole.'),
 U(170, 1, '[tá]k-ku {LÚ}<EL-LUM> MUŠ-an ku-en-zi ta-me-e-el-la ŠU[M-an] / '
           'te-ez-zi 1 MA.NA KÙ.BABBAR pa-a-i ták-ku ÌR-ša a-pa-a-aš-pát a-k[i]',
   col='II',
   l='If a-man free a-snake kills, and-of-another the-name says, 1 mina of-silver he-gives; if a-slave however, '
     'that-one-just dies.',
   i='If a free man kills a snake and speaks another man’s name, he shall pay one mina of silver. If it is a '
     'slave, he dies.',
   n='Killing a snake while naming a person is a spell against that person: sorcery, which the Laws punish '
     'heavily (compare §44). MUŠ “snake”, ŠUM “name”. The scribe wrote LUM over an erased LAM.'),
 U(172, 9, 'ták-ku {LÚ}<EL-LAM> ki-iš-du-wa-an-ti MU.KAM-ti ku-iš-ki / '
           'ḫu-iš-nu-zi ta <PU-UḪ>-<ŠU> pa-a-i ták-ku ÌR-ša 10 GÍN KÙ.BABBAR pa-a-i',
   col='II',
   l='If a-man free in-a-hunger year anyone keeps-alive, then his-substitute he-gives; if a-slave however, 10 shekels '
     'of-silver he-gives.',
   i='If anyone keeps a free man alive in a year of famine, the man shall give a substitute for himself. If it is '
     'a slave, he shall pay ten shekels of silver.',
   n='kištuwanti MU.KAM-ti “in a year of hunger” (kišt- “hunger”); Hrozný read “in the new year”. ḫuišnuzi “he '
     'keeps alive”. PU-UḪ-ŠU is Akkadian pūḫšu “his substitute”: someone to serve in his place. Hrozný marked the '
     'first signs of this word and the ta before it as scribal slips.'),
 U(173, 11, 'ták-ku <DI-IN> LU[GA]L ku-iš-ki ḫu-u-ul-la-az-zi / '
            'É-<SÚ> ḫu-bu-[u]l-li ki-i-š[a ták-ku] <DI-IN> {LÚ}DUGUD / '
            'ku-iš-ki ḫu-u-ul-li-ia-az-zi SA[G.D]U-<SÚ> / '
            '<I-NA-AK-KI-SÚ> ták-ku ÌR-aš iš-ḫi-iš-ši a-[r]a-iz-zi / '
            '<A-NA> {DUG}UTÚL pa-iz-zi',
   col='II',
   l='If the-judgement of-the-king anyone opposes, his-house a-ruin becomes. If the-judgement of-a-dignitary anyone '
     'opposes, his-head they-cut-off. If a-slave against-his-master rises, into a-pot he-goes.',
   i='If anyone defies the king’s judgement, his house shall become a ruin. If anyone defies the judgement of a '
     'dignitary, they cut off his head. If a slave rises against his master, he goes into the pot.',
   n='DI-IN is Akkadian dīn “judgement”. ḫullai- “to oppose, fight”. ḫuppulli (Hrozný: “heap of the dead”) is '
     'a ruin heap. LÚ DUGUD “a heavy man”, a dignitary. SAG.DU-SÚ “his head”; I-NA-AK-KI-SÚ is Akkadian '
     'inakkisū “they cut off”. DUG UTÚL is a large pot; what “going into the pot” meant is not known, but it was '
     'surely death.'),
 U(174, 16, 'ták-ku LÚ.MEŠ za-aḫ-ḫa-an-da ta-ma-aš a-ki 1 SAG.DU pa-a-i',
   col='II',
   l='If men fight, and-one dies, 1 head he-gives.',
   i='If men are fighting and one of them dies, the other shall give one person.',
   n='zaḫḫanda “they strike each other, fight”. tamaš “one (of them), another”. SAG.DU “head”: one person, '
     'handed over in place of the dead man (compare §1–4).'),
]
