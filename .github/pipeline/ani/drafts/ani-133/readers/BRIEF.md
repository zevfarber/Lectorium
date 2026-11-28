# Reader brief — ani-133 (Budge 1895, Spell 133 (Chapter CXXXIII) with its rubric, Plates XXI–XXII, pp. 138–142)

You are one of TWO INDEPENDENT readers of your stretch, establishing a hieroglyphic text from page scans of Budge's 1895
interlinear edition of the Papyrus of Ani. Do not look at any other reader's file in drafts/ani-133/readers/
nor at any other part's reader files or established files. Do not consult any translation of the Book of the Dead; work
only from the page.

Source: /home/user/Lectorium/.github/pipeline/ani/source/raw/budge1895.pdf — PDF page = printed page + 164
(p. 138 = PDF 302, p. 139 = 303, p. 140 = 304, p. 141 = 305, p. 142 = 306).
Pages are 1128 × 1543 points. At zoom 1 each printed row (hieroglyphs, transliteration, English) is about
110–120 points tall; the text block starts at roughly y = 200 points.
  python3 /home/user/Lectorium/.github/pipeline/run3/page.py <pdf> <pdfpage> --zoom 1 --out <scratch>/x.png   (whole page)
and zoom into ONE printed row at a time with --zoom 4 --clip x0,y0,x1,y1 (points of the unzoomed page); for a dense row
look at its left and right halves separately. Look at each image with the Read tool. PyMuPDF is installed (python3).
(The PDF's text layer is bad OCR: do not use it.)
Your scratch directory: /tmp/claude-0/-home-user-Lectorium/af48e75b-4101-53a3-a167-144df231c2c1/scratchpad/<your-reader-id>/

## What to read — Ani's text only. Your task names ONE of the four stretches below.
Page running heads ("B.D. Chap. CXXXIII.]", "[Plate XXI.") are not text, nor is the heading "PLATE XXII." on p. 141
(but every word after it has plate "XXII"; words on pp. 138–140 have plate "XXI"). Chapter "CXXXIII" for every word.
There are no Appendix sections and no footnotes expected in these pages; the "T 2" at the foot of p. 139 is a printer's
signature mark: ignore it. If you do find a footnote or an "Appendix." heading, do not read it as text; report it in "notes".
STRETCH 1 (p. 138): all nine rows, from "1. t'eṭet hru ābeṭ …" ("To be said on the day of the month") to the foot
 ("… sesu nāi uāa", "… [who] sail after the divine boat").
STRETCH 2 (p. 139): all nine rows, from "er nemnem uru …" to the foot ("… àp peseḥ - f Àusàr", "… of Osiris").
STRETCH 3 (p. 140 all eight rows, then p. 141 rows 1–4): from "Ani maāχeru ut'a sep …" on p. 140 to the end of p. 141 row 4
 ("… Nu emmā", "of Nu together with").
STRETCH 4 (p. 141 rows 5–9, then p. 142 rows 1–8): from "ḥetep ka en neter …" (p. 141 row 5) to p. 142 row 8, ending at
 "Rā" ("… as a messenger of Rā."). p. 142 row 9 ("1. ṭua Rā hru …", "Adoration of Rā …") begins the NEXT chapter: do not
 read it (say in notes that you stopped there).
LINE NUMBERS: Budge's papyrus-line numerals ("1." … "26."). Stretch 1 starts in line 1 (numeral "1." at the start of
p. 138). Each later stretch begins in the line of the last numeral before it (stretch 2: the last numeral on p. 138;
stretch 3: the last numeral on p. 139; stretch 4: the last numeral before p. 141 row 5) — find it on the page before yours.
A numeral applies from the word right after it; a word whose group is split by a numeral keeps the line in force at
its first sign. Check this on your pages and say in "notes" where each numeral stands.
A small raised numeral set high beside a word (¹, ²) is a FOOTNOTE MARK, not a line numeral.
A word Budge prints with NO transliteration under it: still record it, with "budge": "—" and his English as gloss, and say
so in "unsure". Dots, "(?)" or "(sic)" printed in his transliteration/English or over/under the signs: say so in "unsure"
on that word (p. 139 row 6 has "(sic)" near the signs of hai; p. 139 row 9 has dots "........" in the transliteration
with English "and may be" — say exactly what the sign line shows above them, and record it as a word with "budge": "........";
p. 142 row 2 has "(sic)" under the signs of meḥtet).
Square brackets in the HIEROGLYPH line = Budge's restorations: "restored": true on that word, and say in "unsure"
which signs are inside (p. 139 row 4 has brackets round the sign(s) of "en": look). Brackets only in his
transliteration or English ("[at]", "[these]", "[whom]") are not restorations of signs unless the hieroglyph line also
has brackets: look at the sign line and say what you see.
Overlines (rubric, red ink): mark exactly the words under a ruled line with "rubric": true. The thin rule across the
top of the page under the running head is not an overline; an overline is a line ruled directly over particular groups
(e.g. over the first words of p. 138 row 1; and from the end of p. 141 row 6, "t'eṭ", the rubric of the chapter appears to
run on through p. 141 rows 7–9 and p. 142) — check where each one starts and ends, row by row, and which words it covers;
where a rule runs over a whole row, every word of the row is rubric.
Budge's word groups: one transliteration group = one word, including his hyphenated suffixes ("ḥrà - k", "maa - k",
"t'eṭ - f"). Copy his transliteration exactly as printed, with his dots, accents and spaces around hyphens.
## House rulings (from the established Spell 125 parts — apply them)
- First-person suffix / seated-man determinative of a person: A1 (seated man) — code A1 unless the figure clearly is
  a different A-sign (e.g. A2 hand to mouth for speech/eat verbs, A30 adoring, A40 seated god).
