"""Drafter's decisions, Moldenke lines 75-83 (established words w0-w177). Words not listed here use gen.COMMON
(+ COMMON_EXTRA below). Readings of recurring groups follow the published parts 01-04."""

TITLE_EN = "The Tale of the Two Brothers — Bata's wife and the lock of hair"
PART = "Bata's wife and the lock of hair (papyrus pages 8–10)"
ABOUT = ("Bata lives alone in the Valley of the Cedar, hunting by day and sleeping under the cedar that holds his heart. "
         "He builds himself a house, and the Ennead, meeting him, pity him; Pre-Harakhti has Khnum fashion him a wife, "
         "more beautiful than any woman, and the Seven Hathors foretell that she will die a violent death. Bata warns "
         "her to keep away from the sea and tells her the secret of his heart; but the sea pursues her, the cedar takes "
         "a lock of her hair, and the sea carries it to Egypt, to the place where Pharaoh's washermen work. Papyrus "
         "pages 8–10 (Moldenke's lines 75–93), after Anubis has gone home and killed his wife.")

# Extra common words (sign sequence -> reading, say, roles, morph), merged into gen.COMMON.
COMMON_EXTRA = {
    ('M17', 'D21'): ('ir', 'ir', 'p:i p:r', 'ir:0..1'),
    ('M17', 'G43'): ('iw', 'iu', 'p:i p:w', 'iw:0..1'),
    ('M17', 'G43', 'V31'): ('iw·k', 'iuk', 'p:i p:w s:·k', 'iw:0..1 ·k:2'),
    ('G17', 'M3', 'Aa1', 'X1', 'D54'): ('m-ḫt', 'em-khet', 'p:m p:ḫt c:ḫ c:t d', 'm-ḫt:0..4'),
    ('G17', 'M3', 'Aa1', 'X1'): ('m-ḫt', 'em-khet', 'p:m p:ḫt c:ḫ c:t', 'm-ḫt:0..3'),
    ('O4', 'D21', 'Z7', 'N5', 'Z1'): ('hrw', 'heru', 'p:h p:r p:w d d', 'hrw:0..4'),
    ('N29', 'N35', 'W24', 'Z7', 'Z9', 'Y1'): ('qnw', 'qenu', 'p:q p:n c:nw c:w d d', 'qnw:0..5'),
    ('D2', 'D21', 'Z1', 'Aa18', 'Z1'): ('ḥr-sꜣ', 'her-sa', 'p:ḥr c:r d l:sꜣ d', 'ḥr:0..2 sꜣ:3..4'),
    ('M22', 'M22', 'N35', 'N35'): ('nn', 'nen', 'p:n p:n c:n c:n', 'nn:0..3'),
    ('M17', 'K1', 'N35', 'X1', 'N25'): ('int', 'inet', 'p:i p:in c:n p:t d', 'int:0..4'),
    ('D36', 'N37', 'Aa2', 'M1'): ('ꜥš', 'ash', 'p:ꜥ p:š d d', 'ꜥš:0..3'),
    ('D35', 'N35'): ('nn', 'nen', 'p:n p:n', 'nn:0..1'),
    ('T28', 'D21', 'Z4', 'Y1'): ('ẖr', 'kher', 'p:ẖr c:r d d', 'ẖr:0..3'),
    ('U28', 'G1', 'U28', 'G1', 'D1', 'Z1'): ('ḏꜣḏꜣ', 'djadja', 'p:ḏꜣ c:ꜣ p:ḏꜣ c:ꜣ d d', 'ḏꜣḏꜣ:0..5'),
    ('V28', 'Y1', 'E23', 'Z1', 'E23', 'Z1', 'M2'): ('ḥrr', 'herer', 'p:ḥ d p:r d p:r d d', 'ḥrrt:0..6'),
    ('A35', 'A24'): ('qd', 'qed', 'l:qd d', 'qd:0..1'),
    ('D58', 'Aa1', 'N35', 'W24', 'Z7', 'O1'): ('bḫn', 'bekhen', 'p:b p:ḫ p:n d d d', 'bḫn:0..5'),
    ('D46', 'X1', 'Z1', 'I9'): ('ḏrt·f', 'djeretef', 'l:ḏrt c:t d s:·f', 'ḏrt:0..2 ·f:3'),
    ('Aa1', 'X1', 'Y1', 'Z2'): ('ḫt', 'khet', 'p:ḫ p:t d d', 'ḫt:0..3'),
    ('F35', 'I9', 'D21'): ('nfr', 'nefer', 'p:nfr c:f c:r', 'nfr:0..2'),
    ('U23', 'D58', 'Z7', 'A2'): ('ꜣb', 'ab', 'p:ꜣb c:b d d', 'ꜣbi:0..3'),
    ('O1', 'D21', 'D54'): ('pr', 'per', 'p:pr c:r d', 'pri:0..2'),
    ('Q3', 'Z7'): ('pw', 'pu', 'p:p p:w', 'pw:0..1'),
    ('D4', 'N35', 'I9'): ('ir·n·f', 'irenef', 'p:ir p:n s:·f', 'ir:0 sḏm·n·f:1 ·f:2'),
    ('N40', 'G17', 'X1', 'D54'): ('šmt', 'shemet', 'p:šm c:m p:t d', 'šm:0..3'),
    ('D4', 'D21', 'X1'): ('irt', 'iret', 'p:ir c:r p:t', 'ir:0..2'),
    ('Z1', 'N16', 'N23'): ('tꜣ', 'ta', 'd l:tꜣ d', 'tꜣ:0..2'),
    ('N9', 'X1', 'R8', 'R8', 'R8', 'A40'): ('psḏt', 'pesedjet', 'p:psḏ p:t d d d d', 'psḏt:0..5'),
    ('M17', 'G17', 'S29', 'N35', 'Z2'): ('im·sn', 'imsen', 'p:i p:m s:·s s:n d', 'm:0..1 ·sn:2..4'),
    ('M17', 'G17', 'S29', 'X1'): ('im·st', 'imset', 'p:i p:m s:·s s:t', 'm:0..1 ·st:2..3'),
    ('G29', 'Z1', 'X1', 'X3', 'X4', 'Z2', 'A40'): ('bꜣtꜣ', 'Bata', 'p:bꜣ d c:t p:tꜣ d d d', 'bꜣtꜣ:0..6'),
    ('F4', 'X1', 'Z1'): ('ḥꜣt', 'hat', 'p:ḥꜣt c:t d', 'ḥꜣt:0..2'),
    ('M17', 'N35', 'Q3', 'Z7', 'A40'): ('inpw', 'Anubis', 'p:i p:n p:p p:w d', 'inpw:0..4'),
    ('Q3', 'X1', 'D21', 'M17', 'M4', 'D4'): ('ptr', 'peter', 'p:p p:t p:r d d d', 'ptr:0..5'),
    ('Aa1', 'D46', 'D58', 'Z7', 'T30', 'D40'): ('ḫdb', 'khedeb', 'p:ḫ p:d p:b d d d', 'ḫdb:0..5'),
    ('D36', 'N35', 'D54'): ('ꜥn', 'an', 'p:ꜥ p:n d', 'ꜥn:0..2'),
    ('M17', 'N29', 'D21', 'Y1'): ('iqr', 'iqer', 'p:i p:q p:r d', 'iqr:0..3'),
    ('O50', 'Z4'): ('sp-sn', 'sep-sen', 'l:sp n:sn', 'sp:0 sn:1'),
    ('W9', 'G17', 'Z7', 'A40'): ('ẖnmw', 'Khnum', 'p:ẖnm c:m c:w d', 'ẖnmw:0..3'),
    ('O34', 'X1', 'B1', 'N41', 'X1', 'B1'): ('st-ḥmt', 'set-hemet', 'p:z p:t d p:ḥm p:t d', 'st-ḥmt:0..5'),
    ('N41', 'O34', 'A50'): ('ḥms', 'hemes', 'p:ḥm p:z d', 'ḥms:0..2'),
    ('M23', 'Z7'): ('sw', 'su', 'p:sw c:w', 'sw:0..1'),
    ('F4', 'X1', 'Z4', 'F34', 'I9'): ('ḥꜣty·f', 'hatief', 'p:ḥꜣt c:t p:y d s:·f', 'ḥꜣty:0..3 ·f:4'),
    ('V30', 'X1'): ('nb', 'neb', 'p:nb d', 'nb:0..1'),
    ('M18', 'M17', 'M17', 'X1', 'D54'): ('iit', 'iit', 'p:ii c:i c:i p:t d', 'ii:0..4'),
    ('V29', 'V28', 'Y1A'): ('wꜣḥ', 'wah', 'p:wꜣḥ c:ḥ d', 'wꜣḥ:0..2'),
    ('G17', 'D37', 'I9'): ('m-di·f', 'em-dief', 'p:m p:di s:·f', 'm-di:0..1 ·f:2'),
    ('E34', 'N35'): ('wn', 'wen', 'p:wn c:n', 'wnn:0..1'),
    ('X1', 'Z7', 'A1'): ('tw·i', 'tui', 'p:t p:w s:·i', 'tw:0..1 ·i:2'),
    ('W19', 'M17'): ('mi', 'mi', 'p:mi c:i', 'mi:0..1'),
    ('N5', 'Z1'): ('rꜥ', 'ra', 'l:rꜥ d', 'rꜥ:0..1'),
    ('Q1', 'X1', 'O1'): ('st', 'set', 'l:st c:t d', 'st:0..2'),
    ('N35', 'G1'): ('nꜣ', 'na', 'p:n p:ꜣ', 'pꜣ:0..1'),
    ('S29', 'X1'): ('st', 'set', 'p:s p:t', 'st:0..1'),
    ('M17', 'M17', 'G20', 'X1', 'N35A', 'N36', 'Z1', 'N23'): ('ym', 'yem', 'p:y p:y p:m d d d d d', 'ym:0..7'),
    ('M17', 'M17', 'G20', 'N35A', 'N36', 'Z1', 'N23'): ('ym', 'yem', 'p:y p:y p:m d d d d', 'ym:0..6'),
    ('D58', 'V28', 'S29', 'T30', 'D40'): ('bḥs', 'behes', 'p:b p:ḥ p:s d d', 'bḥs:0..4'),
    ('M17', 'G1', 'Z7', 'X1', 'S39', 'F27'): ('iꜣwt', 'iaut', 'p:i p:ꜣ p:w p:t d d', 'iꜣwt:0..5'),
    ('M17', 'G1', 'Z7', 'X1', 'S39', 'F27', 'Z1'): ('iꜣwt', 'iaut', 'p:i p:ꜣ p:w p:t d d d', 'iꜣwt:0..6'),
    ('N25', 'X1', 'Z1'): ('ḫꜣst', 'khaset', 'l:ḫꜣst c:t d', 'ḫꜣst:0..2'),
    ('D2', 'D21', 'Z1'): ('ḥr', 'her', 'p:ḥr c:r d', 'ḥr:0..2'),
    ('N35', 'O34', 'S29', 'X1'): ('n·st', 'neset', 'p:n s:·z c:s s:t', 'n:0 ·st:1..3'),
    ('W25', 'N35'): ('in', 'in', 'p:in c:n', 'ini:0..1'),
    ('G28', 'G17', 'Y1A'): ('gm', 'gem', 'p:gm c:m d', 'gmi:0..2'),
}

