# Behistun, Old Persian, §59–61 (col. IV 50–59). Words in King & Thompson's notation, without brackets or hyphens.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lexbase import lex
TITLE = '𐏃𐎯𐎢𐎥𐎠𐎶'
TITLE_READ = 'handugām'
ABOUT = ("Darius compares himself with the kings before him: none of them did so much in a year. Then he asks the reader "
         "to make his record known. Whoever tells it to the people will have Ahuramazda as a friend, a large family and a "
         "long life; whoever hides it will be struck down by Ahuramazda and left without descendants. The blessing and "
         "the curse are built as exact mirror images.")
LEX = lex(*['behistun-%02d' % i for i in range(2, 19)])
LEX.update({
 'paruvâ': [('paruva-', 'former, earlier (nominative plural paruvā)')],
 'avaišâm': [('avaišām', 'of them, by them (genitive plural of ava- “that”)')],
 'avâ': [('avā', 'so much (King and Thompson: “the reading avâ is certain”)')],
 'nuram': [('nūram', 'now')],
 'sa…d': [('sa…d', 'a worn word: only the first and last signs survive')],
 '…âdiy': [('…ādiy', 'a worn word: only its end survives')],
 'mâ': [('mā', 'not (with commands and wishes: “do not”, “may … not”)')],
 'apagaudaya': [('apagaudaya', 'hide! conceal! (apa + gaud- “hide”, imperative singular)')],
 'ha(n)dugâm': [('handugā-', 'record, proclamation (accusative handugām; the rock does not write the n)')],
 'apagaudayâhy': [('apagaudayāhy', 'you hide, you conceal (apa + gaud-, subjunctive 2nd person singular)')],
 'thâhy': [('θāhy', 'you tell, you proclaim (θah- “say”, subjunctive 2nd person singular)')],
 'dauštâ': [('dauštar-', 'friend (nominative dauštā)')],
 'biyâ': [('biyā', 'may (he) be (bav- “be, become”, optative 3rd person singular)')],
 'utâtaiy': [('utā', 'and'), ('-taiy', 'to you, your (enclitic)')],
 'taumâ': [('taumā-', 'family, stock, descendants')],
 'dra(n)gam': [('dargam', 'long (adverb; King and Thompson read dra(n)gam)')],
 'jivâ': [('jīvā', 'live! (jīv- “live”, imperative singular)')],
 'Auramazdâtay': [('Auramazdā', 'Ahuramazda'), ('-taiy', 'to you (enclitic; written here t-y, without the i)')],
 'jatâ': [('jantar-', 'smiter, destroyer (nominative jatā; agent noun of jan- “strike”)')],
})
def W(s):
    return [(w, LEX[w]) for w in s.split()]
TDK = 'thâtiy Dârayavauš khšâyathiya '
UNITS = [
 {'ln': 59, 'p': True, 'words': W(TDK + 'tyaiy paruvâ khšâyathiyâ yâtâ âha'),
  'l': 'Declares Darius the-king: those former kings, as-long-as they-were,',
  'i': 'Darius the king declares: The kings who were before me, as long as they lived,',
  'n': 'Part of khšāyaθiyā yātā is restored.'},
 {'ln': 59, 'words': W('avaišâm avâ naiy astiy kartam yathâ manâ vašnâ Auramazdâha hamahyâyâ tharda kartam'),
  'l': 'by-them so-much not is done as by-me by-the-will of-Ahuramazda in-one-and-the-same year (was) done.',
  'i': 'did not do as much as I did by the will of Ahuramazda in one single year.',
  'n': ('King and Thompson note that the rock has θarda kartam, “done in the year”, here, and not the duvartam of '
        'earlier copies. Part of vašnā is restored.')},
 {'ln': 60, 'p': True, 'words': W(TDK + 'nuram thuvâm varnavatâm tya manâ kartam'),
  'l': 'Declares Darius the-king: now you let-it-convince, what by-me (was) done.',
  'i': 'Darius the king declares: Now let what I have done convince you.',
  'n': 'Part of xšāyaθiya is restored.'},
 {'ln': 60, 'words': W('avathâ sa…d …âdiy mâ apagaudaya'),
  'l': 'Thus … … do-not hide (it).',
  'i': 'So … do not hide it.',
  'n': ('Two words are worn away here. King and Thompson leave them untranslated: “so … conceal thou not”. '
        'The sense is clear from what follows: make the record known.')},
 {'ln': 60, 'words': W('yadiy imâm ha(n)dugâm naiy apagaudayâhy kârahyâ thâhy'),
  'l': 'If this record not you-hide, to-the-people (if) you-tell (it),',
  'i': 'If you do not hide this record but tell it to the people,',
  'n': ('handugā-, “record, proclamation”, is the account as something to be announced aloud, as dipi- is the account '
        'as writing. Part of apagaudayāhy is restored.')},
 {'ln': 60, 'words': W('Auramazdâ thuvâm dauštâ biyâ utâtaiy taumâ vasiy biyâ utâ dra(n)gam jivâ'),
  'l': 'Ahuramazda (to) you a-friend may-he-be, and-your family great may-it-be, and long live!',
  'i': 'may Ahuramazda be your friend, may your family be large, and may you live long!',
  'n': 'Part of utātaiy is restored.'},
 {'ln': 61, 'p': True, 'words': W(TDK + 'yadiy imâm ha(n)dugâm apagaudayâhy naiy thâhy kârahyâ'),
  'l': 'Declares Darius the-king: if this record you-hide, not you-tell (it) to-the-people,',
  'i': 'Darius the king declares: If you hide this record and do not tell it to the people,',
  'n': 'The curse repeats the blessing word for word, turned round. Parts of xšāyaθiya and kārahyā are restored.'},
 {'ln': 61, 'words': W('Auramazdâtay jatâ biyâ utâtaiy taumâ mâ biyâ'),
  'l': 'Ahuramazda-to-you a-smiter may-he-be, and-your family not may-it-be.',
  'i': 'may Ahuramazda strike you down, and may you have no family.',
  'n': ('jatā here is the agent noun “smiter”, not the order “strike!” of the battle reports. King and Thompson’s '
        'cuneiform type shows Auramazdātay written without the i of taiy.')},
]
