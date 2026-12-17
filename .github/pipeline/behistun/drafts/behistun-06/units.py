# Behistun, Old Persian, §24–25 (col. II 13–29). Words in King & Thompson's notation, without brackets or hyphens.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lexbase import lex
TITLE = '𐎳𐎼𐎺𐎼𐎫𐎡𐏁'
TITLE_READ = 'Fravartiš'
ABOUT = ("The most dangerous revolt: in Media a man named Fravartiš (Phraortes, in Greek) claims to be Xšaθrita, of the "
         "line of Cyaxares, the great Median king, and the Medes go over to him. Darius has only a small army with him. "
         "He sends part of it under the Persian Vidarna (Hydarnes), who fights the Medes at Maruš; the battle is won, "
         "but Vidarna then waits in Media for Darius to come. One worn word in the account of the battle cannot be "
         "read, and is shown as a gap.")
LEX = lex('behistun-02', 'behistun-03', 'behistun-04', 'behistun-05')
LEX.update({
 'Fravartiš': [('Fravarti-', 'Fravarti (Greek Phraortes), the Median rebel (nominative Fravartiš)')],
 'Fravartim': [('Fravartim', 'Fravarti (accusative)')],
 'Khšathrita': [('Xšaθrita-', 'Xšaθrita, the royal name Fravarti took (King and Thompson’s Khšathrita)')],
 'Uvakhšatarahyâ': [('Uvaxštra-', 'Cyaxares, king of the Medes c. 625–585 BC, who with Babylon destroyed Assyria (genitive; King and Thompson read Uvakhšatara-)')],
 'v(i)thâpatiy': [('viθāpatiy', 'in the palace, at the royal house (from viθ- “house”; the meaning is debated)')],
 'upâ': [('upā', 'with, beside (with the accusative)')],
 'kamnam': [('kamna-', 'few, small (neuter kamnam)')],
 'Vidarna': [('Vidarna-', 'Vidarna (Greek Hydarnes), a Persian noble, one of the six who helped Darius against Gaumata')],
 'ba(n)daka': [('bandaka-', 'bondsman, liegeman, the king’s man (from band- “bind”)')],
 'avamšâm': [('avam', 'him (accusative)'), ('-šām', 'of them (enclitic genitive plural)')],
 'mathištam': [('maθištam', 'chief, leader (accusative of maθišta-)')],
 'avathâšâm': [('avaθā', 'thus, so'), ('-šām', 'to them; by them (enclitic genitive-dative plural)')],
 'athaham': [('aθaham', 'I said (θah- “say”, 1st person imperfect)')],
 'paraitâ': [('paraitā', 'go forth! (parā + ay- “go”, imperative plural)')],
 'jatâ': [('jatā', 'strike! defeat! (jan- “strike”, imperative plural)')],
 'gaubataiy': [('gaubataiy', 'calls itself, calls himself (gaub-, middle present)')],
 'parârasa': [('parārasa', 'arrived, reached (parā + ras- “come”, imperfect)')],
 'Mâruš': [('Māru-', 'Maruš, a town in Media, not otherwise known (partly restored)')],
 'akunauš': [('akunauš', 'made, did (kar- “make”, 3rd person imperfect)')],
 'Mâdaibiš': [('Mādaibiš', 'with the Medes (instrumental plural of Māda-)')],
 'Mâdaišuvâ': [('Mādaišuvā', 'among the Medes (locative plural of Māda-)')],
 '…': [('…', 'a lost word: one or two worn signs, a verb (King and Thompson: something like “held his ground”)')],
 'hamitriyam': [('hamiçiyam', 'rebellious (accusative of hamiçiya-; King and Thompson read hamitriyam)')],
 'aja': [('aja', 'struck, defeated (jan- “strike”, 3rd person imperfect)')],
 'XXVII': [('27', 'twenty-seven (a figure on the rock)')],
 'Ka(m)pada': [('Kampanda-', 'Kampanda, a district in Media (the rock does not write the m)')],
 'amâniya': [('amāniya', 'waited (man- “stay, wait”, imperfect)')],
 'arasam': [('arasam', 'I arrived, I came (ras- “come”, 1st person imperfect)')],
})
def W(s):
    return [(w, LEX[w]) for w in s.split()]
