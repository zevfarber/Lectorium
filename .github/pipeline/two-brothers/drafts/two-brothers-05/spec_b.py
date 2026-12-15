"""Drafter's decisions, Moldenke lines 84-93 (established words w178-w369; the unit that begins with w170 in line 83
is in spec_a). Words not listed here use gen.COMMON (+ spec_a.COMMON_EXTRA)."""

WORDS = {
    # l. 84
    181: ('ḏr', 'djer', 'p:ḏr c:r', 'ḏr:0..1'),
    183: ('nṯr', 'netjer', 'l:nṯr d', 'nṯr:0..1'),
    188: {'reading': 'sfḫ', 'say': 'sefekh', 'roles': 'n:sfḫ', 'morph': 'sfḫ:0', 'num': 7},
    189: ('ḥwt-ḥr', 'Hathor', 'l:ḥwt c:t d l:ḥr c:r d d d d', 'ḥwt-ḥr:0..8'),
    192: ('ptr·st', 'peterset', 'p:p p:t p:r d d d s:·s s:t', 'ptr:0..5 ·st:6..7'),
    196: ('rꜣ', 'ra', 'l:rꜣ d d d', 'rꜣ:0..3'),
    # l. 85
    198: ('i.irt', 'iiret', 'p:i d p:ir c:r p:t', 'ir:0..4'),
    199: ('st', 'set', 's:·s s:t', '·st:0..1'),
    200: ('mwt', 'mut', 'p:m d', 'mwt:0..1'),
    202: ('mr', 'mer', 'p:m p:r d d', 'mr:0..3'),
    205: ('ꜣb·st', 'abset', 'p:ꜣb c:b d d s:·s s:t', 'ꜣbi:0..3 ·st:4..5'),
    210: ('ḥms', 'hemes', 'p:ḥm p:z d d', 'ḥms:0..3'),
    214: ('iw', 'iu', 'p:i p:w', 'iw:0..1'),
    215: ('wrš·f', 'wereshef', 'p:wr c:r p:š d d s:·f', 'wrš:0..4 ·f:5'),
    # l. 86
    224: ('m-bꜣḥ·st', 'em-bahset', 'p:m l:bꜣḥ d s:·s s:t', 'm-bꜣḥ:0..2 ·st:3..4'),
    225: ('iw·f', 'iuef', 'p:i p:w s:·f', 'iw:0..1 ·f:2'),
    228: ('m-ir', 'em-ir', 'p:m p:ir', 'imi:0 ir:1'),
    231: ('bnr', 'bener', 'p:b d p:n d p:r d d d', 'bnr:0..7'),
    232: ('tm', 'tem', 'c:t p:tm c:m', 'tm:0..2'),
    # l. 87
    236: ('iṯꜣ·t', 'itjat', 'p:i p:ṯꜣ c:ꜣ d s:·t', 'iṯi:0..3 ·t:4'),
    240: ('rḫ·i', 'rekhi', 'p:r p:ḫ d s:·i', 'rḫ:0..2 ·i:3'),
    241: ('nḥm·t', 'nehemet', 'p:n p:ḥm c:m d d d s:·t', 'nḥm:0..5 ·t:6'),
    248: ('qd·t', 'qedet', 'p:qd c:d d d d s:·t', 'qd:0..4 ·t:5'),
    250: ('ḥꜣty·i', 'hatii', 'p:ḥꜣt c:t p:y d s:·i', 'ḥꜣty:0..3 ·i:4'),
    # l. 88
    263: ('ky', 'ki', 'p:k p:y p:y d', 'ky:0..3'),
    265: ('ḫrꜣ', 'khera', 'p:ḫ p:r p:ꜣ d', 'ḫrꜣ:0..3'),
    266: ('m-ꜥ·f', 'em-aef', 'p:mꜥ s:·f', 'm-ꜥ:0 ·f:1'),
    269: ('wpt', 'wepet', 'p:wp c:p d p:t d d', 'wpi:0..5'),
    273: ('qꜣi·f', 'qaief', 'p:q p:ꜣ p:i d d s:·f', 'qꜣi:0..4 ·f:5'),
    # l. 89-90
    282: ('iw', 'iu', 'p:i p:w', 'iw:0..1'),
    296: ('ir·n', 'iren', 'p:ir p:n', 'ir:0 sḏm·n·f:1'),
    298: ('ꜥḏd', 'adjed', 'p:ꜥ p:ḏ p:d d d d', 'ꜥḏd:0..5'),
    300: ('qd', 'qed', 'p:qd c:d d d d d d', 'qdi:0..6'),
    305: ('r-gs', 'er-ges', 'p:r p:gs d', 'r-gs:0..2'),
    308: ('ꜥḥꜥ·n', 'ahan', 'p:ꜥḥꜥ c:ꜥ p:n', 'ꜥḥꜥ:0..1 sḏm·n·f:2'),
    # l. 91
    314: ('ḥwt', 'hut', 'p:ḥ d d d p:t d', 'ḥwi:0..5'),
    315: ('m-sꜣ·st', 'em-saset', 'p:m l:sꜣ d s:·s s:t', 'm-sꜣ:0..2 ·st:3..4'),
    318: ('fꜣi', 'fai', 'p:f p:ꜣ d', 'fꜣi:0..2'),
    321: ('sḫsḫ', 'sekhsekh', 'p:s p:ḫ p:s p:ḫ d d d', 'sḫsḫ:0..6'),
    323: ('ḥꜣt·f', 'hatef', 'p:ḥꜣt c:t d c:t d s:·f', 'ḥꜣt:0..4 ·f:5'),
    326: ('ꜥq', 'aq', 'p:ꜥq c:q d', 'ꜥq:0..2'),
    # l. 92
    333: ('ꜥš', 'ash', 'p:ꜥ p:š d d', 'ꜥš:0..3'),
    334: ('n', 'en', 'p:n', 'n:0'),
    339: ('i.mḥ', 'imeh', 'p:i d p:mḥ d', 'mḥ:0..3'),
    340: ('n·i', 'ni', 'p:n s:·i', 'n:0 ·i:1'),
    342: ('iw', 'iu', 'p:i p:w', 'iw:0..1'),
    348: ('nbd', 'nebed', 'p:n p:b p:d d d', 'nbd:0..4'),
    350: ('šnty·st', 'shentiset', 'p:s p:t p:y d s:·s s:t', 'šnty:0..3 ·st:4..5'),
    # l. 93
    355: ('in·st', 'inset', 'p:in c:n s:·s s:t', 'ini:0..1 ·st:2..3'),
    357: ('kmt', 'Kemet', 'p:km c:m p:t d', 'kmt:0..3'),
    358: ('iw·f', 'iuef', 'p:i p:w s:·f', 'iw:0..1 ·f:2'),
    359: ('wꜣḥ·st', 'wahset', 'p:wꜣḥ c:ḥ d s:·s s:t', 'wꜣḥ:0..2 ·st:3..4'),
    364: ('rḫtyw', 'rekhtiu', 'p:rḫ p:t p:y d d d d', 'rḫty:0..6'),
    366: ('pr-ꜥꜣ', 'per-aa', 'l:ꜥꜣ l:pr d d', 'pr-ꜥꜣ:0..3'),
    367: ('ꜥnḫ', 'ankh', 'l:ꜥnḫ', 'ꜥnḫ:0'),
    368: ('wḏꜣ', 'wedja', 'l:wḏꜣ', 'wḏꜣ:0'),
    369: ('snb', 'seneb', 'l:snb', 'snb:0'),
}

