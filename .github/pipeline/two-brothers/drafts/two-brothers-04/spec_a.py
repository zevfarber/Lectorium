"""Drafter's decisions, Moldenke lines 60-67 (established words w0-w155). Words not listed here use gen.COMMON."""

TITLE_EN = "The Tale of the Two Brothers — Bata's oath and the heart in the cedar"
PART = "Bata's oath and the heart in the cedar (papyrus pages 7–8)"
ABOUT = ("At dawn the brothers face each other across the water full of crocodiles. Bata tells Anubis what really "
         "happened with his wife, swears by Pre-Harakhti, cuts off his own phallus and throws it into the water, where a "
         "catfish swallows it. Then he tells his brother that he will go to the Valley of the Cedar and put his heart on "
         "the flower of the cedar, and what Anubis must do when a jug of beer froths in his hand. Bata goes to the valley; "
         "Anubis goes home, kills his wife, throws her to the dogs and sits in mourning. Papyrus pages 7–8 (Moldenke's "
         "lines 60–75).")

# Extra common words (sign sequence -> reading, say, roles, morph), merged into gen.COMMON.
# Readings follow the published parts 01-03 where the same group recurs.
COMMON_EXTRA = {
    ('M17', 'D21'): ('ir', 'ir', 'p:i p:r', 'ir:0..1'),
    ('M17', 'G43'): ('iw', 'iu', 'p:i p:w', 'iw:0..1'),
    ('M17', 'G43', 'V31'): ('iw·k', 'iuk', 'p:i p:w s:·k', 'iw:0..1 ·k:2'),
    ('M17', 'Z7', 'A1'): ('iw·i', 'iui', 'p:i p:w s:·i', 'iw:0..1 ·i:2'),
    ('E34', 'N35'): ('wn', 'wen', 'p:wn c:n', 'wnn:0..1'),
    ('E34', 'N35', 'Z7'): ('wnw', 'wenu', 'p:wn c:n p:w', 'wnn:0..2'),
    ('G40', 'G1', 'M17', 'M17', 'A1'): ('pꜣy·i', 'payi', 'p:pꜣ c:ꜣ p:y p:y s:·i', 'pꜣy:0..3 ·i:4'),
    ('X1', 'G1', 'M17', 'M17', 'V31'): ('tꜣy·k', 'tayek', 'p:t p:ꜣ p:y p:y s:·k', 'pꜣy:0..3 ·k:4'),
    ('N35', 'G1', 'M17', 'M17', 'Z2', 'V31'): ('nꜣy·k', 'nayek', 'p:n p:ꜣ p:y p:y d s:·k', 'pꜣy:0..4 ·k:5'),
    ('G17', 'D37', 'V31'): ('m-di·k', 'em-dik', 'p:m p:di s:·k', 'm-di:0..1 ·k:2'),
    ('G17', 'D37', 'I9'): ('m-di·f', 'em-dief', 'p:m p:di s:·f', 'm-di:0..1 ·f:2'),
    ('L1', 'D21', 'Z7'): ('ḫpr', 'kheper', 'p:ḫpr c:r d', 'ḫpr:0..2'),
    ('M18', 'M17', 'M17', 'X1', 'D54'): ('iit', 'iit', 'p:ii c:i c:i p:t d', 'ii:0..4'),
    ('T28', 'D21', 'Z4', 'Y1'): ('ḫr', 'kher', 'p:ḫr c:r d d', 'ḫr:0..3'),
    ('Q3', 'X1', 'D21', 'M17', 'M4', 'D4'): ('ptr', 'peter', 'p:p p:t p:r d d d', 'ptr:0..5'),
    ('N35', 'U19', 'Z7', 'M17', 'M17', 'T30'): ('nwy', 'nui', 'c:n p:nw c:w p:y p:y d', 'nwy:0..5'),
    ('D35', 'N35'): ('nn', 'nen', 'p:n p:n', 'nn:0..1'),
    ('M17', 'G17', 'S29', 'N35', 'Z2'): ('im·sn', 'imsen', 'p:i p:m s:·s s:n d', 'm:0..1 ·sn:2..4'),
    ('T21', 'D36', 'Z1'): ('wꜥ', 'wa', 'p:wꜥ c:ꜥ d', 'wꜥ:0..2'),
    ('N35A',): ('mw', 'mu', 'l:mw', 'mw:0'),
    ('M17', 'Aa1', 'Y1'): ('iḫ', 'ikh', 'p:i p:ḫ d', 'iḫ:0..2'),
    ('X1', 'Z7', 'V31'): ('tw·k', 'tuk', 'p:t p:w s:·k', 'tw:0..1 ·k:2'),
    ('E34', 'N35', 'W24', 'X1', 'N14', 'N5', 'Z1'): ('wnwt', 'wenut', 'p:wn c:n c:nw p:t d d d', 'wnwt:0..6'),
    ('M23', 'Z7'): ('sw', 'su', 'p:sw c:w', 'sw:0..1'),
    ('Q1', 'X1', 'O1'): ('st', 'set', 'l:st c:t d', 'st:0..2'),
    ('N40', 'G17', 'X1', 'D54'): ('šmt', 'shemet', 'p:šm c:m p:t d', 'šm:0..3'),
    ('M17', 'K1', 'N35', 'X1', 'N25'): ('int', 'inet', 'p:i p:in c:n p:t d', 'int:0..4'),
    ('D36', 'N37', 'Aa2', 'M1'): ('ꜥš', 'ash', 'p:ꜥ p:š d d', 'ꜥš:0..3'),
    ('N35', 'V31', 'X1', 'Y1', 'Z9', 'Z2'): ('nkt', 'neket', 'p:n p:k p:t d d d', 'nkt:0..5'),
    ('G17', 'X1', 'Z7', 'V31'): ('mtw·k', 'metuk', 'p:m p:t p:w s:·k', 'mtw:0..2 ·k:3'),
    ('G17', 'X1', 'Z7', 'I9'): ('mtw·f', 'metuef', 'p:m p:t p:w s:·f', 'mtw:0..2 ·f:3'),
    ('D21', 'A1'): ('r·i', 'eri', 'p:r s:·i', 'r:0 ·i:1'),
    ('E9', 'Z7', 'D46', 'N35', 'X1', 'N23', 'Z1'): ('iwdnt', 'iudenet', 'p:iw c:w p:d p:n p:t d d', 'iwdnt:0..6'),
    ('M17', 'S29', 'X1', 'Z7'): ('ist', 'iset', 'p:i p:s p:t d', 'ist:0..3'),
    ('P6', 'D36', 'D54'): ('ꜥḥꜥ', 'aha', 'p:ꜥḥꜥ c:ꜥ d', 'ꜥḥꜥ:0..2'),
    ('N41', 'X1', 'B1'): ('ḥmt', 'hemet', 'p:ḥm p:t d', 'ḥmt:0..2'),
    ('D2', 'D21', 'Z1'): ('ḥr', 'her', 'p:ḥr c:r d', 'ḥr:0..2'),
    ('Aa1', 'D46', 'D58', 'Z7', 'T30', 'D40'): ('ḫdb', 'khedeb', 'p:ḫ p:d p:b d d d', 'ḫdb:0..5'),
}

