# Reader brief — sinuhe-07 (independent sign reading of Maspero 1908)

You are one of two INDEPENDENT readers of G. Maspero's hieroglyphic type (Les Mémoires de Sinouhît, 1908).
Work folder: /home/user/Lectorium/.github/pipeline/sinuhe  (run commands from there).
Read first: drafts/sinuhe-07/establish.md (the procedure) and the top docstring of hooks.py (the word layout).
Calibration of Maspero's type forms (how earlier parts coded the same type): source/established/sinuhe-01.json, sinuhe-02.json and
source/established/sinuhe-03.json, sinuhe-04.json, sinuhe-05.json, sinuhe-06.json — you may consult these for how a recurring type form was coded (e.g. the Z-shaped place
classifier = N25, D2 balloon-on-stem form, approx codes). Do NOT open any other reader-*.json or third-*.json file in
drafts/sinuhe-07/, and do NOT open any modern translation or edition. Do not use Maspero's Glossaire to "complete" a word:
every sign you write must be seen in the type.

Scan: source/raw/maspero1908.pdf ; PDF page = printed page + 68 (p. 24 = PDF 92, p. 25 = PDF 93).
Render with: python3 ../run3/page.py source/raw/maspero1908.pdf <pdfpage> --zoom 4 --clip x0,y0,x1,y1 --out <file.png>
(page is 404 x 549 pt; text block: even pages x ~80-365, odd pages x ~39-325 — crop x 30-375 to be safe; rows ~25.6 pt apart from y ~45). Put images in your own scratch dir
(given in your task). Read ONE printed row at a time at zoom 4, in two or three horizontal halves/thirds if needed; look at every
sign. Use Unicode/Gardiner knowledge to name the signs; Maspero's type often has forms without exact Gardiner match: take the
nearest code, list it in "approx", say what the type shows in "unsure".

Output: a JSON file {"id": "sinuhe-07", "reader": "<A|B>", "pages": [first,last], "start": {...}, "end": {...},
"skipped": ["footnote notes: any footnote saying the text follows a manuscript other than PB for a stretch, or a sign supplied/restored, with page/line"],
"words": [ {"page":, "plate": "PB", "line":, "signs": [...], "q": "...", "approx": [...], "unsure": "...", "verse": true, "restored": true} ... ]}
- one object per word, in reading order (right-to-left? NO: Maspero's type runs left to right); "line" = Maspero's line number on
  that page (count rows from the top; margin numbers 5, 10, 15 help).
- divide words as the grammar does (suffix pronoun stays in its word; determinatives close a word).
- "q" layout: "-" between groups side by side, ":" stacked top to bottom inside a group, "*" side by side inside a stacked group,
  using glyph indexes 0..n-1 (e.g. "0:1-2:3"). Omit for a single sign or a plain left-to-right string.
- "verse": true only where you actually see a verse-point (small dot above the line) after the word; footnote call numbers
  (small raised digits or parentheses) are NOT verse-points: note the call on the word ("fn 2 call after this word").
- "plate": PB unless a footnote on that page says the printed words come from another manuscript (PR, OC...).
- Leave "budge"/"gloss" out; they are filled later.
Write the file with a small python script (json.dump, ensure_ascii=False, indent=1). Validate it loads. Report back only:
word count, rows read per page, how many words carry "unsure", and any place you could not read.

## sinuhe-07 stretch (one reader reads the whole part)
- From the word right after ꜥḥꜥw.f (P6 D36 G43 Y1 Z2 I9, the last word of sinuhe-06, which ends p. 24 l. 1) — the next group is
  O1:D21 + X1 D54 A1 (pr-, Sinuhe's going out) — to the LAST word of the story on p. 25 l. 9 (the last printed row above the
  footnote rule; Maspero's continuous text ends there; p. 26 / PDF 94 is blank and the Appendice starts on PDF 95: do not read it).
  p. 24 has 13 printed rows, p. 25 has 9.
- The end of the story is the closing colophon formula (iw.f pw … "it has come ...", as copied in the papyrus): read every sign of
  it. In "end" give page, line, the last word's signs, and one line on what the last words are.
- Footnotes p. 24: fn 1–5; p. 25: fn 1–8 (several say the text was restored or a sign supplied: e.g. p. 25 fn 4 "le titre … est
  passé … je l'ai rétabli", fn 5 a preposition written twice by error). Read them: mark "restored": true on signs/words Maspero
  supplies, and list every footnote in "skipped" as {"page","line","footnote","note"}.
- Output: drafts/sinuhe-07/reader-<A|B>.json.
