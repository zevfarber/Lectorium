# Establish — Völsunga saga, volsunga-saga-14: chapters 21–24, pp. 189–194

Pages: printed 189–194 = PDF pages 209–214 of source/raw/dieprosaischeima01padeuoft.pdf (PDF page = printed page + 20; the last page may be
only a safety margin). About 1466 words are expected (an estimate from the machine-read text).
**Starts** at the start of chapter 21 on p. 189.
**Ends** at the end of chapter 24, just before chapter 25 on p. 194.
The previous part ended: «svá lengi sem lifik!». Begin with the very next words.

Read ../run3/norse-conventions.md ("From the print to the text") and conventions.md first. The page image decides every letter.

1. Render: `python3 ../run3/page.py source/raw/dieprosaischeima01padeuoft.pdf <pdf page> --info` gives the page size; then crops of about eight printed lines,
   `python3 ../run3/page.py source/raw/dieprosaischeima01padeuoft.pdf <pdf page> --zoom 4 --clip x0,y0,x1,y1 --out /tmp/volsunga-saga-14-<page>-<n>.png`
   (always /tmp/volsunga-saga-14-…: parallel workers must not share files). Only the large type above the rule is the text.
2. Two independent readers, separate subagents, each given only the two conventions files and the pages, neither seeing the
   other or the OCR: A on the strongest model, B on Sonnet. Each writes drafts/volsunga-saga-14/reader-A.txt or reader-B.txt, letter for letter
   as printed, one printed line per line, each prefixed "page.line " (e.g. "189.3 ").
3. Compare A, B and drafts/volsunga-saga-14/ocr.txt (written now) by script. Settle every difference between A and B, and every place where both
   differ from the OCR in more than an accent, on a fresh crop at --zoom 7. Log each in drafts/volsunga-saga-14/establish-log.md (page.line · A · B ·
   settled · why); mark what the image cannot settle UNSURE, and the drafter's note will say so.
4. Write source/established/volsunga-saga-14.txt in the format at the head of ../run3/norse.py ("# n" lines, blank line between
   paragraphs, "| " before each verse line), applying the conventions' changes and no others. Log every bracket dropped,
   misprint corrected and scholar's supplement.
5. In parts.json set this part's "name" (a short English name for what happens; no spoilers) and "closing" (its last few words), and copy
   "closing" into the next part's "after". Then `python3 ../run3/r3.py pin volsunga-saga volsunga-saga-14`.
