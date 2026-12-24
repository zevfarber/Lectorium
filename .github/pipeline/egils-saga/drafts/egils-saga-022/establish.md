# Establish — Egils saga, egils-saga-022: chapters 42–44, pp. 121–127

Pages: printed 121–127 = PDF pages 173–179 of source/raw/egilssagaskallag00finnuoft.pdf (PDF page = printed page + 52; the last page may be
only a safety margin). About 1136 words are expected (an estimate from the machine-read text).
**Starts** at the start of chapter 42 on p. 121.
**Ends** at the end of chapter 44, just before chapter 45 on p. 127.
The previous part ended: «en heldr var fátt með þeim brœðrum.». Begin with the very next words.

Read ../run3/norse-conventions.md ("From the print to the text") and conventions.md first. The page image decides every letter.

1. Render: `python3 ../run3/page.py source/raw/egilssagaskallag00finnuoft.pdf <pdf page> --info` gives the page size; then crops of about eight printed lines,
   `python3 ../run3/page.py source/raw/egilssagaskallag00finnuoft.pdf <pdf page> --zoom 4 --clip x0,y0,x1,y1 --out /tmp/egils-saga-022-<page>-<n>.png`
   (always /tmp/egils-saga-022-…: parallel workers must not share files). Only the large type above the rule is the text.
2. Two independent readers, separate subagents, each given only the two conventions files and the pages, neither seeing the
   other or the OCR: A on the strongest model, B on Sonnet. Each writes drafts/egils-saga-022/reader-A.txt or reader-B.txt, letter for letter
   as printed, one printed line per line, each prefixed "page.line " (e.g. "121.3 ").
3. Compare A, B and drafts/egils-saga-022/ocr.txt (written now) by script. Settle every difference between A and B, and every place where both
   differ from the OCR in more than an accent, on a fresh crop at --zoom 7. Log each in drafts/egils-saga-022/establish-log.md (page.line · A · B ·
   settled · why); mark what the image cannot settle UNSURE, and the drafter's note will say so.
4. Write source/established/egils-saga-022.txt in the format at the head of ../run3/norse.py ("# n" lines, blank line between
   paragraphs, "| " before each verse line), applying the conventions' changes and no others. Log every bracket dropped,
   misprint corrected and scholar's supplement.
5. In parts.json set this part's "name" (a short English name for what happens; no spoilers) and "closing" (its last few words), and copy
   "closing" into the next part's "after". Then `python3 ../run3/r3.py pin egils-saga egils-saga-022`.
