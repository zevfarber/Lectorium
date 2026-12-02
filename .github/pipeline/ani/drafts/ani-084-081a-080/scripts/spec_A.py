# spec_A.py — Spell 84, first part: words w0..w123 (Plate 28, lines 1-12; Budge pp. 178-180)
# A word spec is (index, reading, say, roles, morph[, extras]); roles p/c/d/l/s/n with ':tr'; morph 'lemma:glyph-range'.

M = ('m', 'em', 'p:m', 'm:0')
N = ('n', 'en', 'p:n', 'ny:0')                                   # genitive n 'of'
NEG = ('n', 'en', 'p:n c:n', 'n:0-1')                             # D35 N35, the negative
R = ('r', 'er', 'p:r', 'r:0')
IW = ('iw', 'iu', 'p:i p:w', 'iw:0-1')                            # M17 G43
INK = ('ink', 'inek', 'p:in p:k d', 'ink:0-2')                    # W24 V31 A1
IRT = ('irt', 'iret', 'p:ir p:t', 'ir:0-1')                       # D4 X1
KHPRW = ('ḫprw', 'kheperu', 'p:ḫpr c:r p:w d d d', 'ḫprw:0-5')    # L1 D21 G43 A53 Y1a Z1
DD = ('ḏd', 'djed', 'p:ḏ p:d', 'ḏd:0-1')                          # I10 D46
IN = ('in', 'in', 'p:i p:n', 'in:0-1')                            # M17 N35
WSIR = ('wsir', 'Osiris', 'p:ir p:ws d', 'wsir:0-2')              # D4 Q1 A40
SS = ('sš', 'sesh', 'l:sš', 'sš:0')                               # Y3
ANY = ('ꜣny', 'Ani', 'p:ꜣ p:n d p:i p:i d', 'ꜣny:0-5')            # G1 N35 Z2 M17 M17 A1
MAAKHRW = ('mꜣꜥ-ḫrw', 'maa-kheru', 'p:mꜣꜥ l:ḫrw', 'mꜣꜥ-ḫrw:0-1')  # Aa11 P8
NTRW = ('nṯrw', 'netjeru', 'l:nṯr d d', 'nṯr:0-2')                # R8 R8 R8
HR = ('ḥr', 'her', 'l:ḥr d', 'ḥr:0-1')                            # D2 Z1
RXI = ('rḫ·i', 'rekhi', 'p:r p:ḫ d s:·i', 'rḫ:0-2 ·i:3')          # D21 Aa1 Y1a A1
IRNI = ('ir·n·i', 'ireni', 'p:ir p:n s:·i', 'ir:0 sḏm·n·f:1 ·i:2')  # D4 N35 A1
IMYW = ('imyw', 'imyu', 'p:im c:m p:y', 'imy:0-2')                # Z11 G17 Z4
NTY = ('nty', 'nety', 'p:n p:t p:y', 'nty:0-2')                   # N35 X1 Z4
DSR = ('dšr', 'desher', 'c:d c:š c:r l:dšr', 'dšr:0-3')           # D46 N37 D21 G27
MAAT = ('mꜣꜥt', 'maat', 'c:mꜣ c:ꜥ p:t p:mꜣꜥ d d', 'mꜣꜥt:0-5')     # U1 U15 X1 Aa11 Y1a|Y1 Z1

HINTS = {
 'ḥnskt': "lock of hair, braid, sidelock (noun f.; plural ḥnskwt; written ḥ-n-s-k-w-t with hanging hair as classifier; Budge: ḥenksetu, 'locks of hair')",
 'spw': "a word of unknown sense, perhaps a place name (?) (written s-p-w with an unidentified long barbed sign as classifier; reading and sense doubtful; Budge: sepu, 'Sepu (?)')",
 'ꜥb': "horn (noun m.; plural ꜥbw; written with the horn sign; Budge: āb, ābu, 'horns')",
 'ḥkꜣ': "Heka, magic as a god, the creator's power made a person (god's name; written ḥ-kꜣ with the seated god; cf. ḥkꜣw 'magic, spells'; Budge: Ḥeka)",
 'mꜣs': "calf (?), a young bovine (?) (noun; written with the vulture and the sickle mꜣ, s, and a hide as classifier; reading and sense doubtful; Budge: mas, 'calf')",
 'mꜥn': "every day, daily (?) (adverb (?); a doubtful word written with an unidentified sign that Budge reads mꜥ, n and the sun as classifier; reading and sense rest on Budge; Budge: mān, 'every day')",
 'ḥꜥpp': "to go, travel, advance (?) (verb; a doubtful word written with an unidentified sign that Budge reads ḥꜥ, p twice and t; reading and sense rest on Budge; Budge: ḥāpepet, 'advancing')",
 'inḥ': "to surround, enclose (?) (verb; from inḥ 'eyebrow', which arches over the eye; written i-in-n-ḥ-w with the eyebrow as classifier; Budge: ànḥu, 'shrouded')",
 'inq': "to embrace, enfold, gather in the arms (verb; written i-in-n-q-w with a low flat sign as classifier; Budge: ànqu, 'embracing')",
}

BROADEN = {
 'šnt': "a further word of the same spelling: a heron or other long-legged wading bird (?) (noun; written with the looped cord šn, n, t and a crested heron as classifier; irt ḫprw m šnt 'taking the form of a heron'; Budge: śent, 'shent bird')",
 'spd': "also spdw, those who are ready, prepared (?) (plural participle, written with the thorn and the roll as classifiers; spdw ꜣt 'who make ready the moment' (?); Budge: septu, 'who prepare')",
 'grg': "also to make ready, equip, furnish (?) (verb; passive grg·w 'is made ready', written g-r-w with a sign that may be the pick in a block; Budge: ḳeru, 'possessing')",
 'ḫꜣꜥ': "also to set, put, leave (someone somewhere) (ḫꜣꜥ·n·i nṯrw ḥr wꜣwt·sn 'I have set the gods on their ways'; Budge: χaāā)",
 'wsḫ': "also wsḫt, breadth (noun f.; written with t and the house as classifier; ir wsḫt n nmtt 'make wide the strides'; Budge: useχet, 'long')",
 'dšr': "also, as a noun, the Red One(s) (?), beings named by their colour (rḫ·i dšr 'I know the Red Ones (?)'; Budge: Ṭeśer, 'Tesher')",
 'nhp': "a second word of the same spelling: early morning, dawn (noun; nhpw, written with the sun as classifier; Budge: neḥepu, 'light')",
 'iꜣwt': "a second word of the same spelling: old age (noun f.; written with the bent old man as classifier; Budge: àaut, 'the old man')",
 'sḏr': "also, as a noun, the one who lies down, the sleeper (?) (participle; perhaps the dead god; with an animal as classifier; Budge: st'er, 'the dead one')",
}

