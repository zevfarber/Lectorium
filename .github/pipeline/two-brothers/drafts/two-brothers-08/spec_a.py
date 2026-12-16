"""Drafter's decisions, Moldenke lines 133-143 (established words w0-w191). Words not listed here use gen.COMMON
(+ COMMON_EXTRA below). Readings of recurring groups follow the published parts 01-07."""

TITLE_EN = "The Tale of the Two Brothers — The bull and the persea trees"
PART = "The bull and the persea trees (papyrus pages 15–16)"
ABOUT = ("Bata turns into the great bull he promised, and Anubis rides him to Pharaoh, who rejoices, rewards Anubis "
         "and loves the bull above everyone. In the palace the bull speaks to the Noble Lady, his former wife, and tells "
         "her he is Bata and still alive; she makes Pharaoh swear to grant her wish and asks to eat the bull's liver. The "
         "bull is sacrificed, and two drops of its blood fall by Pharaoh's door-posts (?) and grow into two great persea "
         "trees. Papyrus pages 15–16 and the first row of 17 (Moldenke's lines 133–154), after Bata has told Anubis his plan.")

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
    # added for part 08
    ('T3', 'I10'): ('ḥḏ', 'hedj', 'p:ḥḏ c:ḏ', 'ḥḏ:0..1'),
    ('T3', 'I10', 'N5'): ('ḥḏ', 'hedj', 'p:ḥḏ c:ḏ d', 'ḥḏ:0..2'),
    ('Z15A', 'N35'): {'reading': 'snnw', 'say': 'senenu', 'roles': 'n:sn p:n', 'morph': 'snnw:0..1', 'num': 2},
    ('X1', 'Z7', 'X1', 'Z7', 'A40'): ('tw·tw', 'tutu', 'p:t p:w s:·t s:w d', 'tw:0..1 ·tw:2..4'),
    ('M17', 'G17', 'A40'): ('im', 'im', 'p:i p:m d', 'm:0..2'),
    ('M17', 'G17'): ('im', 'im', 'p:i p:m', 'm:0..1'),
    ('O29', 'X1', 'Y1'): ('ꜥꜣt', 'aat', 'p:ꜥꜣ p:t d', 'ꜥꜣ:0..2'),
    ('D36', 'D58', 'X1', 'Z5', 'W3', 'N5'): ('ꜥbt', 'abet', 'p:ꜥ p:b p:t d d d', 'ꜥbt:0..5'),
    ('X1', 'G1', 'Z4'): ('tꜣy', 'tay', 'p:t p:ꜣ p:y', 'pꜣy:0..2'),
    ('N35', 'O4', 'G1', 'G17', 'Z7', 'A2', 'A1', 'B1', 'Z2'): ('nhm', 'nehem', 'p:n p:h d p:m d d d d d', 'nhm:0..8'),
    ('I9', 'G1', 'A9'): ('fꜣi', 'fai', 'p:f p:ꜣ d', 'fꜣi:0..2'),
    ('X1', 'Z7', 'I9'): ('tw·f', 'tuf', 'p:t p:w s:·f', 'tw:0..1 ·f:2'),
    ('T3', 'S12'): ('ḥḏ', 'hedj', 'p:ḥḏ d', 'ḥḏ:0..1'),
    ('S12',): ('nbw', 'nebu', 'l:nbw', 'nbw:0'),
    ('D46', 'W19', 'M17', 'X1', 'N23', 'Z1', 'O49'): ('dmi', 'demi', 'p:d p:mi c:i d d d d', 'dmi:0..6'),
    ('D60', 'N35A', 'X1', 'O1'): ('wꜥbt', 'wabet', 'p:wꜥb d p:t d', 'wꜥbt:0..3'),
    ('A51', 'Z1', 'S29', 'Z4', 'B1'): ('šps', 'shepes', 'l:šps d c:s d d', 'šps:0..4'),
    ('I10', 'D46', 'X1', 'Z5', 'A2'): ('ḏdt', 'djedet', 'p:ḏ p:d p:t d d', 'ḏd:0..4'),
    ('G17', 'D37', 'O34', 'S29', 'X1'): ('m-di·st', 'em-diset', 'p:m p:di s:·z c:s s:t', 'm-di:0..1 ·st:2..4'),
    ('S34', 'N35', 'Aa1', 'V31', 'Z7', 'A1'): ('ꜥnḫ·kwi', 'ankhekui', 'p:ꜥnḫ c:n c:ḫ s:·k s:w s:i', 'ꜥnḫ:0..2 ·kwi:3..5'),
    ('N35', 'D54'): ('nw', 'nu', 'p:n d', 'nw:0..1'),
    ('N35', 'Z4', 'G20', 'A2'): ('nim', 'nim', 'p:n p:i p:m d', 'nim:0..3'),
    ('X1', 'D21', 'M17', 'M4', 'N5'): ('tr', 'ter', 'p:t p:r d d d', 'tr:0..4'),
    ('M17', 'W24', 'V31', 'A1'): ('ink', 'inek', 'p:i p:n p:k d', 'ink:0..3'),
    ('X1', 'Z7', 'B1'): ('tw·t', 'tut', 'p:t p:w s:·t', 'tw:0..1 ·t:2'),
    ('D36', 'U1', 'G1', 'G17', 'Z7', 'D4'): ('ꜥm', 'am', 'p:ꜥ p:mꜣ c:ꜣ c:m d d', 'ꜥm:0..5'),
    ('D36', 'U1', 'G1', 'G17', 'G43', 'D4'): ('ꜥm', 'am', 'p:ꜥ p:mꜣ c:ꜣ c:m d d', 'ꜥm:0..5'),
    ('G17', 'M36', 'D21', 'X1', 'Z4'): ('m-ḏr', 'em-djer', 'p:m p:ḏr c:r d d', 'm-ḏr:0..4'),
    ('X1', 'U15', 'G17', 'Y1A'): ('tm', 'tem', 'c:t p:tm c:m d', 'tm:0..3'),
    ('E1',): ('kꜣ', 'ka', 'l:kꜣ', 'kꜣ:0'),
    ('S29', 'N35', 'D46', 'Z7', 'G54', 'A2'): ('snd', 'sened', 'p:s p:n p:d d d d', 'snḏ:0..5'),
    ('M17', 'A2', 'I10', 'D46', 'S29', 'X1'): ('i.ḏd·st', 'idjedset', 'p:i d p:ḏ p:d s:·s s:t', 'ḏd:0..3 ·st:4..5'),
    ('O4', 'G1', 'M17', 'M17', 'D53', 'Y1'): ('hꜣy', 'hay', 'p:h p:ꜣ p:y p:y d d', 'hꜣy:0..5'),
    ('N35', 'B1'): ('n·i', 'ni', 'p:n s:·i', 'n:0 ·i:1'),
    ('F21', 'G17', 'Y1A'): ('sḏm', 'sedjem', 'p:sḏm c:m d', 'sḏm:0..2'),
    ('N35', 'V31', 'X1', 'Y1', 'Z9', 'Z2'): ('nkt', 'neket', 'p:n p:k p:t d d d', 'nkt:0..5'),
    ('M17', 'A2', 'N35', 'O34', 'S29', 'X1'): ('i.n·st', 'inset', 'p:i d p:n s:·z c:s s:t', 'in:0..2 ·st:3..5'),
    ('S42', 'G17', 'G37'): ('sḫm', 'sekhem', 'p:sḫm c:m d', 'sḫm:0..2'),
    ('M12', 'G1', 'D36', 'D54'): ('ḫꜣꜥ', 'khaa', 'p:ḫꜣ c:ꜣ p:ꜥ d', 'ḫꜣꜥ:0..3'),
    ('E23', 'Z1', 'M17', 'G1', 'X1', 'V1'): ('rwiꜣt', 'ruiat', 'l:rw d p:i p:ꜣ p:t d', 'rwiꜣt:0..5'),
    ('V31', 'X1', 'V13', 'M17'): ('kti', 'keti', 'p:k p:t c:ṯ p:i', 'ky:0..3'),
    ('Z15A',): {'reading': 'snwy', 'say': 'senui', 'roles': 'n:snwy', 'morph': 'sn:0', 'num': 2},
    ('U1', 'D36', 'T30', 'D40'): ('mꜣꜥ', 'maa', 'p:mꜣ p:ꜥ d d', 'mꜣꜥ:0..3'),
}

