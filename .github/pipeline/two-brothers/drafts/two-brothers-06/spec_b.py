"""Drafter's decisions, Moldenke lines 105-117 (established words w252-w454). Words not listed here use gen.COMMON
(+ spec_a.COMMON_EXTRA)."""

N_TO = ('n', 'en', 'p:n', 'n:0')          # the preposition 'to, for' (not the genitive)
HWAWT = ('ḥwꜣwt', 'huaut', 'p:ḥ p:wꜣ c:ꜣ p:w p:t d d', 'ḥwꜣ:0..6')

WORDS = {
    # l. 105
    264: ('nt', 'net', 'p:n p:t', 'ny:0..1'),
    265: ('ṯnt-ḥtr', 'tjenet-heter', 'p:ṯ p:n p:t p:ḥ p:t p:r d d d', 'ṯnt-ḥtr:0..8'),
    267: ('int·s', 'inetes', 'p:in c:n p:t d s:·s', 'ini:0..3 ·st:4'),
    # l. 106
    276: ('sꜥb', 'sab', 'p:s p:ꜥ p:b d d d d', 'sꜥb:0..6'),
    282: ('ḏrt·st', 'djeretset', 'l:ḏrt c:t d s:·s s:t', 'ḏrt:0..2 ·st:3..4'),
    # l. 107
    289: ('kmt', 'Kemet', 'p:km c:m p:t d', 'kmt:0..3'),
    290: ('irm·st', 'iremset', 'p:i d d p:r d p:m d s:·s s:t', 'm-irm:0..6 ·st:7..8'),
    292: ('nhm', 'nehem', 'p:n p:h d p:m d d d d', 'nhm:0..7'),
    304: ('mrwt·st', 'meruset', 'p:mr c:r p:w p:t d s:·s s:t', 'mri:0..4 ·st:5..6'),
    # l. 108
    310: ('dhn·st', 'dehenset', 'p:d p:h d p:n d d s:·s s:t', 'dhn:0..5 ·st:6..7'),
    312: ('šps', 'shepes', 'l:šps d c:s d d', 'šps:0..4'),
    313: ('ꜥꜣt', 'aat', 'p:ꜥꜣ p:t d', 'ꜥꜣ:0..2'),
    316: ('ḏdt', 'djedet', 'p:ḏ p:d p:t d d', 'ḏd:0..4'),
    317: ('m-di·st', 'em-diset', 'p:m p:di s:·z c:s s:t', 'm-di:0..1 ·st:2..4'),
    320: ('ḏd·st', 'djedset', 'p:ḏ p:d s:·s s:t', 'ḏd:0..1 ·st:2..3'),
    322: ('sḫrw', 'sekheru', 'p:s p:ḫ p:r d d d', 'sḫr:0..5'),
    # l. 109
    325: ('hꜣy', 'hay', 'p:h p:ꜣ p:y p:y d d', 'hꜣy:0..5'),
    328: ('ḏd', 'djed', 'p:ḏ p:d d', 'ḏd:0..2'),
    329: N_TO,
    338: ('mtw·tw', 'metutu', 'p:m p:t p:w s:·t s:w', 'mtw:0..2 ·tw:3..4'),
    339: ('sksk·f', 'seksekef', 'p:s p:ḥ p:k p:ḥ p:k d d s:·f', 'sksk:0..6 ·f:7'),
    # l. 110
    346: ('ḫr', 'kher', 'p:ḫr c:r d d', 'ḫr:0..3'),
    347: ('nꜣy·sn', 'naysen', 'p:n p:ꜣ p:y p:y s:·s s:n d', 'pꜣy:0..3 ·sn:4..6'),
    348: ('ḥmt', 'hemet', 'l:ḥmt d d d', 'ḥmt:0..3'),
    # l. 111
    364: ('ḥꜣty', 'hati', 'p:ḥꜣt c:t p:y d d', 'ḥꜣty:0..4'),
    367: ('ḥr-r·st', 'her-erset', 'p:ḥr c:r d p:r s:·z c:s s:t', 'ḥr:0..2 r:3 ·st:4..6'),
    # l. 112
    369: ('hꜣyt', 'hayet', 'p:h p:ꜣ p:y p:y p:t d', 'hꜣy:0..5'),
    370: ('mwt', 'mut', 'p:m d', 'mwt:0..1'),
    373: ('wnwt', 'wenut', 'p:wn c:n c:nw p:t d d d', 'wnwt:0..6'),
    374: ('šrit', 'sherit', 'l:šri p:t d', 'šri:0..2'),
    379: ('ḥḏ', 'hedj', 'p:ḥḏ c:ḏ d d', 'ḥḏ:0..3'),
    380: {'reading': 'snnw', 'say': 'senenu', 'roles': 'n:sn p:n', 'morph': 'snnw:0..1', 'num': 2},
    # l. 113
    388: ('inpw', 'Anubis', 'p:n p:p p:w d', 'inpw:0..3'),
    395: ('ꜥq', 'aq', 'p:ꜥq c:q d', 'ꜥq:0..2'),
    # l. 114
    402: ('iꜥ', 'ia', 'p:i p:ꜥ d', 'iꜥi:0..2'),
    409: N_TO,
    410: ('ṯbw', 'tjebu', 'p:ṯ p:b p:w d d', 'ṯbw:0..4'),
    412: ('ḥqt', 'heqet', 'p:ḥ p:q p:t d', 'ḥqt:0..3'),
    416: ('stf', 'setef', 'p:z p:t p:f d d', 'stf:0..4'),
    # l. 115
    421: ('ky', 'ki', 'p:k p:y p:y d', 'ky:0..3'),
    423: ('irp', 'irep', 'p:i p:r p:p d d', 'irp:0..4'),
    427: HWAWT,
    430: ('iṯꜣ', 'itja', 'p:i p:ṯꜣ c:ꜣ d', 'iṯi:0..3'),
    # l. 116
    432: ('ḥꜥw', 'hau', 'p:ḥ p:ꜥ p:w d', 'ḥꜥw:0..3'),
    435: ('ṯwy', 'tjui', 'p:ṯ p:w p:y d d d', 'ṯbwt:0..5'),
    441: ('ḫꜥw', 'khau', 'p:ḫꜥ c:ꜥ p:w d d', 'ḫꜥw:0..4'),
    442: ('nw', 'nu', 'p:nw d', 'ny:0..1'),
    443: ('rꜣ-ꜥ', 'ra-a', 'l:rꜣ l:ꜥ d d d', 'rꜣ-ꜥ:0..4'),
    446: ('fꜣi', 'fai', 'p:f p:ꜣ d', 'fꜣi:0..2'),
    447: ('tw·f', 'tuf', 'p:t p:w s:·f', 'tw:0..1 ·f:2'),
    449: ('mšꜥ', 'mesha', 'p:m p:š p:ꜥ d d d', 'mšꜥ:0..5'),
}

