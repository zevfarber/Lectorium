# Establish — Njáls saga, njals-saga-103: chapter 157 (part 2 of 2), pp. 412–419

Pages: printed 412–419 = PDF pages 464–471 of source/raw/brennunjlssaga00finnuoft.pdf (PDF page = printed page + 52; the last page may be
only a safety margin). About 1250 words are expected (an estimate from the machine-read text).
**Starts** right after the previous part, at sentence 27 of chapter 157 (p. 412, line 16).
**Ends** at the end of chapter 157, just before chapter 158 on p. 419.
The previous part ended: «Þar fell ok Halldórr Guðmundarson ok Erlingr af Straumey.». Begin with the very next words.

Read ../run3/norse-conventions.md ("From the print to the text") and conventions.md first. The page image decides every letter.

1. Render: `python3 ../run3/page.py source/raw/brennunjlssaga00finnuoft.pdf <pdf page> --info` gives the page size; then crops of about eight printed lines,
   `python3 ../run3/page.py source/raw/brennunjlssaga00finnuoft.pdf <pdf page> --zoom 4 --clip x0,y0,x1,y1 --out /tmp/njals-saga-103-<page>-<n>.png`
   (always /tmp/njals-saga-103-…: parallel workers must not share files). Only the large type above the rule is the text.
2. Two independent readers, separate subagents, each given only the two conventions files and the pages, neither seeing the
   other or the OCR: A on the strongest model, B on Sonnet. Each writes drafts/njals-saga-103/reader-A.txt or reader-B.txt, letter for letter
   as printed, one printed line per line, each prefixed "page.line " (e.g. "412.3 ").
3. Compare A, B and drafts/njals-saga-103/ocr.txt (written now) by script. Settle every difference between A and B, and every place where both
   differ from the OCR in more than an accent, on a fresh crop at --zoom 7. Log each in drafts/njals-saga-103/establish-log.md (page.line · A · B ·
   settled · why); mark what the image cannot settle UNSURE, and the drafter's note will say so.
4. Write source/established/njals-saga-103.txt in the format at the head of ../run3/norse.py ("# n" lines, blank line between
   paragraphs, "| " before each verse line), applying the conventions' changes and no others. Log every bracket dropped,
   misprint corrected and scholar's supplement.
5. In parts.json set this part's "name" (a short English name for what happens; no spoilers) and "closing" (its last few words), and copy
   "closing" into the next part's "after". Then `python3 ../run3/r3.py pin njals-saga njals-saga-103`.