N_TO = ('n', 'en', 'p:n', 'n:0')          # the preposition 'to, for, by, because of' (not the genitive)

# Per-word decisions: est index -> (reading, say, roles, morph) or a dict (with num / q).
WORDS = {
    # l. 134
    14: ('ḫprw', 'kheperu', 'p:ḫpr c:r p:w d d d d', 'ḫprw:0..6'),
    15: ('i.ḏd·f', 'idjedef', 'p:i d p:ḏ p:d s:·f', 'ḏd:0..3 ·f:4'),
    16: N_TO,
    # l. 135
    28: ('psd·f', 'pesedef', 'p:p p:z p:d d d d s:·f', 'psd:0..5 ·f:6'),
    # l. 136
    52: ('ptr·f', 'peteref', 'p:p p:t p:r d d d s:·f', 'ptr:0..5 ·f:6'),
    56: ('ršwt', 'reshut', 'p:r p:š p:w p:t d d d', 'ršwt:0..6'),
    # l. 137
    69: ('biꜣt', 'biat', 'p:b p:w p:i p:ꜣ p:y p:y p:t d d d', 'biꜣt:0..9'),
    72: ('ḫpr·ṯi', 'kheperetji', 'p:ḫpr c:r d s:·ṯ s:i', 'ḫpr:0..2 ·ti:3..4'),
    # l. 138
    87: ('n', 'en', 'p:n', 'n:0'),
    92: ('ḥms·f', 'hemesef', 'p:ḥm p:z d s:·f', 'ḥms:0..2 ·f:3'),
    99: ('n·f', 'nef', 'p:n s:·f', 'n:0 ·f:1'),
    100: ('rmṯ', 'remetj', 'p:r p:ṯ d d', 'rmṯ:0..3'),
    # l. 139
    110: ('mrwt·f', 'merutef', 'p:mr c:r p:w p:t d s:·f', 'mri:0..4 ·f:5'),
    114: ('r', 'er', 'p:r', 'r:0'),
    121: ('r-ḏr·f', 'er-djeref', 'p:r p:ḏr c:r s:·f', 'r:0 ḏr:1..2 ·f:3'),
    # l. 140
    # l. 142
    # l. 143
    175: ('dit·t', 'ditet', 'p:di p:t s:·t', 'rdi:0..1 ·t:2'),
    176: ('iry·tw', 'iritu', 'p:ir p:y p:y s:·t s:w', 'ir:0..2 ·tw:3..4'),
    177: ('sksk', 'seksek', 'p:s p:ḥ p:k p:s p:ḥ p:k d d', 'sksk:0..7'),
    180: N_TO,
    185: ('sḫr', 'sekher', 'p:s p:ḫr c:r d d', 'sḫr:0..4'),
    186: ('st', 'set', 'p:st c:t d', 'st:0..2'),
    187: ('r·i', 'ri', 'p:r s:·i d', 'r:0 ·i:1..2'),
}

