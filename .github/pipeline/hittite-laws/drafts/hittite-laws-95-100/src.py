# §95–100 (Hrozný 1922 pp. 74–76, KBo VI 3 rev. IV 42–62), modern notation
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from compile import U

TITLE = '𒁖𒆪 𒀴𒅖 𒂍𒅕'
TITLE_READ = 'ták-ku ÌR-iš É-ir'
ABOUT = ('The Hittite Laws, §95–100: the last laws of the first tablet. A slave who burgles a house, a free man or a '
         'slave who breaks into a grain pit, a free man or a slave who sets a house on fire, and anyone who burns a '
         'barn. Free men pay in silver; a slave is mutilated and handed back, unless his master pays for him. The '
         'end of this tablet is worn, and many words are restored, faded, from the duplicate tablet KBo VI 2, as '
         'Hrozný did.')

PARN = 'pár-na-aš-še-e-a šu-wa-a-iz-zi'
UNITS = [
 U(95, 42, '[t]ák-ku ÌR-iš É-ir ta-a-i-iz-zi ša-ku-wa-aš-šar-pát [pa-a-i ta-ia-zi-la-aš] / '
           '6 GÍN KÙ.BABBAR pa-a-i ÌR-ša KIR₄-<ŠU> iš-ta-a-ma-nu-[uš-šu-uš ku-uk-kur-iš-ki-iz-zi] / '
           '[n]a-an a-ap-pa iš-ḫi-iš-ši pí-an-zi ták-ku me-ik-ki [ta-a-i-e-iz-zi] / '
           '[me]-ik-ki-še iš-ḫi-ia-an-zi ták-ku te-pu ta-a-i-iz-z[i te-pu-uš-ši iš-ḫi-ia-an-zi] / '
           '[ták-k]u <BE-EL>-<ŠU> te-ez-zi še-ir-wa-aš-ši šar-ni-ik-m[i nu šar-ni-ik-zi] / '
           '[ták-ku] mi-im-ma-i-ma nu ÌR-an-pát [šu-ú-iz-zi]',
   col='IV',
   l='If a-slave a-house steals, whole-just he-gives; for-theft 6 shekels of-silver he-gives; and-of-the-slave '
     'his-nose, his-ears they-cut-off, and-him back to-his-owner they-give. If much he-steals, much on-him '
     'they-impose; if little he-steals, little on-him they-impose. If his-master says: “For-him I-compensate,” '
     'then he-compensates; if he-refuses however, then the-slave-just he-loses.',
   i='If a slave burgles a house, he shall give back in full what he took, and pay six shekels of silver for the '
     'theft. They cut off the slave’s nose and ears and give him back to his owner. If he steals much, they impose '
     'much on him; if he steals little, they impose little. If his master says, “I will pay for him,” he pays. But '
     'if he refuses, he loses the slave.',
   n='KIR₄-ŠU “his nose” (KIR₄ is the “mouth” sign with a nail inside); ištamanuššuš “his ears”. '
     'kukkuriškizzi “they cut off”. šer-wa-šši šarnikmi “for him I compensate”, quoted speech with -wa. '
     'mimmai “refuses”. Hrozný notes that the scribe first wrote “and he shall be answerable with his house” after '
     'ÌR-an-pát and then erased it.'),
 U(96, 48, '[tá]k-ku LÚ-aš ḫal-ki-ia-aš ARAḪ-an ta-a-i-iz-zi ARAḪ-š[a ḫal-ki-in ú-e-mi-iz-zi] / '
           '[ARAḪ-a]n ḫal-ki-it šu-un-na-i <Ù> 12 GÍN KÙ.BABBAR pa-a-i pá[r-na-aš-še-e-a šu-wa-a-iz-zi]',
   col='IV',
   l='If a-man of-grain a-pit steals-(from), and-of-the-pit the-grain he-finds, the-pit with-grain he-fills, and '
     '12 shekels of-silver he-gives, and-to-his-house he-looks.',
   i='If a man breaks into a grain pit and takes the grain he finds in it, he shall fill the pit with grain and '
     'pay twelve shekels of silver; and he shall be answerable with his house.',
   n='ARAḪ “storage pit, granary” (read ÉSAG by some today; the sign is a house with a mark inside). ḫalkiyaš '
     '“of grain”, ḫalkit “with grain”; šunnai “he fills”. The duplicate adds that the man is free (LÚ EL-LUM).'),
 U(97, 50, '[ták-k]u ÌR-aš ḫal-ki-ia-aš ARAḪ-an ta-a-iz-zi ARAḪ-aš-ša [ḫal-ki-in ú-e-mi-iz-zi] / '
           '[ARA]Ḫ-an ḫal-ki-it šu-un-na-i <Ù> 6 GÍN KÙ.BABBAR pa-a-i pár-[n]a-aš-š[e]-e-a š[u-w]a-a-[i]z-zi',
   col='IV',
   l='If a-slave of-grain a-pit steals-(from), and-of-the-pit the-grain he-finds, the-pit with-grain he-fills, and '
     '6 shekels of-silver he-gives, and-to-his-house he-looks.',
   i='If a slave breaks into a grain pit and takes the grain he finds in it, he shall fill the pit with grain and '
     'pay six shekels of silver; and he shall be answerable with his house.',
   n='The slave pays half of what a free man pays (§96), as in most of the paired laws.'),
 U(98, 52, '[tá]k-ku LÚ-aš <EL-LUM> É-ir lu-uk-ki-iz-zi É-ir [E]GIR-pa ú-e-te-ez-zi / '
           'an-da-na É-ri ku-it ḫar-ak-zi LÚ.U₁₉.LU-ku GU₄-ku [UD]U-ku e-eš-zi / '
           'na-ak-ku-uš <Ú-UL> šar-ni-[i]k-zi',
   col='IV',
   l='If a-man free a-house sets-fire-to, the-house back he-builds; and-in in-the-house what perishes, whether '
     'a-person, whether an-ox, whether a-sheep it-is, loss-it-is; not he-compensates.',
   i='If a free man sets fire to a house, he shall rebuild the house. Whatever perishes inside the house, whether '
     'a person, an ox or a sheep, is counted as a loss; he does not pay compensation for it.',
   n='lukkizzi “he sets fire to”; wetezzi “he builds”. The -ku … -ku … -ku runs “whether … or … or”. nakkuš “loss, '
     'damage”. Hrozný took the last words as “it is a loss, he does not compensate”; the duplicate is broken '
     'here.'),
 U(99, 55, 'ták-ku ÌR-iš É-ir lu-uk-ki-iz-zi iš-ḫa-aš-še-ša še-i[r-ši] šar-ni-ik-zi / '
           '<ŠA> ÌR KIR₄-<ŠU> GEŠTU.ḪI.A-<ŠU> ku-uk-kur-aš-kán-zi / '
           '[n]a-an EGIR-pa iš-ḫi-iš-ši pí-an-zi ták-ku <Ú-UL>-ma šar-ni-ik-zi / '
           '[n]u a-pu-u-un-pát šu-ú-iz-zi',
   col='IV',
   l='If a-slave a-house sets-fire-to, and-his-master for-him compensates; of-the slave his-nose, his-ears '
     'they-cut-off, and-him back to-his-owner they-give. If not however he-compensates, then that-one-just '
     'he-loses.',
   i='If a slave sets fire to a house, his master pays compensation for him. They cut off the slave’s nose and ears '
     'and give him back to his owner. But if the master does not pay, he loses the slave.',
   n='ŠA ÌR “of the slave” (ŠA is the Akkadian “of”). GEŠTU.ḪI.A-ŠU “his ears”: Hrozný read the signs as the '
     'Akkadian word uznāšu, which means the same. šuizzi “he forfeits, gives up”.'),
 U(100, 59, '[tá]k-ku ta-iš-zi-in ku-iš-ki lu-uk-ki-iz-zi / '
            '[Š]E.ḪI.A-<ŠU> e-it-ri-eš-ki-iz-zi nu-uš-ša-an pa-ra-a ḫa-me-eš-ḫa-an-da / '
            '[a]r-nu-zi ta-iš-zi-in EGIR-pa pa-a-i ták-ku IN.NU.DA / '
            '[a]n-da NU.GÁL nu ta-iš-zi-in ú-e-te-ez-zi',
   col='IV',
   l='If a-barn anyone sets-fire-to, his-grain(?) he-keeps-feeding and-them on to-the-spring he-brings; the-barn '
     'back he-gives. If straw in there-is-not, then the-barn he-builds.',
   i='If anyone sets fire to a barn, he shall feed the owner’s animals and bring them through to spring, and he '
     'shall give back the barn. If there was no straw in it, he only rebuilds the barn.',
   n='taišzi- “barn, hay-barn”. eitriškizzi “he keeps feeding” (eitri- “fodder”); ḫamešḫanda “to the spring”: '
     'the burned fodder must be made good until new grass grows. Hrozný read the broken first sign of line 60 as '
     'ŠE “grain”. IN.NU.DA “straw”. This is the last law of the first tablet.'),
]
