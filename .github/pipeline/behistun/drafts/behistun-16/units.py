# Behistun, Old Persian, §51–52 (col. IV 1–31). Words in King & Thompson's notation, without brackets or hyphens.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lexbase import lex
TITLE = '𐎧𐏁𐎠𐎹𐎰𐎡𐎹𐎠'
TITLE_READ = 'xšāyaθiyā'
ABOUT = ("Column IV opens with the summary of the whole war. Darius says he fought nineteen battles in a single year "
         "and took nine kings captive, then lists them one by one, each with the same three clauses: his name and people, "
         "the lie he told, and the land he made rebel. The nine are the rebels whose stories filled columns I–III; in the "
         "relief above the text, Gaumāta lies under Darius’s foot and the other eight stand before him, roped together by the neck (a tenth captive, the Scythian Skunxa, was carved in later).")
LEX = lex(*['behistun-%02d' % i for i in range(2, 16)])
LEX.update({
 'hamahyâyâ': [('hamahyāyā', 'in one and the same (locative feminine of hama- “same, one”)')],
 'tharda': [('θard-', 'year (locative θardā, “in the year”)')],
 'khšâyathiyâ': [('xšāyaθiyā', 'kings (plural of xšāyaθiya-); in yaθā xšāyaθiyā abavam, King and Thompson’s restoration, it is read “(as) king”')],
 'XIX': [('19', 'nineteen (a figure on the rock)')],
 'hamaranâ': [('hamaranā', 'battles (accusative plural of hamarana-)')],
 'Âtrina': [('Āçina-', 'Açina, the first rebel king of Elam (King and Thompson read Âtrina)')],
 'Uvajiya': [('Ūvjiya-', 'Elamite, a man of Elam (King and Thompson read Uvajiya)')],
 'Nabunitahya': [('Nabunita-', 'of Nabonidus (genitive; the rock writes the name without the ai)')],
 'Uvakhšatarahya': [('Uvaxštra-', 'of Cyaxares (genitive, written here without its final ā; King and Thompson read Uvakhšatara)')],
 'Asagartam': [('Asagartam', 'Sagartia (accusative of Asagarta-)')],
 'Margauv': [('Margauv', 'in Margiana (locative of Margu-, the oasis of Merv)')],
 'Margum': [('Margum', 'Margiana (accusative of Margu-)')],
 'manâ': [('manā', 'of me, my; here “against me” (genitive of adam “I”)')],
})
def W(s):
    return [(w, LEX[w]) for w in s.split()]
