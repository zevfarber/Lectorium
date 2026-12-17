# Behistun, Old Persian, §40–41 (col. III 21–40). Words in King & Thompson's notation, without brackets or hyphens.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lexbase import lex
TITLE = '𐎺𐏃𐎹𐏀𐎭𐎠𐎫'
TITLE_READ = 'Vahyazdāta'
ABOUT = ("A second false Smerdis, in Persia itself: Vahyazdāta, from a town in the Persian heartland, claims to be "
         "Bardiya son of Cyrus, as Gaumata had, and the Persian troops at the palace go over to him. Darius splits his "
         "forces: one army under the Persian Artavardiya marches into Persia, while the rest stays with Darius in Media. "
         "Artavardiya wins the first battle at Rakhā. One phrase about the palace troops is still not understood, and "
         "the note says so.")
LEX = lex(*['behistun-%02d' % i for i in range(2, 12)])
LEX.update({
 'Vahyazdâta': [('Vahyazdāta-', 'Vahyazdāta, the second false Bardiya (the name means “given by the Best”)')],
 'Vahyazdâtam': [('Vahyazdātam', 'Vahyazdāta (accusative)')],
 'Vahyazdâtahya': [('Vahyazdātahya', 'of Vahyazdāta (genitive)')],
 'Târavâ': [('Tāravā-', 'Tāravā, a town in Persia')],
 'Yautiyâ': [('Yautiyā-', 'Yautiyā, a district in Persia')],
 'yadâyâ': [('yadā-', 'meaning debated: “worship, allegiance” (King and Thompson), or a place name, Yadā (ablative yadāyā)')],
 'fratarta': [('fratarta-', 'gone over, crossed over, fallen away (fra + tar- “cross”, past participle)')],
 'Artavardiya': [('Artavardiya-', 'Artavardiya, a Persian general of Darius')],
 'Artavardiyam': [('Artavardiyam', 'Artavardiya (accusative)')],
 'pasâ': [('pasā', 'after, behind (with the genitive)')],
 'Rakhâ': [('Raxā-', 'Raxā, a town in Persia')],
 'XII': [('12', 'twelve (a figure on the rock)')],
})
def W(s):
    return [(w, LEX[w]) for w in s.split()]