- maā (mꜣꜥ) / maāχeru: U1 sickle + Aa11 plinth (closed). The preposition em written with the bevelled open sign: Aa15
  (em is often also the owl G17 — code what is printed).
- Abstract determinative = papyrus roll: Y1a when standing upright (tall rectangle, tie at side), Y1 when lying flat.
  Never N16 for it.
- Low flat sign (runner with upcurled left end, upright tab at right, no stick): U15.
- ī - nà "I come": M18 (reed with legs) + M17 … ; ṭā "give": D37 (forearm holding conical loaf).
- Four strokes under N35: Z2 + Z1. Sky under ḥeri: N1. ses: O34, N37, Z9, D54.
Common sign codes in this text: N35 water line (n); D21 mouth (r); X1 bread (t); I9 horned viper (f); V31 basket (k);
O34 bolt (s); S29 folded cloth (s); Q3 stool (p); N29 hill-slope (q); G17 owl (m); W24 pot (nw); V30 basket (nb);
R8 axe-flag (nṯr); D4 eye (ir); Q1 seat (st, as in Àusàr: Q1+D4+A40 or similar); D58 foot (b); E34 hare (wn);
G39 pintail (sꜣ); G38 goose; O1 house (pr); O49 town; N25 hills; Z2/Z3 plural strokes.