# Per-word decisions: est index -> (reading, say, roles, morph) or a dict (with num / q).
WORDS = {
    # l. 60
    2: ('m-ḫt', 'em-khet', 'p:m p:ḫt c:ḫ c:t d', 'm-ḫt:0..4'),
    3: ('tꜣ', 'ta', 'd l:tꜣ d', 'tꜣ:0..2'),
    4: ('ḥḏ', 'hedj', 'p:ḥḏ d c:ḏ', 'ḥḏ:0..2'),
    5: {'reading': 'snnw', 'say': 'senenu', 'roles': 'n:sn p:n', 'morph': 'snnw:0..1', 'num': 2},
    6: ('hrw', 'heru', 'p:h p:r p:w d d', 'hrw:0..4'),
    # l. 61
    13: ('wbn', 'weben', 'p:w p:b p:n d d', 'wbn:0..4'),
    22: ('ꜥḏd', 'adjed', 'p:ꜥ p:ḏ p:d d d d p:n d', 'ꜥḏd:0..7'),
    24: ('ḏd', 'djed', 'p:ḏ p:d d d', 'ḏd:0..3'),
    25: ('m-di', 'em-di', 'p:m p:di', 'm-di:0..1'),
    # l. 62
    34: ('m-sꜣ·i', 'em-sai', 'p:m l:sꜣ d s:·i', 'm-sꜣ:0..2 ·i:3'),
    37: ('m', 'em', 'p:m', 'm:0'),
    38: ('grg', 'gereg', 'c:g c:r p:grg d d d', 'grg:0..5'),
    41: ('sḏm·k', 'sedjemek', 'p:sḏm p:w d s:·k', 'sḏm:0..2 ·k:3'),
    42: ('rꜣ·i', 'rai', 'l:rꜣ d s:·i', 'rꜣ:0..1 ·i:2'),
    44: ('ḏdt', 'djedet', 'p:ḏ p:d p:t d d', 'ḏd:0..4'),
    46: ('ink', 'inek', 'p:i p:n p:k d', 'ink:0..3'),
    # l. 63
    58: ('itf', 'itef', 'p:i p:t p:f d', 'itf:0..3'),
    66: ('mwt', 'mut', 'p:mwt p:r c:t d', 'mwt:0..3'),
    67: ('is', 'is', 'p:i p:s', 'ist:0..1'),
    68: ('bn', 'ben', 'p:b p:n', 'bn:0..1'),
    70: ('m-ḏr·i', 'em-djeri', 'p:m p:ḏr c:r d s:·i', 'm-ḏr:0..3 ·i:4'),
    71: ('hꜣb·k', 'habek', 'p:h p:ꜣ p:b d s:·k', 'hꜣb:0..3 ·k:4'),
    74: ('n·n', 'nen', 'p:n s:·n d', 'n:0 ·n:1..2'),
    # l. 64
    82: ('mi', 'mi', 'p:m p:i d d', 'mi:0..3'),
    86: ('sḏr·n', 'sedjeren', 'p:s p:ḏr c:r d s:·n d', 'sḏr:0..3 ·n:4..5'),
    89: ('pnꜥ', 'pena', 'p:p p:n p:ꜥ d d', 'pnꜥ:0..4'),
    93: ('kt-ḫt', 'ket-khet', 'p:k p:t p:ḫ d d', 'ky:0..1 ḫt:2..4'),
    96: ('dit', 'dit', 'p:di p:t', 'rdi:0..1'),
    # l. 65
    97: ('ꜥm·f', 'amef', 'p:ꜥ p:mꜣ c:ꜣ c:m d d s:·f', 'ꜥm:0..5 ·f:6'),
    101: ('nb', 'neb', 'p:nb d', 'nb:0..1'),
    103: ('ḥnꜥ', 'hena', 'p:ḥ p:n p:ꜥ', 'ḥnꜥ:0..2'),
    108: ('ꜥrq·f', 'arqef', 'p:ꜥ p:r p:q d d s:·f', 'ꜥrq:0..4 ·f:5'),
    109: ('n', 'en', 'p:n', 'n:0'),
    # l. 66
    119: ('ḫdb·k', 'khedebek', 'p:ḫ p:d p:b d d d s:·k', 'ḫdb:0..5 ·k:6'),
    120: ('m', 'em', 'p:m', 'm:0'),
    121: ('grg', 'gereg', 'c:g c:r p:grg d d d', 'grg:0..5'),
    128: ('rꜣ', 'ra', 'l:rꜣ d d d', 'rꜣ:0..3'),
    130: ('kꜣt', 'kat', 'p:kꜣ p:t d d', 'kꜣt:0..3'),
    132: ('ḥwt', 'hut', 'p:ḥ p:w p:t d d', 'ḥwt:0..4'),
    135: ('in', 'in', 'p:in c:n', 'ini:0..1'),
    # l. 67
    138: ('sfnd', 'sefened', 'p:s p:f p:n p:d d d', 'sfnd:0..5'),
    139: ('gši', 'geshi', 'p:g p:š p:i d', 'gši:0..3'),
    142: ('šꜥd', 'shad', 'p:š p:ꜥ p:d d d d', 'šꜥd:0..5'),
    143: ('ḥnn·f', 'henenef', 'p:ḥ p:n p:n d d d s:·f', 'ḥnn:0..5 ·f:6'),
    146: ('ḫꜣꜥ·f', 'khaaf', 'p:ḫꜣ c:ꜣ p:ꜥ d s:·f', 'ḫꜣꜥ:0..3 ·f:4'),
    152: ('nꜥr', 'nar', 'p:n p:ꜥ p:r d d d', 'nꜥr:0..5'),
    154: ('ꜥm·f', 'amef', 'p:ꜥ p:mꜣ c:ꜣ c:m d d s:·f', 'ꜥm:0..5 ·f:6'),
}

