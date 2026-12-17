# Behistun, Old Persian, §31–32 (col. II 64–78). Words in King & Thompson's notation, without brackets or hyphens.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lexbase import lex
TITLE = '𐎳𐎼𐎺𐎼𐎫𐎡𐏁𐏐𐎠𐎥𐎼𐎲𐎡𐎫'
TITLE_READ = 'Fravartiš agarbita'
ABOUT = ("Darius leaves Babylon and comes to Media himself. At Kunduruš Fravarti gives battle and is beaten; he flees "
         "with a few horsemen to Ragā (near today’s Tehran), is caught and brought to Darius. What follows is the "
         "inscription’s most famous passage of punishment: nose, ears and tongue cut off, an eye put out, the prisoner "
         "kept in chains at the palace gate for all to see, then impaled at Ecbatana with his chief followers. The "
         "text is told as it is, without softening.")
LEX = lex('behistun-02', 'behistun-03', 'behistun-04', 'behistun-05', 'behistun-06', 'behistun-07', 'behistun-08')
LEX.update({
 'nijâyam': [('nijāyam', 'I went out, I set out (ni- + ay- “go”, 1st person imperfect)')],
 'Bâbirauš': [('Bābirauš', 'from Babylon (ablative of Bābiru-)')],
 'parârasam': [('parārasam', 'I arrived, I reached (parā + ras- “come”, 1st person imperfect)')],
 'Ku(n)d(u)ruš': [('Kunduru-', 'Kunduruš, a town in Media (the rock writes neither the n nor the second u)')],
 'Fravartaiš': [('Fravartaiš', 'of Fravarti (genitive)')],
 'Adukanišahya': [('Ādukaniša-', 'Ādukaniša, the first month, March–April (genitive; partly restored)')],
 'XXV': [('25', 'twenty-five (a figure on the rock)')],
 'amutha': [('amuθa', 'fled (mauθ- “flee”, imperfect)')],
 'Ragâ': [('Ragā-', 'Ragā, a district in Media, near today’s Tehran (Greek Rhagai, later Rayy)')],
 'avaparâ': [('avaparā', 'that way, thither')],
 'nipadiy': [('nipadiy', 'after him, in pursuit; King and Thompson: “on foot” (the meaning is debated)')],
 'agarbita': [('agarbita', 'was seized, was taken (grab- “seize”, passive)')],
 'adamšaiy': [('adam', 'I'), ('-šaiy', 'his, of him (enclitic genitive)')],
 'nâham': [('nāha-', 'nose (accusative nāham)')],
 'gaušâ': [('gauša-', 'ear (accusative dual gaušā, “both ears”)')],
 'harbanam': [('harbāna-', 'tongue (King and Thompson’s reading of a damaged word; later editors read hizāna-)')],
 'frâjanam': [('frājanam', 'I cut off (fra + jan- “strike”, 1st person imperfect)')],
 'utâšaiy': [('utā', 'and'), ('-šaiy', 'his, of him (enclitic genitive)')],
 'ucšam': [('ucša-', 'eye (King and Thompson’s reading of a damaged word, compare Sanskrit akṣa-)')],
 'avajam': [('avajam', 'I put out, I gouged (ava + kan- “dig”, 1st person imperfect)')],
 'duvarayâmaiy': [('duvarayā', 'at the gate (locative of duvara- “door, gate”)'), ('-maiy', 'my (enclitic genitive)')],
 'adâriy': [('adāriy', 'was held, was kept (dar- “hold”, passive)')],
 'haruvašim': [('haruva-', 'all, whole'), ('-šim', 'him (enclitic accusative)')],
 'avaina': [('avaina', 'saw, looked on (vain- “see”, imperfect)')],
 'pasâvašim': [('pasāva', 'afterwards'), ('-šim', 'him (enclitic accusative)')],
 'Hagmatânaiy': [('Hagmatānaiy', 'in Ecbatana (locative of Hagmatāna-, the Median capital, today Hamadan)')],
 'uzmayâpatiy': [('uzmayāpatiy', 'impaled, on the stake (uzmayā- “stake” + patiy)')],
 'avaiy': [('avaiy', 'those (nominative-accusative plural)')],
 'a(n)tar': [('antar', 'within, inside (the rock does not write the n)')],
 'didâm': [('didām', 'fortress (accusative of didā-)')],
 'frâha(n)jam': [('frāhanjam', 'I hanged; or I flayed (fra + hanj-; the meaning is debated)')],
})
def W(s):
    return [(w, LEX[w]) for w in s.split()]
