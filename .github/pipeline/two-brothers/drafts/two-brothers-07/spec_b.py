"""Drafter's decisions, Moldenke lines 126-133 (established words w179-w330). Words not listed here use gen.COMMON
(+ spec_a.COMMON_EXTRA)."""

N_TO = ('n', 'en', 'p:n', 'n:0')          # the preposition 'to, for' (not the genitive)
HATY_F = ('ḥꜣty·f', 'hatief', 'p:ḥꜣt c:t p:y s:·f d d', 'ḥꜣty:0..2,4..5 ·f:3')   # ·f before the heart-jar
QBH = ('qbḥ', 'qebeh', 'p:q p:b d d d', 'qbḥ:0..4')
IM = ('im', 'im', 'p:i p:m', 'm:0..1')

WORDS = {
    # l. 126
    180: HATY_F,
    183: ('gnn', 'genen', 'p:g d p:n p:n d d d', 'gnn:0..6'),
    192: ('gꜣy', 'gay', 'p:g p:ꜣ p:y p:y d d', 'gꜣy:0..5'),
    195: QBH,
    197: ('ḥꜣty', 'hati', 'p:ḥꜣt c:t p:y d', 'ḥꜣty:0..3'),
    # l. 127
    202: ('im·f', 'imef', 'p:i p:m s:·f', 'm:0..1 ·f:2'),
    204: ('swri·f', 'surief', 'p:s p:wr c:r p:i d d s:·f', 'swri:0..5 ·f:6'),
    207: HATY_F,
    216: ('wn·n·f', 'wenenef', 'p:wn c:n p:n s:·f', 'wnn:0..1 sḏm·n·f:2 ·f:3'),
    219: ('qni', 'qeni', 'p:q p:n p:i d d d', 'qni:0..5'),
    # l. 128
    225: ('ḏdt', 'djedet', 'p:ḏ p:d p:t d d', 'ḏd:0..4'),
    229: ('iry', 'iri', 'p:i p:r p:y d d d', 'iry:0..5'),
    230: ('im·sn', 'imsen', 'p:m p:i s:·s s:n d', 'm:0..1 ·sn:2..4'),
    235: N_TO,
    # l. 129
    244: ('wꜥ', 'wa', 'p:wꜥ c:ꜥ d d', 'wꜥ:0..3'),
    246: ('kꜣ', 'ka', 'p:kꜣ d d', 'kꜣ:0..2'),
    250: ('inw', 'inu', 'p:i p:in c:n p:nw c:w d', 'inw:0..5'),
    255: ('rḫ·tw', 'rekhtu', 'p:r p:ḫ d s:·t s:w', 'rḫ:0..2 ·tw:3..4'),
    257: ('sḫrw', 'sekheru', 'p:s p:ḫ p:r d d', 'sḫr:0..4'),
    # l. 130
    259: ('ḥms·kwi', 'hemesekui', 'p:ḥm p:z d s:·k s:w s:i', 'ḥms:0..2 ·kwi:3..5'),
    261: ('psd', 'pesed', 'p:p p:z p:d d d d', 'psd:0..5'),
    262: ('i.irt', 'iiret', 'p:i d p:ir c:r p:t', 'ir:0..4'),
    264: ('šw', 'shu', 'p:šw c:w d d', 'šw:0..3'),
    266: ('wbn', 'weben', 'p:w p:b p:n d d', 'wbn:0..4'),
    267: ('iw·n', 'iuen', 'p:i p:w s:·n d', 'iw:0..1 ·n:2..3'),
    271: ('tꜣy·i', 'tayi', 'p:t p:ꜣ p:y p:y s:·i', 'pꜣy:0..3 ·i:4'),
    273: IM,
    # l. 131
    276: ('wšbt', 'weshebet', 'p:w p:š p:b p:t d d', 'wšb:0..5'),
    283: ('tw·tw', 'tutu', 'p:t p:w s:·t s:w d', 'tw:0..1 ·tw:2..4'),
    284: ('im', 'im', 'p:i p:m d', 'm:0..2'),
    290: ('nkt', 'neket', 'p:n p:k p:t d d d', 'nkt:0..5'),
    # l. 132
    296: ('fꜣi', 'fai', 'p:f p:ꜣ d', 'fꜣi:0..2'),
    297: ('tw·k', 'tuk', 'p:t p:w s:·k', 'tw:0..1 ·k:2'),
    299: ('ḥḏ', 'hedj', 'p:ḥḏ d', 'ḥḏ:0..1'),
    300: ('nbw', 'nebu', 'l:nbw', 'nbw:0'),
    304: N_TO,
    315: ('biꜣt', 'biat', 'p:b p:i p:ꜣ p:t d d', 'biꜣt:0..5'),
    317: ('mtw·tw', 'metutu', 'p:m p:t p:w s:·t s:w', 'mtw:0..2 ·tw:3..4'),
    # l. 133
    318: ('nhm', 'nehem', 'p:n p:h d p:m d d d d d', 'nhm:0..8'),
    330: ('dmi', 'demi', 'p:d p:mi c:i d d d d', 'dmi:0..6'),
}

