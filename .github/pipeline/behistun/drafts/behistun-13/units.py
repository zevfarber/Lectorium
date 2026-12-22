# Behistun, Old Persian, §42–44 (col. III 40–53). Words in King & Thompson's notation, without brackets or hyphens.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lexbase import lex
TITLE = '𐎱𐎼𐎥𐏐𐎣𐎢𐎳'
TITLE_READ = 'Paraga kaufa'
ABOUT = ("Vahyazdāta flees to Paišiyāuvādā, the district where Gaumata had first risen, raises a new army and attacks "
         "again, at Mount Paraga. He is beaten, captured with his chief followers, and impaled with them at Uvādaicaya. "
         "§44 closes the war in Persia in one sentence.")
LEX = lex(*['behistun-%02d' % i for i in range(2, 13)])
LEX.update({
 'Paišiyâuvâdâm': [('Paišiyāuvādā-', 'Paišiyāuvādā, a district in Persia, where Gaumata first rose (accusative: “to P.”)')],
 'avadaša': [('avadaša', 'from there, thence')],
 'âyastâ': [('āyastā', 'took to himself, gathered (ā + yam- “hold”, middle)')],
 'hyâparam': [('hya', 'the (linking word)'), ('aparam', 'later, afterwards: “after that”')],
 'Paraga': [('Paraga-', 'Paraga, a mountain in Persia')],
 'kaufa': [('kaufa-', 'mountain')],
 'V': [('5', 'five (a figure on the rock)')],
 'âha(n)ta': [('āhantā', 'were (ah- “be”, 3rd person plural; as King and Thompson print it here)')],
 'Uvâdaicaya': [('Uvādaicaya-', 'Uvādaicaya, a town in Persia')],
 'avadašiš': [('avadā', 'there'), ('-šiš', 'them (enclitic accusative plural)')],
})
def W(s):
    return [(w, LEX[w]) for w in s.split()]
TDK = 'thâtiy Dârayavauš khšâyathiya '
UNITS = [
 {'ln': 42, 'p': True, 'words': W(TDK + 'pasâva hauv Vahyazdâta hadâ kamnaibiš asabâribiš amutha ašiyava Paišiyâuvâdâm'),
  'l': 'Declares Darius the-king: afterwards that Vahyazdāta with few horsemen fled; he-went to-Paišiyāuvādā.',
  'i': 'Darius the king declares: Then Vahyazdāta fled with a few horsemen and went to Paišiyāuvādā.',
  'n': ('Paišiyāuvādā is where Gaumata had risen (§11): the second false Bardiya retreats to the first one’s '
        'country. The flight “with a few horsemen” is the same phrase used of Nidintu-Bel and Fravarti.')},
 {'ln': 42, 'words': W('hacâ avadaša kâram âyastâ hyâparam âiša patiš Artavardiyam hamaranam cartanaiy'),
  'l': 'From there an-army he-gathered; after-that he-came against Artavardiya battle to-make.',
  'i': 'From there he gathered an army and came back against Artavardiya to give battle.',
  'n': ('āyastā is the verb Vištāspa used in §36, “took to himself”: here, raised an army. hyāparam, “the after”, '
        'means “afterwards, next”.')},
 {'ln': 42, 'words': W('Paraga nâma kaufa avadâ hamaranam akunava'),
  'l': 'Paraga by-name a-mountain, there battle they-made.',
  'i': 'At a mountain called Paraga, they fought a battle.',
  'n': 'kaufa- “mountain” is the word behind the modern Persian kōh.'},
 {'ln': 42, 'words': W('Auramazdâmaiy upastâm abara vašnâ Auramazdâha kâra hya manâ avam kâram tyam Vahyazdâtahya aja vasiy'),
  'l': 'Ahuramazda-to-me help brought; by-the-will of-Ahuramazda the-army the mine that army the of-Vahyazdāta struck greatly.',
  'i': 'Ahuramazda brought me help. By the will of Ahuramazda my army utterly defeated Vahyazdāta’s army.',
  'n': 'As at Raxā (§41).'},
 {'ln': 42, 'words': W('Garmapadahya mâhyâ V raucabiš thakatâ âha avathâšâm hamaranam kartam'),
  'l': 'Of-Garmapada in-the-month, 5 days gone were, then by-them battle (was) made.',
  'i': 'It was on the fifth day of the month Garmapada that they fought the battle.',
  'n': 'Garmapada is the fourth month: July 521 BC, two months after Raxā.'},
 {'ln': 42, 'words': W('utâ avam Vahyazdâtam agarbâya utâ martiyâ tyaišaiy fratamâ anušiyâ âha(n)ta agarbâya'),
  'l': 'And that Vahyazdāta they-seized, and the-men who-his foremost followers were they-seized.',
  'i': 'They captured Vahyazdāta, and they captured the men who were his chief followers.',
  'n': ('agarbāya here is plural, “they seized”: the final -n of the 3rd person plural is not written, so agarbāya(n) looks like the singular. The subject is Darius’s soldiers. King and Thompson print āhanta here, without the '
        'final long ā of āhantā elsewhere.')},
 {'ln': 43, 'p': True, 'words': W(TDK + 'pasâva adam avam Vahyazdâtam utâ martiyâ tyaišaiy fratamâ anušiyâ âha(n)ta'),
  'l': 'Declares Darius the-king: afterwards I that Vahyazdāta and the-men who-his foremost followers were,',
  'i': 'Darius the king declares: Then Vahyazdāta and the men who were his chief followers,',
  'n': ('The print has pašâva, a misprint for pasâva “afterwards”, corrected here. The sentence holds back its verb to '
        'the end, as Old Persian can: “I … them … impaled”.')},
 {'ln': 43, 'words': W('Uvâdaicaya nâma vardanam Pârsaiy avadašiš uzmayâpatiy akunavam'),
  'l': 'Uvādaicaya by-name a-town in-Persia, there-them on-the-stake I-made.',
  'i': 'I impaled them at a town in Persia called Uvādaicaya.',
  'n': ('avadašiš is avadā “there” + -šiš “them”. No mutilation is mentioned this time; the leader and his men die '
        'together.')},
 {'ln': 44, 'p': True, 'words': W(TDK + 'ima tya manâ kartam Pârsaiy'),
  'l': 'Declares Darius the-king: this (is) what (was) by-me done in-Persia.',
  'i': 'Darius the king declares: This is what I did in Persia.',
  'n': ('The print has Pârsiya, a misprint for Pârsaiy “in Persia” (the signs are the same), corrected here. King and '
        'Thompson note that a whole line of this section had been left out in all earlier publications of the text.')},
]