TDK = 'thâtiy Dârayavauš khšâyathiya '
UNITS = [
 {'ln': 31, 'p': True, 'words': W(TDK + 'pasâva adam nijâyam hacâ Bâbirauš ašiyavam Mâdam'),
  'l': 'Declares Darius the-king: afterwards I went-out from Babylon; I-went to-Media.',
  'i': 'Darius the king declares: Then I left Babylon and went to Media.',
  'n': ('Darius now takes over the war in Media himself. Bābirauš is the ablative after hacā “from”; compare the '
        'locative Bābirauv “in Babylon”.')},
 {'ln': 31, 'words': W('yathâ Mâdam parârasam Ku(n)d(u)ruš nâma vardanam Mâdaiy avadâ hauv Fravartiš hya Mâdaiy khšâyathiya agaubatâ âiša hadâ kârâ patiš mâm hamaranam cartanaiy'),
  'l': 'When to-Media I-arrived, Kunduruš by-name a-town in-Media, there that Fravarti who in-Media king called-himself came with the-army against me battle to-make.',
  'i': 'When I reached Media, at a town in Media called Kunduruš, that Fravarti who called himself king in Media came with his army against me to give battle.',
  'n': ('The same shape as the battle at Zāzāna (§19). Kunduruš is written ku-u-du-ru-u-ša: the script does not '
        'write the n before d, and the d carries its u without a separate u-sign.')},
 {'ln': 31, 'words': W('pasâva hamaranam akumâ Auramazdâmaiy upastâm abara vašnâ Auramazdâha kâram tyam Fravartaiš adam ajanam vasiy'),
  'l': 'Afterwards battle we-made. Ahuramazda-to-me help brought; by-the-will of-Ahuramazda the-army the of-Fravarti I struck greatly.',
  'i': 'Then we fought. Ahuramazda brought me help; by the will of Ahuramazda I utterly defeated Fravarti’s army.',
  'n': ('The print has vašna, a misprint for vašnâ “by the will”, corrected here (their cuneiform has the final a). '
        'Where Darius fights in person, the verbs are “we made” and “I struck”, not “by them was made”.')},
 {'ln': 31, 'words': W('Adukanišahya mâhyâ XXV raucabiš thakatâ âha avathâ hamaranam akumâ'),
  'l': 'Of-Ādukaniša in-the-month, 25 days gone were, then battle we-made.',
  'i': 'It was on the twenty-fifth day of the month Ādukaniša that we fought the battle.',
  'n': ('Ādukaniša is the first month of the year: the battle came in May 521 BC. King and Thompson note that the '
        'figure on the rock is 25, not 24.')},
 {'ln': 32, 'p': True, 'words': W(TDK + 'pasâva hauv Fravartiš hadâ kamnaibiš asabâribiš amutha Ragâ nâmâ dahyâuš Mâdaiy avaparâ ašiyava'),
  'l': 'Declares Darius the-king: afterwards that Fravarti with few horsemen fled; Ragā by-name a-district in-Media, thither he-went.',
  'i': 'Darius the king declares: Then Fravarti fled with a few horsemen and went to a district in Media called Ragā.',
  'n': ('Ragā, Greek Rhagai and medieval Rayy, lay just south of today’s Tehran. King and Thompson note that the '
        'reading avaparā “thither” instead of avadā “there” is certain.')},
 {'ln': 32, 'words': W('pasâva adam kâram frâišayam nipadiy Fravartiš agarbita anayatâ abiy mâm'),
  'l': 'Afterwards I an-army sent in-pursuit; Fravarti was-seized (and) was-led to me.',
  'i': 'Then I sent an army after him. Fravarti was captured and brought to me.',
  'n': ('nipadiy is debated: King and Thompson read it “on foot” (comparing col. III 72); it is now usually taken as '
        '“after (him), in pursuit”. agarbita, “was seized”, is a passive; King and Thompson rule out agarbāyatā, which '
        'elsewhere has an active sense. There is no “and” between the two verbs.')},
 {'ln': 32, 'words': W('adamšaiy utâ nâham utâ gaušâ utâ harbanam frâjanam'),
  'l': 'I-his both nose and ears and tongue cut-off.',
  'i': 'I cut off his nose, his ears and his tongue.',
  'n': ('adamšaiy is adam “I” + -šaiy “his”. gaušā is a dual, “both ears”. The word for “tongue” is damaged: King '
        'and Thompson read harbāna-, against earlier editors’ izāva and hizuva, and later editors read hizāna-. '
        'Mutilation marked a rebel for life; the Assyrian kings had done the same.')},
 {'ln': 32, 'words': W('utâšaiy ucšam avajam'),
  'l': 'And-his eye I-put-out.',
  'i': 'And I put out one of his eyes.',
  'n': ('The word for “eye” is damaged: King and Thompson restore ucša- from the traces in this line and in l. 89, '
        'and compare Sanskrit akṣa-. The singular may mean one eye, or stand for both.')},
 {'ln': 32, 'words': W('duvarayâmaiy basta adâriy haruvašim kâra avaina'),
  'l': 'At-my-gate bound he-was-held; all-him the-people saw.',
  'i': 'He was kept in chains at my gate, and all the people saw him.',
  'n': ('duvarayāmaiy is the locative of duvara- “door, gate” (English door is related) with -maiy “my”: the palace '
        'gate, where the king’s court sat. haruvašim is haruva “all” + -šim “him”, with haruva going with kāra: “all '
        'the people saw him”.')},
 {'ln': 32, 'words': W('pasâvašim Hagmatânaiy uzmayâpatiy akunavam'),
  'l': 'Afterwards-him in-Ecbatana on-the-stake I-made.',
  'i': 'Then I impaled him at Ecbatana.',
  'n': ('Hagmatāna, Greek Ekbatana, today Hamadan, was the Median capital. uzmayāpatiy akunavam, “I put (him) on the '
        'stake”: impaling was the Persian punishment for rebels. King and Thompson translate “crucify”.')},
 {'ln': 32, 'words': W('utâ martiyâ tyaišaiy fratamâ anušiyâ âha(n)tâ avaiy Hagmatânaiy a(n)tar didâm frâha(n)jam'),
  'l': 'And the-men who-his foremost followers were, those in-Ecbatana within the-fortress I-hanged (?).',
  'i': 'And the men who were his chief followers, I hanged (?) inside the fortress at Ecbatana.',
  'n': ('frāhanjam is uncertain: King and Thompson take it as “I imprisoned”, others as “I hanged” or “I flayed”. '
        'The words for his followers repeat those of Gaumata’s supporters in §13. a(n)tar “within” is written without '
        'its n.')},
]