RESTORED = {}

ST_F = {'reading': 'st·f', 'say': 'setef', 'roles': 'l:st c:t d d d s:·f', 'morph': 'st:0..4 ·f:5', 'q': ''}
M_DI = {'reading': 'm-di', 'say': 'em-di', 'roles': 'p:m p:di p:m', 'morph': 'm-di:0..2', 'q': ''}

GROUPS = {
    210: [([(210, 0, 3), (211, 0, 3)], ST_F)],
    226: [([(226, 0, 2), (227, 0, 1)], M_DI)],
}

UNITS = [
 {'w': 184, 'ln': 126,
  'l': "and · Anubis · his · brother · elder · (was) · taking · the · bowl · of · water · cool · which · heart · of · his · brother · younger · in-it",
  'i': "Anubis, his elder brother, took the bowl of cool water in which his younger brother's heart was,",
  'n': ("iw Inpw pꜣy·f sn ꜥꜣ ḥr iṯꜣ: iw + noun subject + ḥr + infinitive; Inpw (reed, n, the stool p, w, the seated "
        "god) as at line 1. iṯꜣ 'take' (reed, the duckling G47 ṯꜣ, ꜣ, a sign approximated by D40) as at line 115. pꜣ "
        "gꜣy 'the bowl', as at line 124 but with plural strokes, which Moldenke calls 'plural for the singular'. qbḥ "
        "again without ḥ, here with the lying roll. nty ḥꜣty n pꜣy·f sn šri im·f 'which the heart of his younger "
        "brother (was) in': nty + a clause without a verb; ·f in im·f (reed, owl, ·f) takes up pꜣ gꜣy, as ẖr·f takes "
        "up pꜣ ꜥš at line 119. ḥꜣty is written here without the kneeling man.")},
 {'w': 203, 'ln': 127,
  'l': "and-he · drank-he · it",
  'i': "and he drank it,",
  'n': ("iw·f swri·f sw 'and he drank it': swri 'drink' (the bolt s, a swallow-like bird approximated by G36 wr, r, reed, "
        "water, the man with hand to mouth) as at line 7, with ·f; sw 'it' (the plant M23 sw, w), the dependent pronoun "
        "as object, the water. The subject is written twice, in iw·f and in swri·f, and there is no ḥr: not the usual "
        "iw·f ḥr sḏm but iw + a sḏm·f (?). 'He' is Bata, who drinks the water his heart lies in, from the bowl Anubis "
        "holds.")},
 {'w': 206, 'ln': 127,
  'l': "and · heart-his · standing · at · place-its",
  'i': "and his heart stood in its place,",
  'n': ("iw ḥꜣty·f ꜥḥꜥ r st·f: iw + noun subject + infinitive (or stative). ꜥḥꜥ 'stand' (the pillar P6 ꜥḥꜥ, ꜥ, legs). "
        "r st·f 'at its place': st 'place' (the seat Q1 st, t, the house) as at line 70, then t, w and ·f, printed as "
        "a group of their own, Moldenke's tuf: the feminine t written again, with an unsounded w, before the suffix, a "
        "Late Egyptian spelling (as m-di·f at line 96); joined here, since the suffix belongs to st. The heart is back "
        "in Bata's body.")},
 {'w': 212, 'ln': 127,
  'l': "and-he · (was) · becoming · like · had-been-he",
  'i': "and he became as he had been.",
  'n': ("iw·f ḥr ḫpr mi wn·n·f 'he became as he had been': ḫpr 'become'; mi 'like, as' (the jug W19 mi, reed) before "
        "a verb form; wn·n·f (the hare wn, n; n; ·f), the old sḏm·n·f of wnn 'be', 'he had been'. Moldenke files it as "
        "un-en-f, wn 'to be' with n bringing in the subject.")},
 {'w': 217, 'ln': 127,
  'l': "then · one · embracing · one · of-them",
  'i': "Then they embraced each other,",
  'n': ("wn·in (in red; the underline runs under n, reed and n, not under the hare) wꜥ qni wꜥ im·sn 'then one embraced "
        "one of them', each the other: wꜥ … wꜥ 'the one … the other' (harpoon, ꜥ, stroke), the first the subject of "
        "wn·in, with no ḥr before the infinitive. qni 'embrace' (q, n, reed, an unsounded w, the embracing arms D32, a "
        "sign approximated by D40) is Moldenke's qenȧu 'to embrace'. im·sn 'of them' (reed, owl, ·sn).")},
 {'w': 222, 'ln': 128,
  'l': "and · one · (was) · speaking · with · his · companion · of-them",
  'i': "and each talked with the other.",
  'n': ("The papyrus writes m-di m; read m-di. Moldenke notes that the scribe wrote em du em by mistake: the owl after "
        "m-di 'with' (owl, the giving hand) is a slip, printed as a group of its own, joined here to m-di and left out "
        "of the reading. The papyrus also writes mi·sn; read im·sn: the owl stands before the reed, the signs of im "
        "transposed by the scribe (Moldenke). iw wꜥ ḥr ḏdt 'one spoke': ḏdt 'speak' (the tall ḏ-sign approximated by "
        "I10, d, t, a short stroke, the man with hand to mouth) as at line 108; a dashed verse point follows. pꜣy·f iry "
        "'his companion': iry (reed, r, two strokes, a seated figure with a forked stick approximated by A47, the roll, "
        "a kneeling man approximated by A1), Moldenke's ȧri 'companion', the word for Bata's wife at line 83, here "
        "'fellow'.")},
 {'w': 231, 'ln': 128, 'p': True,
  'l': "then · Bata · (was) · saying · to · his · brother · elder",
  'i': "Then Bata said to his elder brother,",
  'n': ("wn·in (in red; again the underline runs under n, reed and n only) Bꜣtꜣ ḥr ḏd n pꜣy·f sn ꜥꜣ: wn·in + noun "
        "subject + ḥr + infinitive. Bata's speech runs to the end of the part.")},
 {'w': 239, 'ln': 129,
  'l': "look · I · (shall-be) · becoming · as · one · of · bull · great · and-he · in · colour(?) · every · fine",
  'i': "'Look, I shall turn into a great bull with every fine colour (?),",
  'n': ("ptr 'look!' (the group of line 118, with its thin stick), 'see' calling attention, Moldenke's 'behold!'. iw·i "
        "ḥr ḫpr m 'I shall become': iw + subject + ḥr + infinitive, in a plan for the future, where the Third Future "
        "iw·i r ḫpr is expected; ḥr is written for r, as in iw·i ḥr wpt 'I shall be judged' at line 58 (?). wꜥ n kꜣ ꜥꜣ "
        "'a great bull': wꜥ n, the indefinite article, wꜥ (harpoon, ꜥ, stroke) here with the kneeling man as "
        "classifier, 'one (being)'; kꜣ 'bull' (the arms D28 kꜣ, the phallus sign approximated by D53, the bull) as at "
        "line 80; ꜥꜣ 'great' (the column O29, roll). iw·f m inw nb nfr 'he being in every fine colour': iw + subject + "
        "adverbial phrase, after an indefinite noun a relative clause, 'that has every fine colour'. inw (reed, the fish "
        "K1 in, n repeated, the pot nw for the w, w, the tress D3) is Moldenke's ȧnnu 'colour'; the tress (hair, skin) suits the colour of "
        "a hide. The reading is not sure. nb with its Late Egyptian t; nfr (F35, f, r).")},
 {'w': 253, 'ln': 129,
  'l': "and · not · will-know-one · his · ways",
  'i': "whose nature (?) no one will know.",
  'n': ("iw nn rḫ·tw pꜣy·f sḫrw 'and one will not know his ways': iw (reed, chick) + nn (for bn) + the sḏm·f with the "
        "impersonal ·tw (r, ḫ, the roll; t, w), the negative of the future; after an indefinite noun the iw-clause works "
        "as a relative clause, 'whose ways one will not know'. sḫrw 'ways, matters' (s, ḫ, r, roll, strokes) as at line "
        "108, here his nature, what kind of creature he is (?); Moldenke 'works, plans; condition'.")},
 {'w': 258, 'ln': 130,
  'l': "and-you-shall · sit-I(?) · on · back · when · the · sun · (is) · rising",
  'i': "And you shall sit on my back (?) when the sun rises,",
  'n': ("The papyrus writes psd with two classifiers too many; read psd 'back'. After p, the bolt s, d and the hatched "
        "stick approximated by F37 (the spine, the proper classifier) come the knife and a sign approximated by D40, "
        "which Moldenke says were 'added by a mistake of the scribe'; they are left unsounded. mtw·k 'and you shall' "
        "(owl, t, w, ·k), the conjunctive carrying on Bata's plan. ḥms·kwi: ḥms 'sit' (N41 ḥm, the bolt, the man on a "
        "chair approximated by A50) is followed by k, w and the kneeling man, the stative ending ·kwi 'I (am) …', "
        "Moldenke's kuȧ 'I, me'. After mtw·k this gives no good sense ('and you shall — I seated'); the sense wants "
        "'you shall sit on my back': perhaps the k is ·k 'you', and the w and the kneeling man are a misplaced ·i 'my' "
        "that belongs to psd. Kept as printed, doubtful. ḥr psd 'on (the) back': the word is written with the hand d, not the cobra ḏ of psḏt 'Ennead'. i.irt pꜣ šw ḥr wbn 'when the sun rises': i.irt "
        "(reed, the man with hand to mouth, eye, r, t), Moldenke's ȧrt 'make, do' with a prothetic ȧ, is taken as ir "
        "'when, if' written with the prothetic reed, like the auxiliary i.ir, and a t, before the First Present pꜣ šw "
        "ḥr wbn 'the sun is rising' (?). pꜣ šw 'the sun' (the feather H6 šw, w, the sun, the seated god) as at line 47; "
        "Moldenke reads the god Shu. wbn 'rise' (w, b, n, the sun, the god) as at line 58; Moldenke says its god is "
        "taken over from the word before.")},
 {'w': 267, 'ln': 130,
  'l': "we · (shall-be) · in · the · (place) · which · my · wife · there · return(?) · for-me · answer",
  'i': "and we shall be where my wife is, and an answer will be given back for me (?).",
  'n': ("iw·n m pꜣ nty tꜣy·i ḥmt im 'we (shall be) in the (place) where my wife is': iw + ·n 'we' (reed, w, n, "
        "strokes) + an adverbial phrase, future in sense. pꜣ nty … im 'that which … there': the relative nty with im "
        "'there' (reed, owl) at the end of its clause, Moldenke's pa enti … ȧm 'where'. tꜣy·i ḥmt 'my wife' (t, ꜣ, two "
        "reeds, ·i; the well ḥm, t, the seated woman). ꜥn n·i wšbt: ꜥn 'turn back, give back' (ꜥ, n, legs) with n·i "
        "'for me' and wšbt 'answer' (w, the pool š, b, t, crossed strokes, the man with hand to mouth), the words ꜥn "
        "n·f wšbt of line 81; wšbt also as at line 72, where Bata said the wrong done to him would be answered. Taken "
        "as a passive sḏm·f, 'an answer shall be given back for me': Bata will have redress from his wife (?). "
        "Moldenke reads ꜥn as 'again' and wšbt as 'to ask'. Doubtful. A dashed verse point follows.")},
 {'w': 277, 'ln': 131,
  'l': "and-you-shall · (be) · taking-me · to · the · (place) · which · one · (is) · there",
  'i': "And you shall take me to where his majesty is,",
  'n': ("The papyrus writes im with the seated king after it; read im 'there'. Moldenke says the classifier is carried "
        "over from tw·tw, the word before; im stands alone, with no suffix, 'there'. mtw·k ḥr iṯꜣ·i 'and you shall take me': the conjunctive "
        "with ḥr after it, as at line 72; iṯꜣ 'take' with ·i 'me' (the kneeling man), the suffix as object of the "
        "infinitive. r pꜣ nty tw·tw im 'to the (place) where one is': tw·tw (t, w; t, w; the seated king) is the First "
        "Present with the impersonal ·tw, 'one is', and the king's figure shows that 'one' is the king, as with iw·tw "
        "at lines 94 and 108; Moldenke's tutu 'his majesty is'. English gives 'his majesty'.")},
 {'w': 285, 'ln': 131,
  'l': "because · one-(will) · do · for-you · things · all · good",
  'i': "for every good thing will be done for you,",
  'n': ("pꜣ wn 'because' (two groups, as at line 70). iw·tw irt n·k nkt nb nfr 'one will do for you every good thing': "
        "iw·tw + the infinitive irt (eye, r, t) without r, the Third Future written without its r, as at line 121; ·tw "
        "is the impersonal 'one', which English gives as a passive. nkt 'thing' (n, k, t, roll, crossed strokes, "
        "strokes) as at line 69; nb with its Late Egyptian t; nfr.")},
 {'w': 293, 'ln': 131,
  'l': "and · one · (will-be) · loading · you · with · silver · gold · because-of · your · taking-me · to · Pharaoh · life · prosperity · health",
  'i': "and you will be loaded with silver and gold for bringing me to Pharaoh, life, prosperity, health,",
  'n': ("ḫr (Aa1, r) 'and', carrying on. iw·tw ḥr fꜣi tw·k 'one will load you': iw·tw with ḥr, again where the Third "
        "Future's r is expected (?); fꜣi 'lift, carry, load' (f, ꜣ, the man with a basket on his head) as at line 116, "
        "with tw·k 'you' (t, w, ·k), the dependent pronoun as object, as at line 48. m ḥḏ nbw 'with silver (and) gold': "
        "ḥḏ 'silver' (the mace T3 ḥḏ with the bead-collar S12 as classifier), 'the white (metal)', and nbw 'gold' (the "
        "collar S12 alone as word-sign), set side by side with no word for 'and'; Moldenke's ḥez 'silver, literally "
        "white gold'. ḥr pꜣy·k iṯꜣ·i 'because of your taking me': ḥr 'because of', the possessive article with an "
        "infinitive, as pꜣy·k iit at line 70. n pr-ꜥꜣ 'to Pharaoh', with the wish.")},
 {'w': 309, 'ln': 132,
  'l': "because · I · (shall-be) · becoming · as · wonder · great",
  'i': "for I shall become a great marvel,",
  'n': ("pꜣ wn 'because'. iw·i ḥr ḫpr m biꜣt ꜥꜣ 'I shall become a great wonder', as iw·i ḥr ḫpr m at line 129. biꜣt "
        "'wonder, marvel' (b, reed, ꜣ, t, a cup approximated by W10, and an outlined wedge approximated by N29, which "
        "Moldenke's sign list gives only as a classifier of this word) is Moldenke's bȧat 'wonder, astonishment, "
        "prodigy'.")},
 {'w': 317, 'ln': 132,
  'l': "and-one-shall · rejoice · for-me · in · the · land · all-of-it",
  'i': "and there will be rejoicing over me in the whole land.",
  'n': ("mtw·tw nhm n·i 'and one shall rejoice over me': the conjunctive with the impersonal ·tw (owl, t, w; t, w), as "
        "at line 109; Moldenke's em tutu. nhm 'rejoice' (n; h with ꜣ, the ꜣ not sounded; m; an unsounded w; the man with "
        "hand to mouth, the kneeling man, the seated woman, strokes) as at line 107, where the land rejoiced over Bata's "
        "wife; pꜣ tꜣ ḏr·f 'the whole land' as there.")},
 {'w': 324, 'ln': 133,
  'l': "and-you-shall · (be) · going · for-you · to · your · village",
  'i': "And you shall go away to your village.'",
  'n': ("mtw·k ḥr šmt n·k 'and you shall go away': the conjunctive with ḥr; šmt 'go' (pool, owl, t, legs) with n·k, the "
        "reflexive dative after a verb of motion, as n·i at line 70. r pꜣy·k dmi 'to your village': dmi 'town, village' "
        "(the hand d, the jug W19 mi, reed, t, a sign approximated by N23, stroke, the town sign) as at line 18. Bata's "
        "words end here; the red ḫr ir m-ḫt that follows opens the next part.")},
]
