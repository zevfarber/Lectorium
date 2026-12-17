# Behistun, Old Persian, §33–35 (col. II 78–98). Words in King & Thompson's notation, without brackets or hyphens.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lexbase import lex
TITLE = '𐎨𐎡𐏂𐎫𐎧𐎶'
TITLE_READ = 'Ciçantaxma'
ABOUT = ("Column II ends with two more risings. In Sagartia a man named Ciçantaxma claims the same royal line as "
         "Fravarti; Darius’s Median general Taxmaspāda defeats and captures him, and he is mutilated and impaled at "
         "Arbela, as Fravarti was. Darius closes the Median war in one sentence (§34). Then Parthia and Hyrcania, where "
         "Darius’s own father Vištāspa (Hystaspes) was governor, go over to Fravarti, and Vištāspa wins a battle with "
         "the troops that stayed loyal. The bottom of the column is worn, and much of the last lines is restored by "
         "King and Thompson from the other versions; one damaged verb is shown with its end lost.")
LEX = lex('behistun-02', 'behistun-03', 'behistun-04', 'behistun-05', 'behistun-06', 'behistun-07', 'behistun-08', 'behistun-09')
LEX.update({
 'Citra(n)takhma': [('Ciçantaxma-', 'Ciçantaxma, a rebel in Sagartia (King and Thompson’s Citrantakhma; the rock does not write the n)')],
 'Citra(n)takhmam': [('Ciçantaxmam', 'Ciçantaxma (accusative)')],
 'Citra(n)takhmâ': [('Ciçantaxmā', 'with Ciçantaxma (instrumental)')],
 'Asagartiya': [('Asagartiya-', 'Sagartian, a man of Asagarta (Sagartia, a land of nomads east of Media)')],
 'Asagartaiy': [('Asagartaiy', 'in Sagartia (locative of Asagarta-)')],
 'hauvmaiy': [('hauv', 'he, that one'), ('-maiy', 'from me, against me (enclitic)')],
 'Takhmaspâda': [('Taxmaspāda-', 'Taxmaspāda, a Median general of Darius (King and Thompson’s Takhmaspâda)')],
 'gaubâtaiy': [('gaubataiy', 'calls itself (gaub-, middle present; here the rock writes an extra a-sign: gaubātaiy)')],
 'anaya': [('anaya', 'led, brought (nī- “lead”, imperfect)')],
 'pasâvašaiy': [('pasāva', 'afterwards'), ('-šaiy', 'his, of him (enclitic genitive)')],
 'Arbairâyâ': [('Arbairā-', 'Arbela, in Assyria (today Erbil, in Iraq; locative Arbairāyā)')],
 'Varkâna': [('Varkāna-', 'Hyrcania, the land south-east of the Caspian (today Gorgan)')],
 'agauba(n)tâ': [('agaubantā', 'called themselves, declared themselves (gaub-, middle, 3rd person plural; mostly restored)')],
 'V(i)štâspa': [('Vištāspa-', 'Vištāspa (Greek Hystaspes), father of Darius')],
 'V(i)štâspâ': [('Vištāspa-', 'Vištāspa (the rock writes a final a-sign here)')],
 'pitâ': [('pitā', 'father (nominative of pitar-)')],
 'Parthavaiy': [('Parθavaiy', 'in Parthia (locative of Parθava-)')],
 'avahar…': [('avahar…', 'a damaged verb, end lost: “forsook, abandoned” (later editors restore avaharda)')],
 'hyašaiy': [('hya', 'who, which (relative)'), ('-šaiy', 'to him (enclitic dative)')],
 'Višpauzâtiš': [('Višpauzāti-', 'Višpauzāti, a town in Parthia (partly restored)')],
 'Parthavaiš': [('Parθavaiš', 'with the Parthians (instrumental plural)')],
 'XXII': [('22', 'twenty-two (a figure on the rock, here restored)')],
})
def W(s):
    return [(w, LEX[w]) for w in s.split()]
