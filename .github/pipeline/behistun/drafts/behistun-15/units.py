# Behistun, Old Persian, §49–50 (col. III 76–92). Words in King & Thompson's notation, without brackets or hyphens.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lexbase import lex
TITLE = '𐎠𐎼𐎧'
TITLE_READ = 'Arakha'
ABOUT = ("While Darius is away in Persia and Media, Babylon revolts a second time. An Armenian named Arakha claims to be "
         "Nebuchadnezzar, son of Nabonidus, and is made king in Babylon. Darius sends the Persian Vindafarnā, who takes the "
         "city; Arakha and his chief followers are impaled in Babylon. The end of the third column is worn, and the lost "
         "words are shown as gaps (…).")
LEX = lex(*['behistun-%02d' % i for i in range(2, 15)])
LEX.update({
 'Bâbiruviyâ': [('Bābiruviyā', 'the Babylonians (nominative and accusative plural of Bābiruviya-)')],
 'Arakha': [('Araxa-', 'Arakha, an Armenian who claimed to be Nebuchadnezzar')],
 'Arakham': [('Araxam', 'Arakha (accusative)')],
 'Halditahya': [('Haldita-', 'of Haldita (genitive): Arakha’s father; the name recalls Haldi, the old Urartian god')],
 'Dubâla': [('Dubāla-', 'Dubāla, a district in Babylonia')],
 'Nabukudracara': [('Nabukudracara-', 'Nebuchadnezzar (Babylonian Nabû-kudurri-uṣur), the name the rebel took')],
 'Nabunaitahya': [('Nabunaita-', 'of Nabonidus (genitive): the last native king of Babylon')],
 'Vi(n)dafranâ': [('Vindafranā-', 'Vindafranā, a Persian, Darius’s general (Greek Intaphernes; later editors read Vindafarnā)')],
 'Bâbiruviyam': [('Bābiruviyam', 'Babylonian (accusative singular of Bābiruviya-)')],
 'XXII': [('22', 'twenty-two (a figure on the rock)')],
 '…': [('…', 'lost words: the rock is worn here')],
 'i…': [('i…', 'a word of which only the first sign, i, survives')],
 'asariyatâ': [('asariyatā', 'was put, was set (King and Thompson’s reading of a worn verb; later editors read akariyatā “was made”)')],
})
def W(s):
    return [(w, LEX[w]) for w in s.split()]