# Restored glyphs (positions within the established word) where Moldenke's brackets cover only part of it.
RESTORED = {}

PRE_HARAKHTI_A = {'reading': 'pꜣ-rꜥ-ḥr-ꜣḫty', 'say': 'Pre-Harakhti', 'roles': 'p:pꜣ c:ꜣ l:rꜥ d l:ḥr l:ꜣḫ l:ty d',
                  'morph': 'pꜣ-rꜥ-ḥr-ꜣḫty:0..7', 'q': ''}
PRE_HARAKHTI_B = {'reading': 'pꜣ-rꜥ-ḥr-ꜣḫty', 'say': 'Pre-Harakhti',
                  'roles': 'p:pꜣ c:ꜣ l:rꜥ d l:ḥr d l:ꜣḫ p:t p:y d d d d', 'morph': 'pꜣ-rꜥ-ḥr-ꜣḫty:0..12', 'q': ''}
M_DD = {'reading': 'm-ḏd', 'say': 'em-djed', 'roles': 'p:m p:ḏ p:d', 'morph': 'm-ḏd:0..2', 'q': ''}

GROUPS = {
    9: [([(9, 0, 2), (10, 0, 2), (11, 0, 4)], PRE_HARAKHTI_A)],
    29: [([(29, 0, 1), (30, 0, 2)], M_DD)],
    50: [([(50, 0, 1), (51, 0, 3)], {'reading': 'm-rꜥ', 'say': 'em-ra', 'roles': 'p:m p:r p:ꜥ d', 'morph': 'm-rꜥ:0..3',
                                     'q': ''})],
    83: [([(83, 0, 3), (84, 0, 2)], {'reading': 'iri·n', 'say': 'irien', 'roles': 'p:ir p:i c:i s:·n d',
                                     'morph': 'ir:0..2 ·n:3..4', 'q': ''})],
    110: [([(110, 0, 2), (111, 0, 2), (112, 0, 9)], PRE_HARAKHTI_B)],
    113: [([(113, 0, 1), (114, 0, 2)], M_DD)],
}

