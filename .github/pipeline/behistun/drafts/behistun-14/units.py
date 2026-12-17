# Behistun, Old Persian, §45–48 (col. III 54–76). Words in King & Thompson's notation, without brackets or hyphens.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lexbase import lex
TITLE = '𐏃𐎼𐎢𐎺𐎫𐎡𐎶'
TITLE_READ = 'Harauvatim'
ABOUT = ("Before his defeat, Vahyazdāta had sent an army east to Arachosia (around today’s Kandahar), against its loyal "
         "Persian governor Vivāna. Vivāna beats it twice, at the fortress Kāpišakāniš and in the district of Gandutava; "
         "its commander flees to the fortress Aršādā, where Vivāna takes him and kills him with his men. The only "
         "passage in the inscription where a rebel, not Darius, gives the order “go, strike”.")
LEX = lex(*['behistun-%02d' % i for i in range(2, 14)])
LEX.update({
 'frâišaya': [('frāišaya', 'sent (fra + iš- “send”, 3rd person imperfect)')],
 'Harauvatim': [('Harauvatim', 'to Arachosia (accusative of Harauvati-, the land around today’s Kandahar)')],
 'Harauvatiyâ': [('Harauvatiyā', 'in Arachosia (locative of Harauvati-)')],
 'Vivâna': [('Vivāna-', 'Vivāna, Persian satrap of Arachosia, loyal to Darius')],
 'Vivânam': [('Vivānam', 'Vivāna (accusative)')],
 'utâšâm': [('utā', 'and'), ('-šām', 'of them (enclitic genitive plural)')],
 'martiyam': [('martiyam', 'man (accusative of martiya-)')],
 'Dârayavahauš': [('Dārayavahauš', 'of Darius (genitive of Dārayavau-)')],
 'khšâyathiyahyâ': [('xšāyaθiyahyā', 'of the king (genitive of xšāyaθiya-)')],
 'Kâpišakâniš': [('Kāpišakāni-', 'Kāpišakāniš, a fortress in Arachosia (the name recalls Kāpiša, north of Kabul)')],
 'XIII': [('13', 'thirteen (a figure on the rock)')],
 'ha(n)gmatâ': [('hagmatā', 'assembled, gathered (ham- + gam- “come”, past participle; the rock does not write the n)')],
 'Ga(n)dutava': [('Gandutava-', 'Gandutava, a district in Arachosia')],
 'VII': [('7', 'seven (a figure on the rock)')],
 'Aršâdâ': [('Aršādā-', 'Aršādā, a fortress in Arachosia')],
 'atiyâiša': [('atiyāiša', 'went past, went on (ati + ay- “go”, imperfect)')],
 'tyaiy': [('tyaiy', 'who, which (relative, plural): here “those who (fled)”')],
 'avadâšim': [('avadā', 'there'), ('-šim', 'him (enclitic accusative)')],
})
def W(s):
    return [(w, LEX[w]) for w in s.split()]
