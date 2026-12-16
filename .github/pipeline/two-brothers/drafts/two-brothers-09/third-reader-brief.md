# Third reader — two-brothers-09 (Moldenke 1909, printed pp. 44–52 (papyrus pages XVII–XIX and the verso colophon))

You are the third reader in the establish procedure for the Tale of the Two Brothers (Papyrus d'Orbiney). Two independent
readers (A and B) read Moldenke's 1909 hieroglyphic transcription and coded every word as Gardiner sign codes. They differ
in the places listed in `drafts/two-brothers-09/disputes.json` (key "disputes"; each has n, page = Moldenke 1909 PRINTED
page, line = Moldenke's line number, before/after context as sign strings, and A's and B's word objects).
You decide each difference by LOOKING at the print. Work from `.github/pipeline/two-brothers/`.

Tools:
- `python3 ../run3/page.py source/raw/moldenke1909.pdf <pdfpage> --zoom 2 --out X.png` (PDF page = printed page + 12;
  page size 324 × 501 pt). Then crop tightly: `--clip x0,y0,x1,y1 --zoom 5 --out crop.png` and look at the PNG with the Read
  tool. Find the row first at zoom 2, then crop just the word(s) in dispute at zoom 4–6. Put your PNGs in the scratchpad
  directory SCRATCH (given in your task) (not in the repo).
- Where the 1909 type is unclear: Moldenke's 1898 edition `source/raw/moldenke1898.pdf` — its Glossary (from about PDF page
  125) gives his transliteration of each word with its line numbers; its Part I reproduces the hieratic. A word's phonetic
  signs must spell his transliteration.
- Never "complete" a word from a transliteration without seeing each sign. Never open or recall a modern edition
  (Gardiner's Late-Egyptian Stories is NOT used).

House coding (fixed by the pinned part 01, `source/established/two-brothers-01.json` — use the same code for the same type):
plural strokes = Z2 (three strokes, whatever their orientation) unless the print shows something else; the det. of pr.t
"seed/grain" (flat bar with small box and hooked end) = U9 (approx); the ini sign (ring on a stand) = W25; šm = N40;
the bḥ sign of bḥꜣw = F18 (approx); Moldenke's thin curved renp-sign in ḥtr/trꜣ = M4. Where the type really differs from
these, say so. Only Gardiner codes that have a Unicode character (Egyptian Hieroglyphs block, e.g. G17, Aa1, N35A, Y1A, Z15D)
may be used; for a sign with no character take the nearest and put it in "approx" with what the type shows in "unsure".

Each word object: {"page" (printed), "plate" (papyrus page, Roman), "line", "signs": [...], optional "q" (layout by glyph index:
"-" groups side by side, ":" stacked top to bottom inside a group, "*" side by side inside a stacked group), "rubric": true
(Moldenke underlines red), "restored": true (his brackets), "approx": [...], "unsure": "..."} and "_tr": your transliteration
(Leiden-style, e.g. "ḏd.s").
Word division follows the grammar (a suffix pronoun stays in its word; determinatives close a word). The disputes may change
the number of words: give the full replacement list of words for the span A[Aidx] / B[Bidx].

Write your file as JSON: {"decisions": [{"n": <n>, "choice": "A" | "B" | "new", "words": [<the words for this span>], "why":
"<what you saw>"}]} — "words" always present, even when you choose A or B (copy and correct flags such as unsure/approx).
Check your output parses (python3 -m json.tool). Then reply with a short summary: counts A/B/new and anything you could not
decide (put those words' doubt in "unsure").

House codes added by part 03: ḫdb "kill" = Aa1 approx first; nwy "knife" = N35 U19 …; gr / ḫr in mid-sentence = T28
(trapezoid with a solid dark foot) — but where the type is a hatched disk over r (as both readers found for the red ḫr that
opens l. 60), code what is printed (Aa1 D21); the cord classifier of wnḫ = V12; the tree classifier = M1 approx; sp = O50;
md staff = S43; roll with tie at left = Y1A; phallus det. of hꜣy = D53; the dashed vertical mark = no sign, "versePoint":
true on the word before it. Study `source/established/two-brothers-03.json` for how the same types were coded there.

House codes added by part 04: ꜥm = U1; the ϱ-hook det. = F51 approx; hatched stick of šꜥd = F37 approx; g-sign (open
pointed arch) = W11, distinct from ḫr's T28; ḏd's teardrop = I10 approx; sꜣ = Aa18; red sentence-opening ḫr = Aa1 D21 as
printed. Study `source/established/two-brothers-04.json` too.

House codes added by part 05: hrw = O4 D21 Z7 N5 Z1; st-ḥmt "woman" = O34 X1 B1 N41 X1 B1 as one word; kꜣ's classifier =
D53 approx; ḫry "under" = T28; r-gs = D21 Aa13 Z1 (Aa13 approx); ḥwt's classifier = D40; i.mḥ's sign = V22; rḫtyw
"washermen" = G23 X1 Z4 G14 A24 A1 Z2 (G23, G14 approx); pr-ꜥꜣ = O29 O1 O1 A40. Study `source/established/two-brothers-05.json`.

House codes added by part 06: tied hoe of mrw.t = U6; ḥry "chief" = N1; ns hook = F20 approx; oil jar of sgnn = W22 approx;
hide-with-tail classifier = F27; iqr + sp sign = two words (iqr, then O50 Z4). Study `source/established/two-brothers-06.json`.

House codes added by part 07: the g-sign of gꜣy / grḥ / gnn = W11 (open arch, no dark foot), against T28 of ḫr;
ḥꜣty·f printed F4 X1 Z4 F34 I9; tꜣ "land" = N16 Z1 N23; biꜣt's slanted wedge = N29 approx; qni's hooked arm = D40 approx;
iwn's tress = D3 approx. Study `source/established/two-brothers-07.json` (the part just before this one).

For part 09:
- Keep one code for one type across all places; where the same type recurs in several disputes, say so and code it alike.
- Word-division disputes follow the grammar (a suffix stays in its word; determinatives close a word).
- Flag differences (key "flags" in disputes.json, by Aidx): decide on the print and give each as
  {"flag": <Aidx>, "words": [<the one word>], "why": ...} in "decisions".
- Reader A's file and reader B's file are drafts/two-brothers-09/reader-A.json / reader-B.json; you may open both.

House codes added by part 08: sḫmr = S42 G17 G37; nꜣn = N35 G1 N35 as one word; rd's stalk det. = T12 approx; ṯ-loop = V13
approx; looped-curve det. of rmn / rwy.t = V1 approx; ḏf = I10 I9 D26 Z4; the bowl with a lozenge (ꜥbt) = W3. Study
`source/established/two-brothers-08.json` (the part just before this one).
For part 09: the reading was done in two halves (pp. 44–48 and pp. 49–52); reader-A.json and reader-B.json are each the
two halves joined. Numerals are coded as printed and kept as their own words. The verso lines (185–188) use plate "Verso".
