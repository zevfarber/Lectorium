"""Drafter's decisions, Moldenke lines 51-60 (established words w215-w400). Words not listed here use gen.COMMON
(with spec_a.COMMON_EXTRA)."""

NUM2 = {'reading': 'snwy', 'say': 'senui', 'roles': 'n:snwy', 'morph': 'sn:0', 'num': 2}

WORDS = {
    218: ('rdwy', 'redui', 'p:r p:d d d p:wy', 'rd:0..4'),
    230: ('nwy', 'nui', 'c:n p:nw c:w p:y p:y d', 'nwy:0..5'),
    235: ('wꜣḥ', 'wah', 'p:wꜣḥ c:ḥ d', 'wꜣḥ:0..2'),
    240: ('iwdnt', 'iudenet', 'p:iw c:w p:d p:n p:t d d', 'iwdnt:0..6'),
    245: ('sḫsḫ', 'sekhsekh', 'p:s p:ḫ p:s p:ḫ d d d', 'sḫsḫ:0..6'),
    246: ('trw', 'teru', 'p:tr c:r p:w d d d', 'trw:0..5'),
    253: ('m-sꜣ·f', 'em-saf', 'p:m l:sꜣ s:·f d', 'm-sꜣ:0..1 ·f:2..3'),
    256: ('nwy', 'nui', 'c:n p:nw c:w p:y p:y s:·f', 'nwy:0..5'),
    262: ('smꜣꜥ', 'semaa', 'p:s p:mꜣ p:ꜥ d d', 'smꜣꜥ:0..4'),
    263: ('n', 'en', 'p:n', 'n:0'),
    270: ('nb', 'neb', 'p:nb d', 'nb:0..1'),
    271: ('nfr', 'nefer', 'p:nfr c:f c:r d', 'nfr:0..3'),
    274: ('nw', 'nu', 'p:n d', 'nw:0..1'),
    278: ('wpwt', 'weput', 'p:wp c:p p:w p:t d d', 'wpi:0..5'),
    280: ('ꜥḏꜣ', 'adja', 'p:ꜥ p:ḏꜣ c:ꜣ d d d', 'ꜥḏꜣ:0..5'),
    288: ('sprw·f', 'sepruf', 'p:spr c:r p:w d d s:·f', 'spr:0..4 ·f:5'),
    299: ('ꜥꜣ', 'aa', 'p:ꜥꜣ d', 'ꜥꜣ:0..1'),
    301: ('iwd·fi', 'iudefi', 'p:iw c:w p:d d s:·f s:i', 'iwd:0..3 ·f:4..5'),
    307: ('mḥ', 'meh', 'p:mḥ d', 'mḥ:0..1'),
    308: ('msḥw', 'mesehu', 'p:m p:s p:ḥ p:w d d', 'msḥ:0..5'),
    321: ('ky', 'ki', 'p:k p:y p:y d', 'ky:0..3'),
    330: ('sp', 'sep', 'c:z c:p l:sp', 'sp:0..2'),
    331: NUM2,
    332: ('n', 'en', 'p:n', 'ny:0'),
    336: ('n', 'en', 'p:n', 'n:0'),
    337: ('pꜣ', 'pa', 'p:pꜣ c:ꜣ', 'pꜣ:0..1'),
    338: ('tm', 'tem', 'c:t p:tm c:m', 'tm:0..2'),
    340: ('i.ir·f', 'iiref', 'p:i d p:ir c:r s:·f', 'ir:0..3 ·f:4'),
    346: ('ꜥš', 'ash', 'p:ꜥ p:š d', 'ꜥš:0..2'),
    354: ('dy', 'di', 'p:d p:y d', 'dy:0..2'),
    356: ('ḥḏ', 'hedj', 'p:ḥḏ d c:ḏ d', 'ḥḏ:0..3'),
    357: ('tꜣ', 'ta', 'l:tꜣ d', 'tꜣ:0..1'),
    358: ('wnn', 'wenen', 'p:wn c:n p:n', 'wnn:0..2'),
    360: ('itn', 'iten', 'p:i p:t p:n d d', 'itn:0..4'),
    362: ('wbn', 'weben', 'p:w p:b p:n d d', 'wbn:0..4'),
    366: ('ḥnꜥ·k', 'henak', 'p:ḥ p:n p:ꜥ s:·k', 'ḥnꜥ:0..2 ·k:3'),
    367: ('m-bꜣḥ·f', 'em-bahef', 'p:m l:bꜣḥ d s:·f', 'm-bꜣḥ:0..2 ·f:3'),
    368: ('mtw·i', 'metui', 'p:m p:t p:w s:·i', 'mtw:0..2 ·i:3'),
    372: ('rꜥyw', 'raiu', 'p:r p:ꜥ p:y p:y p:w d d', 'rꜥyw:0..6'),
    382: ('ms', 'mes', 'p:ms c:s d d', 'ms:0..3'),
    384: ('nḥḥ', 'neheh', 'c:n p:nḥ p:ḥ d c:ḥ', 'nḥḥ:0..4'),
    390: ('st', 'set', 'l:st c:t d', 'st:0..2'),
    398: ('int', 'inet', 'p:i p:in c:n p:t d', 'int:0..4'),
    400: ('ꜥš', 'ash', 'p:ꜥ p:š d d d d', 'ꜥš:0..5'),
}

