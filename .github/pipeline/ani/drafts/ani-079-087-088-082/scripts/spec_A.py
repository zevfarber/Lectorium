# spec_A.py — Spell 79, title and first half: words w0..w115 (Plate 26, lines 1-12)

M = ('m', 'em', 'p:m', 'm:0')
N = ('n', 'en', 'p:n', 'ny:0')                                      # genitive n 'of'
NB = ('nb', 'neb', 'p:nb', 'nb:0')
PT = ('pt', 'pet', 'p:p p:t d', 'pt:0-2')                                   # Q3 X1 N1
NTRW = ('nṯrw', 'netjeru', 'l:nṯr d d', 'nṯr:0-2')                         # R8 Z1 Z2
PSDT = ('psḏt', 'pesedjet', 'l:psḏ p:t', 'psḏt:0-1')                        # X6 X1
IMYW = ('imyw', 'imyu', 'c:i p:im d', 'imy:0-2')                            # M17 Z11 Z1
KHPR = ('ḫpr', 'kheper', 'p:ḫpr c:r', 'ḫpr:0-1')                            # L1 D21
IND = ('ind', 'inedj', 'p:i p:nḏ c:ḏ c:d', 'ind:0-3')                       # M17 Aa27 I10 D46
HRTN = ('ḥr·tn', 'herten', 'l:ḥr d s:·t s:n d', 'ḥr:0-1 ·tn:2-4')           # D2 Z1 X1 N35 Z2
INNI = ('in·n·i', 'ineni', 'p:in c:n p:n s:·i', 'ini:0-1 sḏm·n·f:2 ·i:3')  # W25 N35 N35 A1
NTJN = ('n·ṯn', 'entjen', 'p:n s:·ṯ s:n d', 'n:0 ·tn:1-3')                  # N35 + V13 N35 Z2
RKHKWI = ('rḫ·kwi', 'rekhkwi', 'p:r p:ḫ d s:·k s:w s:i', 'rḫ:0-2 ·kwi:3-5')  # D21 Aa1 Y1a V31 G43 Z1
TJN = ('ṯn', 'tjen', 'p:ṯ p:n d', 'ṯn:0-2')                                 # V13 N35 Z2
RKH = ('rḫ', 'rekh', 'p:r p:ḫ d', 'rḫ:0-2')                                 # D21 Aa1 Y1a
ATA = ('ꜣtꜣ', 'ata', 'p:ꜣ p:t p:ꜣ d', 'ꜣtꜣ:0-3')                             # G1 X1 G1 Z1

HINTS = {
 'swꜣḏ': "to make flourish, make green, keep fresh (causative verb of wꜣḏ 'be green, flourish'; written with the bolt s and the papyrus stem wꜣḏ; Budge: seuat', 'making to flourish')",
 'styt': "what is sown, seed (?) (noun f.; written with the sign of sti 'pour out, shoot', t, two reeds, t and a land classifier; reading and sense doubtful; Budge: satit, 'that which is sown')",
 'bd': "a cleansing substance, a kind of natron or salt (?) (noun; written b-d with grain classifiers; the sense is not secure; Budge: bet, 'perfume')",
 'ꜣtꜣ': "a word Budge reads as 'not', not otherwise known (negative word?; written vulture–t–vulture with a stroke; perhaps a garbled negative; reading and sense doubtful; Budge: ata, 'not')",
}

BROADEN = {
 'qbḥ': "also qbḥw, Qebehu, 'the Cool Waters', a watery region of the sky or the world beyond where gods dwell (place name; written q-b-ḥ-w with the libation vase, water, a water-bird and the hill-country as classifiers; Budge: qebḥu)",
 'sfḫ': "a second word of the same spelling: to loosen, release, put away (verb; written with the cord and the walking legs as classifiers; sfḫ·n·i 'I have put away')",
 'r': "also written with the reed before the mouth, ir, before a suffix (ir·ṯn 'against you')",
 'bꜣ': "also to be a ba, have the power of a ba (verb; stative bꜣ·kwi 'I am a ba')",
 'nty': "also, with the papyrus-roll classifier, a noun 'what is, that which exists' (nb nty 'lord of what is')",
 'šnyt': "also, with the house classifier, the court, the circuit around a god where his entourage stands (?) (place; Budge: śenit, 'abode')",
}