UNITS = [
 {'w': 0, 'ln': 60, 'p': True,
  'l': "now · as-for · after · land · bright · second · day · come-about",
  'i': "Now when the land grew light and a second day came about,",
  'n': ("In red: ḫr ir m-ḫt … 'now, after …', the words that opened line 8 (part 01), here bringing in the next "
        "morning. ḫr is the hatched sign Aa1 with r, not the T28 of ḫr 'with'; m-ḫt 'after' is the owl, the wood-pile M3 "
        "ḫt with ḫ and t, and the legs. tꜣ ḥḏ 'the land (was) bright', dawn: the subject before its stative, as at line 8. "
        "tꜣ 'land' is a stroke, the strip of land N16 with its grains and a canal sign approximated by N23; ḥḏ is the mace "
        "T3 ḥḏ with the sun and the cobra ḏ (the sun printed first). snnw hrw ḫpr 'a second day had come about': snnw "
        "'second' is the numeral two with n, the ordinal ending -nw; hrw 'day' (h, r, w, the sun and a stroke); ḫpr 'come "
        "about' (the scarab ḫpr, r and a silent w).")},
 {'w': 8, 'ln': 60,
  'l': "and · Pre-Harakhti · (was) · rising",
  'i': "and Pre-Harakhti rose,",
  'n': ("iw pꜣ-Rꜥ-Ḥr-ꜣḫty ḥr wbn: iw + noun subject + ḥr + infinitive, the narrative form. The name is printed as three "
        "groups (pꜣ; the sun with a seated god; the falcon, two horizon signs approximated by N27, and the god) and is "
        "joined here into one, as at line 53: Pre-Harakhti, 'the Sun, Horus of the Horizon'. wbn 'rise, shine' (w, b, n, "
        "the sun and the seated god) is written with the coil w where line 58 had the chick. The god rises on the morning "
        "Bata spoke of at line 58, when the case is to be judged.")},
 {'w': 14, 'ln': 61,
  'l': "and · one · (was) · seeing · one · of-them",
  'i': "and each of them saw the other.",
  'n': ("iw wꜥ ḥr ptr wꜥ im·sn 'and one saw one of them': wꜥ … wꜥ 'the one … the other' (the harpoon wꜥ, ꜥ, stroke), "
        "without the article. ptr 'see' as at line 26 (p, t, r, an unsounded reed, the stick M4 and the eye). im·sn 'of "
        "them' as at line 56. The brothers face each other across the water that Pre set between them at line 55.")},
 {'w': 20, 'ln': 61,
  'l': "then · the · youth · (was) · speaking · with · his · brother · elder · saying",
  'i': "Then the youth spoke to his elder brother, saying,",
  'n': ("wn·in (in red) pꜣ ꜥḏd ḥr ḏd 'then the youth spoke'. ꜥḏd 'youth' is spelled as at line 22, with the n and the "
        "seated man after the sparrow that Moldenke calls strange and inexplicable; they are left unread again. ḏd "
        "'speak' is written here with a silent w and the man with hand to mouth (the tall teardrop is coded I10, as at "
        "line 25); a dashed verse point follows it. m-di 'with' (owl and the giving hand) before a noun: ḏd m-di "
        "'speak with, speak to' someone. m-ḏd 'saying' is printed as two groups and joined.")},
 {'w': 31, 'ln': 62,
  'l': "what · your · coming · after-me · to · kill · in · falsehood · and · not · listen-you · mouth-my · about · what-was-said",
  'i': "'What is your coming after me to kill (me) wrongfully, when you would not listen to my mouth about what was said (?)?",
  'n': ("The papyrus writes sḏmw·k; read sḏm·k, as Moldenke does (he calls the w a mistake). iḫ 'what?' (reed, the sign "
        "ḫ, roll) stands first, and the rest is a noun phrase: pꜣy·k iit 'your coming', the possessive article with an "
        "infinitive, as at line 46 (iit with M18). m-sꜣ·i 'after me' (owl, the sꜣ-sign coded Aa18, a stroke, the seated "
        "man). r ḫdb 'to kill' (the spiked-ball sign read ḫ, d, b, a silent w, the knife and the arm with a stick), with "
        "no object written. m grg 'in falsehood', that is, wrongfully: grg 'lie, falsehood' (the g-sign W11 and r, the "
        "pick U17 grg, roll, the small bird of bad things, strokes). iw nn sḏm·k rꜣ·i 'you not listening to my mouth', "
        "a clause of circumstance: nn stands for Late Egyptian bn, as at line 59 (the house writes nn as printed), and "
        "bn + sḏm·f is 'will not, would not'. rꜣ·i 'my mouth' (mouth, stroke, seated man) is the object "
        "of sḏm. ḥr ḏdt "
        "'about what was said': ḏdt (ḏ, d, t, a long stroke, the man with hand to mouth) is Moldenke's zedt. Part 02 read "
        "the same group mdt 'matter' at line 25 (and the S43 spelling so at line 40). Moldenke takes zedt as the verb 'to "
        "speak', which would give ḥr + infinitive, 'my mouth speaking'. The reading is not sure.")},
 {'w': 45, 'ln': 62,
  'l': "for · I · your · brother · younger · truly(?)",
  'i': "For I am your younger brother, truly (?),",
  'n': ("ḫr ink pꜣy·k sn šri: a sentence with no verb, pronoun + noun, 'I (am) your younger brother'; ink 'I' as at "
        "line 42. m-rꜥ 'truly, in truth' (the owl, then r, ꜥ and a stroke) is Moldenke's em râ; it is printed as two "
        "groups and joined here as one adverb, since rꜥ alone here is not the sun. The reading is not sure.")},
 {'w': 52, 'ln': 62,
  'l': "and · you · with-me · in · manner · of · father · and · your · wife · with-me · in · manner · of · mother",
  'i': "and you are with me in the manner of a father, and your wife is with me in the manner of a mother.",
  'n': ("ḫr tw·k m-di·i m sḫr n itf 'and you are with me in the manner of a father': a First Present with no verb, the "
        "Late Egyptian pronoun tw·k 'you' (t, w, k) + an adverbial phrase. m-di·i 'with me' (owl, the giving hand, seated "
        "man); m sḫr n 'in the manner of' (sḫr with strokes, line 29); itf 'father' (reed, t, f, seated man). ḫr tꜣy·k "
        "ḥmt m-di·i m sḫr n mwt: the same pattern with a noun subject; mwt 'mother' as at line 42 (the vulture, an r "
        "that gives no sound, t and the seated woman). These are the words Bata said to her at lines 29–30.")},
 {'w': 67, 'ln': 63,
  'l': "is-it · not · now(?) · when-I(?) · sent-you · to · fetch · for-us · seed",
  'i': "Is it not so that, when you sent (me) to fetch seed for us,",
  'n': ("is bn 'is it not …?' as at line 42, here followed by ir, Moldenke's 'now, well'; how these short words divide "
        "is not sure. The question is bn … governs the whole sentence, to the end of the wife's words in the next clause. m-ḏr 'when' (owl, the bundle M36 ḏr, r, a silent w) is a compound conjunction. The seated man "
        "after it is Moldenke's ·i 'I'; the sense wants 'when you sent me', and the man may be the object 'me' written "
        "before the verb. It is read with Moldenke, and the doubt is noted. hꜣb·k 'you sent' (h, ꜣ, b, legs, ·k) is a "
        "sḏm·f after the conjunction. r in n·n prt 'to fetch seed for us': in 'bring, fetch' (the ring-stand "
        "approximated by W25, n); n·n 'for us'; prt 'seed, grain' as at line 14.")},
 {'w': 76, 'ln': 63,
  'l': "and · your · wife · (was) · saying · to-me · come · let-us-make · hour · lying-our",
  'i': "your wife said to me, \"Come, let us make an hour of our lying down\"?",
  'n': ("iw tꜣy·k ḥmt ḥr ḏd n·i: the narrative iw + subject + ḥr + infinitive. Bata now gives her words of line 26 "
        "back to their speaker, the words she had put in his mouth at line 41. mi 'come!' (the owl with the arm, a reed, "
        "strokes, legs). iri·n 'let us make' is printed as two groups (the eye with two reeds; n with strokes) and joined "
        "here, since ·n 'we' is the suffix of the verb. wnwt 'hour' (hare, n, the pot nw, t, star, sun, stroke). sḏr·n "
        "'our lying down' (s, the bundle ḏr, r, the bed approximated by A55, then ·n with strokes; no t this time).")},
 {'w': 87, 'ln': 64,
  'l': "but · look · twisted · it · for-you · into · other-thing",
  'i': "But look, it has been twisted for you into something else.'",
  'n': ("ḫr ptr 'but look!' (ptr as at line 61). pnꜥ sw n·k m kt-ḫt: pnꜥ 'turn over, turn round' (p, n, ꜥ, a sign "
        "like an overturned boat approximated by P1A, and the man with a stick) is Moldenke's 'turn around, pervert'. It "
        "stands first with no subject written, and sw 'it' (the plant M23 sw with w) is its object: 'one has turned it', "
        "which English gives as a passive. The construction is not sure. n·k 'for you'. m kt-ḫt 'into another thing': kt, the feminine of ky 'other' "
        "(basket k, t), and ḫt 'thing' (the sign ḫ, without its t, then crossed strokes and the roll). Moldenke's Glossary "
        "gives the group as one word, ketkhu. A dashed verse point follows.")},
 {'w': 94, 'ln': 64, 'p': True,
  'l': "then-he · (was) · causing · know-he · about · the · happened · all · with-him · and · his · wife",
  'i': "Then he let him know all that had happened with him and his (brother's) wife.",
  'n': ("wn·in·f (in red) ḥr dit ꜥm·f 'then he caused him to know': dit 'cause' (hand and t) + a sḏm·f, ꜥm·f 'he "
        "learns, knows'. ꜥm is written ꜥ, then the sickle U1 with ꜣ, the group mꜣ that Late Egyptian group-writing uses "
        "for m, then m, a silent w and the eye as classifier; Moldenke reads âmamu 'learn, know'. The subject of wn·in·f "
        "is Bata, and the ·f of ꜥm·f is Anubis. m pꜣ ḫpr nb 'about all that had happened': pꜣ ḫpr 'what happened', the "
        "participle with the article; nb 'all' is written with a t, a Late Egyptian habit (line 31). m-di·f ḥnꜥ tꜣy·f "
        "ḥmt 'with him and his wife': the ·f of m-di·f is Bata, the ·f of tꜣy·f is Anubis; ḥnꜥ 'with, and' (V28 ḥ, n, "
        "ꜥ).")},
 {'w': 106, 'ln': 65,
  'l': "then-he · (was) · swearing-it · by · Pre-Harakhti · saying",
  'i': "Then he swore to it (?) by Pre-Harakhti, saying,",
  'n': ("wn·in·f (in red) ḥr ꜥrq·f: ꜥrq 'swear' (ꜥ, r, q, a silent w, and a looped cord approximated by V12 as "
        "classifier). The ·f after it, which Moldenke reads with the verb, is taken as its object, 'swore to it'; it "
        "might instead belong with the n that follows (n·f). n 'by' brings in the god sworn by. pꜣ-Rꜥ-Ḥr-ꜣḫty is printed "
        "as three groups and joined: this time Ḥr-ꜣḫty is the falcon and a god, the horizon sign with t and two strokes "
        "for the ending -ty, two long signs approximated by O1, and two gods. m-ḏd 'saying' is joined as before.")},
 {'w': 115, 'ln': 65,
  'l': "as-for · the · your(-deed) · to · killing-you · in · falsehood · you · with · your · knife · at · place · mouth · of · vulva(?) · the · filthy-one(?)",
  'i': "'As for this (deed) of yours, to kill (me) wrongfully, you with your knife, on the say-so of a vulva (?), the filthy one (?)!'",
  'n': ("The joints of this sentence are not sure. ir pꜣ pꜣy·k 'as for this of yours': ir 'as for' puts what follows "
        "first as the topic; pꜣ pꜣy·k, the article with the possessive, 'the (one) of yours', apparently 'your deed'. r "
        "ḫdb·k m grg 'to kill wrongfully': ḫdb as at line 62, here with ·k. The suffix of an infinitive is normally its object, "
        "'to kill you', which gives no sense here; Moldenke reads 'your killing'. The object 'me' that the sense wants is "
        "not written. grg as at line 62, this time with the man holding up an axe (approximated by A24) "
        "as classifier. iw·k ḫr pꜣy·k nwy 'you with your knife': a clause of circumstance; ḫr 'with, having' (T28, r, strokes, roll), as at line 49; nwy 'knife' as at line 45, with the "
        "curved blade approximated by T30. ḫr st rꜣ n kꜣt tꜣ ḥwt: st rꜣ 'the place of the mouth', the say-so (st "
        "'place' as at line 59; rꜣ 'mouth' with a w and two strokes, which Moldenke reads ruui 'the two doors'); n 'of'. "
        "kꜣt (the two arms D28 kꜣ, t, a stroke, and the lock of hair as classifier) is taken, with doubt, as the word "
        "kꜣt 'vulva', thrown at the wife as an insult. Moldenke reads qat 'trick, cunning'. The classifier, the lock of "
        "hair, which his sign list gives with words of hair and mourning, fits neither well; the English keeps the plain "
        "word with a query. tꜣ "
        "ḥwt 'the filthy one' (V28 ḥ, w, t, a small sign approximated by Aa2, the classifier of what is rotten, strokes) "
        "is Moldenke's 'misery, squalor'; a noun with its article, beside kꜣt or depending on it; also doubtful.")},
 {'w': 133, 'ln': 66, 'p': True,
  'l': "and-he · (was) · taking · a · of · knife · sharp(?)",
  'i': "And he took a sharp (?) knife,",
  'n': ("iw·f ḥr in wꜥ n sfnd 'he took a knife': in 'bring, take' as at line 63; wꜥ n, the indefinite article 'a'. "
        "sfnd 'knife' (s, f, n, d, the knife T30 over the arm with a stick) is Moldenke's sefend, a different word from "
        "Anubis's nwy. gši (the g-sign W11, the pool š with two strokes inside, a reed, and a tall sign with no Unicode "
        "character, approximated by G1) is Moldenke's geshâ 'sharp'. His sign list gives the tall sign as a classifier, "
        "so it is not sounded here. 'Sharp' is his sense, and it is marked doubtful.")},
 {'w': 140, 'ln': 67,
  'l': "and-he · (was) · cutting-off · phallus-his · and-he · (was) · throwing-it · into · the · water",
  'i': "and he cut off his phallus and threw it into the water,",
  'n': ("iw·f ḥr šꜥd ḥnn·f 'and he cut off his phallus': šꜥd 'cut, cut off' (the pool š, ꜥ, d, a slanting stick with "
        "cross-hatching approximated by F37, the knife and the arm with a stick). ḥnn 'phallus' is V28 ḥ, n, the pot nw "
        "used for n, a silent w, the tall sign of gši again, and a small hooked sign approximated by F51, the classifier "
        "of parts of the body, with ·f. iw·f ḥr ḫꜣꜥ·f r pꜣ mw 'and he threw it into the water': ḫꜣꜥ 'throw' (M12 ḫꜣ, ꜣ, "
        "ꜥ, legs) with ·f 'it'. mw 'water' (three water lines) is the stream that Pre set between the brothers.")},
 {'w': 150, 'ln': 67,
  'l': "and · the · catfish · (was) · swallowing-it",
  'i': "and the catfish swallowed it.",
  'n': ("iw pꜣ nꜥr ḥr ꜥm·f: nꜥr is a Nile fish, the catfish (n, ꜥ, r, a silent w, a fish approximated by K1, strokes). "
        "Moldenke's 'nār-fishes' follows the plural strokes, but the article pꜣ is singular: the strokes are the loose "
        "Late Egyptian use. ꜥm 'swallow' is spelled like ꜥm 'know' at line 65 (ꜥ, the group mꜣ for m, m), but with an ox's "
        "head on a pole approximated by F1 and the body-part sign approximated by F51 as classifiers; Moldenke has "
        "'devour'. ·f 'it'.")},
]