RESTORED = {220: [4], 221: [1], 230: [2, 5], 368: [2], 372: [0], 382: [1], 395: [1]}

PRE = {'reading': 'pꜣ-rꜥ', 'say': 'Pre', 'roles': 'p:pꜣ c:ꜣ l:rꜥ d', 'morph': 'pꜣ-rꜥ:0..3', 'q': ''}

GROUPS = {
    243: [([(243, 0, 3), (244, 0, 1)], {'reading': 'fꜣi·f', 'say': 'faif', 'roles': 'p:f p:ꜣ d s:·f', 'morph': 'fꜣi:0..2 ·f:3', 'q': ''}),
          ([(244, 1, 2)], {'reading': 'r', 'say': 'er', 'roles': 'p:r', 'morph': 'r:0', 'q': ''})],
    264: [([(264, 0, 2), (265, 0, 2), (266, 0, 4)], {'reading': 'pꜣ-rꜥ-ḥr-ꜣḫty', 'say': 'Pre-Harakhti',
          'roles': 'p:pꜣ c:ꜣ l:rꜥ d l:ḥr l:ꜣḫ l:ty d', 'morph': 'pꜣ-rꜥ-ḥr-ꜣḫty:0..7', 'q': ''})],
    267: [([(267, 0, 1), (268, 0, 2)], {'reading': 'r-ḏd', 'say': 'er-djed', 'roles': 'p:r p:ḏ p:d', 'morph': 'r-ḏd:0..2', 'q': ''})],
    272: [([(272, 0, 1), (273, 0, 3)], {'reading': 'mntk', 'say': 'mentek', 'roles': 'p:m p:n p:t p:k', 'morph': 'mntk:0..3', 'q': ''})],
    284: [([(284, 0, 2), (285, 0, 2)], PRE)],
    291: [([(291, 0, 2), (292, 0, 2)], PRE)],
    351: [([(351, 0, 1), (352, 0, 2)], {'reading': 'm-ḏd', 'say': 'em-djed', 'roles': 'p:m p:ḏ p:d', 'morph': 'm-ḏd:0..2', 'q': ''})],
}

