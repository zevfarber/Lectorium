"""Drafter's decisions, Moldenke lines 93-104 (established words w0-w251). Words not listed here use gen.COMMON
(+ COMMON_EXTRA below). Readings of recurring groups follow the published parts 01-05."""

TITLE_EN = "The Tale of the Two Brothers — Pharaoh's search and the felling of the cedar"
PART = "Pharaoh's search and the felling of the cedar (papyrus pages 10–13)"
ABOUT = ("The scent of the lock of hair gets into Pharaoh's clothes; the washermen are blamed, until their chief finds "
         "the lock in the water and takes it to the king. The learned scribes say it belongs to a daughter of "
         "Pre-Harakhti, and messengers go out to every land; Bata kills those sent to the Valley of the Cedar, but a "
         "second expedition, with soldiers, chariotry and a woman carrying fine ornaments, brings his wife to Egypt, "
         "where Pharaoh loves her and makes her his Great Noble Lady. She has the cedar cut down, Bata falls dead, and "
         "Anubis, whose beer froths and whose wine turns foul, sets out for the Valley of the Cedar: papyrus pages "
         "10–13 (Moldenke's lines 93–117), after the sea has laid the lock down at the washermen's place.")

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
}

N_TO = ('n', 'en', 'p:n', 'n:0')          # the preposition 'to, for' (not the genitive)
MDI_F = ('m-di·f', 'em-dief', 'p:m p:di d d s:·f', 'm-di:0..3 ·f:4')
WPWT_PL = ('wpwt', 'weput', 'p:wp c:p p:w p:t d d d d', 'wpwty:0..7')

# Per-word decisions: est index -> (reading, say, roles, morph) or a dict (with num / q).
WORDS = {
    # l. 94-95
    30: ('sgnn', 'segenen', 'p:s p:g p:n p:n d', 'sgnn:0..4'),
    43: ('m-di·sn', 'em-disen', 'p:m p:di s:·z c:s s:n d', 'm-di:0..1 ·sn:2..5'),
    # l. 96
    48: ('rḫ·sn', 'rekhsen', 'p:r p:ḫ d s:·s s:n d', 'rḫ:0..2 ·sn:3..5'),
    52: ('irt·f', 'iretef', 'p:ir c:r p:t s:·f', 'ir:0..2 ·f:3'),
    55: ('ḥry', 'heri', 'l:ḥry', 'ḥry:0'),
    63: ('šm', 'shem', 'p:šm c:m d', 'šm:0..2'),
    65: ('mryt', 'meryt', 'p:mr c:r p:y p:y p:t d d', 'mryt:0..6'),
    # l. 97
    72: ('m-sꜣ', 'em-sa', 'p:m l:sꜣ d', 'm-sꜣ:0..2'),
    75: MDI_F,
    80: ('smn', 'semen', 'p:s p:mn c:n d', 'smn:0..3'),
    87: ('r-ꜥq', 'er-aq', 'p:r p:ꜥ p:q d d', 'r-ꜥq:0..4'),
    # l. 98
    98: ('hꜣy·ṯi', 'hayetji', 'p:h p:ꜣ p:y p:y d d s:·ṯ s:i', 'hꜣy:0..5 ·tw:6..7'),
    105: ('nḏm', 'nedjem', 'p:nḏm c:m d', 'nḏm:0..2'),
    111: ('iṯꜣ·st', 'itjaset', 'p:i p:ṯꜣ c:ꜣ d s:·s s:t', 'iṯi:0..3 ·st:4..5'),
    112: N_TO,
    # l. 99
    121: ('sšw', 'seshu', 'l:sš p:w d d', 'sš:0..3'),
    122: ('rḫy', 'rekhi', 'p:r p:ḫ p:y p:y d d', 'rḫ:0..5'),
    129: ('wn·in·sn', 'weninsen', 'p:wn c:n p:i p:n s:·s s:n d', 'wn-in:0..3 ·sn:4..6'),
    132: N_TO,
    138: ('tꜣy', 'tay', 'p:t p:ꜣ p:y', 'pꜣy:0..2'),
    # l. 100
    141: ('ns', 'nes', 'c:n p:ns c:s d d', 'ny:0..4'),
    143: ('šri', 'sheri', 'p:š p:r p:i d d d', 'šri:0..5'),
    157: ('nḏ', 'nedj', 'p:nḏ c:ḏ d d', 'nḏ:0..3'),
    158: ('ḥr·k', 'herek', 'p:ḥr d c:r s:·k', 'ḥr:0..2 ·k:3'),
    159: ('kṯi', 'ketji', 'p:k d d p:ṯ p:i', 'ky:0..4'),
    163: WPWT_PL,
    # l. 101
    168: ('wḫꜣ·st', 'wekhaset', 'p:w p:ḫꜣ c:ꜣ c:ḫ d s:·s s:t', 'wḫꜣ:0..4 ·st:5..6'),
    172: ('wpwt', 'weput', 'p:wp c:p p:w p:t d d d', 'wpwty:0..6'),
    # l. 102
    186: ('int·st', 'inetset', 'p:in c:n p:t d s:·s s:t', 'ini:0..3 ·st:4..5'),
    187: ('ꜥḥꜥ·n', 'ahan', 'p:ꜥḥꜥ c:ꜥ p:n', 'ꜥḥꜥ:0..1 sḏm·n·f:2'),
    199: ('n·n', 'nen', 'p:n s:·n d', 'n:0 ·n:1..2'),
    203: ('ḥn', 'hen', 'c:ḥ p:ḥn c:n c:n d d d', 'ḥn:0..6'),
    # l. 103
    214: ('i.šmt', 'ishemet', 'p:i d p:šm c:m p:t d', 'šm:0..5'),
    222: N_TO,
    228: ('bw', 'bu', 'p:b p:w', 'bw:0..1'),
    # l. 104
    246: ('smi', 'semi', 'p:s p:mi c:i c:i d d', 'smi:0..5'),
    247: N_TO,
}