TDK = 'thâtiy Dârayavauš khšâyathiya '
UNITS = [
 {'ln': 24, 'p': True, 'words': W(TDK + 'I martiya Fravartiš nâma Mâda hauv udapatatâ Mâdaiy'),
  'l': 'Declares Darius the-king: 1 man, Fravarti by-name, a-Mede, he rose-up in-Media.',
  'i': 'Darius the king declares: A Mede named Fravarti rose up in Media.',
  'n': ('Fravarti is the Phraortes of the Greeks (and the name of an earlier Median king). His revolt was the most '
        'serious Darius faced, and the next eight sections are about it.')},
 {'ln': 24, 'words': W('kârahyâ avathâ athaha adam Khšathrita amiy Uvakhšatarahyâ taumâyâ'),
  'l': 'To-the-people thus he-said: “I Xšaθrita am, of-Cyaxares of-the-family.”',
  'i': 'He said to the people: “I am Xšaθrita, of the family of Cyaxares.”',
  'n': ('Cyaxares (Uvaxštra) was the great Median king who, with Babylon, destroyed the Assyrian empire in 612 BC. '
        'Claiming his line meant claiming Media’s lost independence. Darius does not call this a lie in so many '
        'words; the rest of the story does.')},
 {'ln': 24, 'words': W('pasâva kâra Mâda hya v(i)thâpatiy âha hacâma hamitriya abava abiy avam Fravartim ašiyava hauv khšâyathiya abava Mâdaiy'),
  'l': 'Afterwards the-people the Median who in-the-palace (?) was from-me rebellious became; to him, Fravarti, they-went; he king became in-Media.',
  'i': 'Then the Median army that was in the palace rose against me and went over to Fravarti. He became king in Media.',
  'n': ('viθāpatiy is uncertain: “in the palace” or “at home”, from viθ- “house”. Either way it was the Median people '
        'or army at the center that changed sides. The three steps of every revolt follow: rebellion, going over, a '
        'new king.')},
 {'ln': 25, 'p': True, 'words': W(TDK + 'kâra Pârsa utâ Mâda hya upâ mâm âha hauv kamnam âha'),
  'l': 'Declares Darius the-king: the-army Persian and Median which with me was, it few was.',
  'i': 'Darius the king declares: The Persian and Median army that was with me was small.',
  'n': ('A rare admission of weakness. kamnam “few” is neuter, agreeing with hauv taken as “that (body)”. Some Medes '
        'stayed loyal to Darius.')},
 {'ln': 25, 'words': W('pasâva adam kâram frâišayam Vidarna nâma Pârsa manâ ba(n)daka avamšâm mathištam akunavam'),
  'l': 'Afterwards I an-army sent; Vidarna by-name, a-Persian, my bondsman, him-of-them chief I-made.',
  'i': 'So I sent out an army. A Persian named Vidarna, my liegeman, I made its commander.',
  'n': ('Vidarna (Greek Hydarnes) is one of the six nobles who helped Darius kill Gaumata (§68). bandaka-, “one bound”, '
        'is what Darius calls all his generals: the king’s men. avamšām is avam “him” + -šām “of them”.')},
 {'ln': 25, 'words': W('avathâšâm athaham paraitâ avam kâram tyam Mâdam jatâ hya manâ naiy gaubataiy'),
  'l': 'Thus-to-them I-said: “Go-forth; that army the Median strike, which mine not calls-itself.”',
  'i': 'I said to them: “Go and defeat that Median army that does not call itself mine.”',
  'n': ('The order Darius gives to every general, nearly word for word. paraitā “go forth” and jatā “strike” are '
        'imperatives addressed to the whole army. hya manā naiy gaubataiy, “which does not call itself mine”, is his '
        'definition of a rebel: one who does not acknowledge him.')},
 {'ln': 25, 'words': W('pasâva hauv Vidarna hadâ kârâ ašiyava yathâ Mâdam parârasa Mâruš nâma vardanam Mâdaiy avadâ hamaranam akunauš hadâ Mâdaibiš'),
  'l': 'Afterwards that Vidarna with the-army went. When to-Media he-arrived, Maruš by-name a-town in-Media, there battle he-made with the-Medes.',
  'i': 'So Vidarna set out with the army. When he reached Media, at a town in Media called Maruš, he fought a battle with the Medes.',
  'n': ('The name Maruš is partly restored; the town is not known from elsewhere. hamaranam akunauš, “he made battle”, '
        'is the phrase for fighting a battle; Mādaibiš is the instrumental plural used with hadā “with”.')},
 {'ln': 25, 'words': W('hya Mâdaišuvâ mathišta âha hauv adakaiy naiy avadâ …'),
  'l': 'Who among-the-Medes chief was, he at-that-time not there […].',
  'i': 'The one who was leader among the Medes was not there then […].',
  'n': ('One word is lost here: King and Thompson see room for only one or two signs and rule out the verb “hold”, '
        'though they think the sense was similar (“did not hold his ground”). Whether the Median leader was absent or '
        'did not stand cannot be settled from the rock; the gap is shown as it is.')},
 {'ln': 25, 'words': W('Auramazdâmaiy upastâm abara vašnâ Auramazdâha kâra hya manâ avam kâram tyam hamitriyam aja vasiy'),
  'l': 'Ahuramazda-to-me help brought; by-the-will of-Ahuramazda the-army the mine that army the rebellious struck greatly.',
  'i': 'Ahuramazda brought me help. By the will of Ahuramazda my army utterly defeated that rebel army.',
  'n': ('The print has vašna, a misprint for vašnâ “by the will”, corrected here (their cuneiform has the final a). '
        'From here on the battle report is a fixed formula, repeated for each general: aja vasiy “struck greatly”, '
        'with aja the 3rd person of the ajanam Darius used for himself.')},
 {'ln': 25, 'words': W('Anâmakahya mâhyâ XXVII raucabiš thakatâ âha avathâšâm hamaranam kartam'),
  'l': 'Of-Anamaka in-the-month, 27 days gone were, then by-them battle (was) made.',
  'i': 'It was on the twenty-seventh day of the month Anamaka that they fought the battle.',
  'n': ('avaθāšām hamaranam kartam, “thus by them battle (was) made”, is the passive version of “we made battle”, '
        'used when Darius was not there himself: -šām “by them”, karta- “made”. King and Thompson note that the 27 is '
        'quite clear on the rock. The date falls in January 521 BC.')},
 {'ln': 25, 'words': W('pasâva hauv kâra hya manâ Ka(m)pada nâmâ dahyâuš Mâdaiy avadâ mâm amâniya yâtâ adam arasam Mâdam'),
  'l': 'Afterwards that army the mine, Kampanda by-name a-district in-Media, there me it-waited-for until I arrived to-Media.',
  'i': 'Then my army waited for me in a district of Media called Kampanda, until I came to Media.',
  'n': ('A victory that settled nothing: Vidarna holds his ground and waits. King and Thompson note that nothing is '
        'missing between mām and amāniya, and that every sign of the line is clear. Darius will come himself in §31.')},
]
