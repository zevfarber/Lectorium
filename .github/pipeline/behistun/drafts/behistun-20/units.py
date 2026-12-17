# Behistun, Old Persian, §62–64 (col. IV 59–69). Words in King & Thompson's notation, without brackets or hyphens.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lexbase import lex
TITLE = '𐎠𐎼𐏁𐎫𐎠𐎶'
TITLE_READ = 'arštām'
ABOUT = ("Why did Ahuramazda and “the other gods that are” help Darius? Because he was not faithless, not a liar, not an "
         "evil-doer, neither he nor his family; he walked by what is right, did no wrong to weak or strong, rewarded "
         "whoever worked with his house and punished whoever did it harm. Then he tells the future king to show no "
         "friendship to liars and evil-doers. Several words in these lines are worn, and the gaps are marked.")
LEX = lex(*['behistun-%02d' % i for i in range(2, 20)])
LEX.update({
 'aniyâha': [('aniyāha', 'other (nominative plural masculine of aniya-, with the plural ending -āha)')],
 'bagâha': [('baga-', 'god (nominative plural bagāha)')],
 'ha(n)tiy': [('hantiy', 'they are (ah- “be”, 3rd person plural; the rock does not write the n)')],
 'zurakara': [('zūrakara-', 'evil-doer (zūra- “wrong” + -kara “doer”)')],
 'naimaiy': [('naiy', 'not, nor'), ('-maiy', 'my (enclitic)')],
 'upariy': [('upariy', 'over; according to, by (with the accusative)')],
 'ârštâm': [('arštā-', 'rectitude, what is right (accusative arštām)')],
 'upariy…': [('upariy…', 'a verb, end lost: later editors restore upariyāyam “I conducted myself”')],
 'šakaurim': [('škauθi-', 'weak, poor (accusative; King and Thompson read šakaurim)')],
 '…tunuvatam': [('tunuvant-', 'powerful, strong (accusative; the start is worn: King and Thompson thought of “those that praise me”)')],
 'zura': [('zūra-', 'wrong, injustice (accusative zūra)')],
 'hamatakhšatâ': [('hamataxšatā', 'worked together, strove with (ham + taxš- “labor”, 3rd person singular middle imperfect)')],
 'v(i)thiyâ': [('viθiyā', 'for the house, the royal house (locative of viθ-; the rock does not write the i)')],
 'ubartam': [('ubarta-', 'well treated, well rewarded (u- “well” + barta- “borne”)')],
 'abaram': [('abaram', 'I bore, I treated (bar- “bear, carry”, 1st person singular imperfect)')],
 'viyanâsaya': [('viyanāθaya', 'did harm, destroyed (vi + nas-, causative, 3rd person singular imperfect)')],
 'ufrastam': [('ufrasta-', 'well punished (here spelled with s: u- + frasta-)')],
 'aparsam': [('aparsam', 'I punished (pars- “punish, examine”, 1st person singular imperfect)')],
 'hyavâ': [('hya', 'who'), ('-vā', 'or')],
 '…â': [('…ā', 'a lost word: one or two signs, perhaps a form of ah- “be” (King and Thompson)')],
 'ufraštâdiy': [('ufraštā', 'well punished'), ('-diy', 'them (enclitic)')],
})
def W(s):
    return [(w, LEX[w]) for w in s.split()]
