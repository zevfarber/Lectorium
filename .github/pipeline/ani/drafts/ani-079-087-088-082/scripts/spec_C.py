# spec_C: Spells 87 and 88 (Budge LXXXVII, LXXXVIII; Plate 27), words w197..w258.

M = ('m', 'em', 'p:m', 'm:0')
WSIR = ('wsir', 'Osiris', 'p:ir p:ws d', 'wsir:0-2')                         # D4 Q1 A40
ANI = ('ꜣny', 'Ani', 'p:ꜣ p:n d p:i p:i d', 'ꜣny:0-5')                      # G1 N35 Z2 M17 M17 A1
MXRW = ('mꜣꜥ-ḫrw', 'maa-kheru', 'p:mꜣꜥ l:ḫrw', 'mꜣꜥ-ḫrw:0-1')                # Aa11 P8
INK = ('ink', 'inek', 'p:in p:k d', 'ink:0-2')                              # W24 V31 A1
DD = ('ḏd', 'djed', 'p:ḏ p:d', 'ḏd:0-1')                                    # I10 D46
IN = ('in', 'in', 'p:i p:n', 'in:0-1')                                      # M17 N35
IRT = ('irt', 'iret', 'p:ir p:t', 'ir:0-1')                                 # D4 X1
XPRW = ('ḫprw', 'kheperu', 'p:ḫpr c:r p:w d d', 'ḫprw:0-4')                 # L1 D21 G43 Y1a Z1
NB = ('nb', 'neb', 'p:nb', 'nb:0')

HINTS = {
 'sꜣ-tꜣ': "Sata, 'Son of the Earth', a serpent whose form the dead take (god's name; written with the pintail duck sꜣ 'son', the land sign tꜣ and a serpent as classifier, once with the genitive n written, sꜣ-n-tꜣ; Budge: Seta, Se-ta, Se-en-ta)",
 'msḥ': "crocodile (noun m.; written with the crocodile sign alone, with the seated god when the crocodile is a god; Budge: emsuḥ, 'the crocodile')",
 'kmwy': "Kemui (?), a town written with the bull and the town sign as classifiers; perhaps the town of the black bull, Kem-wer (Athribis) (?) (place name; reading doubtful; Budge: Qemui)",
}

BROADEN = {
 'ꜥwꜣ': "also ꜥwꜣy, robbery, plunder (?) (noun; the sense is doubtful; written with the lasso wꜣ, the chick w and two reeds y; m ꜥwꜣy 'by robbery'; Budge: āuaui, 'destruction')",
 'ksi': "also ksnw (?), bowing, homage (noun; written with the pot nw and the coil w, with the bowing man as classifier; nb ksnw 'lord of bowing', the one before whom others bow; the pot nw is unexpected; Budge: kesenu, 'homage')",
 'sḫm': "also ḫm, Letopolis (?) (place name; written with the emblem ḫm first and no s: perhaps the short name of the town, or sḫm with its s dropped; Budge reads it Seχem)",
 'ḏr': "plural ḏrw, limits, borders (ḏrw tꜣ 'the limits of the earth', its furthest ends; Budge: t'eru)",
}

