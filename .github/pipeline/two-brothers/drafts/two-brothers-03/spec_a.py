"""Drafter's decisions, Moldenke lines 41-50 (established words w0-w214). Words not listed here use gen.COMMON."""

TITLE_EN = "The Tale of the Two Brothers — Anubis's rage and Bata's flight"
PART = "Anubis's rage and Bata's flight (papyrus pages 5–6)"
ABOUT = ("The wife finishes her lie: the younger brother found her alone, asked her to lie with him, and beat her so "
         "that she would not tell; if Anubis lets him live, she will die. Anubis, raging like a leopard, sharpens his "
         "knife and waits behind the stable door to kill Bata as he brings the cattle home; but the leading cows warn "
         "Bata, he sees his brother's feet under the door, and he runs. He calls on Pre-Harakhti, who sets a stretch of "
         "water full of crocodiles between the brothers, and from the far bank Bata tells Anubis to wait for sunrise, "
         "when the case will be judged, and says he is going away to the Valley of the Cedar. Papyrus pages 5–6 and the "
         "first lines of page 7 (Moldenke's lines 41–60).")

# Extra common words (sign sequence -> reading, say, roles, morph), merged into gen.COMMON.
COMMON_EXTRA = {
    ('N35', 'B1'): ('n·i', 'ni', 'p:n s:·i', 'n:0 ·i:1'),
    ('M17', 'Z7', 'B1'): ('iw·i', 'iui', 'p:i p:w s:·i', 'iw:0..1 ·i:2'),
    ('M17', 'Z7', 'A1'): ('iw·i', 'iui', 'p:i p:w s:·i', 'iw:0..1 ·i:2'),
    ('M17', 'G43'): ('iw', 'iu', 'p:i p:w', 'iw:0..1'),
    ('M17', 'G43', 'V31'): ('iw·k', 'iuk', 'p:i p:w s:·k', 'iw:0..1 ·k:2'),
    ('M17', 'D21'): ('ir', 'ir', 'p:i p:r', 'ir:0..1'),
    ('E34', 'N35'): ('wn', 'wen', 'p:wn c:n', 'wnn:0..1'),
    ('G40', 'G1', 'M17', 'M17', 'A1'): ('pꜣy·i', 'payi', 'p:pꜣ c:ꜣ p:y p:y s:·i', 'pꜣy:0..3 ·i:4'),
    ('X1', 'G1', 'M17', 'M17', 'V31'): ('tꜣy·k', 'tayek', 'p:t p:ꜣ p:y p:y s:·k', 'pꜣy:0..3 ·k:4'),
    ('G17', 'D37', 'V31'): ('m-di·k', 'em-dik', 'p:m p:di s:·k', 'm-di:0..1 ·k:2'),
    ('D37', 'V31'): ('di·k', 'dik', 'p:di s:·k', 'rdi:0 ·k:1'),
    ('L1', 'D21', 'Z7'): ('ḫpr', 'kheper', 'p:ḫpr c:r d', 'ḫpr:0..2'),
    ('W19',): ('mi', 'mi', 'p:mi', 'mi:0'),
    ('D46', 'X1', 'Z1', 'I9'): ('ḏrt·f', 'djeretef', 'l:ḏrt c:t d s:·f', 'ḏrt:0..2 ·f:3'),
    ('N35', 'M16', 'G1', 'D1'): ('n-ḥꜣ', 'en-ha', 'p:n p:ḥꜣ c:ꜣ d', 'n-ḥꜣ:0..3'),
    ('S29', 'D58', 'N14', 'G1', 'A24', 'M3', 'O1'): ('sbꜣ', 'seba', 'c:s c:b p:sbꜣ c:ꜣ d d d', 'sbꜣ:0..6'),
    ('M18', 'M17', 'M17', 'X1', 'D54'): ('iit', 'iit', 'p:ii c:i c:i p:t d', 'ii:0..4'),
    ('G35', 'N29', 'D54'): ('ꜥq', 'aq', 'p:ꜥq c:q d', 'ꜥq:0..2'),
    ('F4', 'Z7', 'X1', 'Z4', 'Z9', 'D54'): ('ḥꜣwty', 'hauti', 'p:ḥꜣ p:w p:t p:y d d', 'ḥꜣwty:0..5'),
    ('T28', 'D21', 'Z4', 'Y1'): ('ḫr', 'kher', 'p:ḫr c:r d d', 'ḫr:0..3'),
    ('F21', 'G17', 'Y1A'): ('sḏm', 'sedjem', 'p:sḏm c:m d', 'sḏm:0..2'),
    ('F21', 'G17', 'Y1'): ('sḏm', 'sedjem', 'p:sḏm c:m d', 'sḏm:0..2'),
    ('Q3', 'X1', 'D21', 'M17', 'M4', 'D4'): ('ptr', 'peter', 'p:p p:t p:r d d d', 'ptr:0..5'),
    ('N35', 'U19', 'Z7', 'M17', 'M17', 'N34'): ('nwy', 'nui', 'c:n p:nw c:w p:y p:y d', 'nwy:0..5'),
    ('V31', 'X1', 'V13', 'M17'): ('kti', 'keti', 'p:k p:t c:ṯ p:i', 'ky:0..3'),
    ('E23', 'Z1', 'M17', 'G1', 'X1', 'V1'): ('rwiꜣt', 'ruiat', 'l:rw d p:i p:ꜣ p:t d', 'rwiꜣt:0..5'),
    ('F13', 'Q3', 'Z7', 'X1', 'Z9', 'A2'): ('wpwt', 'weput', 'p:wp c:p p:w p:t d d', 'wpi:0..5'),
    ('U1', 'D36', 'X1', 'H6', 'Y1', 'Z2'): ('mꜣꜥt', 'maat', 'p:mꜣ p:ꜥ p:t d d d', 'mꜣꜥt:0..5'),
    ('N40', 'G17', 'X1', 'D54'): ('šmt', 'shemet', 'p:šm c:m p:t d', 'šm:0..3'),
    ('Aa1', 'D46', 'D58', 'Z7', 'T30', 'D40', 'I9'): ('ḫdb·f', 'khedebef', 'p:ḫ p:d p:b d d d s:·f', 'ḫdb:0..5 ·f:6'),
    ('V28', 'A24', 'D40'): ('ḥw', 'hu', 'p:ḥ d d', 'ḥwi:0..2'),
    ('D35', 'N35'): ('bn', 'ben', 'p:bn c:n', 'bn:0..1'),
    ('E34', 'N35', 'M17', 'N35'): ('wn·in', 'wenin', 'p:wn c:n p:i p:n', 'wn-in:0..3'),
    ('D4', 'D21', 'X1'): ('irt', 'iret', 'p:ir c:r p:t', 'ir:0..2'),
    ('G1', 'X1', 'Q3', 'A9'): ('ꜣtp', 'atep', 'p:ꜣ p:t p:p d', 'ꜣtp:0..3'),
    ('M17', 'G17', 'S29', 'N35', 'Z2'): ('im·sn', 'imsen', 'p:i p:m s:·s s:n d', 'm:0..1 ·sn:2..4'),
    ('E9', 'Z7', 'D46', 'D54'): ('iwd', 'iud', 'p:iw c:w p:d d', 'iwd:0..3'),
    ('T21', 'D36', 'Z1', 'A1'): ('wꜥ', 'wa', 'p:wꜥ c:ꜥ d d', 'wꜥ:0..3'),
    ('N35A',): ('mw', 'mu', 'l:mw', 'mw:0'),
}

