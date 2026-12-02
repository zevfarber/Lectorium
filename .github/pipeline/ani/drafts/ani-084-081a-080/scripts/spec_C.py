# spec_C.py — Spell 81A (w239..w270, Budge's Chapter LXXXI A, lines 1-4) and Spell 80 (w271..w407, Chapter LXXX,
# lines 1-12), Plate 28, Budge pp. 181-184.
# A word spec is (index, reading, say, roles, morph[, extras]); roles p/c/d/l/s/n with ':tr'; morph 'lemma:glyph-range'.

M = ('m', 'em', 'p:m', 'm:0')
N = ('n', 'en', 'p:n', 'ny:0')                                   # genitive n 'of'
R = ('r', 'er', 'p:r', 'r:0')
IW = ('iw', 'iu', 'p:i p:w', 'iw:0-1')                            # M17 G43
INK = ('ink', 'inek', 'p:in p:k d', 'ink:0-2')                    # W24 V31 A1|Z1
IRT = ('irt', 'iret', 'p:ir p:t', 'ir:0-1')                       # D4 X1
DD = ('ḏd', 'djed', 'p:ḏ p:d', 'ḏd:0-1')                          # I10 D46
IN = ('in', 'in', 'p:i p:n', 'in:0-1')                            # M17 N35
WSIR = ('wsir', 'Osiris', 'p:ir p:ws d', 'wsir:0-2')              # D4 Q1 A40
SS = ('sš', 'sesh', 'l:sš', 'sš:0')                               # Y3
ANY = ('ꜣny', 'Ani', 'p:ꜣ p:n d p:i p:i d', 'ꜣny:0-5')            # G1 N35 Z2 M17 M17 A1
MAAKHRW = ('mꜣꜥ-ḫrw', 'maa-kheru', 'p:mꜣꜥ l:ḫrw', 'mꜣꜥ-ḫrw:0-1')  # Aa11 P8
SSN = ('sšn', 'seshen', 'p:z p:š p:n d d', 'sšn:0-4')             # O34 N37 N35 Z4 M9
PR = ('pr', 'peri', 'p:pr c:r d', 'pri:0-2')                      # O1 D21 D54
IRY = ('iry', 'iry', 'p:i p:r p:y d d', 'iry:0-4')                # M17 D21 Z4 A47 Y1a
SW = ('sw', 'su', 'p:sw c:w', 'sw:0-1')                           # M23 G43
SSP = ('sšp', 'seshep', 'p:šsp c:p d', 'sšp:0-2')                 # O42 Q3 N5
SSP_S = ('sšp', 'seshep', 'p:s p:šsp c:p d', 'sšp:0-3')           # S29 O42 Q3 N5
NEG = ('n', 'en', 'p:n', 'n:0')                                   # D35 alone
II = ('ii', 'ii', 'p:ii c:i c:i d', 'ii:0-3')                     # M18 M17 Z4 D54
SMDT = ('smdt', 'semdet', 'd n:mḏ n:diw', 'smdt:0-2')             # Aa13 V20 Z15d
NT = ('nt', 'net', 'p:n p:t', 'ny:0-1')                           # N35 X1
HB = ('ḥb', 'heb', 'p:ḥb d', 'ḥb:0-1')                            # W3 N5
ITNI = ('iṯ·n·i', 'itjeni', 'p:iṯ c:ṯ d p:n s:·i', 'iṯi:0-2 sḏm·n·f:3 ·i:4')  # V15 X1 U15 N35 A1
HT_I = ('ẖt·i', 'kheti', 'p:ẖ p:t d s:·i', 'ẖt:0-2 ·i:3')         # F32 X1 Z1 A1
HNAF = ('ḥnꜥ·f', 'henaf', 'p:ḥ p:n p:ꜥ s:·f', 'ḥnꜥ:0-2 ·f:3')     # V28 N35 U15 I9
KKW_A = ('kkw', 'keku', 'p:k p:k d p:w d', 'kkw:0-4')             # V31 V31 Z4 G43 N2
KKW_B = ('kkw', 'keku', 'p:k p:k d p:w d d', 'kkw:0-5')           # V31 V31 Z4 G43 N2 Z1
KKW_C = ('kkw', 'keku', 'p:k p:k p:w d d d', 'kkw:0-5')           # V31 V31 G43 Z4 N2 (N5|Z1)
HMT = ('ḥmt', 'hemet', 'p:ḥm d d d', 'ḥmt:0-3')                   # N41 W24 W24 B1

HINTS = {
 'sšn': "lotus, the water lily (noun m.; written z-š-n with two strokes and the lotus flower as classifier; Budge: seśeni, 'lotus')",
 'šrt': "nose, nostril (noun f.; written š-r-i with the nose and a piece of flesh as classifiers, its t not written; Budge: śerà, 'nostril')",
 'wḫꜣ': "to seek, search for (verb; written w with the lotus-leaf ḫꜣ and its complements, the walking legs as classifier; Budge: uχᵃχ, 'run after')",
 'ꜥrq': "to bind, tie on (verb); band, girdle (?) (noun; written ꜥ-r-q with a looped cord and the roll as classifiers; Budge: ārq, 'the girdle')",
 'smdt': "the fifteenth day of the lunar month, the day of the full moon, and its festival (noun f.; written with the numeral 15; Budge: smat, 'the 15th day')",
}

BROADEN = {
 'sšp': "also, as a verb, to give light, illuminate (sšpt m kkw 'she who gives light in the darkness'; sšp·n·i kkw 'I have lit up the darkness'; written with s before the sign šsp)",
 'rḥwy': "also rḥty, a feminine dual written with t and two cobras: the two (female) companions, two goddesses, perhaps Isis and Nephthys (?) (Budge: reḥti, 'the two fighters')",
 'sꜣt': "a second word of the same spelling (?): a garment or cloth (?) (noun f.; written with the sign sꜣ and the cloth classifier; not otherwise known; Budge: saat, 'garment')",
 'iwty': "also used as a noun with a suffix, want, lack (?) (m iwty·s 'in its lack'; doubtful; Budge: àt-s, 'its failing')",
 'bgꜣ': "also, as a verb, to be weary, inert (bꜣgꜣy·sn 'they being weary'; Budge: baḳai-sen, 'who had sunk down')",
 'ꜥšm': "also ꜥšmyw, written with the crocodile as classifier: beings in crocodile form (?) (plural noun; Budge: āśemi, 'the destroyers')",
 'swt': "also swt, the old independent pronoun 'he, it' (?) (swt ḥḏ 'it is bright'; doubtful)",
 'iꜣkb': "also iꜣkbyw, mourners (masculine plural noun; Budge: àakebi, 'those who weep')",
}

