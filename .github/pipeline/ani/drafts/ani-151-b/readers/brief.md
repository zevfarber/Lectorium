# Reader brief — ani-151-b (Budge 1895, Papyrus of Ani, Chapter CLI sections V–XIII)

You are one of two INDEPENDENT readers transcribing printed hieroglyphic type from a scan. Do not look at any other
reader's file (drafts/ani-151-b/readers/A.json or B.json other than your own). Do not consult any translation.

Working folder: /home/user/Lectorium/.github/pipeline/ani
Scan: source/raw/budge1895.pdf. PDF page = Budge's printed page + 164. Pages: printed 233, 234, 235, 236 = PDF 397–400.
Render: `python3 ../run3/page.py source/raw/budge1895.pdf <pdfpage> --zoom Z [--clip x0,y0,x1,y1] --out <your scratch png>`
(page is 1146 × 1544 points; --clip is in unzoomed points). View the PNG with the Read tool. Render each whole page at
zoom 1.3 to find rows, then read ONE printed row at a time at zoom 3–4 (clip to that row), and zoom 5–6 on any doubtful
group. A printed row = three lines: hieroglyphs, Budge's italic transliteration, his English.

Extent: start at the top of p. 233, "V. 1. ṭua Rā χeft uben - f" (section V of Chapter CLI). Read every row of pp. 233,
234, 235 and p. 236 down to the last word before the horizontal rule above "PLATE XXXIV" ("em sau - k Àusàr", XIII,
"for thy protection, O Osiris."). Stop there. Leave out the footnote at the bottom of p. 234 (do not transcribe it),
but words Budge sets inside [ ] in the HIEROGLYPHIC line are his restorations: transcribe them and set
"restored": true on each such word (look carefully where the bracket opens and closes; p. 234 row 3–4).

For every word (word division = Budge's own: one sign group over one transliteration group; a hyphenated suffix
"se - k" stays in its word) write one object:
{"page": 233, "plate": "XXXIII", "chapter": "CLI", "section": "V", "line": 1,
 "signs": ["N14", "G43", "A30"],      Gardiner codes in reading order (each must be a code with a Unicode character)
 "q": "0:1-2",                         layout of the print, see below; omit for a single sign or a plain left-to-right row
 "budge": "ṭua", "gloss": "Adoration to",   his transliteration and his English under the word, exactly as printed
                                            (his letters ā à χ θ ś t' ṭ ḥ ḳ etc.; "" where no English stands under it)
 "rubric": true,                       only if an overline (Budge's mark for red ink) stands over this word's signs
 "restored": true,                     only for Budge's [ ] restorations
 "approx": ["U39"],                    codes that are the nearest standard sign, not an exact match to the type
 "unsure": "what you see and why you are unsure"}
- plate: "XXXIII" for all of these pages (the PLATE XXXIV heading on p. 236 comes after the end).
- section: Budge's Roman numeral (V, VI, … XIII). line: the small Arabic numeral in force ("1.", "2." …), restarting in
  each section; a numeral printed inside a word leaves that word in the line where it begins.
- (sic) marks: put "sic": true on the word and mention it in "unsure"; do not transcribe "(sic)" into budge.
- Layout q, by glyph index: "-" between groups set side by side, ":" between signs stacked top to bottom inside a
  group, "*" between signs side by side inside a stacked group. E.g. N35 over X1 over (G1 beside Z1): "0:1:2*3".
- Use Budge's transliteration as a check: the phonetic signs should spell it (his à = reed M17, ā = arm D36,
  a = vulture G1, u = quail chick G43 or coil Z7, χ = ḫ Aa1 / ẖ, θ = ṯ V13, t' = ḏ I10/D17, ṭ = hand D46, ś = š N37,
  i/ī = double reed or strokes). NEVER complete a word from its transliteration without seeing each sign; record what
  is printed, even if it seems wrong.
House rulings from the previous parts of this papyrus (apply them):
- t'eṭ / t'et "Saith" = I10 D46 (cobra over hand). àn = M17 N35.
- Ani's seated figure and the first-person seated man/figure = A1; the figure after maāχeru stays as printed.
- Àusàr (Osiris) = Q1 D4 (as printed; check). Ani = M17 N35 N35 N35? — no: read what is printed (reed, water, strokes,
  double reed, figure) and give each sign.
- plural strokes Z2 (three) or Z3 as printed; single stroke Z1; two strokes Z4.
- The low hooked sign the readers took for D40/D41 is the house's U15 (sledge) — check it in context.
- Body-part curl (flesh) F51 approx. θes's forked post U39 approx.
- maāχeru = U5 D36 P8 (or as printed) — read each sign; the oar P8 over mouth D21 etc.
- sau "protection" = V17 (+ strokes) as printed.
Write your output with a small Python script (json.dump, ensure_ascii=False, indent 1) to
drafts/ani-151-b/readers/<A or B>.json as {"reader": "<A or B>", "words": [...]}. Then reply with only: number of
words, number of words with "unsure", and any place where you could not identify a sign.