# Per-word decisions: est index -> (reading, say, roles, morph) or a dict (with num / q).
WORDS = {
    # l. 75-76
    19: ('ḥnꜥ·f', 'henaf', 'p:ḥ p:n p:ꜥ s:·f', 'ḥnꜥ:0..2 ·f:3'),
    21: ('wrš·f', 'wereshef', 'p:wr c:r d p:š d d s:·f', 'wrš:0..5 ·f:6'),
    22: ('bḥs', 'behes', 'p:b p:ḥ p:w d d', 'bḥs:0..4'),
    24: ('n', 'en', 'p:n', 'ny:0'),
    26: ('iwt·f', 'iutef', 'l:iw c:w p:t d s:·f', 'iwi:0..3 ·f:4'),
    28: ('sḏrt', 'sedjeret', 'p:s p:ḏr c:r d p:t d', 'sḏr:0..5'),
    # l. 76-77
    36: ('n', 'en', 'p:n', 'ny:0'),
    # l. 78
    66: ('n', 'en', 'p:n', 'n:0'),
    68: ('grg', 'gereg', 'c:g c:r p:grg d d', 'grg:0..4'),
    71: ('pr', 'per', 'p:pr c:r d', 'pri:0..2'),
    79: ('ṯḥn', 'tjehen', 'p:ṯ p:ḥ p:n d', 'ṯḥn:0..3'),
    # l. 79
    87: ('sḫrw', 'sekheru', 'p:s p:ḫ p:r d d d', 'sḫr:0..5'),
    91: ('ḏr·f', 'djeref', 'p:ḏr c:r s:·f', 'ḏr:0..1 ·f:2'),
    97: ('n', 'en', 'p:n', 'n:0'),
    # l. 80
    103: ('hꜣ', 'ha', 'p:h p:ꜣ d d', 'hꜣ:0..3'),
    105: ('kꜣ', 'ka', 'p:kꜣ d d', 'kꜣ:0..2'),
    109: ('in', 'in', 'p:i p:n', 'in:0..1'),
    111: ('dy', 'di', 'p:d p:y d', 'dy:0..2'),
    112: ('wꜥ·ṯi', 'watji', 'p:wꜥ c:ꜥ d d s:·ṯ s:i', 'wꜥ:0..3 ·ti:4..5'),
    114: ('ḫꜣꜥ·k', 'khaak', 'p:ḫꜣ c:ꜣ p:ꜥ d s:·k', 'ḫꜣꜥ:0..3 ·k:4'),
    115: ('niwt·k', 'niutek', 'l:niwt c:t d s:·k', 'niwt:0..2 ·k:3'),
    # l. 81
    126: ('ḫdb', 'khedeb', 'p:ḫ p:d p:b d d d', 'ḫdb:0..5'),
    133: ('wšbt', 'weshebet', 'p:w p:š p:b p:t d d', 'wšb:0..5'),
    134: ('thꜣw', 'tehau', 'p:t p:h p:ꜣ d d d', 'thꜣ:0..5'),
    136: ('r·k', 'erek', 'p:r s:·k', 'r:0 ·k:1'),
    138: ('ḥꜣty·sn', 'hatisen', 'p:ḥꜣt c:t p:y d s:·s s:n d', 'ḥꜣty:0..3 ·sn:4..6'),
    139: ('sḫm', 'sekhem', 'p:sḫm c:m d', 'sḫm:0..2'),
    # l. 82
    150: ('n', 'en', 'p:n', 'n:0'),
    153: ('qd·k', 'qedek', 'l:qd d s:·k', 'qd:0..1 ·k:2'),
    157: ('n', 'en', 'p:n', 'n:0'),
    159: ('tm·k', 'temek', 'c:t p:tm c:m d s:·k', 'tm:0..3 ·k:4'),
    161: ('wꜥ', 'wa', 'p:wꜥ c:ꜥ d d', 'wꜥ:0..3'),
    # l. 83
    167: ('iry', 'iri', 'p:i p:r p:y d d d', 'iry:0..5'),
    173: ('ḥꜥw·st', 'hauset', 'p:ḥ p:ꜥ d d d d s:·s s:t', 'ḥꜥw:0..5 ·st:6..7'),
}

