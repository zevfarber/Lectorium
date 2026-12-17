# Behistun, Old Persian, §29–30 (col. II 49–64). Words in King & Thompson's notation, without brackets or hyphens.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lexbase import lex
TITLE = '𐎺𐎢𐎷𐎡𐎿'
TITLE_READ = 'Vaumisa'
ABOUT = ("A second general for Armenia: the Persian Vaumisa. The rebels meet him twice, first at Izatā in Assyria and "
         "then at Autiyāra in Armenia, and twice they are defeated; then he too waits for Darius. The dates show that "
         "the inscription is not strictly in time order: Vaumisa’s first battle came at the end of December 522 BC, "
         "months before Dādarši’s. The formulas of §26–28 return almost word for word.")
LEX = lex('behistun-02', 'behistun-03', 'behistun-04', 'behistun-05', 'behistun-06', 'behistun-07')
LEX.update({
 'Vaumisa': [('Vaumisa-', 'Vaumisa, a Persian general of Darius')],
 'Vaumisam': [('Vaumisam', 'Vaumisa (accusative)')],
 'Izatâ': [('Izalā-', 'a district in Assyria; King and Thompson restore Izatā from the Elamite Izzitu (the middle is lost)')],
 'dahyâuš': [('dahyu-', 'land, district (nominative dahyāuš)')],
 'Athurâyâ': [('Aθurāyā', 'in Assyria (locative of Aθurā-)')],
 'XV': [('15', 'fifteen (a figure on the rock)')],
 'Autiyâra': [('Autiyāra-', 'Autiyāra, a district in Armenia')],
 'jiyamanam': [('jiyamna-', 'the end, the waning (of the month); jiyamnam patiy “at the end”')],
})
def W(s):
    return [(w, LEX[w]) for w in s.split()]
TDK = 'thâtiy Dârayavauš khšâyathiya '
VASNA = 'Auramazdâmaiy upastâm abara vašnâ Auramazdâha kâra hya manâ avam kâram tyam hamitriyam aja vasiy'
VASNA_L = 'Ahuramazda-to-me help brought; by-the-will of-Ahuramazda the-army the mine that army the rebellious struck greatly.'
VASNA_I = 'Ahuramazda brought me help. By the will of Ahuramazda my army utterly defeated that rebel army.'
UNITS = [
 {'ln': 29, 'p': True, 'words': W(TDK + 'pasâva Vaumisa nâma Pârsa manâ ba(n)daka avam adam frâišayam Arminam'),
  'l': 'Declares Darius the-king: afterwards Vaumisa by-name, a-Persian, my bondsman, him I sent to-Armenia.',
  'i': 'Darius the king declares: Then I sent a Persian named Vaumisa, my liegeman, to Armenia.',
  'n': ('“Afterwards” (pasāva, restored here) is the order of telling, not of events: Vaumisa’s first battle '
        '(below) is dated months before Dādarši’s. A Persian commander is now sent to the same rebels.')},
 {'ln': 29, 'words': W('avathâšaiy athaham paraidiy kâra hya hamitriya manâ naiy gaubataiy avam jadiy'),
  'l': 'Thus-to-him I-said: “Go-forth; the-army which rebellious mine not calls-itself, that strike.”',
  'i': 'I said to him: “Go and defeat the rebel army that does not call itself mine.”',
  'n': 'The order given to Dādarši in §26, word for word.'},
 {'ln': 29, 'words': W('pasâva Vaumisa ašiyava yathâ Arminam parârasa pasâva hamitriyâ hagamatâ paraitâ patiš Vaumisam hamaranam cartanaiy'),
  'l': 'Afterwards Vaumisa went. When to-Armenia he-arrived, afterwards the-rebels gathered (and) marched against Vaumisa battle to-make.',
  'i': 'So Vaumisa set out. When he reached Armenia, the rebels gathered and marched out against Vaumisa to give battle.',
  'n': 'Again the words of §26, with Vaumisa’s name in place of Dādarši’s.'},
 {'ln': 29, 'words': W('Izatâ nâmâ dahyâuš Athurâyâ avadâ hamaranam akunava'),
  'l': 'Izatā by-name a-district in-Assyria, there battle they-made.',
  'i': 'At a district in Assyria called Izatā, they fought a battle.',
  'n': ('The first and last signs of the name are visible, with room for two between; King and Thompson restore '
        'it from the Elamite Izzitu, and later readers prefer Izalā. That the battle was in Assyria suggests Vaumisa '
        'met the rebels on his way north.')},
 {'ln': 29, 'words': W(VASNA), 'l': VASNA_L, 'i': VASNA_I, 'n': 'The battle formula again.'},
 {'ln': 29, 'words': W('Anâmakahya mâhyâ XV raucabiš thakatâ âha avathâšâm hamaranam kartam'),
  'l': 'Of-Anamaka in-the-month, 15 days gone were, then by-them battle (was) made.',
  'i': 'It was on the fifteenth day of the month Anamaka that they fought the battle.',
  'n': ('Anāmaka, the tenth month: this battle came at the end of December 522 BC, two weeks after Darius took the '
        'Euphrates crossing at Zāzāna (§19).')},
 {'ln': 30, 'p': True, 'words': W(TDK + 'patiy duvitiyam hamitriyâ hagamatâ paraitâ patiš Vaumisam hamaranam cartanaiy'),
  'l': 'Declares Darius the-king: again a-second-time the-rebels gathered (and) marched against Vaumisa battle to-make.',
  'i': 'Darius the king declares: A second time the rebels gathered and marched out against Vaumisa to give battle.',
  'n': 'As in §27.'},
 {'ln': 30, 'words': W('Autiyâra nâmâ dahyâuš Arminiyaiy avadâ hamaranam akunava'),
  'l': 'Autiyāra by-name a-district in-Armenia, there battle they-made.',
  'i': 'At a district in Armenia called Autiyāra, they fought a battle.',
  'n': ('Here the rock writes Arminiyaiy in full, with the i of mi written out.')},
 {'ln': 30, 'words': W(VASNA), 'l': VASNA_L, 'i': VASNA_I, 'n': 'The same formula.'},
 {'ln': 30, 'words': W('Thuravâharahya mâhyâ jiyamanam patiy avathâšâm hamaranam kartam'),
  'l': 'Of-Θuravahara in-the-month, the-end at, then by-them battle (was) made.',
  'i': 'It was at the end of the month Θuravahara that they fought the battle.',
  'n': ('jiyamnam patiy, “at the waning”, means the last day of the month, here in spring 521 BC. Unlike the other '
        'dates, this one is given without a number.')},
 {'ln': 30, 'words': W('pasâva Vaumisa citâ mâm amânaya Arminiyaiy yâtâ adam arasam Mâdam'),
  'l': 'Afterwards Vaumisa so-long me waited in-Armenia, until I arrived to-Media.',
  'i': 'Then Vaumisa waited for me in Armenia until I came to Media.',
  'n': ('The third general who waits. Two armies now stand in Armenia, one at Kampanda in Media, and the next '
        'section brings Darius himself.')},
]
