# Behistun, Old Persian, §36–39 (col. III 1–21). Words in King & Thompson's notation, without brackets or hyphens.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lexbase import lex
TITLE = '𐎳𐎼𐎠𐎭'
TITLE_READ = 'Frāda'
ABOUT = ("Column III opens where column II left off, in Parthia. Darius sends Persian troops from Ragā to his father "
         "Vištāspa, who wins a second battle at Patigrabanā, and Parthia is his again. Then Margiana, the oasis of Merv, "
         "rises under a man called Frāda; Dādarši, the Persian governor of Bactria (not the Armenian of §26), defeats "
         "him. Each campaign ends with the same short sentence: “then the land became mine.” This part of the rock is "
         "well preserved.")
LEX = lex(*['behistun-%02d' % i for i in range(2, 11)])
LEX.update({
 'V(i)štâspam': [('Vištāspam', 'Vištāspa (accusative)')],
 'Ragâya': [('Ragāya', 'from Ragā (ablative of Ragā-, as King and Thompson print it)')],
 'ayastâ': [('ayastā', 'took to himself, took with him (ā + yam- “hold”, middle; the third sign is worn)')],
 'Patigrabanâ': [('Patigrabanā-', 'Patigrabanā, a town in Parthia')],
 'hamitriyaibiš': [('hamiçiyaibiš', 'with the rebels (instrumental plural of hamiçiya-)')],
 'rauca': [('rauca', 'day (here singular: “1 day”)')],
 'Marguš': [('Margu-', 'Margiana, the oasis of Merv, in today’s Turkmenistan (nominative Marguš)')],
 'Frâda': [('Frāda-', 'Frāda, the rebel leader of Margiana')],
 'Mârgava': [('Mārgava-', 'Margian, a man of Margiana')],
 'akunavatâ': [('akunavatā', 'they made (for themselves) (kar- “make”, middle imperfect)')],
 'Bâkhtriyâ': [('Bāxtriyā', 'in Bactria (locative of Bāxtri-, the land around Balkh, in today’s Afghanistan)')],
 'khšatrapâvâ': [('xšaçapāvā', 'satrap, governor (xšaça “kingdom” + pā- “protect”; King and Thompson read khšatrapâvâ)')],
 'Mârgvaibiš': [('Mārgavaibiš', 'with the Margians (instrumental plural; the rock writes Mārgvaibiš)')],
 'XXIII': [('23', 'twenty-three (a figure on the rock)')],
})
def W(s):
    return [(w, LEX[w]) for w in s.split()]
