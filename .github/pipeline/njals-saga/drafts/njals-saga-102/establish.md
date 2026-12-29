# Establish — Njáls saga, njals-saga-102: chapter 157 (part 1 of 2), pp. 408–414

Pages: printed 408–414 = PDF pages 460–466 of source/raw/brennunjlssaga00finnuoft.pdf (PDF page = printed page + 52; the last page may be
only a safety margin). About 1097 words are expected (an estimate from the machine-read text).
**Starts** at the start of chapter 157 on p. 408.
**Ends** in the middle of chapter 157: at the end of the last numbered sentence that begins on p. 414 and closes a scene or speech (choose the best break near the foot of that page).
The previous part ended: «ok skyldi kominn herrinn allr til Dyflinnar í vikunni fyrir pálmdróttinsdag.». Begin with the very next words.

Read ../run3/norse-conventions.md ("From the print to the text") and conventions.md first. The page image decides every letter.

1. Render: `python3 ../run3/page.py source/raw/brennunjlssaga00finnuoft.pdf <pdf page> --info` gives the page size; then crops of about eight printed lines,
   `python3 ../run3/page.py source/raw/brennunjlssaga00finnuoft.pdf <pdf page> --zoom 4 --clip x0,y0,x1,y1 --out /tmp/njals-saga-102-<page>-<n>.png`
   (always /tmp/njals-saga-102-…: parallel workers must not share files). Only the large type above the rule is the text.
2. Two independent readers, separate subagents, each given only the two conventions files and the pages, neither seeing the
   other or the OCR: A on the strongest model, B on Sonnet. Each writes drafts/njals-saga-102/reader-A.txt or reader-B.txt, letter for letter
   as printed, one printed line per line, each prefixed "page.line " (e.g. "408.3 ").
3. Compare A, B and drafts/njals-saga-102/ocr.txt (written now) by script. Settle every difference between A and B, and every place where both
   differ from the OCR in more than an accent, on a fresh crop at --zoom 7. Log each in drafts/njals-saga-102/establish-log.md (page.line · A · B ·
   settled · why); mark what the image cannot settle UNSURE, and the drafter's note will say so.
4. Write source/established/njals-saga-102.txt in the format at the head of ../run3/norse.py ("# n" lines, blank line between
   paragraphs, "| " before each verse line), applying the conventions' changes and no others. Log every bracket dropped,
   misprint corrected and scholar's supplement.
5. In parts.json set this part's "name" (a short English name for what happens; no spoilers) and "closing" (its last few words), and copy
   "closing" into the next part's "after". Then `python3 ../run3/r3.py pin njals-saga njals-saga-102`.
