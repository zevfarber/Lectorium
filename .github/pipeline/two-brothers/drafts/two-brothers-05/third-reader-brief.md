# Third reader — two-brothers-05 (Moldenke 1909, printed pp. 24–29)

You are the third reader in the establish procedure for the Tale of the Two Brothers (Papyrus d'Orbiney). Two independent
readers (A and B) read Moldenke's 1909 hieroglyphic transcription and coded every word as Gardiner sign codes. They differ
in the places listed in `drafts/two-brothers-05/disputes.json` (key "disputes"; each has n, page = Moldenke 1909 PRINTED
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

For part 05:
- Keep one code for one type across all places (e.g. the repeated rwḏ/rdi group O4 D21 vs D21 O4 order in disputes 1, 3, 19;
  the 2nd fem. suffix spellings X1 O34 B1 in 7, 10, 15; the F4 X1 … group in 2, 17, 26). Say so.
- Word-division disputes follow the grammar (a suffix stays in its word; determinatives close a word).
- The flag difference (key "flags" in disputes.json, Aidx 48, wn·in·f, rubric A only): decide on the print whether the red
  underline runs under it, and give it as {"flag": 48, "words": [<the one word>], "why": ...} in "decisions".
- **Dispute 29 is special.** Reader B stopped at šnty·st (end of l. 92, p. 28). Reader A read on: the last row of p. 28 opens a
  new sentence with an underlined wn·in that runs onto p. 29 (to snb, p. 29 row 2, l. 93). The procedure says: stop at the
  last sentence end on the last page, and if the last sentence of that page runs onto the next page, read on to its end — so
  the A stretch is in, and B simply has no reading for it. You are therefore the SECOND reader for these 19 words: read every
  sign of each on tight crops yourself (p. 28 last row and p. 29 rows 1–2+), confirm or correct A, and confirm where the
  sentence ends (the next underlined wn·in). choice "A" if A is right in every sign, else "new".
- Reader A's file and reader B's file are drafts/two-brothers-05/reader-A.json / reader-B.json; you may open both.
