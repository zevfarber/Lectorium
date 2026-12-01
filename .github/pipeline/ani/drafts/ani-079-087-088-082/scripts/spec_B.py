# Spell 79, second half: w116..w196 (Plate 26, lines 12-18)

M = ('m', 'em', 'p:m', 'm:0')
N = ('n', 'en', 'p:n', 'ny:0')                                      # genitive n 'of'
NB = ('nb', 'neb', 'p:nb', 'nb:0')
NTR = ('nṯr', 'netjer', 'l:nṯr d', 'nṯr:0-1')                              # R8 A40
NTRW = ('nṯrw', 'netjeru', 'l:nṯr d d', 'nṯr:0-2')                         # R8 Z1 Z2
PWY = ('pwy', 'puy', 'p:p p:w p:y p:y', 'pwy:0-3')                         # Q3 G43 M17 M17
SW = ('sw', 'su', 'p:sw c:w', 'sw:0-1')                                    # M23 G43
IINI = ('ii·n·i', 'iieni', 'p:ii c:i d p:n s:·i', 'ii:0-2 sḏm·n·f:3 ·i:4')  # M18 M17 D54 N35 A1
XAKWI = ('ḫꜥ·kwi', 'khakwi', 'p:ḫꜥ c:ꜥ d s:·k s:w s:i', 'ḫꜥ:0-2 ·kwi:3-5')  # N28 U15 Y1a V31 G43 Z1
HR = ('ḥr', 'her', 'l:ḥr d', 'ḥr:0-1')                                     # D2 Z1
MAASN = ('mꜣꜣ·sn', 'maasen', 'd p:mꜣ c:ꜣ p:ꜣ s:·z s:n d', 'mꜣꜣ:0-3 ·sn:4-6')  # D4 U1 G1 G1 O34 N35 Z2

HINTS = {
 'swri': "to drink (verb, 3ae-inf.; written with the bolt s and the swallow wr, with water and the man with hand to mouth as classifiers; Budge: surà-à, 'I drink')",
 'ṯḥḥ': "to exult, rejoice (verb; written with the tethering rope ṯ and two wicks ḥḥ; Budge: θeḥeḥ, 'rejoice')",
}

BROADEN = {
 'm': "also written im before a noun (im ꜣḫt 'in the horizon'), with the reed and the im sign, the spelling of later texts · also 'against' (of hostility: im·i 'against me')",
 'tp': "also the beginning, the first part of a span of time (with a word of time: tp mšrw 'the head of the evening', nightfall)",
 'sṯs': "a second word of the same spelling (?): a drink, perhaps a kind of wine or beer (noun; written s-ṯs-s with two strokes and a jar as classifier; reading and sense doubtful; Budge: seθes, 'wine (?)')",
}