UNITS = [
# 0  w0-w10  the title
{'p': True,
 'l': "spell · of · being · among · the-Ennead · of-the-gods · becoming · as · a-great-one · of · the-tribunal",
 'i': "Spell for being among the Ennead of the gods, and for becoming a great one of the tribunal.",
 'n': "The title of Spell 79, in black: Budge prints no overline over it. rꜣ 'spell' is the mouth with a stroke, the logogram; n 'of' is water, the genitive. wnn 'being' is the hare wn (E34) with two waters n, the second written for the doubled n of wnn: the infinitive. m 'among' is the owl. psḏt 'the Ennead' is a round loaf crossed by a line (X6, approximate), the sign that writes psḏ 'nine', with t; nṯrw 'the gods' is the flag nṯr with a stroke and three plural strokes. ḫpr 'becoming' is the scarab ḫpr (L1) with r as complement, again an infinitive, and m here is 'as'. wr 'great one' is the swallow wr with r and a standing man with a staff (A21, approximate), the classifier of an official; Budge's numeral 2 stands inside this word, between the mouth and the man, and the word keeps line 1. n 'of'. ḏꜣḏꜣt 'tribunal' is the fire-drill ḏꜣ (U28, approximate) twice, with a small pot (W24) and t between them and a sign coded N1, the seated god and a stroke after: the W24 and N1 are not read, as in the published parts. The ḏꜣḏꜣt is the council of gods that sits in judgement; the spell lets the dead man take his seat among them as one of their chiefs.",
 'words': [
  (0, 'rꜣ', 'ra', 'l:rꜣ d', 'rꜣ:0-1'),
  (1,) + N,
  (2, 'wnn', 'wenen', 'p:wn c:n p:n', 'wnn:0-2'),
  (3,) + M,
  (4,) + PSDT,
  (5,) + NTRW,
  (6,) + KHPR,
  (7,) + M,
  (8, 'wr', 'wer', 'p:wr c:r d', 'wr:0-2'),
  (9,) + N,
  (10, 'ḏꜣḏꜣt', 'djadjat', 'p:ḏꜣ d p:t p:ḏꜣ d d d', 'ḏꜣḏꜣt:0-6'),
 ]},
# 1  w11-w16  He says: hail to you, Atum
{'p': True,
 'l': "(in) · says-he · hail · to-your-face · Atum · lord · of-heaven",
 'i': "He says: Hail to you, Atum, lord of heaven,",
 'n': "in is the reed and water; Budge leaves it without English. It may be the particle in, or the verb in 'say' set before a second verb of saying; neither changes the sense, and the reading is doubtful. ḏd·f 'he says' is the cobra ḏ, the hand d and the horned viper f: the suffix pronoun ·f 'he' joined to the verb ḏd, a sḏm·f; the papyrus does not name Ani here, but 'he' is Ani. ind ḥr·k 'hail to you': ind is the reed i, the sign nḏ (Aa27, approximate), the cobra ḏ and a hand d (D46, approximate; it could be a roll) as complements; ḥr·k is the face ḥr with its stroke and the basket k, the suffix 'you, your' (one person): literally 'greetings to your face', the formula of greeting. Budge prints ànet'-ḥrà-k as one group; it is split into ind and ḥr·k, as in the published parts. itm 'Atum' is t, the sledge tm (U15), a low flat sign coded Aa15 (m, approximate) and the seated god; the reed i of the name is not written (Budge: Temu). nb pt 'lord of heaven': the basket nb, and the mat p with t over the sky sign. Atum, the creator of Heliopolis, is addressed first as the head of the Ennead the dead man wishes to join.",
 'words': [
  (11, 'in', 'in', 'p:i p:n', 'in:0-1'),
  (12, 'ḏd·f', 'djedef', 'p:ḏ p:d s:·f', 'ḏd:0-1 ·f:2'),
  ((13, 0, 4),) + IND,
  ((13, 4, 7), 'ḥr·k', 'herek', 'l:ḥr d s:·k', 'ḥr:0-1 ·k:2'),
  (14, 'itm', 'Atum', 'c:t p:tm c:m d', 'itm:0-3'),
  (15,) + NB,
  (16,) + PT,
 ]},
# 2  w17-w23  creator of what exists
{'l': "who-created · of-what-exists · who-came-forth · from · the-earth · who-brings-into-being · what-is-sown(?)",
 'i': "who created what exists, who came forth from the earth, who brings into being what is sown (?),",
 'n': "qmꜣ 'creator' is the hill q (N29) and the throw-stick qmꜣ (T14, approximate), with m (Aa15, approximate), the vulture ꜣ and the owl m as complements, a plant with a bird among its stems (M15, approximate) and Y1a as classifiers: the active participle, 'who created', with wnnt as its object. wnnt 'what exists' is the hare wn, two waters n, t, a roll and plural strokes: the feminine participle of wnn used as a noun, 'that which is'. pr 'who came forth' is the house pr with r and the walking legs; it is taken as another epithet of Atum, who rose from the earth at the beginning; it could also describe what exists, 'which comes forth from the earth'. tꜣ 'earth' is the land sign (N16, approximate). sḫpr 'who brings into being' is the bolt s (said s) and the scarab with r: the causative of ḫpr. styt is a stem pierced by an arrow (F29, approximate), the sign of sti 'pour out', with t, two reeds, t and a land sign (N16, approximate) over plural strokes; Budge reads 'that which is sown'. The word is not otherwise known in the published parts and its reading and sense are doubtful. The creator is praised as maker both of all that is and of the crops that rise from the soil.",
 'words': [
  (17, 'qmꜣ', 'qema', 'c:q p:qmꜣ c:m c:ꜣ c:m d d', 'qmꜣ:0-6'),
  (18, 'wnnt', 'wenenet', 'p:wn c:n p:n p:t d d', 'wnn:0-5'),
  (19, 'pr', 'peri', 'p:pr c:r d', 'pri:0-2'),
  (20,) + M,
  (21, 'tꜣ', 'ta', 'l:tꜣ', 'tꜣ:0'),
  (22, 'sḫpr', 'sekheper', 'p:z p:ḫpr c:r', 'sḫpr:0-2'),
  (23, 'styt', 'setyt', 'p:st c:t p:i p:i p:t d d', 'styt:0-6'),
 ]},
# 3  w24-w29  lord of what is, who bore the gods
{'l': "lord · of-what-is · who-bore · the-gods · god · great",
 'i': "lord of what is, who bore the gods, the great god,",
 'n': "nb 'lord' again. nty is water n, t and two strokes y, the usual spelling of the relative word nty 'who, which', here with a roll and a stroke as classifiers: used as a noun, 'what is', and nb nty is 'lord of what is'; Budge reads 'things which shall be', which the signs do not show. ms 'who bore' is the three fox-skins ms (F31) with s as complement: the participle of msi 'give birth'. nṯrw 'the gods' as in the title. nṯr ꜥꜣ 'the great god' is the flag with the seated god, then the column ꜥꜣ (O29, approximate) with the low flat sign U15 written for ꜥ as complement, as in the published parts. Atum is the father of the gods: from him came the first pair and through them the rest of the Ennead.",
 'words': [
  (24,) + NB,
  (25, 'nty', 'nety', 'p:n p:t p:y d d', 'nty:0-4'),
  (26, 'ms', 'mes', 'p:ms c:s', 'msi:0-1'),
  (27,) + NTRW,
  (28, 'nṯr', 'netjer', 'l:nṯr d', 'nṯr:0-1'),
  (29, 'ꜥꜣ', 'aa', 'p:ꜥꜣ c:ꜥ', 'ꜥꜣ:0-1'),
 ]},
# 4  w30-w35  who came into being by himself
{'l': "who-came-into-being · by-himself · lord · of-life · who-makes-flourish · the-common-folk",
 'i': "who came into being by himself, lord of life, who makes the people flourish!",
 'n': "Budge's numeral 4 stands before ḫpr. ḫpr is the scarab with r: the participle 'who came into being'. ḏs·f 'by himself' is the cobra ḏ, the bolt s (said s) and the suffix ·f 'his': ḏs 'self'. nb ꜥnḫ 'lord of life': the ankh ꜥnḫ with n and ḫ as complements. swꜣḏ is the bolt s with a papyrus stem wꜣḏ (M14, approximate; a cobra coils round it in the type) and Y1a: the causative of wꜣḏ 'be green', 'who makes flourish'. rḫyt 'the common folk' is r, ḫ and two reeds y spelling the word out before the lapwing (G23, approximate), which writes it, with a kneeling man and a stroke as classifiers. Atum brought himself into being out of the primeval waters, and from him comes the life that keeps people thriving.",
 'words': [
  (30,) + KHPR,
  (31, 'ḏs·f', 'djesef', 'p:ḏ p:z s:·f', 'ḏs:0-1 ·f:2'),
  (32,) + NB,
  (33, 'ꜥnḫ', 'ankh', 'p:ꜥnḫ c:n c:ḫ', 'ꜥnḫ:0-2'),
  (34, 'swꜣḏ', 'sewadj', 'p:z l:wꜣḏ d', 'swꜣḏ:0-2'),
  (35, 'rḫyt', 'rekhyt', 'c:r c:ḫ c:i c:i l:rḫyt d d', 'rḫyt:0-6'),
 ]},
# 5  w36-w41  hail to you, lords of pure things
{'l': "hail · to-your-face · lords · of-things · pure · hidden · of-seats",
 'i': "Hail to you, lords of pure things, whose seats are hidden!",
 'n': "Now the speaker turns to the gods as a group. ind ḥr·tn is written as in line 2 (again one group in Budge, split here), but the suffix is ·tn 'you, your' (plural): t over water n over the three plural strokes, said -ten. nbw 'lords' is the basket nb with the chick w, the plural ending. ḫt 'things' is the placenta ḫ and t over a roll and plural strokes. wꜥb 'pure' is the leg with a jar spouting water (D60, approximate), the logogram wꜥb, with three water lines as classifier (Budge: āb): ḫt wꜥb, 'pure things', the clean offerings. ḥꜣpw is a plant (M16, approximate) for ḥꜣ with the vulture ꜣ as complement, the mat p, the chick w and a fringed cloth (S28, approximate) and a stroke as classifiers: the plural participle of ḥꜣp 'hide, cover', passive in sense, set before a noun that says in what respect: ḥꜣpw st 'hidden of seats', 'whose seats are hidden', the same build as imnw irw 'hidden of forms' in the next line. st 'seats, dwellings' is the throne st (Q1) with t and the house; no suffix is needed in this construction. The gods of the Ennead are unseen: their places are hidden from those who are not of their number.",
 'words': [
  ((36, 0, 4),) + IND,
  ((36, 4, 9),) + HRTN,
  (37, 'nbw', 'nebu', 'p:nb p:w', 'nb:0-1'),
  (38, 'ḫt', 'khet', 'p:ḫ p:t d d', 'ḫt:0-3'),
  (39, 'wꜥb', 'wab', 'l:wꜥb d', 'wꜥb:0-1'),
  (40, 'ḥꜣpw', 'hapu', 'p:ḥꜣ c:ꜣ p:p p:w d d', 'ḥꜣp:0-5'),
  (41, 'st', 'set', 'p:st c:t d d', 'st:0-3'),
 ]},
# 6  w42-w52  lords of eternity, hidden of forms
{'l': "hail · to-your-face · lords · (r) · of · eternity · hidden · of-forms · not(?) · known · the-place · where-they-are · there",
 'i': "Hail to you, lords of eternity, whose forms are hidden and the place where they dwell unknown (?)!",
 'n': "Budge's numeral 5 stands before the previous word, so this line begins with st. ind ḥr·tn and nbw (here with a stroke) as before. Budge's group er is the mouth r with water n under it; it is split here into r and n. n nḥḥ is 'of eternity'; the r is not explained (perhaps 'lords for eternity', with n written as well), and it is left untranslated. nḥḥ 'eternity' is the guinea-fowl nḥ (G21, approximate) with the wick ḥ, the sun as classifier, and the second wick. imnw 'hidden' is the reed i, the game-board mn (Y5) with n, the pot nw (W24) and the chick w spelling out the ending -nw, with a man with hand to his head (A26, approximate), Y1a and a stroke as classifiers: the passive participle of imn 'hide' before the noun it qualifies, 'hidden of forms'. irw 'forms' is the reed, the eye ir, r, w and a stroke. ꜣtꜣ is two vultures with t between them (Budge: ata, 'not'): no negative word is spelled so, and the sense here needs one ('not known'); it may be a garbled negative, and the reading is doubtful. rḫ is 'know', the mouth r, the placenta ḫ and Y1a, taken as passive in sense, 'known'. bw 'the place' is the foot b and the chick w. ntt·sn im 'where they are': ntt is n with two t, the relative word nty in its feminine form (after the masculine bw one would expect nty; the scribe writes ntt), with the suffix ·sn 'they' (the bolt s, said s, and water n over plural strokes); im 'there' is the reed and the owl. The gods' true forms and dwelling are secret; to know them, as the speaker will claim, is to belong among them.",
 'words': [
  ((42, 0, 4),) + IND,
  ((42, 4, 9),) + HRTN,
  (43, 'nbw', 'nebu', 'p:nb p:w d', 'nb:0-2'),
  ((44, 0, 1), 'r', 'er', 'p:r', 'r:0'),
  ((44, 1, 2),) + N,
  (45, 'nḥḥ', 'neheh', 'p:nḥ c:ḥ d p:ḥ', 'nḥḥ:0-3'),
  (46, 'imnw', 'imenu', 'p:i p:mn c:n c:nw c:w d d d', 'imn:0-7'),
  (47, 'irw', 'iru', 'c:i p:ir c:r p:w d', 'irw:0-4'),
  (48,) + ATA,
  (49,) + RKH,
  (50, 'bw', 'bu', 'p:b p:w', 'bw:0-1'),
  (51, 'ntt·sn', 'netetsen', 'p:n p:t p:t s:·z s:n d', 'nty:0-2 ·sn:3-5'),
  (52, 'im', 'im', 'p:i p:m', 'im:0-1'),
 ]},
# 7  w53-w66  hail to you, gods of Qebehu, of the West, the Ennead in heaven
{'l': "hail · to-your-face · gods · who-are-in · the-court · of-Qebehu · gods · who-are-in · the-West · the-Ennead · of-the-gods · who-are-in · the-inside · of-heaven",
 'i': "Hail to you, gods who are in the court of Qebehu, gods who are in the West, and the Ennead of the gods who are within heaven!",
 'n': "Budge's numeral 6 stands before ind. Budge prints ind and ḥr·ṯn as two groups here, as they are kept. The suffix is now written ·ṯn, with the tethering rope ṯ (V13) for t: the older form of the same plural 'you, your', said -tjen. imyw 'who are in' is the reed and the crossed planks im (Z11) with a stroke: the nisba imy of m 'in', plural. šnyt is the cord šn (V7, approximate) with n, two reeds, t and the house: the word for a god's entourage, here with the house as classifier, so the court or circuit where they stand (Budge: 'abode'); the sense is not secure. qbḥw 'Qebehu' is q, b, ḥ and w spelled out, then the libation vase (W15, approximate), water, a long-necked bird (G38, approximate), a stroke and the hill-country (N25, approximate) as classifiers: 'the Cool Waters', a region of the beyond. imntt 'the West' is the emblem of the West (R14) with two t and the hill-country. psḏt nṯrw 'the Ennead of the gods' as in the title. ẖnw 'the inside' is the belly ẖ (F32), water n, the pot nw and the house; Budge's numeral 7 stands inside this word, before the pot, and it keeps line 6. pt 'heaven'. The speaker greets every company of gods in turn: those of the cool waters, of the West where the dead go, and of the sky.",
 'words': [
  (53,) + IND,
  (54, 'ḥr·ṯn', 'hertjen', 'l:ḥr d s:·ṯ s:n d', 'ḥr:0-1 ·tn:2-4'),
  (55,) + NTRW,
  (56,) + IMYW,
  (57, 'šnyt', 'shenyt', 'p:šn c:n p:i p:i p:t d', 'šnyt:0-5'),
  (58, 'qbḥw', 'qebehu', 'p:q p:b p:ḥ p:w d d d d d', 'qbḥ:0-8'),
  (59,) + NTRW,
  (60,) + IMYW,
  (61, 'imntt', 'imentet', 'p:imnt c:t p:t d', 'imntt:0-3'),
  (62,) + PSDT,
  (63,) + NTRW,
  (64,) + IMYW,
  (65, 'ẖnw', 'khenu', 'p:ẖ c:n p:nw d', 'ẖnw:0-3'),
  (66,) + PT,
 ]},
# 8  w67-w69  see, I have come; I know you
{'l': "see-you · me · have-come-I · know-I · you",
 'i': "See, I have come; I know you.",
 'n': "Budge's group mā-θen-uà is split into m·ṯn and wi. m·ṯn is the owl m with the arm (not read; Budge reads mā) and ·ṯn: the particle mk 'see, behold' in its plural form, since several gods are addressed (Budge: 'grant ye'). wi 'me' is the chick w with a stroke for the seated man: the dependent pronoun, standing after the particle as its subject. ii·kwi is two reeds ii with the walking legs (D54, approximate) and the stative ending ·kwi 'I' (the basket k, the chick w and a stroke for the seated man): the stative says the action is done and the state stands, 'I have come, I am here'. Budge's reχ-k-θen is split into rḫ·kwi and ṯn. rḫ·kwi 'I know' is the mouth r, the placenta ḫ and Y1a with only the basket k of the ending written, as once in the published parts: the stative of rḫ 'know'. ṯn 'you' is the rope ṯ and water n over plural strokes: the plural dependent pronoun, object of the verb. To know a god, and above all his name, gives power to approach him.",
 'words': [
  ((67, 0, 4), 'm·ṯn', 'metjen', 'p:m d s:·ṯ s:n', 'mk:0-1 ·tn:2-3'),
  ((67, 4, 6), 'wi', 'wi', 'p:w d', 'wi:0-1'),
  (68, 'ii·kwi', 'iikwi', 'p:i p:i d s:·k s:w s:i', 'ii:0-2 ·kwi:3-5'),
  ((69, 0, 4), 'rḫ·kwi', 'rekhkwi', 'p:r p:ḫ d s:·k', 'rḫ:0-2 ·kwi:3'),
  ((69, 4, 7),) + TJN,
 ]},
# 9  w70-w75  I am pure, divine, strong
{'l': "pure-am-I · divine-am-I · strong-am-I · a-ba-am-I · mighty-am-I · an-akh-am-I",
 'i': "I am pure, I am divine, I am strong, I am a ba, I am mighty, I am an akh.",
 'n': "Six statives, each with the ending ·kwi (k, w and a stroke): verbs of quality in the stative say what the speaker now is. wꜥb·kwi 'I am pure': the jar-and-leg wꜥb (D60, approximate) with the water lines. nṯr·kwi 'I am divine': the flag with t and r as complements and a roll, the verb nṯri. wsr·kwi 'I am strong': the dog's head wsr (F12) with s and r, and the low flat sign U15, not read (Budge gives it no sound; it is taken as a classifier). bꜣ·kwi 'I am a ba': the jabiru bꜣ (G29), the noun made a verb. Budge's numeral 8 stands before sḫm·kwi. sḫm·kwi 'I am mighty': the sceptre sḫm (S42, approximate) with m and U15, again not read, as in Spell 86. ꜣḫ·kwi 'I am an akh': the crested ibis ꜣḫ with ḫ and a roll. Purity, divinity, strength, the ba and the akh are the qualities that admit a dead man to the company of gods.",
 'words': [
  (70, 'wꜥb·kwi', 'wabkwi', 'l:wꜥb d s:·k s:w s:i', 'wꜥb:0-1 ·kwi:2-4'),
  (71, 'nṯr·kwi', 'netjerkwi', 'p:nṯr c:t c:r d s:·k s:w s:i', 'nṯri:0-3 ·kwi:4-6'),
  (72, 'wsr·kwi', 'weserkwi', 'p:wsr c:s c:r d s:·k s:w s:i', 'wsr:0-3 ·kwi:4-6'),
  (73, 'bꜣ·kwi', 'bakwi', 'l:bꜣ s:·k s:w s:i', 'bꜣ:0 ·kwi:1-3'),
  (74, 'sḫm·kwi', 'sekhemkwi', 'p:sḫm c:m d s:·k s:w s:i', 'sḫm:0-2 ·kwi:3-5'),
  (75, 'ꜣḫ·kwi', 'akhkwi', 'p:ꜣḫ c:ḫ d s:·k s:w s:i', 'ꜣḫ:0-2 ·kwi:3-5'),
 ]},
# 10  w76-w81  I have brought you bd, incense and natron
{'l': "have-brought-I · to-you · bd · incense · natron",
 'i': "I have brought you bd, incense and natron.",
 'n': "in·n·i 'I have brought' is the pot in (W25, approximate) with n as complement, then water n, the n of the sḏm·n·f, the verb form of a completed action, and the seated man, the suffix ·i 'I'. Budge's n and θen are joined into one word, n·ṯn 'to you': the preposition n with the suffix ·ṯn. bd is the foot b, a hand d, a tall ear-shaped sign coded Aa2 (approximate; it may be an ear of grain) and grains over plural strokes; Budge reads 'perfume'. It is a cleansing substance, perhaps a kind of natron; the sense is not secure. snṯr 'incense' is written with the flag nṯr first, then a fire-drill sign (U28, approximate) for ṯ, water n and r, all three complements of the god-sign, and the bolt s (said s), with grains as classifiers: the honorific order puts the god-sign at the head of the word, as in Spell 133; it means 'what makes divine'. ḥsmn 'natron' is the wick ḥ, s, the game-board mn (Y5, approximate) with n, and grains and a stroke. Incense and natron purify; the speaker brings the offerings of the temple rite to the gods he would join.",
 'words': [
  (76,) + INNI,
  ([77, 78],) + NTJN,
  (79, 'bd', 'bed', 'p:b p:d d d d', 'bd:0-4'),
  (80, 'snṯr', 'senetjer', 'l:nṯr c:ṯ c:n c:r p:z d d d', 'snṯr:0-7'),
  (81, 'ḥsmn', 'hesmen', 'p:ḥ p:s p:mn c:n d d', 'ḥsmn:0-5'),
 ]},
# 11  w82-w84  drive out what is in your hearts against me
{'l': "drive-out-you · what-is · [in] · your-hearts · against-me",
 'i': "May you drive out what is in your hearts against me!",
 'n': "dr·ṯn is the hand d (the type may show the sign ḏr, M36), r and U15 as classifier, with the suffix ·ṯn: a sḏm·f with a wish, 'may you drive out', said to the gods as a request. The same signs could be the imperative dr followed by the plural pronoun ṯn, 'drive out, you!' (Budge: 'Destroy ye'); the sense is the same. Budge prints netet àbu-θen as one group; it is split into ntt and ib·ṯn. ntt 'what is' is n with two t, the feminine of nty used as a noun. ib·ṯn 'your hearts' is the heart-jar ib (F34) with two strokes and ·ṯn; Budge's numeral 9 stands inside the group, before ·ṯn, and the words keep line 8. The preposition m 'in' is not written between ntt and ib·ṯn; Budge supplies it, and the sense needs it. im·i 'against me' is the reed, the owl m and the seated man: the preposition m takes the form im before a suffix. The speaker asks the gods to put away any hostility they hold against a newcomer.",
 'words': [
  (82, 'dr·ṯn', 'dertjen', 'p:d p:r d s:·ṯ s:n d', 'dr:0-2 ·tn:3-5'),
  ((83, 0, 3), 'ntt', 'netet', 'p:n p:t p:t', 'nty:0-2', {'q': '0:1*2'}),
  ((83, 3, 9), 'ib·ṯn', 'ibtjen', 'l:ib d d s:·ṯ s:n d', 'ib:0-2 ·tn:3-5', {'q': '0:1-2-3:4:5'}),
  (84, 'im·i', 'imi', 'p:i p:m s:·i', 'm:0-1 ·i:2'),
 ]},
# 12  w85-w94  I have come and driven out the evil
{'l': "have-come-I · have-driven-out-I · evil · all · which-is-in · your-hearts · have-put-away-I · wrong · against-you",
 'i': "I have come, I have driven out all the evil that is in your hearts, I have put away the wrong done against you.",
 'n': "ii·n·i 'I have come' is the sign ii (M18, a reed with walking legs), a reed as complement and the walking legs (D54, approximate) as classifier, then water n and the seated man: the sḏm·n·f. dr·n·i 'I have driven out' is written like dr·ṯn above, with n and ·i. ḏwt 'evil' is the mountain ḏw (N26, approximate) with t and w, the sparrow (G37) of bad things and plural strokes. nbt 'all' is the basket nb with t, agreeing with ḏwt. imy 'which is in' is the reed and im with a stroke. ib·ṯn 'your hearts' is the heart and stroke with t and ·ṯn: the t after the heart is not explained (perhaps the feminine t of imyt, written after the noun), and it is left out of the reading. sfḫ·n·i 'I have put away' is the bolt s (said s), the viper f, the placenta ḫ, a looped cord (V12, approximate) and the walking legs as classifiers, with n and ·i: sfḫ 'loosen, release'. isft 'wrong' is the reed, s, f, t, the sparrow and a stroke. Budge's numeral 10 stands before ir·ṯn. ir·ṯn 'against you' is the reed and the mouth, ir, a spelling of the preposition r before a suffix found in later copies, with ·ṯn; Budge reads 'my sins against you', but no 'my' is written. Having asked, the speaker states that it is done: no enmity is left between him and the gods.",
 'words': [
  (85, 'ii·n·i', 'iieni', 'p:ii c:i d p:n s:·i', 'ii:0-2 sḏm·n·f:3 ·i:4'),
  (86, 'dr·n·i', 'dereni', 'p:d p:r d p:n s:·i', 'dr:0-2 sḏm·n·f:3 ·i:4'),
  (87, 'ḏwt', 'djut', 'p:ḏw p:t c:w d d', 'ḏw:0-4'),
  (88, 'nbt', 'nebet', 'p:nb p:t', 'nb:0-1'),
  (89, 'imy', 'imy', 'c:i p:im d', 'imy:0-2'),
  (90, 'ib·ṯn', 'ibtjen', 'l:ib d p:t s:·ṯ s:n d', 'ib:0-2 ·tn:3-5'),
  (91, 'sfḫ·n·i', 'sefekheni', 'p:z p:f p:ḫ d d p:n s:·i', 'sfḫ:0-4 sḏm·n·f:5 ·i:6'),
  (92, 'isft', 'isefet', 'p:i p:s p:f p:t d d', 'isft:0-5'),
  ([93, 94], 'ir·ṯn', 'irtjen', 'p:i p:r s:·ṯ s:n d', 'r:0-1 ·tn:2-4'),
 ]},
# 13  w95-w103  I have brought you what is good, and Maat
{'l': "(iw) · have-brought-I · to-you · good-things · have-brought-up-I · to-you · maat",
 'i': "I have brought you what is good, I have offered up to you what is right.",
 'n': "iw is the reed and the chick w: the particle that opens a statement, not translated (Budge gives it no English). in·n·i n·ṯn as in line 8, the words n and ṯn again joined. nfrw 'good things' is the heart-and-windpipe nfr (F35) with f and r as complements, w and a stroke: the abstract plural nfrw, 'goodness, what is good'. sꜥr·n·i 'I have brought up' is the bolt s (said s), the low flat sign U15 for ꜥ, r, a balance-like sign (U38, approximate) as classifier, n and ·i: sꜥr, causative of ꜥr 'go up', is the word for presenting something to one above. n·ṯn joined once more. mꜣꜥt is the sickle mꜣ (U1) over U15 for ꜥ, t and the plinth mꜣꜥ (Aa11), with a roll and strokes: maat, what is right and true. To offer maat is the core of the temple rite: the speaker gives the gods the order by which they live.",
 'words': [
  (95, 'iw', 'iu', 'p:i p:w', 'iw:0-1'),
  (96,) + INNI,
  ([97, 98],) + NTJN,
  (99, 'nfrw', 'neferu', 'p:nfr c:f c:r p:w d', 'nfrw:0-4'),
  (100, 'sꜥr·n·i', 'sareni', 'p:z p:ꜥ p:r d p:n s:·i', 'sꜥr:0-3 sḏm·n·f:4 ·i:5'),
  ([101, 102],) + NTJN,
  (103, 'mꜣꜥt', 'maat', 'c:mꜣ c:ꜥ p:t p:mꜣꜥ d d', 'mꜣꜥt:0-5'),
 ]},
# 14  w104-w115  I know you, your names, your forms
{'l': "(iw)-I · know-I · you · know-I · your-names · know-I · your-forms · not(?) · known · brought-into-being · among-you",
 'i': "I know you, I know your names, I know your forms, which are not known (?) and which are brought into being among you.",
 'n': "iw·i is the reed, the chick w and the seated man ·i, the particle with the subject 'I'. rḫ·kwi 'I know' here ends in the basket k, t and the chick w (Budge: reχ-ketu) instead of k-w-i: the sense needs 'I know', the stative as in line 7, and the t is not explained; the spelling is doubtful. Budge's numeral 11 stands before ṯn 'you'. rḫ·kwi then has its full ending k-w-stroke. rn·ṯn 'your names' is r, n and a man with hand to mouth (A2), the classifier of speaking, with ·ṯn. irw·ṯn 'your forms' is the reed, the eye ir written twice, one over the other (the second taken as a classifier; the doubling may mark the plural), r, w, Y1a and a stroke, with ·ṯn. ꜣtꜣ, the doubtful 'not' of line 5, comes again, with rḫ 'known'. sḫprw is the bolt s (said s), the scarab with r, w and plural strokes, from sḫpr 'bring into being': taken as the passive participle, plural, 'which are brought into being', agreeing with irw (Budge's 'coming into being' would need the simple verb ḫpr, not the causative); the word could also be a noun, 'forms that are made'. Budge's numeral 12 stands before im·ṯn. im·ṯn 'among you' is the reed and the owl with ·ṯn, Budge's àm and θen joined into one word. To know the gods' names and secret forms is the claim that makes the speaker one of them.",
 'words': [
  (104, 'iw·i', 'iui', 'p:i p:w s:·i', 'iw:0-1 ·i:2'),
  (105, 'rḫ·kwi', 'rekhkwi', 'p:r p:ḫ d s:·k s:t s:w', 'rḫ:0-2 ·kwi:3-5'),
  (106,) + TJN,
  (107,) + RKHKWI,
  (108, 'rn·ṯn', 'rentjen', 'p:r p:n d s:·ṯ s:n d', 'rn:0-2 ·tn:3-5'),
  (109,) + RKHKWI,
  (110, 'irw·ṯn', 'irutjen', 'c:i p:ir d c:r p:w d d s:·ṯ s:n d', 'irw:0-6 ·tn:7-9'),
  (111,) + ATA,
  (112,) + RKH,
  (113, 'sḫprw', 'sekheperu', 'p:z p:ḫpr c:r p:w d', 'sḫpr:0-4'),
  ([114, 115], 'im·ṯn', 'imtjen', 'p:i p:m s:·ṯ s:n d', 'm:0-1 ·tn:2-4'),
 ]},
]
