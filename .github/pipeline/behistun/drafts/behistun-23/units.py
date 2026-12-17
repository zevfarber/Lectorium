# Behistun, Old Persian, §70 (col. IV 88–92). Words in King & Thompson's notation, without brackets or hyphens.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lexbase import lex
TITLE = '𐎮𐎡𐎱𐎡𐎶'
TITLE_READ = 'dipim'
ABOUT = ("The last paragraph of the main inscription is about the inscription itself: Darius says that by the will of "
         "Ahuramazda he made this writing, set it up, and sent it out among the lands. The rock is badly worn here, and "
         "about half the words are lost; they are shown as gaps (…) and are silent in the audio. The notes "
         "give the fuller sense that later scholars recovered with the help of the Elamite version. "
         "Column V: some years later a fifth column was added, in Old Persian only, telling of two more campaigns, "
         "against a new rebel in Elam and against the Scythians (their captured leader, Skunxa, was then added to the "
         "relief). That column is even more broken, with long runs of lost text, and is not included here.")
LEX = lex(*['behistun-%02d' % i for i in range(2, 23)])
LEX.update({
 'iyam': [('iyam', 'this (nominative feminine of ima-)')],
 'dipi…': [('dipi-', 'inscription, writing; the end of the word is lost')],
 '…tišam': [('…tišam', 'a worn word: only its end survives')],
 'a…a…t…': [('a…a…t…', 'scattered signs of a worn word')],
 'avastâyam': [('avastāyam', 'I set up, I placed (ava + stā- “stand”, causative, 1st person singular; partly restored)')],
 '…âkhar…': [('…āxar…', 'a worn word: only a few signs survive')],
 'iya': [('iya', 'this (King and Thompson: probably a by-form of iyam)')],
 'dipi…nam': [('dipi…nam', 'a worn word that begins like dipi- “inscription”')],
 'athahavaja': [('athahavaja', 'a word as King and Thompson read it from worn signs; its meaning is unclear')],
 '…iš…': [('…iš…', 'scattered signs of a worn word')],
 'yâdâ': [('…yādā', 'the end of a worn word, partly restored')],
 '…i…i…â…taiy': [('…taiy', 'scattered signs of a worn word or words')],
 '…ya': [('…ya', 'a worn word: only its last sign survives')],
 '…i…iyâ': [('…iyā', 'scattered signs of a worn word')],
 'mâm': [('mām', 'me (accusative of adam “I”)')],
 'dipi…ima': [('dipi…ima', 'a worn word that begins like dipi- “inscription”')],
 '…avatâ': [('…avatā', 'a worn word: only its end survives')],
 '…ara': [('…ara', 'a worn word: only its end survives')],
 'hama': [('hama-', 'all, the whole; together')],
 'amakhamatâ': [('amaxamatā', 'a worn verb as King and Thompson read it; their English ends “… us altogether”')],
 '…': [('…', 'lost words: the rock is worn here')],
})
def W(s):
    return [(w, LEX[w]) for w in s.split()]
TDK = 'thâtiy Dârayavauš khšâyathiya '
UNITS = [
 {'ln': 70, 'p': True, 'words': W(TDK + 'vašnâ Auramazdâha iyam dipi… tyâm akunavam'),
  'l': 'Declares Darius the-king: by-the-will of-Ahuramazda this inscription … which I made.',
  'i': 'Darius the king declares: By the will of Ahuramazda, this inscription … which I made …',
  'n': ('Later editors, using the better-kept Elamite version, understand this paragraph as Darius telling how the '
        'text was made: written “in another way, in Aryan” (that is, in Old Persian), on clay tablets and on parchment, '
        'read out before him, and sent to every land. Some take it to mean that the Old Persian script itself was new. '
        'Parts of Auramazdāha, iyam and tyām are restored.')},
 {'ln': 70, 'words': W('…tišam a…a…t… avastâyam'),
  'l': '… … I-set-up(?).',
  'i': '… I set it up.',
  'n': 'Only scattered signs survive before avastāyam, itself partly restored.'},
 {'ln': 70, 'words': W('…âkhar… niyapišam iya dipi…nam athahavaja …iš… yâdâ'),
  'l': '… I-wrote. This inscription … …',
  'i': '… I wrote. This inscription …',
  'n': ('King and Thompson’s English: “… have I written. This inscription … and …”. Part of niyapišam is restored. '
        'athahavaja is their reading of worn signs, and its sense is unclear.')},
 {'ln': 70, 'words': W('…m utâ …i…i…â…taiy …ya …i…iyâ mâm'),
  'l': '… and … … … me.',
  'i': '… and … me …',
  'n': 'Only scattered signs survive in this line. Part of mām is restored.'},
 {'ln': 70, 'words': W('pasâva ima dipi…ima …avatâ … a(n)tar dahyâva …ara hama amakhamatâ'),
  'l': 'Afterwards this inscription … … among the-lands … all … .',
  'i': 'Afterwards this inscription … in the lands … all together.',
  'n': ('King and Thompson’s English: “… the inscription … in the provinces … us altogether.” Later editors read that '
        'Darius sent the text out into all the lands, and the people worked on it together. Here the main inscription '
        'ends. Column V, added later and badly broken, is not included (see the introduction).')},
]