## Class rulings from the established Spell 125 address (apply only where the type shows the same shape)
The thin dashed vertical line after words is the stroke Z1; flat roll with tie Y1 vs hand D46 are distinct shapes
(t'eṭ = D46); trà M6; χer V12; ḳ = W11, χert = T28; the hatched low rectangle O31 (where that shape is printed); tall loop for θ V13;
the owl-over-arm ligature read mā is G17 + D36.

## Rulings from the established hymn to Ra (Plate I) — apply where the same shape is printed
Q1 for the tall seat in Àusàr, Q2 (approx) for a low couchant-shaped seat; jabiru G29 for ba (no human head); three
vertical strokes side by side = Z2 (as in Ani's name); small wedge N21 (approx) in resi / meḥtet / taiu; C1 for Rā;
A40 for neter and Àusàr; Z4 for two oblique strokes; G27 (approx) for the bird in se-ḥetem; ankh-like sign at the start of
Àbṭu S34 (approx) where U23 is expected — code what is printed and say so.

## Rulings from the established judgment scene (Plates III–IV) — apply where the same shape is printed
D53 for the hooked sign with issue in embaḥ and met; A51 for Ani's seated-on-chair determinative where the chair and flail
are printed, A1 where he kneels or sits plainly; U35 one ligature in χesef; O50 in sep; G26 X1 Z4 for Teḥuti; G41 (bird
alighting) in pa; Aa21 alone in ut'ā; U6 in mer; M3 in àm-χet; V38 (loop crossed by a band) for ut where printed;
Budge's dotted letters followed exactly as printed (t'eṭ vs t'et, ṭep, qem).

## Rulings from the established Spell 1 (Plates V–VI) — apply where the same shape is printed
Neter-χert ligature with D21 (approx) for its loop; U28 (approx) for the tall tapering t' sign; N1 (approx) for the
barred sign of t'at'at; Àusàr D4 Q1 A40 (D4 over the pair) where so printed; Z15e for the numeral VI; R7 coded before
G29 where printed at the bird's foot; A2 for kneeling man with hand to mouth; Budge's dotted letters followed exactly.

## Rulings from the established Spell 146 pylons 7–10 (Plates XI–XII) — apply where the same shape is printed
the tall upright with a small tie on its left Y1a; Ani's det A52 where he squats with flail; āχem's bird G17;
smammet Aa11; hereret Y1; χet M3; strokes after words Z1.

## Output
Write ONE JSON file (path given in your task):
{"reader": "<id>", "pages": [first, last], "words": [...all words in order...], "gaps": [...],
 "footnotes": ["p. 26 n. 1: Read …", ...],
 "notes": "anything about the section boundaries, layout, line numerals, damaged or odd print"}
Each word: {"page": 128, "plate": "XIX", "chapter": "XV", "line": 5, "signs": ["Aa27", "D2", "Z1", ...] (Gardiner codes in
reading order), "q": "0:1-2" (layout, optional: "-" between groups side by side, ":" between signs stacked top to
bottom inside a group, "*" between signs side by side inside a stacked group; indices into "signs"), "budge": "ànet' ḥrà - k"
(his transliteration exactly), "gloss": "Homage to thee" (his English under it), and where they apply "rubric": true,
"restored": true, "approx": [codes that only approximate the printed shape], "unsure": "what you see and doubt"}.
Use a script (python json.dump, ensure_ascii=False, indent=1) to write it. Be complete: every word of every row in your
page range, in order. Zoom in, one row at a time, at zoom 4. Accuracy of every sign matters more than speed.

## Rulings from the established Spell 17 part 1 (Plate VII) — apply where the same shape is printed
Neter-χert R8 D21 T28 (D21 approx); kneeling man with arm raised A1 (nuk, àuà), hand to mouth A2 (trà); flat roll with
tie Y1 (men, āḥā, enti); Nu with N35A (three water lines stacked as one group); ḥems N41 (approx) + A1;
 the tether V13 for θ; ḥeq / suten seated figure with staff A42 (approx).

## Rulings from the established Spell 17 part 2 (Plates VII–VIII) — apply where the same shape is printed
Àmsu R22 + R12; śuti's plume H6; àmt Z11 (upright crossed by a bar); the seated figure after àtef / mesu coded A1;
uat' (utchat context aside) the M14 ligature; āba O26 N29 G1 U15; the low hooked sign U15 throughout; θet has D54;
Set with a hatched rectangle N37 (approx); Māāāat G17 + D36; ḥesmen U32 + N33×3; nest G48; Neter-χert R8 D21 T28
(D21 approx); the eye of the utchat D10 if the type shows the falcon-cheek markings, otherwise D4 — say which.
Seχet-Àaru kept one word. Meḥ-urt is one word (as Budge hyphenates).

## Rulings from the established Spell 17 part 3 (Plates VIII–X) — apply where the same shape is printed
χet / em-χet M3 (horizontal branch); àmiu-χet one word; ennu's low tabbed sign U19 (approx); Mesθà Aa15; śāt / śāṭ M44
(approx); maā U1 D36 where so printed; pa G40; sa Aa18; neteru / nebu two words; T'afi: small × Z9, bird G47 (approx),
Z9 + I9, Z4, two seated gods A40; ba G29 with R7 at its foot where printed; ḥer-àb D2 Z1 F34 Z1; small strokes after
words Z1.

## Rulings from the established Spell 17 parts 4–5 (Plate X) — apply where the same shape is printed
āḥā Y1; ḥer-àb D2 F34; ḥuau V4; àati D57 + O1; χennu F32; strokes Z2; seated figures A1 except after gods (A40);
maāχeru may be printed without the sickle (Aa11 P8 — code what is printed); Àusàr Q2 D4 where a low seat and no god
figure; ḥept's det D32 approx; A7 (weary man) / A14 / A47 where printed; X6 in paut; N2 in keku; mesi/mesit's table-like
sign R3 approx; θeḥent S15 approx; àri A47; χer printed T28 + D21 + Z1; māχatu F32 + F51 approx; θes rer S24 + D21 + Y1a;
ta of taui with two bow-tie signs N21 approx; Suten-ḥenen's figure A1 approx; Budge's dotted ṭ followed exactly;
Nebt-ḥet with I12 (cobra) where printed; ta "earth" with a curled flat sign N16 approx; θet V13 + D54; Set's plain
rectangle N37 approx; àn's sign W25 approx.

## Rulings from the established Spell 147 halls 1–3 (Plate XI) — apply where the same shape is printed
t'eṭ / t'eṭṭu printed as a cobra-and-hand ligature: code I10 D46; āa of àri āa (doorkeeper) the upright hatched sign O29
approx (O31 possible — say which shape); the watcher's word sati: X1 and Z4 over U15, then O34 (code what is printed);
Metti / χemet's hooked sign D53; Ani squatting with flail, no chair, A52; seated god det A40; rer V10 approx; maa (see)
D4 + U1 ligature where so printed; uṭen's hooked loop V1 approx; seśeṭ's and unχ's looped cord V6 approx; Teḥuti G26 X1 Z4;
Àbṭu S34 approx; ḥauatu V4 approx; the curled flat sign U15 where it stands like an arm with no ā in Budge's reading (code
what is printed and say so in "unsure"); Re-stau D21 Z1 V2 (approx) Z1 Z2 N25; t'et àn Àusàr "Saith Osiris" — t'et
is the cobra-and-hand ligature, àn the fish-like sign W25 approx (house) — code what you see.


## Rulings from the established Spell 147 gates 4–7 (Plates XI–XII) — apply where the same shape is printed
kneeling figure with hand at mouth A2 in ren / t'et / χeru (where it is printed so — A1 if the arm is raised, open hand);
seated long-wigged figure after names A40; Ani squatting with flail A52; meter's / χemet's hooked sign D53; pool on legs
N37 + D54; qemam T14 + M15 approx; ordinal numerals as stacked strokes: Z15A (2), Z15B (3), Z15c (4), Z15d (5), Z15e (6), Z15f (7) as the Spell 147
parts coded them — count the strokes exactly and give the count in "unsure" if unclear; sebχet "pylon" — code each sign you see (O34 D58 Aa1 X1 + the pylon / gateway determinative: O16/O17/O36?
name the shape in "unsure" if no exact code fits).

## Rulings from the established Spell 146 pylons 1–6 (Plate XI) — apply where the same shape is printed
Budge's dotted letters as printed (t'eṭet / t'etet, ṭept, qeṭ — copy exactly what this page prints); àri (… A47) and
āa - s as Budge's transliteration groups them (one word if he prints one group "àri āa - s"); the lozenge-tipped rod
O29 lying over D36 in āāt / āāau; the hatched frieze O29 over U15 where printed; numerals Z15c/d/e/f (4–7 strokes),
eight / nine / ten strokes: count them and code Z15g (8), Z15h (9), V20 (10) where that is what is printed, giving the
stroke count in "unsure"; χeft A14 where the falling-man sign is printed; sart Aa18 approx; seṭebḥ M3; the pylon
determinative of sebχet O16 approx (say which shape: tall tower, or L-shaped building with frieze); sper's F42 approx;
Àusàr Q2 D4 without god figure where so printed; Ani's det varies (A52, A1, none) — code what is printed;
Semati / names with U1 over the vulture as a ligature where so printed.

## Rulings from the established Spell 18 introduction (Plate XII) — apply where the same shape is printed
t'at'at: U28 + the small eared ring W24 approx (T22 possible — say which shape) + X1 + U28 + N1 (approx, barred sign) +
A40 + strokes (house); àmu with the chick G43 where no owl face; āāt / āā low flat ā D36 (close to U15 — code what is
printed); ànet' Aa27 approx; maāt with the plinth Aa11 (upright or lying — code what is printed); àmt Z11 (upright
crossed by a bar) + G17 or X1 as printed; the negative àn D35 approx; seated god after names A40, seated man A1.

