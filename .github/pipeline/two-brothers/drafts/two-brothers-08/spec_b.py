"""Drafter's decisions, Moldenke lines 144-154 (established words w192-w418). Words not listed here use gen.COMMON
(+ spec_a.COMMON_EXTRA)."""

N_TO = ('n', 'en', 'p:n', 'n:0')          # the preposition 'to, for, by, because of, of' (not the genitive)
NUM2 = {'reading': 'snwy', 'say': 'senui', 'roles': 'n:snwy', 'morph': 'sn:0', 'num': 2, 'q': ''}
N_GEN = {'reading': 'n', 'say': 'en', 'roles': 'p:n', 'morph': 'ny:0', 'q': ''}

WORDS = {
    # l. 144
    207: N_TO,
    211: N_TO,
    # l. 145
    232: ('ḥnꜥ·st', 'henaset', 'p:ḥ p:n p:ꜥ s:·s s:t', 'ḥnꜥ:0..2 ·st:3..4'),
    # l. 146
    235: ('wdḥw', 'wedehu', 'p:wd p:ḥ p:w d d', 'wdḥw:0..4'),
    250: N_TO,
    256: ('ꜥrq', 'areq', 'p:ꜥ p:r p:q d d', 'ꜥrq:0..4'),
    258: N_TO,
    # l. 147
    267: ('ḏd·f', 'djedef', 'p:ḏ p:d s:·f', 'ḏd:0..1 ·f:2'),
    270: ('sḏm·f', 'sedjemef', 'p:sḏm c:m d s:·f', 'sḏm:0..2 ·f:3'),
    277: ('imi', 'imi', 'p:i p:m c:m d d', 'imi:0..4'),
    278: ('im·i', 'imi', 'p:im c:m d d s:·i', 'im:0..3 ·i:4'),
    279: N_TO,
    281: ('ms', 'mes', 'p:ms d c:s d d', 'ms:0..4'),
    # l. 148
    295: ('n·f', 'nef', 'p:n s:·f', 'n:0 ·f:1'),
    296: ('iw·tw', 'iutu', 'p:i p:w s:·t s:w d', 'iw:0..1 ·tw:2..4'),
    298: ('šnt', 'shenet', 'p:šn p:t d d', 'šni:0..3'),
    299: N_TO,
    306: ('ḥꜣty', 'hati', 'p:ḥꜣt c:t p:y d d', 'ḥꜣty:0..4'),
    # l. 149
    319: ('m-ḫt', 'em-khet', 'p:m p:ḫt c:ḫ', 'm-ḫt:0..2'),
    328: ('is', 'is', 'p:i p:s d d', 'is:0..3'),
    332: ('wdnw', 'wedenu', 'p:w p:d p:n c:nw c:w d d d', 'wdnw:0..7'),
    # l. 150
    342: ('swtnw', 'sutenu', 'p:sw p:t p:n c:nw c:w d d', 'swtnw:0..6'),
    343: ('tp', 'tep', 'l:tp c:p d', 'tp:0..2'),
    # l. 151
    359: ('di', 'di', 'p:di', 'rdi:0'),
    360: ('mꜣꜥt·f', 'maatef', 'p:mꜣ p:ꜥ p:t d d s:·f', 'mꜣꜥ:0..4 ·f:5'),
    365: ('rmn', 'remen', 'p:r p:mn c:n d d', 'rmn:0..4'),
    370: ('ktkt', 'ketket', 'p:k p:t p:k p:t d d', 'ktkt:0..5'),
    372: ('nḥb·f', 'nehebef', 'p:nḥ c:ḥ p:b d s:·f', 'nḥb:0..3 ·f:4'),
    # l. 152
    377: ('n·f', 'nef', 'p:n s:·f', 'n:0 ·f:1'),
    378: ('ḏf', 'djef', 'p:ḏ p:f d d', 'ḏf:0..3'),
    380: ('snf', 'senef', 'p:z p:n d d', 'snf:0..3'),
    381: ('r-gs', 'er-ges', 'p:r p:gs', 'r-gs:0..1'),
    383: ('sr', 'ser', 'l:sr', 'sr:0'),
    384: ('nšw', 'neshu', 'p:n p:š p:w d d d', 'nšw:0..5'),
    # l. 153
    399: ('ṯryꜣ', 'tjerya', 'p:ṯ p:i p:y p:r d p:i p:ꜣ d', 'ṯryꜣ:0..7'),
    414: ('rd', 'red', 'p:r p:d d d', 'rd:0..3'),
    416: ('šwꜣb', 'shuab', 'p:šꜣ c:ꜣ p:wꜣ c:ꜣ p:b d d', 'šwꜣb:0..6'),
    # l. 154
    418: ('ꜥꜣyw', 'aayu', 'p:ꜥꜣ c:ꜥ c:ꜣ p:y p:y p:w d d', 'ꜥꜣ:0..7'),
}

