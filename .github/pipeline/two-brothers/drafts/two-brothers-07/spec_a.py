"""Drafter's decisions, Moldenke lines 117-125 (established words w0-w178). Words not listed here use gen.COMMON
(+ COMMON_EXTRA below). Readings of recurring groups follow the published parts 01-06."""

TITLE_EN = "The Tale of the Two Brothers — Anubis finds Bata's heart"
PART = "Anubis finds Bata's heart (papyrus pages 13–14)"
ABOUT = ("Anubis reaches the Valley of the Cedar and finds his younger brother lying dead on his bed. He searches for "
         "Bata's heart under the cedar for three years, and in the fourth, as he is about to give up and go home, he "
         "finds it, a kernel (?), and puts it in a bowl of cool water. In the night the heart drinks up the water, "
         "Bata stirs, drinks from the bowl and lives again, and tells his brother his plan: he will become a great bull and "
         "be taken to Pharaoh, where his wife is. Papyrus pages 13–14 (Moldenke's lines 117–133), after Anubis's beer "
         "has frothed and he has set out for the valley.")

# Extra common words (sign sequence -> reading, say, roles, morph), merged into gen.COMMON.
COMMON_EXTRA = {
    # from part 05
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
    # added for part 06
    ('O29', 'O1', 'O1', 'A40'): ('pr-ꜥꜣ', 'per-aa', 'l:ꜥꜣ l:pr d d', 'pr-ꜥꜣ:0..3'),
    ('S34',): ('ꜥnḫ', 'ankh', 'l:ꜥnḫ', 'ꜥnḫ:0'),
    ('U28',): ('wḏꜣ', 'wedja', 'l:wḏꜣ', 'wḏꜣ:0'),
    ('S29',): ('snb', 'seneb', 'l:snb', 'snb:0'),
    ('G23', 'X1', 'Z4', 'G14', 'A24', 'A1', 'Z2'): ('rḫtyw', 'rekhtiu', 'p:rḫ p:t p:y d d d d', 'rḫty:0..6'),
    ('N25', 'X1', 'Z1'): ('ḫꜣst', 'khaset', 'l:ḫꜣst c:t d', 'ḫꜣst:0..2'),
    ('U36', 'Z1', 'A40', 'I9'): ('ḥm·f', 'hemef', 'l:ḥm d d s:·f', 'ḥm:0..2 ·f:3'),
    ('M17', 'Z7', 'X1', 'Z7'): ('iw·tw', 'iutu', 'p:i p:w s:·t s:w', 'iw:0..1 ·tw:2..3'),
    ('M17', 'Z7', 'X1', 'Z7', 'A40'): ('iw·tw', 'iutu', 'p:i p:w s:·t s:w d', 'iw:0..1 ·tw:2..4'),
    ('E34', 'N35', 'M17', 'N35', 'X1', 'Z7'): ('wn·in·tw', 'wenintu', 'p:wn c:n p:i p:n s:·t s:w', 'wn-in:0..3 ·tw:4..5'),
    ('Aa1', 'D21', 'G1', 'Z7', 'X1', 'Z4', 'A24'): ('ḫrꜣwt', 'kheraut', 'p:ḫ p:r p:ꜣ p:w p:t d d', 'ḫrꜣ:0..6'),
    ('S29', 'X1', 'Z4', 'Aa2', 'Z2'): ('sty', 'sety', 'p:s p:t p:y d d', 'sty:0..4'),
    ('L1', 'D21', 'Z7'): ('ḫpr', 'kheper', 'p:ḫpr c:r d', 'ḫpr:0..2'),
    ('V28', 'D58', 'S29', 'Z7', 'V6', 'Z2'): ('ḥbsw', 'hebesu', 'p:ḥ p:b p:s p:w d d', 'ḥbs:0..5'),
    ('N35', 'D58', 'D46', 'T10', 'D3'): ('nbd', 'nebed', 'p:n p:b p:d d d', 'nbd:0..4'),
    ('V7', 'X1', 'Z4', 'D3'): ('šnty', 'shenti', 'p:šn p:t p:y d', 'šnty:0..3'),
    ('N35', 'G1', 'N35'): ('nꜣ', 'na', 'p:n p:ꜣ p:n', 'pꜣ:0..2'),
    ('D21', 'V13', 'A1', 'B1', 'Z2'): ('rmṯ', 'remetj', 'p:r p:ṯ d d d', 'rmṯ:0..4'),
    ('V28', 'N35', 'D36'): ('ḥnꜥ', 'hena', 'p:ḥ p:n p:ꜥ', 'ḥnꜥ:0..2'),
    ('W25', 'N35', 'S29', 'X1'): ('in·st', 'inset', 'p:in c:n s:·s s:t', 'ini:0..1 ·st:2..3'),
    ('A12', 'A1'): ('mšꜥ', 'mesha', 'l:mšꜥ d', 'mšꜥ:0..1'),
    ('N37', 'D36', 'D46', 'F37', 'T30', 'D40'): ('šꜥd', 'shad', 'p:š p:ꜥ p:d d d d', 'šꜥd:0..5'),
    ('G17', 'W19', 'X1', 'X1', 'Y1A'): ('m-mitt', 'em-mitet', 'p:m p:mi p:t p:t d', 'm:0 mitt:1..4'),
    ('M17', 'G17', 'G20'): ('imi', 'imi', 'p:i p:m c:m', 'imi:0..2'),
    ('M17', 'G43', 'I9'): ('iw·f', 'iuef', 'p:i p:w s:·f', 'iw:0..1 ·f:2'),
    ('N16', 'Z1', 'N23'): ('tꜣ', 'ta', 'l:tꜣ d d', 'tꜣ:0..2'),
    ('M36', 'D21', 'I9'): ('ḏr·f', 'djeref', 'p:ḏr c:r s:·f', 'ḏr:0..1 ·f:2'),
    ('G17', 'D37'): ('m-di', 'em-di', 'p:m p:di', 'm-di:0..1'),
    ('N35A',): ('mw', 'mu', 'l:mw', 'mw:0'),
    ('R8', 'A40'): ('nṯr', 'netjer', 'l:nṯr d', 'nṯr:0..1'),
    ('V28', 'V4', 'G1', 'Z7', 'X1', 'Aa2', 'Z2'): ('ḥwꜣwt', 'huaut', 'p:ḥ p:wꜣ c:ꜣ p:w p:t d d', 'ḥwꜣ:0..6'),
    ('D4', 'D21'): ('ir', 'ir', 'p:ir c:r', 'ir:0..1'),
    ('G29', 'Z1', 'X1', 'X3', 'X4', 'Z2'): ('bꜣtꜣ', 'Bata', 'p:bꜣ d c:t p:tꜣ d d', 'bꜣtꜣ:0..5'),
    # added for part 07
    ('G35', 'N29', 'D54'): ('ꜥq', 'aq', 'p:ꜥq c:q d', 'ꜥq:0..2'),
    ('S29', 'M36', 'D21', 'A55', 'A24'): ('sḏr', 'sedjer', 'p:s p:ḏr c:r d d', 'sḏr:0..4'),
    ('S29', 'M36', 'D21', 'A55', 'X1', 'A24'): ('sḏrt', 'sedjeret', 'p:s p:ḏr c:r d p:t d', 'sḏr:0..5'),
    ('G14', 'D21', 'A24'): ('mwt', 'mut', 'p:mwt p:r d', 'mwt:0..2'),
    ('F4', 'X1', 'Z4', 'F34', 'A1'): ('ḥꜣty', 'hati', 'p:ḥꜣt c:t p:y d d', 'ḥꜣty:0..4'),
    ('G43', 'M12', 'G1', 'Aa1', 'D54'): ('wḫꜣ', 'wekha', 'p:w p:ḫꜣ c:ꜣ c:ḫ d', 'wḫꜣ:0..4'),
    ('G43', 'M12', 'G1', 'Aa1', 'D54', 'I9'): ('wḫꜣ·f', 'wekhaf', 'p:w p:ḫꜣ c:ꜣ c:ḫ d s:·f', 'wḫꜣ:0..4 ·f:5'),
    ('F18', 'D36', 'Z7', 'Y1', 'A24'): ('bḥꜥw', 'behau', 'p:bḥ p:ꜥ p:w d d', 'bḥꜥ:0..4'),
    ('I6', 'G17', 'X1', 'O49'): ('kmt', 'Kemet', 'p:km c:m p:t d', 'kmt:0..3'),
    ('M17', 'G47', 'G1', 'D40'): ('iṯꜣ', 'itja', 'p:i p:ṯꜣ c:ꜣ d', 'iṯi:0..3'),
    ('M17', 'G47', 'G1', 'D40', 'A1'): ('iṯꜣ·i', 'itjai', 'p:i p:ṯꜣ c:ꜣ d s:·i', 'iṯi:0..3 ·i:4'),
    ('G17', 'X1', 'Z7', 'V31'): ('mtw·k', 'metuk', 'p:m p:t p:w s:·k', 'mtw:0..2 ·k:3'),
    ('G40', 'G1', 'M17', 'M17', 'V31'): ('pꜣy·k', 'payek', 'p:pꜣ c:ꜣ p:y p:y s:·k', 'pꜣy:0..3 ·k:4'),
    ('N35', 'U19', 'W24', 'Z7', 'D4'): ('nw', 'nu', 'c:n p:nw c:nw c:w d', 'nw:0..4'),
}

