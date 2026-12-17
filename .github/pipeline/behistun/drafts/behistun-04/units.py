# Behistun, Old Persian, §18–19 (col. I 83–96). Words in King & Thompson's notation, without brackets or hyphens.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lexbase import lex
TITLE = '𐎫𐎡𐎥𐎼𐎠𐎶𐏐𐎻𐎡𐎹𐎫𐎼𐎹𐎠𐎶'
TITLE_READ = 'Tigrām viyatarayāma'
ABOUT = ("Darius marches on Babylon against Nidintu-Bel, the man who called himself Nebuchadnezzar. The rebel army holds "
         "the Tigris, which can only be crossed by boat; Darius gets his men across on skins, camels and horses, and "
         "wins the first battle on the far bank. Five days later he wins a second at Zazana on the Euphrates, where the "
         "enemy is driven into the river. Both battles are dated to the day, in December 522 BC. A few words here (the "
         "skins, the camels) are read with some doubt, and the notes say so.")
LEX = lex('behistun-01', 'behistun-02', 'behistun-03')
LEX.update({
 'Bâbirum': [('Bābirum', 'to Babylon (accusative of Bābiru-)')],
 'ašiyavam': [('ašiyavam', 'I went, I set out (šiyav- “go”, 1st person imperfect)')],
 'agaubatâ': [('agaubatā', 'called himself (gaub- “call oneself”, middle, imperfect)')],
 'Tigrâm': [('Tigrā-', 'the Tigris (accusative Tigrām; the name means “swift, sharp”)')],
 'adâraya': [('adāraya', 'held (dar- “hold”, imperfect)')],
 'avadâ': [('avadā', 'there')],
 'âištatâ': [('āištatā', 'took its stand, stood (ā + stā- “stand”, middle, imperfect)')],
 'abiš': [('abiš', 'the water, the river (nominative; King and Thompson’s reading, its form is debated)')],
 'nâviyâ': [('nāviyā', 'navigable, crossable only by boat (from nāu- “ship”)')],
 'maškâuvâ': [('maškā-', 'on skins, on inflated hides (locative plural maškāuvā; the reading is uncertain)')],
 'avâkanam': [('avākanam', 'I put, I placed (ava + kan-, 1st person imperfect)')],
 'aniyam': [('aniya-', 'other; one part … the other (accusative aniyam)')],
 'ušabârim': [('ušabāri-', 'camel-borne, riding on camels (uša- “camel” + bar- “bear”; meaning uncertain)')],
 'aniyahyâ': [('aniyahyā', 'for the other (genitive-dative of aniya-)')],
 'asam': [('asa-', 'horse (accusative asam)')],
 'frânayam': [('frānayam', 'I brought, I led forward (fra + nī- “lead”, 1st person imperfect)')],
 'viyatarayâma': [('viyatarayāma', 'we crossed (vi + tar- “cross”, causative, 1st person plural)')],
 'ajanam': [('ajanam', 'I struck, I defeated (jan- “strike, slay”, 1st person imperfect)')],
 'Atriyâdiyahya': [('Āçiyādiya-', 'Açiyadiya, the ninth month, November–December (genitive; King and Thompson read Atriyâdiya)')],
 'XXVI': [('26', 'twenty-six (a figure on the rock)')],
 'II': [('2', 'two (a figure on the rock)')],
 'hamaranam': [('hamarana-', 'battle (accusative hamaranam)')],
 'akumâ': [('akumā', 'we made, we did (kar- “make”, 1st person plural aorist)')],
 'upâyam': [('upāyam', 'I reached, I came up to (upa + ay- “go”, 1st person imperfect)')],
 'Zâzâna': [('Zāzāna-', 'Zazana, a town on the Euphrates')],
 'vardanam': [('vardana-', 'town (nominative-accusative vardanam)')],
 'anuv': [('anuv', 'along, beside (with the locative)')],
 'Ufrâtuvâ': [('Ufrātu-', 'the Euphrates (locative Ufrātuvā)')],
 'âiša': [('āiša', 'came (ay- “go”, with ā, imperfect)')],
 'kârâ': [('kārā', 'with the army (instrumental of kāra-)')],
 'patiš': [('patiš', 'against (with the accusative)')],
 'cartanaiy': [('cartanaiy', 'to make, to do (infinitive of kar-)')],
 'aniya': [('aniya-', 'other; here “the enemy”, the other side')],
 'âpiyâ': [('āpiyā', 'into the water (locative of āpi- “water”)')],
 'aharatâ': [('aharatā', 'was thrown, was driven (King and Thompson’s reading; the verb is uncertain)')],
 'âpišim': [('āpi-', 'water (nominative āpiš)'), ('-šim', 'them (enclitic accusative)')],
 'parâbara': [('parābara', 'took away, carried away (parā “away” + bar- “bear”, imperfect)')],
 'Anâmakahya': [('Anāmaka-', 'Anamaka, the tenth month, December–January (genitive)')],
})
def W(s):
    return [(w, LEX[w]) for w in s.split()]
