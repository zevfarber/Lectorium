# Establish — The Prose Edda, prose-edda-09: pp. 49–54

Pages: printed 49–54 = PDF pages 61–66 of source/raw/eddasnorrasturlu00edda.pdf (PDF page = printed page + 12; the last page may be
only a safety margin). About 1150 words are expected (an estimate from the machine-read text).
**Starts** at chapter 34 on p. 49 (49.12).
**Ends** at the end of chapter 34 on p. 54 (54.18): one long chapter without a break.
The previous part ended: «sonr þeira Nari eða Narfi.”». Begin with the very next words.

Read ../run3/norse-conventions.md ("From the print to the text") and conventions.md first. The page image decides every letter.

1. Render: `python3 ../run3/page.py source/raw/eddasnorrasturlu00edda.pdf <pdf page> --info` gives the page size; then crops of about eight printed lines,
   `python3 ../run3/page.py source/raw/eddasnorrasturlu00edda.pdf <pdf page> --zoom 4 --clip x0,y0,x1,y1 --out /tmp/prose-edda-09-<page>-<n>.png`
   (always /tmp/prose-edda-09-…: parallel workers must not share files). Only the large type above the rule is the text.
2. Two independent readers, separate subagents, each given only the two conventions files and the pages, neither seeing the
   other or the OCR: A on the strongest model, B on Sonnet. Each writes drafts/prose-edda-09/reader-A.txt or reader-B.txt, letter for letter
   as printed, one printed line per line, each prefixed "page.line " (e.g. "49.3 ").
3. Compare A, B and drafts/prose-edda-09/ocr.txt (written now) by script. Settle every difference between A and B, and every place where both
   differ from the OCR in more than an accent, on a fresh crop at --zoom 7. Log each in drafts/prose-edda-09/establish-log.md (page.line · A · B ·
   settled · why); mark what the image cannot settle UNSURE, and the drafter's note will say so.
4. Write source/established/prose-edda-09.txt in the format at the head of ../run3/norse.py ("# n" lines, blank line between
   paragraphs, "| " before each verse line), applying the conventions' changes and no others. Log every bracket dropped,
   misprint corrected and scholar's supplement.
5. In parts.json set this part's "name" (a short English name for what happens; no spoilers) and "closing" (its last few words), and copy
   "closing" into the next part's "after". Then `python3 ../run3/r3.py pin prose-edda prose-edda-09`.
