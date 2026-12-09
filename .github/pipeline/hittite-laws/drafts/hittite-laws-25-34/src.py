# §25–34 (Hrozný 1922 pp. 18–27, KBo VI 3 obv. I 66–II 24), modern notation
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from compile import U

TITLE = '𒁖𒆪 𒌉𒊩'
TITLE_READ = 'ták-ku DUMU.MUNUS'
ABOUT = ('The Hittite Laws, §25–34: a law on fouling a vessel, then marriage. A bride brings a dowry; the groom '
         'gives a bride-price; a betrothal can be broken, by the girl’s family or by a rival who runs off with her, '
         'and each case says who pays back what. Slaves may marry free people, and the law protects the match. '
         '§26, on divorce, is too broken on this tablet to read (Hrozný prints only a few scattered signs), so it is '
         'left out here.')

UNITS = [
 U(25, 66, '[ták-k]u [LÚ.U₁₉.L]U-aš {DUG}UTÚ[L-i na-aš-ma lu-li-ia] pa-ap-[ri-iz-zi ka-ru-ú] / '
           '[6 GÍN KÙ.BABBAR pí-iš-kir pa-ap-ri-iz-z]i k[u-iš 3 GÍN KÙ.BABBAR pa-a-i É.GAL an-na-pár-na] / '
           '[3 GÍN KÙ.BABBAR da-aš-ki-e-ir ki-nu-na LUGAL-uš <ŠA> É.GAL-<LIM> pí-eš-ši-it ku-iš pa-ap-ri-iz-zi] / '
           '[nu a-pa-a-aš-pát 3 GÍN KÙ.BABBAR pa-a-i pár-na-aš-še-e]-a š[u-w]a-[a-i-iz-zi]',
   l='If a-person in-a-vessel or in-a-pool defiles, formerly 6 shekels silver they-gave: who defiles, 3 shekels '
     'silver he-gave, and-for-the-palace 3 shekels silver they-took; now the-king the-palace’s-share has-waived: '
     'who defiles, that-one-himself 3 shekels silver gives, and-to-his-house he-looks.',
   i='If a person defiles a vessel or a pool, they used to pay six shekels of silver: the one who defiled it paid '
     'three shekels, and three shekels were taken for the palace. Now the king has waived the palace’s share; the '
     'one who defiles pays just three shekels of silver, and he shall be answerable with his house.',
   n='Nearly all of this law is lost on Hrozný’s tablet; he restored it (shown faded) from the duplicate KBo VI 2. '
     'paprizzi “he defiles, makes unclean”. {DUG}UTÚL is a pot (DUG “vessel” is the determinative); Hrozný read '
     'the sign as KAM, the same sign. The palace’s half of the fine is waived, as in §9. The word Hrozný restored '
     'as annaparna is uncertain, and he doubted his own reading of the line’s start.'),
 U(27, 75, '[ták-ku LÚ-aš DAM-<ŠU> da-a-i na-an] pí-e-ḫu-[te-iz-zi] / '
           'i-wa-ru-uš-še-it-az an-da pí-[e-da]-a-i ták-ku MUNUS-za a-[ki na-aš LÚ-aš] / '
           'a-aš-ša-še-it wa-ar-nu-an-zi i-wa-r[u-uš-š]e-ta-az LÚ-a[š da-a-i] / '
           'ták-ku-aš at-ta-aš-ša-aš É-ri a-ki <Ù> DUMU.MEŠ-<Š[U]> / '
           'i-wa-ru-uš-še-it LÚ-aš na-at-ta [da-a-i]',
   l='[If a-man his-wife takes and-her] he-leads-away, her-dowry-for-himself in he-carries. If the-woman [dies, '
     'and-she a-man’s ...], her-goods they-burn, her-dowry-for-himself the-man [takes]. If-she in-her-father’s '
     'house dies, and her-sons [there are], her-dowry the-man not [takes].',
   i='If a man takes a wife and leads her away to his house, he carries her dowry in with her. If the woman dies '
     'there, they burn her belongings, and the man takes her dowry. If she dies in her father’s house and there '
     'are children, the man shall not take her dowry.',
   n='iwaru “dowry”, what the bride brings from her own family. aššašet “her goods”, burnt with her: Hittite '
     'cremation. The case of death at her father’s house is set against death in her husband’s. In the first '
     'line, after “and her”, Hrozný’s duplicate has a word he could not restore. DUMU.MEŠ “sons, children”: MEŠ '
     'marks the plural (written ME + EŠ).'),
 U(28, 5, 'ták-ku DUMU.MUNUS LÚ-ni ta-ra-an-za ta-ma-i-ša-an pí-te-nu-u[z]-z[i ku-uš-ša-an] / '
           'pí-te-nu-uz-zi-ma nu ḫa-an-te-iz-zi-ia-aš LÚ-aš ku-it ku-i[t] / '
           'ta-aš-še šar-ni-ik-zi at-ta-aš an-na-aš <Ú-UL> šar-ni-in-kán-[zi]',
   col='II',
   l='If a-daughter to-a-man is-promised, another-but runs-off-with-her, the-bride-price [and-the-flight]: '
     'whatever the-first man [gave], and-to-him he-compensates; father and-mother not compensate.',
   i='If a girl has been promised to a man, and another man runs off with her, the one who ran off shall make good '
     'to the first man whatever he had given. The father and mother do not pay.',
   n='taranza “spoken (for), promised”; pittenuzzi “makes run, elopes with”. Hrozný’s tablet breaks after “whatever” '
     '(kuit kuit), where another copy adds “he gave”. ḫantezziyaš “the first” (one).'),
 U(28, 8, 'ták-ku-wa-an at-ta-aš an-na-aš-ša ta-me-e-da-ni LÚ-ni pí-an-z[i] / '
           'nu at-ta-aš an-na-aš-ša šar-ni-in-kán-zi ták-ku at-ta-aš-ša an-na-aš / '
           'mi-im-ma-i na-an-ši-kán tu-uḫ-ša-an-ta',
   p=False, col='II',
   l='If-her father and-mother to-another man give, then father and-mother compensate. If father-and mother '
     'refuse, and-her-from-him they-separate.',
   i='If her father and mother give her to another man, then the father and mother pay compensation. If the father '
     'and mother refuse, they separate her from him.',
   n='mimmai “refuses”; tuḫšanta “they cut off, separate”: the parents may keep the girl from the man, but must '
     'pay. Hrozný printed the verb’s first sign as túḫ.'),
 U(29, 11, 'ták-ku DUMU.MUNUS-aš LÚ-ni ḫa-me-in-kán-za nu-uš-ši ku-ú-ša-ta pé-da-iz-zi / '
           'ap-pí-iz-zi-na-at at-ta-aš an-na-aš ḫu-ul-la-an-zi na-an-kán LÚ-ni / '
           'túḫ-ša-an-zi ku-ú-ša-ta-ma 2-<ŠU> šar-ni-in-kán-zi',
   col='II',
   l='If a-daughter to-a-man is-bound, and-to-him bride-price he-brings, afterwards-it father mother contest, '
     'and-her from-the-man they-separate, the-bride-price-but twice they-compensate.',
   i='If a girl is betrothed to a man and he brings her the bride-price, but afterwards her father and mother '
     'contest it and separate her from the man, they shall pay back the bride-price twofold.',
   n='kūšata “bride-price”, what the groom’s side gives. ḫamenkanza “bound” (from ḫamank- “to tie”). The penalty '
     'for the bride’s family breaking the match is double; Hrozný notes that another copy has “three times”. 2-ŠU '
     '“twice” is written with the Akkadian multiplier -ŠU.'),
 U(30, 14, 'ták-ku LÚ-ša DUMU.MUNUS na-ú-i da-a-i na-an-za mi-im-ma-i ku-ú-ša-ta-ma / '
           'ku-it pé-da-a-it na-aš-kán ša-me-en-zi',
   col='II',
   l='If a-man-but a-daughter not-yet takes, and-her-for-himself refuses, the-bride-price-but which he-brought, '
     'and-it he-forfeits.',
   i='But if a man has not yet taken the girl and refuses her, he forfeits the bride-price he brought.',
   n='nawi “not yet”; šamenzi “it passes away from him, he loses it”.'),
 U(31, 16, 'ták-ku LÚ-aš <EL-LUM> GÉME-aš-ša wa-e-li-eš na-at an-da a-ra-an-zi / '
           'na-an-za <A-NA> DAM-<ŠU> da-a-i nu-za É-ir <Ù> DUMU.MEŠ i-en-zi / '
           'ap-pí-iz-zi-an-na-at-kán na-aš-šu i-da-a-la-u-e-eš-ša-an-zi / '
           'na-aš-ma-at-kán ḫar-pa-an-ta-ri nu-za É-ir ták-ša-an šar-ra-an-zi / '
           'DUMU.MEŠ-az LÚ-aš da-a-i 1 DUMU-<AM> MUNUS-za da-a-i',
   col='II',
   l='If a-man free and-a-slave-woman lovers(?), and-they together come, and-her-for-himself as his-wife he-takes, '
     'and-for-themselves a-house and children they-make; afterwards-and-they either become-bad, or-they separate, '
     'then-for-themselves the-house half they-divide: the-children the-man takes, 1 child the-woman takes.',
   i='If a free man and a slave-woman are lovers and come together, and he takes her as his wife, and they make a '
     'home and children, and afterwards they turn hostile or part, they shall divide the household in half: the '
     'man takes the children, and the woman takes one child.',
   n='A free man may marry a slave-woman, and the law treats the marriage as real when it ends: the household is '
     'split. The word that says what they are to each other is broken: Hrozný read it doubtfully as wa(?)-e-li-eš, '
     'and its sense (“lovers”?) is a guess. idālaweššanzi “they become bad (to each other)”; ḫarpantari “they '
     'separate”. takšan “in half”. DUMU-AM “a son, one child”, with the Akkadian ending -am.'),
 U(32, 21, 'ták-ku-za ÌR-iš MUNUS-an DA[M-i]n da-a-i <DI-IN-ŠU-NU> <QA-TAM-MA>-pát',
   col='II',
   l='If-for-himself a-slave a-woman as-wife takes, their-case likewise-just.',
   i='If a slave takes a free woman as his wife, their case is the same.',
   n='DI-IN-ŠU-NU “their case” and QA-TAM-MA “likewise” are a whole Akkadian phrase, read out in Hittite: the law '
     'of §31 applies. From here on Hrozný’s tablet and the duplicate KBo VI 2 run in parallel again.'),
 U(33, 22, 'ták-ku-za ÌR-iš GÉME-an da-a-i <DI-IN-ŠU-NU> <QA-TAM-MA>-pát',
   col='II',
   l='If-for-himself a-slave a-slave-woman takes, their-case likewise-just.',
   i='If a slave takes a slave-woman, their case is the same.'),
 U(34, 23, 'ták-ku ÌR-iš <A-NA> MUNUS-<TIM> ku-ú-ša-ta pé-da-a-iz-[z]i na-a[n-z]a / '
           '<A-NA> DAM-<ŠU> da-a-i na-an-kán pa-ra-a <Ú-UL> ku-iš-ki tar-na-i',
   col='II',
   l='If a-slave to a-woman bride-price brings, and-her-for-himself as his-wife takes, and-her out not anyone lets.',
   i='If a slave brings a bride-price to a woman and takes her as his wife, no one shall release her from the '
     'marriage.',
   n='The bride-price makes the slave’s marriage binding: paranda tarnai “lets out, releases”. MUNUS-TIM “a woman”, '
     'with the Akkadian ending -tim; Ú-UL “not” is Akkadian ul.'),
]
