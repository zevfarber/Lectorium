# Behistun, Old Persian, §26–28 (col. II 29–49). Words in King & Thompson's notation, without brackets or hyphens.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lexbase import lex
TITLE = '𐎭𐎠𐎭𐎼𐏁𐎡𐏁'
TITLE_READ = 'Dādršiš'
ABOUT = ("Armenia has joined the revolt, and Darius sends an Armenian, Dādarši, who is loyal to him. The rebels attack "
         "him three times, at three places in Armenia, and three times they are beaten; then Dādarši waits for Darius "
         "in Armenia. The three battle reports are nearly identical, word for word: the inscription is built of such "
         "formulas, and by the third one the Old Persian reads almost by itself. The first battlefield’s name is lost "
         "but for its last sign.")
LEX = lex('behistun-02', 'behistun-03', 'behistun-04', 'behistun-05', 'behistun-06')
LEX.update({
 'Dâdaršiš': [('Dādṛši-', 'Dādarši, an Armenian in Darius’s service (nominative Dādṛšiš; King and Thompson’s Dâdaršiš)')],
 'Dâdaršim': [('Dādṛšim', 'Dādarši (accusative)')],
 'Arminiya': [('Arminiya-', 'Armenian, an Armenian')],
 'Arminam': [('Arminam', 'to Armenia (accusative of Armina-)')],
 'Arm(i)niyaiy': [('Arminiyaiy', 'in Armenia (locative; the rock writes the mi without its i)')],
 'Arminiyaiy': [('Arminiyaiy', 'in Armenia (locative)')],
 'avathâšaiy': [('avaθā', 'thus, so'), ('-šaiy', 'to him (enclitic dative)')],
 'paraidiy': [('paraidiy', 'go forth! (parā + ay- “go”, imperative singular)')],
 'jadiy': [('jadiy', 'strike! defeat! (jan- “strike”, imperative singular)')],
 'hagamatâ': [('hagmatā', 'assembled, gathered (ham- + gam- “come”, past participle; King and Thompson read hagamatâ)')],
 'paraitâ': [('paraitā', 'went out, marched (parā + ay- “go”; the same form as the order “go forth!”)')],
 '…y': [('…y', 'a place name, mostly lost: of five or six signs only the last survives (the Elamite version has Zuzza)')],
 'âvahanam': [('āvahana-', 'village, settlement (nominative-accusative āvahanam)')],
 'akunava': [('akunava', 'they made, they did (kar- “make”, 3rd person plural imperfect)')],
 'Thuravâharahya': [('Θūravāhara-', 'Θuravahara, the second month, April–May (genitive; King and Thompson’s Thuravâhara)')],
 'VIII': [('8', 'eight (a figure on the rock)')],
 'XVIII': [('18', 'eighteen (a figure on the rock)')],
 'patiy': [('patiy', 'again; for the … time (with duvitīyam, çitīyam)')],
 'duvitiyam': [('duvitīyam', 'a second time (accusative of duvitīya- “second”)')],
 'Tigra': [('Tigra-', 'Tigra, a fortress in Armenia (the name means “sharp, pointed”)')],
 'tritiyam': [('çitīyam', 'a third time (accusative of çitīya- “third”; King and Thompson read tritiyam)')],
 'Uyamâ': [('Uyamā-', 'Uyamā, a fortress in Armenia (the middle of the name is restored)')],
 'Thâigarcaiš': [('Θāigarci-', 'Θaigarci, the third month, May–June (genitive Θāigarcaiš; King and Thompson’s Thâigarci-)')],
 'citâ': [('citā', 'so long, meanwhile')],
 'amânaya': [('amānaya', 'waited (man- “stay, wait”, imperfect)')],
})
def W(s):
    return [(w, LEX[w]) for w in s.split()]
