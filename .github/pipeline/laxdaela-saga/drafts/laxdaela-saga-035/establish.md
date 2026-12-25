# Establish — Laxdæla saga, laxdaela-saga-035: chapter 40 (part 2 of 3), pp. 121–125

Pages: printed 121–125 = PDF pages 147–151 of source/raw/laxdoelasag00kaaluoft.pdf (PDF page = printed page + 26; the last page may be
only a safety margin). About 944 words are expected (an estimate from the machine-read text).
**Starts** right after the previous part, at the next numbered sentence of chapter 40 (about p. 121).
**Ends** in the middle of chapter 40: at the end of the last numbered sentence that begins on p. 125 and closes a scene or speech (choose the best break near the foot of that page).
The previous part ended: «eigi taka við sið þeim, er hann bauð.». Begin with the very next words.

Read ../run3/norse-conventions.md ("From the print to the text") and conventions.md first. The page image decides every letter.

1. Render: `python3 ../run3/page.py source/raw/laxdoelasag00kaaluoft.pdf <pdf page> --info` gives the page size; then crops of about eight printed lines,
   `python3 ../run3/page.py source/raw/laxdoelasag00kaaluoft.pdf <pdf page> --zoom 4 --clip x0,y0,x1,y1 --out /tmp/laxdaela-saga-035-<page>-<n>.png`
   (always /tmp/laxdaela-saga-035-…: parallel workers must not share files). Only the large type above the rule is the text.
2. Two independent readers, separate subagents, each given only the two conventions files and the pages, neither seeing the
   other or the OCR: A on the strongest model, B on Sonnet. Each writes drafts/laxdaela-saga-035/reader-A.txt or reader-B.txt, letter for letter
   as printed, one printed line per line, each prefixed "page.line " (e.g. "121.3 ").
3. Compare A, B and drafts/laxdaela-saga-035/ocr.txt (written now) by script. Settle every difference between A and B, and every place where both
   differ from the OCR in more than an accent, on a fresh crop at --zoom 7. Log each in drafts/laxdaela-saga-035/establish-log.md (page.line · A · B ·
   settled · why); mark what the image cannot settle UNSURE, and the drafter's note will say so.
4. Write source/established/laxdaela-saga-035.txt in the format at the head of ../run3/norse.py ("# n" lines, blank line between
   paragraphs, "| " before each verse line), applying the conventions' changes and no others. Log every bracket dropped,
   misprint corrected and scholar's supplement.
5. In parts.json set this part's "name" (a short English name for what happens; no spoilers) and "closing" (its last few words), and copy
   "closing" into the next part's "after". Then `python3 ../run3/r3.py pin laxdaela-saga laxdaela-saga-035`.
