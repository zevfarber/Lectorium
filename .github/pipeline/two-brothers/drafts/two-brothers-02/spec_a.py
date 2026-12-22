"""Drafter's decisions, Moldenke lines 20-30 (established words w0-w202). Words not listed here use gen.COMMON."""

TITLE_EN = "The Tale of the Two Brothers — The wife's proposition and her false accusation"
PART = "The wife's proposition and her false accusation (papyrus pages 3–4)"
ABOUT = ("Bata, sent home for seed, finds his elder brother's wife at her hair; she sends him to the storehouse, and he "
         "comes out carrying five sacks of grain. Struck by his strength, she takes hold of him and asks him to lie with "
         "her, promising him fine clothes; he refuses in a rage — she is like a mother to him and her husband like a "
         "father — promises to tell no one, and goes back to the field. That evening, afraid, she makes herself look like "
         "a woman who has been beaten, and when Anubis comes home she lies in the dark and tells him that no one has "
         "spoken with her but his younger brother. Papyrus pages 3–4 and the first words of page 5 (Moldenke's lines 20–41).")

NUM2 = {'reading': 'snwy', 'say': 'senui', 'roles': 'n:snwy', 'morph': 'sn:0', 'num': 2}

WORDS = {
    5: ('di·t', 'dit', 'p:di s:·t', 'rdi:0 ·t:1'),
    7: ('prt', 'peret', 'p:pr c:r p:t d d d', 'prt:0..5'),
    8: ('ḥn', 'hen', 'c:ḥ p:ḥn c:n c:n d d d d', 'ḥn:0..7'),
    12: ('pꜣ-wn', 'pa-wen', 'p:pꜣ c:ꜣ p:wn c:n', 'pꜣ:0..1 wnn:2..3'),
    14: ('pꜣy·i', 'payi', 'p:pꜣ c:ꜣ p:y p:y s:·i', 'pꜣy:0..3 ·i:4'),
    17: ('sin', 'sin', 'p:s c:i p:in c:n c:n d d d', 'sin:0..7'),
    19: ('m', 'em', 'p:m', 'imi:0'),
    21: ('wḏfꜣ', 'wedjfa', 'p:w p:ḏ p:f p:ꜣ d d', 'wḏfꜣ:0..5'),
    26: ('i.šm', 'ishem', 'p:i d p:šm c:m d d', 'šm:0..5'),
    27: ('i.wn', 'iwen', 'p:i d p:wn c:n d d', 'wn:0..5'),
    29: ('mḫr', 'mekher', 'p:m p:ḫr c:r d d d', 'mḫr:0..5'),
    30: ('mtw·k', 'metuk', 'p:m p:t p:w s:·k', 'mtw:0..2 ·k:3'),
    36: ('ib·k', 'ibek', 'l:ib d s:·k', 'ib:0..1 ·k:2'),
    37: ('m', 'em', 'p:m', 'imi:0'),
    39: ('ḫꜣꜥ', 'khaa', 'p:ḫꜣ c:ꜣ p:ꜥ d', 'ḫꜣꜥ:0..3'),
    40: ('tꜣy·i', 'tayi', 'p:t p:ꜣ p:y p:y s:·i', 'pꜣy:0..3 ·i:4'),
    41: ('nši', 'neshi', 'p:n p:š p:i d d', 'nši:0..4'),
    43: ('wꜣt', 'wat', 'l:wꜣt c:t d', 'wꜣt:0..2'),
    46: ('ꜥḏd', 'adjed', 'p:ꜥ p:ḏ p:d d d d p:n d', 'ꜥḏd:0..7'),
    48: ('ꜥq', 'aq', 'p:ꜥq c:q d', 'ꜥq:0..2'),
    56: ('ḥnw', 'henu', 'c:ḥ p:ḥn c:n c:nw c:w d', 'ḥnw:0..5'),
    58: ('iw', 'iu', 'p:i p:w', 'iw:0..1'),
    59: ('ib·f', 'ibef', 'l:ib d s:·f', 'ib:0..1 ·f:2'),
    61: ('iṯꜣ', 'itja', 'p:i p:ṯꜣ c:ꜣ d', 'iṯi:0..3'),
    63: ('qnw', 'qenu', 'p:q p:n c:nw c:w d d', 'qnw:0..5'),
    66: ('ꜣtp·f', 'atepef', 'p:ꜣ p:t p:p d s:·f', 'ꜣtp:0..3 ·f:4'),
    72: ('pr', 'per', 'p:pr c:r d', 'pri:0..2'),
    73: ('ḫr·sn', 'khersen', 'p:ḫr c:r d d s:·s s:n d', 'ḫr:0..3 ·sn:4..6'),
    77: ('iḫ', 'ikh', 'p:i p:ḫ d', 'iḫ:0..2'),
    78: ('šꜣw', 'shau', 'p:šꜣ c:ꜣ p:w d', 'šꜣw:0..3'),
    81: ('rmn·k', 'remenek', 'p:r p:mn c:n d d d d s:·k', 'rmn:0..6 ·k:7'),
    87: {'reading': 'ḫmt', 'say': 'khemet', 'roles': 'n:ḫmt', 'morph': 'ḫmt:0', 'num': 3},
    90: NUM2,
    91: ('dmḏ', 'demedj', 'l:dmḏ', 'dmḏ:0'),
    92: {'reading': 'diw', 'say': 'diu', 'roles': 'n:diw', 'morph': 'diw:0', 'num': 5},
    93: ('ẖꜣr', 'khar', 'l:ẖꜣr d', 'ẖꜣr:0..1'),
    96: ('rmn·i', 'remeni', 'p:r p:mn c:n d d d d s:·k', 'rmn:0..6 ·i:7'),
    97: ('i.n·f', 'inef', 'p:i d p:n s:·f', 'in:0..2 ·f:3'),
    103: ('mdt', 'medet', 'p:md c:d p:t d d', 'mdt:0..4'),
    104: ('m-di·f', 'em-dief', 'p:m p:di s:·f', 'm-di:0..1 ·f:2'),
    107: ('wn', 'wen', 'p:wn c:n', 'wnn:0..1'),
    108: ('pḥty', 'pehti', 'p:pḥ p:t p:t p:y d', 'pḥty:0..4'),
    110: ('im·k', 'imek', 'p:i p:m s:·k', 'm:0..1 ·k:2'),
    112: ('tw·i', 'tui', 'p:t p:w s:·i', 'tw:0..1 ·i:2'),
    114: ('ptr', 'peter', 'p:p p:t p:r d d d', 'ptr:0..5'),
    115: ('nꜣy·k', 'nayek', 'p:n p:ꜣ p:y p:y d s:·k', 'pꜣy:0..4 ·k:5'),
    116: ('ṯnrw', 'tjeneru', 'p:ṯ p:n p:r d d', 'ṯnr:0..4'),
    119: ('iw', 'iu', 'p:i p:w', 'iw:0..1'),
    120: ('ib·st', 'ibset', 'l:ib d s:·s s:t', 'ib:0..1 ·st:2..3'),
    121: ('rḫ·f', 'rekhef', 'p:r p:ḫ d s:·f', 'rḫ:0..2 ·f:3'),
    123: ('rḫ·st', 'rekhset', 'p:r p:ḫ d s:·z c:s s:t', 'rḫ:0..2 ·st:3..5'),
    125: ('ṯnrw·f', 'tjeneruf', 'p:ṯ p:n p:r d d s:·f', 'ṯnr:0..4 ·f:5'),
    131: ('im·f', 'imef', 'p:i p:m s:·f', 'm:0..1 ·f:2'),
    135: ('mi', 'mi', 'p:m p:i d d', 'mi:0..3'),
    136: ('iri·n', 'irien', 'p:ir p:i c:i s:·n d', 'ir:0..2 ·n:3..4'),
    137: ('n·n', 'nen', 'p:n s:·n d', 'n:0 ·n:1..2'),
    138: ('wnwt', 'wenut', 'p:wn c:n c:nw p:t d d d', 'wnwt:0..6'),
    139: ('sḏr', 'sedjer', 'p:s p:ḏr c:r d d d', 'sḏr:0..5'),
    140: ('ꜣḫ', 'akh', 'p:ꜣḫ c:ḫ d', 'ꜣḫ:0..2'),
    143: ('n·i', 'ni', 'p:n s:·i', 'n:0 ·i:1'),
    144: ('kꜣ', 'ka', 'p:k p:ꜣ d', 'kꜣ:0..2'),
    145: ('iri·i', 'irii', 'p:ir p:i c:i s:·i', 'ir:0..2 ·i:3'),
    147: NUM2,
    149: ('ḥbsw', 'hebesu', 'p:ḥ p:b p:s p:w d d', 'ḥbs:0..5'),
    150: ('nfrw', 'neferu', 'p:nfr c:f c:r p:w d d', 'nfr:0..5'),
    153: ('ꜥḏd', 'adjed', 'p:ꜥ p:ḏ p:d d d d', 'ꜥḏd:0..5'),
    155: ('ḫpr', 'kheper', 'p:ḫpr c:r d', 'ḫpr:0..2'),
    156: ('mi', 'mi', 'p:mi', 'mi:0'),
    157: ('ꜣby', 'abi', 'p:i p:ꜣb c:b d d d', 'ꜣby:0..5'),
    158: ('šmꜥ', 'shema', 'p:šmꜥ c:ꜥ d d d d', 'šmꜥ:0..5'),
    160: ('qnd', 'qened', 'p:q p:n p:d d d d d', 'qnd:0..6'),
    165: ('bin', 'bin', 'p:b p:i p:n d', 'bin:0..3'),
    170: ('snd', 'sened', 'p:s p:n p:d d d d', 'snḏ:0..5'),
    175: ('mdt', 'medet', 'p:d p:t d d', 'mdt:0..3'),
    176: ('m-di·st', 'em-diset', 'p:m p:di s:·z c:s s:t', 'm-di:0..1 ·st:2..4'),
    186: ('mwt', 'mut', 'p:mwt p:r c:t d', 'mwt:0..3'),
    188: ('pꜣy·t', 'payet', 'p:pꜣ c:ꜣ p:y p:y s:·t', 'pꜣy:0..3 ·t:4'),
    189: ('hꜣy', 'hay', 'p:h p:ꜣ p:y p:y d d', 'hꜣy:0..5'),
    194: ('itf', 'itef', 'p:i p:t p:f d', 'itf:0..3'),
    198: ('r·i', 'eri', 'p:r s:·i', 'r:0 ·i:1'),
    201: ('sḫpr·i', 'sekheperi', 'p:s p:ḫpr c:r d s:·i', 'sḫpr:0..3 ·i:4'),
}