UNITS = [
 {'w': 233, 'ln': 52,
  'l': "and-he · (was) · setting-down · his · load · on · the · ground · and-he · (was) · lifting-himself · to · run · running(?)",
  'i': "He set his load down on the ground and took to his heels.",
  'n': ("iw·f ḥr wꜣḥ tꜣy·f ꜣtpt r pꜣ iwdnt 'he put his load on the ground': wꜣḥ 'set down, place' (the swab V29 wꜣḥ, ḥ "
        "and the roll). ꜣtpt 'load' is the noun from ꜣtp 'load' (ꜣ, t, p, the man with a load), feminine, as tꜣy·f shows, "
        "though its ending t is not written. iwdnt 'ground, floor' (Moldenke's âudent): a lying young animal approximated "
        "by E9 iw, w, d, n, t, the land sign and stroke; the word is not otherwise known to this draft, and the reading is "
        "doubtful. iw·f ḥr fꜣi·f r sḫsḫ: fꜣi 'lift, carry' (f, ꜣ, the man with a load) with ·f 'himself' as object — 'he "
        "picked himself up' — and r + sḫsḫ 'to run' (s, ḫ twice, a bent leg, legs and strokes). Moldenke prints ·f and r as "
        "one group and reads fꜣ 'to take to one's heels'; the group is split here between fꜣi·f and r. trw (a sign "
        "approximated by M6 tr, r, w, a bent leg, legs and strokes) is a second word for running, Moldenke's teru 'run'; "
        "how it joins the sentence is not clear, and it is left out of the English.")},
 {'w': 247, 'ln': 52,
  'l': "and · his · brother · elder · (was) · going · after-him · with · his · knife",
  'i': "And his elder brother went after him with his knife.",
  'n': ("The papyrus writes nwy·f 'his knife' after pꜣy·f 'his'; read nwy 'knife', with Moldenke, who calls the f a "
        "mistake (the possessive article and the suffix are not used together). iw pꜣy·f sn ꜥꜣ ḥr šmt m-sꜣ·f 'and his elder "
        "brother went after him': šmt 'go' (the pool N40 šm, m, t, legs); m-sꜣ 'after, behind' (m and the sign Aa18 sꜣ) "
        "with ·f. ḫr pꜣy·f nwy 'with his knife', ḫr with T28 as at line 49.")},
 {'w': 257, 'ln': 53, 'p': True,
  'l': "then · his · brother · younger · (was) · appealing · to · Pre-Harakhti · saying · my · lord · good · you · (?) · the · which · (is) · judging · the · wrongdoer · from · right",
  'i': "Then his younger brother appealed to Pre-Harakhti, saying, 'My good lord, it is you who judge between the wrongdoer and the just.'",
  'n': ("wn·in pꜣy·f sn šri ḥr smꜣꜥ n pꜣ-Rꜥ-Ḥr-ꜣḫty (wn·in in red). smꜣꜥ (s, the sickle U1 mꜣ, the arm ꜥ, an unsounded t "
        "and the man with hand to mouth) is the causative of mꜣꜥ 'true': 'to present (one's case) as true, to appeal to' a "
        "god; Moldenke 'invoke'. A dashed verse point follows it. pꜣ-Rꜥ-Ḥr-ꜣḫty 'Pre-Harakhti', 'the Sun, Horus of the "
        "Horizon', is printed as three groups and joined here into one name: pꜣ 'the' + Rꜥ (the sun and a seated god) — Late "
        "Egyptian names the sun-god with the article, Pre — and Ḥr-ꜣḫty 'Horus of the horizon' (the falcon, the horizon "
        "sign twice, approximated by N27, for the nisba ꜣḫty, and the god classifier). r-ḏd 'saying' (r and ḏd, printed "
        "apart and joined here, like m-ḏd). pꜣy·i nb nfr 'my good lord': nb 'lord' and nfr 'good' (the heart-and-windpipe "
        "F35 nfr, f, r) each with the seated god. mntk 'you', the independent pronoun (m, n over t, k; printed as two groups "
        "and joined), opens a cleft sentence: mntk pꜣ nty ḥr wpt 'you are the one who judges'. Between mntk and pꜣ nty stand "
        "n and the legs, which Moldenke reads nu 'well!'; their sense here is unknown, and they are left out of the English. "
        "wpt 'judge, separate' (the horns F13 wp, p, a w, t, crossed strokes and man with hand to mouth), spelled like wpwt "
        "'report' at line 43. pꜣ ꜥḏꜣ r mꜣꜥt 'the wrongdoer from the right': ꜥḏꜣ 'wrongdoer' as at line 36; wpi X r Y is "
        "'separate X from Y'; mꜣꜥt 'right, truth' (the sickle mꜣ, ꜥ, t, the feather approximated by H6, roll and strokes), "
        "here standing for the one who is in the right.")},
 {'w': 283, 'ln': 54,
  'l': "then · Pre · (was) · hearing · petitions-his · all",
  'i': "Then Pre heard all his pleas,",
  'n': ("ꜥḥꜥ 'then' (mast, arm, legs) is ꜥḥꜥ·n without its n, as at line 40, here with a noun subject and ḥr + infinitive. "
        "pꜣ-Rꜥ 'Pre' is printed as two groups and joined. sprw·f 'his petitions': spr (the rib-like sign F42 spr, r), the "
        "plural w, the man with hand to mouth, strokes, and ·f; it is the noun from spr 'reach, appeal to'. nb 'all'.")},
 {'w': 290, 'ln': 55,
  'l': "and · Pre · (was) · causing · come-into-being · a · of · water · great · between-him · and-between · his · elder · it · full · crocodiles",
  'i': "and Pre made a great water come into being between him and his elder brother, full of crocodiles.",
  'n': ("iw pꜣ-Rꜥ ḥr dit ḫpr 'and Pre caused to come into being': dit 'cause' (the hand, here printed as a small loaf over "
        "the arm, and t) + ḫpr. wꜥ n mw ꜥꜣ 'a great water': the indefinite article wꜥ n, mw 'water' (three water lines), ꜥꜣ "
        "'great'. r-iwd·fi r-iwd pꜣy·f ꜥꜣ 'between him and his elder': Late Egyptian says 'between A and B' as r-iwd A r-iwd "
        "B. iwd 'interval, space between' (a lying animal approximated by E9 iw, w, d, legs); its first r is followed by "
        "·fi, an old fuller form of the suffix ·f, written f and two strokes (as at line 35). sn 'brother' is again not "
        "written after pꜣy·f ꜥꜣ. iw·f mḥ msḥw 'it being full of crocodiles': mḥ 'be full' (a looped sign approximated by V22 "
        "mḥ, roll) as a stative; msḥw 'crocodiles' (m, s, ḥ, w, the crocodile and strokes). Only one owl is printed: either "
        "the preposition m 'with' is not written, or one m serves both.")},
 {'w': 309, 'ln': 56,
  'l': "and · the · one · of-them · (was) · being · on · one · of · bank · and · the · other · on · other",
  'i': "One of them was on one bank, and the other on the other.",
  'n': ("iw pꜣ wꜥ im·sn ḥr ḫpr ḥr wꜥ n rwiꜣt 'the one of them came to be on one bank': pꜣ wꜥ 'the one' (wꜥ with a "
        "kneeling man, 'one person'); im·sn 'of them' (reed, owl, ·sn). ḫpr 'become, come to be' with ḥr 'on'. rwiꜣt "
        "'bank, side' is spelled with the lion E23 rw and a stroke, a reed, ꜣ, t and a looped cord as classifier; Moldenke "
        "reads luaat 'bank of a river'. The reading of the word is not sure. iw pꜣ ky ḥr kti 'and the other on the other': "
        "ky 'other' (basket k, two reeds, man) and its feminine kti, because rwiꜣt is feminine; no verb is written in the "
        "second half (the First Present with an adverbial predicate).")},
 {'w': 324, 'ln': 56,
  'l': "and · his · brother · elder · (was) · making · times · two · of · striking · on · hand-his · because-of · the · not · killing-him · which-he-did",
  'i': "And his elder brother struck his hand twice, because he had not killed him.",
  'n': ("iw pꜣy·f sn ꜥꜣ ḥr irt sp 2 n ḥw ḥr ḏrt·f 'his elder brother made two strokes on his hand': irt 'make' (eye, r, "
        "t) + sp 'time, occasion' (the bolt s, p and the ring with strokes O50 sp) + the numeral 2 (two upright strokes) "
        "+ n + ḥw 'striking' (V28 ḥ, a man striking, an arm with a stick). The numeral follows its noun; it is said as the "
        "number word, sp snwy. Striking one's own hand is a gesture of vexation. n pꜣ tm ḫdb·f i.ir·f 'because of the "
        "not-killing-him that he did': n 'because of'; pꜣ tm 'the not …', tm 'not to do' made into a noun by the article, "
        "with ḫdb·f 'killing him' (the spiked-ball sign ḫ again); i.ir·f is the relative form of iri 'do' (the prothetic "
        "reed and man, the eye, r, ·f): 'his failure to kill him'.")},
 {'w': 341, 'ln': 57, 'p': True,
  'l': "then · his · brother · younger · (was) · calling · to-him · from · the · bank · saying",
  'i': "Then his younger brother called to him from the bank, saying,",
  'n': ("wn·in (in red) pꜣy·f sn šri ḥr ꜥš n·f 'then his younger brother called to him': ꜥš 'call, summon' (the arm ꜥ, "
        "the pool N37 š, the man with hand to mouth). ḥr tꜣ rwiꜣt 'on the bank', from where he stood. m-ḏd 'saying', printed "
        "as m and ḏd and joined.")},
 {'w': 353, 'ln': 58,
  'l': "stand · here · until · grows-bright · land",
  'i': "'Wait here until it is light.",
  'n': ("ꜥḥꜥ dy 'stand here, wait here': ꜥḥꜥ as an imperative; dy 'here' (the hand d, two slanting strokes for y, and a "
        "small balance-like sign approximated by U38 as classifier), the Late Egyptian adverb, which Moldenke reads di "
        "'road, way'. r ḥḏ tꜣ 'until the land grows bright', the idiom for dawn: r 'until' + ḥḏ 'be bright' (the mace T3 ḥḏ, "
        "the sun, the cobra ḏ, stroke) + tꜣ 'land' (N16 with the canal sign approximated by N23).")},
 {'w': 358, 'ln': 58,
  'l': "when-is · the · Disk · (was) · rising · and-I · (was) · being-judged · with-you · before-him · and-I · (was) · giving · the · [?] · to · the · right",
  'i': "When the Disk rises, I shall plead my case with you in his presence, and I shall give [ … ] over to the right (?);",
  'n': ("wnn pꜣ itn ḥr wbn 'when the Disk rises': wnn (the hare with two n) + subject + ḥr + infinitive makes a clause of "
        "time that looks forward, 'when (it) shall be that …'. itn 'the sun-disk' (reed, t, n, the sun and a seated god); "
        "Moldenke names it Aten. wbn 'rise, shine' (the chick w, b, n, the sun and the god). iw·i ḥr wpt ḥnꜥ·k m-bꜣḥ·f 'I "
        "shall be judged with you before him': wpt 'judge' as at line 54 — wpi ḥnꜥ 'be judged with, contend at law with' "
        "someone; ḥnꜥ 'with' (V28 ḥ, n, ꜥ) with ·k; m-bꜣḥ 'in the presence of' (m and the phallus D53 bꜣḥ, approximated; "
        "the reading is doubtful), ·f the sun. mtw·i ḥr dit pꜣ … n pꜣ mꜣꜥt: mtw·i is the conjunctive 'and I shall' (its w "
        "restored), which normally takes the bare infinitive; the ḥr after it is unusual. The word after pꜣ (r, the arm "
        "ꜥ, two reeds, w, roll and a man with a stick) is, according to Moldenke, a doubtful addition in modern ink by an "
        "unknown hand; he reads it râiu, 'perhaps facts'. It is not translated. n pꜣ mꜣꜥt 'to the right (one)': mꜣꜥt as at "
        "line 54, here with the masculine article, perhaps 'the one who is in the right'.")},
 {'w': 376, 'ln': 59,
  'l': "because · not · I · being · with-you · [?] · to · eternity · not · I · to · being · in · place · you · in-them(?)",
  'i': "for I shall never be with you [ … ] again, and I shall not be in any place where you are:",
  'n': ("pꜣ wn 'because' (printed as two groups). bn iw·i ḫpr m-di·k 'I shall not be with you': the Third Future iw + "
        "subject + r + infinitive, here without its r, negated by bn — the negative of the future in Late Egyptian. bn is "
        "written with the two arms of negation D35 and n. ms (an arch approximated by F31 ms, s — restored — a slanting "
        "stroke and a kneeling man) is Moldenke's 'child'; his note says the word is in modern ink. It is not translated. r "
        "nḥḥ 'for ever' (r; n, the guinea-fowl G21 nḥ, ḥ, the sun, ḥ). bn iw·i r ḫpr m st iw·k im·sn 'I shall not be in a "
        "place where you are': this time the Third Future has its r. st 'place' (the seat Q1, t, house). iw·k im·sn 'you "
        "being in it': iw + subject + adverbial phrase, a relative clause without a relative word; im·sn 'in them' (reed, "
        "owl, ·sn) is written where 'there, in it' is expected.")},
 {'w': 393, 'ln': 60,
  'l': "I · to · go · to · the · valley · the · cedar",
  'i': "I am going to the Valley of the Cedar.'",
  'n': ("iw·i r šmt 'I shall go': the Third Future with r (the owl of šmt restored). r tꜣ int pꜣ ꜥš 'to the Valley of the "
        "Cedar': int 'valley' (reed, the fish K1 in, n, t and a classifier approximated by N25); pꜣ ꜥš 'the cedar' (the arm ꜥ, "
        "the pool š, a small sign approximated by Aa2, a tree approximated by M1, the curved stick for wood, strokes) is "
        "a direct genitive. ꜥš is a coniferous tree of the Levant, cedar or pine; the house rendering is 'cedar'. Moldenke "
        "1898 reads âs̲h̲u and glosses it 'acacia'. The next words, in red, open a new sentence and the next part.")},
]