TDK = 'thâtiy Dârayavauš khšâyathiya '
UNITS = [
 {'ln': 62, 'p': True, 'words': W(TDK + 'ima tya adam akunavam hamahyâyâ tharda vašnâ Auramazdâha akunavam'),
  'l': 'Declares Darius the-king: this (is) what I did; in-one-and-the-same year by-the-will of-Ahuramazda I-did (it).',
  'i': 'Darius the king declares: This is what I did. In one and the same year, by the will of Ahuramazda, I did it.',
  'n': 'The print has Darayavauš, a misprint for Dârayavauš, corrected here. Part of vašnā is restored.'},
 {'ln': 62, 'words': W('Auramazdâmaiy upastâm abara utâ aniyâha bagâha tyaiy ha(n)tiy'),
  'l': 'Ahuramazda-to-me help brought, and the-other gods who are.',
  'i': 'Ahuramazda brought me help, and the other gods that there are.',
  'n': ('The only place in the inscription where other gods are named beside Ahuramazda, without names. King and '
        'Thompson note that the traces favour aniyāha over aniyā. Parts of aniyāha bagāha are restored.')},
 {'ln': 63, 'p': True, 'words': W(TDK + 'avahyarâdiy Auramazdâ upastâm abara utâ aniyâha bagâha tyaiy ha(n)tiy'),
  'l': 'Declares Darius the-king: for-this-reason Ahuramazda help brought, and the-other gods who are,',
  'i': 'Darius the king declares: This is why Ahuramazda brought me help, and the other gods that there are:',
  'n': 'Parts of avahyarādiy and of tyaiy hantiy are restored.'},
 {'ln': 63, 'words': W('yathâ naiy araika âham naiy draujana âham naiy zurakara âham naiy adam naimaiy taumâ'),
  'l': 'because not faithless I-was, not a-liar I-was, not an-evil-doer I-was, neither I nor-my family.',
  'i': 'because I was not faithless, I was no liar, I was no evil-doer, neither I nor my family.',
  'n': ('yaθā here means “because”. The three nouns name three faces of the Lie: disloyalty, falsehood, wrongdoing. '
        'Parts of araika and of naiy adam naimaiy are restored.')},
 {'ln': 63, 'words': W('upariy ârštâm upariy… naiy šakaurim …tunuvatam zura akunavam'),
  'l': 'By rectitude I-walked; not to-the-weak (nor) to-the-strong wrong I-did.',
  'i': 'I conducted myself by what is right. I did no wrong to the weak or to the powerful.',
  'n': ('Two worn places. The verb after upariy arštām is lost at its end; later editors restore upariyāyam “I conducted '
        'myself”. Before tunuvatam there is room for a division wedge and two signs: later editors read naiy “nor”, '
        'King and Thompson thought of mām stunuvatam, “those who praise me”.')},
 {'ln': 63, 'words': W('martiya hamatakhšatâ manâ v(i)thiyâ avam ubartam abaram hya viyanâsaya ava ufrastam aparsam'),
  'l': 'The-man (who) strove for-my house, him well-treated I-treated; who did-harm, him well-punished I-punished.',
  'i': 'The man who worked for my house I rewarded well; whoever did it harm I punished well.',
  'n': ('The two halves match each other: ubartam abaram, “I treated him as well-treated”, and ufrastam aparsam, '
        '“I punished him as well-punished”. Parts of viθiyā avam, abaram and viyanāθaya are restored.')},
 {'ln': 64, 'p': True, 'words': W(TDK + 'tuvam kâ khšâyathiya hya aparam ahy martiya hya draujana ahatiy hyavâ zurakara … ahatiy'),
  'l': 'Declares Darius the-king: you, whoever, king who hereafter you-will-be, the-man who a-liar shall-be, or-who an-evil-doer … shall-be,',
  'i': 'Darius the king declares: You who shall be king hereafter, the man who is a liar, or who is an evil-doer,',
  'n': ('Between zūrakara and ahatiy there are traces of two signs between the division wedges (King and Thompson). '
        'Parts of kā, hya and zūrakara are restored.')},
 {'ln': 64, 'words': W('avaiy mâ dauštâ …â ufraštâdiy parsâ'),
  'l': 'to-those not a-friend be; well-punished-them punish.',
  'i': 'do not be a friend to them; punish them well.',
  'n': ('One word is lost after dauštā; King and Thompson suggest a form of ah- “be”, so “be not a friend to them”. '
        'ufraštādiy is ufraštā “well punished” with the enclitic -diy “them”.')},
]