WORDS = {
    0: ('ir', 'ir', 'p:i p:r', 'ir:0..1'),
    1: ('ḏr', 'djer', 'p:ḏr c:r d d', 'ḏr:0..3'),
    2: ('iwt', 'iut', 'l:iw c:w p:t d', 'iwi:0..3'),
    4: ('iṯꜣ', 'itja', 'p:i d p:ṯꜣ c:ꜣ d', 'iṯi:0..4'),
    8: ('gm·i', 'gemi', 'p:gm c:m d s:·i', 'gmi:0..2 ·i:3'),
    9: ('ḥms·kwi', 'hemesekui', 'p:ḥm p:z d s:·k s:w s:i', 'ḥms:0..2 ·kwi:3..5'),
    10: ('wꜥ·i', 'wai', 'p:wꜥ c:ꜥ d d s:·i', 'wꜥ:0..3 ·kwi:4'),
    15: ('mi·t', 'mit', 'p:m p:i d d s:·t', 'mi:0..3 ·t:4'),
    16: ('iri·n', 'irien', 'p:ir p:i c:i s:·n d', 'ir:0..2 ·n:3..4'),
    17: ('wnwt', 'wenut', 'p:wn c:n c:nw p:t d d d', 'wnwt:0..6'),
    18: ('sḏr·n', 'sedjeren', 'p:s p:ḏr c:r d d s:·n d', 'sḏr:0..4 ·n:5..6'),
    19: ('wnḫ', 'wenekh', 'p:wn c:n p:ḫ d d d d', 'wnḫ:0..6'),
    20: ('pꜣy·t', 'payet', 'p:pꜣ c:ꜣ p:y p:y s:·t', 'pꜣy:0..3 ·t:4'),
    21: ('ḥbsw', 'hebesu', 'p:ḥ p:b p:s p:w d d', 'ḥbs:0..5'),
    22: ('i.n·f', 'inef', 'p:i d p:n s:·f', 'in:0..2 ·f:3'),
    28: ('tm', 'tem', 'c:t p:tm c:m', 'tm:0..2'),
    30: ('n·f', 'nef', 'p:n s:·f', 'n:0 ·f:1'),
    31: ('is', 'is', 'p:i p:s', 'ist:0..1'),
    32: ('bn', 'ben', 'p:b p:n', 'bn:0..1'),
    33: ('ink', 'inek', 'p:i p:n p:k d', 'ink:0..3'),
    35: ('mwt', 'mut', 'p:mwt p:r d', 'mwt:0..2'),
    44: ('itf', 'itef', 'p:i p:t p:f d', 'itf:0..3'),
    45: ('i.n·i', 'ini', 'p:i d p:n s:·i', 'in:0..2 ·i:3'),
    51: ('snd', 'sened', 'p:s p:n p:d d d d', 'snḏ:0..5'),
    56: ('tm', 'tem', 'c:t p:tm c:m d', 'tm:0..3'),
    58: ('iri·i', 'irii', 'p:ir p:i c:i s:·i', 'ir:0..2 ·i:3'),
    60: ('wpwt', 'weput', 'p:wp c:p p:w p:t d d', 'wpwt:0..5'),
    64: ('ꜥnḫ·f', 'ankhef', 'p:ꜥnḫ c:n c:ḫ s:·f', 'ꜥnḫ:0..2 ·f:3'),
    67: ('mwt', 'mut', 'p:m d', 'mwt:0..1'),
    71: ('n·f', 'nef', 'p:n s:·f', 'n:0 ·f:1'),
    73: ('m-ḫt·i', 'em-kheti', 'p:m p:ḫt c:ḫ c:t d s:·i', 'm-ḫt:0..4 ·i:5'),
    76: ('tw·i', 'tui', 'p:di s:·i', 'tw:0 ·i:1'),
    79: ('tw·tw', 'tutu', 'p:t p:w s:·t s:w', 'tw:0..1 ·tw:2..3'),
    80: ('šnw', 'shenu', 'p:šn c:n p:nw c:w d', 'šnw:0..4'),
    83: ('bin', 'bin', 'p:b p:i p:n d', 'bin:0..3'),
    84: ('wnw', 'wenu', 'p:wn c:n p:w', 'wnn:0..2'),
    86: ('irt·f', 'iretef', 'p:ir c:r p:t s:·f', 'ir:0..2 ·f:3'),
    88: ('ḥḏ', 'hedj', 'p:s p:ḏ d', 'ḥḏ:0..2'),
    96: ('ꜣby', 'abi', 'p:i p:ꜣb c:b d d', 'ꜣby:0..4'),
    97: ('šmꜥ', 'shema', 'p:šmꜥ c:ꜥ d d d', 'šmꜥ:0..4'),
    101: ('dm·tw', 'demetu', 'p:d p:m d d d s:·t s:w', 'dm:0..4 ·tw:5..6'),
    106: ('dit·f', 'ditef', 'p:di p:t d s:·f', 'rdi:0..2 ·f:3'),
    115: ('sbꜣ', 'seba', 'c:s c:b p:sbꜣ c:ꜣ p:y p:y d d', 'sbꜣ:0..7'),
    119: ('ḫdb', 'khedeb', 'p:ḫ p:d p:b d d d', 'ḫdb:0..5'),
    132: ('iꜣwt', 'iaut', 'p:i p:ꜣ p:w p:t d d d', 'iꜣwt:0..6'),
    139: ('šw', 'shu', 'p:šw c:w d d', 'šw:0..3'),
    141: ('ḥtp', 'hetep', 'p:ḥtp c:t c:p d', 'ḥtp:0..3'),
    143: ('ꜣtp·f', 'atepef', 'p:ꜣ p:t p:p d s:·f', 'ꜣtp:0..3 ·f:4'),
    144: ('smw', 'semu', 'p:s p:t p:i d p:m p:w d', 'smw:0..6'),
    152: ('rꜥ', 'ra', 'l:rꜥ d', 'rꜥ:0..1'),
    158: ('iḥ', 'ih', 'l:iḥ d', 'iḥ:0..1'),
    166: ('sw', 'su', 'p:s p:w', 'sw:0..1'),
    169: ('n', 'en', 'p:n', 'n:0'),
    171: ('sꜣw', 'sau', 'l:sꜣw p:i c:w d', 'sꜣw:0..3'),
    172: ('mk', 'mek', 'p:m p:k d d', 'mk:0..3'),
    178: ('ḥꜣt', 'hat', 'p:ḥꜣt c:t d', 'ḥꜣt:0..2'),
    179: ('tw·k', 'tuk', 'p:t p:w s:·k', 'tw:0..1 ·k:2'),
    184: ('ḫdb·k', 'khedebek', 'p:ḫ p:d d p:b d d d s:·k', 'ḫdb:0..6 ·k:7'),
    185: ('rwi', 'rui', 'p:r p:w p:i d', 'rwi:0..3'),
    186: ('tw·k', 'tuk', 's:·k p:t p:w', '·k:0 tw:1..2'),
    193: ('ḏd', 'djed', 'p:ḏ p:d', 'ḏd:0..1'),
    195: ('iḥ', 'ih', 'p:i p:ḥ d d', 'iḥ:0..3'),
    204: ('ḏdt·f', 'djedetef', 'p:ḏ p:d p:ṯ p:i s:·f', 'ḏd:0..3 ·f:4'),
    205: ('m-mitt', 'em-mitet', 'p:m p:mi p:t p:t d', 'm:0 mitt:1..4'),
    208: ('nw', 'nu', 'c:n p:nw c:nw c:w d', 'nw:0..4'),
    209: ('ẖr', 'kher', 'p:ẖr c:r d d', 'ẖr:0..3'),
}

