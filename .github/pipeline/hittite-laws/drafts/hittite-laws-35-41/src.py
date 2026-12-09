# §35–41 (Hrozný 1922 pp. 28–33, KBo VI 3 obv. II 25–47), modern notation
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from compile import U

TITLE = '𒁖𒆪 𒇽 𒄑𒆪'
TITLE_READ = 'ták-ku LÚ {GIŠ}TUKUL'
ABOUT = ('The Hittite Laws, §35–41: the last marriage laws, a woman’s abduction and a fight in court, then land held '
         'in return for service. A Hittite “man of the weapon” (LÚ GIŠTUKUL) or holder of an ilku held his field '
         'in exchange for duties to the king: military service, labour, dues. These laws say who takes over the land '
         'and its duties when the holder disappears. §39 is too broken on this tablet to read and is left out.')

UNITS = [
 U(35, 25, 'ták-ku MUNUS-an <EL-LUM> {LÚ}IGI.DUB na-aš-ma {LÚ}SIPA pé-[te]-n[u-z]i / '
           'ku-ú-ša-ta-aš-ši <Ú-UL> pé-da-a-iz-zi na-aš <I-[N]A> [M]U.3.[KAM]|MU_eš_KAM ša-ri-eš-zi',
   col='II',
   l='If a-woman free a-steward or a-shepherd runs-off-with, bride-price-to-her not he-brings, and-she for 3 '
     'years [a-slave] becomes.',
   i='If a steward or a shepherd runs off with a free woman and does not pay a bride-price for her, she becomes a '
     'slave for three years.',
   n='The end of the line is broken; Hrozný restored the sense “becomes a slave” from the duplicate, which has '
     'GÉME-ri (“to slavery”). Only the last signs of the verb, -ša-ri-eš-zi, survive here. {LÚ}IGI.DUB is read '
     'AGRIG (“steward”) today; {LÚ}SIPA is a shepherd (one word-sign written PA + LU).'),
 U(36, 27, 'ták-ku ÌR-iš <A-NA> DUMU.NITA <EL-LIM> ku-ú-ša-ta pé-d[a-a-iz]-zi / '
           'na-an {LÚ}an-ti-ia-an-ta-an e-ip-zi na-an-kán pa-ra-a <[Ú]-UL> ku-[i]š-ki tar-na-i',
   col='II',
   l='If a-slave for a-son free bride-price brings, and-him as-in-living-son-in-law he-takes, and-him out not '
     'anyone lets.',
   i='If a slave pays the bride-price for a free young man and takes him as a son-in-law who lives in his house, '
     'no one shall release him from it.',
   n='antiyant- is a son-in-law who moves into the bride’s family (literally “one who has gone in”), the reverse of '
     'the usual match; here a slave father buys a free husband for his daughter. Hrozný took antiyant- as simply '
     '“husband”.'),
 U(37, 29, 'ták-ku MUNUS-an ku-[iš-k]i pé-te-nu-uz-zi EGIR-an-da-m[a] a[š-m]a-aš-š[a] [š]ar-di-ia-aš pa-iz-zi / '
           'ták-ku 2 LÚ.MEŠ n[a]-a[š-m]a 3 LÚ.MEŠ ak-kán-zi šar-ni-ik-zi-i[l] NU.GÁ[L z]i-ig-wa UR.BAR.RA-aš ki-ša-at',
   col='II',
   l='If a-woman anyone runs-off-with, after-them-but a-band-of-helpers goes, if 2 men or 3 men die, compensation '
     'there-is-not: “you-(quote) a-wolf have-become.”',
   i='If anyone runs off with a woman and a band of supporters goes after them, and two or three men die, there is '
     'no compensation: “You have become a wolf.”',
   n='An elopement chased by the woman’s kin. šardiyaš is a band of helpers or allies (Hrozný took it as “bandit”). '
     'The closing words are a legal formula: whoever runs off with a woman puts himself outside the law, like a '
     'wolf, and deaths in the pursuit go unpunished. Hrozný printed IB.BAR.RA and called it a slip for UR.BAR.RA '
     '“wolf”; the correction is used here. -wa marks quoted speech.'),
 U(38, 31, 'ták-ku LÚ.U₁₉.L[U].MEŠ [ḫa-a]n-ne-eš-ni ap-pa-an-te-eš nu-uš-m[a]-a[š] š[ar]-d[i-i]a-aš ku-iš-ki pa-iz-zi / '
           'na-aš-ta [{GIŠ}RU-i ḫa-a]t-tal-wa-aš kar-tim-mi-ia-an-ta-ri nu šar-di-ia-an / '
           'wa-al-aḫ-z[i n]a-aš a-ki šar-ni-ik-zi-il NU.GÁL',
   col='II',
   l='If persons in-a-lawsuit are-caught-up, and-to-them a-helper anyone goes, and-then [at-the-bolt of-the-gate] '
     'they-become-furious, and the-helper he-strikes and-he dies, compensation there-is-not.',
   i='If people are caught up in a lawsuit and a supporter comes to them, and at the gate one of the parties loses '
     'his temper and strikes the supporter so that he dies, there is no compensation.',
   n='ḫanneššar “lawsuit”, appanteš “caught, held”. kartimmiyantari “they become angry”. The words for the place, '
     'restored by Hrozný from other texts, are uncertain: he thought of “the board of the threshold”, where '
     'judgements were proclaimed. Hrozný again took šardiya- as a bandit and the striker as the judge.'),
 U(40, 37, 'ták-ku LÚ {GIŠ}[TUKUL ḫa]r-ak-zi LÚ <IL-KI> ti-it-ti-an-za nu L[Ú] <I[L]-K[I]> te-iz-zi / '
           'ki-i {GIŠ}TUKUL-[l]i-me-it ki-i-ma ša-aḫ-ḫa-mi-it nu-za <ŠA> LÚ {GIŠ}TUKUL A.ŠÀ.Ḫ[I].A / '
           'an-da ši-i[a-at-t]a-ri-ia-zi {GIŠ}TUKUL-ia ḫar-zi ša-aḫ-ḫa-an-na iš-š[a-i]',
   col='II',
   l='If a-man of-the-weapon disappears, a-man of-ilku is-installed, and the-man of-ilku says: “This my-weapon, '
     'this-and my-šaḫḫan”, then-for-himself of-the-man of-the-weapon the-fields in he-seals, and-the-weapon he-holds, '
     'and-šaḫḫan he-does.',
   i='If a man who holds land by weapon-service disappears and a man owing ilku is installed in his place, and he '
     'says, “This is my weapon-duty and this is my šaḫḫan,” he takes over the fields of the man of the weapon under '
     'seal, holds the weapon-duty, and performs the šaḫḫan.',
   n='Land tenure in return for service. LÚ GIŠTUKUL “man of the weapon” (TUKUL “weapon”, GIŠ “wood” its '
     'determinative) owes military duty; ilku is the Akkadian term for a service-holding, written as an Akkadogram. '
     'šaḫḫan and (in later laws) luzzi are the dues and labour the holder owes; Hrozný compared Akkadian ilku. '
     'ḫarakzi “disappears, perishes”; šiyattariyazi “seals, takes formal possession”.'),
 U(40, 40, 'ták-ku {GIŠ}TUKUL-ma [mi-i]m-ma-i nu A.ŠÀ.ḪI.A <ŠA> LÚ {GIŠ}TUKUL ḫar-kán-ta-an š[a-me-en-zi] / '
           'na-an LÚ.MEŠ URU-r[i a]n-ni-eš-kán-zi ma-a-an LUGAL-uš NAM.R[A].ḪI.A pa-a-i / '
           'nu-uš-ši A.ŠÀ.ḪI.A d[a-a]n-zi na-aš {GIŠ}TUKUL ki-ša-ri',
   p=False, col='II',
   l='If the-weapon-but he-refuses, then the-fields of the-man of-the-weapon, vacant, [are-lost], and-it the-men of-the-town '
     'work. If the-king deportees gives, and-to-him fields they-give, and-he a-man-of-the-weapon becomes.',
   i='But if he refuses the weapon-duty, the vacant fields of the man of the weapon are lost to him, and the men of '
     'the town work them. If the king gives out deportees, they give the fields to one of them, and he becomes a '
     'man of the weapon.',
   n='NAM.RA.ḪI.A are deportees, people brought back from campaigns and settled on the land by the king; ḪI.A marks '
     'the plural. ḫarkantan “perished, vacant”. annieškanzi “they work it”. Hrozný took “the men of the town” as the '
     'ones who cultivate.'),
 U(41, 43, 'ták-ku LÚ <IL-KI> ḫar-ak-zi nu LÚ <IL-KI> ti-it-ti-an-za nu L[Ú] {GIŠ}TUKUL te-[i]z-zi / '
           'ki-i {GIŠ}TUKUL-li-me-it ki-i-ma ša-aḫ-ḫa-me-it nu-za <ŠA> LÚ <IL-KI> A.ŠÀ.ḪI.A / '
           'an-da ši-ia-at-ta-ri-i-e-iz-zi nu {GIŠ}TUKUL ḫar-zi ša-aḫ-ḫa-an / '
           'iš-ša-i ma-a-an ša-aḫ-ḫa-an mi-im-ma-i nu <ŠA> LÚ <IL-KI> A.ŠÀ.ḪI.A / '
           '<I-NA> É.GAL-<LIM> da-an-zi ša-aḫ-ḫa-an-na ḫar-ak-zi',
   col='II',
   l='If a-man of-ilku disappears, and a-man of-ilku is-installed, and the-man of-the-weapon says: “This my-weapon, '
     'this-and my-šaḫḫan”, then-for-himself of-the-man of-ilku the-fields in he-seals, and the-weapon he-holds, '
     'šaḫḫan he-does. If šaḫḫan he-refuses, then of-the-man of-ilku the-fields to the-palace they-take, and-the-šaḫḫan '
     'disappears.',
   i='If a man owing ilku disappears and another is installed, and he says, “This is my weapon-duty and this is my '
     'šaḫḫan,” he takes over the fields of the ilku-man under seal, holds the weapon-duty, and performs the šaḫḫan. '
     'If he refuses the šaḫḫan, they take the fields of the ilku-man for the palace, and the šaḫḫan lapses.',
   n='The mirror of §40. Hrozný noted the confusion in this copy: it names a man of ilku where a man of the weapon is '
     'expected; the text is given as he printed it. Land whose duties nobody will take on goes back to the palace.'),
]