# Restored glyphs (positions within the established word) where Moldenke's brackets cover only part of it.
RESTORED = {16: [0], 23: [5], 34: [2]}

PRE_HARAKHTI_B = {'reading': 'pꜣ-rꜥ-ḥr-ꜣḫty', 'say': 'Pre-Harakhti',
                  'roles': 'p:pꜣ c:ꜣ l:rꜥ d l:ḥr d l:ꜣḫ p:t p:y d d d d', 'morph': 'pꜣ-rꜥ-ḥr-ꜣḫty:0..12', 'q': ''}

GROUPS = {
    145: [([(145, 0, 2), (146, 0, 2), (147, 0, 9)], PRE_HARAKHTI_B)],
}

OPEN_NOTE = ("In red: ḫr ir m-ḫt hrw qnw ḥr-sꜣ nn 'now, after many days after this', the paragraph opening of lines 4 "
             "and 17 (part 01), here written in full. m-ḫt 'after' (owl, the wood-pile M3 ḫt with ḫ and t, legs); hrw "
             "'days' (h, r, w, sun, stroke) and qnw 'many' (q, n, the pot nw, w, crossed strokes, roll), each followed "
             "by a dashed verse point; ḥr-sꜣ 'after', literally 'on the back of' (the face ḥr with r, the sꜣ-sign "
             "Aa18); nn 'this' (the doubled rush with two n's).")