# Moldenke's brackets in wn·in·st (l. 146) cover only the s and t; the bracketed n of l. 146 (w258) is whole.
RESTORED = {247: [5, 6]}

def _join(reading, say, roles, morph):
    return {'reading': reading, 'say': say, 'roles': roles, 'morph': morph, 'q': ''}

M_RA = _join('m-rꜥ', 'em-ra', 'p:m p:r p:ꜥ d', 'm-rꜥ:0..3')
M_DD = _join('m-ḏd', 'em-djed', 'p:m p:ḏ p:d', 'm-ḏd:0..2')

GROUPS = {
    194: [([(194, 0, 1), (195, 0, 3)], M_RA)],
    260: [([(260, 0, 1), (261, 0, 2)], M_DD)],
    # the numeral 2 and the n after it are printed as one group: divided, 2 + the genitive n
    379: [([(379, 0, 1)], NUM2), ([(379, 1, 2)], N_GEN)],
    385: [([(385, 0, 1)], NUM2), ([(385, 1, 2)], N_GEN)],
}

UNITS = [
 {'w': 199, 'ln': 144,
  'l': "then · the · noble-lady · (was) · fearing · to · excellence · twice · because-of · the · account · which-told-she · to · her · husband",
  'i': "Then the Noble Lady was very much afraid because of the account she had given her husband.",
  'n': ("wn·in (in red) tꜣ šps ḥr snd: snd 'fear' (s, n, the hand d, an unsounded w, a lying bird approximated by "
        "G54, the man with hand to mouth), the Late Egyptian spelling of snḏ with d, as at line 29. r iqr sp-sn 'very "
        "much'. n pꜣ smi 'because of the account': n 'because of'; smi 'report, account' (s, the jar W19 mi, two reeds, "
        "the man with hand to mouth) as at line 103. i.ḏd·st n pꜣy·st hꜣy 'which she had told her husband': the "
        "relative form i.ḏd with ·st 'she' as its subject (the t printed over the n); her husband is Pharaoh, and the "
        "account is what she told him of the cedar (?). Read the other way, as i.ḏd n·st pꜣy·st hꜣy 'which her "
        "husband told her', the account would be Bata's words; but the signs stand in the order ḏd, s, t, n. hꜣy "
        "'husband' (h, ꜣ, two reeds, a sign approximated by D53, roll) as at line 108.")},
 {'w': 214, 'ln': 145, 'p': True,
  'l': "then-he · (was) · going-out · from · the · pure-place(?)",
  'i': "Then he went out of the pure place (?).",
  'n': ("wn·in·f (in red) ḥr pr m tꜣ wꜥbt: pr 'go out' (the house O1 pr, r, legs), the infinitive of pri; m 'from'; "
        "wꜥbt as at line 140. 'He' is the bull.")},
 {'w': 220, 'ln': 145,
  'l': "and · majesty-his · life · prosperity · health · (was) · sitting · (and) · making · day · good · together · with-her",
  'i': "His majesty, life, prosperity, health, sat and made holiday with her,",
  'n': ("iw ḥm·f ꜥnḫ wḏꜣ snb ḥr ḥms ḥr irt hrw nfr: iw (reed, the quail chick) + noun subject + ḥr + infinitive, "
        "then a second ḥr + infinitive, 'sat (and) made'. irt hrw nfr 'make a good day', keep holiday, feast: hrw "
        "'day' (h, r, w, sun, stroke), nfr 'good' (F35 nfr, f, r). r ḥnꜥ·st 'together with her': r, printed under the r "
        "of nfr, and ḥnꜥ 'with' (the wick V28 ḥ, n, the arm ꜥ) with ·st; Moldenke reads er ḥenâ 'together with' as one "
        "phrase.")},
 {'w': 233, 'ln': 145,
  'l': "and-she · at · table · of · majesty-his · life · prosperity · health",
  'i': "and she was at the table of his majesty, life, prosperity, health,",
  'n': ("iw·st ḥr wdḥw: iw + subject + a phrase with ḥr 'at, upon', a clause without a verb, 'she being at the table'. "
        "wdḥw 'offering-table, table' (a tall staff approximated by V24, the wick ḥ, w, a small vessel "
        "approximated by W22, strokes), Moldenke's utḥu 'table'; the staff, whose value is wḏ, writes wd in this "
        "word, which has d, not ḏ. n ḥm·f 'of his majesty', "
        "the genitive n.")},
 {'w': 241, 'ln': 146,
  'l': "and-one · good · with-her · to · excellence · twice",
  'i': "and his majesty was very kind (?) to her.",
  'n': ("iw·tw nfr m-di·st: iw·tw with the seated king, Moldenke's autu 'his majesty was', and nfr 'good', a stative "
        "of quality: 'one was good with her', the king was pleased with her, kind to her (?). m-di·st 'with her' (owl, "
        "the giving hand, s, s, t), printed with its t over the r that follows.")},
 {'w': 247, 'ln': 146,
  'l': "then-she · (was) · saying · to · majesty-his · life · prosperity · health · cause · swear · to-me · by · god · saying",
  'i': "Then she said to his majesty, life, prosperity, health, 'Swear to me by God, saying,",
  'n': ("wn·in·st ḥr ḏd n ḥm·f (wn·in·st in red: hare, n, reed, n, the bolt, s, t; the s and t are printed in square "
        "brackets, supplied by Moldenke from the context, and he notes that ḥr is written in modern ink). imi ꜥrq 'cause "
        "(an oath to be) sworn', 'swear': imi 'cause!' (reed, owl, the owl with an arm G20) as at line 12, with ꜥrq "
        "'swear' (ꜥ, r, q, an unsounded w, the looped cord approximated by V12) as at line 65, here with no subject "
        "written (?). n·i 'to me': n and the seated woman as ·i, the queen speaking; Moldenke notes that the original "
        "may have the seated man. n nṯr 'by God', the n of the oath, as ꜥrq n at line 65: this n is printed in square "
        "brackets, and Moldenke says a wrong sign was added here in modern ink, so it is doubtful. nṯr 'god' (the flag "
        "R8, the seated god). m-ḏd 'saying' (two groups, joined) brings in the words of the oath.")},
 {'w': 262, 'ln': 146,
  'l': "as-for · the · (thing) · which · I · (will) · to · say-it · I · (will) · to · hear-it · for-her",
  'i': "\"As for what I (?) shall say, I will listen to it for her.\"'",
  'n': ("ir pꜣ nty iw·i r ḏd·f 'as for that which I shall say': ir 'as for' (reed, r) puts the phrase first; pꜣ nty + "
        "the Third Future iw·i r ḏd·f (reed, w, the kneeling man; r; ḏ, d, ·f), with ·f 'it' taking up pꜣ nty. iw·i r "
        "sḏm·f n·st 'I shall hear it for her': the Third Future again (iw + subject + r + infinitive, 'shall'); sḏm "
        "'hear, listen to' (the ear F21 sḏm, m, roll; the ear printed small under the r), ·f 'it', n·st 'for her'. The "
        "oath is put in the king's mouth, 'I will listen to it for her'; the first iw·i, where 'she' is expected, "
        "may be the queen's own words running into the oath, or a slip (?).")},
 {'w': 272, 'ln': 147,
  'l': "and-he · (was) · hearing · which-said-she · all",
  'i': "And he listened to all that she said.",
  'n': ("iw·f ḥr sḏm 'he listened to' (ear, owl, the upright roll Y1A). i.ḏd·st nbt 'all that she said': the relative "
        "form i.ḏd with ·st, as at line 144, used as a noun, and nb 'all' with its Late Egyptian t (the basket V30, t), "
        "Moldenke's nebt.")},
 {'w': 277, 'ln': 147,
  'l': "let · I-eat(?) · of · the · liver · of · this · bull",
  'i': "'Let me eat of the liver of this bull,",
  'n': ("imi 'let!' (reed, owl, the owl with an arm), the imperative of line 146, here followed by t and w, which "
        "Moldenke reads as a form ȧmmâtu; taken as unsounded (?). im·i 'that I eat (?)': the "
        "crossed plank Z11 im, owl m, an unsounded w, the man with hand to mouth, and the seated woman as ·i 'I', the "
        "queen; Moldenke reads ȧmu 'to eat'. A verb im 'eat' has not been met before in the tale, and the reading rests "
        "on him and the sense (?). n tꜣ ms 'of the liver': n 'of, from' (Late Egyptian n for m), taking a part; ms "
        "'liver' (a sign approximated by F31 ms, stroke, s, the flesh classifier approximated by F51, strokes), "
        "Moldenke's mesu 'liver'; tꜣ shows it is feminine, its t not written. n pꜣy kꜣ 'of this bull': pꜣy 'this' (pꜣ, "
        "ꜣ, two strokes), the demonstrative, and kꜣ, the bull E1 alone.")},
 {'w': 285, 'ln': 148,
  'l': "because · not · he-will · to · do · thing · said-she · speaking · to-him",
  'i': "for he will not do anything (useful)', she said to him.",
  'n': ("pꜣ wn 'because' (two groups, as at line 131). nn iw·f r irt nkt 'he will not do anything': the negative "
        "Third Future; nn (the arms D35, n) stands for Late Egyptian bn, as in the earlier parts; irt nkt 'do a "
        "thing' (nkt: n, k, t, roll, crossed strokes, strokes, as at line 131), he is good for nothing (?). i.n·st "
        "'she said' (reed, the man with hand to mouth, n, the bolt, s, t), the old verb in 'say', after the words "
        "quoted, as i.n·f at line 121. ḥr ḏd n·f 'speaking to him': ḥr + infinitive.")},
 {'w': 296, 'ln': 148,
  'l': "and-one · (was) · grieving · because-of · the · (thing) · said-she · to · excellence · twice",
  'i': "His majesty was very much grieved at what she said,",
  'n': ("The print has iw·tw with the seated woman after it, a misprint (?) for the seated king of Moldenke's Glossary "
        "(his autu 'his majesty was'): read iw·tw 'one', the king, as at lines 138 and 146. Both "
        "readers saw the woman, so a slip of the scribe is also possible; the sign is unsounded either way and stays "
        "as printed. iw·tw ḥr šnt 'one grieved': šnt (the cord approximated by V7 šn, t, two strokes, a bent man "
        "holding something up approximated by A24), the infinitive of šni 'be troubled, grieve', as at line 68; "
        "Moldenke's shenti 'to be grieved'. n pꜣ i.n·st 'because of what she said': pꜣ + i.n·st, 'that which she "
        "said', as pꜣ i.ḏd at line 102.")},
 {'w': 305, 'ln': 148,
  'l': "and · heart · of · Pharaoh · life · prosperity · health · sore · for-him · to · excellence · twice",
  'i': "and Pharaoh's heart was very sore (?) for him.",
  'n': ("iw ḥꜣty n pr-ꜥꜣ ꜥnḫ wḏꜣ snb sḫm n·f r iqr sp-sn, the words used of the men's hearts for Bata at line 81: iw "
        "(reed and a small bird approximated by G43) + noun subject + stative. ḥꜣty 'heart' (the lion's forepart ḥꜣt, t, "
        "two strokes, the jar, a stroke). sḫm (the staff approximated by S42 sḫm, an owl approximated by G17, the "
        "sparrow) 'troubled, sore' (?), Moldenke's sekhmer 'distressed', as there. n·f 'for him', the bull.")},
 {'w': 317, 'ln': 149, 'p': True,
  'l': "now · as-for · after · land · bright · second · day · come-about",
  'i': "Now when the land grew light and a second day came about,",
  'n': ("In red, the dawn formula of line 133, here with the sun under ḥḏ. m-ḫt 'after' is printed with the owl, the "
        "wood-pile M3 ḫt and the hatched sign ḫ, without t and legs; Moldenke's Glossary gives this place with the owl "
        "and ḫ only, without M3. Kept as printed: the reading is m-ḫt either way.")},
 {'w': 325, 'ln': 149,
  'l': "and-one · (was) · the · offering(?) · offerings · great · as · offerings · of · the · bull",
  'i': "great offerings were presented (?) as offerings of the bull.",
  'n': ("iw·tw ḥr is (?) nꜣ ꜥbt ꜥꜣt: the verb after ḥr is a word found only here: reed, s, a ligature that cannot be "
        "identified (a looped cord running into a post that ends in a leg, approximated by D56; Moldenke 1898 says it "
        "is hard to tell what it represents), the man with hand to mouth. Moldenke reads ȧs… 'to offer sacrifice' and "
        "thinks its classifier wrong; it is read is here, and given his sense with a doubt. nꜣ 'the' (n, ꜣ, a second "
        "n printed dotted and unexplained, as at lines 68 and 93) stands before the verb, where Moldenke says it "
        "ought to follow it, before ꜥbt; the English follows him. ꜥbt ꜥꜣt 'great offerings' as at line 137, again with "
        "the basin with a lozenge (W3) and a verse point. m wdnw n pꜣ kꜣ 'as offerings of the bull': wdnw 'offering' "
        "(w, the hand d, n, the pot nw, w; a tall loop approximated by V13 and a lying cylinder approximated by X4, "
        "classifiers that Moldenke's sign list gives for this word; strokes), Moldenke's udennu 'offerings, "
        "libation'; its w stands before the number 150 in the print. The bull itself is to be the offering.")},
 {'w': 336, 'ln': 150,
  'l': "and-one · (was) · causing · go · a · of · butcher(?) · chief · of · majesty-his · life · prosperity · health · to · cause · sacrifice · the · bull",
  'i': "His majesty sent a chief butcher (?) of his majesty's to have the bull sacrificed.",
  'n': ("iw·tw ḥr dit šmt 'one caused to go', 'sent': iw·tw with the seated king, as at line 138; dit + šmt 'go' (the "
        "sign N40 šm, m, t, legs) as at line 109. wꜥ n swtnw tp 'a chief butcher': wꜥ n, the indefinite article, as at "
        "line 129; swtnw (the sedge M23 sw, t, n, the pot nw, w, a sign approximated by Y1A, the man striking with a "
        "stick) is Moldenke's sutennu 'butcher'. The first three signs are those of nsw 'king', but the striking man "
        "marks a man who strikes, a slaughterer (?). tp 'chief' (the head D1 tp, p, t unsounded) after its noun, "
        "Moldenke's tept. r dit mꜣꜥ pꜣ kꜣ 'to cause the bull to be sacrificed': r + infinitive; mꜣꜥ 'offer, "
        "sacrifice' (the sickle U1 mꜣ, the arm ꜥ, the knife and a sign approximated by D40), with the knife as "
        "classifier, 'slaughter (as an offering)'; Moldenke's maâ 'to kill, sacrifice'.")},
 {'w': 354, 'ln': 150,
  'l': "now · as-for · after · and-one · (was) · causing · sacrificing-it",
  'i': "Now afterwards they had it sacrificed.",
  'n': ("ḫr ir (not in red) ḥr-sꜣ 'now afterwards': ḥr-sꜣ 'after' (the face ḥr, r, stroke, the sꜣ-sign, stroke) as at "
        "line 140, here with nothing after it. iw·tw ḥr di mꜣꜥt·f 'one caused it to be sacrificed': di is the giving "
        "hand alone, without the t that dit has elsewhere in these lines (Moldenke: left out by the scribe, or lost in "
        "the papyrus); mꜣꜥt·f, the verb of line 150 with t and ·f 'it', the bull, as its object, an infinitive after "
        "di (?).")},
 {'w': 361, 'ln': 151,
  'l': "now · as-for · it · on · shoulder · the · people · and-it · (was) · shaking(?) · with · neck-its",
  'i': "Now while it was on the people's shoulders (?), it shook (?) its neck",
  'n': ("ḫr ir sw ḥr rmn nꜣ rmṯ: ir 'as for' puts sw 'it' (the sedge M23 sw, w), the dependent pronoun, first: 'as for "
        "it, (it was) on the shoulder of the people'. ḥr rmn 'on the shoulder' (r; the draughtboard Y5 mn, n; two "
        "strokes and a looped curve approximated by V1, the classifier Moldenke's sign list gives for rmn); Moldenke "
        "reads ḥer remeni 'by the side of'. The slaughtered bull is being carried (?). nꜣ rmṯ 'the people' (the plural "
        "article with its second n, as at line 149). iw·f ḥr ktkt m nḥb·f 'it shook (?) its neck': ktkt (k, t, k, t, "
        "crossed sticks, a sign approximated by D40), a doubled verb, Moldenke's ketket 'to aim, lower the neck (?)'; "
        "'quiver, shake' is a guess from the doubling and the setting. m 'with' (?); nḥb 'neck' (the guinea-fowl G21 nḥ, "
        "the wick ḥ, the leg b, the flesh classifier approximated by F51, ·f), Moldenke's neḥeb.")},
 {'w': 373, 'ln': 151,
  'l': "and-it · (was) · causing · fall · for-it · drop · two · of · blood · beside · the · great(?) · door-posts(?) · two · of · majesty-his · life · prosperity · health",
  'i': "and let two drops of blood fall beside the two great (?) door-posts (?) of his majesty, life, prosperity, health.",
  'n': ("The papyrus writes sn; read snf 'blood' (the bolt s, n, a dotted sign approximated by D26, strokes): Moldenke "
        "says the f was left out by mistake. iw·f ḥr dit ḫꜣꜥ n·f 'it let fall': dit + ḫꜣꜥ 'throw, let "
        "fall' (the plant M12 ḫꜣ, ꜣ, ꜥ, legs) as at line 74; n·f 'for itself' (?), the dative after a verb that "
        "Late Egyptian likes, as šmt n·k at line 133, left out of the English. ḏf 'drop' (the tall ḏ-sign "
        "approximated by I10, the viper f, the dotted sign, two strokes), Moldenke's zefi 'drops'. The numeral 2 and "
        "the n after it are printed as one group, as in snnw 'second'; here they are divided into 2 and the genitive "
        "n, 'two drops of blood', and again after nšw, '2 of his majesty'. r-gs 'beside' (r, a sign approximated by "
        "Aa13) as at line 90, here without its stroke. pꜣ sr: a standing man with a staff, approximated by A21, the "
        "sign of sr 'official'; Moldenke reads ser 'large' (or wr 'great') and takes it with nšw: 'great' (?) is kept "
        "with a doubt. nšw 'door-posts' (n, the pool approximated by N37 š, w, a curved bar approximated by M3 for "
        "wood, strokes, the house), Moldenke's neshu 'door-posts or gates (?)'; the singular pꜣ before it is "
        "unexplained.")},
 {'w': 390, 'ln': 152,
  'l': "and · the · one · (was) · coming-to-be · the · side · of · the · staircase(?) · great · of · Pharaoh · life · prosperity · health",
  'i': "One came to be at the side (?) of the great staircase (?) of Pharaoh, life, prosperity, health,",
  'n': ("iw tꜣ wꜥ ḥr ḫpr: iw + noun subject + ḥr + infinitive; tꜣ wꜥ 'the one' (the feminine article; wꜥ: harpoon, ꜥ, "
        "stroke, its feminine t not written), one of the drops; the division tꜣ | wꜥ is not sure. ḫpr 'come to be' with "
        "no preposition before tꜣ rwiꜣt, 'came to be (at) the side' (?). rwiꜣt 'side, bank' (the lying lion E23 rw, "
        "stroke, reed, ꜣ, t, the looped curve approximated by V1) as at line 56, Moldenke's luȧat 'side'. pꜣ ṯryꜣ ꜥꜣ "
        "'the great staircase (?)': ṯryꜣ (the rope approximated by V13 ṯ, reed, two strokes, r, stroke, reed, ꜣ, the "
        "house), a group-written word, Moldenke's thairuȧa 'staircase'; the sense rests on him. ꜥꜣ 'great' (O29, "
        "roll).")},
 {'w': 406, 'ln': 153,
  'l': "and · the · other · on · other · side",
  'i': "and the other on the other side.",
  'n': ("iw tꜣ kti ḥr kti rwiꜣt: a clause without a verb. kti 'other' (the basket k, t, the rope approximated by V13 "
        "ṯ, reed), the feminine of ky, spelled as at lines 49 and 56: first as a noun with the article, 'the other', "
        "then before rwiꜣt, 'the other side'.")},
 {'w': 412, 'ln': 153,
  'l': "and-they · (were) · growing · into · persea-trees · two · great",
  'i': "And they grew into two great persea trees.",
  'n': ("iw·sn ḥr rd m: rd 'grow' (r, the hand d, a looped sign approximated by T12, the roll Y1A), Moldenke's red 'to "
        "sprout, grow'; m 'into', as ḫpr m at line 134. šwꜣb 'persea tree' (the pool with lotuses M8 šꜣ, ꜣ, the lasso "
        "V4 wꜣ, ꜣ, the leg b, an unsounded w, the tree), Moldenke's shauabu; papyrus page 17 begins inside it. 2 "
        "'two' (two strokes) after the noun; ꜥꜣyw 'great' (O29 ꜥꜣ, ꜥ, ꜣ, two reeds, w, roll, strokes), the plural of "
        "ꜥꜣ in group-writing. The next clause (iw wꜥ im·sn …) begins the next part.")},
]