# Restored glyphs (positions within the established word) where Moldenke's brackets cover only part of it.
RESTORED = {}

M_DD = {'reading': 'm-ḏd', 'say': 'em-djed', 'roles': 'p:m p:ḏ p:d', 'morph': 'm-ḏd:0..2', 'q': ''}
M_MNT = {'reading': 'm-mnt', 'say': 'em-menet', 'roles': 'p:m p:mn c:n p:t d', 'morph': 'm:0 mnt:1..4', 'q': ''}
PRE_HARAKHTI = {'reading': 'pꜣ-rꜥ-ḥr-ꜣḫty', 'say': 'Pre-Harakhti', 'roles': 'p:pꜣ c:ꜣ l:rꜥ d l:ḥr l:ꜣḫ l:ty d',
                'morph': 'pꜣ-rꜥ-ḥr-ꜣḫty:0..7', 'q': ''}
KHDB = {'reading': 'ḫdb', 'say': 'khedeb', 'roles': 'p:ḫ p:d p:b d d d', 'morph': 'ḫdb:0..5', 'q': ''}
SN_DEP = {'reading': 'sn', 'say': 'sen', 'roles': 'p:s p:n d', 'morph': 'sn:0..2', 'q': ''}

GROUPS = {
    27: [([(27, 0, 1), (28, 0, 2)], M_DD)],
    44: [([(44, 0, 1), (45, 0, 4)], M_MNT)],
    76: [([(76, 0, 1), (77, 0, 4)], M_MNT)],
    145: [([(145, 0, 2), (146, 0, 2), (147, 0, 4)], PRE_HARAKHTI)],
    238: [([(238, 0, 6)], KHDB), ([(238, 6, 9)], SN_DEP)],
}