TDK = 'thâtiy Dârayavauš khšâyathiya '
UNITS = [
 {'ln': 36, 'p': True, 'words': W(TDK + 'pasâva adam kâram Pârsam frâišayam abiy V(i)štâspam hacâ Ragâya'),
  'l': 'Declares Darius the-king: afterwards I an-army Persian sent to Vištāspa from Ragā.',
  'i': 'Darius the king declares: Then I sent a Persian army from Ragā to Vištāspa.',
  'n': ('Column III begins. Darius is now at Ragā in Media, where Fravarti was caught (§32), and can spare troops for '
        'his father in neighbouring Parthia. Ragāya is the ablative after hacā “from”.')},
 {'ln': 36, 'words': W('yathâ hauv kâra parârasa abiy V(i)štâspam pasâva V(i)štâspa ayastâ avam kâram ašiyava'),
  'l': 'When that army arrived to Vištāspa, afterwards Vištāspa took-to-himself that army (and) went.',
  'i': 'When that army reached Vištāspa, Vištāspa took it under his command and set out.',
  'n': ('ayastā, “took to himself”, is a middle verb from ā + yam- “hold”. King and Thompson note that its third sign '
        'is worn. Again two verbs stand side by side without “and”.')},
 {'ln': 36, 'words': W('Patigrabanâ nâma vardanam Parthavaiy avadâ hamaranam akunauš hadâ hamitriyaibiš'),
  'l': 'Patigrabanā by-name a-town in-Parthia, there battle he-made with the-rebels.',
  'i': 'At a town in Parthia called Patigrabanā, he fought a battle with the rebels.',
  'n': 'hamiçiyaibiš, “with the rebellious (ones)”, is the instrumental plural used with hadā.'},
 {'ln': 36, 'words': W('Auramazdâmaiy upastâm abara vašnâ Auramazdâha V(i)štâspa avam kâram tyam hamitriyam aja vasiy'),
  'l': 'Ahuramazda-to-me help brought; by-the-will of-Ahuramazda Vištāspa that army the rebellious struck greatly.',
  'i': 'Ahuramazda brought me help. By the will of Ahuramazda Vištāspa utterly defeated that rebel army.',
  'n': 'The formula of §35, word for word.'},
 {'ln': 36, 'words': W('Garmapadahya mâhyâ I rauca thakatâ âha avathâšâm hamaranam kartam'),
  'l': 'Of-Garmapada in-the-month, 1 day gone was, then by-them battle (was) made.',
  'i': 'It was on the first day of the month Garmapada that they fought the battle.',
  'n': ('With the figure 1 the word for “day” is singular, rauca, instead of the plural raucabiš. Garmapada is the '
        'fourth month: the battle came in July 521 BC.')},
 {'ln': 37, 'p': True, 'words': W(TDK + 'pasâva dahyâuš manâ abava ima tya manâ kartam Parthavaiy'),
  'l': 'Declares Darius the-king: afterwards the-land mine became. This (is) what (was) by-me done in-Parthia.',
  'i': 'Darius the king declares: Then the land became mine. This is what I did in Parthia.',
  'n': ('dahyāuš manā abava, “the land became mine”: the closing formula of a campaign, used for the first time here.')},
 {'ln': 38, 'p': True, 'words': W(TDK + 'Marguš nâmâ dahyâuš hauvmaiy hamitriyâ abava'),
  'l': 'Declares Darius the-king: Margiana by-name a-land, it-against-me rebellious became.',
  'i': 'Darius the king declares: A land called Margiana rose against me.',
  'n': ('Margiana was the oasis of Merv, in today’s Turkmenistan; it was one of the nine lands listed in §21. hamiçiyā “rebellious” is feminine singular here, agreeing with dahyāuš “land” and hauv “it”.')},
 {'ln': 38, 'words': W('I martiya Frâda nâma Mârgava avam mathištam akunavatâ'),
  'l': '1 man, Frāda by-name, a-Margian, him chief they-made.',
  'i': 'They made a Margian named Frāda their leader.',
  'n': ('A different pattern: Frāda does not rise up himself; the Margians make him their chief. akunavatā is a '
        'middle verb, “made for themselves”.')},
 {'ln': 38, 'words': W('pasâva adam frâišayam Dâdaršiš nâma Pârsa manâ ba(n)daka Bâkhtriyâ khšatrapâvâ abiy avam'),
  'l': 'Afterwards I sent Dādarši by-name, a-Persian, my bondsman, in-Bactria satrap, against him.',
  'i': 'Then I sent against him a Persian named Dādarši, my liegeman, the satrap of Bactria.',
  'n': ('A Persian with the same name as the Armenian general of §26. xšaçapāvā, “protector of the kingdom”, is the '
        'word that came into Greek as satrápēs; King and Thompson read it khšatrapâvâ, with tr for ç.')},
 {'ln': 38, 'words': W('avathâšaiy athaham paraidiy avam kâram jadiy hya manâ naiy gaubataiy'),
  'l': 'Thus-to-him I-said: “Go-forth; that army strike which mine not calls-itself.”',
  'i': 'I said to him: “Go and defeat the army that does not call itself mine.”',
  'n': 'The standing order, in the singular.'},
 {'ln': 38, 'words': W('pasâva Dâdaršiš hadâ kârâ ašiyava hamaranam akunauš hadâ Mârgvaibiš'),
  'l': 'Afterwards Dādarši with the-army went; battle he-made with the-Margians.',
  'i': 'So Dādarši set out with the army and fought a battle with the Margians.',
  'n': ('King and Thompson note that the rock has Mārgvaibiš, from Mārgava-, and that a form Mārgaya does not exist.')},
 {'ln': 38, 'words': W('Auramazdâmaiy upastâm abara vašnâ Auramazdâha kâra hya manâ avam kâram tyam hamitriyam aja vasiy'),
  'l': 'Ahuramazda-to-me help brought; by-the-will of-Ahuramazda the-army the mine that army the rebellious struck greatly.',
  'i': 'Ahuramazda brought me help. By the will of Ahuramazda my army utterly defeated that rebel army.',
  'n': 'The print has upastam, a misprint for upastâm “help”, corrected here.'},
 {'ln': 38, 'words': W('Atriyâdiyahya mâhyâ XXIII raucabiš thakatâ âha avathâšâm hamaranam kartam'),
  'l': 'Of-Açiyadiya in-the-month, 23 days gone were, then by-them battle (was) made.',
  'i': 'It was on the twenty-third day of the month Açiyadiya that they fought the battle.',
  'n': ('Āçiyādiya is the ninth month, in early winter. Which year is debated: probably 521 BC, nearly a year after '
        'Darius’s own battle on the Tigris in the same month.')},
 {'ln': 39, 'p': True, 'words': W(TDK + 'pasâva dahyâuš manâ abava ima tya manâ kartam Bâkhtriyâ'),
  'l': 'Declares Darius the-king: afterwards the-land mine became. This (is) what (was) by-me done in-Bactria.',
  'i': 'Darius the king declares: Then the land became mine. This is what I did in Bactria.',
  'n': ('“In Bactria”, though the rebellion was in Margiana: the campaign was run from Bactria, by its satrap.')},
]
