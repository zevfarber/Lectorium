# Behistun, Old Persian, §53–55 (col. IV 31–40). Words in King & Thompson's notation, without brackets or hyphens.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lexbase import lex
TITLE = '𐎭𐎼𐎢𐎥'
TITLE_READ = 'drauga'
ABOUT = ("The war story is over, and Darius explains it. The lands rebelled because of drauga, “the Lie”: in the "
         "religion of Ahuramazda the Lie is a power of its own, the opposite of arta, truth and right order. The rebels "
         "were liars who misled the people, and Ahuramazda gave them into Darius’s hand. Then, for the first time, the "
         "inscription turns to its reader: a future king who must guard himself against the Lie.")
LEX = lex(*['behistun-%02d' % i for i in range(2, 17)])
LEX.update({
 'imaiy': [('imaiy', 'these (nominative plural masculine of ima- “this”)')],
 'diš': [('-diš', 'them (enclitic accusative plural)')],
 'adurujiyaša': [('adurujiyaša', 'they lied to, deceived (duruj- “lie”, a rare past form, 3rd person plural)')],
 'dastayâ': [('dastayā', 'in the hand (locative of dasta- “hand”)')],
 'kâma': [('kāma-', 'wish, desire, will')],
 'tuvam': [('tuvam', 'you (nominative singular)')],
 'kâ': [('kā', 'a particle that generalizes: tuvam kā “you, whoever you are”')],
 'aparam': [('aparam', 'later, hereafter (adverb)')],
 'ahy': [('ahiy', 'you are, you will be (ah- “be”, 2nd person singular; the rock writes a-h-y)')],
 'draugâ': [('draugā', 'from the Lie (ablative of drauga-)')],
 'daršam': [('daršam', 'strongly, very much')],
 'patipayauvâ': [('patipayauvā', 'guard yourself! (pati + pā- “protect”, imperative middle)')],
 'draujana': [('draujana-', 'liar, follower of the Lie (from duruj- “lie”)')],
 'ahatiy': [('ahatiy', 'may be, shall be (ah- “be”, subjunctive 3rd person singular)')],
 'ufraštam': [('ufrašta-', 'well punished (u- “well” + frašta- “punished”)')],
 'parsâ': [('parsā', 'punish! (pars- “punish, examine”, imperative singular)')],
 'maniyâhy': [('maniyāhy', 'you think, you should think (man- “think”, subjunctive 2nd person singular)')],
 'dahyâušmaiy': [('dahyāuš', 'land, country'), ('-maiy', 'my (enclitic)')],
 'duruvâ': [('duruva-', 'firm, sound, secure')],
})
def W(s):
    return [(w, LEX[w]) for w in s.split()]
TDK = 'thâtiy Dârayavauš khšâyathiya '
UNITS = [
 {'ln': 53, 'p': True, 'words': W(TDK + 'imaiy IX khšâyathiyâ adam agarbâyam a(n)tar imâ hamaranâ'),
  'l': 'Declares Darius the-king: these 9 kings I seized within these battles.',
  'i': 'Darius the king declares: These nine kings I took captive in these battles.',
  'n': 'Part of adam is restored.'},
 {'ln': 54, 'p': True, 'words': W(TDK + 'dahyâva imâ tyâ hamitriyâ abava'),
  'l': 'Declares Darius the-king: the-lands these which rebellious became,',
  'i': 'Darius the king declares: As for these lands that rebelled,',
  'n': 'The sentence begins with its topic, “these lands”, and then starts again: “the Lie made them rebel”.'},
 {'ln': 54, 'words': W('drauga diš hamitriyâ akunauš tya imaiy kâram adurujiyaša'),
  'l': 'the-Lie them rebellious made, so-that these the-people deceived.',
  'i': 'it was the Lie that made them rebel, so that these men deceived the people.',
  'n': ('drauga, the Lie, is the subject: a power, not just a falsehood. adurujiyaša, “they deceived”, is a rare verb '
        'form; King and Thompson translate “so that they deceived the people”. Part of the line is restored.')},
 {'ln': 54, 'words': W('pasâva diš Auramazdâ manâ dastayâ akunauš yathâ mâm kâma avathâ diš akunavam'),
  'l': 'Afterwards them Ahuramazda in-my hand made; as (was) my wish, so them I-treated.',
  'i': 'Then Ahuramazda put them into my hand, and I dealt with them as I wished.',
  'n': ('yaθā mām kāma, “as (it was) my wish”: mām “me” with kāma “desire” is an Old Persian idiom. avaθā diš akunavam, '
        '“so I did them”, is K&T’s reading of a broken end; the treatment of the rebels was told in columns II–III. '
        'Part of the name Auramazdā is restored.')},
 {'ln': 55, 'p': True, 'words': W(TDK + 'tuvam kâ khšâyathiya hya aparam ahy hacâ draugâ daršam patipayauvâ'),
  'l': 'Declares Darius the-king: you, whoever, king who hereafter you-will-be, from the-Lie strongly guard-yourself.',
  'i': 'Darius the king declares: You who shall be king hereafter, guard yourself well against the Lie.',
  'n': ('The first of the addresses to a future reader that fill the rest of column IV. tuvam kā, “you, whoever you are”, '
        'opens each of them. Part of khšāyaθiya hya is restored.')},
 {'ln': 55, 'words': W('martiya hya draujana ahatiy avam ufraštam parsâ'),
  'l': 'A-man who a-liar shall-be, him well-punished punish.',
  'i': 'The man who is a follower of the Lie, punish him well.',
  'n': ('ufraštam parsā, “punish (him so that he is) well punished”: the adjective repeats the verb for force. Part of '
        'martiya hya draujana is restored.')},
 {'ln': 55, 'words': W('yadiy avathâ maniyâhy dahyâušmaiy duruvâ ahatiy'),
  'l': 'If thus you-think: “my-land secure may-it-be”,',
  'i': 'if you think, “May my country be secure.”',
  'n': ('The quoted thought is the king’s own wish: “If you want your land to be safe, (then do this).” Part of '
        'maniyāhy is restored.')},
]
