# spec_B.py — Spell 84, second half: words w124..w238 (Plate 28, lines 12-20; Budge pp. 180-181)
# A word spec is (index, reading, say, roles, morph[, extras]); roles p/c/d/l/s/n with ':tr'; morph 'lemma:glyph-range'.

M = ('m', 'em', 'p:m', 'm:0')
N = ('n', 'en', 'p:n', 'ny:0')                                    # genitive n 'of'
NP = ('n', 'en', 'p:n', 'n:0')                                    # preposition n 'to, for, because of'
NEG = ('n', 'en', 'p:n c:n', 'n:0-1')                             # D35 N35, the negative
NEG1 = ('n', 'en', 'p:n', 'n:0')                                  # D35 alone, the negative
INK = ('ink', 'inek', 'p:in p:k d', 'ink:0-2')                    # W24 V31 A1
WSIR = ('wsir', 'Osiris', 'p:ir p:ws d', 'wsir:0-2')              # D4 Q1 A40
NW = ('nw', 'Nu', 'p:nw d d d d d', 'nw:0-5')                     # W24 W24 W24 N1 N35A A40
NTR = ('nṯr', 'netjer', 'l:nṯr d', 'nṯr:0-1')                     # R8 A40
PW = ('pw', 'pu', 'p:p p:w', 'pw:0-1')                            # Q3 G43
HR = ('ḥr', 'her', 'l:ḥr d', 'ḥr:0-1')                            # D2 Z1
IN = ('in', 'in', 'p:i p:n', 'in:0-1')                            # M17 N35
NB = ('nb', 'neb', 'p:nb', 'nb:0')                                # V30
R = ('r', 'er', 'p:r', 'r:0')
IRI = ('iri', 'iri', 'p:ir', 'ir:0')                              # D4 alone, the participle 'who makes'
QMA = ('qmꜣ', 'qema', 'c:q c:ꜣ p:qmꜣ c:m d d', 'qmꜣ:0-5')        # N29 G1 T14 Aa15 M15 Y1a
BAI = ('bꜣ·i', 'bai', 'd l:bꜣ d s:·i', 'bꜣ:0-2 ·i:3')             # R7 E10 Z1 A1
RNI = ('rn·i', 'reni', 'p:r p:n d s:·i', 'rn:0-2 ·i:3')           # D21 N35 A2 A1
HRT = ('ḥrt', 'heret', 'p:ḥr c:r p:t d', 'ḥrt:0-3')               # D2 D21 X1 N1

HINTS = {
 'iꜣd': "a verb said of the speaker beside ḥwn 'be young': to grow young (?), or to be weak, frail (?) (verb; written i-ꜣ-d-w with a seated child and a small bird as classifiers; reading and sense doubtful; Budge: àaṭu, 'become young')",
 'šꜥwt': "Shaut (?), a place not otherwise known (place name; written š-ꜥ-w-t with the town sign and a canal (?) as classifiers, t again and plural strokes; Budge: Śāutet, 'Shautet')",
 'hb': "ibis, the sacred bird of Thoth (noun m.; written h-b with the ibis as classifier; in Spell 84 its sense in the sentence is doubtful; Budge: heb, 'a messenger (?)')",
}

BROADEN = {
 'ḫmi': "also, written ḫ-m with a falling wall (?) and a man striking as classifiers, the passive ḫm·tw 'be destroyed, be overthrown' (n ḫm·tw·i 'I am not overthrown'; Budge: χem-tuà)",
 'ḥwn': "also to be young, grow young (verb; ḥwn·i 'I am young'; Budge: ḥun-à, 'I become young')",
 'nbw': "also Nebu (?), a place, perhaps 'the Golden (town)' (place name; with the town sign as classifier; Budge: Nebu)",
 'ḫwi': "also Khui (?), a god, perhaps 'the Protector' (god's name; with the seated god as classifier; Budge: χui, 'Khui')",
 'ḥḥ': "also eternity, endless time (noun m.; written ḥ-ḥ with the sun as classifier; bꜣ·i pw ḥḥ 'my ba is eternity'); nb ḥḥ 'the lord of millions (of years)'",
}