TDK = 'thâtiy Dârayavauš khšâyathiya '
LIE = 'hauv adurujiya avathâ athaha adam '
UNITS = [
 {'ln': 51, 'p': True, 'words': W(TDK + 'ima tya manâ kartam Bâbirauv'),
  'l': 'Declares Darius the-king: this (is) what (was) by-me done in-Babylon.',
  'i': 'Darius the king declares: This is what I did in Babylon.',
  'n': ('The closing line of the Babylon story, which began at the end of column III. Part of the place name is '
        'restored.')},
 {'ln': 52, 'p': True, 'words': W(TDK + 'ima tya adam akunavam vašnâ Auramazdâha âha hamahyâyâ tharda'),
  'l': 'Declares Darius the-king: this (is) what I did; by-the-will of-Ahuramazda it-was in-one-and-the-same year.',
  'i': 'Darius the king declares: This is what I did, by the will of Ahuramazda, all in one and the same year.',
  'n': ('hamahyāyā θarda, “in one and the same year”, is Darius’s great claim: the whole war of columns I–III in a '
        'single year (522–521 BC). Historians count it as a little more than a year from Gaumāta’s death.')},
 {'ln': 52, 'words': W('pasâva yathâ khšâyathiyâ abavam XIX hamaranâ akunavam vašnâ Auramazdâha adamšim ajanam utâ IX khšâyathiyâ agarbâyam'),
  'l': 'After as king I-became, 19 battles I-made; by-the-will of-Ahuramazda I-them struck, and 9 kings I-seized.',
  'i': 'After I became king I fought nineteen battles. By the will of Ahuramazda I defeated them and took nine kings captive.',
  'n': ('King and Thompson note that this reading, xšāyaθiyā abavam “I became king”, is certain, against an older '
        'reading “(the land) became rebellious”. The nineteen battles are the ones counted in columns I–III; the nine '
        'kings are the captives of the relief above. adamšim: adam “I” + -šim “them”.')},
 {'ln': 52, 'words': W('I Gaumâta nâma Maguš âha ' + LIE + 'Bardiya amiy hya Kurauš putra hauv Pârsam hamitriyam akunauš'),
  'l': '1 (was) Gaumāta by-name, a-Magian he-was; he lied, thus he-said: “I Bardiya am, who of-Cyrus (is) the-son.” He Persia rebellious made.',
  'i': 'One was named Gaumāta, a Magian. He lied, saying: “I am Bardiya, son of Cyrus.” He made Persia rebel.',
  'n': ('The pattern for all nine entries: “1 (man), X by name, of people Y; he lied, thus he said: ‘I am …’; he made '
        'land Z rebellious.” Parts of several words in the list are restored from the repeated formula.')},
 {'ln': 52, 'words': W('I Âtrina nâma Uvajiya ' + LIE + 'khšâyathiya amiy Uvajaiy hauv Uvajam hamitriyam akunauš manâ'),
  'l': '1 Āçina by-name, an-Elamite; he lied, thus he-said: “I king am in-Elam.” He Elam rebellious made against-me.',
  'i': 'One was named Āçina, an Elamite. He lied, saying: “I am king in Elam.” He made Elam rebel against me.',
  'n': ('The print has Atrina, a misprint for Âtrina (as in column I, line 74), corrected here. manā, “of me”, '
        'stands only in this entry; K&T restore it from traces and do not translate it.')},
 {'ln': 52, 'words': W('I Naditabira nâma Bâbiruviya ' + LIE + 'Nabukudracara amiy hya Nabunitahya putra hauv Bâbirum hamitriyam akunauš'),
  'l': '1 Nidintu-Bēl by-name, a-Babylonian; he lied, thus he-said: “I Nebuchadnezzar am, who of-Nabonidus (is) the-son.” He Babylon rebellious made.',
  'i': 'One was named Nidintu-Bēl, a Babylonian. He lied, saying: “I am Nebuchadnezzar, son of Nabonidus.” He made Babylon rebel.',
  'n': 'Here and in the last entry the rock spells Nabonidus’s name Nabunita-, without the ai of column I.'},
 {'ln': 52, 'words': W('I Martiya nâma Pârsa ' + LIE + 'Imaniš amiy Uvajaiy khšâyathiya hauv Uvajam hamitriyam akunauš'),
  'l': '1 Martiya by-name, a-Persian; he lied, thus he-said: “I Imani am, in-Elam king.” He Elam rebellious made.',
  'i': 'One was named Martiya, a Persian. He lied, saying: “I am Imani, king in Elam.” He made Elam rebel.'},
 {'ln': 52, 'words': W('I Fravartiš nâma Mâda ' + LIE + 'Khšathrita amiy Uvakhšatarahya taumâyâ hauv Mâdam hamitriyam akunauš'),
  'l': '1 Fravarti by-name, a-Mede; he lied, thus he-said: “I Xšaθrita am, of-Cyaxares of-the-family.” He Media rebellious made.',
  'i': 'One was named Fravarti, a Mede. He lied, saying: “I am Xšaθrita, of the family of Cyaxares.” He made Media rebel.',
  'n': ('The rock writes Uvaxštrahya here without its final ā (so King and Thompson’s cuneiform), both here and in '
        'the next entry.')},
 {'ln': 52, 'words': W('I Citra(n)takhma nâma Asagartiya ' + LIE + 'khšâyathiya amiy Asagartaiy Uvakhšatarahya taumâyâ hauv Asagartam hamitriyam akunauš'),
  'l': '1 Ciçantaxma by-name, a-Sagartian; he lied, thus he-said: “I king am in-Sagartia, of-Cyaxares of-the-family.” He Sagartia rebellious made.',
  'i': 'One was named Ciçantaxma, a Sagartian. He lied, saying: “I am king in Sagartia, of the family of Cyaxares.” He made Sagartia rebel.'},
 {'ln': 52, 'words': W('I Frâda nâma Mârgava ' + LIE + 'khšâyathiya amiy Margauv hauv Margum hamitriyam akunauš'),
  'l': '1 Frāda by-name, a-Margian; he lied, thus he-said: “I king am in-Margiana.” He Margiana rebellious made.',
  'i': 'One was named Frāda, a Margian. He lied, saying: “I am king in Margiana.” He made Margiana rebel.'},
 {'ln': 52, 'words': W('I Vahyazdâta nâma Pârsa ' + LIE + 'Bardiya amiy hya Kurauš putra hauv Pârsam hamitriyam akunauš'),
  'l': '1 Vahyazdāta by-name, a-Persian; he lied, thus he-said: “I Bardiya am, who of-Cyrus (is) the-son.” He Persia rebellious made.',
  'i': 'One was named Vahyazdāta, a Persian. He lied, saying: “I am Bardiya, son of Cyrus.” He made Persia rebel.'},
 {'ln': 52, 'words': W('I Arakha nâma Arminiya ' + LIE + 'Nabukudracara amiy hya Nabunitahya putra hauv Bâbirum hamitriyam akunauš'),
  'l': '1 Arakha by-name, an-Armenian; he lied, thus he-said: “I Nebuchadnezzar am, who of-Nabonidus (is) the-son.” He Babylon rebellious made.',
  'i': 'One was named Arakha, an Armenian. He lied, saying: “I am Nebuchadnezzar, son of Nabonidus.” He made Babylon rebel.',
  'n': ('Nine names, but Elam’s two rebels are both here: the count of “nine kings” takes in every pretender, '
        'not every land.')},
]