N_TO = ('n', 'en', 'p:n', 'n:0')          # the preposition 'to, for' (not the genitive)

# Per-word decisions: est index -> (reading, say, roles, morph) or a dict (with num / q).
WORDS = {
    # l. 117-118
    19: ('ḥꜥṯi', 'hatji', 'p:ḥ p:ꜥ p:ṯ p:i d d', 'ḥꜥṯi:0..5'),
    23: ('rmi', 'remi', 'p:r p:m p:i c:i d', 'rmi:0..4'),
    24: ('m-ḏr', 'em-djer', 'p:m p:ḏr c:r d d', 'm-ḏr:0..4'),
    # l. 119
    50: ('ẖr·f', 'kheref', 'p:ẖr c:r d d s:·f', 'ẖr:0..3 ·f:4'),
    52: ('rwhꜣ', 'ruha', 'p:r p:w p:h p:ꜣ d d d', 'rwhꜣ:0..6'),
    # l. 120
    55: {'reading': 'ḫmt', 'say': 'khemet', 'roles': 'n:ḫmt', 'morph': 'ḫmt:0', 'num': 3},
    56: ('rnpt', 'renpet', 'l:rnpt c:t d d', 'rnpt:0..3'),
    57: N_TO,
    60: ('gm·f', 'gemef', 'p:gm c:m d s:·f', 'gmi:0..2 ·f:3'),
    67: {'reading': 'fdw', 'say': 'fedu', 'roles': 'n:fdw', 'morph': 'fdw:0', 'num': 4},
    68: ('rnpt', 'renpet', 'l:rnpt c:t d', 'rnpt:0..2'),
    # l. 121
    82: ('dwꜣw', 'duau', 'p:dwꜣ c:ꜣ p:w d d', 'dwꜣw:0..4'),
    83: ('i.n·f', 'inef', 'p:i d p:n s:·f', 'in:0..2 ·f:3'),
    90: ('ḥḏ', 'hedj', 'p:ḥḏ c:ḏ d', 'ḥḏ:0..2'),
    91: {'reading': 'snnw', 'say': 'senenu', 'roles': 'n:sn p:n', 'morph': 'snnw:0..1', 'num': 2},
    92: ('hrw', 'heru', 'p:h p:r d d', 'hrw:0..3'),
    # l. 122
    103: ('wrš', 'weresh', 'p:wr c:r d p:š d d', 'wrš:0..5'),
    112: ('nw', 'nu', 'c:n p:nw c:nw c:w d', 'nw:0..4'),
    # l. 123
    120: ('iꜣr', 'iar', 'p:i p:ꜣ p:ir c:r d d d', 'iꜣr:0..6'),
    125: ('ḫr·st', 'kherset', 'p:ḫr c:r d d s:·s s:t', 'ḫr:0..3 ·st:4..5'),
    126: ('ist', 'iset', 'p:i p:s p:t', 'ist:0..2'),
    # l. 124
    138: ('gꜣy', 'gay', 'p:g p:ꜣ p:y p:y d', 'gꜣy:0..4'),
    141: ('qbḥ', 'qebeh', 'p:q p:b d d d', 'qbḥ:0..4'),
    144: ('ḫꜣꜥ·f', 'khaaf', 'p:ḫꜣ c:ꜣ p:ꜥ d s:·f', 'ḫꜣꜥ:0..3 ·f:4'),
    145: ('r·f', 'ref', 'p:r s:·f', 'r:0 ·f:1'),
    155: ('m-ḫt', 'em-khet', 'p:m p:ḫt c:ḫ d', 'm-ḫt:0..3'),
    156: ('grḥ', 'gereh', 'p:g p:r p:ḥ d d d', 'grḥ:0..5'),
    # l. 125
    159: ('ḥꜣty·f', 'hatief', 'p:ḥꜣt c:t p:y d s:·f d', 'ḥꜣty:0..3,5 ·f:4'),
    160: ('ꜥm', 'am', 'p:ꜥ p:mꜣ c:ꜣ c:m d d d', 'ꜥm:0..6'),
    166: ('nš', 'nesh', 'p:n p:š d d', 'nš:0..3'),
    168: ('ḥꜥw·f', 'hauf', 'p:ḥ p:ꜥ d d d s:·f', 'ḥꜥw:0..4 ·f:5'),
}