UNITS = [
# 0  w116-w118  I have come, knowing you
{'l': "have-come-I · knowing · you",
 'i': "I have come, knowing you.",
 'n': "ii·n·i 'I have come': the sign ii (M18, a reed with walking legs) with the reed i as complement and the walking legs as classifier, then water n, the n of the sḏm·n·f, and the seated man ·i, as in line 9. Budge reads the next group χer 'to' and joins it to θen ('to you'), but the papyrus writes the mouth r over the placenta ḫ with the roll Y1a, the spelling of rḫ 'know' (as in lines 5 and 11), not ḫr. As it stands it reads rḫ ṯn 'knowing you': rḫ is the stative of 'know' with its ending ·kwi not written (in line 7 only the basket k of it is written), and ṯn is the plural dependent pronoun 'you', the rope ṯ and water n over plural strokes, as in rḫ·kwi ṯn 'I know you' in lines 7 and 10. The scribe may have meant ḫr·ṯn 'to you', which he writes in the same words at line 14 (ii·n·i ḫr·ṯn), and that is how Budge reads it; since what stands also gives good sense, it is translated as written. The 'you' are the gods greeted in the first half of the spell.",
 'words': [
  (116,) + IINI,
  (117, 'rḫ', 'rekh', 'p:r p:ḫ d', 'rḫ:0-2'),
  (118, 'ṯn', 'tjen', 'p:ṯ p:n d', 'ṯn:0-2'),
 ]},
# 1  w119-w128  appeared as that god there
{'l': "appeared-I · as · god · that · there · among · people · living · among · the-gods",
 'i': "I have appeared as that god who is there among people and lives among the gods.",
 'n': "ḫꜥ·kwi is the hill with the rays of the rising sun (N28, approximate), which writes ḫꜥ, with U15 for ꜥ as its complement and the roll Y1a, then the stative ending ·kwi 'I' (k, w and a stroke), as in lines 7 and 8: 'I have appeared (in glory)': ḫꜥ is the word for a king rising on his throne and the sun rising on the horizon. m 'as'. nṯr 'god' is the flag with the seated god; Budge transliterates neteru, a plural, but prints one god and translates 'god', and his signs are followed. pwy 'that' is p, w and two reeds, after its noun. im is the reed and the im sign (Z11, crossed planks), the adverb 'there'; it is taken with m rmṯ after it: 'there, among people'. rmṯ is r and the tethering rope ṯ with the seated man and woman and a single stroke for the plural, the classifiers of human beings. ꜥnḫ is the ankh with n and ḫ as complements: the participle 'living', taken as describing the god; it could also go with rmṯ, 'among living people'. nṯrw 'the gods' is the flag with one stroke over three; Budge's numeral 13 stands before it, and line 13 begins there. The speaker claims to be at home in both worlds, on earth among the living and among the gods.",
 'words': [
  (119,) + XAKWI,
  (120,) + M,
  (121,) + NTR,
  (122,) + PWY,
  (123, 'im', 'im', 'c:i p:im', 'im:0-1'),
  (124,) + M,
  (125, 'rmṯ', 'remetj', 'p:r p:ṯ d d d', 'rmṯ:0-4'),
  (126, 'ꜥnḫ', 'ankh', 'p:ꜥnḫ c:n c:ḫ', 'ꜥnḫ:0-2'),
  (127,) + M,
  (128,) + NTRW,
 ]},
# 2  w129-w136  strong before you as that god high on his standard
{'l': "am-strong-I · before-you · as · god · that · high · upon · his-standard",
 'i': "I am strong before you as that god who is high upon his standard.",
 'n': "wsr·i is the head and neck of a jackal on a stick (F12, approximate), the sign wsr, with s and r as complements, U15 as a classifier (Budge does not read it) and the seated man ·i: the sḏm·f of wsr 'be strong', 'I am strong'. ḫr·ṯn 'before you' is the placenta ḫ over the mouth r, the preposition ḫr, used of persons ('to, with, in the presence of'), with ·ṯn 'you' (plural), written with the rope ṯ and said -tjen. m nṯr pwy 'as that god', as in the line before. qꜣ is the hill-slope q (N29), the vulture ꜣ, a man with both arms raised (A28, approximate) and the roll: the classifiers of height and of rejoicing. It is the participle of qꜣi 'be high', 'who is high'. ḥr 'upon' is the face with a stroke. iꜣt·f is the reed, the vulture ꜣ, t and a standard on its pole (R12, approximate) as classifier, with ·f, the horned viper, the suffix pronoun 'his': 'his standard', the pole on which a god's image or emblem was carried and set up. A god raised on his standard is a god shown high for all to see, as the speaker now is among the gods.",
 'words': [
  (129, 'wsr·i', 'weseri', 'p:wsr c:s c:r d s:·i', 'wsr:0-3 ·i:4'),
  (130, 'ḫr·ṯn', 'khertjen', 'p:ḫ p:r s:·ṯ s:n d', 'ḫr:0-1 ·tn:2-4'),
  (131,) + M,
  (132,) + NTR,
  (133,) + PWY,
  (134, 'qꜣ', 'qa', 'p:q p:ꜣ d d', 'qꜣ:0-3'),
  (135,) + HR,
  (136, 'iꜣt·f', 'iatef', 'p:i p:ꜣ p:t d s:·f', 'iꜣt:0-3 ·f:4'),
 ]},
# 3  w137-w142  the gods have come to him in rejoicing
{'l': "have-come · to-him · the-gods · in · rejoicing",
 'i': "The gods have come to him in rejoicing;",
 'n': "Budge prints three groups here, iu, en and nef, under one English phrase, '[When] he cometh'. iu and en are joined as one word, iw·n: the walking legs, which can write iw by themselves, with the chick w as complement and water n: the sḏm·n·f of iwi 'come', 'have come'. n·f 'to him' is the preposition n with ·f. A pronoun dative stands before a noun subject, so nṯrw 'the gods' is the subject: 'the gods have come to him', 'him' being the god high on his standard. m ḥꜥꜥwt 'in rejoicing' is the owl m, then the wick ḥ, U15 twice for ꜥ (as in Spell 15), t, w, a man with raised arms (A28, approximate), the roll and a stroke: the noun 'rejoicing', from ḥꜥꜥ. The reading is doubtful. Budge reads a temporal clause, 'when he comes, the gods are in rejoicing', which needs the extra n removed (iw·n·f, 'he has come') and then makes nṯrw m ḥꜥꜥwt a sentence without a verb, as in Spell 15; the signs as they stand give the reading above, and both say the same thing: the god's arrival is greeted with joy.",
 'words': [
  ([137, 138], 'iw·n', 'iuen', 'l:iw c:w p:n', 'iwi:0-1 sḏm·n·f:2'),
  (139, 'n·f', 'enef', 'p:n s:·f', 'n:0 ·f:1'),
  (140,) + NTRW,
  (141,) + M,
  (142, 'ḥꜥꜥwt', 'haaut', 'p:ḥ p:ꜥ p:ꜥ p:t p:w d d d', 'ḥꜥꜥ:0-7'),
 ]},
# 4  w143-w147  goddesses and women exult over him
{'l': "exult · for-him · goddesses · women · see-they · him",
 'i': "goddesses and women exult over him when they see him.",
 'n': "Budge's θeḥeḥ-nef is split into ṯḥḥ and n·f. ṯḥḥ is the tethering rope ṯ and two wicks ḥḥ, then a flat sign (U15, approximate) and the seated man, both taken as classifiers; the seated man is taken as a classifier, not the suffix ·i, since the subjects follow (read as ·i, 'I exult over him', the goddesses and women would need mꜣꜣ·sn as their verb, 'goddesses and women see him'; the reading is doubtful): ṯḥḥ 'exult', a sḏm·f, with the dative n·f 'for him, over him' before the noun subjects, as in the clause before. nṯrwt 'goddesses' is the flag with t and r as complements, two strokes, the cobra (I12), the classifier of goddesses, and a stroke; the feminine plural ending is not written. ḥmwt 'women' is the bowl ḥm (N41, approximate), t and the seated woman with a stroke; the two nouns stand side by side, 'goddesses and women'. mꜣꜣ·sn is the eye with the sickle mꜣ (U1) written over it, the vulture ꜣ twice and ·sn 'they' (the bolt s, water n and plural strokes): a sḏm·f, 'they see', here a circumstantial clause, 'when they see'. sw 'him' is the dependent pronoun, the plant sw with w, the object of the verb. Gods and humans, heaven and earth, greet the rising god together.",
 'words': [
  ((143, 0, 5), 'ṯḥḥ', 'tjeheh', 'p:ṯ p:ḥ p:ḥ d d', 'ṯḥḥ:0-4', {'q': '0:1*2-3:4'}),
  ((143, 5, 7), 'n·f', 'enef', 'p:n s:·f', 'n:0 ·f:1', {'q': '0:1'}),
  (144, 'nṯrwt', 'netjerut', 'l:nṯr c:t c:r d d d', 'nṯrt:0-5'),
  (145, 'ḥmwt', 'hemut', 'p:ḥm p:t d d', 'ḥmt:0-3'),
  (146,) + MAASN,
  (147,) + SW,
 ]},
# 5  w148-w153  I have come to you, appeared on the throne of Ra
{'l': "have-come-I · to-you · appeared-I · on · the-throne · of-Ra",
 'i': "I have come to you, and I have appeared on the throne of Ra.",
 'n': "ii·n·i ḫr·ṯn 'I have come to you' (the sḏm·n·f), here with placenta ḫ over mouth r, the spelling of the preposition ḫr 'to' (of persons); ḫꜥ·kwi 'I have appeared', the stative with ·kwi, as before. m 'in, on'. st is the seat (Q1), which writes st, with t as complement and two strokes; Budge reads them as i (àuseti), but they are not read here: 'seat, throne'. rꜥ is r, U15 for ꜥ and the seated god with the sun-disc on his head (C1) as classifier: Ra, the sun-god, in a direct genitive, 'the seat of Ra'. m st rꜥ can also mean 'in the place of Ra', standing in for him. To appear on the sun-god's throne is to rise as the sun.",
 'words': [
  (148,) + IINI,
  (149, 'ḫr·ṯn', 'khertjen', 'p:ḫ p:r s:·ṯ s:n d', 'ḫr:0-1 ·tn:2-4'),
  (150,) + XAKWI,
  (151,) + M,
  (152, 'st', 'set', 'p:st c:t d', 'st:0-2'),
  (153, 'rꜥ', 'Ra', 'p:r p:ꜥ d', 'rꜥ:0-2'),
 ]},
# 6  w154-w158  I sit upon my seat in the horizon
{'l': "sit-I · upon · my-seat · in · the-horizon",
 'i': "I sit upon my seat in the horizon.",
 'n': "ḥms·i is a bowl with three points on its rim (N41, approximate), here writing ḥm, the bolt s, a seated figure with arms hanging (A7, approximate; it may be a plain seated man) as the classifier of sitting, and ·i: the sḏm·f of ḥms 'sit', 'I sit'. ḥr 'upon' is the face alone, without its stroke. st·i 'my seat' is the seat with t, the house as classifier (O1) and ·i. im is the reed, the im sign (Z11) and the owl m as complement: taken as the preposition m 'in', written im as in later texts; it could also be the nisba imy 'which is in', with its endings not written ('my seat which is in the horizon'), and the sense is the same. ꜣḫt 'the horizon' is the sun rising between two hills (N27), which writes ꜣḫt, with t as complement and the house as classifier. The horizon is the edge of the sky where the sun rises and sets, the sun-god's own place.",
 'words': [
  (154, 'ḥms·i', 'hemesi', 'p:ḥm p:z d s:·i', 'ḥms:0-2 ·i:3'),
  (155, 'ḥr', 'her', 'l:ḥr', 'ḥr:0'),
  (156, 'st·i', 'seti', 'p:st c:t d s:·i', 'st:0-2 ·i:3'),
  (157, 'im', 'im', 'c:i p:im c:m', 'm:0-2'),
  (158, 'ꜣḫt', 'akhet', 'l:ꜣḫt c:t d', 'ꜣḫt:0-2'),
 ]},
# 7  w159-w162  I receive offerings upon my altar
{'l': "receive-I · offerings · upon · my-altar",
 'i': "I receive offerings upon my altar.",
 'n': "šsp·i is the sign šsp (O42, approximate), with p as complement, U15 as classifier (as in the Hymn to Ra) and ·i: the sḏm·f of šsp 'receive, accept', 'I receive'. ḥtpwt 'offerings' is the loaf on a reed mat (R4), which writes ḥtp, with t and p as complements, then t, a long loaf (X4, approximate) as classifier and plural strokes: the plural of ḥtpt, spelled as in the part with Spells 86 and 77. ḥr 'upon' is the face with a stroke. ḫꜣwt·i 'my altar' is the altar or offering-table (R1, approximate), which writes ḫꜣwt by itself, with t as complement, a stroke and ·i. The speaker is fed like a god in his temple.",
 'words': [
  (159, 'šsp·i', 'shesepi', 'p:šsp c:p d s:·i', 'šsp:0-2 ·i:3'),
  (160, 'ḥtpwt', 'heteput', 'p:ḥtp c:t c:p p:t d d', 'ḥtpt:0-5'),
  (161,) + HR,
  (162, 'ḫꜣwt·i', 'khauti', 'l:ḫꜣwt c:t d s:·i', 'ḫꜣwt:0-2 ·i:3'),
 ]},
# 8  w163-w172  I drink setjes at nightfall
{'l': "drink-I · setjes · at-the-head-of · the-evening · as · noble-one · this · of · the-lord · of-mankind",
 'i': "I drink setjes at nightfall, as this noble one of the lord of mankind.",
 'n': "swr·i is the bolt s, a bird with a forked tail (G36, the swallow wr, approximate), r as complement, the reed i, then water and a man with his hand to his mouth (A2) as the classifiers of drinking, and ·i: the sḏm·f of swri 'drink', 'I drink'; Budge's numeral 16 stands before it. The next word is doubtful. It is the bolt s, a long knotted cord (S24, approximate), which writes ṯs, the bolt again as complement, two strokes, a small round jar with spikes (W22, approximate) and a stroke: sṯs, a word not otherwise known in this edition. The jar marks it as a drink, and Budge, with a query, translates 'wine (?)'; it is left untranslated here. The jar stands between sṯs and the next word, and may belong to either. tp mšrw 'at the head of the evening', at nightfall: tp is the head with a stroke; mšrw is the owl m, U15 (Budge reads ā, not read here, as the arm is not read in Spell 15), the pool š (N37, approximate), r, a recumbent lion (E23, approximate), which writes rw, w, and the sky with a star hanging from it (N2, approximate), the classifier of night. m sꜥḥ pn 'as this noble one': sꜥḥ is the bolt s, U15 for ꜥ, the wick ḥ and an ankh-like sign (S34, approximate) as classifier; it is the word for a noble, and for the noble body of a god or of the dead, which Budge renders 'mummy'. pn 'this' is p and n. n nb tmmw 'of the lord of mankind': the preposition n as the genitive, nb, and tmmw, written t, the sledge tm (U15, approximate), m, w, the seated man and woman and a stroke. tmmw 'all people' comes from tm 'complete', the root of the name of Atum, to whom the spell is first addressed; the lord of mankind is probably the creator.",
 'words': [
  (163, 'swr·i', 'suri', 'p:z p:wr c:r p:i d d s:·i', 'swri:0-5 ·i:6'),
  (164, 'sṯs', 'setjes', 'p:z p:ṯs c:z d d d', 'sṯs:0-5'),
  (165, 'tp', 'tep', 'l:tp d', 'tp:0-1'),
  (166, 'mšrw', 'mesheru', 'p:m d p:š c:r p:rw c:w d', 'mšrw:0-6'),
  (167,) + M,
  (168, 'sꜥḥ', 'seah', 'p:z p:ꜥ p:ḥ d', 'sꜥḥ:0-3'),
  (169, 'pn', 'pen', 'p:p p:n', 'pn:0-1'),
  (170,) + N,
  (171,) + NB,
  (172, 'tmmw', 'tememu', 'c:t p:tm p:m p:w d d d', 'tmmw:0-6'),
 ]},
# 9  w173-w180  exalted as that noble god, lord of the Great Mansion
{'l': "exalted-I · as · god · that · noble · the-lord · of-the-Mansion · Great",
 'i': "I am exalted as that noble god, the lord of the Great Mansion.",
 'n': "qꜣ·kwi is q, the vulture ꜣ, the man with raised arms (A28, approximate) and the roll, then ·kwi (the basket k, the chick w and a stroke): the stative of qꜣi 'be high', 'I am exalted', with the same ending as ḫꜥ·kwi. Budge's numeral 17 stands inside the word, before ·kwi, and it keeps line 16. m nṯr pwy 'as that god', as before. šps is a noble seated on a chair holding a flail (A51, approximate), which writes šps, the bolt s as complement, two strokes and a long flat sign (Aa13, approximate), taken as classifiers: 'noble', after its noun. nb ḥwt ꜥꜣt 'the lord of the Great Mansion': ḥwt is the enclosure (O6) with t and the house; ꜥꜣt is the column ꜥꜣ (O29, approximate) with U15 for ꜥ, the feminine t and the roll, 'great', agreeing with ḥwt. The Great Mansion is probably the sun's temple at Heliopolis, where Atum was worshipped.",
 'words': [
  (173, 'qꜣ·kwi', 'qakwi', 'p:q p:ꜣ d d s:·k s:w s:i', 'qꜣ:0-3 ·kwi:4-6'),
  (174,) + M,
  (175,) + NTR,
  (176,) + PWY,
  (177, 'šps', 'shepes', 'p:šps c:z d d', 'šps:0-3'),
  (178,) + NB,
  (179, 'ḥwt', 'hut', 'l:ḥwt c:t d', 'ḥwt:0-2'),
  (180, 'ꜥꜣt', 'aat', 'p:ꜥꜣ c:ꜥ p:t d', 'ꜥꜣ:0-3'),
 ]},
# 10  w181-w191  the gods rejoice when they see him
{'l': "rejoice · the-gods · see-they · him · at · his-coming-forth · beautiful · upon · the-body · of · Nut",
 'i': "The gods rejoice when they see him at his beautiful coming forth upon the body of Nut,",
 'n': "ḥꜥꜥwy is the wick ḥ, U15 twice for ꜥꜥ (Budge's āā), two strokes y, w, the man with raised arms (A28) and the roll, spelled as in Spell 15: taken as the verb 'rejoice' with nṯrw 'the gods' as its subject. The ending wy may also be the exclamation 'how …!' ('how the gods rejoice'), and in Spell 15 the same signs are the noun 'rejoicing'. mꜣꜣ·sn sw 'when they see him', as in line 14. m prw·f 'at his coming forth': m of time; prw is the house pr (O1) with r as complement, w and a stroke, with ·f: the noun 'coming forth', from pri. nfr 'beautiful' is the heart and windpipe nfr with f and r, after its noun. ḥr ẖt n nwt 'upon the body of Nut': ẖt is the belly of an animal (F32, approximate), which writes ẖ, with t and a stroke: 'belly, body'. n is the genitive. nwt is the crossed circle (O49), which writes nwt, as in Spell 15, with t as complement and the sky (N1) as classifier. Nut is the sky-goddess; her body arches over the earth, and the sun travels across it by day.",
 'words': [
  (181, 'ḥꜥꜥwy', 'haauy', 'p:ḥ p:ꜥ p:ꜥ p:y p:w d d', 'ḥꜥꜥ:0-6'),
  (182,) + NTRW,
  (183,) + MAASN,
  (184,) + SW,
  (185,) + M,
  (186, 'prw·f', 'peruef', 'p:pr c:r p:w d s:·f', 'prw:0-3 ·f:4'),
  (187, 'nfr', 'nefer', 'p:nfr c:f c:r', 'nfr:0-2'),
  (188,) + HR,
  (189, 'ẖt', 'khet', 'p:ẖ p:t d', 'ẖt:0-2'),
  (190,) + N,
  (191, 'nwt', 'Nut', 'p:nwt c:t d', 'nwt:0-2'),
 ]},
# 11  w192-w196  Nut gives birth to him every day
{'l': "bears · him · Nut · day · every",
 'i': "and Nut gives birth to him every day.",
 'n': "ms is the three fox skins tied together (F31), which write ms, with s as complement: the sḏm·f of msi 'give birth'. The dependent pronoun sw 'him' comes before the noun subject nwt, as a pronoun object must. Nut is written differently here: the pot nw (W24) with t and the sky, not the crossed circle of the line before. rꜥ nb 'every day' is r, U15 for ꜥ and the sun-disc (N5) as classifier: rꜥ 'sun, day', with nb 'every' after it. The sun is born of the sky-goddess each morning, and the speaker, who has appeared as that god, shares his daily birth. This is the end of Spell 79.",
 'words': [
  (192, 'ms', 'mes', 'p:ms c:s', 'msi:0-1'),
  (193,) + SW,
  (194, 'nwt', 'Nut', 'p:nw p:t d', 'nwt:0-2'),
  (195, 'rꜥ', 'ra', 'p:r p:ꜥ d', 'rꜥ:0-2'),
  (196,) + NB,
 ]},
]