TDK = 'thâtiy Dârayavauš khšâyathiya '
UNITS = [
 {'ln': 18, 'p': True, 'words': W(TDK + 'pasâva adam Bâbirum ašiyavam abiy avam Naditabiram hya Nabuk(u)dracara agaubatâ'),
  'l': 'Declares Darius the-king: afterwards I to-Babylon went, against that Nidintu-Bel who (himself) Nebuchadnezzar called.',
  'i': 'Darius the king declares: Then I marched on Babylon, against that Nidintu-Bel who called himself Nebuchadnezzar.',
  'n': ('abiy “to, toward” here means “against”, as it often does with a march. agaubatā is a middle verb: “called '
        'himself”. Darius uses it for every pretender who took a famous name.')},
 {'ln': 18, 'words': W('kâra hya Naditabirahyâ Tigrâm adâraya avadâ âištatâ utâ abiš nâviyâ âha'),
  'l': 'The-army the of-Nidintu-Bel the-Tigris held; there it-took-its-stand; and the-water navigable was.',
  'i': 'Nidintu-Bel’s army held the Tigris. It took its stand there, and the river could only be crossed by boat.',
  'n': ('kāra, “the people”, is here the army: the people under arms. nāviyā, from nāu- “ship”, means the river was too '
        'deep to ford and needed boats. The form of the word for “water” (abiš) is debated; the sense of the sentence '
        'is not.')},
 {'ln': 18, 'words': W('pasâva adam kâram maškâuvâ avâkanam aniyam ušabârim akunavam aniyahyâ asam frânayam'),
  'l': 'Afterwards I the-army on-skins put; one-part camel-borne I-made; for-the-other the-horse I-brought.',
  'i': 'Then I put the army on skins; one part I mounted on camels, and for the other I brought horses.',
  'n': ('How Darius crossed is the hardest part of the section. King and Thompson mark maškāuvā as uncertain (they '
        'suggest it might be read differently); “on skins” takes it as the inflated hides on which armies crossed '
        'rivers in the Near East. ušabārim is uša- “camel” + bar- “carry”, “camel-borne”, also a guess. aniyam … '
        'aniyahyā is “the one (part) … for the other”. asa- “horse” is singular but means horses in general.')},
 {'ln': 18, 'words': W('Auramazdâmaiy upastâm abara vašnâ Auramazdâha Tigrâm viyatarayâma'),
  'l': 'Ahuramazda-to-me help brought; by-the-will of-Ahuramazda the-Tigris we-crossed.',
  'i': 'Ahuramazda brought me help. By the will of Ahuramazda we crossed the Tigris.',
  'n': ('The formula of §13 again. viyatarayāma, “we crossed”, is in the plural: Darius and his army.')},
 {'ln': 18, 'words': W('avadâ avam kâram tyam Naditabirahyâ adam ajanam vasiy'),
  'l': 'There that army the of-Nidintu-Bel I struck greatly.',
  'i': 'There I utterly defeated Nidintu-Bel’s army.',
  'n': ('ajanam vasiy, “I struck greatly”, is the stock phrase for a defeat in battle. jan- “strike, slay” is the verb '
        'Darius used for killing Gaumata (avājanam).')},
 {'ln': 18, 'words': W('Atriyâdiyahya mâhyâ XXVI raucabiš thakatâ âha avathâ hamaranam akumâ'),
  'l': 'Of-Açiyadiya in-the-month, 26 days gone were, then the-battle we-made.',
  'i': 'It was on the twenty-sixth day of the month Açiyadiya that we fought the battle.',
  'n': ('Dates are given as in §11: “in the month X, N days had passed”. Āçiyādiya is the ninth month (King and Thompson '
        'read Atriyâdiya, with tr for ç); the day falls in December 522 BC. Old Persian writes the number as a figure; '
        'the word said for it is reconstructed (see the number’s popup). avaθā “thus, then” introduces what happened.')},
 {'ln': 19, 'p': True, 'words': W(TDK + 'pasâva adam Bâbirum ašiyavam abiy Bâbirum yathâ naiy upâyam Zâzâna nâma vardanam anuv Ufrâtuvâ'),
  'l': 'Declares Darius the-king: afterwards I to-Babylon went. Toward Babylon, when not (yet) I-had-reached (it), Zazana by-name a-town along the-Euphrates,',
  'i': 'Darius the king declares: Then I marched on to Babylon. Before I reached Babylon, there is a town called Zazana, on the Euphrates;',
  'n': ('The print has athiy, a misprint for abiy “to, toward”, corrected here. yaθā naiy upāyam, “when I had not '
        'reached”, means “before I reached”. Much of this line is restored by King and Thompson from the other versions '
        '(shown faded). The sentence runs straight on into the next: “there, at Zazana …”.')},
 {'ln': 19, 'words': W('avadâ hauv Naditabira hya Nabuk(u)dracara agaubatâ âiša hadâ kârâ patiš mâm hamaranam cartanaiy'),
  'l': 'there that Nidintu-Bel who (himself) Nebuchadnezzar called came with the-army against me battle to-make.',
  'i': 'there that Nidintu-Bel who called himself Nebuchadnezzar came with his army against me to give battle.',
  'n': ('cartanaiy is an infinitive, “to make”: hamaranam cartanaiy, “to make battle”. kārā is the instrumental of kāra-, '
        'used with hadā “with”.')},
 {'ln': 19, 'words': W('pasâva hamaranam akumâ Auramazdâmaiy upastâm abara vašnâ Auramazdâha kâram tyam Naditabirahyâ adam ajanam vasiy'),
  'l': 'Afterwards battle we-made. Ahuramazda-to-me help brought; by-the-will of-Ahuramazda the-army the of-Nidintu-Bel I struck greatly.',
  'i': 'Then we fought. Ahuramazda brought me help; by the will of Ahuramazda I utterly defeated Nidintu-Bel’s army.',
  'n': ('The print has pašâva, a misprint for pasâva “afterwards”, corrected here. The rest repeats the formulas of the '
        'Tigris battle word for word.')},
 {'ln': 19, 'words': W('aniya âpiyâ aharatâ âpišim parâbara'),
  'l': 'The-other (side) into-the-water was-thrown; the-water-them carried-away.',
  'i': 'The enemy was driven into the water, and the water carried them away.',
  'n': ('aniya, “the other”, is the enemy. The verb aharatā is King and Thompson’s reading and its root is uncertain; '
        'the sense is clear from āpišim parābara, “the water carried them away” (āpiš “water” + -šim “them”). '
        'parābara is the verb used for what Gaumata “took away” in §14.')},
 {'ln': 19, 'words': W('Anâmakahya mâhyâ II raucabiš thakatâ âha avathâ hamaranam akumâ'),
  'l': 'Of-Anamaka in-the-month, 2 days gone were, then the-battle we-made.',
  'i': 'It was on the second day of the month Anamaka that we fought the battle.',
  'n': ('Anāmaka is the tenth month, which followed Āçiyādiya: the battle of Zazana came only days after the crossing '
        'of the Tigris, still in December 522 BC. Old Persian writes 2 as a figure; the word said for it is reconstructed.')},
]