# Moldenke's bracket in iw·f (l. 125) covers only the w.
RESTORED = {170: [1]}

M_RA = {'reading': 'm-rꜥ', 'say': 'em-ra', 'roles': 'p:m p:r p:ꜥ d', 'morph': 'm-rꜥ:0..3', 'q': ''}
SSP_N_F = {'reading': 'šsp·n·f', 'say': 'shesepenef', 'roles': 'p:šsp c:p d p:n s:·f', 'morph': 'šsp:0..2 sḏm·n·f:3 ·f:4',
           'q': ''}

GROUPS = {
    29: [([(29, 0, 1), (30, 0, 3)], M_RA)],
    63: [([(63, 0, 3), (64, 0, 2)], SSP_N_F)],
}

UNITS = [
 {'w': 0, 'ln': 117, 'p': True,
  'l': "and-he · (was) · entering · into · the · mansion · of · his · brother · younger",
  'i': "And he went into the mansion of his younger brother,",
  'n': ("iw·f ḥr ꜥq r pꜣ bḫn n pꜣy·f sn šri: iw + subject + ḥr + infinitive, the narrative 'and he …'; ·f is Anubis, "
        "who set out for the Valley of the Cedar at line 116. ꜥq r 'enter into' (the cormorant G35 ꜥq, q, legs) as at "
        "line 113. bḫn 'mansion, large house' (b, the sieve ḫ, n, the pot nw, an unsounded w, the house sign) is the word of "
        "line 77, the mansion Bata built in the valley; Moldenke 'citadel, home, abode'. n 'of', the genitive. Moldenke's page 35 "
        "begins inside pꜣ.")},
 {'w': 10, 'ln': 117,
  'l': "and-he · (was) · finding · his · brother · younger · lying · on · his · bed · and-he · dead",
  'i': "and he found his younger brother lying on his bed, dead.",
  'n': ("iw·f ḥr gm pꜣy·f sn šri sḏr 'he found his younger brother lying': gm 'find' (the ibis G28 gm, m, the upright "
        "roll), then sḏr 'lie, lie down' (s, the bundle M36 ḏr, r, the lion-legged bed approximated by A55, the man with "
        "a stick), the stative after the object, 'found him lying'. ḥr pꜣy·f ḥꜥṯi 'on his bed': ḥꜥṯi (V28 ḥ, the arm "
        "ꜥ, the tethering rope V13 ṯ, a reed, a curved stick approximated by M3 for wood, strokes) is Moldenke's ḥâṯâu "
        "'bench (?)'; the wood classifier and the setting point to a bed or couch. iw·f mwt 'he being dead': iw + "
        "subject + the stative of mwt 'die' (the vulture; an r that gives no sound the word allows, as in mwt 'mother' "
        "at lines 1 and 42; the man with a stick), Moldenke's mer 'dead'.")},
 {'w': 22, 'ln': 118,
  'l': "and-he · weeping · when · saw · brother · younger · lying · truly · dead",
  'i': "He wept when he saw his younger brother lying truly (?) dead,",
  'n': ("iw·f rmi 'he wept': iw + subject + infinitive without ḥr; rmi 'weep' (r, m, two reeds, the weeping eye D9), as "
        "rmit at line 68 but without the t; a dashed verse point follows. m-ḏr 'when' (owl, the bundle M36 ḏr, r, then "
        "t and two strokes, not sounded), Moldenke's em terti; written without t and strokes at line 68. ptr 'see' (p, "
        "t, r, reed, a thin stick, the eye) as at lines 26 and 84: the thin stick before the eye is not in Moldenke's "
        "spelling pterȧ, but it is printed (the readers checked it on a crop) and is the same group as there, "
        "unsounded. No subject is written after ptr, and no ·f; the sense gives 'he', Anubis, and the words are taken "
        "as m-ḏr + a sḏm·f with its suffix left out (?), or as m-ḏr + the infinitive, 'on seeing'. sn šri 'younger brother', here without pꜣy·f. sḏrt 'lying' "
        "(with t, as at line 76). m-rꜥ 'truly' (owl; r, the arm ꜥ, stroke), printed as two groups and joined, as at "
        "line 62; Moldenke's em râ 'in truth'. The reading is not sure, as there. mwt 'dead' as just above.")},
 {'w': 32, 'ln': 118,
  'l': "and-he · (was) · going · to · seek · heart · of · his · brother · younger · under · the · cedar · which · his · brother · younger · lying · under-it · in · evening",
  'i': "and he went to look for his younger brother's heart under the cedar beneath which his younger brother had lain in the evening.",
  'n': ("The papyrus writes ḥꜣty·i; read ḥꜣty. As at lines 71 and 111, 'heart' (the lion's forepart ḥꜣt, t, two "
        "strokes y, the heart-jar) is followed by the kneeling man, which would be the suffix 'my' and has no place "
        "before n pꜣy·f sn šri; Moldenke files this spelling as one with a classifier 'added by a mistake on the part "
        "of the scribe', and the sign is taken as unsounded. iw·f ḥr šmt r wḫꜣ 'he went to seek': r + infinitive, 'in "
        "order to'; wḫꜣ 'seek' (here the small bird G43 for w, the plant M12 ḫꜣ, ꜣ, ḫ, legs) as at line 72. ẖr pꜣ ꜥš "
        "'under the cedar': ẖr 'under' (the sign T28 ẖr, r, two strokes, roll) as at line 50. nty pꜣy·f sn šri sḏr "
        "ẖr·f 'which his younger brother lay under': nty + a clause with the stative sḏr; ·f in ẖr·f takes up pꜣ ꜥš. "
        "m rwhꜣ 'in the evening' (r, the bird G43 w, h, ꜣ, the sky N2, the sun, stroke) as at line 5. The heart was on "
        "the flower of the cedar (line 71), the flower cut down at line 111.")},
 {'w': 53, 'ln': 120,
  'l': "and-he · spending · three · years · in · seeking-it · not · found-he",
  'i': "He spent three years looking for it without finding it.",
  'n': ("iw·f ir 3 rnpt n wḫꜣ·f: iw + subject + infinitive; ir 'do, make' (eye, r), of time 'spend', as iri·k 7 rnpt "
        "n wḫꜣ·f at line 72, where Bata told Anubis he might spend seven years in the search. The numeral 3 (three "
        "strokes, said as the number word ḫmt), rnpt 'year' (the palm-rib M4 rnpt with t, strokes, stroke; the noun "
        "after a numeral) and n are written in red, as at line 72, and n 'in' stands for m, as there. wḫꜣ·f 'seeking "
        "it' (·f the heart). nn gm·f 'he did not find (it)': nn (the arms D35 with n) for Late Egyptian bn, before the "
        "sḏm·f gm·f (ibis, m, roll, ·f). bn + sḏm·f is mostly the negative of the future; after the past iw·f ir it is "
        "taken as 'and he would not find it', 'without finding it' (?).")},
 {'w': 61, 'ln': 120,
  'l': "now · when · had-received-he · the · (one) · of · four · years · and · heart-his · wishing · come · to · Egypt",
  'i': "And when he had entered on (?) the fourth year, his heart wished to come (back) to Egypt,",
  'n': ("ḫr ir 'now when' (Aa1, r; reed, r), the ḫr ir of line 71, here of time. šsp·n·f 'he had received': šsp "
        "'receive, take' (the fence-like sign approximated by O42 šsp, p, the man with a stick), of a year 'enter on, "
        "begin'; Moldenke reads shep 'to finish'. The verb and n·f are printed as two groups (no ·f is written on the "
        "verb) and joined here as the old sḏm·n·f; Moldenke too takes n as bringing in the subject. Taken as šsp + the dative n·f 'for him', its subject would have to be tꜣ nty 4 rnpt after it (a dative pronoun stands before a noun subject), 'the fourth year was received (?) for him', which gives a poorer sense. Not sure. tꜣ nty 4 rnpt 'the (one) of four years', the fourth "
        "year: tꜣ (t, printed as an open arc, and the vulture), the feminine article for rnpt; nty 'which (is) of'; the "
        "numeral 4 (four strokes, said fdw); rnpt. The red begins inside nty and runs through rnpt; a dashed verse "
        "point follows. iw ḥꜣty·f ꜣb iit r Kmt 'his heart wished to come to Egypt': iw (reed, the chick G43 w) + noun "
        "subject + ꜣb 'wish' (the chisel U23 ꜣb, b, an unsounded w, the man with hand to mouth) as at line 78, + the "
        "infinitive iit 'come' (M18 ii, two reeds, t, legs). Kmt 'Egypt' (the crocodile skin I6 km, m, t, the town "
        "sign) as at line 107.")},
 {'w': 75, 'ln': 121,
  'l': "and-he · (was) · saying · I-(shall) · go · for-me · in · morning · said-he · in · heart-his",
  'i': "And he said, 'I shall go away tomorrow,' so he said in his heart.",
  'n': ("iw·i šmt n·i 'I shall go away': iw + subject + infinitive with no r, the Third Future without its r, as iw·sn "
        "irt·f at line 95; n·i 'for myself', the reflexive dative after a verb of motion, as at line 70. m dwꜣw 'in the "
        "morning', tomorrow (owl; the star N14 dwꜣ, ꜣ, w, the sun, stroke), dwꜣw as at line 13; Moldenke takes m dwꜣw "
        "as one entry, 'in the morning, now'. i.n·f 'said he' (reed, the man with hand to mouth, n, ·f), the verb of "
        "saying set after the words quoted, as at line 13; Moldenke reads ȧ 'thus' and en 'bringing in the subject'. "
        "m ḥꜣty·f 'in his heart': he said it to himself.")},
 {'w': 86, 'ln': 121, 'p': True,
  'l': "now · as-for · after · land · bright · second · day · come-about",
  'i': "Now when the land grew light and a second day came about,",
  'n': ("In red: ḫr ir m-ḫt tꜣ ḥḏ snnw hrw ḫpr, the words of lines 8, 60 and 112, the dawn of the next day. tꜣ (the "
        "strip of land N16, a stroke, a sign approximated by N23) is printed before ḥḏ 'bright' (the mace T3 ḥḏ, the "
        "cobra ḏ, the sun; no sun with rays this time). snnw 'second' (the numeral two with n), hrw 'day' (h, r, the "
        "sun, stroke; no w written), ḫpr 'come about'. The red ends with ḫpr.")},
 {'w': 94, 'ln': 121,
  'l': "then-he · (was) · coming-about · going · under · the · cedar",
  'i': "he began to walk about under the cedar,",
  'n': ("wn·in·f ḥr ḫpr ḥr šmt 'then he came to be going': ḫpr 'come about, become' with a second ḥr + infinitive "
        "after it, 'begin to …', as ḫpr with an infinitive at line 95; Moldenke 'to become, begin'. šmt 'go' (pool, "
        "owl, t, legs), here walking about under the tree in the search. ẖr pꜣ ꜥš 'under the cedar' as at line 119.")},
 {'w': 102, 'ln': 122,
  'l': "and-he · spending-the-day · at · seeking-it · and-he · (was) · returning(?) · in · evening",
  'i': "and he spent the day looking for it, and came back (?) in the evening.",
  'n': ("iw·f wrš ḥr wḫꜣ·f 'he spent the day seeking it': iw + subject + wrš 'spend the day (doing)' (a swallow-like "
        "bird approximated by G36 wr, r, an unsounded w, the pool š, the sun, stroke) as at lines 76 and 85, with ḥr + "
        "infinitive for what is done. bḥꜥw (a horned sign approximated by F18, Moldenke's bḥ; the arm ꜥ, w, roll, the man with a stick) is the verb of lines 33 and 37, whose first sign is unidentified: Moldenke reads beḥâu 'to return', and the context shows a verb of coming back, but the reading is not known (?); so also at line 123. m rwhꜣ 'in the evening' as at line 5.")},
 {'w': 111, 'ln': 122,
  'l': "and-he · passing-time(?) · to · seek-it · again",
  'i': "And he spent the time (?) looking for it again.",
  'n': ("iw·f nw r wḫꜣ·f ꜥn: iw + subject + infinitive without ḥr. nw (n; the curled tool approximated by U19 nw; the "
        "pot nw; w; the sun) has the letters of nw 'see' at line 50, but the sun where that has the eye: Moldenke reads "
        "nennu 'to pass the time', a word of time, and it is taken so, 'he passed the time (?)'. Not sure. r wḫꜣ·f 'to "
        "seek it'; ꜥn 'again' (ꜥ, n, legs).")},
 {'w': 116, 'ln': 123,
  'l': "and-he · (was) · finding · a · kernel(?) · and-he · (was) · returning(?) · for-him · carrying-it",
  'i': "He found a kernel (?), and he came back (?) with it;",
  'n': ("iw·f ḥr gm wꜥ iꜣr: wꜥ 'a' (the harpoon T21, ꜥ, stroke), the indefinite article, here without n. iꜣr (reed, the "
        "vulture ꜣ, the eye ir with r, a small circle N33 with a slanting stroke, strokes) is Moldenke's ȧȧr(u) 'fruit, "
        "kernel'; the grain-like classifier fits a seed or berry. Reading and exact sense not sure. bḥꜥw n·f 'he came back (?)': the unread verb of line 122, with n·f, the reflexive dative after a verb of motion. ḫr·st 'carrying it' (the "
        "sign T28 ḫr, r, two strokes, roll, ·st): ḫr 'with, having' as at line 110; ·st 'it', the Late Egyptian suffix "
        "used for things as well.")},
 {'w': 126, 'ln': 123,
  'l': "see · heart · of · his · brother · younger · (is) · this",
  'i': "and see, this was the heart of his younger brother.",
  'n': ("The papyrus writes ḥꜣty·i; read ḥꜣty, as at line 119: the kneeling man after the heart-jar is unsounded. ist "
        "'see, now' (reed, s, t) opens the statement, as at line 69 (there with an unsounded w); Moldenke files it under "
        "ȧs 'behold', spelled without t, but the t is printed here. ḥꜣty n pꜣy·f sn šri pꜣy 'the heart of his younger "
        "brother (is) this': a sentence without a verb, noun + pꜣy 'this' (pꜣ with two strokes y), the Late Egyptian "
        "way of saying 'it is X'. The kernel is Bata's heart.")},
 {'w': 133, 'ln': 123,
  'l': "and-he · (was) · bringing · a · of · bowl · of · water · cool · and-he · (was) · throwing-it · into-it",
  'i': "He fetched a bowl of cool water and threw it in,",
  'n': ("in 'bring, fetch' (the ring-stand W25 in, n). wꜥ n gꜣy n mw qbḥ 'a bowl of cool water', the words Bata used at "
        "line 72. gꜣy 'bowl, vessel' (the g-sign, ꜣ, two reeds, a small jar approximated by W22): the g is coded W11 "
        "here, the sign of grg and gnn, where line 72 coded the same word's g T28. mw 'water' (the three ripples). qbḥ "
        "'cool' (q; b; the water jar approximated by W15; water lines; the upright roll): no ḥ is written this time, "
        "and the jar, itself a sign for qbḥ, is taken as a classifier; Moldenke lists this spelling apart. ḫꜣꜥ·f "
        "'throw it' (the plant M12 ḫꜣ, ꜣ, ꜥ, legs, ·f the heart), the verb of lines 67 and 74, with r·f 'into it' (r, "
        "·f the bowl); the first f is printed over the r.")},
 {'w': 146, 'ln': 124,
  'l': "and-he · sitting · in · his · (way) · which · day · every",
  'i': "and sat down, as he did every day.",
  'n': ("iw·f ḥms 'he sat': iw + subject + the stative of ḥms (the well N41 ḥm, the bolt s, a man on a chair "
        "approximated by A50), as at line 75. m pꜣy·f nty rꜥ nb 'in his (…) of every day': the phrase of line 47, m "
        "pꜣy·f sḫr nty rꜥ nb 'in his way of every day', here with no noun after pꜣy·f, 'as he did every day'. rꜥ nb "
        "'every day' (the sun with a stroke; nb), Moldenke's ra neb 'daily'.")},
 {'w': 153, 'ln': 124, 'p': True,
  'l': "now · as-for · after · night · come-about",
  'i': "Now when night had come,",
  'n': ("In red: ḫr ir m-ḫt grḥ ḫpr 'now after night came about', the frame of the dawn at line 121. m-ḫt (owl; the "
        "stick M3 ḫt, ḫ, legs; no t written). grḥ 'night' (the g-sign W11, r, V28 ḥ, the sky with a hanging star N2, "
        "the sun, stroke), Moldenke's gereḥ. ḫpr 'come about'. The red ends with ḫpr.")},
 {'w': 158, 'ln': 125,
  'l': "and · heart-his · swallowing · the · water",
  'i': "his heart drank up the water,",
  'n': ("iw ḥꜣty·f ꜥm nꜣ mw: iw + noun subject + infinitive without ḥr; ·f is now Bata, whose heart lies in the bowl. "
        "ḥꜣty·f is printed with a stroke after the suffix, unsounded. ꜥm 'swallow' (the arm and the sickle U1 printed "
        "as one, mꜣ with ꜣ, m, an unsounded w, an ox-head on a pole approximated by F1, the flesh-sign approximated by "
        "F51), spelled with the classifiers of line 67, where the catfish swallowed the phallus; Moldenke's âmamu "
        "'devour, absorb'. nꜣ mw 'the water': mw takes the plural article.")},
 {'w': 163, 'ln': 125,
  'l': "and · Bata · (was) · trembling(?) · in · limbs-his · all",
  'i': "and Bata trembled (?) in all his limbs,",
  'n': ("iw (reed, the chick G43 w) Bꜣtꜣ ḥr nš: iw + noun subject + ḥr + infinitive; papyrus page 14 begins with Bꜣtꜣ "
        "(spelled as at line 1). nš (n; the pool š; a bird with raised wings approximated by G41; strokes) is "
        "Moldenke's neshu 'to be benumbed'; in a body coming back to life 'tremble, stir (?)' is taken here. Not sure. "
        "m ḥꜥw·f nbt 'in all his limbs': ḥꜥw 'limbs, body' (V28 ḥ, ꜥ, an unsounded t, stroke, the flesh-sign "
        "approximated by F51, ·f) as at line 83; nb with its Late Egyptian t.")},
 {'w': 170, 'ln': 125,
  'l': "and-he · (was) · coming-about · looking · at · his · brother · elder · and · heart-his · in · the · faintness",
  'i': "and he began to look at his elder brother, while his heart was faint.",
  'n': ("iw·f ḥr ḫpr ḥr nw r 'he came to look at': ḫpr + ḥr + infinitive, as at line 121; the w of iw·f is in "
        "Moldenke's brackets (restored). nw 'see, look' (n; the tool U19 nw; the pot nw; w; the eye, printed over the r) "
        "as at line 50, with r 'at'. iw ḥꜣty·f m pꜣ gnn 'his heart being in the faintness': iw + noun subject + "
        "adverbial phrase. ḥꜣty·f is written with ·f before the heart-jar and a stroke after it. gnn 'faint, weak' (the "
        "g-sign W11; ꜣ, not sounded, Late Egyptian group-writing; n, n; a seated man with hanging arms approximated by "
        "A7; crossed strokes; the small bird) as at line 67, here a noun with the article; Moldenke's ganen 'to faint'.")},
]
