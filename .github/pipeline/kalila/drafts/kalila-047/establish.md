# Establish — kalila-047: de Sacy pp. 232–235 (PDF pages 231–234 of source/raw/desacy1816-arabic.pdf)

Chapter: The King and the Bird Fanza (باب الملك والطائر فنزة), part 2 of 2.
Read conventions.md first ("The letters" and "Establishing a part"). The page image is the authority for every letter and mark.

Starts: just after the previous part's last words: «وانا اقرأ عليك السلام».
Ends: the end of the chapter on p. 235, with its closing formula (انقضى باب …) where it has one.

1. Render each page in two halves (upper and lower, overlapping by a line):
   `python3 ../run3/page.py source/raw/desacy1816-arabic.pdf <pdf page> --info` for the size, then
   `python3 ../run3/page.py source/raw/desacy1816-arabic.pdf <pdf page> --zoom 6 --clip x0,y0,x1,y1 --out /tmp/kalila-047-<page>-<half>.png`
   (paths under /tmp/kalila-047-… only). The number printed at the head of the page must be the page you want.
2. Two readers, independently (two subagents on the strongest model, given conventions.md and the crops, neither seeing
   the other's work) write drafts/kalila-047/reader-A.txt and reader-B.txt: one printed line per line, as `page.line text`
   (`78.3 قال دبشليم …`; line 1 is the first line of text or heading under the page number), letters and marks exactly as
   printed, words not repaired, no kashida, no catchword (the lone word under the last line), ` * ` for the printed ornament.
3. Compare by script, word by word. Settle every disagreement on a fresh crop at --zoom 9 and log it in
   drafts/kalila-047/establish-log.md (page.line · A · B · settled · why). Check each page join against the catchword.
   What the image cannot decide goes down as UNSURE with the likelier reading; the drafter's note must say so.
4. Write source/established/kalila-047.txt: the settled lines in the same `page.line text` form, only this part's words (a
   first or last line that is shared with a neighbouring part holds only this part's half).
5. Clear misprints, and the entries of the edition's own list of corrections (PDF page 286; table in conventions.md) that fall
   on these pages, go into emend.json; the established text keeps the print.
6. In parts.json set `name` (short English: what happens; not the chapter's name again) and `closing` (the last five or six
   words), and copy `closing` into the next part's `after` when it is the same chapter. Then `R3 pin kalila kalila-047`.