UNITS = [
# 0  w124-w128  I am one who gives glory to Osiris
{'l': "I · one-who-gives · glory · to · Osiris",
 'i': "I am one who gives glory to Osiris.",
 'n': "ink 'I' is the pot (W24) read in, the basket k and the seated man: the independent pronoun, ink N 'I am N'. Then the arm holding out a loaf (D37), the sign of rdi 'give', written twice: dd, the participle of rdi with its two d's, 'one who gives', as in Spell 17 (Budge: ṭāṭā, 'ascribe'). ꜣḫt is the crested ibis ꜣḫ (G25) with the placenta ḫ as complement, t, the roll and a stroke: ꜣḫt, what is effective, the power and glory of a blessed spirit. n is water n, the preposition 'to'. wsir 'Osiris' is the eye ir, the throne ws and the seated god. Giving ꜣḫt to Osiris is what the living do in the offering rites; the speaker, newly transformed, serves the king of the dead.",
 'words': [
  (124,) + INK,
  (125, 'dd', 'ded', 'p:d p:d', 'rdi:0-1'),
  (126, 'ꜣḫt', 'akhet', 'p:ꜣḫ c:ḫ p:t d d', 'ꜣḫ:0-4'),
  (127,) + NP,
  (128,) + WSIR,
 ]},
# 1  w129-w133  I have pacified the heart of his followers
{'l': "have-pacified-I · the-heart · of · those-who-are-in-his-following",
 'i': "I have pacified the heart of those who follow him.",
 'n': "sḥtp·n·i is the folded cloth s, the loaf on a mat ḥtp (R4) with t and p as complements, then water n and the seated man: the sḏm·n·f of sḥtp 'make content, appease', the causative of ḥtp, 'I have pacified'. ib 'the heart' is the heart (F34) with a stroke. n is the genitive 'of'. Budge prints àmu and χet - f as two groups; they are joined here as one word, imyw-ḫt·f, as in Spell 15: imyw is the reed, the im sign (Z11), the owl m as complement, the chick w and a stroke, the plural nisba 'those who are in'; ḫt is the placenta ḫ and t, the preposition 'after, behind', with the roll, the seated god and a stroke as classifiers, then ·f, the horned viper, 'him'. imyw-ḫt·f 'those who are after him' are Osiris's followers, the gods of his retinue; the speaker has won them over.",
 'words': [
  (129, 'sḥtp·n·i', 'sehetepeni', 'p:s p:ḥtp c:t c:p p:n s:·i', 'sḥtp:0-3 sḏm·n·f:4 ·i:5'),
  (130, 'ib', 'ib', 'l:ib d', 'ib:0-1'),
  (131,) + N,
  ([132, 133], 'imyw-ḫt·f', 'imyu-khetef', 'c:i p:im c:m p:w d p:ḫ p:t d d d s:·f', 'imy:0-4 ḫt:5-9 ·f:10'),
 ]},
# 2  w134-w142  I do not fear the terror they make
{'l': "not · fear-I · for · their-creating · of · terror · for · those-who-are-in · their-land",
 'i': "I do not fear the terror they create, nor those who are in their land.",
 'n': "n is the arms held out (D35, approximate) with water n, the negative before a sḏm·f, as in the first half of the spell. snḏ·i is the plucked goose (G54, approximate), which writes snḏ, the man with hand to mouth (A2, approximate) and a stroke as classifiers, and ·i: 'I fear'; Budge's numeral 13 stands before the seated man, and the word keeps line 12. snḏ n is 'fear for, fear because of': n is the preposition. qmꜣ·sn is the hill q, the vulture ꜣ with the throw-stick qmꜣ (T14, approximate) drawn behind its back as one ligature, the m (Aa15), a plant with a bird among its stems (M15, approximate), the roll and a stroke, then ·sn 'they' (the bolt s, water n, plural strokes): taken as the infinitive of qmꜣ 'create' with its subject, 'their creating'. n is the genitive and šfšft 'terror' is the pool š over the viper f, twice, then t, a small animal's head (F7, approximate), the roll and a stroke: the dread a god or demon spreads. n imyw tꜣ·sn 'for those who are in their land' is the same preposition n again, imyw 'those who are in' (as in line 12) and tꜣ·sn, the flat land sign (N16, approximate) with one stroke and ·sn: one stroke, so 'their land', though Budge reads a plural ('their lands'). The reading is doubtful: Budge takes qmꜣ·sn as a participle, 'those who create terror', which the suffix ·sn does not easily allow. 'They' may be the followers of Osiris of the line before, whose terror the speaker no longer fears; the text does not say.",
 'words': [
  (134,) + NEG,
  (135, 'snḏ·i', 'senedji', 'p:snḏ d d s:·i', 'snḏ:0-2 ·i:3'),
  (136,) + NP,
  (137, 'qmꜣ·sn', 'qemasen', 'c:q c:ꜣ p:qmꜣ c:m d d d s:·z s:n d', 'qmꜣ:0-6 ·sn:7-9'),
  (138,) + N,
  (139, 'šfšft', 'shefshefet', 'p:š p:f p:š p:f p:t d d d', 'šfšft:0-7'),
  (140,) + NP,
  (141, 'imyw', 'imyu', 'c:i p:im c:m p:w d', 'imy:0-4'),
  (142, 'tꜣ·sn', 'tasen', 'l:tꜣ d s:·z s:n d', 'tꜣ:0-1 ·sn:2-4'),
 ]},
# 3  w143-w149  see, I rejoice upon the standard, upon my seat
{'l': "see · I · rejoice-I · upon · the-standard · upon · my-seat",
 'i': "See, I am in joy upon the standard, upon my seat.",
 'n': "Budge prints às and kuà, 'Behold me'; the signs are divided differently here. The reed i, the folded cloth s and the basket k are isk, the particle 'see, now', which opens a statement; the chick w and the seated man are wi, the dependent pronoun 'I', its subject. ḥꜥy·kwi is the wick ḥ, U15 for ꜥ, two oblique strokes y, a man with both arms raised (A28) and the roll as classifiers, then the stative ending ·kwi 'I' (k, w and the seated man): ḥꜥi 'rejoice', a form of ḥꜥꜥ, 'I am in joy'. Budge translates 'I am exalted', perhaps from the raised arms, but the word with ḥ and ꜥ is the verb of rejoicing; the same signs write the verb of rejoicing in Spells 133 and 134. His numeral 14 stands before the seated man, and the word keeps line 13. ḥr 'upon' is the face with a stroke. iꜣt is the reed, the vulture ꜣ, t and a standard on its pole (R12, approximate): the standard that carries a god's emblem; no 'my' is written with it ('[my]' is Budge's). st·i 'my seat' is the seat (Q1), which writes st, with t, the house as classifier and ·i. Raised on a standard like a god's image, the speaker is shown on high for all to see.",
 'words': [
  ([143, (144, 0, 1)], 'isk', 'isek', 'p:i p:s p:k', 'isk:0-2'),
  ((144, 1, 3), 'wi', 'wi', 'p:w d', 'wi:0-1'),
  (145, 'ḥꜥy·kwi', 'haykwi', 'p:ḥ p:ꜥ p:y d d s:·k s:w s:i', 'ḥꜥꜥ:0-4 ·kwi:5-7'),
  (146,) + HR,
  (147, 'iꜣt', 'iat', 'p:i p:ꜣ p:t d', 'iꜣt:0-3'),
  (148,) + HR,
  (149, 'st·i', 'seti', 'p:st c:t d s:·i', 'st:0-2 ·i:3'),
 ]},
# 4  w150-w156  I am Nu; the doer of wrong does not overthrow me
{'l': "I · Nu · not · am-overthrown-I · by · the-doer · of-wrong",
 'i': "I am Nu; I am not overthrown by the one who does wrong.",
 'n': "ink nw 'I am Nu': Nu, the primeval water, is the pot nw written three times (two not read), the sky (N1), three lines of water and the seated god, as in Spell 85. n, the arms with water, negates the next verb. ḫm·tw·i is the placenta ḫ and the owl m, then a tall wall with knobbed sides (O36, approximate) with a man pushing or striking at it (A24, approximate) and U15 as classifiers, then t and w, the passive ·tw, and ·i: the passive sḏm·f of ḫmi 'destroy, overthrow', 'I am not overthrown'; the wall and the man pushing at it show what the word means. in 'by' is the reed over water n, naming the agent. iri 'the doer' is the eye ir alone, the participle of iri 'do, make', and isft 'wrong' is the reed, s, f, t, a small bird (G37) and two strokes, the classifiers of bad things: iri isft 'the one who does wrong'. Nu was before the world was made; the doer of wrong cannot touch what is older than order itself.",
 'words': [
  (150,) + INK,
  (151,) + NW,
  (152,) + NEG,
  (153, 'ḫm·tw·i', 'khemtui', 'p:ḫ p:m d d d p:t p:w s:·i', 'ḫmi:0-4 sḏm·tw·f:5-6 ·i:7'),
  (154,) + IN,
  (155,) + IRI,
  (156, 'isft', 'isefet', 'p:i p:s p:f p:t d d', 'isft:0-5'),
 ]},
# 5  w157-w159  I am Shu of primeval time
{'l': "I · Shu · of-primeval-time",
 'i': "I am Shu of primeval time.",
 'n': "ink is written here with a stroke where the seated man usually stands (W24, V31, Z1). Budge's numeral 15 stands after it, and Shu begins line 15. šw 'Shu' is the feather šw (H6) with the seated god: the god of the air, who holds up the sky. pꜣwt is the flying pintail pꜣ (G40), the vulture ꜣ as complement, the chick w and t, then two loaves (X4 and X6, approximate) over plural strokes, the seated god and a stroke as classifiers: pꜣwt 'the primeval time', in a direct genitive, 'Shu of primeval time'. The loaves are the classifiers of pꜣwt because the same word means a kind of offering cake. With the seated god after them the word may also be pꜣwty 'the Primeval One', its ending not written ('Shu the Primeval'); Budge reads 'of primæval matter'. Shu was the first god the creator brought forth, so he belongs to the beginning.",
 'words': [
  (157, 'ink', 'inek', 'p:in p:k d', 'ink:0-2'),
  (158, 'šw', 'Shu', 'p:šw d', 'šw:0-1'),
  (159, 'pꜣwt', 'paut', 'p:pꜣ c:ꜣ p:w p:t d d d d d', 'pꜣwt:0-8'),
 ]},
# 6  w160-w165  my ba is the god, my ba is eternity
{'l': "my-ba · it-is · the-god · my-ba · it-is · eternity",
 'i': "My ba is the god; my ba is eternity.",
 'n': "bꜣ·i 'my ba' is the ram (E10), which writes bꜣ, with the incense bowl (R7) at its foot as a classifier, as elsewhere in the papyrus, a stroke over its back and ·i. pw is p and w: in A pw B, a sentence with no verb, it links two nouns, 'A is B', literally 'A, it is B'. nṯr 'the god' is the flag with the seated god. ḥḥ is the wick ḥ twice with the sun-disc (N5) between them as classifier: ḥḥ 'eternity', time without end; the same word is 'a million', and the god Heh who embodies it. The ba is the form in which a being moves and shows itself; the speaker's is divine and without end.",
 'words': [
  (160,) + BAI,
  (161,) + PW,
  (162,) + NTR,
  (163,) + BAI,
  (164,) + PW,
  (165, 'ḥḥ', 'heh', 'p:ḥ d p:ḥ', 'ḥḥ:0-2'),
 ]},
# 7  w166-w173  I am the creator of darkness, who makes his place in the limits of the sky
{'l': "I · the-creator · of-darkness · who-makes · his-place · in · the-limits · of-the-sky",
 'i': "I am the creator of darkness, who makes his place in the limits of the sky.",
 'n': "ink 'I am'. qmꜣ is the hill q, the vulture ꜣ with the throw-stick qmꜣ (T14, approximate) behind its back, Aa15 for m, the plant with a bird (M15, approximate) and the roll: the participle 'creator', in a direct genitive with kkw 'darkness', the basket k twice, two oblique strokes (not read), the chick w, the sky with a star hanging from it (N2, approximate), the classifier of night, and plural strokes. iri 'who makes' is the eye ir alone, the participle. st·f 'his place' is the seat st with t, the house and a stroke, and ·f; ·f may refer to the speaker ('who makes his own place') or to the darkness ('its place'). Budge's numeral 16 stands before iri, which begins line 16. m 'in'. ḏrw is the bundle of flax ḏr (M36, approximate) with r, w, a sign printed like a road lined with shrubs (N31, approximate) and plural strokes: ḏrw 'the limits, the furthest ends'. ḥrt 'the sky' is the face ḥr with r, t and the sky sign. Before the sun was born there was darkness, and its maker set it at the edges of the sky, where night waits.",
 'words': [
  (166,) + INK,
  (167,) + QMA,
  (168, 'kkw', 'keku', 'p:k p:k d p:w d d', 'kkw:0-5'),
  (169,) + IRI,
  (170, 'st·f', 'setef', 'p:st c:t d d s:·f', 'st:0-3 ·f:4'),
  (171,) + M,
  (172, 'ḏrw', 'djeru', 'p:ḏr c:r p:w d d', 'ḏr:0-4'),
  (173,) + HRT,
 ]},
# 8  w174-w177  he is the ruler of eternity
{'l': "ruler · it-is · of · everlastingness",
 'i': "He is the ruler of everlastingness.",
 'n': "ḥqꜣ is the crook ḥqꜣ (S38) with the hill q as complement: 'ruler'. pw 'it is' stands inside the noun phrase, after its first word, as it does in Egyptian: ḥqꜣ pw n ḏt 'it is the ruler of everlastingness'. n is the genitive. ḏt is the cobra ḏ and t with the flat land sign (N16, approximate) as classifier, the usual writing of ḏt 'everlastingness', time that stays unchanged; Budge transliterates t'etta, reading the land sign too, but it is the classifier. Budge gives pw no English. The sentence speaks of the creator of darkness in the third person, 'he is'; pw could also be the demonstrative after ḥqꜣ, 'that ruler of everlastingness', still describing the speaker.",
 'words': [
  (174, 'ḥqꜣ', 'heqa', 'p:ḥqꜣ c:q', 'ḥqꜣ:0-1'),
  (175,) + PW,
  (176,) + N,
  (177, 'ḏt', 'djet', 'p:ḏ p:t d', 'ḏt:0-2'),
 ]},
# 9  w178-w180  I am the jubilant one of Nebu
{'l': "I · the-one-who-rejoices · of-Nebu",
 'i': "I am the jubilant one of Nebu (?).",
 'n': "ink 'I am'. ḥꜥy is spelled like ḥꜥy·kwi in line 13 without its ending: the wick ḥ, U15 for ꜥ, two strokes y, the man with raised arms and the roll, here the participle 'the one who rejoices' (Budge: 'the exalted one'). nbw is the basket nb (V30), the foot b as complement, the chick w and the crossed circle of a town (O49) as classifier: a place, Nebu, not otherwise known in the published parts; the word is spelled like nbw 'gold', and the name may mean 'the Golden (town)'. No preposition is written: ḥꜥy nbw is taken as a direct genitive, 'the jubilant one of Nebu'; Budge supplies '[in]'. The reading of the place is doubtful.",
 'words': [
  (178,) + INK,
  (179, 'ḥꜥy', 'hay', 'p:ḥ p:ꜥ p:y d d', 'ḥꜥꜥ:0-4'),
  (180, 'nbw', 'Nebu', 'p:nb c:b p:w d', 'nbw:0-3'),
 ]},
# 10  w181-w186  I am young in the town, I grow young (?) in my field
{'l': "am-young-I · in · the-town · grow-young(?)-I · in · my-field",
 'i': "I am young in the town; I grow young (?) in my field.",
 'n': "ḥwn·i is the wick ḥ, the hare wn (E34) with water n as complement, a seated child with hand to mouth (A17, approximate) as classifier and ·i: ḥwn 'be young', a sḏm·f, 'I am young'. m niwt 'in the town': niwt is the crossed circle (O49, approximate), which writes niwt, with t and a stroke. Budge's numeral 17 stands before the next word, which begins line 17. iꜣdw·i is the reed i, the vulture ꜣ, a long flat sign read as the hand d (D46, approximate), the chick w, the seated child (A17, approximate) and a small bird (G37, approximate) as classifiers, and ·i. The word is doubtful. It stands beside ḥwn and has the same child, so it is taken as another verb of youth, 'I grow young', following Budge's 'I become young'; but the small bird is the classifier of weak and bad things, and the same consonants write iꜣd 'be weak, wretched', 'I am frail'. Both are given in the glossary. m sḫt·i 'in my field': sḫt is the field with plants sḫt (M20), with t, a small pointed sign (N21, approximate) as classifier and a stroke, the only sign for ·i 'my'. Budge translates 'province'. The renewal of youth is the hope of the dead: to be born again every day like the sun.",
 'words': [
  (181, 'ḥwn·i', 'huni', 'p:ḥ p:wn c:n d s:·i', 'ḥwn:0-3 ·i:4'),
  (182,) + M,
  (183, 'niwt', 'niut', 'l:niwt c:t d', 'niwt:0-2'),
  (184, 'iꜣdw·i', 'iadui', 'p:i p:ꜣ p:d p:w d d s:·i', 'iꜣd:0-5 ·i:6'),
  (185,) + M,
  (186, 'sḫt·i', 'sekheti', 'p:sḫt c:t d s:·i', 'sḫt:0-2 ·i:3'),
 ]},
# 11  w187-w189  my name is Imperishable
{'l': "my-name · not · perishes",
 'i': "My name is 'He Does Not Perish'.",
 'n': "rn·i 'my name' is the mouth r and water n, with the man with hand to mouth (A2) as classifier and ·i. n sk is a name: n, the arms with water, the negative; sk is the folded cloth s, a sign printed as the wick ḥ (V28) that stands for the swab sk (V29), as elsewhere in Budge's type, the basket k as complement, the crossed sticks (Z9) and U15 as classifiers: sk 'perish', 'he does not perish', a negated sḏm·f standing as a noun. Budge reads 'Not-setting'. The circumpolar stars, which never set, were called 'those who do not know perishing'; the speaker takes a name of the same kind.",
 'words': [
  (187,) + RNI,
  (188,) + NEG,
  (189, 'sk', 'sek', 'c:s p:sk c:k d d', 'sk:0-4'),
 ]},
# 12  w190-w198  my name is Ba, creator of Nu, who makes his seat in the necropolis
{'l': "my-name · Ba · creator · of · Nu · who-makes · his-seat · in · the-necropolis",
 'i': "My name is Ba, creator of Nu, who makes his seat in the necropolis.",
 'n': "rn·i 'my name', as before. bꜣ 'Ba' is the ram with the incense bowl before it and a stroke over its hindquarters, here a name: the ba as a being in its own right. qmꜣ 'creator' is spelled as in line 15, with the throw-stick (T14, approximate) over the vulture's back. n is the genitive 'of', and nw 'Nu' is the three pots, the sky (N1, approximate), the water and the seated god, as in line 14: the ba claims to have made the primeval water itself. iri st·f 'who makes his seat', the participle and the seat st with t, the house (O1, approximate) and ·f; Budge's numeral 18 stands before st·f, which begins line 18. m ẖrt-nṯr 'in the necropolis': the flag of the god (R8) is written first for honour, then the mouth r and the bundle ẖr (T28); ẖrt-nṯr, literally 'what is under the god', is the realm of the dead (Budge: Neter-χert, 'the underworld'). The feminine t is not written.",
 'words': [
  (190,) + RNI,
  (191, 'bꜣ', 'ba', 'd l:bꜣ d', 'bꜣ:0-2'),
  (192,) + QMA,
  (193,) + N,
  (194,) + NW,
  (195,) + IRI,
  (196, 'st·f', 'setef', 'p:st c:t d s:·f', 'st:0-2 ·f:3'),
  (197,) + M,
  (198, 'ẖrt-nṯr', 'kheret-netjer', 'l:nṯr c:r p:ẖr', 'ẖrt-nṯr:0-2'),
 ]},
# 13  w199-w205  my nest is not seen, the egg is not broken for me
{'l': "not · has-been-seen · my-nest · not · is-broken · for-me · the-egg",
 'i': "My nest has not been seen; the egg is not broken for me.",
 'n': "n is here the arms sign alone (D35, approximate), the negative. mꜣꜣ·n·tw is the eye (D4), a classifier, with the sickle mꜣ (U1) beneath it, which carries the sound, the vulture ꜣ, water n and t with w: n sḏm·n·tw·f, the passive of the sḏm·n·f, 'has not been seen'. Budge prints seś and à as two groups; they are joined here as one word, sš·i: the nest with young birds (G48, approximate), which writes sš 'nest', a small pointed sign (N21, approximate) and a stroke, then the seated man ·i, 'my nest', the subject. The second n, the arms sign again, stands in Budge's square brackets: it is his restoration of damage in the papyrus, and the parallel clause before it asks for it. Budge's seṭ - tu - nà is divided here into two words. sd·tw is the folded cloth s and the hand d, then the small pointed sign, the crossed sticks (Z9), the classifier of breaking, and U15, then t and w: the passive sḏm·f of sd 'break', 'is broken'. n·i is water n and the seated man, the preposition n with ·i, 'for me', standing before the noun subject as a pronoun must. swḥt 'the egg' is s, w, the wick ḥ and t with the egg (H8) as classifier; no 'my' is written ('[my]' is Budge's). Budge reads 'I have not cracked my egg', which makes the n after the passive a sḏm·n·f; as the signs stand the egg is the subject. The speaker was never hatched: like the creator he came into being of himself.",
 'words': [
  (199,) + NEG1,
  (200, 'mꜣꜣ·n·tw', 'maanetu', 'd p:mꜣ c:ꜣ p:n p:t p:w', 'mꜣꜣ:0-2 sḏm·n·f:3 sḏm·tw·f:4-5'),
  ([201, 202], 'sš·i', 'seshi', 'l:sš d d s:·i', 'sš:0-2 ·i:3'),
  (203,) + NEG1,
  ((204, 0, 7), 'sd·tw', 'sedtu', 'p:s p:d d d d p:t p:w', 'sd:0-4 sḏm·tw·f:5-6', {'q': '0-1:2*3-4-5-6'}),
  ((204, 7, 9), 'n·i', 'eni', 'p:n s:·i', 'n:0 ·i:1', {'q': '0:1'}),
  (205, 'swḥt', 'suhet', 'p:s p:w p:ḥ p:t d', 'swḥt:0-4'),
 ]},
# 14  w206-w208  I am the lord of millions (of years)
{'l': "I · the-lord · of-millions",
 'i': "I am the lord of millions (of years).",
 'n': "ink 'I am'. nb 'lord' is the basket nb (V30) alone. ḥḥ is the kneeling god with raised arms (C11), Heh, who writes the word 'million' by himself, with a stroke and plural strokes: nb ḥḥ 'the lord of millions', of years understood, a title of the sun-god and of Osiris; the word 'years' is not written (Budge: 'millions of years').",
 'words': [
  (206,) + INK,
  (207,) + NB,
  (208, 'ḥḥ', 'heh', 'l:ḥḥ d d', 'ḥḥ:0-2'),
 ]},
# 15  w209-w213  I have made my nest in the limits of the sky
{'l': "have-made-I · my-nest · in · the-limits · of-the-sky",
 'i': "I have made my nest in the limits of the sky.",
 'n': "ir·n·i 'I have made' is the eye ir, water n and the seated man, the sḏm·n·f. sšw·i 'my nest' is here spelled out: the bolt s (said s), the pool š (N37, approximate, printed with a single slash), the chick w, the nest with young birds (G48, approximate) as classifier, a stroke and the small pointed sign (N21, approximate), and ·i. Budge's numeral 19 stands inside the word, before the nest, and the word keeps line 18. m 'in'. ḏrw ḥrt 'the limits of the sky', as in line 16; here the classifier after ḏrw is a beam on posts (U38, approximate), as in Spell 78. The nest set at the edge of the sky may be where the sun rises each morning.",
 'words': [
  (209, 'ir·n·i', 'ireni', 'p:ir p:n s:·i', 'ir:0 sḏm·n·f:1 ·i:2'),
  (210, 'sšw·i', 'seshui', 'p:z p:š p:w d d d s:·i', 'sš:0-5 ·i:6'),
  (211,) + M,
  (212, 'ḏrw', 'djeru', 'p:ḏr c:r p:w d d', 'ḏr:0-4'),
  (213,) + HRT,
 ]},
# 16  w214-w218  I go down to the earth of Geb
{'l': "go-down-I · to · the-earth · of · Geb",
 'i': "I go down to the earth of Geb.",
 'n': "hꜣ·i is the courtyard h (O4), the vulture ꜣ, the walking legs (D54, approximate, printed as a small caret) as the classifier of movement and ·i: the sḏm·f of hꜣi 'go down', 'I go down'. r 'to' is the mouth. tꜣ 'the earth' is the flat land sign (N16, approximate) alone. n is the genitive. gb 'Geb' is the goose gb (G38, approximate), the foot b as complement and the seated god (Budge: Seb). Geb is the earth god, father of Osiris; the speaker moves freely from the limits of the sky down to the earth.",
 'words': [
  (214, 'hꜣ·i', 'hai', 'p:h p:ꜣ d s:·i', 'hꜣi:0-2 ·i:3'),
  (215,) + R,
  (216, 'tꜣ', 'ta', 'l:tꜣ', 'tꜣ:0'),
  (217,) + N,
  (218, 'gb', 'Geb', 'p:gb c:b d', 'gb:0-2'),
 ]},
# 17  w219-w220  my evil is driven away
{'l': "is-driven-away · my-evil",
 'i': "My evil is driven away.",
 'n': "dr is the hand d, the mouth r and U15 as classifier, the spelling of dr 'drive away, remove', as in Spell 17. No suffix is written after it: Budge transliterates ṭer - [à], with the 'I' in brackets in his transliteration only, and there is no sign for it on the papyrus. As the signs stand, dr is a passive sḏm·f with the noun after it as its subject: 'my evil is driven away'. ḏwt·i is the mountain ḏw (N26, approximate), t, the chick w as complement, a small bird (G37, approximate) and plural strokes as classifiers and ·i: ḏwt 'evil', what is wrong in a person, here the speaker's own. If the scribe meant dr·i, the sense is 'I drive away my evil'. Either way the speaker is cleansed of what would bar him from the gods.",
 'words': [
  (219, 'dr', 'der', 'p:d p:r d', 'dr:0-2'),
  (220, 'ḏwt·i', 'djuti', 'p:ḏw p:t c:w d d s:·i', 'ḏw:0-4 ·i:5'),
 ]},
# 18  w221-w225  I have seen my father as the lord of Shaut
{'l': "have-seen-I · my-father · as · the-lord · of-Shaut",
 'i': "I have seen my father as the lord of Shaut (?).",
 'n': "mꜣꜣ·n·i is the eye with the sickle mꜣ beneath it, the vulture ꜣ, water n and the seated man: the sḏm·n·f of mꜣꜣ 'see', 'I have seen'. itf·i 'my father' is the reed i, t and the viper f, the seated man as classifier and a second seated man for ·i; Budge's numeral 20 stands between the two seated men, and the word keeps line 19. m 'as'. nb 'lord' is the basket. šꜥwt is the pool š (N37), U15 for ꜥ, the chick w and t, then the crossed circle of a town (O49, approximate), a bar with three upright ticks (N23, approximate, the irrigation canal), t again and plural strokes: a place, read šꜥwt and said Shaut (Budge: Śāutet, 'Shautet'), not otherwise known in the published parts. The second t is taken as a complement; the reading of the name is doubtful. The father may be Osiris or Geb, named just before; the text does not say.",
 'words': [
  (221, 'mꜣꜣ·n·i', 'maaeni', 'd p:mꜣ c:ꜣ p:n s:·i', 'mꜣꜣ:0-2 sḏm·n·f:3 ·i:4'),
  (222, 'itf·i', 'itefi', 'p:i p:t p:f d s:·i', 'itf:0-3 ·i:4'),
  (223,) + M,
  (224,) + NB,
  (225, 'šꜥwt', 'Shaut', 'p:š p:ꜥ p:w p:t d d c:t d', 'šꜥwt:0-7'),
 ]},
# 19  w226-w230  as for the Osiris [blank], his body is in Heliopolis
{'l': "as-for · the-Osiris · […] · his-body · which-is-in · Heliopolis",
 'i': "As for the Osiris […], his body is in Heliopolis,",
 'n': "ir 'as for' is the reed i and the mouth r: the particle that puts a noun first as the topic of what follows. wsir 'the Osiris' is written here with the throne ws before the eye ir and no seated god. After it the scribe left a space for the owner's name and never filled it in: Budge prints a box marked '1½ inch blank' in the line of signs and '[Ani]' in his English. The name is not supplied here; '[…]' marks the blank. ḏt·f 'his body' is the cobra ḏ and t with a stroke and ·f: ḏt 'body, person', spelled like ḏt 'everlastingness' in line 16 but with a stroke in place of the land sign. imy is the reed, the im sign (Z11), the owl m and two strokes y: the nisba 'which is in'. iwnw 'Heliopolis' is the pillar iwn (O28), the pot nw and the crossed circle of a town (O49, approximate) (Budge: Annu). The dead person, an Osiris, has his body at rest in the sun's city.",
 'words': [
  (226, 'ir', 'ir', 'p:i p:r', 'ir:0-1'),
  (227, 'wsir', 'Osiris', 'p:ws p:ir', 'wsir:0-1'),
  (228, 'ḏt·f', 'djetef', 'p:ḏ p:t d s:·f', 'ḏt:0-2 ·f:3'),
  (229, 'imy', 'imy', 'c:i p:im c:m p:y', 'imy:0-3'),
  (230, 'iwnw', 'Iunu', 'p:iwn p:nw d', 'iwnw:0-2'),
 ]},
# 20  w231-w238  for the span of those who are with Khui, upon the Mound of the West; the ibis (?)
{'l': "the-span · of · those-who-are-in · Khui · upon · the-mound · of-the-West · ibis(?)",
 'i': "for the span of time (?) of those who are with Khui, upon the Mound of the West. The ibis (?).",
 'n': "The end of the spell is obscure, and its reading is doubtful. ḥnty is the wick ḥ, a horn (F16, approximate) as classifier, water n, t, two strokes y and the roll: the word ḥnty 'span of time, age', spelled as in Spell 78, here taken as an adverb, 'for the span (of time)'. n is the genitive 'of'. imyw is the im sign (Z11) with w and a stroke, without the reed or the owl: 'those who are in'. ḫwi is the placenta ḫ, the chick w, two strokes i and the seated god: a god Khui (Budge: Khui), not otherwise known in the published parts; the name is spelled like ḫwi 'protect' and may mean 'the Protector'. imyw ḫwi, 'those who are in Khui', is taken as his company, 'those who are with Khui'. ḥr 'upon' is the face with a stroke. iꜣt is the reed, the vulture ꜣ and t with the small pointed sign (N21, approximate) and a stroke: iꜣt 'mound', a place of burial and of a god's cult; no standard is printed here. imntt 'the West' is the emblem of the West (R14), t twice and the desert hills (N25), in a direct genitive: 'the Mound of the West'. Last, hb is the courtyard h, the foot b and an ibis (G26, approximate, printed without its standard): hb 'ibis', the bird of Thoth. How it fits the sentence is not clear; Budge, with a query, translates 'a messenger', perhaps thinking of hꜣb 'send', which is written with the same bird. Budge's 'ordered by' for ḥnty n reads ḥn 'command, entrust', which the horn does not spell. This is the end of Spell 84.",
 'words': [
  (231, 'ḥnty', 'henty', 'p:ḥ d p:n p:t p:y d', 'ḥnty:0-5'),
  (232,) + N,
  (233, 'imyw', 'imyu', 'p:im p:w d', 'imy:0-2'),
  (234, 'ḫwi', 'Khui', 'p:ḫ p:w p:i d', 'ḫwi:0-3'),
  (235,) + HR,
  (236, 'iꜣt', 'iat', 'p:i p:ꜣ p:t d d', 'iꜣt:0-4'),
  (237, 'imntt', 'imentet', 'p:imnt c:t p:t d', 'imntt:0-3'),
  (238, 'hb', 'heb', 'p:h p:b d', 'hb:0-2'),
 ]},
]