TDK = 'thâtiy Dârayavauš khšâyathiya '
UNITS = [
 {'ln': 33, 'p': True, 'words': W(TDK + 'I martiya Citra(n)takhma nâma Asagartiya hauvmaiy hamitriya abava'),
  'l': 'Declares Darius the-king: 1 man, Ciçantaxma by-name, a-Sagartian, he-against-me rebellious became.',
  'i': 'Darius the king declares: A Sagartian named Ciçantaxma rose against me.',
  'n': ('Sagartia (Asagarta) was a land of nomads east of Media. Ciçantaxma is written with the sign ç, which King '
        'and Thompson read tr (Citrantakhma). hauvmaiy is hauv “he” + -maiy “against me”.')},
 {'ln': 33, 'words': W('kârahyâ avathâ athaha adam khšâyathiya amiy Asagartaiy Uvakhšatarahyâ taumâyâ'),
  'l': 'To-the-people thus he-said: “I king am in-Sagartia, of-Cyaxares of-the-family.”',
  'i': 'He said to the people: “I am king in Sagartia, of the family of Cyaxares.”',
  'n': 'The same claim as Fravarti’s in §24: descent from the Median royal house.'},
 {'ln': 33, 'words': W('pasâva adam kâram Pârsam utâ Mâdam frâišayam Takhmaspâda nâma Mâda manâ ba(n)daka avamšâm mathištam akunavam'),
  'l': 'Afterwards I an-army Persian and Median sent; Taxmaspāda by-name, a-Mede, my bondsman, him-of-them chief I-made.',
  'i': 'Then I sent out a Persian and Median army. A Mede named Taxmaspāda, my liegeman, I made its commander.',
  'n': ('The print has avamšam, a misprint for avamšâm “of them”, corrected here (their cuneiform has the long a). '
        'Against a pretender to the Median throne Darius sends a loyal Mede.')},
 {'ln': 33, 'words': W('avathâšâm athaham paraitâ kâram hamitriyam hya manâ naiy gaubâtaiy avam jatâ'),
  'l': 'Thus-to-them I-said: “Go-forth; the-army rebellious which mine not calls-itself, that strike.”',
  'i': 'I said to them: “Go and defeat the rebel army that does not call itself mine.”',
  'n': ('Here the rock writes gaubātaiy, with an extra a-sign, which King and Thompson print as it stands. They also '
        'note that tyam, which this order has elsewhere, is not on the rock here.')},
 {'ln': 33, 'words': W('pasâva Takhmaspâda hadâ kârâ ašiyava hamaranam akunauš hadâ Citra(n)takhmâ'),
  'l': 'Afterwards Taxmaspāda with the-army went; battle he-made with Ciçantaxma.',
  'i': 'So Taxmaspāda set out with the army and fought a battle with Ciçantaxma.',
  'n': ('No place and no date are given for this battle, unlike all the others.')},
 {'ln': 33, 'words': W('Auramazdâmaiy upastâm abara vašnâ Auramazdâha kâra hya manâ avam kâram tyam hamitriyam aja utâ Citra(n)takhmam agarbâya anaya abiy mâm'),
  'l': 'Ahuramazda-to-me help brought; by-the-will of-Ahuramazda the-army the mine that army the rebellious struck, and Ciçantaxma it-seized (and) brought to me.',
  'i': 'Ahuramazda brought me help. By the will of Ahuramazda my army defeated that rebel army, captured Ciçantaxma and brought him to me.',
  'n': 'Here aja stands without vasiy “greatly”.'},
 {'ln': 33, 'words': W('pasâvašaiy adam utâ nâham utâ gaušâ frâjanam utâšaiy ucšam avajam'),
  'l': 'Afterwards-his I both nose and ears cut-off, and-his eye I-put-out.',
  'i': 'Then I cut off his nose and his ears and put out one of his eyes.',
  'n': ('The punishment of Fravarti in §32, without the tongue. The word for “eye” is again damaged.')},
 {'ln': 33, 'words': W('duvarayâmaiy basta adâriy haruvašim kâra avaina pasâvašim Arbairâyâ uzmayâpatiy akunavam'),
  'l': 'At-my-gate bound he-was-held; all-him the-people saw. Afterwards-him in-Arbela on-the-stake I-made.',
  'i': 'He was kept in chains at my gate, and all the people saw him. Then I impaled him at Arbela.',
  'n': ('Arbela (Arbairā), today Erbil in northern Iraq, was an old Assyrian city, far to the west of Sagartia.')},
 {'ln': 34, 'p': True, 'words': W(TDK + 'ima tya manâ kartam Mâdaiy'),
  'l': 'Declares Darius the-king: this (is) what (was) by-me done in-Media.',
  'i': 'Darius the king declares: This is what I did in Media.',
  'n': ('A one-line section that closes the Median war, as §15 closed the story of Gaumata.')},
 {'ln': 35, 'p': True, 'words': W(TDK + 'Parthava utâ Varkâna hamitriyâ abava hacâma Fravartaiš agauba(n)tâ'),
  'l': 'Declares Darius the-king: Parthia and Hyrcania rebellious became from-me; of-Fravarti they-called-themselves.',
  'i': 'Darius the king declares: Parthia and Hyrcania rose against me and declared themselves for Fravarti.',
  'n': ('Most of this line is restored, from traces and the other versions. Fravartaiš agaubantā, “they called '
        'themselves Fravarti’s”: they declared for the Median pretender. Hyrcania (Varkāna, “wolf-land”) lay on the '
        'south-east shore of the Caspian.')},
 {'ln': 35, 'words': W('V(i)štâspa manâ pitâ hauv Parthavaiy âha avam kâra avahar… hamitriya abava'),
  'l': 'Vištāspa, my father, he in-Parthia was; him the-people forsook[…]; rebellious they-became.',
  'i': 'My father Vištāspa was in Parthia. The people abandoned him and rose in revolt.',
  'n': ('Vištāspa (Hystaspes), named in §2, was governor of Parthia. The verb “forsook” is damaged: King and Thompson '
        'see avahar- and room for one more sign; later editors restore avaharda. “In Parthia” is restored.')},
 {'ln': 35, 'words': W('pasâva V(i)štâspâ ašiyava hadâ kârâ hyašaiy anušiyâ âha'),
  'l': 'Afterwards Vištāspa went with the-army which-to-him loyal was.',
  'i': 'Then Vištāspa set out with the troops that had stayed loyal to him.',
  'n': ('The rock writes the name here with a final a-sign. hyašaiy is hya “which” + -šaiy “to him”; anušiya- '
        '“follower” (from anu “after”) is the word used for Gaumata’s and Fravarti’s men too. Much of the line is '
        'restored.')},
 {'ln': 35, 'words': W('Višpauzâtiš nâma vardanam Parthavaiy avadâ hamaranam akunauš hadâ Parthavaiš'),
  'l': 'Višpauzāti by-name a-town in-Parthia, there battle he-made with the-Parthians.',
  'i': 'At a town in Parthia called Višpauzāti, he fought a battle with the Parthians.',
  'n': ('The town’s name is partly restored, from the Elamite version.')},
 {'ln': 35, 'words': W('Auramazdâmaiy upastâm abara vašnâ Auramazdâha V(i)štâspa avam kâram tyam hamitriyam aja vasiy'),
  'l': 'Ahuramazda-to-me help brought; by-the-will of-Ahuramazda Vištāspa that army the rebellious struck greatly.',
  'i': 'Ahuramazda brought me help. By the will of Ahuramazda Vištāspa utterly defeated that rebel army.',
  'n': ('The print has A[uramazd]amaiy, without the long mark, a misprint for Auramazdâmaiy, corrected here. '
        'The print has vašna, a misprint for vašnâ “by the will”, corrected here (their cuneiform has the final a). '
        'Ahuramazda helps “me”, Darius, even when his father fights.')},
 {'ln': 35, 'words': W('Viyakhnahya mâhyâ XXII raucabiš thakatâ âha avathâšâm hamaranam kartam'),
  'l': 'Of-Viyaxna in-the-month, 22 days gone were, then by-them battle (was) made.',
  'i': 'It was on the twenty-second day of the month Viyaxna that they fought the battle.',
  'n': ('The figure 22 is restored from the Elamite version. Viyaxna is the twelfth month, so the battle came in '
        'March 521 BC. The story of Parthia goes on at the top of column III.')},
]