## Rulings from the established Spell 18 sections A–E (Plate XIII) — apply where the same shape is printed
à "Hail" M17 + kneeling hand-to-face figure A2; semaāχeru O34 U1 Aa11 P8 G43 A2 (code what is printed);
Ṭeṭṭeṭu / Teṭṭeṭu R11 R11 G43 O49 with Budge's dotted letters exactly as printed; t'at'at U28 W24(approx) X1 U28 N1(approx)
A40 Z2 in that order (house reordering); Naàrereṭef's hanging loop T12 approx (V4 possible); seated god det A40;
enemy classifier with raised arm A13 approx (A14 possible — say which shape); Set with the Set-animal E20/C7 as printed.

## Rulings from the established Spell 18 sections F–J (Plate XIV) — apply where the same shape is printed
the stroke after t'at'at / neteru / àpu a single dashed stroke Z1; enemy/dead classifier with raised arm A13 approx;
baiu G29 with R7 (R7 coded before G29 where at the bird's foot); the blood classifier (zigzag to a small cross) D26
approx; ṭā / erṭā with D21 over the flat arm D36 where so printed (D37 where the forearm holds a loaf — code what is
printed); maāχeru may be printed Aa11 P8 without the sickle; Teḥuti G26 X1 Z4 (or compressed / G26 alone — code what
is printed); Ani's det A52 where he squats with flail, A1 where plain; the hatched trapezoid W11 for ḳ, T28 for χer;
the low U15 after words with no ā in Budge (code what is printed and say so); īut begins with D54 where so printed.

## Rulings from the established Spells 23–24 (Plate XV) — apply where the same shape is printed
Ani's det A52 (squatting with flail); the wrapped seated figure with stick A47; the flat bar with a small tie Y1; the
tall upright with a side hook Y1a; seated god A40; em G17 or Aa15 as printed (G17 Aa15 together where both are printed).


## Rulings from the established Spells 26 and 30B (Plate XV) — apply where the same shape is printed
erṭāt with Budge's dot as printed, D21 + D36 (flat arm, no loaf) or D37 (arm holding a loaf) — code what is printed;
ḥāti F4 over X1 then F34; the rope coil V1 approx as a classifier of binding; two upright strokes Z4A (three = Z2);
the owl with an arm-tab against its chest = G17 D36 ligature, the owl followed by the low flat sign = G17 U15;
Neter-χert R8 D21 T28 (D21 approx); Àusàr Q1 D4 A40 or Q2 D4 as printed; Ani with two or three strokes as printed.


## Rulings from the established Spells 61 and 54 (Plate XV) — apply where the same shape is printed
tem (the negative) X1 U15 Aa15 (bevelled sign); neḥem's bowl with a three-pointed rim N41 approx; a tiny tick over ba is
not coded; the low flat U15 where no ā is read (code what is printed, say so); Ani's det the kneeling man A1 where no
flail is printed; à "Hail" a standing man with arm raised A26 approx; the plain long bar Y1 approx; ut'ā G43 I10 D36 Aa21
D54 where so printed; peḥti Q3 X1 F22 Z4 F9 (approx) where so printed; wp with the horns F13 (code what is printed).

## Rulings from the established Spells 29, 27, 58, 59 (Plates XV–XVI) — apply where the same shape is printed
the × at the viper's head is its horns: I9 alone; θet V13 + D54; t'eṭet with the hand D46; maāχeru U1 D36 where the arm is
printed; mā / māχenti the owl-arm ligature G17 D36; sebi O35; semet O34 D53 X1 Z4A Y1a; Ànpu C6; ruṭ D46; pasi O1 as printed.
Line numerals printed inside a word leave the word in the line in force at its first sign.

## Rulings from the established Spells 44, 45, 46, 50, 93 (Plates XVI–XVII) — apply where the same shape is printed
θes / θest / θesu S24 (girdle knot), not V13; nem's slanting rod T34 approx; un / unu's hatched rectangle O31 (house);
àmen's man behind a wall A5; urṭ's det A7; the loop-and-tail curl F51 approx; the bird with arm-like projections in
seχem / useru coded G24 approx; t'a / t'ait's det (flat base carrying a small sprawling shape) P1 approx; ḥetem's second
sign D58 approx where so printed; ennu(ṭ)'s U19 (house); taui N16 Z4 N16 Z4; maāχeru as printed (U1 Aa11 D36 P8 G43 A2 etc.).


## Rulings from the established Spells 43, 89, 91, 92 (Plates XVII–XVIII) — apply where the same shape is printed
the raised tick beside ba / χu not coded; baiu's dashed plural stroke kept; t'eṭ I10 D46 (house order); χenà's forked-top
upright O30 approx; saa / sau's wrapped seated figure with stick A47; χu's det A52 approx; nesert N35 O34 + hooked sign F20
approx + D21 X1 Q7; ur's upright man with staff A21; χet M3; the closed spiral after àu- is the coil Z7, the looser loop
with a tail F51 approx; Nu's rearing cobra I12; sep sen Z4A; śetau's cup W10 approx.

## Rulings from the established Spells 74, 8, 2, 9, 132, 10 (Plate XVIII) — apply where the same shape is printed
the low flat sign with an upright tab at its right U15 wherever printed (even where Budge reads ā or m); mā's flat D36;
pool on legs N37 + D54; àtef's seated figures A1; maa (see) D4 U1 (house order); seś N37 approx; the sandbank N20;
the tether on legs V15; the negation det D35 approx.

## Rulings from the established Spell 15 part 1 (Plates XVIII–XIX) — apply where the same shape is printed
āṭet V26 (approx) D46; nemà's ⊔⊓ sign O38 approx; nub S12 D58 U15; Àbṭu the Abydos fetish R17 approx (not S34) where
printed so; meri - f with the canal N36; mer "superintendent" the hoe U6; maa D4 U1 (house order: eye first, sickle second);
seḥet' I10 N8; meḥ V22 approx; sem O34 T32 approx; Ani's det A1 where he kneels plainly, A52 where he squats with a flail;
the twisted-cord sign (net'em, seku, ḥept, seḥeq, sek) V28; χuti's two dotted oblongs N18 approx (two of them, no N27);
Sebàu's Y-forked upright Aa26 approx; nept N23 approx; seqa / ḥesb's flat bar with a small tuft Aa13 approx; U15 where
Budge reads ā on the low flat sign with an upright tab; enemy classifier with raised arm A13 approx; ṭua: star N14 + G1 +
adoring man A30 approx (code what is printed); the stars that never rest / set: àuχemu with D35 approx.


## Rulings from the established Spell 15 part 2 (Plates XIX–XX) — apply where the same shape is printed
ànet' ḥrà - k: two words where Budge spaces two transliteration groups, one where he hyphenates them as one group (follow
his print); śeta's hatched rectangle N37; ba the ram E10 with the incense bowl R7 coded before it; Ṭeṭṭu / Àbṭu with the
hand D46 (Budge ṭ); atet's leopard head F9 approx; temt's sledge U15; suten net M23 X1 L2 X1; Māāṭet / āṭet's crossed sign
V26 approx; taiu N16 N21 N16 N21 (code what is printed); qemāt / meḥt with H8 approx; maa D4 U1 (house order); āq Z4A
Aa28 (approx); śepses' noble on a chair A51 approx; the long rounded sign with a tab (sesunneṭ, ṭeka) X4 approx; the
sledge-like sign in temt U15; Ani's det A1 where he kneels plainly, A52 with a flail; ī - nà M18 (+ what is printed).


## Rulings from the established Spell 15 part 3 (Plates XX–XXI) — apply where the same shape is printed
māśeru's boat-like first sign with a post and a stick P1 approx; the low flat sign with an upright tab U15 throughout
(rā, Rā, χāā, seāāa, ḥāu, ḥenā, entā — even where Budge reads ā); the flat bar with a small tuft Aa13 approx (màtet, entā,
ḥu, àt); qam's spined block I6 approx; mesmes N36 approx over O34; ḥet' / seḥet' the mace T3 with the cobra I10 (seḥet'
T3 I10 N8); messu's tuft-footed stem M23 approx; Nut coded as printed (O49 where the crossed circle is printed); the figure
with both arms raised A28 approx (not A30); t'at'at as printed (a ticked bar Aa8 approx where only that is printed);
uθesu's post U39 approx; ḥetep R4 alone where only the loaf on a mat is printed; t'eft'ef's bird G39 approx.