UNITS = [
# 0  w0-w3  title of Spell 84
{'p': True,
 'l': "making · transformations · into · a-heron(?)",
 'i': "Taking the form of a heron.",
 'n': "The papyrus writes the whole title in red (Budge's overline); no rꜣ n 'spell for' is written, and Budge's '[Chapter of]' stands in his English only. irt ḫprw m 'making transformations into' is the formula of the transformation spells, as in Spells 85 and 83 just before: irt is the eye ir with t, the infinitive of iri 'make'; ḫprw is the scarab ḫpr (L1) with r and the chick w (coded G43, approximate), then a small standing mummy (A53, approximate), the roll Y1a and a stroke as classifiers. šnt is the looped cord šn (coded V7, approximate; the type shows a small loop) with water n as complement and t, then a long-billed wading bird with a crest, standing on a flat base (coded G31, the heron, approximate; G32 is possible), as classifier. The word is not otherwise known in the published parts, and 'heron' rests on the classifier (Budge leaves it as 'a shent bird'); it is not the bnw, the heron of Spell 83, whose name is spelled b-n-w. The heron that stands in the shallows at the edge of the water was one of the shapes the dead hoped to take.",
 'words': [
  (0,) + IRT,
  (1,) + KHPRW,
  (2,) + M,
  (3, 'šnt', 'shenet', 'p:šn c:n p:t d', 'šnt:0-3'),
 ]},
# 1  w4-w8  said by the Osiris Ani
{'p': True,
 'l': "said · by · the-Osiris · the-scribe · Ani",
 'i': "Said by the Osiris, the scribe Ani:",
 'n': "The papyrus writes ḏd in in red and the name in black. ḏd 'said' is the cobra-and-hand ligature (I10 with the hand D46, as the house codes it), the infinitive; in 'by' is the reed over water n, naming who speaks (Budge's 'Saith' covers both words). Wsir 'the Osiris' is the eye ir, the throne ws and the seated god; sš 'the scribe' is the scribe's outfit (Y3), which writes the word by itself; ꜣny 'Ani' is the vulture ꜣ, water n with plural strokes (not read), two reeds y and the seated man. Here, unlike the titles of Spells 85 and 83, mꜣꜥ-ḫrw 'true of voice' is not written after the name.",
 'words': [
  (4,) + DD,
  (5,) + IN,
  (6,) + WSIR,
  (7,) + SS,
  (8,) + ANY,
 ]},
# 2  w9-w14  I have gained power over those with the knife
{'l': "have-gained-power-I · (over)-those(?) · with · the-knife · who-are-in · their-head(?)",
 'i': "I have gained power over those (beasts?) who are with the knife, who are at their heads (?),",
 'n': "sḫm·n·i is the folded cloth s, the placenta ḫ, the owl m, the low hooked sign U15 as classifier (the classifier that follows the sceptre sḫm in Spells 15 and 26; here the word is spelled out and the sceptre is not written), water n of the sḏm·n·f and the seated man ·i: 'I have gained power, I have prevailed'; Budge sets n and ·i in the same group. No m 'over' is written before the object here. nty is water n, t and two strokes y, the relative 'who, which', here used as a noun, 'those who' (its plural ending not written); Budge prints '(sic)' over it, perhaps because it ends in a horned beast lying down (coded E1, approximate) and a stroke, the classifier of cattle, which a relative word does not take. The classifier is kept as written: it suggests that 'those who' are animals. m ds 'with the knife': ds is the hand d and the bolt s (said s), with the knife (T30) over a plain block (coded O39, approximate) as classifiers, the flint and the flint knife. imyw is the reed, the im sign (Z11, crossed planks), the owl m as complement, two strokes y, the chick w and a stroke: the plural nisba 'who are in'. tp·sn is the head with a stroke and ·sn 'their' (the bolt s, water n and plural strokes). imyw tp·sn may be 'who are at their head', the leaders of the herd, or 'which are on their heads', describing the knives; the whole clause is doubtful. A beast 'with a knife upon its head' would be a horned beast, the horn as blade; the speaker claims mastery over dangerous creatures, as in the following lines.",
 'words': [
  (9, 'sḫm·n·i', 'sekhemeni', 'p:s p:ḫ p:m d p:n s:·i', 'sḫm:0-3 sḏm·n·f:4 ·i:5'),
  (10, 'nty', 'nety', 'p:n p:t p:y d d', 'nty:0-4'),
  (11,) + M,
  (12, 'ds', 'des', 'p:d p:z d d', 'ds:0-3'),
  (13, 'imyw', 'imyu', 'c:i p:im c:m p:y p:w d', 'imy:0-5'),
  (14, 'tp·sn', 'tepsen', 'l:tp d s:·z s:n d', 'tp:0-1 ·sn:2-4'),
 ]},
# 3  w15-w26  the braided ones, the old ones and the spirits
{'l': "the-braids(?) · who-are-in · their-turquoise · the-old-ones · the-spirits · who-make-ready(?) · the-moment · of-the-Osiris · Ani · true-of-voice · in · peace",
 'i': "over the braided ones (?) who are in their turquoise, over the aged and the spirits who make ready (?) the moment of the Osiris Ani, true of voice, in peace.",
 'n': "ḥnskwt is the wick ḥ, a low slanting sign (coded U15, approximate; not read), water n, the bolt s (said s), the basket k, w and t, with hanging strands of hair (D3, approximate) over plural strokes as classifiers: ḥnskt 'lock of hair, braid', plural (Budge reads ḥenksetu, putting the k first; the signs give n-s-k). Budge takes it as 'and their locks of hair', the second object of sḫm·n·i; no 'their' is written, and it is taken here as the braided beings themselves, a new group parallel to the one before ('X who are in their Y'); either is possible. imyw is the im sign with the owl m and two strokes y, 'who are in'. mfkꜣt·sn is a lying sign with a post (coded P1, approximate; it stands where m is expected, and Budge reads mā), the horned viper f, the basket k, t, a small round grain (N33, approximate) and a stroke as the classifier of minerals, then ·sn: 'their turquoise', the blue-green stone of the goddess Hathor (Budge: 'emeralds'); the ꜣ of mfkꜣt is not written. iꜣw is the reed, the vulture ꜣ and w, with an old man bent over his stick (A19) and a stroke: 'the aged', the old ones. ꜣḫw is the crested ibis ꜣḫ (G25) with ḫ as complement, w, a kneeling figure holding a flail (A52) and a stroke: 'the spirits', the glorified dead. spdw is the folded cloth s, p, the hand d, w, a tall narrow thorn (coded M44, approximate), the roll and a stroke: a participle of spd 'be sharp, be ready', taken with Budge as 'who make ready' (Budge: septu, 'who prepare'); the sense is doubtful. ꜣt 'the moment' is the vulture ꜣ, t and the sun as the classifier of time, followed by the name: 'the moment of the Osiris Ani', a direct genitive. mꜣꜥ-ḫrw 'true of voice' is written short, the plinth over the oar, with no sickle. m ḥtp 'in peace' is the bevelled sign m (Aa15) and the loaf on a mat (R4), which writes ḥtp by itself. The 'moment' is perhaps Ani's hour of judgement or of passage; who the braided ones in turquoise are the text does not say.",
 'words': [
  (15, 'ḥnskwt', 'heneskut', 'p:ḥ d p:n p:z p:k p:w p:t d d', 'ḥnskt:0-8'),
  (16,) + IMYW,
  (17, 'mfkꜣt·sn', 'mefkatsen', 'p:m p:f p:k p:t d d s:·z s:n d', 'mfkꜣt:0-5 ·sn:6-8'),
  (18, 'iꜣw', 'iau', 'p:i p:ꜣ p:w d d', 'iꜣw:0-4'),
  (19, 'ꜣḫw', 'akhu', 'p:ꜣḫ c:ḫ p:w d d', 'ꜣḫ:0-4'),
  (20, 'spdw', 'sepedu', 'p:s p:p p:d p:w d d d', 'spd:0-6'),
  (21, 'ꜣt', 'at', 'p:ꜣ p:t d d', 'ꜣt:0-3'),
  (22,) + WSIR,
  (23,) + ANY,
  (24,) + MAAKHRW,
  (25, 'm', 'em', 'p:m', 'm:0'),
  (26, 'ḥtp', 'hetep', 'l:ḥtp', 'ḥtp:0'),
 ]},
# 4  w27-w31  his slaughter is toward the earth, and vice versa
{'l': "(iw) · his-slaughter · toward · the-earth · and-vice-versa",
 'i': "His slaughter is toward the earth (?), and conversely.",
 'n': "iw opens the statement and is not translated. šꜥt·f is the pool š (coded N37, approximate), U15 for ꜥ and t, then a tapering sign with small barbs along both sides that matches no standard sign (Budge's type is coded with the placeholder Aa2: unidentified), the knife (T30) and U15 as classifiers, and the horned viper ·f: šꜥt 'slaughter', the noun from šꜥd 'cut', with ·f 'his'. In the same word in the address that other papyri add to Spell 125, a spiky thorn-like sign stands where the unidentified sign stands here, and it is probably that sign; the reading rests on š, ꜥ, t and the knife, and on Budge's sāt. r tꜣ 'to the earth': r is the mouth; tꜣ is the strip of land (N16, approximate) by itself. Whose slaughter is meant is not clear: ·f 'his' may be Ani, named just before in the third person, or another being; Budge reads 'he makes slaughter'. The sense of the line is doubtful. The papyrus writes ṯs-pẖr in red: the knotted cord ṯs (S24) over an elongated loop (coded V10, approximate), the phrase 'and vice versa, conversely', which closes a statement that holds both ways (Budge: θes rer). It may be a note the scribe found in his copy and kept, in red; that is not certain.",
 'words': [
  (27,) + IW,
  (28, 'šꜥt·f', 'shatef', 'p:š p:ꜥ p:t d d d s:·f', 'šꜥt:0-5 ·f:6'),
  (29,) + R,
  (30, 'tꜣ', 'ta', 'l:tꜣ', 'tꜣ:0'),
  (31, 'ṯs-pẖr', 'tjes-pekher', 'l:ṯs l:pẖr', 'ṯs-pẖr:0-1'),
 ]},
# 5  w32-w38  I am strong; I have made a high stairway to the sky
{'l': "(iw) · am-strong-I · have-made-I · a-stairway · high · to · the-sky",
 'i': "I am strong; I have made a high stairway to the sky.",
 'n': "iw wsr·i: iw again, then the head and neck of a canine (coded F12, approximate; the type shows a staff with a forked top), the sign wsr, with s and r as complements, U15 as a classifier and the seated man ·i, which Budge prints in square brackets, restored: the sḏm·f of wsr 'be strong', 'I am strong'. ir·n·i 'I have made' is the eye ir, water n and the seated man, the sḏm·n·f of iri. ḫt is the branch ḫt (coded M3, approximate) with ḫ and t as complements, then a plain small chevron (coded D54, approximate; the type has no feet), probably the stairway sign of ḫt 'stairway, terrace', as Budge's 'passage' suggests. qꜣ 'high' is the hill-slope q (coded N29, approximate), the vulture ꜣ, a man with raised arms (A28), the roll and a stroke: the adjective after its noun, 'a high stairway'. Budge's numeral 5 stands inside the word, after the vulture, and the word keeps line 4. r pt 'to the sky': pt is p, t and the sky sign. To climb to the sky by stairs or ladder is one of the ways the dead join the gods.",
 'words': [
  (32,) + IW,
  (33, 'wsr·i', 'weseri', 'p:wsr c:s c:r d s:·i', 'wsr:0-3 ·i:4'),
  (34,) + IRNI,
  (35, 'ḫt', 'khet', 'p:ḫt c:ḫ c:t d', 'ḫt:0-3'),
  (36, 'qꜣ', 'qa', 'p:q p:ꜣ d d d', 'qꜣ:0-4'),
  (37,) + R,
  (38, 'pt', 'pet', 'p:p p:t d', 'pt:0-2'),
 ]},
# 6  w39-w45  I have become pure; I have made wide my strides to my town
{'l': "have-become-pure-I · have-made-I · the-breadth · of · my-strides · to · my-town",
 'i': "I have become pure; I have made wide my strides to my town.",
 'n': "twri·n·i is t, a bird with a forked tail (coded G36, the swallow wr, approximate), r as complement, the reed i, then an upright sign with bars at its top, a curl and a slanting foot that matches no standard sign (Budge's type is coded with the placeholder Aa2: unidentified), the roll Y1a, water n and the seated man: the sḏm·n·f of twr 'be clean, pure', written twri with its reed i as in Spell 17 and the address added to Spell 125, 'I have become pure' (Budge: 'I have purified myself'). In the same verb in the address that other papyri add to Spell 125 a pouring sign stands at this place, and the unidentified sign is probably a classifier of that kind; the reading rests on t, wr, r and Budge's turà. ir·n·i 'I have made' as before. wsḫt is w, the folded cloth s, ḫ, t, a cup (coded W10, approximate; the cup that writes wsḫ elsewhere) and an open-bottomed house (coded O1, approximate) as classifiers: wsḫt 'breadth', taken as a feminine noun from wsḫ 'be broad'. The same letters with the cup and a building as classifiers write wsḫt 'broad hall, court' in the address that other papyri add to Spell 125, so 'I have made a broad hall for my strides' is also possible; the reading is doubtful. n is the genitive. nmtt·i is the walking legs (coded D54, approximate), which write nmt 'stride' by themselves, t, plural strokes and ·i: 'my strides'. ir wsḫt n nmtt, 'to make the breadth of the strides', is to stride wide (Budge: 'I have made long my footsteps'). r niwt·i 'to my town' is r, the crossed circle niwt (O49) with t, a stroke and ·i. Purified, the speaker makes for his own town in the next world with long strides.",
 'words': [
  (39, 'twri·n·i', 'turieni', 'p:t p:wr c:r p:i d d p:n s:·i', 'twr:0-5 sḏm·n·f:6 ·i:7'),
  (40,) + IRNI,
  (41, 'wsḫt', 'usekhet', 'p:w p:s p:ḫ p:t d d', 'wsḫ:0-5'),
  (42,) + N,
  (43, 'nmtt·i', 'nemteti', 'l:nmt p:t d s:·i', 'nmtt:0-2 ·i:3'),
  (44,) + R,
  (45, 'niwt·i', 'niuti', 'l:niwt c:t d s:·i', 'niwt:0-2 ·i:3'),
 ]},
# 7  w46-w48  my going to Sepu (?) has been made ready
{'l': "is-made-ready(?) · my-going · (to)-Sepu(?)",
 'i': "My going to Sepu (?) has been made ready (?).",
 'n': "A doubtful line. The first word is the jar-stand g (coded W11, approximate), r and w, then an angled stick standing on a flat base that matches no standard sign (Budge's type is coded with the placeholder Aa2: unidentified), the roll and a stroke. Its shape recalls the pick cutting into a block (U17), the sign of grg 'found, establish', which this edition spells g-r with that sign; it is read so here, grg·w, the passive sḏm·f with its w (written before the sign read grg), 'is made ready, is equipped' (?); Budge reads ḳeru, 'possessing'. šm·i is the pool š (coded N37, approximate) on walking legs, which together make the sign šm (the pool with legs, N40), with m as complement, the legs again as classifier and ·i: the infinitive 'my going' (Budge reads māśem). spw is the bolt s (said s), p and w, then a long barbed shaft that matches no standard sign (the placeholder Aa2: unidentified); Budge's numeral 6 stands inside the group before it. Budge reads 'Sepu (?)', a place; no r 'to' is written before it, and the word, and so the whole line, is doubtful. If the reading is right, the way to the speaker's town has been prepared for him.",
 'words': [
  (46, 'grg·w', 'geregu', 'c:g c:r p:w p:grg d d', 'grg:0-1,3-5 sḏm·w:2'),
  (47, 'šm·i', 'shemi', 'p:šm d c:m d s:·i', 'šm:0-3 ·i:4'),
  (48, 'spw', 'sepu', 'p:z p:p p:w d', 'spw:0-3'),
 ]},
# 8  w49-w51  I am placed in Wenu
{'l': "is-placed(?) · in · Wenu",
 'i': "I am placed (?) in Wenu.",
 'n': "di·tw is the arm holding out a loaf (D37), which writes di 'give, place', then t and w: the passive sḏm·tw·f of rdi, 'is placed, is given'. Its subject is not written; it is taken as the speaker ('I am placed'), as in the clauses around it. Budge reads it as 'I have placed', and in his English adds '[the being who is]' over an empty space before m; there are no signs there. m wnw 'in Wenu': wnw is the hare wn with n, the pot nw and the chick w, and the crossed circle (O49), the town sign: Wenu, the city of Thoth (Budge: Unnu; the Greeks called it Hermopolis). Wenu is where the world was said to begin.",
 'words': [
  (49, 'di·tw', 'ditu', 'p:di p:t p:w', 'rdi:0 sḏm·tw·f:1-2'),
  (50,) + M,
  (51, 'wnw', 'Wenu', 'p:wn c:n p:nw c:w d', 'wnw:0-4'),
 ]},
# 9  w52-w55  I have set the gods on their ways
{'l': "have-set-I · the-gods · upon · their-ways",
 'i': "I have set the gods on their ways.",
 'n': "ḫꜣꜥ·n·i is a stem with a ring at the top and a crossed foot (coded M12, the lotus ḫꜣ, approximate), the vulture ꜣ as complement, U15 for ꜥ, a second U15 and the walking legs as classifiers, water n and ·i: the sḏm·n·f of ḫꜣꜥ 'throw, cast; set down, leave', 'I have set'. nṯrw 'the gods' is the flag written three times. ḥr 'upon' is the face with a stroke. wꜣwt·sn 'their ways' is the road with shrubs (coded N31, approximate), which writes wꜣt, with t, plural strokes and ·sn. To set the gods on their roads is a creator's act: the speaker puts the world in motion.",
 'words': [
  (52, 'ḫꜣꜥ·n·i', 'khaaeni', 'p:ḫꜣ c:ꜣ p:ꜥ d d p:n s:·i', 'ḫꜣꜥ:0-4 sḏm·n·f:5 ·i:6'),
  (53,) + NTRW,
  (54,) + HR,
  (55, 'wꜣwt·sn', 'wautsen', 'l:wꜣt c:t d s:·z s:n d', 'wꜣt:0-2 ·sn:3-5'),
 ]},
# 10  w56-w58  I have protected the houses of those in their shrines
{'l': "have-protected-I · the-houses · of-those-who-are-in · their-shrines",
 'i': "I have protected the houses of those who are in their shrines.",
 'n': "ḫw·n·i is the hatched disc ḫ above a low hooked stick that matches no standard sign (Budge's type is coded with the placeholder Aa2: unidentified), w, the roll, water n, a second w and the seated man. The same verb is spelled the same way, with a w after the n, in the address that other papyri add to Spell 125, where an arm sign (coded D41 there) stands at the place of the unidentified sign: ḫwi 'protect, guard', the sḏm·n·f, 'I have protected'. The reading rests on ḫ, w and that parallel; Budge reads χu-nuà and translates 'I have made glorious', which would need the crested ibis ꜣḫ. Budge prints the next words as one group, peru - àmu; they are split here into two words. prw 'the houses' is the house pr (coded O1, approximate) with two strokes, the town sign (O49) and plural strokes, the plural of pr 'house'. imyw is the im sign, w and a stroke, without the reed or owl: the plural nisba 'those who are in', in a direct genitive after prw. kꜣri·sn 'their shrines' is the arms kꜣ (coded D28, approximate), r, the reed i, the house as classifier and plural strokes, with ·sn. The gods who dwell in their shrines, in their temples, are under the speaker's protection.",
 'words': [
  (56, 'ḫw·n·i', 'khueni', 'p:ḫ d p:w d p:n p:w s:·i', 'ḫwi:0-3 sḏm·n·f:4-5 ·i:6'),
  ((57, 0, 5), 'prw', 'peru', 'l:pr d d d d', 'pr:0-4'),
  ((57, 5, 8), 'imyw', 'imyu', 'p:im p:w d', 'imy:0-2'),
  (58, 'kꜣri·sn', 'karisen', 'p:kꜣ p:r p:i d d s:·z s:n d', 'kꜣri:0-4 ·sn:5-7'),
 ]},
# 11  w59-w63  I know Nu (?) and Nut; I know Tatenen
{'l': "know-I · Nu(?) · Nut · know-I · Tatenen",
 'i': "I know Nu (?) and Nut; I know Tatenen.",
 'n': "rḫ·i 'I know' is the mouth r, the placenta ḫ, the roll and the seated man: the sḏm·f of rḫ, 'I know', said three times in this line and once in the next. The next two groups are doubtful. The first is water n, the adze nw (coded U19, approximate), t, the pot nw and the chick w; Budge prints three lines of water at the head of the following group. Here the water lines are moved to the first word as its classifier, and it is read nw, Nu, the primeval water, with both nw-signs written; the t is not explained (it may point to nnwt, the feminine counterpart of the primeval water, but that is a guess). The second is the pot nw, t and the sky (N1): nwt, Nut, the sky-goddess. Budge reads the two groups ennu and Nut but translates only 'Nut'; the first may be a false start of Nut that the scribe then wrote again. tꜣ-twnn 'Tatenen' is the land sign tꜣ (coded N16, approximate), t and w, two tall rushes (coded M22, approximate) and two water lines n, and the seated god, spelled as in the Hymn to Ra, with the w kept in the reading as written. Tatenen is the land that first rose out of the waters; Nu, Nut and Tatenen are the waters, the sky and the earth.",
 'words': [
  (59,) + RXI,
  ([60, (61, 0, 1)], 'nw', 'Nu', 'c:n p:nw p:t c:nw c:w d', 'nw:0-5'),
  ((61, 1, 4), 'nwt', 'Nut', 'p:nw p:t d', 'nwt:0-2'),
  (62,) + RXI,
  (63, 'tꜣ-twnn', 'Tatenen', 'p:tꜣ p:t p:w p:n p:n c:n c:n d', 'tꜣ-ṯnn:0-7'),
 ]},
# 12  w64-w67  I know the Red Ones; I have brought their horns
{'l': "know-I · the-Red-Ones(?) · have-dragged-I · their-horns",
 'i': "I know the Red Ones (?); I have dragged them by their horns (?).",
 'n': "rḫ·i 'I know' as before. dšr is the hand d, the pool š (coded N37, approximate), r and a long-legged bird with a down-curved bill (coded G27, the flamingo, approximate), the sign of dšr 'red': as a noun, 'the Red One(s)' (Budge: Ṭeśer, a name). No plural ending is written, but the ·sn 'their' that follows shows that more than one is meant; red was the colour of Seth and of the dangerous desert, and also of red cattle. sṯꜣ·n·i is the folded cloth s, t, a small cup (coded W10, approximate) and the vulture ꜣ, with a coil on a line (coded V2, approximate) and the walking legs as classifiers, water n and ·i, spelled as sṯꜣ in Spell 147: the sḏm·n·f of sṯꜣ 'drag, draw along', 'I have dragged' (Budge: 'I have brought along'). ꜥbw·sn is the horn (coded F16, approximate) with a stroke, then ·sn, its water n in Budge's square brackets, restored: 'their horns'. ꜥbw stands as the object of sṯꜣ·n·i, 'I have dragged their horns', which is taken as hauling the beasts along by the horns; the reading is doubtful. The speaker masters horned beasts again, as at the start of the spell.",
 'words': [
  (64,) + RXI,
  (65,) + DSR,
  (66, 'sṯꜣ·n·i', 'setjaeni', 'p:s c:t p:tꜣ c:ꜣ d d p:n s:·i', 'sṯꜣ:0-5 sḏm·n·f:6 ·i:7'),
  (67, 'ꜥbw·sn', 'abusen', 'l:ꜥb d s:·z s:n d', 'ꜥb:0-1 ·sn:2-4'),
 ]},
# 13  w68-w71  I know Heka; I hear his words
{'l': "know-I · Heka · hear-I · his-words",
 'i': "I know Heka; I hear his words.",
 'n': "rḫ·i 'I know' as before; Budge's numeral 8 stands inside the group, and the word keeps line 7. ḥkꜣ is the wick ḥ and the raised arms kꜣ (coded D28, approximate), with plural strokes and the seated god as classifiers: Heka, magic as a god, the creative power of the word made a person (Budge: Ḥeka). sḏm·i is the ear sḏm (coded F21, approximate) with m as complement and ·i: the sḏm·f, 'I hear'. ḏdt·f 'his words' is a sign coded U28 (the fire-drill ḏꜣ, approximate) where the ḏ of ḏd is expected, the hand d, t, the man with his hand to his mouth (A2) and a stroke as the classifiers of speech, and the horned viper ·f: ḏdt 'what is said, speech', the noun from ḏd 'say'. Budge's t'eṭet is read here; the first sign is printed as Budge's type shows it. To hear Heka's own words is to hold his power.",
 'words': [
  (68,) + RXI,
  (69, 'ḥkꜣ', 'Heka', 'p:ḥ p:kꜣ d d', 'ḥkꜣ:0-3'),
  (70, 'sḏm·i', 'sedjemi', 'p:sḏm c:m s:·i', 'sḏm:0-1 ·i:2'),
  (71, 'ḏdt·f', 'djedetef', 'p:ḏ p:d p:t d d s:·f', 'ḏd:0-4 ·f:5'),
 ]},
# 14  w72-w77  I am the red calf in the writings
{'l': "I · the-calf(?) · red · which-is · in · the-writings",
 'i': "I am the red calf (?) that is in the writings.",
 'n': "ink 'I am' is the pot read in, the basket k and the seated man: the independent pronoun, ink N 'I am N', with no verb. mꜣs is the vulture with the sickle mꜣ drawn behind it as one sign (G1 with U1, as in mꜣ·kwi in Spell 82), the bolt s (said s) and a single hide with a notched lower edge and a hanging tail (coded F27, approximate) as classifier, the classifier of animals and their skins: Budge reads mas, 'the calf'; the word is not otherwise known in the published parts, and the sense is doubtful. dšr 'red' is spelled as in the line before, here an adjective after its noun. nty m sšw 'which is in the writings': nty is the relative, water n, t and two strokes; m 'in'; sšw is the scribe's outfit (Y3) with the roll and a stroke, 'writing, the written record'. A red beast 'in the writings' may be one described or drawn in the sacred books; the speaker is what the books record.",
 'words': [
  (72,) + INK,
  (73, 'mꜣs', 'mas', 'c:ꜣ p:mꜣ p:z d', 'mꜣs:0-3'),
  (74,) + DSR,
  (75,) + NTY,
  (76,) + M,
  (77, 'sšw', 'seshu', 'l:sš d d', 'sš:0-2'),
 ]},
# 15  w78-w82  said by the gods when they hear
{'p': True,
 'l': "said · by · the-gods · when · hear-they",
 'i': "Said by the gods when they hear it:",
 'n': "The papyrus writes ḏd in in red, as in the title, and the rest in black: ḏd 'said' (the cobra-and-hand ligature) and in 'by', naming the speakers; Budge's 'The gods say' covers the three words. nṯrw 'the gods' is the flag written three times. ḫft 'when' is the placenta ḫ, the horned viper f and t: the preposition 'in front of, at the time of', here before a verb, 'when'. sḏm·sn is the ear sḏm with m and ·sn: 'they hear'; Budge's numeral 9 stands inside the group, after the ear, and the word keeps line 8. What the gods hear is the speaker's claim just made.",
 'words': [
  (78,) + DD,
  (79,) + IN,
  (80,) + NTRW,
  (81, 'ḫft', 'kheft', 'p:ḫ p:f p:t', 'ḫft:0-2'),
  (82, 'sḏm·sn', 'sedjemsen', 'p:sḏm c:m s:·z s:n d', 'sḏm:0-1 ·sn:2-4'),
 ]},
# 16  w83-w86  the gods' words: unveil our faces at his coming
{'p': True,
 'l': "loosen(?) · our-face · his-coming · to-me",
 'i': "Unveil (?) our faces at his coming to me (?).",
 'n': "sfḫ is the folded cloth s, the horned viper f and the placenta ḫ, with a cord (coded V12, approximate) and the walking legs as classifiers: sfḫ 'loosen, release, put away', here without a suffix, perhaps an imperative or an infinitive. ḥr·n is the face with a stroke and ·n 'our' (water n over plural strokes): 'our face'. sfḫ ḥr 'loosen the face' is taken as uncovering it, as the gods look up to see who comes (Budge: 'let us abase our faces'); the sense is doubtful. iyt·f is the reed with walking legs ii (M18) with the reed i as complement, two strokes y, the walking legs, t and ·f: the infinitive of ii 'come', 'his coming'; Budge reads 'let him come'. ḫr·i is the placenta ḫ, the mouth r and the seated man: the preposition ḫr 'to, with' (of persons), 'to me'. The 'me' among the gods is not explained: it may be one god speaking for them all, or the words may already be the speaker's again; where the gods' words end is not marked in the papyrus.",
 'words': [
  (83, 'sfḫ', 'sefekh', 'p:s p:f p:ḫ d d', 'sfḫ:0-4'),
  (84, 'ḥr·n', 'heren', 'l:ḥr d s:·n d', 'ḥr:0-1 ·n:2-3'),
  (85, 'iyt·f', 'iyetef', 'p:ii c:i p:y d p:t s:·f', 'ii:0-4 ·f:5'),
  (86, 'ḫr·i', 'kheri', 'p:ḫ p:r s:·i', 'ḫr:0-1 ·i:2'),
 ]},
# 17  w87-w93  there is dawn without you; my times are in my body
{'p': True,
 'l': "(iw) · dawn · in · without-you(?) · my-times · in · my-body",
 'i': "There is dawn without you (?); my times are in my body.",
 'n': "Taken as the speaker answering the gods. iw opens a statement with no verb: 'there is'. nhpw is water n, the courtyard h (coded O4, approximate), p and w, with the sun and plural strokes as the classifiers of time: nhpw 'early morning, dawn' (Budge: neḥepu, 'light'). m ḫmt·tn: m, then the placenta ḫ and t over a flat bar hooked at one end (coded D53, approximate; not read), the sign ḫm (coded R22, approximate) written three times, and ·tn 'you' (plural), written with t and water n over plural strokes and said -ten. The same spelling of ḫmt in Spell 78 was read 'thought, intention'; here it is taken, with Budge, as ḫmt 'without' ('there is dawn without you'), that is, the speaker's sunrise does not depend on the gods; 'dawn is in your thought' is also possible, and the reading is doubtful. spw·i is the bolt s (said s), p and w, the sun (coded N5, approximate) over plural strokes as classifier, and a seated wigged figure that Budge prints in square brackets, restored, read as ·i: sp 'time, occasion', plural, 'my times'. m ẖt·i 'in my body' is the belly of an animal (F32), which writes ẖ, with t, a stroke and ·i. A being whose times are in his own body is like the sun, who carries his days and seasons in himself.",
 'words': [
  (87,) + IW,
  (88, 'nhpw', 'nehepu', 'p:n p:h p:p p:w d d', 'nhp:0-5'),
  (89,) + M,
  (90, 'ḫmt·tn', 'khemetten', 'c:ḫ p:t d p:ḫm d d s:·t s:n d', 'ḫm:0-5 ·tn:6-8'),
  (91, 'spw·i', 'sepui', 'p:z p:p p:w d d s:·i', 'sp:0-4 ·i:5'),
  (92,) + M,
  (93, 'ẖt·i', 'kheti', 'p:ẖ p:t d s:·i', 'ẖt:0-2 ·i:3'),
 ]},
# 18  w94-w98  I do not speak in the place of truth
{'l': "not · speak-I · in · the-place · of-truth",
 'i': "I do not speak in the place of truth.",
 'n': "n 'not' is the sign of the two arms held out (coded D35, approximate) with water n as complement: n before a sḏm·f, here in a general sense, 'I do not …'. ḏd·i is the cobra ḏ over the hand d (written apart here, not as the ligature) and the seated man: 'I speak'. Budge's English adds '[evil]' as the object; no object is written, and the clause is translated as it stands. m st mꜣꜥt 'in the place of truth': st is the seat (Q1), which writes st, with t and the house as classifier; mꜣꜥt is the sickle mꜣ (U1), U15 for ꜥ, t, the plinth mꜣꜥ (Aa11), the roll and a stroke, a direct genitive. 'The place of truth' may be the hall of judgement, where the dead are weighed; to keep silent there may mean to say nothing that could be held against one.",
 'words': [
  (94,) + NEG,
  (95, 'ḏd·i', 'djedi', 'p:ḏ p:d s:·i', 'ḏd:0-1 ·i:2'),
  (96,) + M,
  (97, 'st', 'set', 'p:st c:t d', 'st:0-2'),
  (98,) + MAAT,
 ]},
# 19  w99-w104  every day going in truth, enclosing her by night
{'l': "every-day(?) · going(?) · (in)-truth · while · enclosing-her(?) · night",
 'i': "Every day (?) I go (?) in truth, enclosing her (?) by night.",
 'n': "Two words here begin with signs that match no standard sign, and their readings rest on Budge. mꜥn is a tall narrow loop rising from a small ribbed bulb (Budge's type is coded with the placeholder Aa2: unidentified), which Budge reads mꜥ, water n and the sun as classifier: Budge reads mān 'every day'; the word is not otherwise known in the published parts. ḥꜥppt is two nested angular chevrons (the placeholder Aa2: unidentified), which Budge reads ḥꜥ, then p, p and t: Budge's ḥāpepet 'advancing', taken as a verb of going, perhaps an infinitive; reading and sense are doubtful. mꜣꜥt 'truth' is spelled as in the line before, here with a flat roll (Y1) under the plinth; no m 'in' is written before it. ḥr is the face with a stroke: with an infinitive after it, 'while, in the act of'. inḥw·s is the reed, the fish in (coded K1) with n as complement, the wick ḥ, w, an arched stroke (coded D13, the eyebrow, approximate) as classifier and the bolt ·s (said s): inḥ 'enclose, surround', from inḥ 'eyebrow', which arches over the eye, with ·s 'her, it', taken as truth (mꜣꜥt is feminine). Budge prints '(sic)' after this word and translates 'being shrouded in'. ḫꜣwy is the lotus ḫꜣ (coded M12, approximate) with ꜣ, w, two strokes y and the sky with a star hanging from it (coded N2, approximate), the classifier of night: 'night', here taken as 'by night'. Taking ḫꜣwy as the subject, 'while night encloses her', is also possible. The speaker walks with truth by day and keeps her by night.",
 'words': [
  (99, 'mꜥn', 'maen', 'p:mꜥ p:n d', 'mꜥn:0-2'),
  (100, 'ḥꜥppt', 'hapepet', 'p:ḥꜥ p:p p:p p:t', 'ḥꜥpp:0-3'),
  (101,) + MAAT,
  (102,) + HR,
  (103, 'inḥw·s', 'inehues', 'c:i p:in c:n p:ḥ p:w d s:·z', 'inḥ:0-5 ·s:6'),
  (104, 'ḫꜣwy', 'khawy', 'p:ḫꜣ c:ꜣ p:w p:y d', 'ḫꜣwy:0-4'),
 ]},
# 20  w105-w110  sailing upstream to celebrate the Sleeper
{'l': "sailing-upstream · to · make-festive · the-one-who-lies-down(?) · embracing · old-age(?)",
 'i': "I sail upstream to hold a festival for the Sleeper (?), embracing old age (?),",
 'n': "ḫnty is the rack of jars ḫnt (coded W17, approximate) with n and t as complements, two strokes y and a small boat (coded P1, approximate) as the classifier of travel by water: ḫnti 'sail upstream, fare south', here a participle or infinitive. r 'to' with an infinitive, 'in order to'. sḥb is the folded cloth s, the wick ḥ, the foot b, with the festival bowl (W3) and the sun as classifiers: sḥb 'make festive, celebrate', a causative from ḥb 'festival'. sḏr is the folded cloth s, a bundle with a slanting stroke that stands for the sign ḏr (coded M36, approximate), r as complement, and a slender standing animal with a curled tail (coded E14, approximate) as classifier: sḏr 'lie down, spend the night', here as a noun, 'the one who lies down, the Sleeper' (Budge: 'the dead one'). An animal is an odd classifier for it; the lying man or lion would be expected, and the sense is doubtful. The Sleeper may be the dead god, Osiris; the text does not say. inqw is the reed, the fish in with n, q (coded N29, approximate), the coil w (Z7) and U15 as classifier: inq 'embrace', a participle, 'embracing'. iꜣwt is the reed, the vulture ꜣ, w and t, with the old man bent over his stick (A19): taken as iꜣwt 'old age' (Budge: 'the old man'). To embrace old age is to reach it; the line is doubtful.",
 'words': [
  (105, 'ḫnty', 'khenty', 'p:ḫnt c:n c:t p:y d', 'ḫnti:0-4'),
  (106,) + R,
  (107, 'sḥb', 'seheb', 'p:s p:ḥ p:b d d', 'sḥb:0-4'),
  (108, 'sḏr', 'sedjer', 'p:s p:ḏr c:r d', 'sḏr:0-3'),
  (109, 'inqw', 'inequ', 'c:i p:in c:n p:q p:w d', 'inq:0-5'),
  (110, 'iꜣwt', 'iaut', 'p:i p:ꜣ p:w p:t d', 'iꜣwt:0-4'),
 ]},
# 21  w111-w118  the guardian of her land, of the Osiris Ani
{'l': "the-guardian · of-her-land(?) · of · the-Osiris · the-scribe · Ani · true-of-voice",
 'i': "the guardian of her land (?), of the Osiris, the scribe Ani, true of voice.",
 'n': "sꜣw is the bolt s (said s), a long-necked bird (coded G39, the pintail duck sꜣ, approximate), w and U15 as classifier: sꜣw 'guardian, watchman'. tꜣ is the land sign (coded N16, approximate). Budge prints the next sign, a bolt standing alone, as a word of its own and gives it no reading (four dots in his transliteration, no English); it is joined here to tꜣ as the suffix ·s, 'her land', the 'her' perhaps truth again, as in the line before; the reading is doubtful. n is the genitive, set before the name: 'of the Osiris, the scribe Ani', with mꜣꜥ-ḫrw 'true of voice' written short, the plinth over the oar. How the name joins the words before is not clear: the guardian may be the speaker himself, Ani, or the guardian may belong to Ani.",
 'words': [
  (111, 'sꜣw', 'sau', 'c:z p:sꜣ p:w d', 'sꜣw:0-3'),
  ([112, 113], 'tꜣ·s', 'tas', 'l:tꜣ s:·z', 'tꜣ:0 ·s:1'),
  (114,) + N,
  (115,) + WSIR,
  (116,) + SS,
  (117,) + ANY,
  (118,) + MAAKHRW,
 ]},
# 22  w119-w123  I have not entered the place of punishment of the stars
{'l': "not · entered-I · into · the-place-of-punishment(?) · of-the-stars",
 'i': "I have not entered the place of punishment (?) of the stars.",
 'n': "n 'not' is the arms sign with water n, before a sḏm·f: 'I did not, I have not'. ꜥq·i is the cormorant ꜥq (coded G35, approximate) with q as complement, the walking legs (D54) and ·i: 'I entered'. r 'into' is the mouth. ḫbnw is the placenta ḫ, the foot b, water n and the chick w, with the crossed sticks (Z9), the classifier of breaking and harm, and a house (coded O1, approximate): the word met in Spell 85 ('I have not entered the place of punishment (?)'), a building named from ḫbn 'be guilty, punish'; 'place of punishment' is a guess from its signs (Budge: 'cavern'). sbꜣw is the star (N14) with a stroke, the seated god and a stroke: 'the stars', the star-gods, in a direct genitive; the papyrus line 12 begins with ḫbnw. Budge reads the star group χabesu, ḫꜣbsw, another word for 'stars'; the star alone is read sbꜣ elsewhere in the published parts, and either word gives the same sense. The stars that never set were the blessed dead; a place where stars are punished may be where the damned are held.",
 'words': [
  (119,) + NEG,
  (120, 'ꜥq·i', 'aqi', 'p:ꜥq c:q d s:·i', 'ꜥq:0-2 ·i:3'),
  (121,) + R,
  (122, 'ḫbnw', 'khebenu', 'p:ḫ p:b p:n p:w d d', 'ḫbnw:0-5'),
  (123, 'sbꜣw', 'sebau', 'l:sbꜣ d d d', 'sbꜣ:0-3'),
 ]},
]
