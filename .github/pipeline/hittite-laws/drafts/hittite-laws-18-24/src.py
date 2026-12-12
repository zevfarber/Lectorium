# §18–24 (Hrozný 1922 pp. 14–19, KBo VI 3 obv. I 43–65), modern notation
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from compile import U

TITLE = '𒁖𒆪 𒊩𒆳𒀸'
TITLE_READ = 'ták-ku GÉME-aš'
ABOUT = ('The Hittite Laws, §18–24: a slave-woman’s miscarriage, then kidnapping and runaway slaves. The laws look '
         'outward to the borders of the kingdom: Luwiya and Arzawa in the west, Hatti at the centre, and the river '
         'that marks how far a runaway got. Whoever brings back a runaway slave is rewarded by the distance; whoever '
         'shelters one pays the owner a year’s wages.')

UNITS = [
 U(18, 43, 'ták-ku GÉME-aš [š]ar-ḫu-wa-an-d[u-u]š-šu-uš ku-iš-ki pí-eš-š[i-i]a-zi / '
           'ták-ku ITU.10.KAM|ITU_u_KAM 5 GÍN KÙ.BABBAR pa-a-i',
   l='If of-a-slave-woman her-fruit anyone casts-out: if the-10th-month, 5 shekels silver he-gives.',
   i='If anyone causes a slave-woman to miscarry: if it is her tenth month, he shall give five shekels of silver.',
   n='The slave-woman’s case of §17, at half the price. Another copy (KBo VI 5) gives ten shekels without naming '
     'the month.'),
 U(19, 45, '[t]ák-ku LÚ.U₁₉.LU-an LÚ-an-na-ku MUNUS-na-ku {URU}Ḫa-at-tu-ša-az ku-i[š-ki] LÚ {URU}Lu-ú-i-ia-az / '
           'ta-a-i-iz-zi na-an <A-NA> KUR {URU}Ar-za-u-wa|Arzawa pí-e-ḫu-te-iz-z[i i]š-ḫa-aš-ši-ša-an / '
           'ga-ne-eš-zi nu É-ir-še-it-pát ar-nu-zi',
   l='If a-person, man-or woman-or, from-Hattusa anyone, a-man from-Luwiya, steals, and-him to the-land of-Arzawa '
     'he-leads-away, his-master-but recognizes-him, then his-house-itself he-brings.',
   i='If a man from Luwiya steals a person, man or woman, from Hattusa and takes him off to the land of Arzawa, '
     'and his owner then recognizes him, the thief shall hand over his own household.',
   n='Hrozný’s reading of the end is literal: “he brings his own house” (É-iršet=pat). Luwiya, the Luwian lands '
     'of the west and south, is here set beside Arzawa, its great western kingdom; Hrozný used this passage to '
     'locate Luwiya. pēḫutezzi “leads away”, ganešzi “recognizes”. {URU} before a place-name is the “town” '
     'determinative, not read aloud.'),
 U(19, 47, 'ták-ku {URU}Ḫa-at-[tu-ši-pát] LÚ {URU}Ḫa-at-ti / '
           'LÚ {URU}Lu-ú-i-ia-an ku-iš-ki da-a-i-iz-zi na-an <A-NA> [{KUR}]Lu-ú-i-ia pí-e]-ḫu-te-iz-zi / '
           'ka-ru-ú 12 SAG.DU pí-eš-kir ki-nu-na 6 SAG.DU pa-a-i pár-n[a-aš-še-e-a šu-wa-a-i-]e-iz-zi',
   p=False,
   l='If in-Hattusa-itself a-man of-Hatti a-man of-Luwiya anyone steals, and-him to Luwiya he-leads-away, '
     'formerly 12 heads they-gave, now 6 heads he-gives, and-to-his-house he-looks.',
   i='If, in Hattusa itself, a man of Hatti steals a man of Luwiya and takes him off to Luwiya, they used to give '
     'twelve persons; now he shall give six persons, and he shall be answerable with his house.',
   n='The second half of §19: the same crime the other way round, a Hittite kidnapping a Luwian. Another '
     '“formerly … now” reform, halving the penalty. Hrozný’s line 48 ends with the land-name restored as '
     '[KUR] Luwiya.'),
 U(20, 50, 'ták-ku ÌR {URU}Ḫa-at-ti <IŠ-TU> KUR {URU}Lu-ú-i-ia-az LÚ {URU}Ḫa-at-ti [ku-iš-ki] da-a-i-iz-zi / '
           'na-an <A-NA> KUR {URU}Ḫa-at-ti ú-wa-te-iz-zi iš-ḫa-aš-ši-ša-an [ga-ne-e]š-zi / '
           'nu-uš-ši 12 GÍN KÙ.BABBAR pa-a-i pár-na-aš-še-e-a šu-wa-a-[i-i]z-zi',
   l='If a-slave of-Hatti from the-land of-Luwiya a-man of-Hatti [anyone] steals, and-him to the-land of-Hatti '
     'he-brings, his-master-but recognizes-him, and-to-him 12 shekels silver he-gives, and-to-his-house he-looks.',
   i='If a man of Hatti steals a Hittite’s slave from the land of Luwiya and brings him to the land of Hatti, and '
     'the slave’s owner recognizes him, he shall give him twelve shekels of silver, and he shall be answerable with '
     'his house.',
   n='IŠ-TU “from” is an Akkadogram (Akkadian ištu), here doubled by the Hittite ablative ending -az on Luwiya. '
     'uwatezzi “he brings (here)”, the opposite of pēḫutezzi “he leads away”.'),
 U(21, 53, '[ták]-ku ÌR LÚ {URU}Lu-ú-i-um-na-aš <IŠ-TU> KUR {URU}Lu-ú-i-ia-az ku-iš-k[i da-a-i-i]z-zi / '
           'na-an <A-NA> KUR {URU}Ḫa-at-ti ú-wa-te-iz-zi iš-ḫa-aš-ši-ša-an [ga-ne-e]š-zi / '
           'nu-za ÌR-<ZU>-pát da-a-i šar-ni-ik-zi-il [NU.GÁL]',
   l='If the-slave of-a-man Luwian from the-land of-Luwiya anyone steals, and-him to the-land of-Hatti he-brings, '
     'his-master-but recognizes-him, then-for-himself his-slave-only he-takes; compensation there-is-not.',
   i='If anyone steals the slave of a Luwian from the land of Luwiya and brings him to the land of Hatti, and his '
     'owner recognizes him, he shall take back only his slave: there is no compensation.',
   n='A foreign owner gets his slave back, but no fine. šarnikzil “compensation, damages”; NU.GÁL “there is not” '
     'is a Sumerogram phrase (NU “not”, GÁL “there is”), read in Hittite as natta ēšzi. Luwiumnaš “Luwian” is '
     'the adjective of Luwiya; Hrozný gathered other such -umna- words in his note.'),
 U(22, 56, 'ták-ku ÌR-aš ḫu-u-wa-i na-an EGIR-pa ku-iš-ki ú-wa-te-iz-zi tá[k-ku ma-an-ni-in-ku-wa-an] / '
           'e-ip-zi nu-[u]š-ši {KUŠ}E.SIR-uš pa-a-i ták-ku ki-e-iz ÍD-[a]z 2 [GÍN KÙ.BABBAR pa-a-i]',
   l='If a-slave runs-away, and-him back anyone brings: if nearby he-seizes, and-to-him shoes he-gives; if on-this-side '
     'of-the-river, 2 [shekels silver he-gives];',
   i='If a slave runs away and someone brings him back: if he caught him nearby, he shall give him a pair of shoes; '
     'if on this side of the river, he shall give two shekels of silver;',
   n='The reward for catching a runaway grows with the distance: shoes for a near catch, silver beyond. {KUŠ}E.SIR '
     '“shoes”: KUŠ “leather” is a determinative. ÍD “river” is one word-sign written with two signs (A “water” '
     '+ ENGUR); Hrozný read it as Akkadian NÂRU. The river is probably the Halys (Kızılırmak), which bends round '
     'the Hittite heartland.'),
 U(22, 58, 'ták-ku e-di ÍD-az nu-uš-ši 3 GÍN KÙ.BABBAR [pa-a-i]',
   p=False,
   l='if beyond the-river, and-to-him 3 shekels silver [he-gives].',
   i='if beyond the river, he shall give him three shekels of silver.'),
 U(23, 59, 'ták-ku ÌR-iš ḫu-u-wa-i na-[aš <A-NA>] KUR {URU}Lu-ú-i-[ia] pa-iz-zi ku-i-ša-an EGIR-pa / '
           'ú-wa-te-iz-[z]i nu-uš-še 6 GÍ[N KÙ.BAB]BAR pa-a-i',
   l='If a-slave runs-away and-[he to] the-land of-Luwiya goes, whoever-him back brings, and-to-him 6 shekels '
     'silver he-gives.',
   i='If a slave runs away and goes to the land of Luwiya, whoever brings him back shall be given six shekels of '
     'silver.'),
 U(23, 60, 'ták-[ku] ÌR-iš ḫu-u-wa-i / '
           'na-aš ku-ru-ri-i KUR-e pa-iz-z[i k]u-i-š[a]-an EGI[R-pa-ma] ú-wa-te-iz-zi / '
           'na-an-za-an a-pa-a-aš-pát [da]-a-[i]',
   p=False,
   l='If a-slave runs-away and-he to-an-enemy land goes, whoever-him [back-but] brings, then-him-for-himself '
     'that-one-himself takes.',
   i='If a slave runs away and goes to an enemy land, whoever brings him back may keep him for himself.',
   n='A slave who reached an enemy country was as good as lost; so the finder keeps him. kururi “hostile, enemy” '
     '(kurur- “hostility”).'),
 U(24, 63, 'ták-ku ÌR-iš na-aš-ma GÉME-aš [ḫu-u-wa-i i]š-ḫa-aš-ši-š[a-an] ku-e-el ḫa-aš-ši-i] / '
           'ú-e-mi-ia-zi LÚ-na-aš [ku-u]š-š[a-a]n <ŠA> MU.1.[KAM|MU_diš_KAM KÙ.BABBAR pa-a-i] / '
           'M[UNUS-š]a-ma ku-uš-ša-an <Š[A> MU.1.KAM]|MU_diš_KAM 40 GÍN [KÙ.BABBAR pa-a-i]',
   l='If a-slave or a-slave-woman [runs-away], his-master [at-whose hearth] finds-him, of-a-man the-wage of 1 '
     'year … [silver he-gives]; of-a-woman-but the-wage [of 1 year], 40 shekels [silver he-gives].',
   i='If a male or female slave runs away, the one at whose hearth the owner finds him shall pay a man’s wages for '
     'one year in silver, or for a woman, a year’s wages of forty shekels of silver.',
   n='Sheltering a runaway costs a year’s wages for the slave’s lost work. The man’s figure is lost in the break '
     '(Hrozný left it blank); the woman’s is forty shekels. ŠA MU.1.KAM “of one year”: ŠA “of” is Akkadian, '
     'MU “year” Sumerian, and KAM marks the number. ḫašši “at the hearth”, i.e. in the household.'),
]