UNITS = [
# 0  w197-w200  title of Spell 87
{'p': True,
 'l': "making · transformations · into · Sata",
 'i': "Taking the form of Sata.",
 'n': "The papyrus writes this title in red. No rꜣ n 'spell for' is written; Budge supplies '[Chapter of]'. irt ḫprw m 'making transformations into' is the formula of the transformation spells, as in Spell 78: irt is the eye ir with t, the infinitive of iri 'make'; ḫprw 'forms, transformations' is the scarab ḫpr with r as complement and the chick w, with Y1a and a stroke as classifiers (no mummy figure here). The name is the pintail duck sꜣ (G39, approximate) 'son', the land sign tꜣ (N16, approximate; a flat bar with dots under it) and a long serpent (I14, approximate) that classifies it as a snake: sꜣ-tꜣ 'Son of the Earth', said Sa-ta (Budge: Seta). The snake lives in the ground and comes out of it, and so is the earth's son.",
 'words': [
  (197,) + IRT,
  (198,) + XPRW,
  (199,) + M,
  (200, 'sꜣ-tꜣ', 'Sa-ta', 'p:sꜣ l:tꜣ d', 'sꜣ-tꜣ:0-2'),
 ]},
# 1  w201-w205  said by the Osiris Ani
{'p': True,
 'l': "said · by · the-Osiris · Ani · true-of-voice",
 'i': "Said by the Osiris Ani, true of voice:",
 'n': "The papyrus writes ḏd in in red, the cobra-and-hand ligature ḏd (I10 with the hand D46, approximate) and the reed over water n, and the name in black. ḏd in N 'said by N' brings in the speech: ḏd is the verb 'say', in is the preposition naming the speaker. wsir is the throne ws (Q1) with the eye ir and the seated god: Wsir ꜣny 'the Osiris Ani', the dead man, who is joined to Osiris and bears his name. ꜣny is the vulture ꜣ, water n with plural strokes (not read), two reeds y and the seated man. mꜣꜥ-ḫrw is written short, the plinth mꜣꜥ (Aa11) over the oar ḫrw (P8), with no sickle: 'true of voice, vindicated', said of the dead whose words were found true at the judgement (Budge's 'triumphant').",
 'words': [
  (201,) + DD,
  (202,) + IN,
  (203,) + WSIR,
  (204,) + ANI,
  (205,) + MXRW,
 ]},
# 2  w206-w213  I am Sata, long of years, who lies down and is born every day
{ 'l': "I · Sata · long · of-years · who-lies-down · who-is-born · day · every",
 'i': "I am Sata, long of years, who lies down and is born every day.",
 'n': "Budge's numeral 2 stands before ink. ink 'I' is the pot (W24) and the basket k with the seated man, the independent pronoun as in the published parts (no water n printed; Budge reads the later form nuk): ink N 'I am N', with no verb. sꜣ-tꜣ is written as in the title, with a stroke after the serpent. ꜣw 'long' is the sign ꜣw (F40, approximate; an arch with curled ends) with w as complement and Y1a: the adjective, with rnpwt 'years' after it, the palm-rib rnp (M4) with t and plural strokes: 'long of years', whose life stretches over many years. sḏr is the folded cloth s, a tied bundle ḏr (M36, approximate) with r as complement and a lion-legged bed with a body on it (A55, approximate) as classifier: 'lie down, spend the night'. ms is the three skins ms (F31) with s as complement and a squatting woman giving birth (B3, approximate) as classifier: msi 'give birth', here 'be born'. Neither verb has a subject written; they are taken as participles describing Sata, 'who lies down, who is born'. Budge supplies '[I]' and '[I am]' and reads them as statements; in line 3 the same verbs come with ·i and ·kwi. rꜥ nb 'every day' is the sun disc rꜥ with a stroke ('day') and the basket nb, 'every' after its noun. The snake lies down in the earth at night and comes out new each morning, like the sun.",
 'words': [
  (206,) + INK,
  (207, 'sꜣ-tꜣ', 'Sa-ta', 'p:sꜣ l:tꜣ d d', 'sꜣ-tꜣ:0-3'),
  (208, 'ꜣw', 'au', 'p:ꜣw c:w d', 'ꜣw:0-2'),
  (209, 'rnpwt', 'renput', 'l:rnp p:t d', 'rnpt:0-2'),
  (210, 'sḏr', 'sedjer', 'p:s p:ḏr c:r d', 'sḏr:0-3'),
  (211, 'ms', 'mes', 'p:ms c:s d', 'msi:0-2'),
  (212, 'rꜥ', 'ra', 'l:rꜥ d', 'rꜥ:0-1'),
  (213,) + NB,
 ]},
# 3  w214-w218  I am Sata, who is in the limits of the earth
{'l': "I · Sata · who-is-in · the-limits · of-the-earth",
 'i': "I am Sata, who is in the furthest ends of the earth.",
 'n': "ink as above. The name is written here with water n between the duck and the land sign, sꜣ-n-tꜣ, the genitive n 'of' written out: 'Son of the Earth', the same serpent (Budge: Se-en-ta); Budge's numeral 3 stands between the duck and the n, and the word keeps line 2. imy 'who is in' is the reed, the sign im (Z11) with the owl m as complement and two strokes y: the nisba of m 'in'. ḏrw 'the limits' is the tied bundle ḏr (M36, approximate) with r and w, and as classifier a beam on a support with a pan at each end (coded U38, approximate; the shape is uncertain) over plural strokes: the plural of ḏr 'limit, end'. tꜣ 'the earth' is the land sign (N16, approximate), a direct genitive. The serpent dwells at the edges of the world, under the ground.",
 'words': [
  (214,) + INK,
  (215, 'sꜣ-n-tꜣ', 'Sa-en-ta', 'p:sꜣ p:n l:tꜣ d', 'sꜣ-tꜣ:0-3'),
  (216, 'imy', 'imy', 'c:i p:im c:m p:y', 'imy:0-3'),
  (217, 'ḏrw', 'djeru', 'p:ḏr c:r p:w d d', 'ḏr:0-4'),
  (218, 'tꜣ', 'ta', 'l:tꜣ', 'tꜣ:0'),
 ]},
# 4  w219-w224  I lie down, I am born, I am renewed, I am young every day
{'l': "lie-down I · born-am-I · renewed-am-I · young-am-I · day · every",
 'i': "I lie down, I am born, I am renewed, I am young again every day.",
 'n': "sḏr·i is written as in line 2 with the seated man ·i, the suffix pronoun 'I, me, my' written after its word: a sḏm·f, 'I lie down'. The next three verbs carry the stative ending ·kwi 'I (am)', the basket k, the chick w and the seated man, which states a condition the speaker is in. ms·kwi 'I am born' is ms with s and the woman giving birth (B3, approximate); Budge's numeral 4 stands between the chick and the seated man, and the word keeps line 3. mꜣ·kwi is the vulture ꜣ with the sickle mꜣ printed across its back as one sign (G1 and U1), two oblique strokes and a flat bar with a tuft (Aa13, approximate) as classifiers: mꜣwi 'be new, be renewed', with its w not written (Budge: ma-kuà, 'I renew myself'). Budge's footnote here gives a variant from another papyrus, 'I am equipped'; it is left out. rnp·kwi 'I am young' is r, n and p, then the palm-rib with a stool at its foot (M7) and a seated child with hand to mouth (A17, approximate) as classifiers: rnpi 'be young, become young again'. rꜥ nb 'every day' as in line 2, here written r, the low flat sign U15 for ꜥ, the sun and a stroke. The serpent sheds its skin and comes out young, and the dead man claims that renewal for himself each day.",
 'words': [
  (219, 'sḏr·i', 'sedjeri', 'p:s p:ḏr c:r d s:·i', 'sḏr:0-3 ·i:4'),
  (220, 'ms·kwi', 'meskwi', 'p:ms c:s d s:·k s:w s:i', 'msi:0-2 ·kwi:3-5'),
  (221, 'mꜣ·kwi', 'makwi', 'c:ꜣ p:mꜣ d d s:·k s:w s:i', 'mꜣwi:0-3 ·kwi:4-6'),
  (222, 'rnp·kwi', 'renepkwi', 'p:r p:n p:p d d s:·k s:w s:i', 'rnpi:0-4 ·kwi:5-7'),
  (223, 'rꜥ', 'ra', 'p:r p:ꜥ d d', 'rꜥ:0-3'),
  (224,) + NB,
 ]},
# 5  w225-w228  title of Spell 88
{'p': True,
 'l': "making · transformations · into · Sobek",
 'i': "Taking the form of Sobek.",
 'n': "The papyrus writes this title in red. irt ḫprw m as in the title of Spell 87 (Budge again supplies '[Chapter of]'). sbk is the folded cloth s, the foot b, the reed i and the basket k, with a crocodile lying on a shrine-like base (I4, approximate) as classifier: the name of Sobek, the crocodile god. The reed is not read (Budge: sebàk). Budge renders 'a crocodile'; the classifier on its base marks the sacred animal, the god in crocodile form, and the speech that follows calls him 'the crocodile'. Sobek was the god of the waters and their crocodiles, feared for his strength.",
 'words': [
  (225,) + IRT,
  (226,) + XPRW,
  (227,) + M,
  (228, 'sbk', 'Sobek', 'p:s p:b p:i p:k d', 'sbk:0-4'),
 ]},
# 6  w229-w233  said by the Osiris Ani
{'p': True,
 'l': "said · by · the-Osiris · Ani · true-of-voice",
 'i': "Said by the Osiris Ani, true of voice:",
 'n': "As at the head of Spell 87: the papyrus writes ḏd in in red and the name in black; Wsir ꜣny 'the Osiris Ani' and mꜣꜥ-ḫrw 'true of voice', written short without the sickle.",
 'words': [
  (229,) + DD,
  (230,) + IN,
  (231,) + WSIR,
  (232,) + ANI,
  (233,) + MXRW,
 ]},
# 7  w234-w237  I am the crocodile in the midst of his terror
{ 'l': "I · the-crocodile · in-the-midst-of · terror-his",
 'i': "I am the crocodile who dwells in his terror.",
 'n': "Budge's numeral 2 stands before ink. msḥ 'the crocodile' is the crocodile sign alone, a logogram (Budge: emsuḥ). ḥry-ib is the face ḥr and the heart ib, 'what is upon the heart', the middle: here the epithet 'who is in the midst of'. nrw·f 'his terror' is water n, r and the chick w, a beaked coil (G54, approximate) and the low sign U15 over plural strokes as classifiers, then the horned viper ·f 'his', the suffix of the third person: nrw 'fear, terror'. Whose terror is not said; most simply the terror the crocodile spreads around itself, in which it lives. The crocodile lurking in the water, unseen and feared, is a picture of hidden power.",
 'words': [
  (234,) + INK,
  (235, 'msḥ', 'meseh', 'l:msḥ', 'msḥ:0'),
  (236, 'ḥry-ib', 'hery-ib', 'l:ḥr l:ib', 'ḥry-ib:0-1'),
  (237, 'nrw·f', 'neruef', 'p:n p:r p:w d d d s:·f', 'nrw:0-5 ·f:6'),
 ]},
# 8  w238-w242  I am the crocodile god; I have carried off by robbery
{'l': "I · the-crocodile-god · have-brought I · by · robbery",
 'i': "I am the crocodile god; I have carried off (my prey) by robbery.",
 'n': "msḥ is written again, now with the seated god as classifier: the crocodile as a god. in·n·i is a tall upright with a round top (W25, approximate), the sign in of ini 'bring, fetch', with water n as its complement, a second n and the seated man ·i: the sḏm·n·f, the verb, then n, then the suffix, which tells of a completed action, 'I have brought'. No object is written. m ꜥwꜣy is the owl m and the low flat sign U15 for ꜥ, a hanging cord loop, the lasso wꜣ (V4, approximate), the chick w as complement, two reeds y and U15 again as classifier: taken as ꜥwꜣy 'robbery, plunder', from ꜥwꜣ 'rob', and m 'by' (Budge: em āuaui, 'I bring destruction'). Budge's numeral 3 stands between the chick and the reeds, and the word keeps line 2. The sense is doubtful: 'I have brought (things) by robbery', the crocodile that snatches its prey, is the reading of what stands.",
 'words': [
  (238,) + INK,
  (239, 'msḥ', 'meseh', 'l:msḥ d', 'msḥ:0-1'),
  (240, 'in·n·i', 'ineni', 'p:in c:n p:n s:·i', 'ini:0-1 sḏm·n·f:2 ·i:3'),
  (241,) + M,
  (242, 'ꜥwꜣy', 'away', 'p:ꜥ p:wꜣ c:w p:y p:y d', 'ꜥwꜣ:0-5'),
 ]},
# 9  w243-w247  I am the great fish in Kemui
{'l': "I · the-fish · great · in · Kemui",
 'i': "I am the great fish in Kemui (?).",
 'n': "rmw 'fish' is r, the owl m and the chick w, with the fish (K1, approximate) over plural strokes as classifier (Budge: remu, 'the Fish'). The w and the plural strokes write the plural or collective rmw 'fish'; after ink, and with ꜥꜣ 'great' after it, it is taken as one fish, 'the great fish'. ꜥꜣ 'great' is the column ꜥꜣ (O29, approximate) with ꜥ (U15) as complement and Y1a. The place is a long sign with a spined corner, the crocodile's skin km (I6, approximate), with the owl m as complement, w and two strokes y, the bull and the town sign as classifiers: read kmwy, a town (Budge: Qemui, with his old value q for the first sign). The town sign at the end is in Budge's square brackets: his restoration of damage. The bull classifier may point to Kem-wer (Athribis), the town of the 'great black' bull, but the spelling does not quite give it; the place is uncertain. The crocodile, lord of the river, is here also the great fish of its waters.",
 'words': [
  (243,) + INK,
  (244, 'rmw', 'remu', 'p:r p:m p:w d d', 'rm:0-4'),
  (245, 'ꜥꜣ', 'aa', 'p:ꜥꜣ c:ꜥ d', 'ꜥꜣ:0-2'),
  (246,) + M,
  (247, 'kmwy', 'Kemuy', 'p:km c:m p:w p:y d d', 'kmwy:0-5'),
 ]},
# 10  w248-w252  I am the lord of bowing in Sekhem
{'l': "I · the-lord · of-bowing · in · Sekhem",
 'i': "I am the lord before whom one bows in Sekhem.",
 'n': "nb 'lord' is the basket nb. ksnw is the basket k, the bolt s (z), the pot nw and the coil w, then a bowing man (A16, approximate) and a small sign taken as the walking legs (D54, approximate; the shape is uncertain) over plural strokes as classifiers: ksi 'bow, bow down', here the noun 'bowing', with a direct genitive, nb ksnw 'lord of bowing', the one to whom others bow. The pot nw is not expected in this word; Budge reads kesenu, and it is read as it stands. Budge's numeral 4 stands inside the word after the coil, and the word keeps line 3. sḫm 'Sekhem' is the bolt s over the placenta ḫ (Aa1) and the sign m (Aa15), a low line with a raised loop (coded Aa13, approximate; Spell 1 has the emblem ḫm, R22, at this place), the house and the town sign: Sekhem, Letopolis, a city of Horus north of Memphis (Budge: Seχem). The crocodile is owed the same awe as the god of Sekhem.",
 'words': [
  (248,) + INK,
  (249,) + NB,
  (250, 'ksnw', 'kesenu', 'p:k p:z p:nw c:w d d d', 'ksi:0-6'),
  (251,) + M,
  (252, 'sḫm', 'Sekhem', 'p:z p:ḫ p:m d d d', 'sḫm:0-5'),
 ]},
# 11  w253-w258  the Osiris Ani is the lord of bowing in Sekhem
{'l': "the-Osiris · Ani · the-lord · of-bowing · in · Sekhem",
 'i': "The Osiris Ani is the lord before whom one bows in Sekhem.",
 'n': "Wsir ꜣny 'the Osiris Ani' takes the place of ink: a sentence with a noun and no verb, 'the Osiris Ani (is) lord of bowing'. ksnw as in line 3, with a single stroke in place of the legs and the plural strokes. m 'in' is written with the sign m (Aa15) alone. The town is written here with a double-pointed emblem (coded R22, approximate), the sign ḫm, first, then the placenta ḫ, Aa15 for m, the low sign with a loop (Aa13, approximate) and the town and house signs: no bolt s is written. Read as it stands, ḫm, the short name of Letopolis, as the same writing is read in Spell 77; or the scribe has dropped the s of sḫm; either way it is the town of line 3 (Budge: Seχem). Spell 88 ends here: the dead man, who has said 'I am' of the crocodile, says the same of himself in the third person, under his own name.",
 'words': [
  (253,) + WSIR,
  (254,) + ANI,
  (255,) + NB,
  (256, 'ksnw', 'kesenu', 'p:k p:z p:nw c:w d d', 'ksi:0-5'),
  (257, 'm', 'em', 'p:m', 'm:0'),
  (258, 'ḫm', 'Khem', 'p:ḫm c:ḫ c:m d d d', 'sḫm:0-5'),
 ]},
]
