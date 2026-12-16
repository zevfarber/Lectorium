"""Drafter's decisions, Moldenke lines 154-170 (established words w0-w312). Words not listed here use gen.COMMON
(+ COMMON_EXTRA below: the house readings of parts 01-08, then the words new in part 09). Readings of recurring
groups follow the published parts 01-08."""

TITLE_EN = "The Tale of the Two Brothers — The persea trees, the prince and the end of the tale"
PART = "The persea trees, the prince and the end of the tale (papyrus pages 17–20 and verso)"
ABOUT = ("Pharaoh rejoices over the two persea trees, but one of them speaks to the Noble Lady and tells her it is Bata; "
         "she has the king swear to grant her wish and has the trees cut down. A splinter flies into her mouth, she "
         "conceives and bears a son, whom the king loves, makes king's son of Kush and then crown prince; when the old "
         "king dies the son becomes king, judges his wife before the great officials, makes his elder brother Anubis "
         "crown prince, and after thirty years Anubis succeeds him. This ends the tale. After it come the scribe's "
         "closing words (colophon), the titles of the papyrus's owner, the prince Seti-Merenptah, and three notes of "
         "loaves on the back of the papyrus (Moldenke's lines 154–188).")

# House readings from parts 01-08 (copied from drafts/two-brothers-08/spec_a.py).
COMMON_08 = {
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


# New in part 09 (sign sequence -> reading, say, roles, morph).
COMMON_09 = {
    ('M8', 'G1', 'V4', 'G1', 'D58', 'Z7', 'M1'): ('šwꜣb', 'shuab', 'p:šꜣ c:ꜣ p:wꜣ c:ꜣ p:b d d', 'šwꜣb:0..6'),
    ('M17', 'A2', 'D4', 'D21', 'X1'): ('i.irt', 'iiret', 'p:i d p:ir c:r p:t', 'ir:0..4'),
    ('M23', 'X1', 'N35', 'A40'): ('nswt', 'nesut', 'l:nsw p:t c:n d', 'nswt:0..3'),
    ('D21', 'Q3', 'D36', 'X1', 'H8', 'A51', 'Z1'): ('rpꜥt', 'repat', 'p:r p:p p:ꜥ p:t d d d', 'rpꜥt:0..6'),
    ('G35', 'N29', 'Z7', 'X4', 'Z2'): ('ꜥqw', 'aqu', 'p:ꜥq c:q p:w d d', 'ꜥqw:0..4'),
    ('Y3',): ('sš', 'sesh', 'l:sš', 'sš:0'),
    ('O1', 'T3', 'O1'): ('pr-ḥḏ', 'per-hedj', 'l:pr l:ḥḏ d', 'pr-ḥḏ:0..2'),
    ('M23', 'Y3'): ('sš-nswt', 'sesh-nesut', 'l:nsw l:sš', 'nswt:0 sš:1'),
    ('A12', 'A1'): ('mšꜥ', 'mesha', 'l:mšꜥ d', 'mšꜥ:0..1'),
    ('A21',): ('sr', 'ser', 'l:sr', 'sr:0'),
    ('G14',): ('mr', 'mer', 'l:mr', 'imy-r:0'),
    ('A51', 'Z1'): ('šps', 'shepes', 'l:šps d', 'šps:0..1'),
    ('R14', 'G17', 'V1', 'N35'): ('wnmy', 'wenemi', 'l:wnm c:m d c:n', 'wnmy:0..3'),
    ('G47', 'G1', 'M17', 'M17', 'D53'): ('ṯꜣy', 'tjay', 'p:ṯꜣ c:ꜣ p:y p:y d', 'ṯꜣi:0..4'),   # reviewer: 'carry' (ṯꜣi), not ṯꜣy 'male'
    ('S37', 'M17', 'M17', 'A40'): ('ḫwy', 'khui', 'l:ḫw p:y p:y d', 'ḫw:0..3'),
    ('D37', 'X1', 'Z7', 'I9'): ('dit·f', 'ditef', 'p:di p:t d s:·f', 'rdi:0..2 ·f:3'),
    ('F35', 'I9', 'D21', 'A40'): ('nfr', 'nefer', 'p:nfr c:f c:r d', 'nfr:0..3'),
    ('G39', 'Z1'): ('sꜣ', 'sa', 'l:sꜣ d', 'sꜣ:0..1'),
    ('G47', 'G1', 'M17', 'M17', 'D53', 'Y1'): ('ṯꜣy', 'tjay', 'p:ṯꜣ c:ꜣ p:y p:y d d', 'ṯꜣy:0..5'),
    ('M23', 'X1', 'N35', 'G39', 'Z1'): ('sꜣ-nswt', 'sa-nesut', 'l:nsw p:t c:n l:sꜣ d', 'nswt:0..2 sꜣ:3..4'),
    ('M36', 'D21'): ('ḏr', 'djer', 'p:ḏr c:r', 'ḏr:0..1'),
    ('M17', 'Z7', 'B1'): ('iw·t', 'iut', 'p:i p:w s:·t', 'iw:0..1 ·t:2'),
    ('O29', 'O1', 'O1'): ('pr-ꜥꜣ', 'per-aa', 'l:ꜥꜣ l:pr d', 'pr-ꜥꜣ:0..2'),
    ('W11', 'D21', 'V28', 'N2', 'N5', 'Z1'): ('grḥ', 'gereh', 'p:g p:r p:ḥ d d d', 'grḥ:0..5'),
    ('D21', 'Aa13', 'Z1'): ('r-gs', 'er-ges', 'p:r p:gs d', 'r-gs:0..2'),
    ('V13', 'M17', 'Z4', 'D21', 'Z1', 'M17', 'G1', 'O1'): ('ṯryꜣ', 'tjerya', 'p:ṯ p:i p:y p:r d p:i p:ꜣ d', 'ṯryꜣ:0..7'),
    ('D21', 'D46', 'T12', 'Y1A'): ('rd', 'red', 'p:r p:d d d', 'rd:0..3'),
    ('Z7', 'D46', 'N35', 'W24', 'Z7', 'V13', 'X4', 'Z2'): ('wdnw', 'wedenu', 'p:w p:d p:n c:nw c:w d d d', 'wdnw:0..7'),
    ('N35', 'S29', 'N35', 'Z2'): ('n·sn', 'nesen', 'p:n s:·s s:n d', 'n:0 ·sn:1..3'),
    ('O4', 'D21', 'N5', 'Z1'): ('hrw', 'heru', 'p:h p:r d d', 'hrw:0..3'),
    ('T28', 'D21', 'Z4', 'Y1'): ('ẖr', 'kher', 'p:ẖr c:r d d', 'ẖr:0..3'),
    ('G17', 'Aa18', 'Z1'): ('m-sꜣ', 'em-sa', 'p:m l:sꜣ d', 'm-sꜣ:0..2'),
    ('V28', 'X1', 'D21', 'M17', 'M4', 'F27'): ('ḥtr', 'heter', 'p:ḥ p:t p:r d d d', 'ḥtr:0..5'),
    ('V24', 'V28', 'Z7', 'W22', 'Z2'): ('wdḥw', 'wedehu', 'p:wd p:ḥ p:w d d', 'wdḥw:0..4'),
    ('M17', 'G43', 'S29', 'X1'): ('iw·st', 'iuset', 'p:i p:w s:·s s:t', 'iw:0..1 ·st:2..3'),
    ('G17', 'X1', 'Z7', 'X1', 'Z7'): ('mtw·tw', 'metutu', 'p:m p:t p:w s:·t s:w', 'mtw:0..2 ·tw:3..4'),
    ('N37', 'D36', 'D46', 'F37', 'T30', 'D40', 'X1', 'Z7'): ('šꜥd·tw', 'shadetu', 'p:š p:ꜥ p:d d d d s:·t s:w', 'šꜥd:0..5 ·tw:6..7'),
    ('Q3', 'Z7', 'M17', 'M17', 'H5'): ('pwy', 'pui', 'p:p p:w p:y p:y d', 'pwi:0..4'),
    ('D37', 'A1'): ('di·i', 'dii', 'p:di s:·i', 'rdi:0 ·i:1'),
    ('W25', 'N35', 'X1', 'Z7'): ('in·tw', 'intu', 'p:in c:n s:·t s:w', 'ini:0..1 ·tw:2..3'),
    ('O29', 'D36', 'G1', 'M17', 'M17', 'Z7', 'Y1', 'Z2'): ('ꜥꜣyw', 'aayu', 'p:ꜥꜣ c:ꜥ c:ꜣ p:y p:y p:w d d', 'ꜥꜣ:0..7'),
    ('S29', 'Aa1', 'D21', 'Z7', 'Y1', 'Z2'): ('sḫrw', 'sekheru', 'p:s p:ḫ p:r d d d', 'sḫr:0..5'),
    ('M4', 'X1', 'Z1'): ('rnpt', 'renpet', 'l:rnpt c:t d', 'rnpt:0..2'),
    ('Y3', 'Z7', 'V12', 'Z2'): ('sḫꜣw', 'sekhau', 'l:sḫꜣ p:w d d', 'sḫꜣw:0..3'),
    ('O50', 'Z4'): ('sp-sn', 'sep-sen', 'l:sp n:sn', 'sp:0 sn:1'),
}

COMMON_EXTRA = dict(COMMON_08)
COMMON_EXTRA.update(COMMON_09)

N_TO = ('n', 'en', 'p:n', 'n:0')          # the preposition 'to, for, by' (not the genitive)


def _join(reading, say, roles, morph):
    return {'reading': reading, 'say': say, 'roles': roles, 'morph': morph, 'q': ''}


R_DD = _join('r-ḏd', 'er-djed', 'p:r p:ḏ p:d', 'r-ḏd:0..2')
M_DD = _join('m-ḏd', 'em-djed', 'p:m p:ḏ p:d', 'm-ḏd:0..2')

# Per-word decisions: est index -> (reading, say, roles, morph) or a dict (with num / q).
WORDS = {
    # l. 154
    4: ('tpyt', 'tepit', 'l:tp c:p p:t p:y', 'tpy:0..3'),
    10: N_TO,
    17: ('ꜥꜣyw', 'aayu', 'p:ꜥꜣ c:ꜥ c:ꜣ p:y p:y p:w d d', 'ꜥꜣ:0..7'),   # the scribe's T21 (wꜥ) for O29 (ꜥꜣ)
    # l. 155
    20: ('biꜣyw', 'biayu', 'p:b p:i p:ꜣ p:y p:y p:w d d', 'biꜣt:0..7'),
    22: N_TO,
    40: ('nhm', 'nehem', 'p:n p:h d p:m d d d d', 'nhm:0..7'),
    # l. 157
    62: ('ḫꜥ', 'kha', 'p:ḫꜥ c:ꜥ d d', 'ḫꜥ:0..3'),
    65: ('sšd', 'seshed', 'p:s p:šd c:d d d', 'sšd:0..4'),
    66: ('ḫsbdt', 'khesbedet', 'p:ḫ p:z p:b p:d p:t d', 'ḫsbḏ:0..5'),
    68: ('wḏw', 'wedju', 'p:wḏ p:w d', 'wḏw:0..2'),
    72: ('ḫḫ', 'khekh', 'p:ḫ d p:ḫ d d d d', 'ḫḫ:0..6'),
    75: ('wrrt', 'wereret', 'p:wr c:r d p:r d p:t d d', 'wrrt:0..7'),
    77: ('ḏꜥm', 'djam', 'p:ḏꜥm c:m d d', 'ḏꜥm:0..3'),
    # l. 158
    83: ('pr', 'per', 'l:pr d d', 'pr:0..2'),
    # l. 159
    119: ('hꜣ', 'ha', 'p:h p:ꜣ d', 'hꜣ:0..2'),
    121: ('grg', 'gereg', 'c:g c:r l:grg d d d d', 'grg:0..6'),
    126: ('ḫbꜣ·tw', 'khebatu', 'p:ḫ p:b d p:ꜣ d d s:·t s:w', 'ḫbꜣ:0..5 ·tw:6..7'),
    127: ('r·t', 'ret', 'p:r s:·t', 'r:0 ·t:1'),
    134: ('šꜥd', 'shad', 'p:š p:ꜥ p:d d d d d', 'šꜥd:0..6'),
    135: N_TO,
    # l. 161
    140: ('sḫr', 'sekher', 'p:s p:ḫr c:r d d', 'sḫr:0..4'),
    141: ('st', 'set', 'p:st c:t d', 'st:0..2'),
    142: ('r·i', 'eri', 'p:r s:·i', 'r:0 ·i:1'),
    151: ('ḫdb·tw·i', 'khedebtui', 'p:ḫ p:d p:b d d d s:·t s:w s:·i', 'ḫdb:0..5 ·tw:6..7 ·i:8'),
    155: ('hrw', 'heru', 'p:h p:r p:w d d', 'hrw:0..4'),   # the scribe's hatched disk for the sun
    # l. 162
    177: N_TO,
    183: ('ꜥrq', 'areq', 'p:ꜥ p:r p:q d d', 'ꜥrq:0..4'),
    185: N_TO,
    # l. 163
    199: ('sḏm·f', 'sedjemef', 'p:sḏm c:m d s:·f', 'sḏm:0..2 ·f:3'),
    202: ('kꜣ·k', 'kak', 'p:k p:ꜣ d s:·k', 'kꜣ:0..2 ·k:3'),
    # l. 164
    216: ('i.ir·w', 'iiru', 'p:i d p:ir c:r s:·w', 'ir:0..3 ·w:4'),
    218: ('ipdw', 'ipedu', 'p:i p:p p:d p:w d d', 'ipdw:0..5'),
    219: ('nfrw', 'neferu', 'p:nfr c:f c:r p:w d d', 'nfr:0..5'),
    # l. 165
    223: ('i.ḏd·st', 'idjedset', 'p:i d p:ḏ p:d s:·s s:t d', 'ḏd:0..3 ·st:4..6'),
    228: ('hrw', 'heru', 'l:hrw d', 'hrw:0..1'),
    230: ('nn', 'nen', 'p:n p:n', 'nn:0..1'),
    # l. 166
    239: ('ꜣbw', 'abu', 'p:ꜣb p:w d d d d d', 'ꜣbw:0..6'),
    240: ('rḫy', 'rekhi', 'p:r p:ḫ p:y p:y d d', 'rḫ:0..5'),
    # l. 167
    255: ('ḥmt-nswt', 'hemet-nesut', 'd l:nsw p:t c:n d p:ḥm p:t d d', 'nswt:0..4 ḥmt:5..8'),
    261: ('ꜣḏꜣ', 'adja', 'p:ꜣ p:ḏꜣ c:ꜣ d', 'ꜣḏꜣ:0..3'),
    266: ('ꜥq', 'aq', 'p:ꜥq c:q', 'ꜥq:0..1'),
    268: ('rꜣ', 'ra', 'l:rꜣ d', 'rꜣ:0..1'),
    271: ('šps', 'shepes', 'l:šps d c:s d d d', 'šps:0..5'),
    # l. 168
    277: ('šsp', 'shesep', 'p:šsp c:p d', 'šsp:0..2'),
    278: ('iwr', 'iuer', 'p:iw c:w p:wr c:r d d d', 'iwr:0..6'),
    280: ('iw·tw', 'iutu', 'p:i p:w s:·t s:w d', 'iw:0..1 ·tw:2..4'),
    # l. 169
    287: ('ib·st', 'ibset', 'l:ib d s:·s s:t', 'ib:0..1 ·st:2..3'),
    292: ('qnw', 'qenu', 'p:q p:n c:nw c:w d d', 'qnw:0..5'),      # the scribe's t for the roll
    293: ('ḥr-sꜣ', 'her-sa', 'p:ḥr c:r d l:sꜣ', 'ḥr:0..2 sꜣ:3'),
    295: ('wn·in·st', 'weninset', 'p:wn c:n p:i p:n s:·s s:t', 'wn-in:0..3 ·st:4..5'),
    # l. 170
    297: ('msy', 'mesi', 'p:ms c:s p:y p:y d d d', 'msi:0..6'),
    307: N_TO,
    312: ('msy·tw', 'mesitu', 'p:ms c:s p:y p:y d s:·t s:w', 'msi:0..4 ·tw:5..6'),
}

RESTORED = {}   # the established file marks restoration per word; every sign of a restored word is flagged

N_ST = _join('n·st', 'neset', 'p:n s:·z c:s s:t', 'n:0 ·st:1..3')

GROUPS = {
    8: [([(8, 0, 1), (9, 0, 2)], R_DD)],
    187: [([(187, 0, 1), (188, 0, 2)], M_DD)],
    200: [([(200, 0, 2), (201, 0, 2)], N_ST)],
    305: [([(305, 0, 1), (306, 0, 2)], R_DD)],
}

UNITS = [
 {'w': 0, 'ln': 154, 'p': True,
  'l': "and · one · every · of-them · (was) · first-rate(?)",
  'i': "Each one of them was of the finest (?).",
  'n': ("The clause carries on the last sentence of part 08, where two drops of the bull's blood grew into two great "
        "persea trees. iw (reed, quail chick) brings in a clause without a verb. wꜥ nb im·sn 'each one of them': wꜥ "
        "'one' (the harpoon T21 wꜥ, ꜥ, stroke), nb 'every' with its Late Egyptian t (the basket V30, t), as Moldenke's "
        "uâ nebt 'each one'; im·sn 'of them' (reed, owl, ·sn). tpyt 'first, foremost' (the head D1 tp, p, t, two "
        "strokes), the feminine of tpy, Moldenke's tepti 'chief'; 'of the finest' is a guess at what it says of the "
        "trees.")},
 {'w': 5, 'ln': 154,
  'l': "then-one · (was) · going · to-say · to · majesty-his · life · prosperity · health",
  'i': "Then someone went to tell his majesty, life, prosperity, health:",
  'n': ("wn·in·tw is in red. wn·in·tw ḥr šmt 'then one went': wn·in + subject + ḥr + infinitive, the narrative chain "
        "('then …'), here with the impersonal suffix ·tw 'one, someone'; šmt 'go' (the pool N40 šm, m, t, legs). r-ḏd "
        "'saying', the compound that brings in a message: r (the mouth) and ḏd (cobra, hand) are printed as two groups "
        "and are joined here, as in the earlier parts. n ḥm·f 'to his majesty': n 'to'; ḥm·f (the club U36 ḥm, stroke, "
        "the seated king, ·f), with ꜥ.w.s, the wish 'life, prosperity, health' written after the king's name or title "
        "(the ankh, the fire-drill approximated by U28 for wḏꜣ, the folded cloth s for snb).")},
 {'w': 15, 'ln': 154,
  'l': "persea-trees · two · great · (have) · grown · as · wonders · great · for · majesty-his · life · prosperity · health · in · the · night · beside · the · staircase(?) · great · of · majesty-his · life · prosperity · health",
  'i': "'Two great persea trees have grown up, a great marvel for his majesty, life, prosperity, health, in the night beside the great staircase (?) of his majesty, life, prosperity, health.'",
  'n': ("The papyrus writes the harpoon T21 (wꜥ) at the head of the second ꜥꜣyw; read ꜥꜣyw 'great', the plural of ꜥꜣ, "
        "as Moldenke does (his uâaiu, 'a mistake of the scribe for âaiu'); the first ꜥꜣyw, at the end of part 08, has the "
        "column O29. The harpoon is given the value ꜥꜣ it stands for; the other signs (ꜥ, ꜣ, two reeds, w, roll, strokes) "
        "are the group-writing of ꜥꜣ. šwꜣb 'persea tree' (the pool M8 šꜣ, ꜣ, the lasso V4 wꜣ, ꜣ, the leg b, an unsounded "
        "w, the tree) and the numeral 2 'two' (said snwy), as at line 153. rd 'grown' (r, the hand d, a looped sign "
        "approximated by T12, roll), the verb of line 153, here with no auxiliary: the old stative, 'they are grown'. "
        "m biꜣyw ꜥꜣt 'as a great marvel': biꜣyw 'wonders' (the leg b, reed, ꜣ, two reeds, w, roll, strokes), a "
        "group-written plural of biꜣt 'wonder' (part 08), Moldenke's bȧaiu; ꜥꜣt 'great' is feminine singular (O29, t, roll), "
        "as if agreeing with biꜣt. n ḥm·f 'for his majesty' (?): Moldenke takes the n as the genitive. "
        "m pꜣ grḥ 'in the night': grḥ (the g-sign W11, r, the wick ḥ, the sky with a star, the sun, stroke). r-gs pꜣ "
        "ṯryꜣ ꜥꜣ 'beside the great staircase (?)', the words of line 152 (r-gs with its sign approximated by Aa13; "
        "ṯryꜣ group-written, its sense resting on Moldenke).")},
 {'w': 39, 'ln': 155,
  'l': "and-one · rejoiced · over-them · in · the · land · entire · and-one · (made) · offerings · to-them",
  'i': "There was rejoicing over them throughout the land, and his majesty made offerings to them.",
  'n': ("iw·tw nhm n·sn 'one rejoiced over them': iw + ·tw 'one' with nhm 'rejoice, shout for joy' (n, the shelter O4 "
        "h, an unsounded ꜣ, owl m, w, the man with hand to mouth, here followed by a seated woman and strokes) and "
        "n·sn 'over them' (n, ·sn), as nhm n in part 08 (line 137); no ḥr is written before the infinitive. m pꜣ tꜣ ḏr·f 'in the "
        "whole land': ḏr·f (the bundle M36 ḏr, r, ·f) without the r of r-ḏr·f. iw·tw wdnw n·sn 'and one made "
        "offerings to them': here ·tw is written with the seated king (as at line 135), so 'one' is his majesty; wdnw "
        "'offerings' (w, d, n, the pot nw, w, the sign approximated by V13, a loaf approximated by X4, strokes), the noun "
        "of line 149, stands where a verb is expected, with no ḥr: 'one (was at) offerings to them' (?).")},
 {'w': 49, 'ln': 156, 'p': True,
  'l': "now · as-for · after · days · many · after · this",
  'i': "Now many days after this,",
  'n': ("In red: ḫr ir m-ḫt hrw qnw ḥr-sꜣ nn, the scene-opening formula of the earlier parts. ḫr ir 'now as for' "
        "(the hatched disk Aa1, r; reed, r). m-ḫt 'after' (owl; the branch M3 ḫt, ḫ, t), printed without the walking "
        "legs. hrw 'days' (the shelter O4 h, r, the sun, stroke), here without w; qnw 'many' (the mat N29 q, n, the pot "
        "nw, w, a short stroke, roll), followed by a dashed stroke in the print, which the edition takes as a verse "
        "point. ḥr-sꜣ nn 'after this': ḥr-sꜣ (the face ḥr, r, stroke, the sꜣ-sign Aa18, stroke) and nn 'this' (two "
        "rushes M22 nn, n, n).")},
 {'w': 56, 'ln': 156,
  'l': "then · majesty-his · life · prosperity · health · (was) · appearing · in · the · window · lapis-lazuli · filled(?) · wreath(?) · flowers · all · on · neck",
  'i': "his majesty, life, prosperity, health, appeared at the window of lapis lazuli, with a wreath (?) of every flower about his neck,",
  'n': ("wn·in ḥm·f ꜥ.w.s ḥr ḫꜥ 'then his majesty appeared': wn·in + noun + ḥr + infinitive (not in red here). ḫꜥ "
        "'appear (in glory)' (the hill with rays N28 ḫꜥ, ꜥ, roll, the seated king), the verb used of the king showing "
        "himself to his people. m pꜣ sšd ḫsbdt 'at the window of lapis lazuli': sšd 'window' (s; a cord approximated by "
        "V6, which Moldenke's sign list reads šd; d; the looped cord V12 and the house as classifiers), Moldenke's "
        "seshed 'niche, throne'; ḫsbdt 'lapis lazuli' (the hatched disk ḫ, the bolt s, b, d, t, a dotted round sign "
        "approximated by N5), the Late Egyptian spelling of ḫsbḏ with d and an extra t, set directly after its noun "
        "with no n. mḥ 'filled' (?) (the sign V22 mḥ, roll), Moldenke's meḥ 'to wear'. wḏw 'wreath' (?) (a staff "
        "approximated by V24 wḏ, w, the plant clump approximated by M2), Moldenke's utu 'wreath'; the reading rests on "
        "him. ḥrr nb 'every flower' (?): ḥrr (the wick ḥ, roll, two lying lions E23 r, each with a stroke, the plants), "
        "as in parts 04–06; nb with t. r ḫḫ 'on (the) neck': ḫḫ 'neck' (ḫ, w, ḫ, two strokes, an ox head approximated "
        "by F1 and a flesh sign approximated by F51, strokes; the w and the strokes unsounded), Moldenke's khekhui, a "
        "dual; no 'his' is written.")},
 {'w': 73, 'ln': 157,
  'l': "and-he · on · chariot · of · electrum · and-he · (was) · going-out · from · king's · house · life · prosperity · health · to · see · the · persea-trees",
  'i': "and, on a chariot of electrum, he came out of the palace, life, prosperity, health, to see the persea trees.",
  'n': ("mtw·f ḥr wrrt n ḏꜥm 'and he (was) on a chariot of electrum': mtw·f (owl, t, w, ·f) is the Late Egyptian "
        "conjunctive 'and he', which normally carries on a command or a future; here it stands before ḥr + noun in a "
        "past narrative, where a circumstantial iw·f would be expected (?); Moldenke reads em tuf 'he'. wrrt 'chariot' "
        "(a lying bird approximated by G36 wr, r, two strokes, r, stroke, t, the wood sign, strokes), Moldenke's "
        "ûrirutu. ḏꜥm 'electrum' (the staff S40 ḏꜥm, owl m, an unsounded w, the bead collar of gold), Moldenke's usemu "
        "'gold-metal'. iw·f ḥr pr m pr-nswt 'he came out of the palace': pr 'come out' (the house pr, r, legs); "
        "pr-nswt 'the king's house': nswt 'king' (the sedge M23 nsw, t, n, the seated king) is written first, out of "
        "respect, before pr 'house' (the house, stroke, a second seated king). r ptr nꜣ šwꜣb 'to see the persea "
        "trees': r + infinitive of purpose; ptr 'see' (p, t, r, reed, a thin stroke approximated by M4, the eye) as at "
        "line 136.")},
 {'w': 91, 'ln': 158,
  'l': "then · the · noble-lady · (was) · going-out · on · team · behind · Pharaoh · life · prosperity · health",
  'i': "Then the Noble Lady came out with a team of horses behind Pharaoh, life, prosperity, health.",
  'n': ("wn·in is in red. wn·in tꜣ šps ḥr pr 'then the Noble Lady came out': tꜣ šps 'the Noble Lady' (the seated "
        "noble with the flail A51 šps, stroke, s, two strokes, the seated woman), the title of Bata's former wife, now "
        "Pharaoh's, as in part 08. ḥr ḥtr 'on a team (of horses)': ḥtr 'yoked pair, team' (ḥ, t, r, reed, a thin stroke "
        "approximated by M4, the hide F27), as at line 12. m-sꜣ pr-ꜥꜣ 'behind Pharaoh': m-sꜣ 'behind' (owl, the "
        "sꜣ-sign Aa18, stroke); pr-ꜥꜣ 'Pharaoh', literally 'the Great House' (the column O29 ꜥꜣ, two houses), here "
        "without the seated king.")},
 {'w': 103, 'ln': 159,
  'l': "then · majesty-his · life · prosperity · health · (was) · sitting · under · one · of · persea-tree · and-(it) · (was) · speaking · with · wife-his",
  'i': "Then his majesty, life, prosperity, health, sat down under one of the persea trees, and it spoke to his wife:",
  'n': ("wn·in is in red. ḥr ḥms 'sat' (N41 ḥm, the bolt s, the man on a chair approximated by A50). ẖr wꜥ n šwꜣb "
        "'under one of the persea trees': ẖr 'under' (the sign T28 ẖr, r, two strokes, roll), read ẖr as at line 50 "
        "(the house reads the same sign ḫr where it means 'with'); wꜥ n 'one of' (harpoon, ꜥ, stroke; n). ḥr ḏdt m-di "
        "tꜣy·f ḥmt 'speaking with his wife': ḥr + the infinitive ḏdt (the tall ḏ-sign approximated by I10, d, t, a "
        "slanting stroke, the man with hand to mouth) with no subject written; the speaker is the tree, which is Bata. "
        "m-di 'with' (owl, the giving hand); tꜣy·f ḥmt 'his wife' (the feminine possessive article; N41 ḥm, t, seated "
        "woman): ·f is the king, and the wife is the Noble Lady.")},
 {'w': 119, 'ln': 159,
  'l': "ho · the · liar · I · Bata · I · alive · wronged(?) · against(?)-you",
  'i': "'Ha, you deceiver! I am Bata; I am alive, though wronged (?) by you.",
  'n': ("hꜣ 'ho!' (the shelter O4 h, ꜣ, the man with hand to mouth), Moldenke's ha 'oh!'. tꜣ grg 'the liar' (?): grg "
        "'falsehood, lie' (the g-sign W11 and r as complements, the pick on a bar approximated by U17 grg, roll, the "
        "man with a stick and the sparrow of bad things, strokes), with the feminine article: the false one; Moldenke "
        "reads te geru 'wickedness'. ink Bꜣtꜣ 'I am Bata', as at line 142. tw·i ꜥnḫ·kwi 'I am alive' (tw·i, the First "
        "Present subject; ꜥnḫ·kwi, the stative with ·kwi 'I') as at line 141. ḫbꜣ·tw r·t: ḫbꜣ (the hatched disk ḫ, the "
        "leg b, the flying bird pꜣ left unsounded here (?), ꜣ, a sign approximated by Aa2, the arm approximated by "
        "D40) with ·tw (t, w), Moldenke's khebatu 'disappointment, chagrin (?)'; ḫbꜣ 'damage, diminish' with the "
        "impersonal ·tw is read as 'one wronged (me)' (?); r·t 'against you' (?) (r; the seated woman as ·t 'you', "
        "Moldenke's er-t). The sense of the clause is doubtful.")},
 {'w': 128, 'ln': 160,
  'l': "you · (are) · knowing · the · causing · doing · cutting · by · Pharaoh · life · prosperity · health · felling · it · against-me",
  'i': "You know (?) how you had the cutting done by Pharaoh, life, prosperity, health, to bring it down (?) against me.",
  'n': ("Bata recalls what he said as the bull at lines 142–143. tw·t ḥr ꜥm 'you know': tw·t 'you' (t, w, the seated "
        "woman) as the subject of the First Present; ꜥm 'know' (the arm ꜥ with the sickle U1 mꜣ, ꜣ, m; w and the eye "
        "unsounded) as at line 142. pꜣ dit i.irt šꜥd n pr-ꜥꜣ 'the causing to do the cutting by Pharaoh' (?): pꜣ + the "
        "infinitive dit (hand, t) makes a noun, 'the causing'; i.irt (the prothetic reed and the man with hand to mouth, "
        "the eye ir, r, t) is the infinitive irt 'do', and šꜥd 'cutting' (the pool š, ꜥ, d; the hatched stick "
        "approximated by F37, the knife, a sign approximated by D40; strokes) is its object. The thing cut is not "
        "named; at line 142 it was the cedar (pꜣ ꜥš). Moldenke thinks the strokes after šꜥd may be a pronoun 'it'; they "
        "are taken as unsounded. n pr-ꜥꜣ 'by Pharaoh' (?). sḫr st r·i 'to fell it against me' as at line 143 (s; the "
        "sign T28 ḫr, r, two strokes, roll; st 'it' spelled like st 'place', the seat Q1, t, the house; r·i 'against "
        "me'), Moldenke's sekheri(!) ast 'at the place'.")},
 {'w': 143, 'ln': 161,
  'l': "and-I · (was) · becoming · as · bull · and-you · (were) · causing · killing-one-me",
  'i': "I became a bull, and you had me killed.",
  'n': ("iw·i ḥr ḫpr m kꜣ 'I became a bull': iw + subject + ḥr + infinitive, the narrative; ḫpr m 'turn into' as at "
        "line 134; kꜣ 'bull' (the bull E1 alone). iw·t ḥr dit ḫdb·tw·i 'and you caused that one killed me': iw·t (reed, "
        "w, the seated woman as ·t 'you'); dit + a sḏm·f, 'cause that …'; ḫdb 'kill' (the sign approximated by Aa1 "
        "ḫ, d, b, an unsounded w, the knife, the arm approximated by D40) with ·tw 'one' and ·i 'me' (the kneeling "
        "man), Moldenke's khadbu-tuȧ. The bull was sacrificed at line 150, when the Noble Lady asked for its liver.")},
 {'w': 152, 'ln': 161, 'p': True,
  'l': "now · as-for · after · days · many · after · this",
  'i': "Now many days after this,",
  'n': ("The papyrus writes hrw 'days' with the hatched disk (Aa1, the ḫ-sign) where the sun stands in hrw elsewhere; "
        "read hrw, as Moldenke does (he files the group as haremkhu 'by mistake for haru' and sees an owl m where the "
        "print has the small quail chick w). The disk is taken as standing for the sun's classifier. In red: ḫr ir m-ḫt "
        "hrw qnw ḥr-sꜣ nn, as at line 156, here with the walking legs after m-ḫt; qnw is followed by the dashed stroke "
        "taken as a verse point.")},
 {'w': 159, 'ln': 162,
  'l': "then · the · noble-lady · (was) · standing · at · table · of · majesty-his · life · prosperity · health · and-one · (was) · good · with-her",
  'i': "the Noble Lady was standing (in attendance) at the table of his majesty, life, prosperity, health, and the king was pleased with her.",
  'n': ("wn·in is in red. wn·in tꜣ šps ḥr ꜥḥꜥ 'then the Noble Lady stood': ꜥḥꜥ 'stand' (the mast P6 ꜥḥꜥ, ꜥ, legs). ḥr "
        "wdḥw n ḥm·f 'at the table of his majesty': wdḥw 'offering-table, table' (a staff approximated by V24 wd, ḥ, w, a "
        "small vessel approximated by W22, strokes) as at line 146, where she stood in the same place before asking for "
        "the bull's liver. iw·tw nfr m-di·st 'one was good with her': ·tw with the seated king again means the king; nfr "
        "'good' (the heart and windpipe F35 nfr, f, r) carries a second seated king, which Moldenke calls a classifier "
        "taken from the word before or after; it is unsounded. m-di·st 'with her' (owl, the giving hand, the bolt, s, "
        "t). 'Was good with her' is taken as 'was pleased with her' (?).")},
 {'w': 174, 'ln': 162,
  'l': "and-she · (was) · saying · to · majesty-his · life · prosperity · health · give · oath · to-me · by · god · saying",
  'i': "She said to his majesty, life, prosperity, health, 'Swear to me by god, saying,",
  'n': ("iw·st ḥr ḏd n ḥm·f 'she said to his majesty'. imi ꜥrq n·i n nṯr: imi 'give, cause' (reed, owl, the owl with an "
        "arm G20), the imperative of rdi, here before ꜥrq 'swear' (ꜥ, r, q, w, the looped cord V12), 'make an oath'; "
        "the same request as at line 146. n·i 'to me' (n, the seated woman for ·i, as a woman speaks); n nṯr 'by god' "
        "(n 'by', of an oath; nṯr, the cloth on a pole and the seated god). m-ḏd 'saying' (owl; cobra, hand), printed as "
        "two groups and joined here, as in part 08.")},
 {'w': 189, 'ln': 163,
  'l': "as-for · the · which · will-do · the · noble-lady · say · to-me · I · will · hear-it · for-her · so-you",
  'i': "As for whatever the Noble Lady shall say to me, I will listen to it for her” — so you shall say (?).'",
  'n': ("The oath the king is to swear, in his own words. ir pꜣ nty 'as for that which' (reed, r; pꜣ; nty, n, t, two "
        "strokes), Moldenke's pa enti 'what'. i.irt tꜣ šps i.ḏd n·i: i.irt (the prothetic reed and the man with hand to "
        "mouth, the eye, r, t) is the Late Egyptian auxiliary iri 'do' as a relative form with tꜣ šps as its subject "
        "and the infinitive ḏd 'say' (written i.ḏd, with the same prothetic group) after it: 'which the Noble Lady will "
        "say' (?). n·i 'to me' (the kneeling man: the king speaking). iw·i r sḏm·f n·st 'I will hear it for her': iw + "
        "subject + r + infinitive, the Third Future; sḏm 'hear' (the ear approximated by F21 sḏm, m, roll) with ·f "
        "'it'; n·st 'for her' (n, the bolt, s, t), printed as two groups (n with the bolt; s, t) and joined here. kꜣ·k "
        "(the basket k, ꜣ, the man with hand to mouth, the basket as ·k 'you'): the particle kꜣ 'then, so' with ·k, "
        "taken as 'so you (shall say)', closing the words she dictates (?); Moldenke reads ka-k 'certainly, then'.")},
 {'w': 203, 'ln': 163,
  'l': "and-he · (was) · hearing · which-said-she · all",
  'i': "And he listened to all she said.",
  'n': ("iw·f ḥr sḏm 'he listened (to)': sḏm here with the tall roll as its classifier. Papyrus page 18 begins with "
        "sḏm (Moldenke's 'XVIII. 1'). i.ḏd·st nb 'all that she said': the relative form i.ḏd (reed, the man with hand to "
        "mouth, cobra, hand) with ·st 'she' (s, t) as its subject, and nb 'all' with t.")},
 {'w': 208, 'ln': 164,
  'l': "and-she · said · cause · cut-one · these · persea-trees · two · and-one · make-them · into · furniture(?) · fine",
  'i': "She said, 'Have these two persea trees cut down and made into fine furniture (?).'",
  'n': ("iw·st ḏd 'she said': iw with the quail chick, ·st, and ḏd with no ḥr. imi šꜥd·tw 'cause that one cut': imi "
        "(reed, owl, G20) + the sḏm·f šꜥd with ·tw 'one' (the pool š, ꜥ, d, the classifiers of cutting, t, w), "
        "Moldenke's shâdtu. pꜣy šwꜣb 2 'these two persea trees': pꜣy 'this' (the flying bird pꜣ, ꜣ, two strokes), the "
        "Late Egyptian demonstrative; the numeral after the noun, said snwy. mtw·tw i.ir·w m ipdw nfrw 'and that one "
        "make them into fine furniture (?)': mtw·tw (owl, t, w; t, w) is the conjunctive with ·tw 'one', carrying on "
        "the command; i.ir·w (the prothetic group, the eye, r, w) the infinitive iri with ·w 'them', the Late Egyptian "
        "suffix of the third person plural (Moldenke prints a dashed stroke after it, taken as a verse point, and reads "
        "aru(u)). ipdw (reed, p, d, w, the wood sign, strokes), Moldenke's ȧpedu 'threshold, beams (?)'; 'furniture' "
        "is the usual sense of a word of these letters with the wood sign, and is kept with a doubt. nfrw 'fine' (nfr, "
        "f, r, w, roll, strokes), plural with its noun.")},
 {'w': 220, 'ln': 165,
  'l': "then-one · (was) · hearing · which-said-she · all",
  'i': "And everything she said was heeded.",
  'n': ("The papyrus writes ·st with plural strokes after i.ḏd; read ·st 'she', as Moldenke says (the plural 'by "
        "mistake for set she in line 165'). wn·in·tw (in red) ḥr sḏm 'then one listened (to)', with ·tw 'one' (the "
        "king), and i.ḏd·st nb 'all that she said' as at line 163. 'Listened to' in the sense of 'obeyed'; 'heeded' "
        "gives that sense.")},
 {'w': 225, 'ln': 165, 'p': True,
  'l': "now · as-for · after · days · many · this",
  'i': "Now many days after this,",
  'n': ("In red: ḫr ir m-ḫt hrw qnw nn. Moldenke prints the owl and the hatched disk of m-ḫt and much of qnw in square "
        "brackets, as restored. hrw 'days' is written with the sun and stroke alone (Moldenke: 'haru in l. 165'). The "
        "papyrus writes only nn (n over n) at the end, without ḥr-sꜣ and without the two rushes; read (ḥr-sꜣ) nn 'after "
        "this', the formula of lines 156 and 161 (Moldenke: 'nen, by mistake of the scribe').")},
 {'w': 231, 'ln': 165,
  'l': "then · majesty-his · life · prosperity · health · (was) · causing · go · workmen · skilled",
  'i': "his majesty, life, prosperity, health, sent skilled craftsmen,",
  'n': ("wn·in ḥm·f ꜥ.w.s ḥr dit šmt 'then his majesty caused to go', i.e. sent: dit (hand, t) + the infinitive šmt "
        "(the pool N40 šm, m, t, legs). ꜣbw 'workmen' (?) (a tall chisel-like sign approximated by U23, which Moldenke's "
        "sign list reads ab; w, w; the tall roll, the man with a stick, the kneeling man, strokes), Moldenke's âbuu "
        "'workmen, artisans'; the reading of the first sign is not sure. rḫy 'skilled, knowing' (r, the hatched disk ḫ, "
        "two reeds, roll, strokes), Moldenke's rekhiu, from rḫ 'know'.")},
 {'w': 241, 'ln': 166,
  'l': "and-one · (was) · cutting · the · persea-trees · of · Pharaoh · life · prosperity · health · (was) · standing · seeing · it · king's-wife · the · noble-lady",
  'i': "and the persea trees of Pharaoh, life, prosperity, health, were cut down, while the king's wife, the Noble Lady, stood watching it (?).",
  'n': ("iw·tw ḥr šꜥd 'one cut down': šꜥd 'cut' (š, ꜥ, d, the hatched stick approximated by F37, knife, a sign "
        "approximated by D40). nꜣ šwꜣb n pr-ꜥꜣ 'the persea trees of Pharaoh': nꜣ the plural article (n, ꜣ, n, the "
        "second n as at line 149). ḥr ꜥḥꜥ ptr sw ḥmt-nswt tꜣ šps: ḥr + infinitive with its subject named only at the "
        "end, 'standing (and) watching it, the king's wife, the Noble Lady' (?); the grammar is unusual. ptr 'see' "
        "and sw 'it' (the sedge M23 sw, w), Moldenke's su 'it, them'. ḥmt-nswt 'king's wife, queen': nswt (the sedge, "
        "t, n, the seated king) is written first, out of respect, after a tall curved sign which Moldenke calls the "
        "first half of a cartouche (approximated by V11), then ḥmt 'wife' (N41 ḥm, t, the seated woman) with a second "
        "seated king, which Moldenke says is taken from the word before. Papyrus line 167 begins with ḥmt-nswt.")},
 {'w': 258, 'ln': 167,
  'l': "then · one · of · splinter · (was) · flying · and-it · (was) · entering · into · mouth · of · the · noble-lady",
  'i': "Then a splinter flew off and went into the mouth of the Noble Lady.",
  'n': ("The papyrus writes šps with a seated god after the seated woman; read šps 'the Noble Lady', as Moldenke does "
        "('the last determinative by mistake'). wn·in (in red) wꜥ n ꜣḏꜣ ḥr pwy 'then a splinter flew': wꜥ n 'a, one "
        "of', the Late Egyptian indefinite article; ꜣḏꜣ 'splinter' (?) (a small faint bird read as the vulture ꜣ, the "
        "fire-drill approximated by U28 ḏꜣ, ꜣ, the wood sign M3), Moldenke's aza 'splinter'; the word is known only "
        "from him. pwy 'fly' (p, w, two reeds, the wing H5), Moldenke's pui 'to fly'. iw·f ḥr ꜥq m rꜣ 'it entered "
        "into the mouth': ꜥq 'enter' (a bird approximated by G35 ꜥq, q), here without the walking legs, which Moldenke "
        "calls a mistake of the scribe; rꜣ 'mouth' (the mouth, stroke).")},
 {'w': 272, 'ln': 167,
  'gap': "Papyrus line 168: about seven groups written in red, which Moldenke prints in hieratic and could not read ('impossible to read'); the words in between are lost to this edition.",
  'l': "then-she · (was) · swallowing · and-she · (was) · receiving · conception · […]",
  'i': "She swallowed (it), and she conceived. […]",
  'n': ("wn·in·st (in red) ḥr ꜥm 'then she swallowed': wn·in with ·st 'she' (the bolt, s, t); Moldenke prints the n, "
        "reed and second n of wn·in and the bolt in square brackets, as restored. ꜥm 'swallow' (the arm ꜥ with the "
        "sickle mꜣ, ꜣ, m, w, the eye) is the same group as ꜥm 'know' at line 160, a word that also means 'swallow'. "
        "iw·st ḥr šsp iwr 'she received conception': šsp 'receive' (a fence O42 šsp, p, the man with a stick), "
        "Moldenke's shep 'to receive (?)'; iwr 'conception, pregnancy' (a lying young animal approximated by E9 iw, w; "
        "a lying bird approximated by G36 wr, r; a seated woman approximated by B3 for birth, the seated woman, "
        "strokes), Moldenke's âuûru 'conception'. Then comes a stretch of about seven red groups that Moldenke "
        "printed in hieratic because he could not transcribe it (his note: 'impossible to read'); it is marked as a gap "
        "here.")},
 {'w': 280, 'ln': 168,
  'l': "and-one · (was) · doing · the · which · all · in · heart-her · of-them",
  'i': "And all that she wished was made of them.",
  'n': ("iw·tw ḥr ir 'one did': ·tw is written here with the seated woman as its classifier (?), where lines 155 and "
        "162 have the seated king; Moldenke reads autu. ir 'do, make' (the eye, r). pꜣ nty nb m ib·st 'all that was in "
        "her heart', i.e. all she wished: pꜣ nty 'that which', nb 'all' with t; ib 'heart' (the heart F34, stroke) with "
        "·st 'her'. im·sn 'of them' (reed, owl, ·sn): of the trees' wood, as she asked at line 164.")},
 {'w': 289, 'ln': 169, 'p': True,
  'l': "then · after · days · many · after · this · then-she · (was) · bearing · one · of · son · male",
  'i': "Then, many days after this, she bore a male child.",
  'n': ("The papyrus writes qnw with t where the roll stands elsewhere; read qnw 'many', as Moldenke does (his "
        "qennutu, 'by a mistake of the scribe'). The red begins inside wn·in and runs to nn: wn·in m-ḫt hrw qnw ḥr-sꜣ "
        "nn. wn·in 'then' stands before the time phrase here and again after it (wn·in·st, not in red), as if the "
        "scribe began the sentence and then put in the formula (?). ḥr-sꜣ is written without its last stroke. "
        "wn·in·st ḥr msy 'then she bore': msy 'give birth' (three fox skins F31 ms, s, two reeds, a seated woman "
        "approximated by B3 for birth, a flesh sign approximated by F51, strokes), Moldenke's mesiu. wꜥ n sꜣ ṯꜣy 'a "
        "male child': sꜣ 'son' (the pintail duck G39 sꜣ, stroke); ṯꜣy 'male' (a duck approximated by G47 ṯꜣ, ꜣ, two "
        "reeds, the phallus approximated by D53, roll), Moldenke's sa zaî 'son, boy'.")},
 {'w': 302, 'ln': 170,
  'l': "and-one · (was) · going · to-say · to · majesty-his · life · prosperity · health · born-is · to-you · one · of · son · male",
  'i': "Someone went to tell his majesty, life, prosperity, health, 'A male child has been born to you.'",
  'n': ("iw·tw ḥr šmt r-ḏd n ḥm·f as at line 154; r-ḏd again two groups joined. msy·tw n·k 'there has been born to "
        "you': msy 'bear' (F31 ms, s, two reeds, the birth sign approximated by B3) with ·tw (t, w), the impersonal "
        "passive, Moldenke's mesitu 'to be brought forth'; n·k 'to you' (n, the basket k). wꜥ n sꜣ ṯꜣy 'a male child' "
        "as before.")},
]


# ---- Reviewer, pass 1 (2026-12-16): corrections to the units, applied as exact replacements (each must match once) ----
def _fix(units, w, field, old, new):
    u = [x for x in units if x['w'] == w]
    assert len(u) == 1, w
    assert u[0][field].count(old) == 1, (w, field, old)
    u[0][field] = u[0][field].replace(old, new)


_fix(UNITS, 39, 'l', "and-one · (made) · offerings · to-them", "and-one · offering · to-them")
_fix(UNITS, 39, 'l', "and-one · rejoiced · over-them", "and-one · rejoicing · over-them")
_fix(UNITS, 39, 'n', "the noun of line 149, stands where a verb is expected, with no ḥr: 'one (was at) offerings to them' (?).",
     "is taken as the infinitive of wdn 'offer', the verb from which the noun of line 149 comes (Late Egyptian often "
     "writes an infinitive with w and plural strokes), with ḥr left out as with nhm in the clause before: 'one offered "
     "to them'.")
_fix(UNITS, 103, 'i', "and it spoke to his wife:", "and it (?) spoke to his wife:")
_fix(UNITS, 103, 'n', "the speaker is the tree, which is Bata.",
     "the speaker is taken to be the tree, which is Bata (?). The grammar would also let ḥr ḏdt carry on ḥm·f, 'his "
     "majesty … was talking with his wife'; the words that follow are Bata's, so the tree is taken as the speaker.")
_fix(UNITS, 159, 'i', "the Noble Lady was standing (in attendance) at the table", "the Noble Lady was standing at the table")
_fix(UNITS, 159, 'i', "and the king was pleased with her.", "and his majesty was kind (?) to her.")
_fix(UNITS, 159, 'n', "'Was good with her' is taken as 'was pleased with her' (?).",
     "'Was good with her' is rendered 'was kind (?) to her', as at line 146 (part 08).")
_fix(UNITS, 174, 'l', "give · oath · to-me · by · god", "cause · swear · to-me · by · god")
_fix(UNITS, 174, 'i', "'Swear to me by god, saying,", "'Swear to me by God, saying,")
_fix(UNITS, 189, 'i', "As for whatever", "“As for whatever")


# ---- Reviewer, pass 2 (2026-12-16): further corrections, same method ----
_fix(UNITS, 56, 'i', "lapis lazuli, with a wreath (?) of every flower about his neck,",
     "lapis lazuli, decked (?) with a wreath (?) of every flower about his neck,")
_fix(UNITS, 56, 'n', "Moldenke's meḥ 'to wear'.",
     "Moldenke's meḥ 'to wear'; 'filled (with)', i.e. decked with, is the sense the English gives (?).")
_fix(UNITS, 91, 'i', "came out with a team of horses behind Pharaoh", "came out with a team (of horses) behind Pharaoh")