RESTORED = {}

M_DD = {'reading': 'm-ḏd', 'say': 'em-djed', 'roles': 'p:m p:ḏ p:d', 'morph': 'm-ḏd:0..2', 'q': ''}

GROUPS = {
    337: [([(337, 0, 1), (338, 0, 2)], M_DD)],
}

UNITS = [
 {'w': 182, 'ln': 84,
  'l': "and · god · every · in-her",
  'i': "and every god was in her.",
  'n': ("iw nṯr nb im·st 'every god (being) in her': iw + noun subject + an adverbial phrase, a First Present made "
        "into a circumstance. nṯr 'god' (the flag-pole R8 as word-sign, with the seated god); nb 'every', with its "
        "Late Egyptian t. Moldenke takes nṯr nbt as one entry, 'godhead, divine essence'. im·st 'in her' (reed and "
        "owl, s and t). The woman is made of the gods' own substance.")},
 {'w': 186, 'ln': 84,
  'l': "then · the · seven · Hathors · (were) · coming · seeing-her",
  'i': "Then the Seven Hathors came to see her,",
  'n': ("wn·in (in red) tꜣ 7 Ḥwt-Ḥr ḥr iit ptr·st. The numeral 7 is seven strokes, four over three, as at line 72, "
        "said as the number word sfḫ. Ḥwt-Ḥr 'Hathor', literally 'House of Horus': the enclosure O6 ḥwt with t and "
        "the house, the face ḥr with r, then t, an egg approximated by H8 and a cobra, the classifiers of a goddess, "
        "and strokes for the plural. The Seven Hathors take the feminine singular article tꜣ, perhaps as one group (like tꜣ psḏt). iit "
        "'come' as at line 62; ptr·st 'to see her', the infinitive with the suffix as its object, put straight after "
        "iit without r.")},
 {'w': 193, 'ln': 84,
  'l': "and-they · (were) · saying · mouth · one",
  'i': "and they said with one mouth,",
  'n': ("iw·sn ḥr ḏd rꜣ wꜥ 'they said (with) one mouth': rꜣ 'mouth' (mouth, a stroke, w, two strokes), spelled as "
        "at line 66; Moldenke reads it ruui, a dual 'mouths'. wꜥ 'one' begins line 85. All seven speak together.")},
 {'w': 198, 'ln': 85,
  'l': "(will)-do · she · dying · by(?) · killing(?)",
  'i': "'She will die a violent death (?).'",
  'n': ("The construction is not sure. i.irt (reed, the man with hand to mouth, eye, r, t) is the Late Egyptian "
        "auxiliary iri 'do', written as at line 3 (part 01): i.ir + subject + verb is the Late Egyptian second tense, which puts the weight of the sentence on the adverbial phrase that follows, here r mr. st 'she' "
        "(s, t) is its subject: after i.ir the subject is a suffix or a noun, and st is the suffix ·st printed as a "
        "group apart (Moldenke too calls it the suffix), not the dependent pronoun; mwt 'die' (the owl drawn without a face, approximated, and the man with an axe, as "
        "at line 43) the infinitive: 'she will die'. r mr is Moldenke's 'by killing': a vulture approximated by G14, "
        "read m with him, r, then the knife and the arm with a stick as classifiers. The reading mr is doubtful; the "
        "classifiers point to a death by violence. The Hathors speak as the goddesses who fix a child's fate at birth.")},
 {'w': 203, 'ln': 85, 'p': True,
  'l': "then-he · (was) · desiring-her · to · excellence · twice",
  'i': "Then he desired her very much.",
  'n': ("wn·in·f ḥr ꜣb·st (in red): ꜣb 'desire, love' (the chisel ꜣb, b, an unsounded w, the man with hand to mouth) "
        "with ·st 'her' as its object. r iqr sp-sn 'very much, (twice)' as at line 81.")},
 {'w': 209, 'ln': 85,
  'l': "and-she · sitting · in · his · house",
  'i': "She stayed in his house",
  'n': ("iw·st ḥms m pꜣy·f pr: iw + ·st + the stative of ḥms 'sit, dwell', with both the man on a chair and the "
        "seated woman as classifiers (Moldenke notes the doubled classifier).")},
 {'w': 214, 'ln': 85,
  'l': "while · spent-the-day-he · (in) · hunting · game · of · desert · (in) · bringing · placing · before-her",
  'i': "while he spent the day hunting the game of the desert, bringing it and setting it down before her.",
  'n': ("iw wrš·f ḥr bḥs iꜣwt n ḫꜣst as at line 76, this time with ḥr and with bḥs spelled right (b, ḥ, s, knife, "
        "arm); wrš is written without the w. A dashed verse point follows iꜣwt. ḥr in wꜣḥ m-bꜣḥ·st 'bringing (and) "
        "placing (it) before her': two infinitives after one ḥr, with no object written; in 'bring' (the ring-stand "
        "W25, n), wꜣḥ 'place, set down' (the swab wꜣḥ, ḥ, the upright roll). m-bꜣḥ·st 'in front of her' (owl, the "
        "phallus sign approximated by D53 bꜣḥ, roll, ·st). Papyrus page 10 begins with in.")},
 {'w': 225, 'ln': 86,
  'l': "and-he · saying · to-her · do-not · go-out · to · outside",
  'i': "And he said to her, 'Do not go outside,",
  'n': ("iw·f ḏd n·st: iw + subject + infinitive without ḥr. m-ir pr r bnr 'do not go out to the outside': m-ir, the "
        "Late Egyptian negative imperative (owl, eye), as at line 73; pr 'go out' (house, r, legs). r bnr is "
        "Moldenke's compound er bunuru 'outside of', kept as two words as printed: bnr 'outside' is written in the "
        "old group-writing, b with w, n with three strokes, r with a stroke, then a sign approximated by U38 and the "
        "legs.")},
 {'w': 232, 'ln': 86,
  'l': "lest · the · sea · (be) · carrying-off-you",
  'i': "or the sea may carry you off,",
  'n': ("tm pꜣ ym ḥr iṯꜣ·t 'lest the sea carry you off': tm (t, the sledge tm, an owl drawn without a face) as at "
        "line 82, here followed by its subject and ḥr + infinitive. ym 'sea' is a word from the Semitic languages, in "
        "group-writing: two reeds y, the owl with the arm (G20) m, then t, water, a canal and other signs as "
        "classifiers (the canal approximated by N23); Moldenke reads imât 'river'. iṯꜣ 'take, carry off' (reed, the "
        "duckling G47 ṯꜣ, ꜣ, a sign approximated by D40) with ·t 'you' (feminine), written with the seated woman.")},
 {'w': 237, 'ln': 87,
  'l': "for · not · I · able-I · rescue-you · from-it",
  'i': "for I shall not be able to rescue you from it,",
  'n': ("ḫr nn iw·i rḫ·i nḥm·t m-di·f: nn stands for bn: bn iw·i (r) + infinitive is the negative of the Third Future iw·f r sḏm, here without the r: 'I shall not be able …'. rḫ 'know, be "
        "able' (r, ḫ, an upright roll) is written with the suffix ·i again; it is read 'able-I' with Moldenke and "
        "is not fully explained. nḥm 'rescue, save' (n, the well N41 ḥm, m, an unsounded w, roll, the man with a "
        "stick approximated by A24) with ·t 'you', the seated woman. m-di·f 'from it' (owl, the giving hand, ·f), "
        "the sea being masculine.")},
 {'w': 243, 'ln': 87,
  'l': "because · I · woman · like · form-your",
  'i': "because I am a woman like you.",
  'n': ("pꜣ wn 'because' (two groups, as at line 70). tw·i st-ḥmt mi qd·t 'I (am) a woman like you': tw·i 'I' "
        "(t, w, the seated man), the First Present pronoun, here with a noun after it (st-ḥmt, without an m of predication) and the adverbial mi qd·t. st-ḥmt as at line 82. mi qd·t 'like your "
        "form', 'like you': mi 'like' (the jar W19 mi, i); qd 'form, likeness' (a notched sign approximated by Aa28 "
        "qd, d; the pot nw and w, which Moldenke reads in his qedenu, are not sounded here), with ·t 'your' (fem.), the "
        "seated woman. Bata, who cut off his phallus at line 67, calls himself a woman like her.")},
 {'w': 249, 'ln': 87,
  'l': "and · heart-my · placed · on · top · of · the · flower · the · cedar",
  'i': "And my heart is placed on the top of the flower of the cedar,",
  'n': ("ḫr ḥꜣty·i wꜣḥ ḥr ḏꜣḏꜣ n tꜣ ḥrr pꜣ ꜥš: noun subject + the stative wꜣḥ 'placed', as at line 74. tꜣ ḥrr pꜣ "
        "ꜥš 'the flower of the cedar', the two nouns set side by side, the direct genitive.")},
 {'w': 259, 'ln': 88,
  'l': "and · if · finds · it · other · I · fighting(?) · with-him",
  'i': "and if another finds it, I shall fight (?) with him.'",
  'n': ("ḫr ir gm sw ky 'and if another finds it': ir 'if' + a sḏm·f; gm 'find' (ibis, m, roll). The object sw 'it' "
        "(the heart) stands before the noun subject ky 'another' (basket k, two reeds, the seated man), the order the "
        "dependent pronoun keeps in a sḏm·f. iw·i ḫrꜣ m-ꜥ·f 'I (shall) fight with him': iw·i + an "
        "infinitive, the Third Future (iw·f r sḏm) without its r, as at line 73. ḫrꜣ is Moldenke's khera 'fight': the first group is "
        "a sign not clear in the print, coded Aa1 D21 approx, then ꜣ and the man with an axe, the classifier of "
        "force. The sense 'fight' is plain from the classifier; the reading is not sure. The usual verb 'fight' with ꜣ and this classifier is ꜥḥꜣ, and the unclear group may stand for its ꜥḥ, but the print does not show it. m-ꜥ·f 'with him': the owl "
        "with the arm, G20 m-ꜥ, and ·f.")},
 {'w': 267, 'ln': 88,
  'l': "then-he · (was) · opening · to-her · heart-his · in · form-its · all",
  'i': "Then he revealed to her everything about his heart.",
  'n': ("wn·in·f ḥr wpt n·st ḥꜣty·f (in red): wpt 'open, reveal' (the horns F13 wp, p, a silent w, t, crossed "
        "strokes, the man with hand to mouth), spelled as at line 53. m qꜣi·f nb 'in all its form': qꜣi 'form, "
        "nature' (q, ꜣ, reed, a mummy-like standing figure approximated by A53, roll) with ·f, and nb with its "
        "Late Egyptian t. He tells her the whole secret of where his heart is.")},
 {'w': 275, 'ln': 89, 'p': True,
  'l': "now · as-for · after · days · many · after · this",
  'i': "Now, many days after this,",
  'n': ("In red, the paragraph opening of lines 75 and 76 again: ḫr ir m-ḫt hrw qnw ḥr-sꜣ nn, with the dashed verse "
        "points after hrw and qnw.")},
 {'w': 282, 'ln': 89,
  'l': "and · Bata · (was) · going · to · hunt · in · his · manner · which · day · every",
  'i': "Bata went to hunt, as he did every day,",
  'n': ("iw Bꜣtꜣ ḥr šmt r bḥs: the narrative iw + subject + ḥr + infinitive; šmt 'go' (the pool šm, m, t, legs); r bḥs 'to "
        "hunt'. m pꜣy·f sḫr nty rꜥ nb 'in his manner which (is) every day', as at line 4. The red ink of the opening "
        "words ends before iw.")},
 {'w': 294, 'ln': 90,
  'l': "going-out · it-is · did · the · girl · to · walk-about · under · the · cedar · which · beside · her · house",
  'i': "and the girl went out to walk about under the cedar that was beside her house.",
  'n': ("pr pw ir·n tꜣ ꜥḏd 'going out is what the girl did': the construction of line 78, with a noun subject "
        "after ir·n (eye, n). ꜥḏd 'youth' as at line 61, here with the child and the seated woman as classifiers: a "
        "young woman (the feminine t is not written; Moldenke âzedu 'young woman'). r qd 'to go about': Moldenke's "
        "qedenu 'walk, promenade', the same notched sign and d as qd at line 87 (the pot nw and w unsounded), with a "
        "bent leg approximated by D56, the legs and strokes as classifiers of movement; the reading is not sure. ẖr "
        "pꜣ ꜥš 'under the cedar' (T28 ẖr). r-gs 'beside' (r; a sign approximated by Aa13 gs 'side'; stroke) is "
        "Moldenke's er mu.")},
 {'w': 308, 'ln': 90,
  'l': "then · saw · her · the · sea · (was) · surging · after-her",
  'i': "Then the sea saw her, and it surged up after her,",
  'n': ("The papyrus writes ḥwt with the water-sign as its last classifier, which Moldenke says is taken over from pꜣ "
        "ym before it; read ḥwt, keeping the sign as printed. ꜥḥꜥ·n ptr st pꜣ ym 'then the sea saw her': ꜥḥꜥ·n (the "
        "pillar P6 ꜥḥꜥ, ꜥ, n), 'then', the old narrative opening, + a sḏm·f; the object st 'her' stands before the "
        "noun subject pꜣ ym, as gm sw ky at line 88. ḥr ḥwt m-sꜣ·st 'rushing after her': ḥwt 'strike, throw (oneself)' "
        "(V28 ḥ, the man with a stick, a sign approximated by D40, the man with a stick again, t), as ḥw at line 43; "
        "Moldenke 'throw'. m-sꜣ·st 'after her' (owl, the sꜣ-sign, stroke, ·st).")},
 {'w': 316, 'ln': 91,
  'l': "and-she · (was) · carrying · herself · to · running · before-it",
  'i': "and she took herself off, running before it,",
  'n': ("The papyrus writes ḥꜣt with a second t and w before the f (the print has F4, t, stroke, then t, w and f); "
        "read ḥꜣt·f. Moldenke reads ḥât + tuf 'its'. The extra t-w may be the Late Egyptian way of writing a "
        "feminine t before a suffix, or a misprint; it is kept, the second t read as one more complement of ḥꜣt and the w unsounded. iw·st ḥr fꜣi st r sḫsḫ 'she took "
        "herself to running': fꜣi 'lift, carry' (f, the vulture ꜣ, the man with a load) with st 'herself' (s, t), "
        "an idiom for running off; sḫsḫ 'run, hurry' (s, ḫ twice, the bent leg, legs, strokes) as at line 52. r ḥꜣt·f "
        "'in front of it', kept as two words as at line 48.")},
 {'w': 324, 'ln': 91,
  'l': "and-she · (was) · entering · her · house",
  'i': "and went into her house.",
  'n': ("iw·st ḥr ꜥq pꜣy·st pr: ꜥq 'enter' (a bird approximated by G35 ꜥq, q, legs) with a direct object and no r "
        "(at line 48 it takes r), spelled as at line 45.")},
 {'w': 329, 'ln': 91,
  'l': "then · the · sea · (was) · calling · to · the · cedar · saying · seize · for-me · of-her",
  'i': "Then the sea called to the cedar, 'Catch hold of her for me!'",
  'n': ("The papyrus writes i.mḥ; Moldenke reads ȧ 'oh!' + meḥ 'be enamoured of'; read i.mḥ 'seize!', the imperative "
        "with the prothetic reed (and the man with hand to mouth), as the house takes such a reed. wn·in (in red) pꜣ "
        "ym ḥr ꜥš n pꜣ ꜥš: ꜥš 'call' (ꜥ, š, the man with hand to mouth, strokes) has the same letters as ꜥš 'cedar', "
        "and only the classifiers set them apart. ym is written here without the t. m-ḏd 'saying', printed as two "
        "groups and joined. mḥ (the looped sign V22 mḥ, roll) with m 'take hold of'; n·i 'for me'; im·st 'of her' "
        "(reed and owl, s, t).")},
 {'w': 342, 'ln': 92,
  'l': "and · the · cedar · (was) · bringing · a · lock · from · hair-her",
  'i': "And the cedar brought a lock of her hair,",
  'n': ("The print has s, t, two strokes and the tress where Moldenke reads shenti 'hair'; the signs give no word, and "
        "šnty is read with him. iw pꜣ ꜥš ḥr in wꜥ nbd 'the cedar brought a lock': nbd 'lock, tress of hair' (n, b, d, "
        "a sign like '(' not identified and approximated by T10, and the tress approximated by D3), here a noun, with the "
        "letters of the verb nbd 'plait (the hair)' at line 19 and one more sign; wꜥ as the indefinite article, without n. m šnty·st 'from her hair', the tress again as "
        "classifier, with ·st.")},
 {'w': 351, 'ln': 92,
  'l': "then · the · sea · (was) · bringing-it · to · Egypt",
  'i': "and the sea carried it to Egypt",
  'n': ("wn·in (in red) pꜣ ym ḥr in·st r Kmt: in·st 'bring it' (ring-stand, n, ·st 'it', the feminine nbd). Kmt "
        "'Egypt', 'the Black Land' (the crocodile-skin I6 km, m, t, the town sign).")},
 {'w': 358, 'ln': 93,
  'l': "and-it · placing-it · in · the · place · the · washermen · of · Pharaoh · life · prosperity · health",
  'i': "and laid it down at the place of Pharaoh's washermen, life, prosperity, health!",
  'n': ("iw·f wꜣḥ·st 'and it put it down': iw + subject + infinitive without ḥr; ·f is the sea, ·st the lock. m tꜣ st "
        "nꜣ rḫtyw 'in the place of the washermen' (st 'place', the seat, t, house; the direct genitive): nꜣ, the "
        "plural article; rḫtyw 'washermen' (a nest of bird heads approximated by G23 rḫ, t, two strokes, a bird "
        "approximated by G14, the man with a stick, the seated man, strokes). n pr-ꜥꜣ 'of Pharaoh': pr-ꜥꜣ means 'the "
        "Great House' (the column ꜥꜣ printed above the house pr, the house again as classifier, then the seated figure), the palace "
        "and so the king. ꜥnḫ wḏꜣ snb 'life, prosperity, health!' is the wish written after the king's name or title, each "
        "word cut to one sign: the ankh, the drill U28 for wḏꜣ, and s for snb.")},
]