# Restored glyphs (positions within the established word) where Moldenke's brackets cover only part of it.
RESTORED = {8: [5, 6], 81: [3, 5, 6, 7], 93: [0], 104: [1, 2], 150: [3], 167: [3]}

# Joins and splits: first established index -> list of (sources, spec). Sources are (est index, sign lo, sign hi).
GROUPS = {
    105: [([(105, 0, 1), (106, 0, 2)], {'reading': 'm-ḏd', 'say': 'em-djed', 'roles': 'p:m p:ḏ p:d', 'morph': 'm-ḏd:0..2', 'q': '0-1:2'})],
    117: [([(117, 0, 1), (118, 0, 4)], {'reading': 'm-mnt', 'say': 'em-menet', 'roles': 'p:m p:mn c:n p:t d', 'morph': 'm:0 mnt:1..4', 'q': '0-1:2:3-4'})],
    172: [([(172, 0, 4)], {'reading': 'iqr', 'say': 'iqer', 'roles': 'p:i p:q p:r d', 'morph': 'iqr:0..3', 'q': '0-1:2:3'}),
          ([(172, 4, 6)], {'reading': 'sp-sn', 'say': 'sep-sen', 'roles': 'l:sp n:sn', 'morph': 'sp:0 sn:1', 'q': '0:1'})],
    177: [([(177, 0, 1), (178, 0, 2)], {'reading': 'm-ḏd', 'say': 'em-djed', 'roles': 'p:m p:ḏ p:d', 'morph': 'm-ḏd:0..2', 'q': '0-1:2'})],
    180: [([(180, 0, 1), (181, 0, 3)], {'reading': 'mk', 'say': 'mek', 'roles': 'p:m d p:k d', 'morph': 'mk:0..3', 'q': '0-1:2:3'}),
          ([(181, 3, 6)], {'reading': 'tw·t', 'say': 'tut', 'roles': 'p:t p:w s:·t', 'morph': 'tw:0..1 ·t:2', 'q': '0:1-2'})],
    199: [([(199, 0, 1), (200, 0, 4)], {'reading': 'mntf', 'say': 'mentef', 'roles': 'p:m p:n p:t d p:f', 'morph': 'mntf:0..4', 'q': '0-1:2*3:4'})],
}