UNITS = [
 {'w': 0, 'ln': 93, 'p': True,
  'l': "then · the · scent · of · the · lock · hair · (was) · coming-about · in · the · clothes · of · Pharaoh · life · prosperity · health",
  'i': "Then the scent of the lock of hair got into the clothes of Pharaoh, life, prosperity, health!",
  'n': ("wn·in (in red) pꜣ sty … ḥr ḫpr m 'then the scent … came to be in': wn·in + noun subject + ḥr + infinitive, "
        "the narrative 'then'. sty 'scent, smell' (s, t, two strokes y, a small sign approximated by Aa2, and plural "
        "strokes) is Moldenke's seti. n tꜣ nbd šnty 'of the lock of hair': nbd 'lock' as at line 92 (n, b, d, the "
        "'('-shaped sign approximated by T10, the tress approximated by D3), then šnty 'hair' with no n between, the "
        "two nouns side by side (the direct genitive). šnty is printed here with the tall sign V7 šn, t, two strokes "
        "and the tress: the š and n that the print lacked at line 92, where the reading was taken from Moldenke. ḫpr "
        "'come about, come to be' (the scarab ḫpr, r, an unsounded w) with m 'in'. nꜣ ḥbsw 'the clothes' (V28 ḥ, b, s, "
        "w, a loop of cord V6, strokes), the word of line 2. n pr-ꜥꜣ ꜥnḫ wḏꜣ snb 'of Pharaoh, life, prosperity, "
        "health!' as at line 93; the wish follows every mention of the king in this part.")},
 {'w': 17, 'ln': 94,
  'l': "and-one · quarrelling(?) · with · the · washermen · of · Pharaoh · life · prosperity · health",
  'i': "and there was quarrelling (?) with Pharaoh's washermen, life, prosperity, health,",
  'n': ("iw·tw ḫrꜣwt m-di: iw + the impersonal suffix ·tw 'one' (t, w) + an infinitive without ḥr: 'one quarrelled', "
        "which English gives as 'there was quarrelling'. After tw stands a seated figure with long wig and beard, the "
        "same classifier as after pr-ꜥꜣ, and Moldenke reads iw·tw here as 'his majesty was': the 'one' seems to be the "
        "king (?). ḫrꜣwt: the word of line 88, ḫrꜣ 'fight (?)', its first group again unclear in the print (coded Aa1 "
        "D21 approx), then ꜣ, w, t, two strokes and the man with a stick; here the infinitive with w and t, Moldenke's "
        "kherauti 'fight, contend'. The sense 'quarrel' is plain from the classifier and the story; the reading is not "
        "sure. m-di 'with' (owl, the giving hand). nꜣ rḫtyw n pr-ꜥꜣ 'Pharaoh's washermen' as at line 93.")},
 {'w': 27, 'ln': 95,
  'l': "saying · scent · ointment · (is) · in · the · clothes · of · Pharaoh · life · prosperity · health",
  'i': "saying, 'There is a scent of ointment in the clothes of Pharaoh, life, prosperity, health!'",
  'n': ("m-ḏd 'saying' (owl; the cobra and the hand), printed as two groups and joined, as at line 92. sty sgnn m nꜣ "
        "ḥbsw: a sentence without a verb, noun + adverbial phrase, 'scent of ointment (is) in the clothes'. sgnn "
        "'ointment, perfumed oil' (s; the sign T28, read g here as in gꜣy at line 72; two n; a small jar approximated by "
        "W22) is Moldenke's segenen 'oil, perfumery'; sty sgnn, two nouns side by side, 'a scent of ointment'. A dashed "
        "verse point follows sgnn. The washermen are blamed for a perfume in the king's linen.")},
 {'w': 39, 'ln': 95,
  'l': "and-one · (was) · coming-about · quarrelling(?) · with-them · daily",
  'i': "Every day there were quarrels (?) with them,",
  'n': ("iw·tw ḥr ḫpr ḫrꜣwt m-di·sn: iw·tw + ḥr + infinitive, here with no seated figure after tw. ḫpr 'come about' "
        "(as at line 94) is followed by the infinitive ḫrꜣwt, 'one came to quarrelling (?)'. m-di·sn 'with them' (owl, "
        "the giving hand, then the bolt and s, n and strokes: ·sn written with an extra s, as ·st often is). m-mnt "
        "'daily' (owl; the draughtboard Y5 mn, n, t, the sun), printed as two groups and joined, as at line 7.")},
 {'w': 46, 'ln': 95,
  'l': "and · not · knew-they · that · which · they-(would) · do-it",
  'i': "and they did not know what they should do.",
  'n': ("iw nn rḫ·sn: nn (the arms D35 with n) stands for Late Egyptian bn, as the house writes it, here before "
        "the sḏm·f rḫ·sn: with rḫ 'know' the negated form means 'they do not know' (elsewhere bn + sḏm·f is "
        "mostly the negative of the future), and after iw it is 'and they did not know'. rḫ 'know' (r, ḫ, the roll standing "
        "upright) with ·sn. pꜣ nty iw·sn irt·f 'that which they would do': pꜣ nty 'that which', the article with the "
        "relative nty (n, t, two strokes), printed as two groups; iw·sn irt·f is iw + subject + infinitive, the Third "
        "Future (iw·f r sḏm) without its r, 'they will do', and ·f 'it' takes up pꜣ nty. irt 'do' (eye, r, t). Papyrus "
        "page 11 begins inside iw·sn.")},
 {'w': 53, 'ln': 96,
  'l': "and · the · chief · washermen · of · Pharaoh · life · prosperity · health · (was) · going · to · bank",
  'i': "And the chief of Pharaoh's washermen, life, prosperity, health, went to the riverbank,",
  'n': ("iw + noun subject + ḥr + infinitive, the narrative form. pꜣ ḥry rḫtyw 'the chief of the washermen': the sky "
        "sign N1 alone writes ḥry 'the one above, chief' (Moldenke her 'chief, lord'); rḫtyw follows it without n, the "
        "direct genitive. šm 'go' (the pool N40 šm, the owl drawn without a face, legs), here without the t of šmt. r "
        "mryt 'to the bank': mryt 'bank, riverbank' (the hoe U6 mr, r, two reeds y, t, a sign approximated by N23, a "
        "stroke), without the article; Moldenke merit 'shore, bank'.")},
 {'w': 66, 'ln': 96,
  'l': "and · heart-his · foul(?) · to · excellence · twice · because-of · the · quarrels(?) · with-him · daily",
  'i': "his heart very sick (?) at the quarrelling (?) with him every day.",
  'n': ("iw ḥꜣty·f ḥwꜣwt: iw + noun subject + a word of quality, 'his heart being …'. ḥwꜣwt (V28 ḥ, the lasso V4 wꜣ, "
        "ꜣ, w, t, a small sign approximated by Aa2, strokes) is Moldenke's ḥûaut 'miserable, perplexed'; the same group "
        "at line 115 is 'stench', said of the wine, and Moldenke wonders whether the two are one word. It is taken so: "
        "ḥwꜣ 'be foul, rot', said of the heart, 'sick at heart' (?). r iqr sp-sn 'very much, (twice)' as at line 81: "
        "the ring with two strokes is the sign 'twice' (sp sn), which Moldenke reads as iqr said again (ȧqer ȧqer). "
        "m-sꜣ 'because of' (owl, the sꜣ-sign, stroke), literally 'behind', Moldenke's em sa 'on account of'. nꜣ "
        "ḫrꜣwt 'the quarrels (?)', the infinitive as a noun. m-di·f 'with him' is written with t and w before ·f "
        "(Moldenke dutuf); they are not sounded here. m-mnt 'daily' as at line 95.")},
 {'w': 78, 'ln': 97,
  'l': "then · (he-was) · halting · for-himself",
  'i': "He stopped",
  'n': ("wn·in (in red) ḥr smn n·f 'then (he) halted': no subject is written between wn·in and ḥr; the chief of the "
        "washermen is meant. smn 'make stand, halt' (s, the draughtboard Y5 mn, n, and a classifier not identified, "
        "approximated by V13), the causative of mn 'stay'. n·f 'for himself', the reflexive dative, as qd n·f at line "
        "77. Moldenke takes n·f as bringing in the subject.")},
 {'w': 82, 'ln': 97,
  'l': "and-he · (was) · standing · on · desert(?) · opposite · the · lock · hair · which · (was) · in · the · water",
  'i': "and stood on the desert ground (?) opposite the lock of hair that was in the water.",
  'n': ("iw·f ḥr ꜥḥꜥ 'and he stood' (the pillar P6 ꜥḥꜥ, ꜥ, legs). ḥr ḫꜣst: the hill-country group read ḫꜣst "
        "'desert' at line 76 (N25, t, stroke); Moldenke reads set 'place' here. 'On the desert (ground)', the dry "
        "land above the water, is not sure. r-ꜥq 'opposite' (r; ꜥ with q; two strokes; the upright roll), Moldenke's "
        "er âq 'opposite, in the midst of'. tꜣ nbd šnty as at line 94, again without n. nty m pꜣ mw 'which (was) in "
        "the water': nty + an adverbial phrase; mw 'water' (the three ripples N35A).")},
 {'w': 95, 'ln': 98,
  'l': "and-he · (was) · causing · go-down · one(?) · and-one · (was) · bringing-it · to-him",
  'i': "He had someone go down (?), and it was brought to him,",
  'n': ("iw·f ḥr dit hꜣy·ṯi: dit 'cause' (the giving hand, t) + a verb. hꜣy 'go down' (h, ꜣ, two reeds y, an "
        "unsounded t, legs), the verb of line 71, is followed by the rope ṯ and a reed, the ending written in nfr·ṯi "
        "at line 13 and wꜥ·ṯi at line 80. After dit a verb with its own subject is wanted, so the ending is taken here "
        "as the impersonal 'one' (·tw) in that spelling: 'he caused one to go down', he sent someone into the water. "
        "This is not sure; Moldenke reads hait-tha as a feminine participle, 'plunging into the water'. iw·tw ḥr in·st "
        "n·f 'and one brought it to him', 'it was brought to him': ·tw again, the impersonal subject; in·st 'bring it' "
        "(the ring-stand W25 in, n, ·st 'it', the feminine nbd), as at line 92.")},
 {'w': 103, 'ln': 98,
  'l': "found · scent · sweet · to · excellence · twice",
  'i': "and a scent that was very sweet indeed was found.",
  'n': ("gm sty nḏm: gm 'find' (the ibis G28 gm, m, the upright roll) has no subject written; it is taken as a passive "
        "sḏm·f with sty as its subject, 'a sweet scent was found', as ḫdb tꜣy·f ḥmt 'his wife has been killed' at line "
        "81. It could also be 'he found' with the iw·f left out. nḏm 'sweet' (a cord approximated by M29 nḏm, m, the "
        "roll), as in nḏm ib at line 16. sty as at line 93; r iqr sp-sn as at line 96.")},
 {'w': 109, 'ln': 98,
  'l': "and-he · (was) · taking-it · to · Pharaoh · life · prosperity · health",
  'i': "And he took it to Pharaoh, life, prosperity, health.",
  'n': ("iw·f ḥr iṯꜣ·st 'he took it': iṯꜣ 'take, carry off' (reed, the duckling G47 ṯꜣ, ꜣ, a sign approximated by "
        "D40), the verb of line 86, with ·st 'it' (the lock). n 'to' (of a person) before pr-ꜥꜣ.")},
 {'w': 117, 'ln': 99, 'p': True,
  'l': "then-one · (was) · bringing · the · scribes · knowing · things · of · Pharaoh · life · prosperity · health",
  'i': "Then Pharaoh's learned scribes, life, prosperity, health, were fetched,",
  'n': ("wn·in·tw (in red) ḥr in 'then one fetched': wn·in with the impersonal ·tw (t, w) as its subject, which English "
        "gives as a passive. nꜣ is spelled with a second n, as at line 68. sšw 'scribes' (the scribe's kit Y3 sš, w, "
        "roll, strokes). rḫy ḫt 'knowers of things', learned men: rḫ 'know' (r, ḫ, two reeds y, roll, strokes) as a "
        "participle, Moldenke's rekhiu 'skilled, wise'; ḫt 'things' (ḫ, t, roll, strokes) as at line 78.")},
 {'w': 129, 'ln': 99,
  'l': "then-they · (were) · saying · to · Pharaoh · life · prosperity · health",
  'i': "and they said to Pharaoh, life, prosperity, health,",
  'n': ("wn·in·sn ḥr ḏd 'then they said': wn·in (in red) with the suffix ·sn 'they' (s, n, strokes) as subject. n 'to' "
        "pr-ꜥꜣ.")},
 {'w': 137, 'ln': 99,
  'l': "as-for · this · lock · hair · belonging-to · a · child · of · Pre-Harakhti",
  'i': "'This lock of hair belongs to a daughter of Pre-Harakhti,",
  'n': ("ir 'as for' (reed, r) puts tꜣy nbd šnty first as the topic. tꜣy 'this' (t, ꜣ, two strokes y), the Late "
        "Egyptian demonstrative, feminine with nbd. ns 'belonging to' (n; a hooked sign approximated by F20 ns; the "
        "bolt s; two strokes; roll), Moldenke's nesi: the old ny-sw 'it belongs to', standing first in a sentence "
        "without a verb, 'it belongs to …'. wꜥ šri 'a child' (the pool N37 š, r, reed, an unsounded chick w, the "
        "sparrow, and the seated woman): with the woman as classifier, a girl, a daughter; wꜥ is the indefinite article "
        "without n. Moldenke reads sherau 'small' with the feminine classifier. n pꜣ-Rꜥ-Ḥr-ꜣḫty 'of Pre-Harakhti': the "
        "name is printed as three groups (pꜣ; the sun with a seated god; the falcon, two horizon signs approximated by "
        "N27, and the god) and joined, spelled as at line 60.")},
 {'w': 148, 'ln': 100,
  'l': "and · water · of · god · every · (is) · in-her",
  'i': "and the fluid of every god is in her.",
  'n': ("iw mw n nṯr nb im·st: iw + noun subject + adverbial phrase, 'the water of every god (being) in her'. mw 'water' "
        "(the three ripples), here the fluid of procreation, the seed from which a child comes; Moldenke 'essence, "
        "matter'. nṯr nb 'every god' (the flag-pole as word-sign with the seated god; nb with its Late Egyptian t), "
        "which Moldenke again takes as one entry, 'divine essence'. im·st 'in her' (reed, owl, s, t). The words take "
        "up line 84, where every god was in her as Khnum made her.")},
 {'w': 154, 'ln': 100,
  'l': "and · it · (is) · as · greeting(?) · face-your · another · land",
  'i': "And it is a greeting (?) to you from another land.",
  'n': ("ḫr sw m … 'and it (is) as …': ḫr (Aa1, r) 'and so'; sw 'it' (the plant M23 sw, w), the dependent pronoun as "
        "subject of a sentence without a verb, here 'it, this (thing)'; m 'as'. nḏ ḥr·k: nḏ (the staff Aa27 nḏ, the "
        "cobra ḏ, then a small pot W24 and a bar, unsounded) and ḥr·k (the face ḥr with a stroke, r, ·k 'your'): nḏ ḥr "
        "'greet', literally 'ask after the face (of someone)', here as a noun, 'a greeting to you', a gift sent in "
        "greeting. The reading is doubtful: Moldenke's Glossary has nothing for this group at line 100, and the pot "
        "and bar are not explained. kṯi ḫꜣst 'another land': ky 'other' (basket k, an unsounded w, the kneeling man, "
        "the rope ṯ, reed), written with ṯ as kti at line 49 and feminine with ḫꜣst; Moldenke kuatha 'foreign, other'. "
        "'From' is not written: it is the greeting of another land.")},
 {'w': 161, 'ln': 100,
  'l': "cause · go · messengers · to · land · every · to · seek-her",
  'i': "Have messengers go to every foreign land to look for her,",
  'n': ("imi 'cause, let!' (reed, owl, the owl with an arm G20) is the imperative of rdi, as at line 12, with šmt 'go' "
        "(pool, owl, t, legs) as the verb it governs. wpwt 'messengers' (the horns F13 wp, p, w, t, crossed sticks, the "
        "bent leg D56, legs, strokes), Moldenke's ȧputu: the messenger, wpwty, the man of the wpwt 'errand', here with "
        "the y not written; the legs show the going. The word runs on past Moldenke's numeral 101. r ḫꜣst nb 'to every "
        "foreign land' (nb without t); r wḫꜣ·st 'to seek her' (w, the plant M12 ḫꜣ, ꜣ, ḫ, legs, ·st), the verb of "
        "line 72.")},
 {'w': 169, 'ln': 101,
  'l': "now · as-for · the · messenger · who · he-(is) · to · the · valley · the · cedar · cause · go · men · many · with · to · bring-her",
  'i': "and as for the messenger who is to go to the Valley of the Cedar, have many men go with him to fetch her.'",
  'n': ("ḫr ir 'now as for', the two groups of line 4 (Aa1, r; reed, r), here inside a speech, putting pꜣ wpwt first. "
        "pꜣ wpwt 'the messenger', singular, without the plural strokes. nty iw·f r tꜣ int pꜣ ꜥš 'who is to (go) to "
        "the Valley of the Cedar': nty + iw·f r, the Third Future, with only the goal after r (or r is 'to' and the "
        "verb of going is understood). tꜣ int pꜣ ꜥš as at line 75. imi šmt rmṯ qnw ḥnꜥ 'let many men go with (him)': "
        "rmṯ 'people, men' (r, the rope ṯ, the kneeling man and the seated woman, strokes), the m not written, as at "
        "line 31; qnw 'many' as at line 75, with a dashed verse point after it; ḥnꜥ 'with' (V28 ḥ, n, ꜥ) has no "
        "suffix, though the sense wants 'with him'. r int·st 'to fetch her': the infinitive int (ring-stand, n, t, an "
        "unsounded w) with ·st, Moldenke's antu 'to be brought'. The scribes' advice ends here.")},
 {'w': 187, 'ln': 102,
  'l': "then · said · majesty-his · life · prosperity · health · good · to · excellence · twice · the · (thing)-said · to-us",
  'i': "Then his majesty, life, prosperity, health, said, 'What has been said to us is very good indeed.'",
  'n': ("ꜥḥꜥ·n ḏd ḥm·f 'then his majesty said': ꜥḥꜥ·n (the pillar P6 ꜥḥꜥ, ꜥ, n) + a sḏm·f with its noun subject, "
        "the old narrative 'then', as at line 90. ḥm·f 'his majesty' (a club U36 ḥm, a stroke, the seated king, ·f), "
        "the usual way of naming the king. nfr r iqr sp-sn pꜣ i.ḏd n·n: a sentence with the adjective first, as nfr pꜣ "
        "smw at line 9, 'very good indeed is that which was said to us'. pꜣ i.ḏd 'that which was said' (the article; "
        "i.ḏd, the relative form with the prothetic reed and the man with hand to mouth, as at line 14). n·n 'to us' "
        "(n; n and strokes), the king speaking for himself and his court (?); Moldenke 'by us'.")},
 {'w': 200, 'ln': 102,
  'l': "and-one · (was) · causing · hasten(?)",
  'i': "And they were sent off (?).",
  'n': ("iw·tw ḥr dit ḥn 'and one caused (them) to hasten (?)', the messengers being sent on their way. ḥn (V28 ḥ, the "
        "plant M2 ḥn, n, the pot W24 read n, w, the bent leg and the legs), spelled as at line 20 and marked doubtful "
        "there; Moldenke hennu 'to go; to dismiss'.")},
 {'w': 204, 'ln': 102, 'p': True,
  'l': "now · as-for · after · days · many · after · this",
  'i': "Now, many days after this,",
  'n': ("In red, the paragraph opening of lines 75, 76 and 89: ḫr ir m-ḫt hrw qnw ḥr-sꜣ nn 'now, after many days after "
        "this', with the dashed verse points after hrw and qnw. Line 103 begins with qnw.")},
 {'w': 211, 'ln': 103,
  'l': "and · the · men · who-went · to · foreign-land · (were) · coming · to · tell · report · to · majesty-his · life · prosperity · health",
  'i': "the men who had gone to the foreign lands came to give a report to his majesty, life, prosperity, health,",
  'n': ("iw + noun subject + ḥr + infinitive. nꜣ rmṯ i.šmt 'the men who went': i.šmt, the participle of šm with the "
        "prothetic reed and the man with hand to mouth, as i.šm at line 21, here with its t. r ḫꜣst, without the "
        "article, 'to foreign land', abroad. iit 'come' (the reed with legs M18 ii, two reeds, t, legs) as at line 62. "
        "r ḏd smi 'to tell a report': r + the infinitive ḏd, with smi 'report, news' (s, the jug W19 mi, two reeds, the "
        "man with hand to mouth), the word of line 28, as its object. n ḥm·f 'to his majesty'.")},
 {'w': 227, 'ln': 103,
  'l': "but · not · came · the · (ones-who)-went · to · the · valley · the · cedar",
  'i': "but those who had gone to the Valley of the Cedar did not come,",
  'n': ("iw bw iit nꜣ šmt: bw (b, w), the negative of line 69, here before a sḏm·f of the past, 'did not come', with the "
        "noun subject after the verb. nꜣ šmt 'those who went': the plural article before the participle (pool, owl, t, "
        "legs), here without the prothetic reed of line 103. Line 104 begins with nꜣ.")},
 {'w': 237, 'ln': 104,
  'l': "for · killed · them · Bata",
  'i': "for Bata had killed them,",
  'n': ("iw ḫdb sn Bꜣtꜣ 'Bata having killed them': iw + a sḏm·f, a circumstance. ḫdb 'kill' (the spiked-ball sign "
        "approximated by Aa1, d, b, an unsounded w, the knife and the arm) as at line 81. It is printed in one group "
        "with s, n and strokes, which Moldenke reads as the suffix 'their' (khadbu-sen); the group is divided here, "
        "since sn is the dependent pronoun 'them', the object, standing before the noun subject Bꜣtꜣ, as gm sw ky at "
        "line 88. Bꜣtꜣ is spelled as at line 1.")},
 {'w': 240, 'ln': 104,
  'l': "and-he · leaving · one · of-them · to · tell · report · to · majesty-his · life · prosperity · health",
  'i': "but he spared one of them to bring the news to his majesty, life, prosperity, health.",
  'n': ("iw·f wꜣḥ: iw (reed, the chick G43 w) with ·f + an infinitive without ḥr. wꜣḥ 'set down, leave' (the swab V29 "
        "wꜣḥ, ḥ, the upright roll), as at line 93, here 'leave (alive), spare'; Moldenke 'sparing'. wꜥ im·sn 'one of "
        "them' as at line 79. r ḏd smi as at line 103, smi here with plural strokes (Moldenke's plural semȧiu, 'news').")},
]