# Restored glyphs (positions within the established word) where Moldenke's brackets cover only part of it.
RESTORED = {21: [0, 2, 3, 4, 5], 51: [0, 1, 2, 3], 73: [1, 2, 3, 4, 5], 137: [0]}

GROUPS = {}

UNITS = [
 {'w': 0, 'ln': 41, 'p': True,
  'l': "as-for · when · coming · to · take · for-you · seed · and-he · found-me · sitting · alone",
  'i': "'When he came to fetch seed for you, he found me sitting alone,",
  'n': ("The wife's answer to her husband runs on from the end of part 01–02: she has just named 'your younger brother'. "
        "ir 'as for, when' (reed and mouth) opens the clause. ḏr 'when' is the bundle M36 ḏr with r; after it stand a t and two "
        "strokes, which Moldenke reads with it as one word, terti 'when'. They may be no more than the spelling of the "
        "conjunction, or a form ḏrti; the reading is not certain. iwt 'coming' is the infinitive of iwi 'come' (the walking "
        "legs, w, t, and the legs again as classifier); Moldenke queries his own reading here. No subject is written: the "
        "younger brother of the sentence before is understood. r iṯꜣ n·k prt 'to take seed for you': iṯꜣ 'take' (reed, a "
        "stroke, the duckling ṯꜣ with ꜣ and an arm as classifier) is wholly Moldenke's restoration, as is the r before it. "
        "iw·f gm·i 'and he found me': iw + sḏm·f, gm 'find' (the ibis G28 gm with m) with ·i written by the seated woman, "
        "since a woman is speaking. ḥms·kwi 'sitting': ḥms 'sit' (the well N41, read ḥm here, and the bolt s, with a seated "
        "figure as classifier) in the stative, whose first-person ending ·kwi is written with the basket k, the coil w and "
        "a kneeling man. wꜥ·i 'alone': wꜥ 'one, alone' (the harpoon wꜥ, the arm ꜥ, a stroke and the small bird of small or "
        "bad things), again a stative; this time the ending is shown only by the seated woman, Moldenke's feminine "
        "'alone'.")},
 {'w': 11, 'ln': 41,
  'l': "and-he · (was) · saying · to-me · come-you · let-us-make · hour · lying-our · dress(?) · your · clothes · so-said-he · (was) · saying · to-me",
  'i': "and he said to me, \"Come, let us spend an hour lying down; put on (?) your clothes\" — so he said to me.",
  'n': ("iw·f ḥr ḏd n·i 'and he said to me': iw + subject + ḥr + infinitive, the narrative form, with n·i 'to me' written n "
        "and the seated woman. mi·t 'come!' is spelled as at line 26 (the owl with the arm for m, a reed, two strokes, the "
        "legs) and followed by the seated woman, Moldenke's t 'you (feminine)': in this telling the words are said to a woman. "
        "iri·n wnwt sḏr·n 'let us make an hour of our lying down': the wife repeats, almost word for word, what she herself "
        "said at line 26 (iri·n n·n wnwt sḏr), now put in the younger brother's mouth; iri·n 'let us make' (eye, two reeds, "
        "·n with strokes), wnwt 'hour' (hare, n, the pot nw, t, the star and the sun), sḏr 'lie down' (s, the bundle ḏr, r, "
        "the bed as classifier and an unsounded t) with ·n 'our'. wnḫ pꜣy·t ḥbsw: wnḫ (hare wn, n, the sign ḫ, w, and "
        "two cords as classifiers) is the verb of putting on clothes, Moldenke's 'put on, dress'; why it stands here, where "
        "one expects the opposite, is not clear, and the sense is marked doubtful. pꜣy·t 'your' with the seated woman for "
        "·t; ḥbsw 'clothes', mostly restored. i.n·f ḥr ḏd n·i 'so he said, speaking to me', with i.n·f after the quoted "
        "words as at line 24.")},
 {'w': 26, 'ln': 42,
  'l': "and-I · (was) · not · hearing · to-him",
  'i': "But I would not listen to him:",
  'n': ("iw·i ḥr tm sḏm n·f 'and I did not listen to him': the narrative iw + subject + ḥr + infinitive, with the negative "
        "verb tm 'not to do' as the infinitive and sḏm 'hear, listen' after it (Late Egyptian negates an infinitive this "
        "way). tm is t, the sledge U15 tm and m (here an owl printed without its face); sḏm is the ear F21 with m and the "
        "roll. sḏm n 'listen to' someone takes the preposition n.")},
 {'w': 31, 'ln': 42,
  'l': "look · not · I · your · mother · and · your · brother · elder · with-you · in · manner · of · father · so-said-I · (was) · saying · to-him",
  'i': "\"Am I not your mother? And your elder brother is like a father to you!\" — so I said to him.",
  'n': ("She turns the younger brother's own words of line 29–30 against him. is (reed and bolt) is the particle that opens a "
        "statement or, as here, a question ('is it not …?'). bn ink tꜣy·k mwt 'am I not your mother?': a sentence with no verb "
        "(noun + noun), negated by the Late Egyptian bn. ink 'I' is the independent pronoun (reed, the pot nw for n, the "
        "basket k), which stands first in such sentences; Moldenke notes that its classifier is the kneeling man, not the "
        "woman. tꜣy·k mwt 'your mother': the feminine possessive article; mwt (the vulture, an r that gives no sound the word "
        "allows, as in part 02, and the seated woman). ḫr pꜣy·k sn ꜥꜣ m-di·k m sḫr n itf 'and your elder brother is with you in "
        "the manner of a father', as at line 29–30 (the n is restored). i.n·i ḥr ḏd n·f 'so I said to him', i.n·i written "
        "with the seated woman.")},
 {'w': 49, 'ln': 43,
  'l': "and-he · (was) · afraid · and-he · (was) · beating · (me) · to · not · cause · make-I · for-you · report",
  'i': "Then he was afraid, and he beat me, so that I would not tell you about it.",
  'n': ("iw·f ḥr snd 'and he was afraid': snḏ 'fear' spelled with d, as at line 29 (s, n, d, a silent w, the crouching "
        "animal and the man with hand to mouth); the first four signs are restored, and a dashed verse point follows. "
        "iw·f ḥr qnqn 'and he beat (me)': qnqn as at line 36, with no object written. r tm dit iri·i n·k wpwt 'so as not to "
        "let me make a report to you': r + infinitive 'in order to', with tm 'not to do' before dit 'let, cause'; iri·i 'that "
        "I make' (the sḏm·f after dit, ·i the seated woman). wpwt 'message, report' (the horns F13 wp, p, w, t, and the "
        "crossed strokes and man with hand to mouth) is the word of line 3, where the elder brother sends his own errands.")},
 {'w': 61, 'ln': 43,
  'l': "now · if · let-you · live-he · and-I · to · die · for-me",
  'i': "Now if you let him live, I shall die.'",
  'n': ("ḫr ir 'now if': ḫr (placenta-like sign Aa1 and r) and ir 'if' (the M17 restored), the pair that opens a new "
        "statement in Late Egyptian; Moldenke takes them together, 'now if'. di·k ꜥnḫ·f 'you let him live': di 'give, let' "
        "with ·k, then a sḏm·f, ꜥnḫ·f 'he lives' (the ankh S34 ꜥnḫ with n and ḫ). iw·i r mt 'I shall die': the Third Future "
        "of Late Egyptian, iw + subject + r + infinitive, 'I am to die' (here ·i is the seated woman). mwt 'die' is written "
        "only with the owl m and a man holding a stick: Moldenke reads it mut 'kill, die'. n·i 'for myself' is the "
        "reflexive dative after a verb of motion or change; one may hear in it 'I shall kill myself', but the words say "
        "'die'.")},
 {'w': 69, 'ln': 43,
  'l': "look · was · he · coming · after-me · to · strike · me · because · one(?) · to · tell · this · report · bad · which(?) · he · doing-it · at · dawn",
  'i': "Look, he came after me to beat me, because I would make known this wicked talk — he will carry it out (?) at dawn.'",
  'n': ("The papyrus writes sḏ (the bolt-like s, the cobra ḏ and the sun) for ḥḏ 'dawn'; read ḥḏ, as Moldenke does. The "
        "joints of this sentence are not sure. ptr 'look!' as at line 26. wn n·f iit m-ḫt·i: Moldenke divides wn 'be' and "
        "n·f, the n that brings in the subject — wn·n·f 'he was', the old sḏm·n·f of wnn (one word is also possible) — "
        "then iit 'coming' (M18 ii, two reeds, t, legs) without ḥr. m-ḫt·i 'after me' and r ḥw tw·i 'to strike me' are "
        "restored: ḥwi 'strike' (ḥ, a man with a stick, an arm with a stick); the object 'me' is the giving hand with the "
        "seated woman, Moldenke's duȧ, taken here as the dependent pronoun tw·i. pꜣ wn 'because'. tw·tw r šnw: the "
        "impersonal 'one' (t, w twice) + r + infinitive, 'one would …', meaning the wife herself; šnw (the rope-ring V7 šn, "
        "n, the pot nw, w, man with hand to mouth) is Moldenke's 'disclose'. pꜣy smi bin 'this wicked report' (pꜣy "
        "'this'; a dashed verse point after smi). wnw iw·f irt·f m ḥḏ: wnw (hare, n, w) is Moldenke's 'be', perhaps "
        "'which (was)'; iw·f irt·f, with no r, is read as a Third Future, 'he will do it' (irt 'doing', eye, r, t, with ·f "
        "as object). Moldenke takes it as past, 'which he had done in the morning'.")},
 {'w': 89, 'ln': 44, 'p': True,
  'l': "then · his · brother · elder · (was) · becoming · like · leopard · southern",
  'i': "Then his elder brother became like a leopard of the South.",
  'n': ("wn·in pꜣy·f sn ꜥꜣ ḥr ḫpr 'then his elder brother became', with wn·in in red, the narrative auxiliary of the story "
        "(wn·in + subject + ḥr + infinitive). ḫpr 'become' (the scarab L1 ḫpr, r, and a w that is not sounded). mi ꜣby šmꜥ "
        "'like a southern leopard', the same words used of the younger brother's rage at line 28: mi (the jug W19), ꜣby "
        "(Moldenke's ꜣb sign U23, b, a silent w and the hide) with the reed before it again unexplained, šmꜥ 'of the South' "
        "(the plant M26 with ꜥ, an unsounded t and stroke, and the hide again, carried over from ꜣby). Dashed verse points "
        "follow ꜣby and šmꜥ.")},
 {'w': 98, 'ln': 45,
  'l': "and-he · (was) · causing · be-sharpened · his · knife · and-he · (was) · putting-it · in · hand-his",
  'i': "He had his knife sharpened, and he took it in his hand.",
  'n': ("iw·f ḥr dit dm·tw pꜣy·f nwy 'he caused his knife to be sharpened': dit 'cause' (the giving hand and t) with a "
        "sḏm·f after it, here the passive sḏm·tw of dm 'be sharp, sharpen' (d, m, a silent w, the knife T30 over the arm "
        "with a stick as classifiers, and the passive ending ·tw written t, w). Moldenke reads the group demutu "
        "'sharpen'. 'Caused to be sharpened' may mean that he sharpened it himself. nwy 'knife': n, a sign like a tool "
        "laid flat (coded U19, Moldenke's nen, here read nw), w, two reeds for y, and a cup-like sign approximated by N34 "
        "that Moldenke lists as the classifier of this word; he reads it nenui. iw·f ḥr dit·f m ḏrt·f 'and he put it in his "
        "hand': dit 'put' with ·f 'it' as object (Moldenke reads du + tuf 'it', with the t and w belonging to the "
        "pronoun; the w is not sounded here). ḏrt 'hand' (the hand D46 as logogram, t, stroke) with ·f.")},
 {'w': 109, 'ln': 45,
  'l': "then · his · elder · standing · behind · the · door · his · stable · to · kill · his · brother · younger · in · his · coming · in · evening · to · cause · enter · his · cattle · into · the · stable",
  'i': "Then his elder brother stood behind the door of his stable, to kill his younger brother when he came in at evening to bring his cattle into the stable.",
  'n': ("wn·in (in red) pꜣy·f ꜥꜣ ꜥḥꜥ: 'his elder' alone — the word sn 'brother' is not written, as Moldenke notes (again at "
        "line 55). After wn·in no ḥr stands, and ꜥḥꜥ 'stand' (the mast P6, ꜥ, legs) is read as the stative, 'was standing'. "
        "n-ḥꜣ 'behind' is a compound preposition (n, the papyrus clump M16 ḥꜣ with ꜣ, a head as classifier), Moldenke's en "
        "ḥa. pꜣ sbꜣ pꜣy·f ihꜣy 'the door of his stable': two nouns side by side, the second a direct genitive. sbꜣ 'door' "
        "is s, b, the star N14 sbꜣ, ꜣ, two reeds that are written as Late Egyptian likes and not sounded here, and a "
        "curved stick and the house as classifiers. A dashed verse point follows ihꜣy. r ḫdb 'in order to kill': ḫdb "
        "'kill' — the first sign is a spiked ball on a shaft that Moldenke reads ḫ (no Unicode sign; Aa1 stands for it), "
        "then d, b, a silent w, the knife and the arm with a stick. m pꜣy·f iit 'at his coming': m + the infinitive with a "
        "possessive article, 'when he came'. m rwhꜣ 'in the evening'. r dit ꜥq nꜣy·f iꜣwt 'to make his cattle go in': "
        "dit 'cause' + ꜥq 'enter' (a duck G35 ꜥq, q, legs), nꜣy·f the plural possessive 'his'. iꜣwt 'cattle' as at line "
        "4 and r pꜣ ihꜣy 'into the stable'; dashed verse points follow both.")},
 {'w': 136, 'ln': 47, 'p': True,
  'l': "now · when · the · sun · (was) · setting · and-he · loaded-himself · herbs · all · of · field · in · his · manner · which · day · every · and-he · (was) · coming",
  'i': "Now when the sun was setting, he loaded himself with all the plants of the field, as he did every day, and came home.",
  'n': ("ḫr ir 'now when' (as at line 43; the reed of ir is restored). pꜣ šw ḥr ḥtp 'the sun was setting': a First Present "
        "in a clause of time. šw 'sun, sunlight' (a tall curved feather, approximated by H6 šw, w, the sun and a seated "
        "god); Moldenke reads it Shu, as a name of the sun. ḥtp 'set, go to rest' (the offering mat R4 ḥtp with t and p, "
        "and the seated god). iw·f ꜣtp·f 'he loaded himself' (ꜣ, t, p, the man with a load, ·f), without ḥr. smw nb n sḫt "
        "'all the plants of the field': smw is spelled as at line 4 (s, t, two strokes, a stem with cross-ticks that "
        "Moldenke reads as part of his stimu, m, w, plants); no 'with' is written, as at line 23. Dashed verse points follow "
        "smw and sḫt. m pꜣy·f sḫr nty rꜥ nb 'in his manner of every day': sḫr 'manner, custom', nty 'which (is)', rꜥ nb "
        "'every day' (the sun with a stroke, and nb). iw·f ḥr iit 'and he came' (iit with M18 as before).")},
 {'w': 157, 'ln': 48,
  'l': "and · cow · leading · (was) · entering · into · the · stable",
  'i': "The leading cow went into the stable,",
  'n': ("iw (reed and coil) stands alone, followed by a dashed verse point; Moldenke reads it with the point as iw·w 'they "
        "were'. The subject is the noun that follows: iḥ 'cow' (the walking bull E1, approximated, with three strokes; "
        "Moldenke says it must be read iḥ here, not kꜣ 'bull'), with no article. ḥꜣwty 'first, leading' (the forepart of a "
        "lion F4 ḥꜣ, w, t, two strokes for y, crossed strokes and legs). ḥr ꜥq r pꜣ ihꜣy 'was going into the stable', with "
        "a dashed verse point after ihꜣy. The plural strokes after iḥ are the loose Late Egyptian use: one cow is meant, "
        "as tꜣy·f iḥ ḥꜣwty 'his leading cow' at line 49 shows.")},
 {'w': 165, 'ln': 48,
  'l': "and · it · (was) · saying · to · her · keeper · look · your · brother · elder · standing · before · you · with · his · knife · to · kill-you · remove · yourself · from · front-his",
  'i': "and it said to its herdsman, 'Look, your elder brother is standing in front of you with his knife to kill you. Get out of his way!'",
  'n': ("The papyrus writes ktw (the basket, t, w) after rwi; read tw·k 'yourself', as Moldenke does (he calls it a "
        "scribe's mistake). iw sw ḥr ḏd n pꜣy·st sꜣw 'and it said to its herdsman': sw 'he, it' (s, w) is the dependent "
        "pronoun used as subject after iw; it is masculine though the cow is female, and pꜣy·st 'her' follows (Moldenke: "
        "'it, referring to the cow'). sꜣw 'keeper, herdsman' (a seated man holding a cord, approximated by A47 sꜣw, a reed "
        "and w, and a man with a stick). mk 'look!' (the owl with the arm, the basket k; a w and a kneeling man follow, "
        "which give no sound the word needs — Moldenke reads makuȧ). pꜣy·k sn ꜥꜣ ꜥḥꜥ r ḥꜣt tw·k 'your elder brother is "
        "standing before you': a First Present with the stative ꜥḥꜥ; r ḥꜣt 'in front of' (r, then the lion's forepart F4 "
        "ḥꜣt with t and stroke) is followed by tw·k (t, w, k), the Late Egyptian dependent pronoun 'you', where a suffix ·k "
        "would be expected; Moldenke reads it so. ḫr pꜣy·f nwy 'with his knife': ḫr 'with, having' (the sign T28 ḫr, r, "
        "strokes and roll; T28 is Moldenke's 'kher' sign). r ḫdb·k 'to kill you' (ḫdb as at line 46, with an extra w). "
        "rwi tw·k r ḥꜣt·f 'remove yourself from before him': rwi 'go away, depart' (r, w, a reed, the legs), an "
        "imperative with the reflexive object tw·k.")},
 {'w': 189, 'ln': 49,
  'l': "then-he · (was) · hearing · the · words · his · cow · leading · and · the · other · (was) · entering · and-she · (was) · saying-it · likewise",
  'i': "He heard what his leading cow said; and when the next one went in, she said the same.",
  'n': ("wn·in·f ḥr sḏm 'then he heard' (wn·in·f in red; sḏm with the upright roll). pꜣ ḏd tꜣy·f iḥ ḥꜣwty 'the words of "
        "his leading cow': ḏd 'saying, words' (the cobra and hand) as a noun, followed directly by its owner. iḥ 'cow' is "
        "spelled here i, ḥ, the bull and strokes, with the feminine possessive tꜣy·f. iw tꜣ kti ḥr ꜥq 'and the other was "
        "going in': kti 'the other' (feminine of ky; k, t, the tethering rope V13 ṯ — Late Egyptian writes ṯ and t alike — "
        "and a reed). The iw before it is written with the reed and the quail chick G43 w, Moldenke's variant of iw. "
        "iw·st ḥr ḏdt·f m-mitt 'and she said it likewise': ḏdt·f is ḏd 'say' in the form it takes before a suffix object "
        "(ḏd, then the rope ṯ and a reed), with ·f 'it'; Moldenke reads zedthȧ-f. m-mitt 'likewise' (m, the jug mi, t "
        "twice, roll).")},
 {'w': 206, 'ln': 50,
  'l': "and-he · (was) · looking · under · the · door · of · his · stable · and-he · (was) · seeing · feet · of · his · brother · elder · he · standing · behind · the · door · and · his · knife · in · hand-his",
  'i': "He looked under the door of his stable and saw the feet of his elder brother, who was standing behind the door with his knife in his hand.",
  'n': ("iw·f ḥr nw 'and he looked': nw 'see, look' (n, the flat tool sign read nw as in nwy, the pot nw, w, and the eye "
        "as classifier). ẖr pꜣ sbꜣ 'under the door': ẖr 'under' is written with the same sign T28 as ḫr 'with' at line 49 "
        "(Moldenke reads both kheri). sbꜣ 'door' has here a man with a stick in place of the two reeds. A dashed verse point "
        "follows ihꜣy. iw·f ḥr ptr rdwy n pꜣy·f sn ꜥꜣ 'and he saw the feet of his elder brother': rdwy 'the two feet' (r, "
        "d, two bent legs, and a small looped sign for the dual ending -wy, coded Z7); ·f and the seated man of sn are "
        "restored. iw·f ꜥḥꜥ n-ḥꜣ pꜣ sbꜣ 'he standing behind the door': iw + subject + stative, a clause of circumstance. "
        "iw pꜣy·f nwy m ḏrt·f 'his knife in his hand': another clause of circumstance with no verb. In nwy the w and the "
        "classifier, a curved blade approximated by T30, are restored, as is the m 'in'; after the m stands a dashed mark "
        "where no sentence ends (the house records it as a verse point).")},
]