TDK = 'thâtiy Dârayavauš khšâyathiya '
UNITS = [
 {'ln': 49, 'p': True, 'words': W(TDK + 'yâtâ adam Pârsaiy utâ Mâdaiy âham patiy duvitiyam Bâbiruviyâ hamitriyâ abava hacâma'),
  'l': 'Declares Darius the-king: while I in-Persia and in-Media was, again a-second-time the-Babylonians rebellious became from-me.',
  'i': 'Darius the king declares: While I was in Persia and Media, the Babylonians rebelled against me a second time.',
  'n': ('The print has Darayavauš, a misprint for Dârayavauš, corrected here. yātā, “while, as long as”, '
        'sets the scene: Darius was busy with the wars of §§24–48.')},
 {'ln': 49, 'words': W('I martiya Arakha nâma Arminiya Halditahya putra hauv udapatatâ Bâbirauv Dubâla nâmâ dahyâuš hacâ avadaša'),
  'l': '1 man, Arakha by-name, an-Armenian, of-Haldita son, he rose-up in-Babylon; Dubāla by-name a-district, from there.',
  'i': 'A man named Arakha, an Armenian, son of Haldita, rose up in Babylon, starting from a district called Dubāla.',
  'n': ('An Armenian posing as a Babylonian prince: Darius does not explain how this was believed. '
        'Part of Arminiya is restored.')},
 {'ln': 49, 'words': W('hauv kârahyâ avathâ adurujiya adam Nabukudracara amiy hya Nabunaitahya putra'),
  'l': 'He to-the-people thus lied: “I Nebuchadnezzar am, who of-Nabonidus (is) the-son.”',
  'i': 'He lied to the people like this: “I am Nebuchadnezzar, son of Nabonidus.”',
  'n': ('The same lie as Nidintu-Bēl’s in §16: he is the second “Nebuchadnezzar III”. Here King and Thompson print '
        'the name with the u written out.')},
 {'ln': 49, 'words': W('pasâva kâra Bâbiruviya hacâma hamitriya abava abiy avam Arakham ašiyava'),
  'l': 'Afterwards the-people Babylonian from-me rebellious became; to that Arakha it-went.',
  'i': 'Then the Babylonian people rebelled against me and went over to that Arakha.',
  'n': 'The print has pasava, a misprint for pasâva “afterwards”, corrected here.'},
 {'ln': 49, 'words': W('Bâbirum hauv agarbâyatâ hauv khšâyathiya abava Bâbirauv'),
  'l': 'Babylon he seized; he king became in-Babylon.',
  'i': 'He seized Babylon and became king in Babylon.',
  'n': ('The print has Babirum, a misprint for Bâbirum “to Babylon”, corrected here (their cuneiform has the long a). '
        'Bābirum is the accusative, Bābirauv the locative “in Babylon”.')},
 {'ln': 50, 'p': True, 'words': W(TDK + 'pasâva adam kâram frâišayam Bâbirum'),
  'l': 'Declares Darius the-king: afterwards I an-army sent to-Babylon.',
  'i': 'Darius the king declares: Then I sent an army to Babylon.',
  'n': ('The print has fraišayam, a misprint for frâišayam “I sent”, corrected here (their cuneiform has the long a). '
        'The print has Babirum, a misprint for Bâbirum “to Babylon”, corrected here (their cuneiform has the long a).')},
 {'ln': 50, 'words': W('Vi(n)dafranâ nâma Pârsa manâ ba(n)daka avamšâm mathištam akunavam'),
  'l': 'Vindafranā by-name, a-Persian, my bondsman, him-of-them chief I-made.',
  'i': 'I made a Persian named Vindafranā, my liegeman, their commander.',
  'n': ('King and Thompson note that the name is Vi(n)dafranā, not Vindafrā: the Elamite version writes Mintaparna. '
        'He is Intaphernes, one of the six Persians who helped Darius kill Gaumāta (§68).')},
 {'ln': 50, 'words': W('avathâšâm athaham paraitâ avam kâram Bâbiruviyam jatâ hya manâ naiy gaubâtaiy'),
  'l': 'Thus-to-them I-said: “Go-forth; that army Babylonian strike, which mine not calls-itself.”',
  'i': 'I said to them: “Go and defeat that Babylonian army which does not call itself mine.”',
  'n': ('The order formula once more. gaubātaiy is spelled with the extra a, as in §33.')},
 {'ln': 50, 'words': W('pasâva Vi(n)dafranâ hadâ kârâ ašiyava Bâbirum'),
  'l': 'Afterwards Vindafranā with the-army went to-Babylon.',
  'i': 'Then Vindafranā marched with the army to Babylon.'},
 {'ln': 50, 'words': W('Auramazdâmaiy upastâm abara vašnâ Auramazdâha Vi(n)dafranâ Bâbiruviyâ aja'),
  'l': 'Ahuramazda-to-me help brought; by-the-will of-Ahuramazda Vindafranā the-Babylonians struck.',
  'i': 'Ahuramazda brought me help. By the will of Ahuramazda Vindafranā defeated the Babylonians.'},
 {'ln': 50, 'words': W('utâ … mâhyâ XXII raucabiš thakatâ âha'),
  'l': 'And … in-the-month, 22 days gone were.',
  'i': 'And … it was the twenty-second day of the month.',
  'n': ('About fourteen or fifteen signs are lost here (King and Thompson). They held the end of the sentence and the '
        'month’s name; later editors restore “and led them bound” and the month Varkazana, the eighth month: '
        'November 521 BC.')},
 {'ln': 50, 'words': W('avathâ avam Arakham hya Nabukudracara agaubatâ utâ martiyâ tyâ i… …'),
  'l': 'Then that Arakha who Nebuchadnezzar called-himself, and the-men who …',
  'i': 'Then that Arakha who called himself Nebuchadnezzar, and the men who …',
  'n': ('Large parts of these lines are worn away, and the gap here is about thirty signs. With the Elamite and Babylonian '
        'versions, later editors restore it as Arakha being captured with his followers and Darius giving an order '
        'about them. Parts of the name and of agaubatā are restored.')},
 {'ln': 50, 'words': W('hauv Arakha utâ martiyâ tyaišaiy fratamâ anušiyâ âha(n)tâ Bâbirauv uzmayâpatiy asariyatâ'),
  'l': 'That Arakha and the-men who-his foremost followers were in-Babylon on-the-stake were-put.',
  'i': 'Arakha and the men who were his chief followers were impaled in Babylon.',
  'n': ('The print has aha(n)tâ, a misprint for âha(n)tâ “they were”, corrected here. Most of hauv Araxa and parts of '
        'other words are restored. asariyatā is King and Thompson’s reading of a worn verb; later editors read '
        'akariyatā “was made, was put”.')},
]
