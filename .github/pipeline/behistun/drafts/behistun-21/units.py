# Behistun, Old Persian, §65–67 (col. IV 69–80). Words in King & Thompson's notation, without brackets or hyphens.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lexbase import lex
TITLE = '𐎱𐎫𐎡𐎣𐎼𐎠'
TITLE_READ = 'patikarā'
ABOUT = ("A blessing and a curse for whoever comes to the rock and sees “this inscription or these sculptures”: the relief "
         "of Darius and the captive kings above the text. Whoever keeps them unharmed, as long as he has strength and "
         "his family lasts, will have Ahuramazda as a friend; whoever destroys them will be struck down. The monument "
         "speaks of itself here, words and pictures together.")
LEX = lex(*['behistun-%02d' % i for i in range(2, 21)])
LEX.update({
 'vainâhy': [('vaināhy', 'you see (vain- “see”, subjunctive 2nd person singular)')],
 'niyapišam': [('niyapaišam', 'I wrote, I inscribed (ni + pis- “write, paint”, 1st person singular imperfect)')],
 'imaivâ': [('imā', 'these'), ('-vā', 'or')],
 'patikarâ': [('patikara-', 'image, sculpture (accusative plural patikarā): the reliefs on the rock')],
 'visanâhy': [('visanāhy', 'you destroy (subjunctive 2nd person singular; King and Thompson read visanâhy, later editors vikanāhy)')],
 'yâvâ': [('yāvā', 'as long as')],
 'datas': [('datas', 'a doubtful word, both its signs uncertain on the rock (King and Thompson); later editors read ūtava “strong, able”')],
 'avathâštâ': [('avaθā', 'so, thus, with an enclitic: King and Thompson read avathâštâ, later editors avaθādiš “so … them”')],
 'paribarâ': [('paribarā', 'protect! preserve! (pari + bar- “carry”, imperative singular)')],
 'naiydiš': [('naiy', 'not'), ('-diš', 'them (enclitic)')],
 'paribarâhadiš': [('paribarāhy', 'you protect (subjunctive 2nd person singular)'), ('-diš', 'them (enclitic)')],
 'kunavâhy': [('kunavāhy', 'you do (kar- “do, make”, subjunctive 2nd person singular)')],
 'avataiy': [('ava', 'that'), ('-taiy', 'for you (enclitic)')],
 '…m': [('…m', 'a word lost but for its last sign: later editors restore ucāram “successful”')],
 'kunutuv': [('kunautuv', 'may he make (kar- “make”, imperative 3rd person singular)')],
 'visanâhadiš': [('visanāhy', 'you destroy (subjunctive 2nd person singular)'), ('-diš', 'them (enclitic)')],
 'paribarâhy': [('paribarāhy', 'you protect (pari + bar-, subjunctive 2nd person singular)')],
 'Auramazdâtaiy': [('Auramazdā', 'Ahuramazda'), ('-taiy', 'to you (enclitic)')],
 'nika(n)tuv': [('nikantuv', 'may he destroy, may he dig out (ni + kan- “dig”, imperative 3rd person singular; the rock does not write the n)')],
})
def W(s):
    return [(w, LEX[w]) for w in s.split()]
TDK = 'thâtiy Dârayavauš khšâyathiya '
UNITS = [
 {'ln': 65, 'p': True, 'words': W(TDK + 'tuvam kâ hya aparam imâm dipim vainâhy tyâm adam niyapišam imaivâ patikarâ'),
  'l': 'Declares Darius the-king: you, whoever, who hereafter this inscription will-see which I inscribed, or-these sculptures,',
  'i': 'Darius the king declares: You who shall see hereafter this inscription that I have written, or these sculptures,',
  'n': ('patikarā, “images”, are the reliefs above the text: Darius, his foot on Gaumāta, the captive kings, and '
        'Ahuramazda in the winged disc. Parts of tuvam, niyapišam and imaivā are restored.')},
 {'ln': 65, 'words': W('mâtya visanâhy yâvâ datas ahy avathâštâ paribarâ'),
  'l': 'lest you-destroy (them); as-long-as strong(?) you-are, so-them protect.',
  'i': 'do not destroy them; as long as you have strength, take care of them.',
  'n': ('King and Thompson mark both halves of datas (split da-|tas across the line) as doubtful: one sign is nearly '
        'erased. Later editors read yāvā ūtava ahiy, “as long as you are able”. Part of paribarā is restored.')},
 {'ln': 66, 'p': True, 'words': W(TDK + 'yadiy imâm dipim vainâhy imaivâ patikarâ naiydiš visanâhy utâtaiy yâvâ taumâ ahatiy paribarâhadiš'),
  'l': 'Declares Darius the-king: if this inscription you-see or-these sculptures, (and) not-them you-destroy, and-for-you as-long-as family shall-be you-protect-them,',
  'i': 'Darius the king declares: If you see this inscription or these sculptures and do not destroy them, but take care of them as long as your family lasts,',
  'n': 'Parts of yadiy, dipim, vaināhy and ahatiy are restored.'},
 {'ln': 66, 'words': W('Auramazdâ thuvâm dauštâ biyâ utâtaiy taumâ vasiy biyâ utâ dra(n)gam jivâ'),
  'l': 'Ahuramazda (to) you a-friend may-he-be, and-your family great may-it-be, and long live!',
  'i': 'may Ahuramazda be your friend, may your family be large, and may you live long!',
  'n': ('The print has biya, a misprint for biyâ “may (it) be”, corrected here (their cuneiform has the final a). '
        'The blessing of §60 again. Parts of taumā and biyā are restored.')},
 {'ln': 66, 'words': W('utâ tya kunavâhy avataiy Auramazdâ …m kunutuv'),
  'l': 'And what you-do, that-for-you Ahuramazda … may-he-make.',
  'i': 'And whatever you do, may Ahuramazda make it … for you.',
  'n': ('A word is worn away before kunautuv; King and Thompson give its traces but no reading. '
        'Later editors restore ucāram, “may he make it succeed”.')},
 {'ln': 67, 'p': True, 'words': W(TDK + 'yadiy imâm dipim imaivâ patikarâ vainâhy visanâhadiš utâtaiy yâvâ taumâ ahatiy naiydiš paribarâhy'),
  'l': 'Declares Darius the-king: if this inscription or-these sculptures you-see, (and) you-destroy-them, and-for-you as-long-as family shall-be not-them you-protect,',
  'i': 'Darius the king declares: If you see this inscription or these sculptures and destroy them, and do not take care of them as long as your family lasts,',
  'n': 'The curse mirrors the blessing. Parts of imām, taumā, ahatiy and naiydiš are restored.'},
 {'ln': 67, 'words': W('Auramazdâtaiy jatâ biyâ utâtaiy taumâ mâ biyâ utâ tya kunavâhy avataiy Auramazdâ nika(n)tuv'),
  'l': 'Ahuramazda-to-you a-smiter may-he-be, and-your family not may-it-be, and what you-do, that-for-you Ahuramazda may-he-destroy.',
  'i': 'may Ahuramazda strike you down, may you have no family, and whatever you do, may Ahuramazda tear it down.',
  'n': ('nikantuv, “may he dig out, tear down”: the verb kan- is “dig”, used of demolishing buildings. Parts of '
        'taumā mā biyā are restored.')},
]
