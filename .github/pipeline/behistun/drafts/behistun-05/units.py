# Behistun, Old Persian, §20–23 (col. II 1–13). Words in King & Thompson's notation, without brackets or hyphens.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lexbase import lex
TITLE = '𐎲𐎠𐎲𐎡𐎽𐎢𐎶𐏐𐎠𐎥𐎼𐎲𐎠𐎹𐎶'
TITLE_READ = 'Bābirum agarbāyam'
ABOUT = ("Column II opens with the fall of Babylon: Nidintu-Bel flees into the city, Darius follows, takes it and kills "
         "him there. But while Darius is in Babylon, nine lands rise against him, from Persia itself to the Scythians. "
         "The first to be told is Elam again: a Persian named Martiya claims to be its king, under an Elamite royal "
         "name. Darius sets out toward Elam, and the Elamites, afraid of him, kill Martiya themselves. Much of the top of "
         "this column is worn; King and Thompson restore it from the Elamite and Babylonian versions, and those words "
         "are shown faded.")
LEX = lex('behistun-02', 'behistun-03', 'behistun-04')
LEX.update({
 'asabâribiš': [('asabāra-', 'horseman, rider (instrumental plural asabāribiš; asa- “horse” + bar- “carry”)')],
 'agarbâyam': [('agarbāyam', 'I seized, I took (grab- “seize”, 1st person imperfect)')],
 'âham': [('āham', 'I was (ah- “be”, 1st person imperfect)')],
 'yâtâ': [('yātā', 'until; while, as long as')],
 'imâ': [('imā', 'these (plural of ima-)')],
 'hacâma': [('hacā', 'from (with the ablative)'), ('-ma', 'me (enclitic ablative)')],
 'Uvaja': [('Ūvja-', 'Elam (King and Thompson read Uvaja)')],
 'Athurâ': [('Aθurā-', 'Assyria; in Persian use, northern Mesopotamia')],
 'Mudrâya': [('Mudrāya-', 'Egypt (restored here from the Elamite version)')],
 'Parthava': [('Parθava-', 'Parthia, the land south-east of the Caspian')],
 'Marguš': [('Margu-', 'Margiana, the oasis of Merv (nominative Marguš)')],
 'Thataguš': [('Θatagu-', 'Sattagydia, a land in the east, probably in today’s Afghanistan (nominative Θataguš)')],
 'Saka': [('Saka-', 'the Scythians, the horse peoples of the steppe')],
 'Martiya': [('Martiya-', 'Martiya, a Persian rebel in Elam (the name is the word martiya- “man”)')],
 'Martiyam': [('Martiyam', 'Martiya (accusative)')],
 'Cicikhrâiš': [('Cicixri-', 'Cicixri, father of Martiya (genitive Cicixrāiš)')],
 'Kuganakâ': [('Kuganakā-', 'Kuganaka, a town in Persia, not otherwise known')],
 'adâraya': [('adāraya', 'held; here: lived, stayed (dar- “hold”, imperfect)')],
 'Imaniš': [('Imani-', 'Imani, an Elamite royal name (Elamite Ummanniš), taken by Martiya')],
 'adakaiy': [('adakaiy', 'at that time, then')],
 'ašnaiy': [('ašnaiy', 'near, close by (locative used as an adverb)')],
 'atarsa': [('atarsa', 'feared, were afraid (tars- “fear”, imperfect)')],
 'agarbâya': [('agarbāya', 'seized, took (grab- “seize”, 3rd person imperfect)')],
 'hyašâm': [('hya', 'who (relative)'), ('-šām', 'of them (enclitic genitive plural)')],
 'mathišta': [('maθišta-', 'greatest; the chief, the leader')],
 'utâšim': [('utā', 'and'), ('-šim', 'him (enclitic accusative)')],
 'avâjana': [('avājana', 'they killed (ava + jan- “strike, kill”, 3rd person plural imperfect; the final n is not written)')],
})
def W(s):
    return [(w, LEX[w]) for w in s.split()]