TDK = 'thâtiy Dârayavauš khšâyathiya '
VASNA = 'Auramazdâmaiy upastâm abara vašnâ Auramazdâha kâra hya manâ avam kâram tyam hamitriyam aja vasiy'
VASNA_L = 'Ahuramazda-to-me help brought; by-the-will of-Ahuramazda the-army the mine that army the rebellious struck greatly.'
VASNA_I = 'Ahuramazda brought me help. By the will of Ahuramazda my army utterly defeated that rebel army.'
UNITS = [
 {'ln': 45, 'p': True, 'words': W(TDK + 'hauv Vahyazdâta hya Bardiya agaubatâ hauv kâram frâišaya Harauvatim'),
  'l': 'Declares Darius the-king: that Vahyazdāta who Bardiya called-himself, he an-army sent to-Arachosia.',
  'i': 'Darius the king declares: That Vahyazdāta who called himself Bardiya had sent an army to Arachosia.',
  'n': ('The story steps back in time: this happened while Vahyazdāta was still king in Persia. Arachosia '
        '(Harauvati-) lay around today’s Kandahar, in southern Afghanistan.')},
 {'ln': 45, 'words': W('Vivâna nâma Pârsa manâ ba(n)daka Harauvatiyâ khšatrapâvâ abiy avam'),
  'l': 'Vivāna by-name, a-Persian, my bondsman, in-Arachosia satrap, against him.',
  'i': 'It was sent against a Persian named Vivāna, my liegeman, the satrap in Arachosia.',
  'n': 'The sentence continues the last one: “he sent an army … against him”.'},
 {'ln': 45, 'words': W('utâšâm I martiyam mathištam akunauš avathâšâm athaha paraitâ Vivânam jatâ utâ avam kâram hya Dârayavahauš khšâyathiyahyâ gaubataiy'),
  'l': 'And-of-them 1 man chief he-made; thus-to-them he-said: “Go-forth; Vivāna strike, and that army which of-Darius the-king calls-itself.”',
  'i': 'He made one man its commander and said to them: “Go and defeat Vivāna and the army that calls itself King Darius’s.”',
  'n': ('Darius’s own order, turned round: here a rebel sends his men against those “who call themselves Darius’s”. '
        'Dārayavahauš xšāyaθiyahyā is the genitive, “of Darius the king”.')},
 {'ln': 45, 'words': W('pasâva hauv kâra ašiyava tyam Vahyazdâta frâišaya abiy Vivânam hamaranam cartanaiy'),
  'l': 'Afterwards that army went which Vahyazdāta sent, against Vivāna battle to-make.',
  'i': 'Then the army Vahyazdāta had sent marched against Vivāna to give battle.',
  'n': 'tyam … frāišaya, “which (he) sent”: the relative clause comes after the verb ašiyava.'},
 {'ln': 45, 'words': W('Kâpišakâniš nâmâ didâ avadâ hamaranam akunava'),
  'l': 'Kāpišakāniš by-name a-fortress, there battle they-made.',
  'i': 'At a fortress called Kāpišakāniš, they fought a battle.',
  'n': 'The name has been compared with Kāpiša, north of Kabul.'},
 {'ln': 45, 'words': W(VASNA), 'l': VASNA_L, 'i': VASNA_I, 'n': 'The battle formula again.'},
 {'ln': 45, 'words': W('Anâmakahya mâhyâ XIII raucabiš thakatâ âha avathâšâm hamaranam kartam'),
  'l': 'Of-Anamaka in-the-month, 13 days gone were, then by-them battle (was) made.',
  'i': 'It was on the thirteenth day of the month Anamaka that they fought the battle.',
  'n': ('Anāmaka is the tenth month: the end of December 522 BC. Vahyazdāta had risen early, while Darius was still '
        'in Babylon.')},
 {'ln': 46, 'p': True, 'words': W(TDK + 'patiy hyâparam hamitriyâ ha(n)gmatâ paraitâ patiš Vivânam hamaranam cartanaiy'),
  'l': 'Declares Darius the-king: again after-that the-rebels gathered (and) marched against Vivāna battle to-make.',
  'i': 'Darius the king declares: The rebels gathered once more and marched out against Vivāna to give battle.',
  'n': ('patiy hyāparam, “again afterwards”, in place of patiy duvitīyam. Here the rock writes hagmatā with a g '
        'directly after the a (King and Thompson’s ha(n)gmatâ), where §27 has hagamatâ.')},
 {'ln': 46, 'words': W('Ga(n)dutava nâmâ dahyâuš avadâ hamaranam akunava'),
  'l': 'Gandutava by-name a-district, there battle they-made.',
  'i': 'In a district called Gandutava, they fought a battle.',
  'n': 'The script does not write the n before d.'},
 {'ln': 46, 'words': W(VASNA), 'l': VASNA_L, 'i': VASNA_I, 'n': 'The same formula.'},
 {'ln': 46, 'words': W('Viyakhnahya mâhyâ VII raucabiš thakatâ âha avathâšâm hamaranam kartam'),
  'l': 'Of-Viyaxna in-the-month, 7 days gone were, then by-them battle (was) made.',
  'i': 'It was on the seventh day of the month Viyaxna that they fought the battle.',
  'n': 'Viyaxna is the twelfth month: February 521 BC. Part of the month name is restored.'},
 {'ln': 47, 'p': True, 'words': W(TDK + 'pasâva hauv martiya hya avahyâ kârahyâ mathišta âha tyam Vahyazdâta frâišaya abiy Vivânam'),
  'l': 'Declares Darius the-king: afterwards that man who of-that army chief was, which Vahyazdāta sent against Vivāna,',
  'i': 'Darius the king declares: Then the man who commanded the army Vahyazdāta had sent against Vivāna',
  'n': 'A long subject, with two relative clauses, before the verb arrives in the next unit.'},
 {'ln': 47, 'words': W('hauv amutha hadâ kamnaibiš asabâribiš ašiyava Aršâdâ nâmâ didâ Harauvatiyâ avaparâ atiyâiša'),
  'l': 'he fled with few horsemen; he-went (to) Aršādā by-name a-fortress in-Arachosia, thither he-went-on.',
  'i': 'fled with a few horsemen to a fortress in Arachosia called Aršādā.',
  'n': ('King and Thompson note that the reading amuθa “fled” instead of maθišta is certain. atiyāiša is ati + ay- '
        '“go beyond”: he went on past, as far as Aršādā.')},
 {'ln': 47, 'words': W('pasâva Vivâna hadâ kârâ nipadiy tyaiy ašiyava'),
  'l': 'Afterwards Vivāna with the-army in-pursuit (of) those went.',
  'i': 'Then Vivāna went after them with the army.',
  'n': ('nipadiy again (see §32): King and Thompson read “on foot”; others “in pursuit”. tyaiy, “those who”, '
        'refers to the fugitives.')},
 {'ln': 47, 'words': W('avadâšim agarbâya utâ martiyâ tyaišaiy fratamâ anušiyâ âha(n)tâ avâja'),
  'l': 'There-him he-seized, and the-men who-his foremost followers were he-killed.',
  'i': 'There he captured him, and he killed the men who were his chief followers.',
  'n': ('Here the satrap carries out the sentence himself; Darius does not say what became of the commander.')},
 {'ln': 48, 'p': True, 'words': W(TDK + 'pasâva dahyâuš manâ abava ima tya manâ kartam Harauvatiyâ'),
  'l': 'Declares Darius the-king: afterwards the-land mine became. This (is) what (was) by-me done in-Arachosia.',
  'i': 'Darius the king declares: Then the land became mine. This is what I did in Arachosia.',
  'n': 'The print has Darayavauš, a misprint for Dârayavauš, corrected here.'},
]
