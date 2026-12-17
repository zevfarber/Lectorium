# Behistun, Old Persian, §56–58 (col. IV 40–50). Words in King & Thompson's notation, without brackets or hyphens.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lexbase import lex
TITLE = '𐏃𐏁𐎡𐎹𐎶'
TITLE_READ = 'hašiyam'
ABOUT = ("Darius insists that his account is true. He has done all of it in one year; the reader must believe it and not "
         "call it a lie. He swears by Ahuramazda, and adds that he has left out much else he did, so that his deeds would "
         "not seem too many to believe. Here the inscription talks about itself as a written text, a dipi-, a word Old "
         "Persian took over from Elamite.")
LEX = lex(*['behistun-%02d' % i for i in range(2, 18)])
LEX.update({
 'imâm': [('imām', 'this (accusative feminine of ima-)')],
 'dipim': [('dipi-', 'inscription, writing (accusative dipim; a loanword from Elamite tippi)')],
 'patiparsâhy': [('patiparsāhy', 'you read (pati + pars- “examine, read”, subjunctive 2nd person singular)')],
 'varnavatâm': [('varnavatām', 'let it convince, let it be believed (var- “convince”, imperative 3rd person middle)')],
 'thuvâm': [('θuvām', 'you (accusative singular)')],
 'mâtya': [('mātya', 'lest, so that … not')],
 'durujiyâhy': [('durujiyāhy', 'you call it a lie, you think it false (duruj- “lie”, subjunctive 2nd person singular)')],
 '…rtaiyiya': [('…rtaiyiya', 'a verb, start lost: King and Thompson translate “I call to witness”; later editors read (ragam) vartaiyaiy “I swear (by)”')],
 'hašiyam': [('hašiya-', 'true, real (neuter hašiyam)')],
 'durukhtam': [('duruxta-', 'lied, false (past participle of duruj- “lie”)')],
 'apimaiy': [('apiy', 'also, besides'), ('-maiy', 'by me (enclitic)')],
 'aniyašciy': [('aniya-', 'other'), ('-ciy', 'also, even: aniyašciy “much else”')],
 'astiy': [('astiy', 'is (ah- “be”, 3rd person singular)')],
 'ahyâyâ': [('ahyāyā', 'in this (locative feminine of ima- “this”)')],
 'dipiyâ': [('dipiyā', 'in the inscription (locative of dipi-)')],
 'nipištam': [('nipišta-', 'written, inscribed (past participle of ni + pis- “write, paint”)')],
 'patiparsâtiy': [('patiparsātiy', 'will read (pati + pars-, subjunctive 3rd person singular)')],
 'paruv': [('paruv', 'much, too much')],
 'thadutiy': [('θadutiy', 'may seem (θad-, subjunctive 3rd person singular; King and Thompson’s restoration)')],
 'naiš…im': [('naiy', 'not'), ('-šim', 'him (enclitic); traces of two signs stand between')],
 'varnavâtaiy': [('varnavātaiy', 'may convince, may be believed (var-, subjunctive 3rd person middle)')],
 'maniyâtiy': [('maniyātiy', 'may think, should think (man-, subjunctive 3rd person singular)')],
})
def W(s):
    return [(w, LEX[w]) for w in s.split()]
TDK = 'thâtiy Dârayavauš khšâyathiya '
UNITS = [
 {'ln': 56, 'p': True, 'words': W(TDK + 'ima tya adam akunavam vašnâ Auramazdâha hamahyâyâ tharda akunavam'),
  'l': 'Declares Darius the-king: this (is) what I did; by-the-will of-Ahuramazda in-one-and-the-same year I-did (it).',
  'i': 'Darius the king declares: This is what I did. By the will of Ahuramazda I did it all in one and the same year.',
  'n': 'The claim of §52 again. Part of hamahyāyā is restored.'},
 {'ln': 56, 'words': W('tuvam kâ hya aparam imâm dipim patiparsâhy tya manâ kartam varnavatâm thuvâm mâtya durujiyâhy'),
  'l': 'You, whoever, who hereafter this inscription will-read, what by-me (was) done let-it-convince you; lest you-call-it-a-lie.',
  'i': 'You who shall read this inscription hereafter, let what I have done convince you. Do not think it a lie.',
  'n': ('dipi-, “inscription”, came into Old Persian from Elamite tippi, itself from Sumerian dub “tablet”. '
        'Part of dipim and of durujiyāhy is restored.')},
 {'ln': 57, 'p': True, 'words': W(TDK + 'Auramazdâ …rtaiyiya yathâ ima hašiyam naiy durukhtam adam akunavam hamahyâyâ tharda'),
  'l': 'Declares Darius the-king: Ahuramazda … (I swear?), that this true, not false, I did in-one-and-the-same year.',
  'i': 'Darius the king declares: I call Ahuramazda to witness that this is true, not lies: I did it all in one and the same year.',
  'n': ('A gap of four or five signs breaks the oath. King and Thompson translate “I call Ahuramazda to witness”; '
        'later editors read Auramazdāha ragam vartaiyaiy, “I swear by Ahuramazda”. Part of the name and of '
        'akunavam hamahyāyā is restored.')},
 {'ln': 58, 'p': True, 'words': W(TDK + 'vašnâ Auramazdâha apimaiy aniyašciy vasiy astiy kartam ava ahyâyâ dipiyâ naiy nipištam'),
  'l': 'Declares Darius the-king: by-the-will of-Ahuramazda also-by-me other-things much is done; that in-this inscription not (is) written.',
  'i': 'Darius the king declares: By the will of Ahuramazda I did much else besides, which is not written in this inscription.',
  'n': 'Parts of Auramazdāha, apimaiy and dipiyā are restored.'},
 {'ln': 58, 'words': W('avahyarâdiy naiy nipištam mâtya hya aparam imâm dipim patiparsâtiy avahyâ paruv thadutiy tya manâ kartam naiš…im varnavâtaiy durukhtam maniyâtiy'),
  'l': 'For-that-reason not (is it) written, lest (he) who hereafter this inscription reads, to-him too-much seem what by-me (was) done; not-him (will) it-convince; false he-(will)-think (it).',
  'i': 'It is not written for this reason: so that whoever reads this inscription hereafter will not find what I have done too much, and be unconvinced, and think it a lie.',
  'n': ('A modest-sounding boast: he did more than he wrote, so as not to be disbelieved. Two worn signs stand inside '
        'naiš…im; later editors read naišim ima “this … not … him”. Parts of mātya hya aparam and θadutiy tya are '
        'restored.')},
]
