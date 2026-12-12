# §10–17 (Hrozný 1922 pp. 8–13, KBo VI 3 obv. I 25–42), modern notation
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from compile import U

TITLE = '𒁖𒆪 𒇽𒌋𒅇𒇻𒀭'
TITLE_READ = 'ták-ku LÚ.U₁₉.LU-an'
ABOUT = ('The Hittite Laws, §10–17: injuries to the body. Each law sets a price for a wound: a blow to the head, '
         'a broken hand or foot, a bitten-off nose, a torn ear, a miscarriage caused by a blow. As in §1–9, '
         'the law for a free person comes first and the same case for a slave follows at a lower price. §10 is '
         'the most detailed: the one who hurt someone must look after him, send a worker to his house until '
         'he is well, and pay the physician.')

UNITS = [
 U(10, 25, '[t]ák-ku LÚ.U₁₉.LU-an ku-iš-ki ḫu-u-ni-ik-zi ta-an iš-tar-ni-ik-zi [nu a-pu-u-u]n / '
           'ša-ak-ta-a-iz-zi pí-e-di-iš-ši-ma an-tu-uḫ-ša-an pa-a-i nu [É-ri-iš-ši] / '
           'an-ni-eš-ki-iz-zi|anniškizzi ku-it-ma-na-aš SIG₅-at-ta-ri ma-a-na-aš SIG₅-at-t[a-ri-ma] / '
           'nu-uš-ši 6 GÍN KÙ.BABBAR pa-a-i {LÚ}A.ZU-ia ku-uš-ša-an a-pa-a-aš-pát [pa-a-]i',
   l='If a-person anyone injures and-him he-makes-sick, [and that-one] he-tends; in-his-place-but a-person he-gives, '
     'and [in-his-house] he-works until-he gets-well; when-he gets-well-but, and-to-him 6 shekels silver he-gives, '
     'and-the-physician’s fee that-one-himself [gives].',
   i='If anyone injures a person and makes him ill, he shall take care of him. He shall give a person in his place, '
     'who will work in his house until he recovers. When he recovers, he shall give him six shekels of silver, and '
     'he himself shall also pay the physician’s fee.',
   n='The fullest of the injury laws: the one who did the harm pays for the victim’s care, a stand-in worker, a '
     'fine, and the doctor. ḫunikzi is “he wounds” (often a head-wound); ištarnikzi “he makes ill”. šaktāizzi is '
     '“he gives sick-care”, a word known almost only from this law. SIG₅-attari “he gets well” is written with the '
     'Sumerogram SIG₅ “good” and a Hittite verb ending. {LÚ}A.ZU is the physician: the same Sumerogram as the '
     'Akkadian asûm of Hammurabi’s laws (§215 ff.). Hrozný’s copy has ša(!) for the first sign of šaktāizzi; the '
     'parallel copy KBo VI 5 has a slightly different wording.'),
 U(11, 29, 'ták-ku LÚ.U₁₉.LU-an <EL-LUM> <QA-AS-SÚ> na-aš-ma GÌR-<ŠU> ku-iš-ki tu-wa-a[r]-ni-iz-zi / '
           'nu-uš-še 20 GÍN KÙ.BABBAR pa-a-i pár-na-aš-še-e-a šu-wa-a-i-iz-zi',
   l='If a-person free his-hand or his-foot anyone breaks, and-to-him 20 shekels silver he-gives, and-to-his-house he-looks.',
   i='If anyone breaks the hand or foot of a free person, he shall give him twenty shekels of silver, and he shall '
     'be answerable with his house.',
   n='QA-AS-SÚ “his hand” is an Akkadogram, Akkadian qāssu, read in Hittite as keššaršet; GÌR-ŠU “his foot” mixes '
     'a Sumerogram (GÌR “foot”) with an Akkadian “his” (-ŠU). Hrozný (1922) read the first group as KA.AZ.ZU; it is '
     'read QA-AS-SÚ today, and the reading is used here. tuwarnizzi “he breaks”.'),
 U(12, 31, 'ták-ku ÌR-na-an na-aš-ma GÉME-an <QA-AS-SÚ> na-aš-ma GÌR-<ŠU> ku-iš-ki tu-wa-ar-na-zi / '
           '10 GÍN KÙ.BABBAR pa-a-i pár-na-aš-še-e-a šu-wa-a-i-iz-zi',
   l='If a-slave or a-slave-woman his-hand or his-foot anyone breaks, 10 shekels silver he-gives, and-to-his-house he-looks.',
   i='If anyone breaks the hand or foot of a male or female slave, he shall give ten shekels of silver, and he shall '
     'be answerable with his house.',
   n='ÌR-nan: here the slave-word has a fuller ending (-nan) than the usual ÌR-an. Hrozný printed the verb '
     'tu-va-ar-na-zi; it is the same verb as in §11.'),
 U(13, 33, 'ták-ku LÚ.U₁₉.LU-an <EL-LAM> KIR₄-še-it ku-iš-ki wa-a-ki 1 MA.NA KÙ.BABBAR pa-a-i / '
           'pár-na-aš-še-e-a šu-wa-a-i-e-iz-zi|šuwāiezzi',
   l='If a-person free his-nose anyone bites-off, 1 mina silver he-gives, and-to-his-house he-looks.',
   i='If anyone bites off the nose of a free person, he shall give one mina of silver, and he shall be answerable '
     'with his house.',
   n='KIR₄-šet “his nose”: the Sumerogram KIR₄ (the sign for “mouth” with a peg inside) with the Hittite “his”, '
     '-šet. wāki “he bites”. A mina (MA.NA) is forty shekels in Hatti, so the nose is priced twice as high as a '
     'hand. Hrozný drew the sign as KA+KAK.'),
 U(14, 35, 'ták-ku ÌR-an na-aš-ma GÉME-an KIR₄-še-it ku-iš-ki wa-a-ki 3 GÍN KÙ.BABBAR / '
           'pa-a-i pár-na-aš-še-e-a šu-wa-a-i-iz-zi',
   l='If a-slave or a-slave-woman his-nose anyone bites-off, 3 shekels silver he-gives, and-to-his-house he-looks.',
   i='If anyone bites off the nose of a male or female slave, he shall give three shekels of silver, and he shall '
     'be answerable with his house.',
   n='Hrozný read 3 here; other copies give a higher figure for the slave’s nose.'),
 U(15, 37, 'ták-ku LÚ.U₁₉.LU-aš <EL-LAM> iš-ta-ma-na-aš-ša-an ku-iš-ki iš-kal-la-a-ri / '
           '12 GÍN KÙ.BABBAR pa-a-i pár-na-aš-še-e-a šu-wa-a-i-iz-zi',
   l='If of-a-person free his-ear anyone tears, 12 shekels silver he-gives, and-to-his-house he-looks.',
   i='If anyone tears the ear of a free person, he shall give twelve shekels of silver, and he shall be answerable '
     'with his house.',
   n='ištamanaššan “his ear” (ištaman- “ear”, from ištamaš- “to hear”, + -šan “his”, with the n of the stem '
     'assimilated: n+š → šš). Hrozný worked this out in his note: the first scholar to analyse the word. iškallāri '
     '“he tears, slits”.'),
 U(16, 39, 'ták-ku ÌR-an na-aš-ma GÉME-an GEŠTU-aš-ša-an|GEŠTU-aššan|ištamanaššan ku-iš-ki iš-kal-la-ri 3 [GÍN] KÙ.BABBAR pa-a-i',
   l='If a-slave or a-slave-woman his-ear anyone tears, 3 [shekels] silver he-gives.',
   i='If anyone tears the ear of a male or female slave, he shall give three shekels of silver.',
   n='Here the ear is written with a Sumerogram, GEŠTU (the sign Hrozný read PI), followed by the Hittite ending '
     '-aššan: the scribe wrote the word-sign and spelled out only the end of ištamanaššan. Hrozný noted that 6, '
     'the reading of another copy, may be the better figure.'),
 U(17, 40, '[ták-k]u MUNUS-aš <EL-LI> [š]ar-ḫu-wa-an-du-uš-šu-uš ku-iš-ki [p]í-[e]š-š[i-i]a-zi / '
           '[ták-k]u ITU.10.KAM|ITU_u_KAM 10 GÍN KÙ.BABBAR pa-a-i ták-ku-uš ITU.5.KAM|ITU_ía_KAM 5 GÍN KÙ.[BABBAR] pa-a-i / '
           '[p]ár-na-aš-š[e]-e-a šu-wa-a-i-i[z]-zi',
   l='If of-a-woman free her-fruit anyone casts-out: if the-10th-month, 10 shekels silver he-gives; if the-5th-month, '
     '5 shekels silver he-gives; and-to-his-house he-looks.',
   i='If anyone causes a free woman to miscarry: if it is her tenth month, he shall give ten shekels of silver; if '
     'it is her fifth month, he shall give five shekels of silver. And he shall be answerable with his house.',
   n='šarḫuwandušsuš “her unborn child”, literally “her fruit (of the belly)”; piššiyazi “he throws out”. The '
     'penalty grows with the pregnancy, a shekel a month. The Hittites counted ten (lunar) months of pregnancy. '
     'EL-LI is the Akkadian feminine “free”, which the Hittite scribe writes with the feminine form, as Hrozný '
     'noticed. In ták-ku-uš Hrozný thought the -uš might be an erasure; he also notes that the month in the second '
     'case may be the sixth. Compare Hammurabi §209–214, where the fine for a miscarriage depends on the woman’s '
     'rank.'),
]
