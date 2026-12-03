# Reader brief — ani-110 (Budge 1895, Papyrus of Ani, Plate XXXIV, Chapter CX)

You are one of two INDEPENDENT readers transcribing printed hieroglyphic type from a scan. Do not look at any other
reader's file (drafts/ani-110/readers/A.json or B.json other than your own). Do not consult any translation.

Working folder: /home/user/Lectorium/.github/pipeline/ani
Scan: source/raw/budge1895.pdf. PDF page = Budge's printed page + 164. Pages: printed 236, 237, 238 = PDF 400–402.
Render: `python3 ../run3/page.py source/raw/budge1895.pdf <pdfpage> --zoom Z [--clip x0,y0,x1,y1] --out <your scratch png>`
(page is about 1128 × 1543 points; --clip is in unzoomed points). View the PNG with the Read tool. Render each whole page
at zoom 1.3 to find rows, then read ONE printed row at a time at zoom 3–4 (clip to that row), and zoom 5–6 on any doubtful
group. A printed row = three lines: hieroglyphs, Budge's italic transliteration, his English.

Extent: start on p. 236 just below the heading "PLATE XXXIV": "1. ḥā em re nu Seχet-ḥetepu" ("The beginning of the
chapters of the Sekhet-hetepu"). Do NOT transcribe anything above that heading (the end of Chapter CLI belongs to another
part). Read every row of p. 236 below the heading, all of p. 237 and all of p. 238 down to the last row
"Seχet - k ḥetepet merert - k ārit - k ent (sic)" (ending "mayest thou do ....."). Stop at the rule above the footnote.
Leave out the footnote at the bottom of p. 238 ("1 Variant …": do not transcribe it) and any other footnote; a small
superscript footnote numeral inside the hieroglyphic line is not a sign — ignore it (mention it in "unsure" of that word).
Words Budge sets inside [ ] in the HIEROGLYPHIC line are his restorations: transcribe them and set "restored": true on each
(brackets only in his ENGLISH line are not restorations of signs — ignore those).

For every word (word division = Budge's own: one sign group over one transliteration group; a hyphenated suffix
"seχem - à" stays in its word) write one object:
{"page": 236, "plate": "XXXIV", "chapter": "CX", "line": 1,
 "signs": ["N14", "G43", "A30"],      Gardiner codes in reading order (each must be a code with a Unicode character)
 "q": "0:1-2",                         layout of the print, see below; omit for a single sign or a plain left-to-right row
 "budge": "ḥā", "gloss": "The beginning",   his transliteration and his English under the word, exactly as printed
                                            (his letters ā à χ θ ś t' ṭ ḥ ḳ etc.; "" where no English stands under it)
 "rubric": true,                       only if an overline (Budge's mark for red ink) stands over this word's signs
 "restored": true,                     only for Budge's [ ] restorations in the sign line
 "approx": ["U39"],                    codes that are the nearest standard sign, not an exact match to the type
 "unsure": "what you see and why you are unsure"}
- plate: "XXXIV" throughout. chapter: "CX".
- line: the small Arabic numeral in force (1. … 16.); a numeral printed inside a word leaves that word in the line where it
  begins; a word printed after a numeral belongs to the new line.
- Overlines: Budge draws long horizontal lines over runs of words in this chapter (p. 236 rows 4–7 etc.). Mark "rubric": true
  on every word whose signs stand under the line; check where each line starts and ends.
- (sic) marks: put "sic": true on the word and mention it in "unsure"; do not transcribe "(sic)" into budge.
- Where Budge's English has a word with no hieroglyph group over it, or a sign group with an empty transliteration,
  record exactly what stands.
- Layout q, by glyph index: "-" between groups set side by side, ":" between signs stacked top to bottom inside a
  group, "*" between signs side by side inside a stacked group. E.g. N35 over X1 over (G1 beside Z1): "0:1:2*3".
- Use Budge's transliteration as a check: the phonetic signs should spell it (his à = reed M17, ā = arm D36,
  a = vulture G1, u = quail chick G43 or coil Z7, χ = ḫ Aa1 / ẖ, θ = ṯ V13, t' = ḏ I10/D17, ṭ = hand D46, ś = š N37,
  i/ī = double reed or strokes). NEVER complete a word from its transliteration without seeing each sign; record what
  is printed, even if it seems wrong.
House rulings from the previous parts of this papyrus (apply them):
- t'eṭ / t'et "Saith" = I10 D46. àn = M17 N35. Àusàr (Osiris) = Q1 D4 (as printed; check).
- the first-person seated man / figure = A1; Ani's name and the figure after maāχeru as printed.
- plural strokes Z2 (three) or Z3 as printed; single stroke Z1; two strokes Z4; dashed vertical stroke Z1.
- ā = D36. The low hooked sign that looks like D40/D41 is the house's U15 (sledge) — check it in context.
- body-part curl (flesh) F51 approx. Roll Y1. Bread loaf X1; the loaf on the mat ḥetep = R4.
- Sekhet "field" = M20 (reeds), as printed; the town sign = O49; the water sign N35; canal N36; pool N37.
- Divine-figure determinatives: seated god A40, seated man A1, man with hand to mouth A2; read what is printed.
Write your output with a small Python script (json.dump, ensure_ascii=False, indent 1) to
drafts/ani-110/readers/<A or B>.json as {"reader": "<A or B>", "words": [...]}. Then reply with only: number of
words, number of words with "unsure", and any place where you could not identify a sign.