TDK = 'thâtiy Dârayavauš khšâyathiya '
UNITS = [
 {'ln': 20, 'p': True, 'words': W(TDK + 'pasâva Naditabira hadâ kamnaibiš asabâribiš abiy Bâbirum ašiyava'),
  'l': 'Declares Darius the-king: afterwards Nidintu-Bel with few horsemen to Babylon went.',
  'i': 'Darius the king declares: Then Nidintu-Bel fled with a few horsemen to Babylon.',
  'n': ('Column II begins. kamnaibiš asabāribiš, “with few horsemen”: both words are instrumental plurals, the '
        'case used with hadā “with”. asabāra- is “horse-rider”, asa- “horse” + bar- “carry”. Darius says only that he '
        '“went”; the fleeing is clear from the context.')},
 {'ln': 20, 'words': W('pasâva adam Bâbirum ašiyavam vašnâ Auramazdâha utâ Bâbirum agarbâyam utâ avam Naditabiram agarbâyam'),
  'l': 'Afterwards I to-Babylon went; by-the-will of-Ahuramazda both Babylon I-seized and that Nidintu-Bel I-seized.',
  'i': 'Then I went to Babylon. By the will of Ahuramazda I took Babylon and I captured that Nidintu-Bel.',
  'n': ('utā … utā, “both … and”. The same verb, agarbāyam “I seized”, serves for taking a city and capturing a '
        'man. Most of “by the will of Ahuramazda” is restored here.')},
 {'ln': 20, 'words': W('pasâva avam Naditabiram adam Bâbirauv avâjanam'),
  'l': 'Afterwards that Nidintu-Bel I in-Babylon killed.',
  'i': 'Then I killed that Nidintu-Bel in Babylon.',
  'n': ('The Babylonian revolt, which began in §16, ends here. Babylonian business documents dated to the reign of '
        'this “Nebuchadnezzar” cover only a few months at the end of 522 BC.')},
 {'ln': 21, 'p': True, 'words': W(TDK + 'yâtâ adam Bâbirauv âham imâ dahyâva tyâ hacâma hamitriyâ abava'),
  'l': 'Declares Darius the-king: while I in-Babylon was, these lands which from-me rebellious became:',
  'i': 'Darius the king declares: While I was in Babylon, these are the lands that rose against me:',
  'n': ('yātā, “until” elsewhere, here means “while”. hacāma is hacā “from” with the enclitic -ma “me”: “rebellious '
        'from me”, that is, in revolt against me. The list follows with no verb.')},
 {'ln': 21, 'words': W('Pârsa Uvaja Mâda Athurâ Mudrâya Parthava Marguš Thataguš Saka'),
  'l': 'Persia, Elam, Media, Assyria, Egypt, Parthia, Margiana, Sattagydia, Scythia.',
  'i': 'Persia, Elam, Media, Assyria, Egypt, Parthia, Margiana, Sattagydia and the Scythians.',
  'n': ('Nine lands, from the heart of the empire (Persia, Media) to its edges (Egypt, the Scythians). Egypt is '
        'restored from the Elamite version; most of Assyria and part of Parthia are restored too. The rest of the '
        'inscription tells how each was won back, though not in the order of this list.')},
 {'ln': 22, 'p': True, 'words': W(TDK + 'I martiya Martiya nâma Cicikhrâiš putra Kuganakâ nâma vardanam Pârsaiy avadâ adâraya'),
  'l': 'Declares Darius the-king: 1 man, Martiya by-name, of-Cicixri son, Kuganaka by-name a-town in-Persia, there he-dwelt.',
  'i': 'Darius the king declares: A man named Martiya, son of Cicixri, lived in a town in Persia called Kuganaka.',
  'n': ('Martiya is simply the word martiya- “man”, used as a name: “a man named Man”. adāraya, “held”, here means '
        '“held himself, stayed”. Much of this line is restored from the other versions. This rebel is a Persian.')},
 {'ln': 22, 'words': W('hauv udapatatâ Uvajaiy kârahyâ avathâ athaha adam Imaniš amiy Uvajaiy khšâyathiya'),
  'l': 'He rose-up in-Elam; to-the-people thus he-said: “I Imani am, in-Elam king.”',
  'i': 'He rose up in Elam and said to the people: “I am Imani, king in Elam.”',
  'n': ('A Persian claiming the Elamite throne takes an Elamite royal name: Imani is Elamite Ummanniš, and the Elamite '
        'version of the inscription calls him that. As with Açina in §16, Darius uses aθaha “said”, not adurujiya “lied”, the word he used for Nidintu-Bel.')},
 {'ln': 23, 'p': True, 'words': W(TDK + 'adakaiy adam ašnaiy âham abiy Uvajam'),
  'l': 'Declares Darius the-king: at-that-time I near was to Elam.',
  'i': 'Darius the king declares: At that time I was close to Elam.',
  'n': ('adakaiy “at that time” and ašnaiy “near” are both old locatives used as adverbs. King and Thompson '
        'translate “I was friendly with Susiana”; the sense “near, on the way to” is now preferred.')},
 {'ln': 23, 'words': W('pasâva hacâma atarsa Uvajiyâ avam Martiyam agarbâya hyašâm mathišta âha utâšim avâjana'),
  'l': 'Afterwards of-me were-afraid the-Elamites; that Martiya they-seized, who-of-them chief was, and-him they-killed.',
  'i': 'Then the Elamites grew afraid of me. They seized Martiya, who was their leader, and killed him.',
  'n': ('hacāma atarsa, “feared from me”: Old Persian fears “from” someone. hyašām is hya “who” + -šām “of them”: '
        '“who was the chief of them”. maθišta- “greatest” is the word for a leader or commander. The verbs are 3rd person plural. The final -n of the ending is not written, so atarsa(n) and agarbāya(n) look like singulars, as in §16; but avājana(n) “they killed” differs in writing from avāja “he killed”. The second Elamite revolt ends without a battle.')},
]