## Rulings from the established Spell 15 part 4 (Plate XXI) — apply where the same shape is printed
the barques (sektet, āṭet, seqṭeṭ, uàa, t'ai) with the boat on a stand P3 approx; the hand D46 where Budge reads ṭ; ṭeḳai
D46 over W11 approx; Ani's det A1 when he kneels with arm raised and no flail, A52 with a flail; the five hanging looped
strands one sign D3 approx; ṭutu's small bird G43; the wigged seated figure with no arms A40 approx; àbṭu R17 approx;
χennu F32 approx; maāχeru as Aa11 + P8 where no sickle is printed; àsfet with Y1a approx; Aa13 approx for the flat bar
with a tuft; U15 for the low flat sign with an upright tab.

## This part — things to look at closely (do not assume; code exactly what you see, name doubtful shapes in "unsure")
Every sign of every word, but especially: t'eṭet / t'eṭ (I10 D46 ligature?); hru (O4 D21 N5?); ābeṭ (the moon crescent
N11 + star N14 + D46?); Àusàr; Ani's determinative each time (A1 / A52 / A51 — code what is printed); χāā (the hill-sun
N28); χut / χu (the horizon N27, the ibis G25); paut (the cake / disk X6? N9?); neteru (R8 ×3); emχet (M3?); pert;
àuset (Q1); àment (R14? the hidden-sign?); χer; set'efau (the cutting / slaughter signs?); ābtet (R15 east sign); pet
(N1); Nut; uat (the road N31); tep ā; ur (the swallow G36); reru (the coil / circle?); θesu (S24 / V13?); àrek; ḥer-àb
kerà (the shrine); nesbu; maāu (the sail P5); mehit; sām (the devour sign?); beqsu; ābu; sennu; peseś (the knife?); śesu
(the follower sign T18?); nāi (the boat P1?); uāa (P3?); nemnem; uru; qesu (bones: F51 / T19?); saaq; àt (limbs: F51?);
Àmentet; nefert (F35); ṭā - k ḥrà - k; àit / maatu / θà (the chick and the tadpole?); tut (the statue A53?); pui; nub
(S12); samau; àtennu (the disk N5 / N6?); χer; set'au (the terror sign?); maui; ḥāi (rejoice: A28?); ennuḥ (the cord
V…?); àmu; maa en sen; àaiu (A30?); mā (the owl-arm G17 D36?); ur t'ār; urertu (the crown S… ?); the sign line over
Budge's dots on p. 139 row 9; àp; peseḥ; ut'a (the utchat / ut'a sign?); sep; χat (F32); tui; tep; embaḥ; Neterχert
(R8 D21 T28); res (the res sign T13?); urṭ; ḥap; t'etta; neferiu; ānχiu (the ears F21?); setemiu; maāt; sep sen;
Ànnu (O28 pillar); seru; ḥeptu (the oar P8); Nu; nem; setemet; pa; śetau (the hidden sign); hennu; ḥā (the flesh
F51); mereret; Ḥeru (G5); χeperu (the beetle L1); meḥ (the cubit sign); seχef; àru; śe (the colour sign?); uat'u; sebu
(the star N14); seāb (the jar?); turà; ḥesmen; senθer (the incense sign); àst; ari - nek; tut (the figure A53?); meḥtet
(the stone and Budge's "(sic)"); χenti; erṭā - θa; ḥāt (the forepart F4); seqer; seqṭeṭ; maa - su; t'esef; àm - k; ḥer -
nebu; àpu; ḥāu; tef; se; saa; ḥrà; entuf; àptu; every numeral (1.–26.); every overline; any [ ] in the sign line; any
sign with no good code.
