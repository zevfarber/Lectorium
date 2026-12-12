# §42–47 (Hrozný 1922 pp. 34–41, KBo VI 3 obv. II 48–68), modern notation
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from compile import U

TITLE = '𒁖𒆪 𒀭𒌅𒌔𒊭𒀭'
TITLE_READ = 'ták-ku an-tu-uḫ-ša-an'
ABOUT = ('The Hittite Laws, §42–47: a hired man who dies on campaign, an ox and its owner swept away in a river, '
         'a death by fire, the leftovers of a purification rite dumped on someone’s land (sorcery, for the king’s '
         'court), lost property, and who owes the duties on inherited, bought or royally granted land.')

UNITS = [
 U(42, 48, 'ták-ku an-tu-uḫ-ša-an ku-iš-ki ku-uš-ša-ni-i-e-iz-zi na-aš la-aḫ-ḫa pa-i[z]-z[i] / '
           'na-aš a-ki ták-ku [k]u-uš-ša-an pí-ia-an nu <Ú-UL> šar-ni-ik-zi / '
           'ták-ku ku-uš-ša-an-še-it <Ú-UL> pí-ia-a-an 1 SAG.DU pa-a-i / '
           'ku-uš-ša-an-na 12 GÍN KÙ.BABBAR pa-a-i <Ù> <ŠA> MUNUS ku-uš-ša-an 6 GÍN [KÙ].BABBAR pa-a-i',
   col='II',
   l='If a-person anyone hires, and-he on-campaign goes and-he dies: if the-wage is-given, then not he-compensates; '
     'if his-wage not is-given, 1 head he-gives, and-as-wage 12 shekels silver he-gives, and of-a-woman the-wage 6 '
     'shekels silver he-gives.',
   i='If anyone hires a person, and he goes on campaign and dies: if the wage has been paid, the employer owes no '
     'compensation. If his wage has not been paid, he shall give one person, and he shall give twelve shekels of '
     'silver as wages; for a woman the wage is six shekels of silver.',
   n='kuššaniyezzi “hires” (from kuššan “wage”, §10). laḫḫa “on campaign”. A hired man sent to war is the employer’s '
     'risk only until he is paid. A man’s wage is set at twelve shekels, a woman’s at six.'),
 U(43, 52, 'ták-ku LÚ-aš GU₄-<ŠU> ÍD-an zi-nu-uš-ki-iz-zi ta-ma-i-ša-an šu-ú-w[a-a-i]z-zi / '
           'nu KUN GU₄ e-ip-zi ta ÍD-an za-a-i nu <BE-EL> GU₄ ÍD-aš pé-e-da-i nu a-p[u-u]n-pát da-an-zi',
   col='II',
   l='If a-man his-ox the-river makes-cross, another-him pushes-off, and the-tail of-the-ox he-seizes and the-river '
     'he-crosses, and the-owner of-the-ox the-river carries-away, then that-one-himself they-take.',
   i='If a man is taking his ox across a river, and another man pushes him off, seizes the ox’s tail and crosses '
     'the river, and the river carries away the owner of the ox, they shall take that very man.',
   n='Drowning by a rival at a river-crossing: the one who pushed the owner off is handed over to the dead man’s '
     'family. KUN “tail”, GU₄ “ox”; BE-EL is Akkadian bēl “owner, lord”. zinuškizzi “makes (it) cross”, zāi “he '
     'crosses”. Hrozný read the sense of the first clause a little differently.'),
 U(44, 54, 'ták-ku LÚ-an pa-aḫ-ḫu-e-ni ku-iš-ki pí-eš-ši-iz-zi na-aš a-ki nu-uš-ši EGIR-[pa DUMU.NITA-an pa-a-i]',
   col='II',
   l='If a-man into-the-fire anyone throws and-he dies, and-to-him back [a-son he-gives].',
   i='If anyone throws a man into a fire and he dies, he shall give a son in return.',
   n='paḫḫueni “into the fire” (paḫḫur “fire”). The end of the line is restored from another copy.'),
 U(44, 55, 'ták-ku an-tu-uḫ-ša-a[n k]u-iš-ki pár-ku-nu-uz-zi ku-up-tar-ra uk-tu-u-ri-aš pí-[e-da-a-i] / '
           '[tá]k-k[u-a]t A.ŠÀ-ni na-aš-ma pár-ni ku-el-ga pé-e-da-i al-wa-an-za-tar D[I.KUD LUGAL]',
   col='II',
   l='If a-person anyone purifies, the-remnants to-the-burning-places he-carries; if-them into-a-field or into-the-house '
     'of-anyone he-carries, sorcery; the-court of-the-king.',
   i='If anyone performs a purification on a person, he shall carry the leftovers to the burning-place. If he carries '
     'them into someone’s field or house, it is sorcery, and a case for the king’s court.',
   n='Magic and its waste: whatever was used to draw off impurity must be burnt at the proper place. kuptarra '
     '“remnants” of the rite; uktūriaš “to the cremation places”; alwanzatar “sorcery”. DI.KUD LUGAL “a case for the '
     'king” (DI.KUD “judgement”). Hrozný understood the purpose only in part.'),
 U(45, 57, '[ták-ku] <Ú-NU-TE>.MEŠ|unute.MEŠ [k]u-iš-ki ú-e-mi-ia-az-zi na-at EGIR-pa iš-ḫ[i]-i[š-ši pí-en-na-i] / '
           '[a-pu-u-u]n pí-ia-na-iz-[z]i ták-ku-at <Ú-UL>-ma pa-a-i na-aš {LÚ}NÍ.Z[U] k[i-ša-ri]',
   col='II',
   l='[If] implements anyone finds, and-them back to-their-owner [he-drives], [that-one] he-rewards; if-them not-but '
     'he-gives, and-he a-thief [becomes].',
   i='If anyone finds goods and brings them back to their owner, the owner shall reward him. But if he does not give '
     'them back, he becomes a thief.',
   n='Ú-NU-TE.MEŠ “goods, implements” is an Akkadogram (Akkadian unūtu) with the Sumerian plural MEŠ. piyanaizzi “he '
     'rewards”. {LÚ}NÍ.ZU “thief” (Hrozný read ÍM.ZU, the same signs).'),
 U(46, 59, '[ták-ku URU-r]i A.Š[À].ḪI.A ša-aḫ-ḫa-na i-wa-ru ku-iš-ki ḫar-zi ták-[ku-uš-ši A.ŠÀ.ḪI.A da-pí-an] / '
           '[pí-ia-an-te-eš l]u-[u]z-zi kar-ap-zi ták-ku-uš-ši A.ŠÀ.Ḫ[I.A te-e-pa-u-i-eš pí-ia-an-te-eš] / '
           '[lu-uz-z]i <Ú-UL> i-e-iz-zi <IŠ-TU> É <A-BI-ŠU>-ma ka[r-pí-an-zi] / '
           '[ták-ku i-]wa-ru-wa-aš iš-ḫa-a-aš A.ŠÀ.ḪI.A TUKUL-li-i a-a[r-ki na-aš-ma LÚ.MEŠ URU-<LIM>] / '
           'A.ŠÀ.Ḫ[I.A-a]n pí-[a]n-z[i] ta lu-uz-zi kar-pí-iz-[zi]',
   col='II',
   l='If in-a-village fields, šaḫḫan-and, as-inheritance anyone holds: if-to-him the-fields [all are-given], luzzi he-renders; '
     'if-to-him the-fields [few are-given], luzzi not he-does: from the-house of-his-father-but [they-render-it]. '
     'If of-the-inheritance the-lord’s fields for-weapon-service [he-takes(?)], or the-men of-the-town a-field give, '
     'then luzzi he-renders.',
   i='If anyone in a village holds fields as an inheritance, with their šaḫḫan: if all the fields have been given to '
     'him, he shall render the luzzi; if only a few of the fields have been given to him, he does not render the '
     'luzzi; it is rendered from his father’s house. If he takes over the fields of the heir’s lord with the '
     'weapon-duty, or the men of the town give him a field, he shall render the luzzi.',
   n='luzzi is compulsory labour owed for land; karpzi “he lifts, renders” it. Much of this law is restored by Hrozný '
     'from the duplicates (shown faded), and the clause about the lord’s fields (TUKUL-li-i a-ar-ki) is still not '
     'well understood; the translation follows Hrozný’s sense. A-BI-ŠU “his father” is an Akkadogram.'),
 U(47, 64, 'ták-ku [A.ŠÀ.ḪI].A N[Í]G.BA LUGAL ku-iš-ki ḫar-zi lu-uz-zi <Ú[-UL> kar-pí-iz-zi LUGAL-uš] / '
           'NINDA-an da-a-i na-an-ši pa-a-i ták-ku LÚ {G[IŠ}TUKUL-aš A.ŠÀ.ḪI.A-<ŠU> ḫu-u-ma-an-da-an] / '
           'ku-iš-[ki w]a-a-ši lu-uz-zi kar-pí-i-e-iz-zi ták-ku [A.ŠÀ.ḪI.A-na me-ik-ki wa-a-ši] / '
           'lu-u[z-zi <Ú-U]L> kar-ap-zi ták-ku A.ŠÀ.ḪI.A TUKUL-li-[i-ma a-ar-ki] / '
           'na-[aš-ma LÚ].MEŠ URU-<LIM> pí-an-zi lu-uz-z[i] k[ar-pí-i-e-iz-zi]',
   col='II',
   l='If fields as-a-gift of-the-king anyone holds, luzzi not [he-renders]; [the-king from-his-table] bread takes, '
     'and-to-him gives. If of-a-man of-the-weapon his-fields [all] anyone buys, luzzi he-renders; if [of-the-fields '
     'little he-buys], luzzi not he-renders; if the-fields by-weapon-service [it-takes(?)], or the-men of-the-town '
     'give-them, luzzi [he-renders].',
   i='If anyone holds fields as a gift from the king, he does not render the luzzi: the king takes bread from his own '
     'table and gives it to him. If anyone buys all the fields of a man of the weapon, he shall render the luzzi; if '
     'he buys only a little of the fields, he does not render the luzzi. If the fields fall to weapon-service, or the '
     'men of the town give them, he shall render the luzzi.',
   n='Royal land grants (NÍG.BA LUGAL “gift of the king”) are free of labour duty: the king feeds the holder from his '
     'own table. Hrozný restores “from (his) table” here as {GIŠ}BANŠUR-az; that sign is not in the cuneiform font '
     'used here, so the restored word is left out of the line. wāši “he buys”; mekki “much, many” (here “a '
     'little”). URU-LIM “town” with the Akkadian ending -lim.'),
]