UNITS = [
 {'w': 0, 'ln': 75, 'p': True,
  'l': "now · as-for · after · days · many · after · this",
  'i': "Now, many days after this,",
  'n': OPEN_NOTE + " The time-clause belongs with what follows."},
 {'w': 7, 'ln': 75,
  'l': "while · his · brother · younger · (was) · in · the · valley · the · cedar · and · not · one · with-him",
  'i': "his younger brother was in the Valley of the Cedar, with no one beside him.",
  'n': ("iw pꜣy·f sn šri m tꜣ int pꜣ ꜥš: iw + noun subject + an adverbial phrase, a First Present made into a "
        "circumstance ('his younger brother being in …'). The ·f of pꜣy·f is Anubis, with whom part 04 ended; šri is "
        "the sparrow alone. tꜣ int pꜣ ꜥš 'the Valley of the Cedar' as at line 70 (int with the hill-country sign "
        "approximated by N25; ꜥš with the tree). iw nn wꜥ ḥnꜥ·f 'there being no one with him': nn stands for Late "
        "Egyptian bn (the house writes nn as printed), here before a noun, 'there is not'; the reed of iw is restored "
        "by Moldenke. wꜥ 'one, anyone' (the harpoon wꜥ, ꜥ, stroke); ḥnꜥ·f 'with him' (V28 ḥ, n, ꜥ, ·f).")},
 {'w': 20, 'ln': 76,
  'l': "and · spent-the-day-he · hunting · game · of · desert",
  'i': "He would spend the day hunting the game of the desert,",
  'n': ("The papyrus writes bḥw; read bḥs 'hunt', as Moldenke does (he calls beḥu a mistake of the scribe). The w-coil "
        "keeps its sound in the signs. iw wrš·f bḥs: wrš 'spend the day (doing something)' (a swallow-like bird "
        "approximated by G36 wr, r, an unsounded w, š, the sun and a stroke) with ·f, a sḏm·f after iw, and the "
        "infinitive bḥs after it without ḥr (line 85 writes ḥr). Moldenke takes wrš as a noun 'time', 'his time'. "
        "bḥs is spelled b, ḥ, then the knife and the arm with a stick as classifiers. iꜣwt 'cattle, herd' as at line "
        "4 (the hide F27 is restored), here the wild beasts, the game; a dashed verse point follows. n ḫꜣst 'of the "
        "desert': the hill-country sign N25 as logogram ḫꜣst with t and a stroke; Moldenke reads it set or ment "
        "'country'.")},
 {'w': 26, 'ln': 76,
  'l': "came-he · to · lie-down · under · the · cedar · which · heart-his · (was) · on · top · of · its · flower · in · evening",
  'i': "and in the evening he would come to lie down under the cedar on the top of whose flower his heart was.",
  'n': ("iwt·f r sḏrt 'he came to lie down': iwt 'come', the walking legs read iw, w, t and the legs again, with ·f. "
        "The form is not sure: a sḏm·f of iwi written with its t, or the infinitive with the suffix as subject; the "
        "sense, 'he came', is clear. r sḏrt 'to lie down, spend the night' (s, the bundle ḏr with r, the bed "
        "approximated by A55, t, and a man with a stick approximated by A24). ẖr pꜣ ꜥš 'under the cedar': T28 ẖr with "
        "r and strokes, as at line 50; Moldenke here glosses it 'at'. pꜣ ꜥš nty ḥꜣty·f ḥr ḏꜣḏꜣ n tꜣy·f ḥrr "
        "'the cedar which his heart (was) on the top of its flower': nty + a clause with no verb, and tꜣy·f takes up "
        "the cedar, so 'on the top of whose flower his heart was'. ḥꜣty·f 'his heart' (the lion's forepart ḥꜣt, t, "
        "the ending -y, the jar) is Bata's; ḏꜣḏꜣ 'head, top' and ḥrr 'flower' (for ḥrrt) as at line 71 (the stroke of ḥr is "
        "restored). This is the hiding-place Bata told Anubis of at line 71. m rwhꜣ 'in the evening' (r, w, h, ꜣ, the "
        "sky with the sun) closes the sentence.")},
 {'w': 41, 'ln': 76, 'p': True,
  'l': "now · as-for · after · days · many · after · this",
  'i': "Now, many days after this,",
  'n': OPEN_NOTE + " This time m-ḫt is printed without the legs, and papyrus page 9 has begun."},
 {'w': 48, 'ln': 77,
  'l': "then-he · (was) · building · for-him · a · mansion · in · hand-his · (in) · the · valley · the · cedar",
  'i': "he built himself a mansion with his own hand in the Valley of the Cedar,",
  'n': ("wn·in·f ḥr qd (in red) 'then he built': wn·in + ḥr + infinitive, the narrative 'then'. qd 'build' is the man "
        "building a wall, written as a word-sign, with a standing man holding a stick (approximated by A24) as a second "
        "classifier. n·f 'for himself', the reflexive dative. wꜥ bḫn 'a mansion': wꜥ as the indefinite article; bḫn "
        "(b, ḫ, n, then the pot nw and w that Moldenke reads in his bekhennu, unsounded here, and the house) is a "
        "large house or tower; Moldenke 'citadel, home'. m ḏrt·f 'with his (own) hand': m of means; ḏrt 'hand' (D46 "
        "as word-sign, t, stroke). tꜣ int pꜣ ꜥš follows with no m printed before it; the sense wants 'in'.")},
 {'w': 60, 'ln': 78,
  'l': "it · filled · with · things · all · good · because-of · wishing · found · for-him · household",
  'i': "and it was filled with every good thing, for he wished to set up a household for himself.",
  'n': ("iw·f mḥ m ḫt nb nfr 'it (was) filled with every good thing': iw + pronoun + the stative of mḥ 'fill' (the "
        "looped sign V22 mḥ, roll); ·f is the mansion. ḫt 'things' (ḫ, t, roll, strokes); nb 'all, every' and nfr "
        "'good' (the heart-and-windpipe sign nfr with f and r). n ꜣb grg n·f pr: n 'because of', here before an "
        "infinitive; ꜣb 'wish, desire' (the chisel U23 ꜣb with b, an unsounded w, the man with hand to mouth). grg "
        "'found, establish' is the same spelling as grg 'lie' at line 62 (g, r, the pick U17 grg, roll, the man with "
        "an axe approximated by A24), here a different word; Moldenke reads ger 'be possessed of'. "
        "grg pr 'to found a house' is to set up a household, a home with a wife in it, which is what follows.")},
 {'w': 71, 'ln': 78,
  'l': "going-out · it-is · did-he · from · his · mansion · and-he · (was) · meeting · the · Ennead",
  'i': "He came out of his mansion and met the Ennead,",
  'n': ("pr pw ir·n·f m pꜣy·f bḫn 'going out is what he did from his mansion': infinitive + pw + ir·n·f, as spr pw "
        "ir·n·f at line 74, a quick step in the story. pr 'go out' (the house pr, r, legs) is written without the t "
        "of its infinitive. iw·f ḥr ṯḥn tꜣ psḏt 'and he met the Ennead': ṯḥn 'meet, encounter' (the tethering rope ṯ, "
        "V28 ḥ, n, legs) is Moldenke's theḥen. psḏt 'the Ennead', the company of nine gods: the disk N9 psḏ, t, three "
        "god-signs (the plural) and a seated god; a feminine collective, so tꜣ. A dashed verse point follows.")},
 {'w': 82, 'ln': 79,
  'l': "and-they · (were) · going · on · doing · plans · of · its · land · all-of-it",
  'i': "as they went about attending to the affairs of their whole land.",
  'n': ("iw·sn ḥr šmt ḥr irt 'they going, doing': iw + ·sn 'they' + ḥr + infinitive, a circumstance; the second ḥr + "
        "infinitive says what they went about. irt 'do' (eye, r, t). sḫrw 'plans, affairs' (s, ḫ, r, a silent w, "
        "roll, strokes), the word of line 4. n pꜣy·st tꜣ ḏr·f 'of its whole land': pꜣy·st 'its' (the possessive "
        "article with the suffix ·st, she, it) refers to the Ennead, feminine in grammar, so 'their'. tꜣ 'land' as at "
        "line 60; ḏr·f 'its entirety' (the bundle ḏr, r, ·f), 'all of it'.")},
 {'w': 92, 'ln': 79,
  'l': "then · the · Ennead · (was) · speaking · by(?) · one · of-them · (was) · speaking · to-him",
  'i': "Then the Ennead spoke through (?) one of them, who said to him,",
  'n': ("wn·in tꜣ psḏt ḥr ḏd (in red) 'then the Ennead spoke'. What follows is not sure: n wꜥ im·sn ḥr ḏd n·f. "
        "Moldenke reads n 'to', which gives 'spoke to one of them', but the speech that follows is addressed to Bata. "
        "n is taken here as 'by, through' (n for m, as at line 74), 'through one of them, (who was) saying to him', "
        "the gods speaking with one voice. ḏd 'say' (the cobra-like sign I10, hand); wꜥ im·sn 'one of them' as at line "
        "61.")},
 {'w': 103, 'ln': 80,
  'l': "O · Bata · bull · of · the · Ennead · (is-it-that) · you · here · alone",
  'i': "'O Bata, bull of the Ennead, are you here alone,",
  'n': ("hꜣ 'O!' (h, ꜣ, an unsounded w, the man with hand to mouth), Moldenke's hau, calls on Bata. kꜣ n tꜣ psḏt "
        "'bull of the Ennead', without the article: kꜣ 'bull' (the two arms D28 kꜣ, the phallus sign approximated by D53, and the bull), "
        "a title of strength and virility, given now to the man who cut off his phallus at line 67. in iw·k dy wꜥ·ṯi: "
        "in (reed, n) opens a question; Moldenke reads it 'but'. iw·k dy 'you (are) here': dy 'here' (hand, two "
        "strokes, a small sign approximated by U38), as at line 58. wꜥ·ṯi 'being alone': wꜥ (harpoon, ꜥ, stroke, the "
        "sparrow) with the stative ending ·ṯi written with the rope ṯ and a reed, as sḫm·ṯi at line 38; the ending of "
        "the 2nd person, 'you being alone'. Moldenke takes it as feminine (his uât̲h̲â); the same ending serves the 3rd person feminine, but here the gods are speaking to Bata.")},
 {'w': 113, 'ln': 80,
  'l': "having · left-you · town-your · at · front · of · the · wife · of · Anubis · your · brother · elder",
  'i': "having left your town because of the wife of Anubis your elder brother?",
  'n': ("iw ḫꜣꜥ·k niwt·k 'you having left your town': iw + a sḏm·f, a circumstance of what is past. ḫꜣꜥ 'leave, "
        "abandon' (the plant M12 ḫꜣ, ꜣ, ꜥ, legs) as at line 67, where it was 'throw'. niwt·k 'your town' (the crossroads "
        "O49 niwt, t, stroke, ·k). r ḥꜣt 'at the front of, before' (r; the lion's forepart ḥꜣt, t, stroke), here, with "
        "Moldenke, 'on account of'. tꜣ ḥmt n Inpw 'the wife of Anubis', with the genitive n; pꜣy·k sn ꜥꜣ 'your elder "
        "brother' runs into line 81.")},
 {'w': 125, 'ln': 81,
  'l': "look · killed · his · wife",
  'i': "See, his wife has been killed,",
  'n': ("ptr 'look!' (p, t, r, a reed, the stick M4, the eye) as at line 64. ḫdb tꜣy·f ḥmt 'his wife is killed': ḫdb "
        "'kill' (the spiked-ball sign read ḫ, d, b, a silent w, the knife and the arm) has no suffix, and the noun "
        "after it is taken as its subject in a passive sense, 'has been killed'. The ·f of tꜣy·f is Anubis, who "
        "killed her at line 74.")},
 {'w': 129, 'ln': 81,
  'l': "and · you · returned · to-him · answer · wrongs · all · against-you",
  'i': "and you have given him back an answer (?) for every wrong done against you.'",
  'n': ("The construction is not sure. ḫr 'and so' (Aa1, r) + iw·k + the infinitive ꜥn 'turn back, return' (ꜥ, n, "
        "legs; at line 72 'again'), without ḥr. n·f 'to him' is Anubis. wšbt 'answer' (w, š, b, t, crossed strokes, "
        "the man with hand to mouth), Moldenke's 'declare', is the word of line 72. thꜣw nb r·k 'every wrong against "
        "you': thꜣ 'transgress, do wrong' (t, h, ꜣ, a bent leg approximated by D56, legs, strokes) as a plural noun; "
        "nb with a t, the Late Egyptian habit; r·k 'against you' (r, ·k). Taken as: Bata's words at the water (lines "
        "61–66) answered every wrong done to him, and Anubis, moved by them, has now killed the wife who wronged him; at line 72 Bata foretold that the wrong done to him would be answered. A dashed verse "
        "point follows wšbt. The gods' words end here.")},
 {'w': 137, 'ln': 81,
  'l': "and · hearts-their · distressed(?) · for-him · to · excellence · twice",
  'i': "And their hearts were sore (?) for him, very much indeed.",
  'n': ("iw ḥꜣty·sn sḫm n·f: iw + noun subject + a stative, a circumstance. ḥꜣty·sn 'their hearts' (ḥꜣt, t, -y, the "
        "jar, ·sn). sḫm is spelled as at line 38 (the staff approximated by S42 sḫm, the owl drawn without a face and "
        "approximated, and the sparrow of bad things) but without the stative ending; Moldenke reads sekhmer "
        "'distressed', with an r the signs do not have. Of hearts, the sense here is 'troubled, sore'; the reading is "
        "not sure. r iqr sp-sn 'very much, (twice)' as at line 68.")},
 {'w': 144, 'ln': 82,
  'l': "and · Pre-Harakhti · (was) · speaking · to · Khnum",
  'i': "And Pre-Harakhti said to Khnum,",
  'n': ("iw pꜣ-Rꜥ-Ḥr-ꜣḫty ḥr ḏd n H̱nmw: the narrative iw + subject + ḥr + infinitive. The name is printed as three "
        "groups and joined, spelled as at line 65. H̱nmw 'Khnum' (the jug W9 ẖnm, m, w, the seated god), the potter "
        "god who shapes living beings.")},
 {'w': 152, 'ln': 82,
  'l': "so · fashion-you · a · of · woman · for · Bata · not-do-you(?) · sit · alone",
  'i': "'Do fashion a woman for Bata, so that he (?) does not live alone.'",
  'n': ("iḫ qd·k 'so, make!': iḫ (reed, the sign ḫ, roll) urging a command, as at line 69, with a sḏm·f, 'you should "
        "fashion'. qd 'build, fashion' (the man building a wall, the man with a stick) is the verb of line 77, here of "
        "Khnum forming a person. wꜥ n st-ḥmt 'a woman': wꜥ n + noun, the indefinite article; st-ḥmt 'woman' (the "
        "bolt s, t, a small seated woman; then ḥmt as at line 1). n Bꜣtꜣ 'for Bata'. tm·k ḥms wꜥ: tm 'not to do' (t, "
        "the sledge tm, the owl drawn without a face, roll) + a sḏm·f, 'so that … not'. The suffix is ·k 'you', which "
        "the sense does not want, since it is Bata who is not to sit alone; it is kept as written. ḥms 'sit, dwell' "
        "(the well N41 ḥm, the bolt s, a man on a chair approximated by A50); wꜥ 'alone', the stative, with the "
        "sparrow.")},
 {'w': 162, 'ln': 83, 'p': True,
  'l': "then · Khnum · (was) · making · for-him · companion · sit(?) · him(?)",
  'i': "Then Khnum made him a companion to live with him (?).",
  'n': ("wn·in H̱nmw ḥr irt n·f (in red) 'then Khnum made for him'. iry 'companion' (reed, r, two strokes, a seated "
        "figure approximated by A40, roll, and a seated woman, partly broken and approximated) is Moldenke's ȧri "
        "'companion, wife'; a feminine ending is not written. ḥms sw: ḥms 'sit, dwell' as at line 82, then sw 'him' "
        "(the plant sw, w), which Moldenke reads here; how ḥms sw joins the sentence is not clear. Taken as 'a "
        "companion to dwell (with) him'.")},
 {'w': 170, 'ln': 83,
  'l': "she · beautiful · in · limbs-her · more-than · woman · every · which · in · the · land · entire",
  'i': "She was more beautiful in her body than any woman in the whole land,",
  'n': ("iw·st nfr m ḥꜥw·st: iw + ·st 'she' + the adjective-verb nfr 'be beautiful', 'she being beautiful'. ḥꜥw "
        "'limbs, body' (V28 ḥ, ꜥ, an unsounded t, a flesh-sign approximated by F51, strokes, and the seated woman, "
        "which Moldenke says is taken over from the word after) with ·st. r st-ḥmt nb 'than any woman': r after an "
        "adjective makes the comparison; nb with its Late Egyptian t. nty m pꜣ tꜣ ḏr 'who is in the whole land': tꜣ as "
        "at line 79; ḏr 'entirety' is printed without the ·f of ḏr·f.")},
]
