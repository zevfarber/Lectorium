# Behistun, Old Persian, §68–69 (col. IV 80–88). Words in King & Thompson's notation, without brackets or hyphens.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lexbase import lex
TITLE = '𐎠𐎵𐎢𐏁𐎡𐎹𐎠'
TITLE_READ = 'anušiyā'
ABOUT = ("Darius names the six Persian nobles who were with him when he killed Gaumāta: Vindafarnā, Utāna, Gaubaruva, "
         "Vidarna, Bagabuxša and Ardumaniš. Herodotus tells the same story of seven conspirators and knows five of the "
         "six names (Intaphernes, Otanes, Gobryas, Hydarnes, Megabyzus). Then the future king is told to look after "
         "these men’s families; the end of that sentence is worn. Here the Old Persian narrative of column IV stops; "
         "the last paragraph (§70), about the making of the inscription, is badly damaged and is not included yet.")
LEX = lex(*['behistun-%02d' % i for i in range(2, 22)])
LEX.update({
 'yâthâ': [('yātā', 'when (King and Thompson print yâthâ)')],
 'hamatakhšatâ': [('hamataxšatā', 'worked together, strove (ham + taxš- “labor”, 3rd person middle imperfect)')],
 'Vâyaspârahyâ': [('Vāyaspāra-', 'of Vāyaspāra (genitive): Vindafarnā’s father')],
 'Utâna': [('Utāna-', 'Utāna, Greek Otanes (King and Thompson’s restoration, from the Elamite Huttana)')],
 'Thukhrahyâ': [('Θuxra-', 'of Θuxra (genitive): Utāna’s father')],
 'Gaubaruva': [('Gaubaruva-', 'Gaubaruva, Greek Gobryas')],
 'Marduniyahya': [('Marduniya-', 'of Marduniya (genitive): Gaubaruva’s father; Gaubaruva’s son Mardonios bore the same name')],
 'Vidarna': [('Vidarna-', 'Vidarna, Greek Hydarnes')],
 'Bagâbignahyâ': [('Bagābigna-', 'of Bagābigna (genitive): Vidarna’s father')],
 'Bagabukhša': [('Bagabuxša-', 'Bagabuxša, Greek Megabyzus')],
 'Daduhyahyâ': [('Dātuvahya-', 'of Dātuvahya (genitive; King and Thompson read Daduhya): Bagabuxša’s father')],
 'Ardumaniš': [('Ardumaniš', 'Ardumaniš, the one name Herodotus does not have (his seventh man is Aspathines)')],
 'Vahaukahya': [('Vahauka-', 'of Vahauka (genitive): Ardumaniš’s father')],
 'imišâm': [('imaišām', 'of these (genitive plural of ima-; King and Thompson print imišâm)')],
 'u…': [('u…', 'a word mostly lost: later editors restore ubartām “well cared for”')],
 '…a…': [('…a…', 'a worn word: one sign, a, survives')],
})
def W(s):
    return [(w, LEX[w]) for w in s.split()]
TDK = 'thâtiy Dârayavauš khšâyathiya '
UNITS = [
 {'ln': 68, 'p': True, 'words': W(TDK + 'imaiy martiyâ tyaiy adakaiy avadâ âha(n)tâ yâthâ adam Gaumâtam tyam Magum avâjanam hya Bardiya agaubatâ'),
  'l': 'Declares Darius the-king: these (are) the-men who at-that-time there were when I Gaumāta the Magian killed, who Bardiya called-himself.',
  'i': 'Darius the king declares: These are the men who were with me when I killed Gaumāta the Magian, who called himself Bardiya.',
  'n': 'The killing itself was told in §13 (column I). Parts of Dārayavauš, āhantā and agaubatā are restored.'},
 {'ln': 68, 'words': W('adakaiy imaiy martiyâ hamatakhšatâ anušiyâ manâ'),
  'l': 'At-that-time these men strove (as) followers of-mine.',
  'i': 'At that time these men worked with me as my followers.',
  'n': 'Part of adakaiy is restored.'},
 {'ln': 68, 'words': W('Vi(n)dafranâ nâma Vâyaspârahyâ putra Pârsa'),
  'l': 'Vindafranā by-name, of-Vāyaspāra son, a-Persian.',
  'i': 'Vindafranā, son of Vāyaspāra, a Persian;',
  'n': 'The general who took Babylon in §50. Parts of nāma and of his father’s name are restored.'},
 {'ln': 68, 'words': W('Utâna nâma Thukhrahyâ putra Pârsa'),
  'l': 'Utāna by-name, of-Θuxra son, a-Persian.',
  'i': 'Utāna, son of Θuxra, a Persian;',
  'n': ('King and Thompson restore Utāna from the Elamite version’s Huttana, noting that the gap on the rock is hardly '
        'large enough for it. He is Herodotus’s Otanes, who first suspected the false Smerdis.')},
 {'ln': 68, 'words': W('Gaubaruva nâma Marduniyahya putra Pârsa'),
  'l': 'Gaubaruva by-name, of-Marduniya son, a-Persian.',
  'i': 'Gaubaruva, son of Marduniya, a Persian;',
  'n': 'Greek Gobryas, Darius’s father-in-law. Parts of Gaubaruva and of the second putra are restored.'},
 {'ln': 68, 'words': W('Vidarna nâma Bagâbignahyâ putra Pârsa'),
  'l': 'Vidarna by-name, of-Bagābigna son, a-Persian.',
  'i': 'Vidarna, son of Bagābigna, a Persian;',
  'n': 'Greek Hydarnes. Parts of the names are restored.'},
 {'ln': 68, 'words': W('Bagabukhša nâma Daduhyahyâ putra Pârsa'),
  'l': 'Bagabuxša by-name, of-Dātuvahya son, a-Persian.',
  'i': 'Bagabuxša, son of Dātuvahya, a Persian;',
  'n': 'Greek Megabyzus. Parts of the names are restored.'},
 {'ln': 68, 'words': W('Ardumaniš nâma Vahaukahya putra Pârsa'),
  'l': 'Ardumaniš by-name, of-Vahauka son, a-Persian.',
  'i': 'Ardumaniš, son of Vahauka, a Persian.',
  'n': ('Herodotus’s seventh conspirator is Aspathines, not Ardumaniš; the Old Persian list is the older witness. '
        'Parts of the names are restored.')},
 {'ln': 69, 'p': True, 'words': W(TDK + 'tuvam kâ khšâyathiya hya aparam ahy tyâm imišâm martiya u… imâm …a… paribarâ'),
  'l': 'Declares Darius the-king: you, whoever, king who hereafter you-will-be, that (family?) of-these men … this … protect.',
  'i': 'Darius the king declares: You who shall be king hereafter, take good care of the families of these men.',
  'n': ('The second half of this sentence is worn (the start of line 88 and two words after imām). King and Thompson '
        'translate only “preserve these men”; later editors, with the other versions, read imaišām martiyānām taumām '
        'ubartām paribarā, “take good care of the family of these men”, and the idiomatic line follows them.')},
]