UNITS = [
 {'w': 0, 'ln': 20, 'p': True,
  'l': "then-he · (was) · saying · to-her · stand-up · give-you · to-me · seed · hasten · for-me · to · field",
  'i': "Then he said to her, 'Get up and give me seed, so that I can hurry off to the field,",
  'n': ("The scene runs on from the end of part 01, where the younger brother has found his elder brother's wife sitting "
        "plaiting her hair; Moldenke's margin marks papyrus page III after the first three words. wn·in·f ḥr ḏd n·st 'then he "
        "said to her' is in red: the narrative wn·in + ḥr + infinitive, as at line 18. n·st 'to her' is the preposition n with "
        "·st, the Late Egyptian writing of the suffix ·s 'she, her', here spelled with the bolt, s and t. ꜥḥꜥ 'stand up!' "
        "(the mast P6 ꜥḥꜥ with ꜥ and the legs). di·t n·i prt 'give me seed': di 'give' (the giving hand) with ·t 'you', the "
        "feminine suffix, written with the seated woman alone (Moldenke reads it t); a sḏm·f 'may you give' used as a polite "
        "command. prt 'seed-grain' as at line 14. ḥn n·i r sḫt: ḥn 'hasten' is spelled as in ḥn·k at line 19 (here with "
        "strokes; the bent leg and the legs are restored). n·i 'for me' after a verb of motion is the reflexive dative "
        "Late Egyptian likes ('hurry myself off'); no subject is written, and the clause is read as Bata's purpose. Moldenke "
        "instead takes n·i as the subject ('I run'). The construction is not certain.")},
 {'w': 12, 'ln': 21,
  'l': "because · did · my · brother · say · hurry · to-me · do-not · cause · delay",
  'i': "for my brother has said, \"Hurry back to me (?); do not let there be any delay.\"'",
  'n': ("pꜣ wn 'because', the conjunction of line 13, here printed as one group. i.ir pꜣy·i sn ḏd: the auxiliary iri 'do' in "
        "its form i.ir (reed, man with hand to mouth, the eye ir, r), then the subject, then the verb: Late Egyptian's way of "
        "putting the weight on what comes after the verb ('it is … that my brother said'). pꜣy·i 'my' (the possessive article "
        "with ·i, the seated man). ḏd is restored by Moldenke. The quoted words are the elder brother's: sin 'hurry' (s, a reed, "
        "the fish K1 in, n, the pot nw, a silent w, the bent leg and the legs), and n·i 'to me' then means 'back to me'. "
        "Moldenke also allows '\"run!\" (he said) to me'; the order of the words leaves both open. m dit wḏfꜣ 'do not let there "
        "be delay': m (the owl alone) is the negative imperative 'do not!' (its fuller Late Egyptian form m-ir stands at line "
        "31), followed by dit 'cause, let' (the giving hand, two reeds, t, the roll). wḏfꜣ 'delay' (w, ḏ, f, ꜣ, a duck "
        "approximated by G39, an upright roll) is spelled much as in the Book of the Dead. A dashed verse point follows it.")},
 {'w': 22, 'ln': 21,
  'l': "then-she · (was) · saying · to-him · go · open · the · storehouse · and-you-shall · bring · for-yourself · the · which · in · heart-your",
  'i': "Then she said to him, 'Go and open the storehouse, and bring for yourself whatever is in your heart.",
  'n': ("wn·in·st 'then she', in red and restored by Moldenke. i.šm 'go!' and i.wn 'open!' are imperatives with the "
        "prothetic i. (reed and man with hand to mouth) that Late Egyptian sets before short verb forms. šm is N40 šm with m; "
        "the t and the legs after it belong to the usual spelling of the verb and are not sounded in the command. wn 'open' is "
        "the hare E34 wn with n, a door O31 and an arm approximated by D40 as classifiers. pꜣ mḫr 'the storehouse, granary': "
        "the owl with the arm (G20, used for m in Late Egyptian group writing), the butcher's block T28 ḫr with r, and a reed "
        "and t that are not sounded, with the house as classifier. mtw·k in 'and you shall bring': the conjunctive carries on "
        "the commands; in 'bring' is the ring-stand sign approximated by W25, with n. n·k 'for yourself', the reflexive "
        "dative. pꜣ nty m ib·k 'that which is in your heart': pꜣ nty 'that which', ib 'heart' (the heart-jar with its stroke) "
        "with ·k.")},
 {'w': 37, 'ln': 22,
  'l': "do-not · cause · leave · my · hair · on · way",
  'i': "Do not make me leave my hair half done (?).'",
  'n': ("m dit again, the negative imperative with dit 'cause' (the m is restored). ḫꜣꜥ 'leave, abandon' (M12 ḫꜣ, ꜣ, ꜥ, the "
        "legs). tꜣy·i 'my' is the feminine possessive article with ·i written by the seated woman, because a woman is "
        "speaking. nši (n, š, a reed, a silent w and the lock of hair D3) is a word for the hair or the tress she is plaiting; "
        "Moldenke reads it nešȧu 'hair'; the reading is not sure. ḥr wꜣt 'on the way': N31, the road with shrubs, with t and "
        "stroke; the sign is also read mṯn 'road' and ḥr, and Moldenke hesitates between them. 'Do not make (me) leave my hair "
        "on the way' seems to mean: do not make me break off my plaiting in the middle — fetch the seed yourself. No 'me' is "
        "written after dit.")},
 {'w': 44, 'ln': 22,
  'l': "then · the · youth · (was) · entering · into · his · stable",
  'i': "Then the youth went into his stable,",
  'n': ("wn·in pꜣ ꜥḏd ḥr ꜥq 'then the youth entered', in red. ꜥḏd 'youth, young man' (the arm ꜥ, the cobra ḏ, the hand d, a "
        "silent w, the child A17 and the sparrow): Bata is called by what he is. After the sparrow Moldenke prints n and a "
        "seated man, which give no sound the word allows; he calls them a scribe's mistake, 'strange and inexplicable', and "
        "they are left unread here (the same word at line 28 lacks them). ꜥq 'enter' (a bird approximated by G35 ꜥq, q, the "
        "legs) with r 'into'. ihꜣy 'stable, cattle-shed' as at line 7: she told him to open the storehouse, and he goes into "
        "'his stable'; the text does not say how the two places are related. A dashed verse point follows ihꜣy.")},
 {'w': 52, 'ln': 23,
  'l': "and-he · bringing · one · of · jar · big · while · heart-his · to · take · seed · much",
  'i': "and he brought out a big jar, for he meant to take a great deal of seed.",
  'n': ("iw·f in 'and he brought': iw + subject + infinitive, here without ḥr, as Late Egyptian often has it (line 8). wꜥ n "
        "ḥnw ꜥꜣ 'a big jar': wꜥ 'one' + the genitive n + noun is the Late Egyptian indefinite article 'a'. ḥnw 'jar, vessel' "
        "(ḥ, the plant M2 ḥn, n, the pot nw, w, the jar W22). iw ib·f r iṯꜣ prt qnw 'his heart being set on taking much "
        "seed': iw + noun + r + infinitive is the shape of the Third Future ('his heart was going to take'), that is, he "
        "intended to take. iṯꜣ 'take' as at line 10; qnw 'much, many' (q, n, nw, w, crossed strokes, roll), with a verse "
        "point after it.")},
 {'w': 64, 'ln': 23,
  'l': "and-he · (was) · loading-himself · with · barley · emmer · and-he · (was) · coming-out · with-them",
  'i': "He loaded himself with barley and emmer and came out carrying them.",
  'n': ("iw·f ḥr ꜣtp·f 'and he loaded himself': ꜣtp 'load' (ꜣ, t, p, the man with a load on his head) with ·f as its "
        "object. m it bdt 'with barley, emmer', two nouns side by side with no 'and': it is the grain sign approximated by U9 "
        "with strokes; bdt is the sign M34 bd with t, two strokes and the grain sign. iw·f ḥr pr 'and he came out' (the house "
        "pr, r, the legs). ḫr·sn 'with them, carrying them': the preposition ḫr (the butcher's block, r, strokes, roll) with "
        "·sn 'them'.")},
 {'w': 74, 'ln': 24,
  'l': "then-she · saying · to-him · what · weight · which · on · shoulder-your",
  'i': "Then she said to him, 'What is the weight that is on your shoulder?'",
  'n': ("wn·in·st ḏd n·f, in red and restored by Moldenke; this time no ḥr stands before the infinitive. iḫ 'what?' (reed, "
        "the sign ḫ printed stippled, an upright roll; restored). šꜣw 'amount, weight' (the pool M8 šꜣ, ꜣ, w, roll). nty ḥr "
        "rmn·k 'which (is) on your shoulder': rmn 'shoulder' (r, the gaming board mn, n, the arm D41, an unsounded t and "
        "stroke, and the shoulder-and-arm F51) with ·k; the arm, the stroke, F51 and the k are inside Moldenke's brackets.")},
 {'w': 82, 'ln': 24,
  'l': "then-he · saying · to-her · emmer · sacks · three · barley · sacks · two · total · five · sacks · which · on · shoulder-my · said-he · (was) · saying · to-her",
  'i': "And he said to her, 'Three sacks of emmer and two sacks of barley — five sacks in all are on my shoulder,' so he said, speaking to her.",
  'n': ("The papyrus writes rmn·k 'your shoulder' in his answer; read rmn·i 'my shoulder' (Moldenke too calls the k a "
        "mistake for 'my'): he repeats her question's words, but the sacks are on his own shoulder. wn·in·f ḏd n·st, in red "
        "(restored). The answer is set out like an account: bdt ẖꜣr 3 'emmer, sacks: 3', it ẖꜣr 2 'barley, sacks: 2', dmḏ 5 "
        "ẖꜣr 'total: 5 sacks'. V19, the hobble or sack sign, is read ẖꜣr 'sack', the large measure of grain (said khar); "
        "Moldenke reads ḥtp 'measure, bushel'. The last V19 is damaged and restored. The numerals 3 and 5 and dmḏ 'total' (the "
        "sign S23 dmḏ) are written in red, as scribes wrote figures and totals in accounts; the 2 is black. The numbers stand "
        "after what they count. i.n·f ḥr ḏd n·st 'so he said, speaking to her': i.n·f 'said he' after the quotation, as at "
        "line 14, here with ḥr before ḏd.")},
 {'w': 101, 'ln': 25,
  'l': "then-she · (was) · speaking · with-him · saying · there-is · strength · great · in-you",
  'i': "Then she spoke with him, saying, 'There is great strength in you,",
  'n': ("wn·in·st ḥr mdt m-di·f m-ḏd 'then she spoke with him, saying' (wn·in·st in red and restored). The first sign of "
        "mdt is coded as the cobra I10 (ḏ), from Moldenke's reading ḏd, but it is described as a tall narrow tapering loop, "
        "like the staff S43 md that begins the same group at line 40 (mdt m-di 'speak with'); it is read md here, and the "
        "group md, d, t, stroke, man with hand to mouth is mdt, the Late Egyptian infinitive of mdw 'speak'. A dashed verse "
        "point follows it. m-di·f 'with him' (the hand and f restored). m-ḏd 'saying' is printed as two groups, m and ḏd, and "
        "is joined here into one word, as at line 18. wn pḥty ꜥꜣ im·k 'there is great strength in you': wn 'there is'; "
        "pḥty 'strength' (the hindquarters F22 pḥ, t, a second t that Moldenke takes for a slip, two strokes for y, the man "
        "striking); ꜥꜣ 'great' (restored); im·k 'in you', the preposition m in the form it takes before a suffix (reed, owl, "
        "·k).")},
 {'w': 111, 'ln': 26,
  'l': "for · I · (am) · seeing · your · strengths · daily",
  'i': "and I see your strong deeds every day.'",
  'n': ("ḫr 'for, and' at the head of the clause. tw·i ḥr ptr 'I see': the First Present with the Late Egyptian pronoun "
        "tw·i 'I' (t, w and the seated woman for ·i, because a woman speaks) + ḥr + infinitive. ptr 'see, look at' (p, t, r, "
        "then an unsounded reed, a thin curved stick coded M4 as Moldenke's type shows it, and the eye as classifier). nꜣy·k "
        "ṯnrw 'your strengths': nꜣy·k the plural possessive article 'your'; ṯnr 'strong; strength' (the rope V13 ṯ, n, r, four "
        "short strokes, the man striking), in the plural his deeds of strength. m-mnt 'daily' is printed as two groups and "
        "joined here into one word, as at line 8; the m is restored.")},
 {'w': 119, 'ln': 26,
  'l': "and · heart-her · knew · him · in · knowing-her · of · strength-his",
  'i': "Her heart had come to know him, as she came to know his strength (?).",
  'n': ("iw ib·st rḫ·f 'her heart knew him': iw + noun + the verb rḫ 'know' (r, the sign ḫ, roll) with ·f as its object; "
        "ib·st 'her heart' (·st written s, t). Moldenke gives rḫ here the sense 'fall in love with'; the Egyptian says 'knew'. "
        "m rḫ·st n ṯnrw·f 'in her knowing of his strength': m + the infinitive rḫ with ·st as its subject, and the genitive n "
        "before what is known. The construction is not sure, and rḫ·st and ṯnrw·f are wholly Moldenke's restoration of a "
        "damaged place.")},
 {'w': 126, 'ln': 26,
  'l': "then-she · (was) · standing-up · and-she · seizing · of-him · and-she · saying · to-him · come · let-us-make · for-us · hour · lying-down",
  'i': "Then she stood up and took hold of him, and she said to him, 'Come, let us spend an hour lying down together.",
  'n': ("wn·in·st ḥr ꜥḥꜥ 'then she stood up' (wn·in·st in red; ꜥḥꜥ restored). iw·st mḥ im·f 'and she took hold of him': mḥ "
        "'seize, grasp' (the sign V22 mḥ with the roll) with the preposition m, im·f 'of him'; Moldenke reads mḥ im·f 'she was "
        "enamoured of him', but mḥ m is 'take hold of'. mi 'come!' (the owl with the arm for m, a reed, strokes, the legs; the "
        "spelling the Book of the Dead also has). iri·n n·n wnwt sḏr 'let us make for ourselves an hour of lying down': iri·n "
        "'let us make' (the eye ir with two reeds and ·n 'we' with strokes), a sḏm·f used as a wish; n·n 'for ourselves'; "
        "wnwt 'hour' (wn, n, nw, t, the star and the sun; restored); sḏr 'lie down, sleep' as at line 7, with t and w not "
        "sounded. It is a plain proposal to go to bed with her. Moldenke takes the w of sḏr as the suffix 'we'. A dashed verse "
        "point follows sḏr.")},
 {'w': 140, 'ln': 27,
  'l': "good · for-you · this · for-me(?) · then · I-will-make · for-you · two · of · garments · fine",
  'i': "It will be good for you (?): I will make you two fine garments.'",
  'n': ("ꜣḫ n·k 'it is useful, good for you': ꜣḫ (the crested ibis G25 ꜣḫ, ḫ, roll), the verb 'be useful, profitable'; "
        "Moldenke reads ḫw 'favour'. pꜣy n·i 'this … for me', with pꜣy the demonstrative 'this' (G40, G1, two strokes) and n·i "
        "(n over the seated woman), is Moldenke's restoration and hard to place — perhaps 'this (will be) good for you, and for "
        "me' — and the English leaves it out. kꜣ 'then' (k, ꜣ, man with hand to mouth) brings in what will follow: kꜣ iri·i "
        "n·k 'then I will make for you' (iri·i with ·i the seated woman; both restored, with n·k). 2 n ḥbsw nfrw 'two fine "
        "garments': numeral + n + noun is how Late Egyptian counts (the n is restored); ḥbsw 'clothes' as at line 2, nfrw 'fine' with plural "
        "strokes (the w restored). The 2 is said as the number word.")},
 {'w': 151, 'ln': 28,
  'l': "then · the · youth · (was) · becoming · like · leopard · southern · in · rage · great · because-of · the · speech · bad · which-had-said · she · to-him",
  'i': "Then the youth became like a leopard of the South, in a great rage at the wicked words she had said to him,",
  'n': ("wn·in pꜣ ꜥḏd ḥr ḫpr 'then the youth became' (wn·in in red; ḫpr restored), with ꜥḏd spelled this time without the "
        "unexplained n and man of line 22. mi 'like' (W19 alone, restored). ꜣby 'leopard' (U23, Moldenke's ꜣb sign, b, a "
        "silent w, the hide and stroke); the reed before it gives no sound the word allows. šmꜥ 'of the South, Upper Egyptian' "
        "(the plant M26 šmꜥ with ꜥ, an unsounded t and stroke, and the hide and stroke again, which Moldenke thinks were carried "
        "over from ꜣby). Dashed verse points follow both words. m qnd ꜥꜣ 'in great rage': qnd 'be angry; anger' (q, n, d, "
        "unsounded t and stroke, the man striking and a striding Seth-headed figure approximated by C7, the sign of violence "
        "and rage; ꜥꜣ restored). ḥr pꜣ smi bin 'because of the evil speech': smi 'report, speech' (s, the jug mi, two reeds, "
        "man with hand to mouth), bin 'bad' (b, i, n, the sparrow). i.ḏd n·st n·f 'which she had said to him': the relative "
        "form i.ḏd; the n before ·st looks like the n of the old sḏm·n·f ('which she had said'), and Moldenke likewise takes "
        "it as bringing in the subject. The t of ·st is restored.")},
 {'w': 169, 'ln': 29,
  'l': "and-she · afraid · to · excellence · twice",
  'i': "and she was afraid, exceedingly, exceedingly.",
  'n': ("iw·st snd 'she (was) afraid': iw + subject + snḏ 'fear' (s, n, d — Late Egyptian writes d for ḏ —, a silent w, a "
        "crouching bird or beast approximated by G54, the man with hand to mouth), probably the stative. A dashed verse point "
        "follows it. r iqr sp-sn 'to excellence, twice': 'exceedingly, exceedingly', as at line 11. Moldenke prints iqr and "
        "the doubling sign as one group; they are split here into two words. The hatched circle with two strokes is coded "
        "Aa1 in the established text; it is the sign sp (O50 in part 01, with Moldenke's repetition reading) and is read sp.")},
 {'w': 173, 'ln': 29,
  'l': "then-he · (was) · speaking · with-her · saying · for · behold · you · with-me · in · manner · of · mother",
  'i': "Then he spoke with her, saying, 'Look, you are like a mother to me,",
  'n': ("The papyrus writes dt; read mdt 'speak'. Moldenke notes that the scribe left out the first sign of the word (he "
        "reads it ḏdt); the same group with the staff md is written in full at line 40, and see line 25. wn·in·f ḥr mdt m-di·st "
        "m-ḏd 'then he spoke with her, saying' (wn·in·f in red; a dashed verse point after mdt; m-ḏd printed as two groups and "
        "joined here). ḫr 'for'. mk tw·t 'look, you': mk 'behold' (the owl m with an arm that belongs to the spelling and is not "
        "sounded, the basket k and the roll) and tw·t 'you' (t, w and the seated woman for ·t), the subject of a First Present. "
        "Moldenke prints the owl as one group and the rest as a second; the signs are divided here into mk and tw·t as the "
        "grammar requires. m-di·i m sḫr n mwt 'with me in the manner of a mother': m-di·i 'with me' (the hand with a kneeling "
        "man for ·i, approximated by A1), sḫr 'manner' and mwt 'mother' as in the opening of the tale (the r in mwt again "
        "gives no sound the word allows).")},
 {'w': 187, 'ln': 30,
  'l': "and · your · husband · with-me · in · manner · of · father",
  'i': "and your husband is like a father to me;",
  'n': ("pꜣy·t 'your' (the possessive article with ·t, the seated woman, Moldenke's t). hꜣy 'husband' (h, ꜣ, two reeds, a "
        "bar curling down into a loop that Moldenke calls the bḥ sign, coded D53 and approximate, and the roll). m-di·i m sḫr n "
        "itf 'with me in the manner of a father', as in the line before; itf 'father' (i, t, f, the seated man).")},
 {'w': 195, 'ln': 30,
  'l': "for · the · elder · than-me · he · made-grow · me",
  'i': "for the one older than I — it was he who brought me up.",
  'n': ("ḫr pꜣ ꜥꜣ r·i 'for the one older than me': pꜣ ꜥꜣ 'the great one, the elder', r·i 'than me' (r of comparison with ·i). "
        "It stands first as the topic, and the cleft sentence mntf sḫpr·i 'it is he who brought me up' follows. mntf 'he' is "
        "printed as two groups (m, ntf) and joined here into one word. sḫpr 'cause to grow, bring up' (the causative s + ḫpr: "
        "the scarab with r and a silent w) with the seated man as its object ·i 'me'; the whole word is Moldenke's "
        "restoration.")},
 {'w': 202, 'ln': 30,
  'l': "what · this · wrong · great · which-said · to-me",
  'i': "What is this great wrong that you have said to me?",
  'n': ("iḫ pꜣy bṯꜣ ꜥꜣ 'what is this great wrong?': iḫ 'what?' as at line 24; pꜣy 'this', the demonstrative (G40, G1 and two "
        "strokes), not the possessive article; btꜣ, for bṯꜣ 'wrong, crime', is spelled b, t and a pot approximated by U30 tꜣ, with ꜣ, a "
        "silent w, crossed strokes and the sparrow of bad things — Late Egyptian writes t for ṯ. i.ḏd n·i 'which was said to "
        "me': the relative form i.ḏd has no subject written, and the 'you' of the English is understood. i.ḏd runs across from "
        "papyrus page III to page IV.")},
]