UNITS = [
# ---------------- Spell 81A ----------------
# 0  w239-w242  title
{'p': True,
 'l': "making · transformations · into · a-lotus",
 'i': "Taking the form of a lotus.",
 'n': "The papyrus writes the whole title in red, and the ḏd in after it (Budge's overline); no rꜣ n 'spell for' is written, and Budge's '[Chapter of]' stands in his English only. This is Budge's Chapter LXXXI A, and his line numerals start again at 1 here. irt ḫprw m 'making transformations into' as in the title of Spell 84 before it: irt is the eye ir with t, the infinitive of iri 'make'; ḫprw is the scarab ḫpr (L1) with r and the chick w, then a small standing mummy (A53, approximate) and a stroke as classifiers. sšn 'lotus' is the bolt (written z, said s), the pool š (N37), water n and two oblique strokes, with the lotus flower (M9, approximate) as classifier; Budge reads the strokes as a final i (seśeni), but they are not read here. The lotus, the water lily, closes at night and opens at sunrise, and the young sun was said to have come up out of a lotus on the first waters.",
 'words': [
  (239,) + IRT,
  (240, 'ḫprw', 'kheperu', 'p:ḫpr c:r p:w d d', 'ḫprw:0-4'),
  (241,) + M,
  (242,) + SSN,
 ]},
# 1  w243-w246  said by
{'p': True,
 'l': "said · by · the-Osiris · Ani",
 'i': "Said by the Osiris Ani:",
 'n': "The papyrus writes ḏd in in red and the name in black. ḏd is the cobra ḏ (I10) over the hand d (D46, approximate: Budge's type shows a thin plain rod), the infinitive 'said'; in 'by' is the reed over water n, naming the speaker; Budge gives it no English of its own. Wsir 'the Osiris' is the eye ir, the throne ws and the seated god; ꜣny 'Ani' is the vulture ꜣ, water n over plural strokes (not read), two reeds y and the seated man. Here the scribe writes neither Ani's title sš 'scribe' nor mꜣꜥ-ḫrw 'true of voice'.",
 'words': [
  (243,) + DD,
  (244,) + IN,
  (245,) + WSIR,
  (246,) + ANY,
 ]},
# 2  w247-w259  I am the pure lotus ... keeper of the nose of Hathor
{'l': "I · the-lotus · pure · that-came-forth · from · the-Radiant-One · keeper · of-the-nostril · of-Ra · keeper · of-the-nose · of · Hathor",
 'i': "I am the pure lotus that came forth from the Radiant One (?), keeper of the nostril of Ra, keeper of the nose of Hathor.",
 'n': "ink 'I am' is the pot (W24) read in, the basket k and the seated man: the independent pronoun, ink N 'I am N', a sentence with no verb. sšn 'the lotus' is written as in the title; Budge's numeral 2 stands before it, and line 2 begins there. wꜥb 'pure' is water pouring from a vessel onto a foot (D60, approximate), which writes wꜥb by itself: the adjective, after its noun. pr is the house pr with r and the walking legs: the participle of pri 'come forth', 'which came forth'. m 'from'. ꜣḫw is the sun with rays hanging from it (N8, approximate), the chick w and the seated god: taken as ꜣḫw 'radiance, sunlight', here with the god's classifier, 'the Radiant One' (Budge: χu, 'the god of light'). N8 writes other words for sunlight too, and the reading is not sure. iry 'keeper' is the reed i, the mouth r and two strokes y, the nisba of r 'to', 'the one who belongs to', with the herdsman (A47, approximate) and the roll Y1a as classifiers, as elsewhere in the papyrus. šrt 'nostril' is the pool š, r and a reed, with the nose (D19, approximate) and a piece of flesh (F51, approximate) as classifiers: the word for nose or nostril, its feminine t not written (Budge: śerà). rꜥ 'Ra' is the sun with a stroke and the seated god, in a direct genitive. Budge's numeral 3 stands before fnḏ, and line 3 begins there. fnḏ 'nose' is the nose sign (D19), which writes fnḏ by itself, with a stroke and the flesh sign. n ḥwt-ḥr 'of Hathor' is the genitive n, then the enclosure ḥwt (O6) with t and the house (O1, approximate), and the face ḥr (D2) with r, a second t and the cobra (I12), the classifier of goddesses: 'House of Horus', the name of Hathor. The second t (Budge: Ḥet-ḥert) repeats the t of ḥwt and is not read again. A lotus was held to the nose for its scent, so the flower stands at the noses of Ra and of Hathor.",
 'words': [
  (247,) + INK,
  (248,) + SSN,
  (249, 'wꜥb', 'wab', 'l:wꜥb', 'wꜥb:0'),
  (250,) + PR,
  (251,) + M,
  (252, 'ꜣḫw', 'akhu', 'l:ꜣḫ p:w d', 'ꜣḫw:0-2'),
  (253,) + IRY,
  (254, 'šrt', 'sheret', 'p:š p:r p:i d d', 'šrt:0-4'),
  (255, 'rꜥ', 'Ra', 'l:rꜥ d d', 'rꜥ:0-2'),
  (256,) + IRY,
  (257, 'fnḏ', 'fenedj', 'l:fnḏ d d', 'fnḏ:0-2'),
  (258,) + N,
  (259, 'ḥwt-ḥr', 'Hathor', 'l:ḥwt c:t d p:ḥr c:r c:t d', 'ḥwt-ḥr:0-6'),
 ]},
# 3  w260-w265  I make my descent, I seek him for Horus
{'l': "make-I · my-going-down · seek(?)-I · him · for · Horus",
 'i': "I make my descent; I seek (?) him for Horus.",
 'n': "iry·i is the eye ir with two reeds y and the seated man ·i: the sḏm·f of iri 'do, make', 'I make' (Budge: àri-à); the two reeds may write the y of the prospective, 'I shall make', but the present suits the run of the speech. hꜣy·i is the courtyard h (O4), the vulture ꜣ, two reeds y and ·i: taken as a noun from hꜣi 'go down, descend', the object of iry·i, 'my descent'; the infinitive of hꜣi ends in t (hꜣyt, as in Spells 1 and 17), and hꜣy·i may instead be a second sḏm·f, 'I go down'. No walking legs are written (Budge: 'my journey'). wḫꜣ·i is the chick w and the lotus-leaf sign ḫꜣ (M12, approximate), with the vulture ꜣ and the placenta ḫ as its complements, the walking legs as classifier and ·i: taken as wḫꜣ 'seek, search for', 'I seek'. Budge reads uχᵃχ, with ḫ twice, and translates 'I run after', as if from ḫꜣḫ 'be swift'; here the second ḫ is taken as a complement of ḫꜣ, and the reading is doubtful. Budge's numeral 4 stands inside the word after the vulture; the word keeps line 3. sw 'him' is the plant sw with w as complement, the dependent pronoun, the object. n ḥr is the preposition n 'for' and the falcon ḥr (G5) with the seated god: 'for Horus'. Budge reads 'him who is Horus'; n is taken as the dative, and who 'he' is is not said. The flower goes down and searches on behalf of Horus, the son and heir of Osiris.",
 'words': [
  (260, 'iry·i', 'iryi', 'p:ir p:i p:i s:·i', 'ir:0-2 ·i:3'),
  (261, 'hꜣy·i', 'hayi', 'p:h p:ꜣ p:i p:i s:·i', 'hꜣi:0-3 ·i:4'),
  (262, 'wḫꜣ·i', 'wekhai', 'p:w p:ḫꜣ c:ꜣ c:ḫ d s:·i', 'wḫꜣ:0-4 ·i:5'),
  (263,) + SW,
  (264, 'n', 'en', 'p:n', 'n:0'),
  (265, 'ḥr', 'Horus', 'l:ḥr d', 'ḥr:0-1'),
 ]},
# 4  w266-w270  I am the pure one who came forth from the field
{'l': "I · the-pure-one · who-came-forth · from · the-field",
 'i': "I am the pure one who came forth from the field.",
 'n': "ink 'I am', as before. wꜥb is the same sign D60, here with three lines of water (N35A) as classifier: the adjective used as a noun, 'the pure one'. pr 'who came forth' and m 'from' as in line 2. sḫt 'the field' is the field sign sḫt (M20), a clump of reeds on a strip of ground, with t as complement, a strip of land (N21, approximate) and a stroke: the marshland where the lotus grows. Ani's scribe ends Spell 81A here, with the speaker as the pure flower again.",
 'words': [
  (266,) + INK,
  (267, 'wꜥb', 'wab', 'l:wꜥb d', 'wꜥb:0-1'),
  (268,) + PR,
  (269,) + M,
  (270, 'sḫt', 'sekhet', 'p:sḫt c:t d d', 'sḫt:0-3'),
 ]},
# ---------------- Spell 80 ----------------
# 5  w271-w277  title
{'p': True,
 'l': "making · transformations · into · the-god · who-gives · light · (in)-the-darkness",
 'i': "Taking the form of the god who gives light in the darkness.",
 'n': "The papyrus writes the whole title in red, and the ḏd in after it. This is Budge's Chapter LXXX, and his line numerals start again at 1 here. irt ḫprw m as in Spell 81A, ḫprw here with Y1a and a stroke after the mummy. nṯr 'the god' is the flag with the seated god. rdit is the mouth r, then a low flat sign with a squared tab at its right (U15), which Budge's type prints where the arm di (D36) is expected, and t: taken as the participle of rdi 'give', 'who gives'. With its t the form is that of the infinitive, 'giving', or of a feminine participle, which does not agree with the masculine nṯr (it may be the feminine the speaker uses below); the sense 'who gives' is not in doubt, the form is. sšp 'light' is the sign šsp (O42, approximate), a fenced enclosure, with p and the sun as classifier: šsp written for sšp, as in Spell 85. kkw 'darkness' is the basket k twice, two strokes, the chick w and the sky with a hanging sceptre, the sign of night (N2, approximate). No m 'in' is written before kkw: it is supplied in the translation, as Budge supplies '[in]'; kkw could also be the object, 'who gives light to the darkness'. The god is a bringer of light at night, like the moon.",
 'words': [
  (271,) + IRT,
  (272, 'ḫprw', 'kheperu', 'p:ḫpr c:r p:w d d d', 'ḫprw:0-5'),
  (273,) + M,
  (274, 'nṯr', 'netjer', 'l:nṯr d', 'nṯr:0-1'),
  (275, 'rdit', 'redit', 'p:r p:di p:t', 'rdi:0-2'),
  (276,) + SSP,
  (277,) + KKW_A,
 ]},
# 6  w278-w283  said by
{'p': True,
 'l': "said · by · the-Osiris · the-scribe · Ani · true-of-voice",
 'i': "Said by the Osiris, the scribe Ani, true of voice:",
 'n': "The papyrus writes ḏd in in red and the rest in black. ḏd in Wsir sš ꜣny mꜣꜥ-ḫrw as in Spell 85: sš 'the scribe' is the scribe's outfit (Y3), palette, water-pot and pen, which writes the word by itself; mꜣꜥ-ḫrw 'true of voice' is the plinth mꜣꜥ (Aa11) and the oar ḫrw (P8), with no sickle printed, said of the dead whose words were found true at the judgement.",
 'words': [
  (278,) + DD,
  (279,) + IN,
  (280,) + WSIR,
  (281,) + SS,
  (282,) + ANY,
  (283,) + MAAKHRW,
 ]},
# 7  w284-w292  I am the girdle of the garment of Nu
{'l': "I · the-girdle(?) · of-the-garment(?) · of · Nu · bright · of-light · keeper · of-his-front",
 'i': "I am the girdle (?) of the garment (?) of Nu, bright with light, keeper of his front,",
 'n': "ink 'I am'. Budge's numeral 2 stands before the next word, and line 2 begins there. ꜥrq is the low flat sign U15 for ꜥ, r, the hill-slope q (N29), a looped cord (V12, approximate) and the roll (Y1) as classifiers: from ꜥrq 'bind, tie on', here taken as a noun, 'band, girdle' (Budge: 'the girdle'); it could also be the participle, 'who ties on'. sꜣt is the sign sꜣ (Aa18, approximate), the vulture ꜣ, t and a fringed cloth (S28, approximate), the classifier of cloth: a garment, a word not otherwise known in the published parts (Budge: 'garment'). Reading and sense of both words are doubtful. n nw 'of Nu' is the genitive n and the primeval water, written as in Spell 85 with the pot nw three times (two not read), the sky, three lines of water and the seated god. ḥḏt is the mace ḥḏ (T3) with t and the sun: ḥḏ 'be bright' with a feminine ending, 'bright', and sšp 'light', written as in the title, after it, as in 'fair of face': 'bright of light'. The feminine forms here and below (ḥḏt, sšpt, smꜣt) fit a speaker who says at the end 'I am a woman'. iry 'keeper' as in Spell 81A. ḥꜣt·f is the forepart of a lion (F4), which writes ḥꜣt, with t, a stroke and ·f: 'his front, his forepart'; 'his' is probably Nu. The speaker is a band of light on the first waters.",
 'words': [
  (284,) + INK,
  (285, 'ꜥrq', 'areq', 'p:ꜥ p:r p:q d d', 'ꜥrq:0-4'),
  (286, 'sꜣt', 'sat', 'p:sꜣ c:ꜣ p:t d', 'sꜣt:0-3'),
  (287,) + N,
  (288, 'nw', 'Nu', 'p:nw d d d d d', 'nw:0-5'),
  (289, 'ḥḏt', 'hedjet', 'p:ḥḏ p:t d', 'ḥḏ:0-2'),
  (290,) + SSP,
  (291,) + IRY,
  (292, 'ḥꜣt·f', 'hatef', 'l:ḥꜣt c:t d s:·f', 'ḥꜣt:0-2 ·f:3'),
 ]},
# 8  w293-w302  who lights the darkness, who unites the Two Companions
{'l': "who-lights · in · the-darkness · who-unites · the-Two-Companions · who-are-in · my-body · with · magic · great · of-my-utterance",
 'i': "who gives light in the darkness, who unites the Two Companions (?) who are in my body, with the great magic of my utterance,",
 'n': "sšpt is the folded cloth s (S29), the sign šsp (O42, approximate) with p, then t and the sun: sšp used as a verb, 'give light, illuminate', in the feminine participle, 'she who lights'; the s written in front gives the s of sšp. m kkw 'in the darkness', kkw here with a second sun as classifier. smꜣt is the lungs and windpipe smꜣ (F36) with ꜣ, t and the roll (Y1): the feminine participle of smꜣ 'unite, join'. rḥty is r, the wick ḥ, t, two strokes y and two rearing cobras (I12, approximate): a feminine dual, 'the two (female) companions', with the cobra, the classifier of goddesses. Budge reads 'the two fighters', as if it were rḥwy, the Two Companions Horus and Seth of Spell 17; the t and the cobras point to two goddesses, perhaps the sisters Isis and Nephthys, who mourned and raised Osiris, but the text does not name them. The reading is doubtful. Budge's numeral 3 stands before imy, and line 3 begins there. imy 'who are in' is the reed and the im sign (Z11) with m and two strokes, the nisba of m 'in'. ẖt·i 'my body' is an animal's belly with teats (F32, approximate), t, a stroke and ·i. Budge's one group ḥeka-ur is split in two: ḥkꜣ 'magic' is the wick ḥ and the raised arms kꜣ (D28) with plural strokes, and wr 'great' is the swallow wr (G36) with r, the adjective after it. tp-rꜣ·i 'my utterance' is the head tp (D1) with p and a stroke, the mouth rꜣ with a stroke, and ·i: 'the tip of my mouth', what I say. It is taken as a genitive after ḥkꜣ wr, 'the great magic of my utterance', though with an adjective between the two nouns an n would be expected; it may instead stand in apposition, 'great magic, my utterance'. Magic was spoken: the speaker joins the two by the power of her word.",
 'words': [
  (293, 'sšpt', 'seshepet', 'p:s p:šsp c:p p:t d', 'sšp:0-4'),
  (294,) + M,
  (295,) + KKW_C,
  (296, 'smꜣt', 'semat', 'p:smꜣ c:ꜣ p:t d', 'smꜣ:0-3'),
  (297, 'rḥty', 'Rehty', 'p:r p:ḥ p:t p:y d d', 'rḥwy:0-5'),
  (298, 'imy', 'imy', 'c:i p:im c:m p:y', 'imy:0-3'),
  (299,) + HT_I,
  (300,) + M,
  ((301, 0, 3), 'ḥkꜣ', 'heka', 'p:ḥ p:kꜣ d', 'ḥkꜣw:0-2'),
  ((301, 3, 5), 'wr', 'wer', 'p:wr c:r', 'wr:0-1'),
  (302, 'tp-rꜣ·i', 'tep-rai', 'l:tp c:p d l:rꜣ d s:·i', 'tp-rꜣ:0-4 ·i:5'),
 ]},
# 9  w303-w311  for raising the fallen one ... in the valley of Abydos
{'l': "for · raising · the-fallen-one · the-father(?) · who-fell · who-was · with-him · in · the-valley · of-Abydos",
 'i': "for raising the fallen one, the father (?), who fell, who was with him in the valley of Abydos.",
 'n': "n is the sign of the two arms (D35, approximate), which the papyrus uses for n; Budge prints dots for its English. It is taken as the preposition n 'for' before an infinitive; read as the negative it gives no clear sense. ṯs 'raising' is the tethering rope ṯ (V13, approximate), the bolt (written z, said s), a forked post (U39, approximate) as the classifier of lifting, and U15: the infinitive of ṯs 'tie, raise up'. Budge's one group χer-tef is split in two: ḫr is the placenta ḫ, r and a falling man (A15, approximate), the participle of ḫr 'fall', 'the fallen one'; then t, the horned viper f and the seated man are taken as itf 'father', with its reed i not written and the man as classifier (or it·i 'my father', reading the man as ·i). Budge takes the whole as one word, 'him that hath fallen'; neither reading is sure. Budge's numeral 4 stands before the next word, and line 4 begins there. ḫr is the same group again, taken as the participle, 'who fell'. nty is water n, t and two strokes: the relative 'who', with the phrase ḥnꜥ·f 'with him' (the wick ḥ, water n, U15 for ꜥ and the viper ·f) as its predicate, 'who was with him'. m int ꜣbḏw 'in the valley of Abydos': int is the reed, the fish in (K1, approximate) with n, t and a hill-country sign (N25, approximate), 'valley, wadi'; ꜣbḏw is the sign S34 (approximate) read ꜣb, as in Spell 17, the foot b, the mountain ḏw (N26) with w, and the town sign (O49, approximate). How these words hang together is doubtful. The fallen one is probably Osiris, whose tomb was at Abydos, raised by a woman's magic.",
 'words': [
  (303,) + NEG,
  (304, 'ṯs', 'tjes', 'p:ṯ p:z d d', 'ṯs:0-3'),
  ((305, 0, 3), 'ḫr', 'kher', 'p:ḫ p:r d', 'ḫr:0-2'),
  ((305, 3, 6), 'itf', 'itef', 'p:t p:f d', 'itf:0-2'),
  (306, 'ḫr', 'kher', 'p:ḫ p:r d', 'ḫr:0-2'),
  (307, 'nty', 'nety', 'p:n p:t p:y', 'nty:0-2'),
  (308,) + HNAF,
  (309,) + M,
  (310, 'int', 'inet', 'c:i p:in c:n p:t d', 'int:0-4'),
  (311, 'ꜣbḏw', 'Abedju', 'p:ꜣb c:b p:ḏw c:w d', 'ꜣbḏw:0-4'),
 ]},
# 10  w312-w314  I am at rest; I am one whom he remembers
{'l': "have-rested-I · I · one-whom-remembers-he",
 'i': "I am at rest; I am one whom he remembers.",
 'n': "ḥtp·n·i is the loaf on a reed mat ḥtp (R4) with t and p as complements, then water n and ·i: the sḏm·n·f of ḥtp 'be at rest, content', 'I have come to rest'. ink 'I am'. sḫꜣy·f is the folded cloth s, the lotus-leaf sign ḫꜣ (M12, approximate) with ꜣ, two reeds y, the man with hand to mouth (A2), the classifier of speaking and thinking, and ·f; Budge's numeral 5 stands inside the word after the vulture, and the word keeps line 4. sḫꜣ is 'remember'. After ink it is taken as the passive participle, with its ending y and the doer as a suffix, 'one whom he remembers', the pattern of 'one whom he loves'. Budge reads 'I have remembered him'; the ink before the verb and the suffix after it do not suit that. 'He' is probably the fallen one.",
 'words': [
  (312, 'ḥtp·n·i', 'hetepeni', 'l:ḥtp c:t c:p p:n s:·i', 'ḥtp:0-2 sḏm·n·f:3 ·i:4'),
  (313,) + INK,
  (314, 'sḫꜣy·f', 'sekhayef', 'p:s p:ḫꜣ c:ꜣ p:y p:y d s:·f', 'sḫꜣ:0-5 ·f:6'),
 ]},
# 11  w315-w322  I have taken Hu from my town
{'l': "(iw) · have-taken-I · Hu · from · my-town · found-I · him · in-it",
 'i': "I have taken Hu from my town; I found him in it.",
 'n': "iw, the reed and the chick w, opens the statement and is not translated. iṯ·n·i is the tethering rope on walking legs (V15), which writes iṯ, with t as complement, U15 as a classifier (Budge does not read it), water n and ·i: the sḏm·n·f of iṯi 'take, seize', 'I have taken' (Budge: 'carried away'). ḥw 'Hu' as in Spell 85: the wick ḥ and the chick w, with a bar with a hooked end (Aa13, approximate), the roll (Y1) and the seated god as classifiers. m 'from'. niwt·i 'my town' is the crossroads in a circle (O49), which writes niwt, with t, a stroke and ·i. Budge's numeral 6 stands before sw, and line 6 begins there. gm·n·i is the ibis gm (G28) with m and Y1a, n and ·i: 'I found'. sw 'him'. im·s is the reed and the owl, m written im before a suffix, with the bolt ·s 'it': 'in it', the town, a feminine noun. Hu is the god of the creator's commanding word: to take him is to take command of speech.",
 'words': [
  (315,) + IW,
  (316,) + ITNI,
  (317, 'ḥw', 'Hu', 'p:ḥ p:w d d d', 'ḥw:0-4'),
  (318,) + M,
  (319, 'niwt·i', 'niuti', 'l:niwt c:t d s:·i', 'niwt:0-2 ·i:3'),
  (320, 'gm·n·i', 'gemeni', 'p:gm c:m d p:n s:·i', 'gmi:0-2 sḏm·n·f:3 ·i:4'),
  (321,) + SW,
  (322, 'im·s', 'imes', 'p:i p:m s:·z', 'm:0-1 ·s:2'),
 ]},
# 12  w323-w327  I have brought the darkness by my strength
{'l': "(iw) · have-brought-I · the-darkness · by · my-strength",
 'i': "I have brought the darkness by my strength.",
 'n': "iw again. in·n·i is the pot in (W25, approximate), with n as complement, then the n of the sḏm·n·f and ·i: 'I have brought'. kkw 'the darkness' as in the title. m 'by', of the means. wsrw·i is the jackal's head on a staff wsr (F12, approximate) with s and r, the chick w, U15 and plural strokes as classifiers, and ·i: wsrw 'strength, might', 'my strength'. ini can mean bringing something here or carrying it off; Budge reads 'led away the darkness'.",
 'words': [
  (323,) + IW,
  (324, 'in·n·i', 'ineni', 'p:in c:n p:n s:·i', 'ini:0-1 sḏm·n·f:2 ·i:3'),
  (325,) + KKW_A,
  (326,) + M,
  (327, 'wsrw·i', 'weserui', 'p:wsr c:s c:r p:w d d s:·i', 'wsr:0-5 ·i:6'),
 ]},
# 13  w328-w337  I have bound up the Eye before the fifteenth-day festival
{'l': "(iw) · have-bound-up(?)-I · the-Eye · in · its-lack(?) · not · came · the-fifteenth-day · of · festival",
 'i': "I have bound up (?) the Eye in its lack (?), before the festival of the fifteenth day had come.",
 'n': "iw again. sšd·n·i is the cord sš (V6, approximate) with d (the hand, D46, approximate), the coil w, which is not read (Budge: seśeṭu), and U15 as classifier, then n and ·i, spelled as in Spells 78 and 89: sšd 'bind up (?)', 'I have bound up' (Budge: 'bound up'); the sense is a guess from the cord. irt 'the Eye' is the eye ir with t and a stroke. iwty·s is the sign of the two arms (D35, approximate) here writing iwt, with t, two strokes y and a small bird (G37, approximate), the classifier of bad and lacking things, and the bolt ·s 'its': iwty 'who has not, without', taken here as a noun, 'its lack', the state of the Eye when it is not whole (Budge: àt-s, 'its failing'). The reading is doubtful. Budge's numeral 7 stands before n, and line 7 begins there. n ii smdt is a sḏm·f negated by n, with a noun subject, 'the fifteenth day had not come', taken as a clause of time, 'before it came'; it may also be the form n sḏmt·f, 'before … had come', with the t of iit not written, which gives the same sense. n is the arms sign alone; ii is the reed with walking legs (M18), with the reed and two strokes as complements and the legs as classifier. smdt 'the fifteenth day' is the numeral 15, ten (V20) and five strokes (Z15d), after a short bar with a hooked end (Aa13, approximate; Aa16 possible), taken as a classifier; it may be a crescent moon (Budge: smat XV). nt 'of' is the genitive n with t, its feminine form, agreeing with smdt; ḥb 'festival' is the festival sign (W3) with the sun. The fifteenth day of the lunar month is full moon, when the Eye, the moon, is whole again.",
 'words': [
  (328,) + IW,
  (329, 'sšd·n·i', 'seshedeni', 'p:sš p:d d d p:n s:·i', 'sšd:0-3 sḏm·n·f:4 ·i:5'),
  (330, 'irt', 'iret', 'p:ir p:t d', 'irt:0-2'),
  (331,) + M,
  (332, 'iwty·s', 'iutyes', 'p:iwt c:t p:y d s:·z', 'iwty:0-3 ·s:4'),
  (333,) + NEG,
  (334,) + II,
  (335,) + SMDT,
  (336,) + NT,
  (337,) + HB,
 ]},
# 14  w338-w346  I have judged Seth in the upper houses
{'l': "(iw) · have-judged-I · Seth · in · the-houses · upper · because-of · the-Old-One · with-him",
 'i': "I have judged Seth in the upper houses, because of the Old One who is with him (?).",
 'n': "iw again. wḏꜥ·n·i is the chick w and the cobra ḏ with the arm ꜥ (D36, approximate) as complements, the sign wḏꜥ (Aa21), Y1a, n and ·i: 'I have judged', from wḏꜥ 'judge, separate' (Budge: 'weighed'). stẖ 'Seth' is the bolt (written z, said s), a plain rectangle (O39, approximate) read ẖ, as in Spell 83, t and the seated god (Budge: Sut). m prw ḥryw 'in the upper houses': prw is the house pr with two strokes, the plural 'houses'; ḥryw is the face ḥr with a stroke, w, the sky (N1) as classifier and plural strokes, the nisba ḥry 'upper, who is above' in the plural, after its noun. It could also be the noun 'those above', 'the houses of those above'. ḥr is the face with a stroke, the preposition, taken as 'because of'; Budge has 'by'. iꜣw 'the Old One' is the reed and a bent man leaning on a stick (A19), which writes iꜣw 'old man, the aged one'. ḥnꜥ·f 'with him': 'him' may be Seth. Who the Old One is, and how ḥr iꜣw ḥnꜥ·f joins the sentence, is not clear; the reading is doubtful. Seth, the murderer of Osiris, was judged before the gods.",
 'words': [
  (338,) + IW,
  (339, 'wḏꜥ·n·i', 'wedjaeni', 'c:w c:ḏ c:ꜥ p:wḏꜥ d p:n s:·i', 'wḏꜥ:0-4 sḏm·n·f:5 ·i:6'),
  (340, 'stẖ', 'Seth', 'p:z p:ẖ p:t d', 'stẖ:0-3'),
  (341,) + M,
  (342, 'prw', 'peru', 'p:pr d d', 'pr:0-2'),
  (343, 'ḥryw', 'heryu', 'p:ḥr d p:w d d', 'ḥry:0-4'),
  (344, 'ḥr', 'her', 'l:ḥr d', 'ḥr:0-1'),
  (345, 'iꜣw', 'iau', 'c:i l:iꜣw', 'iꜣw:0-1'),
  (346,) + HNAF,
 ]},
# 15  w347-w357  I have equipped Thoth in the Mansion of the Moon
{'l': "(iw) · have-equipped-I · Thoth · in · the-mansion · of-the-Moon · not · came · the-fifteenth-day · of · festival",
 'i': "I have equipped Thoth in the Mansion of the Moon, before the festival of the fifteenth day had come.",
 'n': "iw again. ꜥpr·n·i is the sign ꜥpr (Aa20), a bag on a cord, with r, the roll (Y1), n and ·i: 'I have equipped, provided'. Budge's numeral 8 stands inside the word before n; the word keeps line 7. ḏḥwty 'Thoth' is the ibis on its standard (G26), which writes the name, with t and two strokes. m ḥwt iꜥḥ 'in the Mansion of the Moon': ḥwt is the enclosure ḥwt (O6) with t and the house (O1, approximate); iꜥḥ is the reed, U15 for ꜥ, the twisted wick ḥ and a seated god with a crescent and disc on his head (A40, approximate): 'the moon, Iah', in a direct genitive. n ii smdt nt ḥb as in line 7. Thoth, a moon god, reckons the days of the month; he is made ready in the moon's house before full moon.",
 'words': [
  (347,) + IW,
  (348, 'ꜥpr·n·i', 'apereni', 'p:ꜥpr c:r d p:n s:·i', 'ꜥpr:0-2 sḏm·n·f:3 ·i:4'),
  (349, 'ḏḥwty', 'Thoth', 'l:ḏḥwty c:t c:y', 'ḏḥwty:0-2'),
  (350,) + M,
  (351, 'ḥwt', 'hut', 'l:ḥwt c:t d', 'ḥwt:0-2'),
  (352, 'iꜥḥ', 'Iah', 'p:i p:ꜥ p:ḥ d', 'iꜥḥ:0-3'),
  (353,) + NEG,
  (354,) + II,
  (355,) + SMDT,
  (356,) + NT,
  (357,) + HB,
 ]},
# 16  w358-w359  I have taken the Great Crown
{'l': "have-taken-I · the-Great-Crown",
 'i': "I have taken the Great Crown.",
 'n': "iṯ·n·i 'I have taken' as in line 5, here with no iw before it. wrrt 'the Great Crown' is the swallow wr (G36) with r, a second r, t, and as classifiers the red crown (S3, approximate) standing in a basket (V30): 'the great one', the name of a crown. To take the crown is to take royal power.",
 'words': [
  (358,) + ITNI,
  (359, 'wrrt', 'wereret', 'p:wr c:r p:r p:t d d', 'wrrt:0-5'),
 ]},
# 17  w360-w366  Maat is in my body
{'l': "(iw) · truth · (is)-in · my-body · the-turquoise · the-faience · of-her-months",
 'i': "Truth is in my body, and the turquoise and faience of her months.",
 'n': "iw mꜣꜥt m ẖt·i 'truth is in my body': iw with a noun subject and a phrase with m, a sentence with no verb. mꜣꜥt is the sickle mꜣ (U1) over U15 for ꜥ, t, the plinth mꜣꜥ (Aa11), the roll and a stroke: right order, truth. The classifier is the roll of abstract things, not the seated goddess, so the word is taken as 'truth', as in Spell 78; the goddess Maat may be meant all the same. ẖt·i 'my body' as in line 3; Budge's numeral 9 stands inside the word before the seated man, and the word keeps line 8. mfkꜣt 'turquoise' is the owl m, U15 for ꜥ, the viper f, the basket k, t and a small circle with plural strokes (N33), the classifier of stones and minerals, spelled with ꜥ as in Spell 15 (Budge: 'emeralds'). ṯḥnt 'faience' is the rope ṯ (V13), the wick ḥ, n, t and the same classifier (Budge: 'crystals'). ꜣbdw·s is the crescent moon (N11), d, a star and the sun as classifiers of time, plural strokes and the bolt ·s: 'her months'. How these three words join the sentence is not clear: they are taken as more of what is in the speaker's body, with ꜣbdw·s as a direct genitive; 'her' may be the Eye, the moon, or truth (Maat). The reading is doubtful. Turquoise and faience are bright blue-green; the months are the moon's.",
 'words': [
  (360,) + IW,
  (361, 'mꜣꜥt', 'maat', 'c:mꜣ c:ꜥ p:t p:mꜣꜥ d d', 'mꜣꜥt:0-5'),
  (362,) + M,
  (363,) + HT_I,
  (364, 'mfkꜣt', 'mefkat', 'p:m p:ꜥ p:f p:k p:t d d', 'mfkꜣt:0-6'),
  (365, 'ṯḥnt', 'tjehenet', 'p:ṯ p:ḥ p:n p:t d d', 'ṯḥnt:0-5'),
  (366, 'ꜣbdw·s', 'abedues', 'l:ꜣbd c:d d d d s:·z', 'ꜣbd:0-4 ·s:5'),
 ]},
# 18  w367-w373  my field is there in lapis lazuli
{'l': "(iw) · my-field · (is)-there · in · lapis-lazuli · in · its-banks",
 'i': "My field is there, in lapis lazuli, along its banks (?).",
 'n': "iw sḫt·i im 'my field is there': iw with a noun subject and the adverb im 'there', the reed and the owl. sḫt·i is the field sign (M20) with t, a strip of land (N21, approximate), a stroke and ·i. m ḫsbḏ 'in lapis lazuli' is the placenta ḫ, the bolt (written z, said s), the foot b and the hand d for ḏ, with the mineral classifier and plural strokes: the blue stone. m wḏbw·f: wḏbw is a stick with a knotted cord (V25, approximate) for wḏ, the foot b, the chick w, and as classifiers a sandbank (N20, approximate) and the mineral sign with plural strokes, then ·f: 'its banks, its shores' (Budge: 'its furrows'). The masculine ·f does not fit sḫt, a feminine noun; it may refer to ḫsbḏ, the masculine noun just before it, or to the place 'there', or the scribe may have written ·f loosely for the field; the sense is doubtful. The speaker's field shines blue like the sky.",
 'words': [
  (367,) + IW,
  (368, 'sḫt·i', 'sekheti', 'p:sḫt c:t d d s:·i', 'sḫt:0-3 ·i:4'),
  (369, 'im', 'im', 'p:i p:m', 'im:0-1'),
  (370,) + M,
  (371, 'ḫsbḏ', 'khesbedj', 'p:ḫ p:z p:b p:d d d', 'ḫsbḏ:0-5'),
  (372,) + M,
  (373, 'wḏbw·f', 'wedjebuef', 'p:wḏ p:b p:w d d d s:·f', 'wḏb:0-5 ·f:6'),
 ]},
# 19  w374-w377  I am the woman who lights the darkness
{'l': "I · the-woman · who-lights · the-darkness",
 'i': "I am the woman who lights up the darkness.",
 'n': "ink 'I am'; Budge's numeral 10 stands inside the word before the seated man, and the word keeps line 9. ḥmt 'woman' is the bowl with three points on its rim (N41, approximate), which writes ḥm, then two small round signs, printed as the pot W24, where other spellings have the loaf t, and the seated woman (B1), the classifier of women; the two round signs are not read. sšp is s, the sign šsp with p and the sun: the participle of sšp 'illuminate', 'who lights', here without the t of sšpt in line 2. kkw 'the darkness' as before. The speaker of the spell is a woman: the dead man Ani speaks as a female being of light.",
 'words': [
  (374,) + INK,
  (375,) + HMT,
  (376,) + SSP_S,
  (377,) + KKW_B,
 ]},
# 20  w378-w381  I have come to light the darkness
{'l': "have-come-I · to · light · the-darkness",
 'i': "I have come to light up the darkness.",
 'n': "ii·n·i 'I have come' is the reed with walking legs ii (M18), the reed and two strokes as complements, the walking legs, n and ·i: the sḏm·n·f of ii 'come'. r 'to' is the mouth, with an infinitive, 'in order to'. sšp kkw 'to light the darkness' is the infinitive of sšp with kkw as its object.",
 'words': [
  (378, 'ii·n·i', 'iieni', 'p:ii c:i c:i d p:n s:·i', 'ii:0-3 sḏm·n·f:4 ·i:5'),
  (379,) + R,
  (380,) + SSP_S,
  (381,) + KKW_B,
 ]},
# 21  w382-w384  it is bright (twice)
{'l': "it · (is)-bright · (twice)",
 'i': "It is bright. (Twice.)",
 'n': "swt is the plant sw with w and t: taken as a pronoun 'it', the subject before ḥḏ, 'it is bright'; 'it' is the darkness, now lit. It may be swt, the old independent pronoun, though that is normally followed by a participle ('it is it that is bright'), or sw, the dependent pronoun, standing as subject before the stative ḥḏ as in the later language, with a t added (or the t of a stative ending, written before ḥḏ). The same letters write the particle swt 'but', which does not suit the head of a sentence. The reading is doubtful (Budge: sut, 'it is'). ḥḏ 'bright' is the mace ḥḏ (T3) with the cobra ḏ and the sun. sp sn is the threshing floor sp (O50) with two strokes: 'twice', the words are to be said again; Budge spaces it as two words under one sign group.",
 'words': [
  (382, 'swt', 'sut', 'p:sw c:w p:t', 'swt:0-2'),
  (383, 'ḥḏ', 'hedj', 'p:ḥḏ c:ḏ d', 'ḥḏ:0-2'),
  (384, 'sp sn', 'sep sen', 'l:sp n:sn', 'sp:0 sn:1'),
 ]},
# 22  w385-w388  I have lit the darkness, I have felled the Ashemu
{'l': "have-lit-I · the-darkness · have-felled-I · the-crocodile-forms(?)",
 'i': "I have lit up the darkness; I have felled the crocodile-forms (?).",
 'n': "sšp·n·i is s, the sign šsp with p and the sun, n and ·i: the sḏm·n·f of sšp, 'I have lit up'. Budge's numeral 11 stands before sḫr·n·i, and line 11 begins there. sḫr·n·i is s, the placenta ḫ, r and a falling man (A15, approximate), n and ·i: the causative of ḫr 'fall', 'I have felled, overthrown'. ꜥšmyw is U15 for ꜥ, the pool š (N37), the owl m, two reeds y, the chick w, a crocodile (I3) and two strokes: taken as a plural of ꜥšm 'image, form of a god', with the crocodile as classifier, beings in crocodile form (Budge: āśemi, 'the destroyers'). The sense is doubtful. Crocodiles stand for the enemies of the light.",
 'words': [
  (385, 'sšp·n·i', 'seshepeni', 'p:s p:šsp c:p d p:n s:·i', 'sšp:0-3 sḏm·n·f:4 ·i:5'),
  (386,) + KKW_A,
  (387, 'sḫr·n·i', 'sekhereni', 'p:s p:ḫ p:r d p:n s:·i', 'sḫr:0-3 sḏm·n·f:4 ·i:5'),
  (388, 'ꜥšmyw', 'ashemyu', 'p:ꜥ p:š p:m p:y p:y p:w d d', 'ꜥšm:0-7'),
 ]},
# 23  w389-w391  I have praised those who are in the darkness
{'l': "have-praised-I · those-who-are-in · the-darkness",
 'i': "I have praised those who are in the darkness.",
 'n': "dwꜣ·n·i is the star dwꜣ (N14) with a man raising both arms (A28, approximate) and Y1a as classifiers, n and ·i: 'I have adored, praised'. imyw 'those who are in' is the reed, the im sign (Z11) with m, the chick w and a stroke: the plural nisba of m, used as a noun. kkw 'the darkness'.",
 'words': [
  (389, 'dwꜣ·n·i', 'duaeni', 'p:dwꜣ d d p:n s:·i', 'dwꜣ:0-2 sḏm·n·f:3 ·i:4'),
  (390, 'imyw', 'imyu', 'c:i p:im c:m p:w d', 'imy:0-4'),
  (391,) + KKW_C,
 ]},
# 24  w392-w396  I have raised up the mourners
{'l': "have-raised-I · the-mourners · who-hid · their-faces · weary-they",
 'i': "I have raised up the mourners who had hidden their faces, they being weary.",
 'n': "sꜥḥꜥ·n·i is s, the column ꜥḥꜥ (P6) with U15 for ꜥ and the walking legs, n and ·i: the causative of ꜥḥꜥ 'stand', 'I have made stand, raised up'. Budge's numeral 12 stands before iꜣkbyw, and line 12 begins there. iꜣkbyw is the reed, the vulture ꜣ, the basket k, the foot b and two reeds y, then an unidentified sign, a standing stooped figure with long hair hanging forward and hands at the face: Budge's type matches no standard sign, and it is coded with a placeholder (Aa2); the reading rests on the other signs and on Budge's transliteration àakebi. Hanging hair (D3, approximate) and plural strokes follow: the loosened hair of mourning. The word is 'mourners', from iꜣkb 'mourn'. imnw is the reed, the gaming board mn (Y5) with n, the pot nw as a second complement n (as in Spell 78), the coil w, the roll (Y1) and plural strokes: the plural participle of imn 'hide', 'who hid'. ḥrw·sn 'their faces' is the face ḥr with plural strokes and ·sn. bꜣgꜣy·sn is the foot b, the jabiru bꜣ (G29), the jar stand g (W11, approximate), ꜣ, two reeds, a seated man with hanging arms (A7, approximate) and a small bird (G37, approximate) as classifiers, and ·sn: bꜣgꜣ 'be weary, inert', spelled as in Spell 78, a sḏm·f in a clause of circumstance, 'they being weary' (Budge: 'who had sunk down'). Mourners hid their faces in grief; the light lifts them up.",
 'words': [
  (392, 'sꜥḥꜥ·n·i', 'seahaeni', 'p:s p:ꜥḥꜥ c:ꜥ d p:n s:·i', 'sꜥḥꜥ:0-3 sḏm·n·f:4 ·i:5'),
  (393, 'iꜣkbyw', 'iakebyu', 'p:i p:ꜣ p:k p:b p:y p:y d d d', 'iꜣkb:0-8'),
  (394, 'imnw', 'imenu', 'p:i p:mn c:n c:n p:w d d', 'imn:0-6'),
  (395, 'ḥrw·sn', 'herusen', 'l:ḥr d s:·z s:n d', 'ḥr:0-1 ·sn:2-4'),
  (396, 'bꜣgꜣy·sn', 'bagaysen', 'c:b p:bꜣ p:g p:ꜣ p:y p:y d d s:·z s:n d', 'bgꜣ:0-7 ·sn:8-10'),
 ]},
# 25  w397-w400  they looked at me
{'l': "saw-they · me · at-you(?)",
 'i': "They looked at me, and at you (?).",
 'n': "mꜣꜣ·sn is the eye (D4) with the sickle mꜣ (U1) written over it, the vulture ꜣ and ·sn (the bolt, water n and plural strokes): 'they saw'. wi 'me' is a stroke and the chick w, the dependent pronoun, the object (Budge: uà). Budge's two groups àr and ten are joined as one word, ir·tn: the reed and the mouth, the preposition r written ir before a suffix, with ·tn 'you' (plural), t, water n and plural strokes, said -ten: 'to you, at you'. Budge renders àr 'then' and prints dots for the English of ten, as if something were missing; the words are translated as they stand, and the sense is doubtful. ir·tn might also go with what follows, 'regarding you'. 'You' are those whom the speaker addresses at the end.",
 'words': [
  (397, 'mꜣꜣ·sn', 'maasen', 'd p:mꜣ c:ꜣ s:·z s:n d', 'mꜣꜣ:0-2 ·sn:3-5'),
  (398, 'wi', 'wi', 'd p:w', 'wi:0-1'),
  ([399, 400], 'ir·tn', 'irten', 'p:i p:r s:·t s:n d', 'r:0-1 ·tn:2-4'),
 ]},
# 26  w401-w407  I am a woman
{'l': "I · a-woman · not · let-I · to · hear-you · about-it",
 'i': "I am a woman. I have not let you hear about it.",
 'n': "ink ḥmt 'I am a woman': ink is the pot, the basket and a stroke for the seated man; ḥmt is written as in line 10, with the same two small round signs after the bowl. n, the arms sign (D35, approximate), negates a sḏm·f: 'I have not let'. rdy·i is r, the low flat sign U15 where the arm di is expected (as in the title), two reeds y and ·i (Budge: erṭāi-à). r 'to' is the mouth: rdi usually takes the next verb directly, and here r is taken with the infinitive, 'to hear'. sḏm·tn is the ear sḏm (F21, approximate) with the bevelled sign m (Aa15) as complement, and ·tn 'you' (plural), t, water n and plural strokes: 'your hearing', 'that you hear'. ḥr·s is the face ḥr with r and the folded cloth ·s: 'about it', or 'about her' (Budge: 'concerning her'). The speaker says plainly that she is a woman and keeps something from 'you'. Ani's scribe ends Spell 80 here, and Plate 28 with it.",
 'words': [
  (401,) + INK,
  (402,) + HMT,
  (403,) + NEG,
  (404, 'rdy·i', 'redyi', 'p:r p:di p:y p:y s:·i', 'rdi:0-3 ·i:4'),
  (405,) + R,
  (406, 'sḏm·tn', 'sedjemten', 'p:sḏm c:m s:·t s:n d', 'sḏm:0-1 ·tn:2-4'),
  (407, 'ḥr·s', 'heres', 'l:ḥr c:r s:·s', 'ḥr:0-1 ·s:2'),
 ]},
]