# Moldenke's bracket in iw·st (l. 105) covers only the final t.
RESTORED = {269: [3]}

GROUPS = {}

UNITS = [
 {'w': 252, 'ln': 105, 'p': True,
  'l': "then · majesty-his · life · prosperity · health · (was) · causing · go · men · army · many · likewise · of(?) · chariotry · to · bring-her · again",
  'i': "Then his majesty, life, prosperity, health, had many soldiers go, and chariotry likewise, to fetch her, once more.",
  'n': ("wn·in (in red) ḥm·f ḥr dit šmt 'then his majesty had go': wn·in + subject + ḥr + infinitive; dit + šmt as imi "
        "šmt at line 100. rmṯ mšꜥ qnw 'many army men', soldiers: rmṯ as at line 101; mšꜥ 'army' is written with "
        "classifiers only, the kneeling bowman A12 standing for the whole word and the kneeling man (Moldenke: menfiu "
        "or meshau), so the reading is not sure; a dashed verse point follows, and another after qnw. m-mitt "
        "'likewise' (owl; the jug W19 mi; t, t; the upright roll) as at line 49. ṯnt-ḥtr 'chariotry', literally 'that "
        "of the team': the rope ṯ, n, t ('the one of'), then ḥtr 'team, yoked pair' as at line 12 (ḥ, t, r, an "
        "unsounded reed, the year-branch and the hide); a dashed verse point follows, and papyrus page 12 begins "
        "inside the word. nt before it (n, t) is taken as the feminine genitive 'of', 'the like of chariotry'; "
        "Moldenke thinks this first nt perhaps the scribe's carelessness, the nt of ṯnt written twice. Kept, doubtful. "
        "r int·s 'to fetch her', as at line 102, the suffix written with s alone. ꜥn 'again, once more' (ꜥ, n, legs): "
        "a second expedition, after Bata killed the first.")},
 {'w': 269, 'ln': 105,
  'l': "and-she(?) · woman · among-them",
  'i': "A woman was among them,",
  'n': ("iw·st st-ḥmt im·sn 'a woman (being) among them': iw + subject + adverbial phrase, a circumstance. The suffix "
        "·st after iw (reed, w, s, and a t restored by Moldenke) has no place before the noun subject st-ḥmt; it may be "
        "the first group of st-ḥmt written twice, or a 'she' that st-ḥmt explains. Not sure. st-ḥmt 'woman' as at line "
        "82; im·sn 'among them' (reed, owl, ·sn).")},
 {'w': 272, 'ln': 106,
  'l': "and · (one-was) · giving · to-her · ornaments(?) · all · fine · of · woman · in · hand-her",
  'i': "and all the fine ornaments (?) of a woman had been put into her hand.",
  'n': ("iw ḥr dit n·st: iw + ḥr + infinitive with no subject written; read as if impersonal, 'one gave her', like "
        "iw·tw ḥr dit at line 102. n·st 'to her' (n, the bolt and s, t). sꜥb 'ornaments, trinkets (?)' (s, ꜥ, b, a cup "
        "on a stem approximated by P6, stroke, roll, strokes) is Moldenke's sâbu; the reading and sense are his and "
        "not sure. nbt nfr 'all fine': nb with its Late Egyptian t, nfr (F35, f, r) without it. n st-ḥmt 'of a woman'. "
        "m ḏrt·st 'in her hand' (the hand D46 as word-sign, t, stroke, ·st). She is to win Bata's wife with them.")},
 {'w': 283, 'ln': 106,
  'l': "then · the · woman · (was) · coming · to · Egypt · with-her",
  'i': "Then the woman came to Egypt with her,",
  'n': ("wn·in (in red) tꜣ st-ḥmt ḥr iit 'then the woman came': tꜣ st-ḥmt 'the woman', with the article, takes up the "
        "woman just named; ·st in irm·st 'with her' is Bata's wife. How she was won over is not told. Kmt 'Egypt' as at "
        "line 92 (the crocodile skin I6 km, m, t, the town sign). irm 'with' (reed, the man with hand to mouth, two "
        "strokes, r, stroke, the owl with an arm G20 m, an unsounded w), the Late Egyptian preposition, written as "
        "m-irm at line 7, here without the owl in front.")},
 {'w': 291, 'ln': 107,
  'l': "and-one · rejoicing · for-her · in · the · land · all-of-it",
  'i': "and there was rejoicing over her in the whole land.",
  'n': ("iw·tw nhm n·st 'one rejoiced for her': iw·tw + an infinitive without ḥr, 'there was rejoicing'. nhm 'rejoice, "
        "shout for joy' (n; h with ꜣ, the old group-writing, the ꜣ not sounded; m; an unsounded w; the man with hand to "
        "mouth; the seated man; strokes), Moldenke's nehamu. n·st 'for her' (n, the bolt and s, t). pꜣ tꜣ ḏr·f 'the "
        "whole land': tꜣ (the strip of land N16, a stroke, a sign approximated by N23) and ḏr·f (the bundle M36 ḏr, r, "
        "·f), as at line 79.")},
 {'w': 298, 'ln': 107,
  'l': "then · majesty-his · life · prosperity · health · (was) · loving-her · to · excellence · twice",
  'i': "Then his majesty, life, prosperity, health, loved her very much,",
  'n': ("wn·in (in red) ḥm·f ḥr mrwt·st: mrwt 'love' (the hoe U6 mr, r, w, t, the man with hand to mouth), the "
        "infinitive of mri, with ·st 'her' as its object; the hoe is the one in mryt 'bank' at line 96. r iqr sp-sn "
        "'very much, (twice)' as at line 96.")},
 {'w': 308, 'ln': 108,
  'l': "and-one · (was) · appointing-her · to · noble-lady · great",
  'i': "and she was made Great Noble Lady.",
  'n': ("iw·tw ḥr dhn·st 'one appointed her': iw·tw with the seated king after tw, as at line 94 (Moldenke 'his majesty "
        "was'), so the king is the one who acts. dhn 'appoint, promote' (d; h with ꜣ, the ꜣ not sounded; n; a sign "
        "approximated by F51; the man with a stick) with ·st; Moldenke dehan 'raise, elevate'. r 'as, to (the rank "
        "of)'. šps ꜥꜣt 'great noble lady': šps 'noble (one)' (a noble on a chair with a flail, A51 šps, stroke, s, two "
        "strokes, the seated woman; the feminine t not written, as in ꜥḏd at line 90) and ꜥꜣt 'great' (the column O29 "
        "ꜥꜣ, t, roll); Moldenke reads the two as one title, 'queen, legitimate royal wife'.")},
 {'w': 314, 'ln': 108, 'p': True,
  'l': "then-one · (was) · speaking · with-her · to · cause · tell-she · the · ways · of · her · husband",
  'i': "Then she was spoken with, to make her tell about her husband's ways.",
  'n': ("wn·in·tw (in red) ḥr ḏdt m-di·st 'then one spoke with her'. ḏdt 'speak' (the tall ḏ-sign approximated by I10, "
        "d, t, a short stroke, the man with hand to mouth), the infinitive with t, as at line 62; m-di·st 'with her' "
        "(owl, the giving hand, the bolt, s, t) as at line 29. r dit ḏd·st 'to cause that she say': r + dit + a sḏm·f "
        "with its suffix subject. pꜣ sḫrw 'the matters, the ways' (s, ḫ, r, an unsounded w, roll, strokes) as at line "
        "79; Moldenke 'the condition (of her husband)'. hꜣy 'husband' (h, ꜣ, two reeds, the phallus sign approximated by "
        "D53, roll) as at line 30. pꜣy·st begins before Moldenke's numeral 109.")},
 {'w': 326, 'ln': 109,
  'l': "and-she · (was) · saying · to · majesty-his · life · prosperity · health",
  'i': "And she said to his majesty, life, prosperity, health,",
  'n': ("The papyrus writes ḏd·i; read ḏd. After ḏd (cobra, hand) comes the kneeling man, which would be the suffix "
        "'I' and has no place here; Moldenke lists the spelling 'by mistake?', and the sign is taken as an unsounded "
        "classifier. iw·st ḥr ḏd n ḥm·f 'and she said to his majesty': iw + subject + ḥr + infinitive.")},
 {'w': 334, 'ln': 109,
  'l': "cause · be-cut · the · cedar · and-one-shall · destroy(?)-it",
  'i': "'Have the cedar cut down, and let it be destroyed (?).'",
  'n': ("The print has sḥkḥk·f, where Moldenke 1898 reads seksek; read sksk·f 'destroy it (?)'. The signs are s, then "
        "the wick V28 ḥ over the basket k, twice, crossed sticks, a sign approximated by D40, and ·f; sksk 'destroy', "
        "a doubled verb with the classifiers of breaking and force, needs s where the print has ḥ. Whether the slip is "
        "the scribe's or the print's cannot be told from the print; the signs keep their values, and the reading is "
        "doubtful. Moldenke's sense 'to die' does not suit a verb with ·f 'it' as object. imi šꜥd pꜣ ꜥš 'cause the "
        "cedar to be cut': imi 'cause' + šꜥd 'cut' (the pool š, ꜥ, d, the hatched stick approximated by F37, the knife "
        "and a sign approximated by D40), the verb of line 67, as a passive sḏm·f with pꜣ ꜥš its subject. mtw·tw "
        "'and one shall …' (owl, t, w; t, w), the conjunctive with the impersonal ·tw, as at line 73, carries the "
        "command on.")},
 {'w': 340, 'ln': 109,
  'l': "and-one · (was) · causing · go · men · army · carrying · their · copper · to · cut · the · cedar",
  'i': "Soldiers were sent with their copper tools to cut down the cedar.",
  'n': ("iw·tw ḥr dit šmt rmṯ mšꜥ 'one had army men go', as at line 105 (mšꜥ again the bowman and the kneeling man "
        "only, with a dashed verse point after it). ḫr 'carrying, with' (the sign T28 ḫr, r, two strokes, roll), as at "
        "line 13. nꜣy·sn 'their' (n, ꜣ, two reeds, ·sn). ḥmt 'copper' (the ingot approximated by N34 as word-sign, "
        "a stroke, a small circle N33, strokes), the metal, here the copper axes and tools made of it; Moldenke reads "
        "khemt 'iron, bronze; weapons'. r šꜥd pꜣ ꜥš 'to cut the cedar'.")},
 {'w': 353, 'ln': 110,
  'l': "and-they · reaching · to · the · cedar",
  'i': "They reached the cedar,",
  'n': ("iw·sn spr r pꜣ ꜥš: iw + ·sn + an infinitive without ḥr. spr 'reach' (the rib approximated by F42 spr, r, "
        "legs), spr r as at line 32. Line 111 begins with r.")},
 {'w': 358, 'ln': 111,
  'l': "and-they · (were) · cutting · the · flower · which · heart · of · Bata · on-it",
  'i': "and they cut the flower on which Bata's heart was,",
  'n': ("The papyrus writes ḥꜣty·i; read ḥꜣty. As at line 71, the word 'heart' (the lion's forepart ḥꜣt, t, -y, the jar) "
        "is followed by the kneeling man, which would be the suffix 'my' (Moldenke there: 'added by a mistake'); it is "
        "taken as an unsounded classifier. iw·sn ḥr šꜥd tꜣ ḥrr 'they cut the flower': ḥrr (for ḥrrt) as at line 71. "
        "nty ḥꜣty n Bꜣtꜣ ḥr-r·st 'which the heart of Bata (was) on': nty + a clause without a verb, ·st taking up tꜣ "
        "ḥrr. Bꜣtꜣ is written here without the seated figure, a spelling Moldenke lists apart (Batau, 111). ḥr-r·st "
        "'on it': ḥr (face, r, stroke) and a second r before the suffix (the bolt, s, t), Moldenke's her er 'on, on "
        "top of'.")},
 {'w': 368, 'ln': 112,
  'l': "and-he · falling · dead · in · the · hour · small",
  'i': "and he fell dead on the instant.",
  'n': ("iw·f hꜣyt 'and he fell': iw + subject + infinitive without ḥr; ·f is Bata. hꜣyt 'fall, go down' (h, ꜣ, two "
        "reeds, t, legs) as at line 71. mwt 'die' (the owl drawn without a face and approximated, the man with a "
        "stick) as at line 43, set straight after hꜣyt: 'fell (and) died', 'fell dead'. m tꜣ wnwt šrit 'in the small "
        "hour', at once: wnwt 'hour' (the hare wn, n, the pot nw, t, the star, the sun, stroke) as at line 26; šrit "
        "'small' (the sparrow G37 šri as word-sign, t, roll), feminine with wnwt; Moldenke notes that only in this "
        "phrase is the sparrow read sherau.")},
 {'w': 375, 'ln': 112, 'p': True,
  'l': "now · as-for · after · land · bright · second · day · come-about",
  'i': "Now when the land grew light and a second day came about,",
  'n': ("In red: ḫr ir m-ḫt tꜣ ḥḏ snnw hrw ḫpr, the words of lines 8 and 60, the dawn of the next day. tꜣ (a stroke, "
        "the strip of land N16, a sign approximated by N23) is printed before ḥḏ, as at line 60; ḥḏ 'bright' (the mace "
        "T3 ḥḏ, the cobra ḏ, the sun, and the sun with rays N8). snnw 'second' (the numeral two with n), hrw 'day', "
        "ḫpr 'come about'. The red ends with ḫpr.")},
 {'w': 383, 'ln': 112,
  'l': "and · cut · the · cedar · and · Anubis · the · brother · elder · of · Bata · (was) · entering · into · his · house",
  'i': "the cedar having been cut down, Anubis, Bata's elder brother, went into his house,",
  'n': ("The papyrus writes npw; read Inpw. The reed that begins the name is missing (Moldenke: '[Ȧ]npu, by an "
        "oversight of the scribe'); the other signs are as at line 1 (n, the stool p, w, the seated god). iw šꜥd pꜣ ꜥš "
        "'the cedar having been cut': iw + a passive sḏm·f, a circumstance (šꜥd as at line 109; the verb begins before "
        "Moldenke's numeral 113). iw Inpw pꜣ sn ꜥꜣ n Bꜣtꜣ ḥr ꜥq: iw + noun subject + ḥr + infinitive. pꜣ sn ꜥꜣ n Bꜣtꜣ "
        "'the elder brother of Bata' (the arrowhead-sign sn with the kneeling man; the column ꜥꜣ). ꜥq r 'enter into' "
        "(the cormorant G35 ꜥq, q, legs), with r as at line 48. The story turns back to Anubis, left mourning at line "
        "75.")},
 {'w': 399, 'ln': 113,
  'l': "and-he · (was) · sitting · washing · hand-his",
  'i': "and he sat down and washed his hand,",
  'n': ("iw·f ḥr ḥms iꜥ ḏrt·f: two infinitives after one ḥr, as in ḥr in wꜣḥ m-bꜣḥ·st at line 85: 'he sat (and) washed "
        "his hand'. ḥms 'sit' (the well N41 ḥm, the bolt s, the man on a chair). iꜥ 'wash' (reed, ꜥ, the three ripples "
        "N35A as classifier), Moldenke's ȧâ. ḏrt·f 'his hand' (hand, t, stroke, ·f). Line 114 begins with ḥr.")},
 {'w': 404, 'ln': 114,
  'l': "and-one · (was) · giving · to-him · a · of · jug · of · beer",
  'i': "and he was given a jug of beer,",
  'n': ("iw·tw ḥr dit n·f 'one gave him'. wꜥ n ṯbw n ḥqt 'a jug of beer': wꜥ n + noun, the indefinite article; ṯbw "
        "'jug' (the rope ṯ, b, w, a jar approximated by W22, strokes) and ḥqt 'beer' (V28 ḥ, q, t, a jar approximated "
        "by W22), the words of line 73, where Bata told Anubis what a jug of beer would show him. A dashed verse point "
        "follows ḥqt.")},
 {'w': 413, 'ln': 114,
  'l': "and-it · (was) · making · froth",
  'i': "and it frothed.",
  'n': ("iw·f ḥr ir stf 'and it made froth': ·f is the jug (or its beer); ir 'make, do' (eye, r); stf 'froth, "
        "fermentation' (the bolt s, t, f, a sign approximated by D26, strokes), as at line 73. This is the sign Bata "
        "gave there.")},
 {'w': 417, 'ln': 115,
  'l': "and-one · (was) · giving · to-him · another · of · wine",
  'i': "He was given another, of wine,",
  'n': ("iw·tw ḥr dit n·f as at line 114. ky 'another' (basket k, two reeds y, the kneeling man) as at line 88, used "
        "as a noun; n irp 'of wine' (reed, r, p, an unsounded w, a jar approximated by W22), Moldenke's ȧrpu.")},
 {'w': 424, 'ln': 115,
  'l': "and-it · (was) · making · stench",
  'i': "and it turned foul.",
  'n': ("iw·f ḥr ir ḥwꜣwt 'it made foulness': ḥwꜣwt 'stench, foulness' (V28 ḥ, the lasso V4 wꜣ, ꜣ, w, t, a small sign "
        "approximated by Aa2, strokes), the group of line 96; Moldenke's ḥûaut 'stench'.")},
 {'w': 428, 'ln': 115,
  'l': "then-he · (was) · taking · his · weapons(?) · with · his · sandals · likewise · his · clothes · with · his · tools · of · work",
  'i': "Then he took his weapons (?) and his sandals, and likewise his clothes and his tools of work,",
  'n': ("wn·in·f (in red) ḥr iṯꜣ 'then he took' (iṯꜣ as at line 98, here without a suffix); papyrus page 13 begins "
        "inside iṯꜣ. pꜣy·f ḥꜥw 'his weapons (?)': V28 ḥ, ꜥ, w and a stick approximated by M3, Moldenke's hau "
        "'weapons, utensils'; it has the letters of ḥꜥw 'body' at line 83, but the wood classifier marks another word, "
        "here with the singular article, gear taken as a whole (?). A dashed verse point follows. ṯwy 'sandals' (the "
        "rope ṯ, w, two strokes y, two sandals S33, the hide approximated by F27): Moldenke reads tbuiu 'the two "
        "sandals', with a b the print does not show. nꜣy·f 'his' with plural nouns (n, ꜣ, two reeds, strokes, ·f), "
        "three times. ḥbsw 'clothes' as at line 94. ḫꜥw nw rꜣ-ꜥ 'tools of work': ḫꜥw (a hill-sign approximated by N28 "
        "ḫꜥ, ꜥ, w, the stick M3, strokes), Moldenke's khau 'instruments, utensils'; nw, the plural genitive 'of' (the "
        "pot nw and strokes); rꜣ-ꜥ 'work' (mouth, arm, stroke, the stick and strokes), the rꜣ-ꜥ of rꜣ-ꜥ-bꜣk at line 16; "
        "Moldenke says its stick is taken over from ḫꜥw. A dashed verse point follows ṯwy.")},
 {'w': 444, 'ln': 116,
  'l': "and-he · (was) · lifting · himself · to · journey · to · the · valley · the · cedar",
  'i': "and set out to journey to the Valley of the Cedar.",
  'n': ("iw·f ḥr fꜣi tw·f 'he lifted himself', he set out: fꜣi 'lift, carry' (f, ꜣ, the man with a basket on his head) "
        "with tw·f 'himself' (t, w, ·f), the reflexive object, as fꜣi st at line 91 with st. r mšꜥ 'to journey, march' "
        "(the owl with an arm G20 m, the pool š, ꜥ, the bent leg, legs, strokes), the word that, written with "
        "classifiers only, means 'army' at lines 105 and 110. r tꜣ int pꜣ ꜥš 'to the Valley of the Cedar'. The part "
        "ends here, at the first sentence end on papyrus page 13; iw·f ḥr ꜥq r pꜣ … begins part 07.")},
]