RESTORED = {}

def _join(reading, say, roles, morph):
    return {'reading': reading, 'say': say, 'roles': roles, 'morph': morph, 'q': ''}

IM_F = _join('im·f', 'imef', 'p:m p:i p:m s:·f', 'm:0..2 ·f:3')          # the scribe's stray m + im·f
R_DD = _join('r-ḏd', 'er-djed', 'p:r p:ḏ p:d', 'r-ḏd:0..2')
M_DD = _join('m-ḏd', 'em-djed', 'p:m p:ḏ p:d', 'm-ḏd:0..2')
M_RA = _join('m-rꜥ', 'em-ra', 'p:m p:r p:ꜥ d', 'm-rꜥ:0..3')
MNTK = _join('mntk', 'mentek', 'p:m p:n p:t p:k', 'mntk:0..3')

GROUPS = {
    48: [([(48, 0, 1), (49, 0, 3)], IM_F)],
    67: [([(67, 0, 1), (68, 0, 2)], R_DD)],
    149: [([(149, 0, 1), (150, 0, 2)], M_DD)],
    154: [([(154, 0, 1), (155, 0, 3)], M_RA)],
    160: [([(160, 0, 1), (161, 0, 3)], MNTK)],
}

UNITS = [
 {'w': 0, 'ln': 133, 'p': True,
  'l': "now · as-for · after · land · bright · second · day · come-about",
  'i': "Now when the land grew light and a second day came about,",
  'n': ("In red: ḫr ir m-ḫt tꜣ ḥḏ snnw hrw ḫpr, the dawn of the next day, in the words of lines 8, 60 and 121. ḫr "
        "(the hatched sign Aa1, r) stands at the end of Moldenke's line 133; papyrus page 15 begins with ir. ḥḏ "
        "'bright' is printed here with the mace T3 ḥḏ and the cobra ḏ only, without the sun; Moldenke files this "
        "spelling under ḥez 'shine' and takes the words as 'when the earth was illumined a second time'. snnw "
        "'second' (the numeral two with n) is kept as one word, as in the earlier parts; Moldenke reads the n as the "
        "genitive, sn n hrw 'the second of day'. The red ends with ḫpr.")},
 {'w': 8, 'ln': 134,
  'l': "then · Bata · (was) · becoming · in · the · form · which-told-he · to · his · brother · elder",
  'i': "Bata turned into the form he had told his elder brother of.",
  'n': ("wn·in Bꜣtꜣ ḥr ḫpr m: wn·in + noun subject + ḥr + infinitive, 'then Bata became'; ḫpr m 'become, turn into' "
        "as at line 129, where Bata said he would become a great bull. pꜣ ḫprw 'the form': ḫprw 'form, shape' (the "
        "scarab ḫpr, r, w, then an unsounded reed, the standing mummy A53 and the roll as classifiers, strokes), the noun "
        "from ḫpr, Moldenke's kheperuȧu 'transformations, form'. i.ḏd·f 'which he had told': the relative form of ḏd "
        "with the prothetic reed and the man with hand to mouth (as pꜣ i.ḏd at line 102), ·f its subject; the small "
        "viper is printed over the n that follows. n pꜣy·f sn ꜥꜣ 'to his elder brother'.")},
 {'w': 20, 'ln': 134,
  'l': "then · Anubis · his · brother · elder · (was) · sitting · on · back-his",
  'i': "Then Anubis, his elder brother, sat on his back.",
  'n': ("wn·in Inpw pꜣy·f sn ꜥꜣ ḥr ḥms 'then Anubis his elder brother sat': ḥms 'sit' (N41 ḥm, the bolt s, the man "
        "on a chair). ḥr psd·f 'on his back': psd 'back' (p, the bolt s, the hand d; then the hatched stick approximated "
        "by F37, the knife and a sign approximated by D40, all unsounded) as at line 130, where Moldenke says the last "
        "two classifiers were added by a slip of the scribe; ·f is Bata. Anubis rides the bull as Bata told him to.")},
 {'w': 29, 'ln': 135,
  'l': "at · grows-bright · land · and-he · (was) · arriving · at · the · (place) · which · one · (is) · there",
  'i': "At dawn he reached the place where his majesty was,",
  'n': ("The papyrus writes im with the seated king after it; read im 'there', as at line 131, where Moldenke "
        "says the figure is carried over from tw·tw, the word before; it is unsounded. r ḥḏ tꜣ 'at (the time) the "
        "land grows bright', the idiom for dawn of line 58 (r; the mace T3 ḥḏ, the cobra ḏ, the sun; tꜣ), Moldenke's "
        "er ḥez ta 'when it was morning'. iw·f ḥr spr r 'he arrived at' (the rib F42 spr, r, legs); 'he' is Anubis "
        "on the bull. r pꜣ nty tw·tw im 'to the (place) where one is': Bata's words at line 131. tw·tw (t, w; t, w; "
        "the seated king) is the First Present with the impersonal ·tw, the king's figure showing that 'one' is the "
        "king; im (reed, owl). "
        "The English gives 'his majesty'.")},
 {'w': 40, 'ln': 135,
  'l': "and-one · (was) · causing · know · majesty-his · life · prosperity · health · about-him",
  'i': "and his majesty, life, prosperity, health, was told about him.",
  'n': ("The papyrus writes m im·f; read im·f. Moldenke says the owl before im·f was added by mistake: it is printed "
        "as a group of its own, joined here to im·f and left out of the reading. iw·tw ḥr dit ꜥm ḥm·f 'one caused his "
        "majesty to know': dit 'cause' (the giving hand, t) + ꜥm 'know, learn' (the arm ꜥ joined to the sickle U1 mꜣ, ꜣ, "
        "m; the quail chick w and the eye unsounded), the verb of line 70, Moldenke's âmamu, with ḥm·f as its subject. "
        "ꜥnḫ wḏꜣ snb 'life, prosperity, health', the wish after the king's name, as at line 93. im·f 'about him' (reed, "
        "owl, ·f): the bull.")},
 {'w': 50, 'ln': 136,
  'l': "and-he · (was) · seeing-him · and-he · (was) · coming-about · joy · for-him · to · excellence · twice",
  'i': "He looked at him and became joyful (?) over him, very greatly.",
  'n': ("iw·f ḥr ptr·f 'he looked at him': ptr 'see' (p, t, r; the reed, the thin stick and the eye unsounded, as at "
        "line 118) with ·f as its object; 'he' is the king, 'him' the bull. iw·f ḥr ḫpr ršwt n·f: the print has ḫpr "
        "(scarab, r, w), not ir 'make'; Moldenke reads ari reshutu 'made rejoicing'. ḫpr with a noun after it is "
        "taken as 'came into joy', 'became joyful' (?). ršwt 'joy' (r; a pool approximated by N37, š; w, t; a small "
        "sign approximated by D19, which Moldenke's sign list gives only as a classifier of this word; roll, "
        "strokes), Moldenke's reshutu 'to rejoice'. n·f 'over him', as nhm n at line 132. r iqr sp-sn 'very much, "
        "(twice)' as at line 96.")},
 {'w': 61, 'ln': 136,
  'l': "and-he · (was) · making · for-him · offerings · great · saying · wonder · great · this · happened",
  'i': "He made great offerings for him, saying, 'This that has happened is a great marvel!'",
  'n': ("iw·f ḥr irt n·f ꜥbt ꜥꜣt 'he made great offerings for him': irt (eye, r, t), the infinitive of iri. ꜥbt "
        "'offering, sacrifice' (the arm ꜥ, the leg b, t, a slanting stroke, the wide basin with a lozenge W3, "
        "the sun), Moldenke's âbtu 'sacrifices'; a dashed verse point follows. ꜥꜣt 'great' (the column O29 ꜥꜣ, t, "
        "roll) agrees with it. r-ḏd 'saying' (r; ḏ, d; two groups, joined as at line 53) brings in his words. biꜣt "
        "ꜥꜣt tꜣy ḫpr·ṯi 'a great marvel is this which has happened': a sentence without a verb, the predicate first. "
        "biꜣt 'wonder, marvel' (b, w, reed, ꜣ, two reeds, t, roll, stroke, strokes) is the word of line 132, where Bata "
        "foretold that he would be a great marvel, here in a fuller group-writing; Moldenke's buȧaitu. tꜣy 'this' (t, "
        "ꜣ, two strokes), the feminine demonstrative; ḫpr·ṯi 'which has happened' (scarab, r, w; the rope approximated "
        "by V13 ṯ and a reed), the stative with the 3rd feminine ending written ṯi, as wꜥ·ṯi at line 80.")},
 {'w': 73, 'ln': 137,
  'l': "and-one · rejoicing · for-him · in · the · land · all-of-it",
  'i': "And there was rejoicing over him in the whole land.",
  'n': ("iw·tw nhm n·f m pꜣ tꜣ ḏr·f: what Bata foretold at line 132 (mtw·tw nhm n·i m pꜣ tꜣ ḏr·f), now told as done. "
        "iw·tw + an infinitive without ḥr, 'one rejoiced', as at line 107; nhm 'rejoice' (n; h with ꜣ, the ꜣ not "
        "sounded; m; an unsounded w; the man with hand to mouth, the kneeling man, the seated woman, strokes); n·f "
        "'over him', the bull.")},
 {'w': 80, 'ln': 137,
  'l': "then-one · (was) · loading · him · with · silver · gold · (namely?) · his · brother · elder",
  'i': "Then he, his elder brother (?), was loaded with silver and gold,",
  'n': ("wn·in·tw (in red: hare, n, reed, n, then t, w) ḥr fꜣi tw·f m ḥḏ nbw 'then one loaded him with silver (and) "
        "gold', as Bata promised Anubis at line 131 (iw·tw ḥr fꜣi tw·k m ḥḏ nbw). fꜣi 'lift, load' (f, ꜣ, the man with a "
        "basket on his head); tw·f 'him' (t, w, ·f), the dependent pronoun as object; ḥḏ 'silver' (the mace with the "
        "bead-collar S12 as classifier) and nbw 'gold' (the collar alone), side by side, as there. n pꜣy·f sn ꜥꜣ: the n "
        "is taken as bringing in, after the pronoun, the one it stands for, 'him, (that is) his elder brother' (?); "
        "Moldenke lists it as the n that introduces an object. 'His' is Bata's.")},
 {'w': 91, 'ln': 138,
  'l': "and-he · sat-he · in · his · village",
  'i': "and he settled in his village.",
  'n': ("iw·f ḥms·f m pꜣy·f dmi: iw·f with a second ·f on the verb and no ḥr, as iw·f swri·f sw at line 127: iw + a "
        "sḏm·f (?). ḥms 'sit, dwell' (N41 ḥm, s, the man on a chair, ·f). 'He' is Anubis, who goes back to his "
        "village as Bata told him at line 133; dmi 'village' (the hand d, the jug W19 mi, reed, t, a sign approximated "
        "by N23, stroke, the town sign) as there.")},
 {'w': 96, 'ln': 138,
  'l': "and-one · (was) · giving · to-him · people · many · things · many",
  'i': "His majesty gave him many people and many things,",
  'n': ("iw·tw ḥr dit n·f: iw·tw with the seated king after tw, the king as 'one', as at line 108; Moldenke's autu "
        "'his majesty was'. rmṯ 'people' (r, the rope V13 ṯ, the seated woman, strokes): the seated man of the usual "
        "spelling (line 139) is not written, which Moldenke calls a mistake of the scribe; the classifiers are "
        "unsounded and the reading is not affected. ḫt 'things' (ḫ, t, roll, strokes). Each is followed by qnw 'many' "
        "(q, n, the pot nw, w, crossed strokes, roll) and a dashed verse point.")},
 {'w': 104, 'ln': 139,
  'l': "and · Pharaoh · life · prosperity · health · (was) · loving-him · to · excellence · twice · more-than · people · all · who · (are) · in · the · land · to-its-end",
  'i': "and Pharaoh, life, prosperity, health, loved him very much, more than anyone in the whole land.",
  'n': ("iw pr-ꜥꜣ ꜥnḫ wḏꜣ snb ḥr mrwt·f: iw (reed, the quail chick) + noun subject + ḥr + infinitive. mrwt 'love' "
        "(the tied hoe U6 mr, r, w, t, the man with hand to mouth), the infinitive of mri, with ·f as its object, as "
        "mrwt·st at line 107; 'him' is the bull. r iqr sp-sn 'very much'; then r 'than', the r of comparison, rmṯ nb "
        "'everyone' (r, ṯ, the kneeling man and the seated woman, strokes; the basket nb). nty m pꜣ tꜣ r-ḏr·f 'who is "
        "in the whole land': r-ḏr·f (r; the bundle M36 ḏr, r; ·f) 'to its end', entire, as r-ḏr·sn at line 14; "
        "Moldenke's er ter.")},
 {'w': 122, 'ln': 140, 'p': True,
  'l': "now · as-for · after · days · many · after · this",
  'i': "Now, many days after this,",
  'n': ("In red, the paragraph opening of lines 75, 76, 89 and 102: ḫr ir m-ḫt hrw qnw ḥr-sꜣ nn, with dashed verse "
        "points after hrw and qnw.")},
 {'w': 129, 'ln': 140,
  'l': "and-he · (was) · entering · into · the · pure-place(?) · and-he · standing · in · the · (place) · which · the · noble-lady · (is) · there",
  'i': "he went into the pure place (?) and stood where the Noble Lady was,",
  'n': ("iw·f ḥr ꜥq r 'he entered into' (the cormorant G35 ꜥq, q, legs); 'he' is the bull. tꜣ wꜥbt: the first sign "
        "is D60 wꜥb 'pure' (water poured from a vase over a leg), then three water lines, t and the house; read "
        "wꜥbt 'the pure place' (?), a part of the palace. Moldenke reads it âbt 'women's apartment, harem', taking the "
        "sign as ꜥb; the word and its sense are not sure. iw·f ꜥḥꜥ 'he stood' (the pillar P6 ꜥḥꜥ, ꜥ, legs): iw + "
        "subject + infinitive, no ḥr (or the stative, 'he standing'). m pꜣ nty tꜣ šps im 'in the (place) where the Noble Lady (was)', the pꜣ nty … im "
        "of line 135. tꜣ šps 'the Noble Lady' (a noble on a chair approximated by A51 šps, stroke, s, two strokes, the "
        "seated woman; the feminine t not written) is Bata's wife, made Great Noble Lady at line 108.")},
 {'w': 143, 'ln': 141,
  'l': "and-he · (was) · coming-about · at · speaking · with-her · saying",
  'i': "and he began to speak with her, saying,",
  'n': ("iw·f ḥr ḫpr ḥr ḏdt m-di·st: ḫpr 'come about' with ḥr + infinitive after it, 'he came to speaking', 'he "
        "began to speak'. ḏdt 'speak' (the tall ḏ-sign approximated by I10, d, t, a short stroke, the man with hand to "
        "mouth) as at line 128, Moldenke's zedtu; a dashed verse point follows. m-di·st 'with her' (owl, the giving "
        "hand, the bolt, s, t). m-ḏd 'saying' (owl; ḏ, d), printed as two groups and joined, as at line 18.")},
 {'w': 151, 'ln': 141,
  'l': "look · I · (am) · alive · truly",
  'i': "'Look, I am alive, truly!'",
  'n': ("ptr 'look!' (the group of line 118, with its thin stick), calling attention, as at line 129. tw·i ꜥnḫ·kwi "
        "'I am alive': the First Present with tw·i (t, w, the kneeling man) and the stative of ꜥnḫ 'live' (the ankh, n, "
        "ḫ) with the 1st singular ending ·kwi written in full (the basket k, w, the kneeling man). m-rꜥ 'truly' (owl; "
        "r, the arm ꜥ, stroke), printed as two groups and joined, as at line 118; the reading is not sure.")},
 {'w': 156, 'ln': 141,
  'l': "and-she · (was) · saying · to-him · you · (?) · who · pray",
  'i': "She said to him, 'Who are you, then?'",
  'n': ("iw·st ḥr ḏd n·f 'she said to him': iw + ·st 'she' (s, t) + ḥr + infinitive. mntk 'you' (owl; n, t, k), the "
        "independent pronoun, printed as two groups and joined, as at line 53. nim 'who?' (n, two strokes, the owl "
        "with an arm G20, the man with hand to mouth) as at line 40. tr (t, r; reed, thin stick and sun unsounded), the "
        "particle that presses a question, spelled like tr 'time' at line 12. Between mntk and nim stand a small n and the walking legs, "
        "the group that also follows mntk at line 53: read nw after Moldenke's nu 'well!', and left out of the English "
        "as there.")},
 {'w': 165, 'ln': 142,
  'l': "and-he · (was) · saying · to-her · I · Bata",
  'i': "He said to her, 'I am Bata.",
  'n': ("iw·f ḥr ḏd n·st 'he said to her' (n, the bolt, s, t). ink Bꜣtꜣ 'I am Bata': ink 'I' (reed, the pot W24 "
        "read n, the basket k, the kneeling man) as at line 42, the independent pronoun first in a sentence without a "
        "verb. His speech runs to line 144.")},
 {'w': 171, 'ln': 142,
  'l': "you · (are) · knowing · when · your-causing · one-do · destroying · the · cedar · by · Pharaoh · life · prosperity · health",
  'i': "You know (?) that when you had the cedar destroyed by Pharaoh, life, prosperity, health,",
  'n': ("The print has sḥksḥk, where Moldenke 1898 reads seksek 'to cut down'; read sksk 'destroy' (?), as at "
        "line 109: s, the wick V28 ḥ over the basket k, twice, here with s before each, crossed sticks and a sign "
        "approximated by D40; the signs keep their values. tw·t ḥr ꜥm 'you know': the First Present with tw·t 'you' (t, w, the seated woman for the feminine), as at "
        "line 29, and ꜥm 'know' (the arm ꜥ with the sickle mꜣ, ꜣ, m; w and the eye unsounded), as at line 136. Moldenke "
        "prints these signs but reads â namu: there is no n in them, and the reading is ꜥm. m-ḏr 'when' (owl, the bundle "
        "M36 ḏr, r; t and two strokes unsounded), as at line 118. dit·t 'your causing': the infinitive dit (hand, t) "
        "with the seated woman as ·t 'you', its subject, as in tw·t just before; Moldenke takes the t as the suffix and "
        "the woman as added by mistake. iry·tw sksk pꜣ ꜥš 'that one should do the destroying of the cedar': iry·tw "
        "(eye, two reeds, t, w), the sḏm·f of iri with the impersonal ·tw, after dit. n pr-ꜥꜣ 'by Pharaoh' (Moldenke 'by'); 'for Pharaoh' is also possible. The cedar held Bata's heart (line 111).")},
 {'w': 185, 'ln': 143,
  'l': "felling · it · against-me · not · causing · I-(be)-alive",
  'i': "it was to bring it down (?) against me, so that I should not live.",
  'n': ("The papyrus writes r·i with a seated god after the kneeling man; read r·i 'against me' (Moldenke: the last "
        "sign added by mistake). sḫr st r·i: sḫr 'fell, overthrow' (s; the sign T28 ḫr, r, two strokes, roll), the "
        "causative of ḫr 'fall', here spelled with the T28 of ḫr. st (the seat Q1 st, t, the house) is spelled like st "
        "'place' and is taken as the pronoun st 'it', the cedar (?). Moldenke reads s-ḫr as 'at' (his sekheri, with a "
        "'!') and st as 'place'; the reading here is doubtful. tm dit ꜥnḫ·kwi 'not letting me live': tm 'not to do' (t, "
        "the sledge U15 tm, m, roll) + dit (hand, t), which is written small above the line, the scribe's own "
        "correction (Moldenke); ꜥnḫ·kwi 'I (be) alive', the stative of line 141.")},
 {'w': 191, 'ln': 143,
  'l': "look · I · (am) · alive · truly · I · (am) · as · bull",
  'i': "Look, I am alive, truly; I am a bull.'",
  'n': ("ptr tw·i ꜥnḫ·kwi m-rꜥ as at line 141; m-rꜥ again two groups joined. Papyrus page 16 begins inside ptr: the "
        "eye stands at the head of Moldenke's page 42, after 'XVI. 1' and the number 144. iw·i m kꜣ 'I am a bull': iw "
        "+ subject + m of predication, 'I am (in the form of) a bull'; kꜣ 'bull' is the bull E1 alone as word-sign "
        "(at line 129 it was written with the arms D28 kꜣ and the bull as classifier).")},
]
