# Establish — cid-tiradas-151-152: tiradas 151–152, lines 3646–3730

Starting draft: source/ocr/cid-tiradas-151-152.txt (OCR text layer, mechanically cleaned; line labels and tirada
breaks already checked by eye on 2026-10-12 — keep them unless the image plainly shows otherwise, and say so
in LOG.md if you change one). Page images: source/raw/pidal1923_text.pdf, PDF pages 357–362
(printed page = PDF page − 4).

Flags on this part (from the structural check): Pidal transposes lines here (print order differs from numeric order); no OCR text for: 3687; numbers printed nowhere in the verse column (see LOG.md): 3663, 3679; pdf 357: transposed line 'espada tiene en mano…' carries a margin label read as 3662 (could be 3663 at scan resolution); together with the absent number this is one unresolved slot in 3660–3664

Procedure — the image is the authority for every letter:
1. Render each page with pymupdf (`pip install pymupdf` if needed) at zoom 1.3–1.5, cropped between the
   printed rule under the running head and the rule above Pidal's footnotes (footnotes are smaller type,
   each beginning with a line number — never verse). Then read strips of about 8 lines at zoom 2.
2. Correct every line letter by letter against the image. Known OCR faults: ç read as q, £, (J or c;
   an accent added to Pidal's unaccented "mio" (OCR "mió"); accents lost or added; rn→m, e→c; spaces
   inside words; a line number stuck to the first word; the overflow of a long line printed on the next
   line after "[" — put it back at the end of its own line; words dropped at line end.
3. Italics are Pidal's restorations and the OCR never shows them: look for them on every line. Letter- or
   word-level italics become [brackets] (entróv[e], R[o]y, [Burgos]); a wholly italic line is printed plain
   and keeps the marker "	[ITALIC LINE]" after its text (the drafter flags it in the note).
4. Quotation marks: keep a single opening “ and closing ” per speech; drop the repeated quote Pidal sets at
   the start of every line inside a speech. No inverted ¡ ¿ unless Pidal prints them.
5. Leave out Pidal's prose restorations of the lost folios (lines marked PROSE): the poem does not have
   them; the drafter's note says what is lost and what Pidal supplies from the chronicle.
6. Write source/established/cid-tiradas-151-152.txt in the same layout as the draft: "## tirada N" lines, then one
   verse per line as "<label>\t<text>" in Pidal's PRINT order (he sometimes moves lines but keeps their
   numbers — keep his order and his numbers).
7. `python3 ../run3/r3.py pin cid cid-tiradas-151-152` checks it (every label of the draft present, in order; no OCR
   junk characters; brackets balanced) and pins it. Record in LOG.md how many lines you corrected and any
   reading you were unsure of; put a genuinely unreadable spot in QUESTIONS.md and mark it in the text with
   the OCR reading and a trailing "\t[UNSURE]".