TDK = 'thâtiy Dârayavauš khšâyathiya '
UNITS = [
 {'ln': 40, 'p': True, 'words': W(TDK + 'I martiya Vahyazdâta nâma Târavâ nâma vardanam Yautiyâ nâmâ dahyâuš Pârsaiy avadâ adâraya'),
  'l': 'Declares Darius the-king: 1 man, Vahyazdāta by-name, Tāravā by-name a-town, Yautiyā by-name a-district in-Persia, there he-dwelt.',
  'i': 'Darius the king declares: A man named Vahyazdāta lived in a town called Tāravā, in a district of Persia called Yautiyā.',
  'n': ('The phrasing of §22: a town, then the district it lies in, then avadā adāraya “there he lived”. Vahyazdāta '
        'means “given by the Best (god)”.')},
 {'ln': 40, 'words': W('hauv duvitiyam udapatatâ Pârsaiy kârahyâ avathâ athaha adam Bardiya amiy hya Kurauš putra'),
  'l': 'He a-second-time rose-up in-Persia; to-the-people thus he-said: “I Bardiya am, the of-Cyrus son.”',
  'i': 'He was the second to rise up in Persia. He said to the people: “I am Bardiya, the son of Cyrus.”',
  'n': ('duvitīyam, “a second time”: the second rising in Persia, and the second man to claim to be Bardiya, after '
        'Gaumata (§11). His words are Gaumata’s, almost exactly.')},
 {'ln': 40, 'words': W('pasâva kâra Pârsa hya v(i)thâpatiy hacâ yadâyâ fratarta hauv hacâma hamitriya abava'),
  'l': 'Afterwards the-army Persian which in-the-palace, from allegiance (?) fallen-away, it from-me rebellious became.',
  'i': 'Then the Persian troops at the palace fell away from their allegiance and rose against me.',
  'n': ('hacā yadāyā fratarta is still not understood. King and Thompson translate “fell away from allegiance”, '
        'taking yadā- as “worship”; others read Yadā as a place the troops came from. viθāpatiy “at the palace” is '
        'uncertain too (see §24).')},
 {'ln': 40, 'words': W('abiy avam Vahyazdâtam ašiyava hauv khšâyathiya abava Pârsaiy'),
  'l': 'To that Vahyazdāta it-went; he king became in-Persia.',
  'i': 'They went over to Vahyazdāta, and he became king in Persia.',
  'n': 'The last two steps of every revolt.'},
 {'ln': 41, 'p': True, 'words': W(TDK + 'pasâva adam kâram Pârsam utâ Mâdam frâišayam hya upâ mâm âha'),
  'l': 'Declares Darius the-king: afterwards I the-army Persian and Median sent which with me was.',
  'i': 'Darius the king declares: Then I sent out the Persian and Median army that was with me.',
  'n': ('Darius is still in Media; the army “with me” is his own field army.')},
 {'ln': 41, 'words': W('Artavardiya nâma Pârsa manâ ba(n)daka avamšâm mathištam akunavam'),
  'l': 'Artavardiya by-name, a-Persian, my bondsman, him-of-them chief I-made.',
  'i': 'A Persian named Artavardiya, my liegeman, I made its commander.',
  'n': 'The standard appointment formula.'},
 {'ln': 41, 'words': W('hya aniya kâra Pârsa pasâ manâ ašiyava Mâdam'),
  'l': 'The other army Persian after me went to-Media.',
  'i': 'The rest of the Persian army went with me to Media.',
  'n': ('pasā manā, “after me”, that is, following me. Darius divides his forces: one army goes to Persia, the rest '
        'stays with him. King and Thompson translate “came unto me in Media”.')},
 {'ln': 41, 'words': W('pasâva Artavardiya hadâ kârâ ašiyava Pârsam yathâ Pârsam parârasa Rakhâ nâma vardanam Pârsaiy avadâ hauv Vahyazdâta hya Bardiya agaubatâ âiša hadâ kârâ patiš Artavardiyam hamaranam cartanaiy'),
  'l': 'Afterwards Artavardiya with the-army went to-Persia. When to-Persia he-arrived, Raxā by-name a-town in-Persia, there that Vahyazdāta who Bardiya called-himself came with the-army against Artavardiya battle to-make.',
  'i': 'Then Artavardiya set out for Persia with the army. When he reached Persia, at a town in Persia called Raxā, Vahyazdāta, the one who called himself Bardiya, came with his army against Artavardiya to give battle.',
  'n': ('The long sentence of §19 and §31 again, with new names. hya Bardiya agaubatā, “who called himself Bardiya”, '
        'is how Darius names every pretender from now on.')},
 {'ln': 41, 'words': W('pasâva hamaranam akunava Auramazdâmaiy upastâm abara vašnâ Auramazdâha kâra hya manâ avam kâram tyam Vahyazdâtahya aja vasiy'),
  'l': 'Afterwards battle they-made. Ahuramazda-to-me help brought; by-the-will of-Ahuramazda the-army the mine that army the of-Vahyazdāta struck greatly.',
  'i': 'Then they fought. Ahuramazda brought me help; by the will of Ahuramazda my army utterly defeated Vahyazdāta’s army.',
  'n': ('“That army the of-Vahyazdāta” instead of “that rebel army”: with a named pretender, the army is called his.')},
 {'ln': 41, 'words': W('Thuravâharahya mâhyâ XII raucabiš thakatâ âha avathâšâm hamaranam kartam'),
  'l': 'Of-Θuravahara in-the-month, 12 days gone were, then by-them battle (was) made.',
  'i': 'It was on the twelfth day of the month Θuravahara that they fought the battle.',
  'n': 'Θūravāhara is the second month: May 521 BC, the same spring as Dādarši’s battles in Armenia.'},
]
