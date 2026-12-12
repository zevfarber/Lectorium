# §66–77 (Hrozný 1922 pp. 56–64, KBo VI 3 rev. III 51–80, IV 1–2), modern notation
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from compile import U

TITLE = '𒁖𒆪 𒄞𒀀𒀊𒁀𒅆𒆷𒆷'
TITLE_READ = 'ták-ku GU₄.APIN.LAL'
ABOUT = ('The Hittite Laws, §66–77: strays, theft and harm to working animals. A stray that wanders into another '
         'man’s pen is simply taken back; a found ox must be handed in at the king’s gate or shown to the elders; '
         'a hired or borrowed animal that dies must be accounted for; striking a pregnant cow or mare, or blinding an '
         'ox, is paid for in silver. §65 is left out here: Hrozný could not read one of its signs. §78 (a hired ox put '
         'into a harness) is also left out: its last line is broken in this tablet and the two copies disagree.')

PARN = 'pár-na-aš-še-e-a šu-wa-a-iz-zi'
EQ = 'ANŠE.KUR.RA ANŠE.GÌR.NUN.NA'
UNITS = [
 U(66, 51, 'ták-ku GU₄.APIN.LAL ták-ku ANŠE.KUR.RA tu-u-ri-ia-u-wa-aš ták-ku GU₄.ÁB ták-ku ANŠE.KUR.RA.MUNUS.AL.LAL / '
           'ḫ[a]-a-l[i-i]a-aš ḫar-ap-ta ták-ku MÁŠ.GA[L] e-na-an-za ták-ku UDU.SÍG.MUNUS ták-ku UDU.NITA / '
           'a-ša-ú-n[i] ḫar-ap-ta iš-ḫa-aš-ši-š[a-an ú]-e-mi-ia-az-zi / '
           'na-an-za ša-ku-wa-aš-ša-ra-an-pát d[a]-a-i {L[Ú}NÍ.Z]U-[a]n [<Ú-U]L> e-ip-zi',
   col='III',
   l='If a-plough-ox, if a-horse of-harnessing, if a-cow, if a-mare into-a-corral goes-over; if a-goat tame, if '
     'a-ewe, if a-ram into-a-fold goes-over, its-owner finds-it, and-it whole-just he-takes; as-a-thief him not '
     'he-seizes.',
   i='If a plough-ox, a draught horse, a cow or a mare strays into another man’s corral, or a tame goat, a ewe or a '
     'ram strays into another man’s fold, and its owner finds it, he takes it back whole; he does not seize the '
     'other man as a thief.',
   n='ḫaliyaš “into the corral” and ašauni “into the fold” are the pens where animals were kept at night; ḫarapta '
     '“goes over, strays (into)”. šakuwaššaran “whole, intact”. The point is that keeping a stray is not theft '
     'unless it is hidden (compare §71).'),
 U(67, 55, 'ták-ku GU₄.ÁB ku-iš-ki ta-a-i-iz-z[i] ka-ru-ú 12 [GU₄.Ḫ]I.A pí-eš-kir ki-n[u-n]a 6 GU[₄.Ḫ]I.A pa-a-i / '
           '2 GU₄ MU.2|MU_min 2 GU₄ MU.1|MU_diš 2 GU₄ š[a]-a-ú-i-ti-iš-za pa-a-i ' + PARN,
   col='III',
   l='If a-cow anyone steals, formerly 12 cattle they-gave; now 6 cattle he-gives: 2 oxen two-years-old, 2 oxen '
     'one-year-old, 2 oxen weanlings he-gives, and-to-his-house he-looks.',
   i='If anyone steals a cow, they used to give twelve cattle. Now he shall give six cattle: two two-year-olds, two '
     'yearlings and two weanlings; and he shall be answerable with his house.',
   n='GU₄.ÁB “cow”: GU₄ “ox, cattle” + ÁB “cow”.'),
 U(68, 57, 'ták-ku ANŠE.KUR.RA.MUNUS.AL.LAL ku-iš-ki ta-a-i-iz-zi <A-WA-[ZU]> <QA-TAM-MA>-pát',
   col='III',
   l='If a-mare anyone steals, its-matter likewise-just.',
   i='If anyone steals a mare, the case is the same.',
   n='A-WA-ZU is Akkadian awassu “its matter”, the same phrase written in Hittite in §64 (uddaršet). '
     'ANŠE.KUR.RA.MUNUS.AL.LAL is Hrozný’s reading for “mare” (horse + MUNUS “female”).'),
 U(69, 58, 'ták-ku UDU.SÍG.MUNUS na-aš-ma UDU.NITA ku-iš-ki ta-a-i-iz-zi ka-ru-ú 12 UDU.ḪI.A pí-eš-kir / '
           'ki-nu-na 6 UDU.ḪI.A pa-a-i 2 UDU.SÍG.MUNUS 2 UDU.NITA 2 UDU.AŠ.MUNUS.GÀR pa-a-i pár-na-aš-ši-ia šu-wa-a-iz-zi',
   col='III',
   l='If a-ewe or a-wether anyone steals, formerly 12 sheep they-gave; now 6 sheep he-gives: 2 ewes, 2 wethers, '
     '2 lambs he-gives, and-to-his-house he-looks.',
   i='If anyone steals a ewe or a wether, they used to give twelve sheep. Now he shall give six sheep: two ewes, '
     'two wethers and two lambs; and he shall be answerable with his house.'),
 U(70, 60, 'ták-ku GU₄ ták-ku ANŠE.KUR.RA ták-ku ANŠE.GÌR.NUN.NA-an ták-ku ANŠE-in ku-iš-ki ta-a-i-iz-zi / '
           'iš-ḫa-aš-ši-ša-an ga-ni-eš-zi na-an-za ša-ku-wa-aš-ša-ra-an-pát da-a-i an-da-ia-aš-ši-ša 2-ki pa-a-i / '
           + PARN,
   col='III',
   l='If an-ox, if a-horse, if a-mule, if a-donkey anyone steals, its-owner recognizes-it, and-it whole-just '
     'he-takes; and-in-addition to-him twice he-gives, and-to-his-house he-looks.',
   i='If anyone steals an ox, a horse, a mule or a donkey, and its owner recognizes it, he takes it back whole; '
     'and in addition the thief gives him twice its value; and he shall be answerable with his house.',
   n='ANŠE.GÌR.NUN.NA “mule”, ANŠE “donkey”. 2-ki “twice”: the Hittite ending -ki makes a number into “so many '
     'times”. Hrozný noted that a duplicate tablet reads 2-ki as well.'),
 U(71, 63, 'ták-ku GU₄-un ANŠE.KUR.RA ANŠE.GÌR.NUN.NA-an ku-iš-ki ú-e-mi-ia-zi na-an LUGAL-an a-aš-ka / '
           'u-un-na-i ták-ku gi-im-ri-ma ú-e-mi-ia-zi na-an {LÚ.MEŠ}ŠU.GI ḫi-in-kán-zi / '
           'na-an-za tu-u-ri-iš-ki-iz-zi ma-a-na-an iš-ḫa-aš-ši-ša ú-e-mi-ia-zi / '
           'na-an-za ša-ku-wa-aš-ša-ra-an da-a-i {LÚ}NÍ.ZU-an na-at-ta e-ip-zi / '
           'ták-ku-wa-an {LÚ.MEŠ}ŠU.GI-aš <Ú-UL> ḫi-in-ga-zi na-aš {LÚ}NÍ.ZU ki-ša-ri',
   col='III',
   l='If an-ox, a-horse, a-mule anyone finds, it king’s to-gate he-drives; if in-the-country however he-finds, it '
     'to-the-elders they-present, and-it he-harnesses-regularly; when-it its-owner finds, and-it whole he-takes; '
     'as-a-thief him not he-seizes. If-it to-the-elders not he-presents, he a-thief becomes.',
   i='If anyone finds an ox, a horse or a mule, he shall drive it to the king’s gate. If he finds it out in the '
     'country, it is shown to the elders, and he may use it in harness. When its owner finds it, he takes it back '
     'whole, but he does not seize the finder as a thief. If the finder does not show it to the elders, he becomes '
     'a thief.',
   n='LUGAL-an aška “to the king’s gate”: the palace gate where lost property was handed in. gimri “in the open '
     'country”. LÚ.MEŠ ŠU.GI are the “elders” (literally “men of grey hair”) of a village; Hrozný took them for '
     '“witnesses”, which gives the same sense. ḫinkanzi “they present”. Hrozný read the first sign of gimri as '
     'ud/t-ni-ia-ma; the modern reading is followed here.'),
 U(72, 68, 'ták-ku GU₄-aš A.ŠÀ.ḪI.A-ni ku-el-ka a-ki <BE-EL> A.ŠÀ 2 GU₄ pa-a-i ' + PARN,
   col='III',
   l='If an-ox in-the-field of-someone dies, the-owner of-the-field 2 oxen gives, and-to-his-house he-looks.',
   i='If an ox dies in someone’s field, the owner of the field shall give two oxen; and he shall be answerable '
     'with his house.',
   n='kuelka “of someone, anyone’s”. The field owner is held responsible, perhaps because the death suggests he '
     'killed or neglected an animal straying on his land.'),
 U(73, 69, 'ták-ku GU₄ ḫu-iš-wa-an-da-an ku-iš-ki a-ar-ki ma-aḫ-ḫa-an / '
           'da-ia-zi-la-aš a-pa-a-aš-ša <QA-TAM-MA>',
   col='III',
   l='If an-ox living anyone cuts-up(?), as theft, that-one-too likewise.',
   i='If anyone butchers a living ox, it is treated the same as theft.',
   n='ḫuišwandan “living” stands against “dies” in the law before. The verb, read a-ar-ki by Hrozný, is uncertain; '
     'the sense seems to be taking a live ox and cutting it up for meat. taiazilaš “theft” (from tai- “to steal”).'),
 U(74, 70, 'ták-ku SI GU₄ na-aš-ma GÌR GU₄ ku-iš-ki du-wa-ar-ni-zi a-pu-u-un-za a-pa-a-aš da-a-i / '
           '<Ù> GU₄ SIG₅ <BE-EL> GU₄ pa-a-i ták-ku <BE-EL> GU₄ te-ez-zi am-me-el-pát-wa-za GU₄-un da-aḫ-ḫi / '
           'GU₄-<ŠU> da-a-i <Ù> 2 GÍN KÙ.BABBAR pa-a-i',
   col='III',
   l='If the-horn of-an-ox or the-leg of-an-ox anyone breaks, that-one he takes, and an-ox good to-the-owner '
     'of-the-ox he-gives. If the-owner of-the-ox says: “My-own ox I-take,” his-ox he-takes, and 2 shekels '
     'of-silver he-gives.',
   i='If anyone breaks an ox’s horn or leg, he takes that ox for himself and gives a sound ox to its owner. If the '
     'owner says, “I will take my own ox,” he takes his ox, and the other pays two shekels of silver.',
   n='SI “horn”, GÌR “foot, leg”. duwarnizi “he breaks”. SIG₅ “good, sound”. Ù is Akkadian “and”; GU₄-ŠU '
     '“his ox” uses the Akkadian suffix -šu. ammel “my own” with -pát stresses the owner’s choice.'),
 U(75, 73, 'ták-ku GU₄-un ' + EQ + ' ANŠE-in ku-iš-ki tu-u-ri-iz-zi na-aš a-ki / '
           'na-aš-ma-an UR.BAR.RA-aš ka-ra-ap-pí na-aš-ma-aš ḫar-ak-zi na-an ša-ku-wa-aš-ša-ra-an pa-a-i / '
           'ták-ku te-ez-zi-ma DINGIR-<LIM>-wa-ra-aš BA.ÚŠ nu li-in-ga-zi',
   col='III',
   l='If an-ox, a-horse, a-mule, a-donkey anyone harnesses and-it dies, or-it a-wolf devours, or-it goes-missing, '
     'it whole he-gives. If he-says however: “By-a-god it died,” then he-swears.',
   i='If anyone harnesses an ox, a horse, a mule or a donkey and it dies, or a wolf devours it, or it goes '
     'missing, he shall replace it whole. But if he says, “It died by the hand of a god,” he shall swear to it.',
   n='UR.BAR.RA “wolf” (Hrozný read IB.BAR.RA and thought of a leopard too). ḫarkzi “perishes, goes missing”. '
     'DINGIR-LIM “god”, and BA.ÚŠ “he died”, both written as word-signs; -wa marks quoted speech. An oath clears a '
     'borrower when the death was an act of god; a duplicate writes this more fully, “by the hand of a god”.'),
 U(76, 76, 'ták-ku GU₄ ' + EQ + ' ANŠE ku-iš-ki ap-pa-at-ri-iz-zi / '
           'na-aš pí-e-di-iš-ši a-ki a-pu-u-un ar-nu-uz-zi ku-uš-ša-aš-še-it-ta pa-[a-i]',
   col='III',
   l='If an-ox, a-horse, a-mule, a-donkey anyone impresses, and-it in-his-place dies, that-one he-brings, and-its-hire '
     'he-gives.',
   i='If anyone commandeers an ox, a horse, a mule or a donkey, and it dies in his keeping, he shall bring it back '
     'and pay its hire.',
   n='appatriezzi “he impounds, commandeers”: takes an animal for service without the owner’s leave. pēdišši “in '
     'his place, in his keeping”. kuššan “hire, wage” with -šet “its”.'),
 U(77, 78, 'ták-ku GU₄.ÁB ar-ma-u-wa-an-da-an ku-iš-ki wa-al-aḫ-zi nu šar-ḫu-wa-an-da / '
           'pí-eš-ši-ia-zi 2 GÍN KÙ.BABBAR pa-a-i ták-ku ANŠE.KUR.RA ar-ma-u-wa-an-da-an ku-[iš-ki] / '
           'wa-al-aḫ-zi nu šar-ḫu-wa-an-da pí-eš-ši-ia-zi 2 GÍN KÙ.BABBAR p[a-a-i] / '
           '[ták-ku GU₄-aš na-aš-ma ANŠE.KUR.RA-aš IGI-ŠU ku-iš-ki d]a-šu-wa-aḫ-zi 6 GÍN KÙ.BABBAR [pa-a-i] / '
           '[pár-na-aš-še]-e-a šu-wa-a-iz-zi',
   col='III',
   l='If a-cow pregnant anyone strikes and the-unborn he-throws-out, 2 shekels of-silver he-gives. If a-mare '
     'pregnant anyone strikes and the-unborn he-throws-out, 2 shekels of-silver he-gives. If of-an-ox or '
     'of-a-horse its-eye anyone blinds, 6 shekels of-silver he-gives, and-to-his-house he-looks.',
   i='If anyone strikes a pregnant cow and makes it miscarry, he shall pay two shekels of silver. If anyone strikes '
     'a pregnant mare and makes it miscarry, he shall pay two shekels of silver. If anyone blinds an ox or a horse, '
     'he shall pay six shekels of silver; and he shall be answerable with his house.',
   n='armawandan “pregnant”, walḫzi “he strikes”, šarḫuwanda “the unborn, the fruit of the womb”, pešsiyazi “he '
     'throws out”. The last clause runs into column IV; its opening words are lost here and are restored (faded) '
     'from the duplicate KBo VI 2, as Hrozný did. IGI-ŠU “his eye”: IGI “eye” with the Akkadian suffix -šu. '
     'Hrozný counted the blinding clause as a separate law (§77 B).'),
]