TDK = 'thâtiy Dârayavauš khšâyathiya '
VASNA = 'Auramazdâmaiy upastâm abara vašnâ Auramazdâha kâra hya manâ avam kâram tyam hamitriyam aja vasiy'
VASNA_L = 'Ahuramazda-to-me help brought; by-the-will of-Ahuramazda the-army the mine that army the rebellious struck greatly.'
VASNA_I = 'Ahuramazda brought me help. By the will of Ahuramazda my army utterly defeated that rebel army.'
UNITS = [
 {'ln': 26, 'p': True, 'words': W(TDK + 'Dâdaršiš nâma Arminiya manâ ba(n)daka avam adam frâišayam Arminam'),
  'l': 'Declares Darius the-king: Dādarši by-name, an-Armenian, my bondsman, him I sent to-Armenia.',
  'i': 'Darius the king declares: An Armenian named Dādarši, my liegeman, I sent to Armenia.',
  'n': ('King and Thompson note that this sentence does not begin with pasāva “afterwards”: the name comes first, and '
        'nothing is missing. Darius fights the Armenians with an Armenian, as he fights Medes with a Mede in §33.')},
 {'ln': 26, 'words': W('avathâšaiy athaham paraidiy kâra hya hamitriya manâ naiy gaubataiy avam jadiy'),
  'l': 'Thus-to-him I-said: “Go-forth; the-army which rebellious mine not calls-itself, that strike.”',
  'i': 'I said to him: “Go and defeat the rebel army that does not call itself mine.”',
  'n': ('The print has gaubatiy, a misprint for gaubataiy “calls himself”, corrected here. The order of §25, now in '
        'the singular: paraidiy “go forth”, jadiy “strike”, spoken to one man.')},
 {'ln': 26, 'words': W('pasâva Dâdaršiš ašiyava yathâ Arminam parârasa pasâva hamitriyâ hagamatâ paraitâ patiš Dâdaršim hamaranam cartanaiy'),
  'l': 'Afterwards Dādarši went. When to-Armenia he-arrived, afterwards the-rebels gathered (and) marched against Dādarši battle to-make.',
  'i': 'So Dādarši set out. When he reached Armenia, the rebels gathered and marched out against Dādarši to give battle.',
  'n': ('hamiçiyā, “the rebellious (ones)”, is used as a noun: the rebels. hagmatā paraitā, “gathered (and) went '
        'forth”, are two verbs with no “and” between them, a common pattern in the inscription.')},
 {'ln': 26, 'words': W('…y nâma âvahanam Arm(i)niyaiy avadâ hamaranam akunava'),
  'l': '[…] by-name a-village in-Armenia, there battle they-made.',
  'i': 'At a village in Armenia called […], they fought a battle.',
  'n': ('The village’s name is lost but for its last sign; the Elamite version calls it Zuzza and the Babylonian Zūzu. '
        'King and Thompson note that the rock writes Arminiya- with the sign mi, never ma: the form Armaniya does not '
        'occur in Old Persian. akunava, “they made”, has both armies as its subject.')},
 {'ln': 26, 'words': W(VASNA), 'l': VASNA_L, 'i': VASNA_I,
  'n': ('The battle formula of §25 again, word for word.')},
 {'ln': 26, 'words': W('Thuravâharahya mâhyâ VIII raucabiš thakatâ âha avathâšâm hamaranam kartam'),
  'l': 'Of-Θuravahara in-the-month, 8 days gone were, then by-them battle (was) made.',
  'i': 'It was on the eighth day of the month Θuravahara that they fought the battle.',
  'n': ('Θūravāhara is the second month, in spring; the year is now 521 BC, and the battle falls in May. The figure is '
        'partly restored, from the Elamite version.')},
 {'ln': 27, 'p': True, 'words': W(TDK + 'patiy duvitiyam hamitriyâ hagamatâ paraitâ patiš Dâdaršim hamaranam cartanaiy'),
  'l': 'Declares Darius the-king: again a-second-time the-rebels gathered (and) marched against Dādarši battle to-make.',
  'i': 'Darius the king declares: A second time the rebels gathered and marched out against Dādarši to give battle.',
  'n': ('The print has [Dâda]rsim, a misprint for Dâdaršim, corrected here. patiy duvitīyam, “again a second (time)”: '
        'patiy adds the sense of repetition.')},
 {'ln': 27, 'words': W('Tigra nâmâ didâ Arm(i)niyaiy avadâ hamaranam akunava'),
  'l': 'Tigra by-name a-fortress in-Armenia, there battle they-made.',
  'i': 'At a fortress in Armenia called Tigra, they fought a battle.',
  'n': ('didā- is a walled place, a fortress. nāmā is feminine here, agreeing with didā.')},
 {'ln': 27, 'words': W(VASNA), 'l': VASNA_L, 'i': VASNA_I, 'n': 'The same formula.'},
 {'ln': 27, 'words': W('Thuravâharahya mâhyâ XVIII raucabiš thakatâ âha avathâšâm hamaranam kartam'),
  'l': 'Of-Θuravahara in-the-month, 18 days gone were, then by-them battle (was) made.',
  'i': 'It was on the eighteenth day of the month Θuravahara that they fought the battle.',
  'n': 'Ten days after the first battle.'},
 {'ln': 28, 'p': True, 'words': W(TDK + 'patiy tritiyam hamitriyâ hagamatâ paraitâ patiš Dâdaršim hamaranam cartanaiy'),
  'l': 'Declares Darius the-king: again a-third-time the-rebels gathered (and) marched against Dādarši battle to-make.',
  'i': 'Darius the king declares: A third time the rebels gathered and marched out against Dādarši to give battle.',
  'n': ('çitīyam “a third time” is written with the sign ç (King and Thompson’s tr), like puça “son”.')},
 {'ln': 28, 'words': W('Uyamâ nâmâ didâ Arm(i)niyaiy avadâ hamaranam akunava'),
  'l': 'Uyamā by-name a-fortress in-Armenia, there battle they-made.',
  'i': 'At a fortress in Armenia called Uyamā, they fought a battle.',
  'n': ('Only the first and last signs of the name survive; the middle is restored from the Elamite version.')},
 {'ln': 28, 'words': W(VASNA), 'l': VASNA_L, 'i': VASNA_I,
  'n': 'The print has vašna, a misprint for vašnâ “by the will”, corrected here (their cuneiform has the final a).'},
 {'ln': 28, 'words': W('Thâigarcaiš mâhyâ IX raucabiš thakatâ âha avathâšâm hamaranam kartam'),
  'l': 'Of-Θaigarci in-the-month, 9 days gone were, then by-them battle (was) made.',
  'i': 'It was on the ninth day of the month Θaigarci that they fought the battle.',
  'n': ('Θāigarci is the third month, so this battle came in June, three weeks after the second.')},
 {'ln': 28, 'words': W('pasâva Dâdaršiš citâ mâm amânaya Arm(i)niyaiy yâtâ adam arasam Mâdam'),
  'l': 'Afterwards Dādarši so-long me waited in-Armenia, until I arrived to-Media.',
  'i': 'Then Dādarši waited for me in Armenia until I came to Media.',
  'n': ('The same ending as Vidarna’s campaign in §25: three victories, and still the general waits for the king. '
        'citā, “so long, meanwhile”, looks forward to yātā “until”.')},
]
