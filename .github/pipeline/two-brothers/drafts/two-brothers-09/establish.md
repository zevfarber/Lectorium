# Establish — two-brothers-09: Papyrus pages XVII–XIX

Moldenke 1909 (hieroglyphic transcription), printed pp. 46–52 (PDF pages 58–64 of source/raw/moldenke1909.pdf; PDF page = printed page + 12).
Papyrus pages expected (first pass from the running heads; confirm on the page): XVII–XIX

Start: right after the last word established by two-brothers-08: its end is p. 44, papyrus page XVII, line 154, last word “âaiu (ꜥꜣyw: O29 D36 G1 M17 M17 Z7 Y1 Z2)” (end of iw·sn ḥr rd m šwꜣb 2 ꜥꜣyw ('and they grew into two great persea trees'), begun in p. 44 row 7 (XVI) and run into row 8, where papyrus page XVII begins (XVII. 1 at the left margin); the next group, iw (M17 G43), opens a new clause (iw wꜥ im·sn …). Papyrus page XVI begins at p. 42 row 1 (XVI. 1 at the left margin).).
End: the last word of the papyrus: the scribe's colophon at the end of page XIX (line 188), printed p. 52.
The page ranges in parts.json are a first pass: the page itself decides. Record the pages you really used.

What is the text: everything Moldenke prints in hieroglyphic type under the running head PAPYRUS D'ORBINEY, with the papyrus
page numerals (I.–XIX., set at the left) and his line numbers (set inside the rows). His bracketed signs are his restorations
of damage: keep them, with "restored": true on the word. Hatching or dots for a lost stretch: record a word
{"signs": [], "lost": true, "unsure": "what the print shows and how long"} — the drafter renders it as a gap. Footnotes and
page headings are not text.

Procedure — the printed page is the authority for every sign:
1. Render each page with PyMuPDF at zoom 2 (`python3 ../run3/page.py` or fitz directly), cropped to the text block; then read
   one printed row at a time at zoom 3–4.
2. TWO independent readers (two subagents on the strongest model, neither sees the other's output) each write every word: the
   signs as Gardiner codes in reading order, the page, the papyrus page and the line number in force (a word before the first
   numeral on a page carries the line in force from the page before). Moldenke prints no word division: divide words as the
   grammar does (a suffix pronoun stays in its word; determinatives close a word).
3. Diff the two readings word by word (`python3 hooks.py diff A.json B.json`). For every difference a third reader looks at a
   tight crop of that word only and decides. Then fill "budge" and "gloss" for each word from Moldenke's 1898 Glossary
   (source/raw/moldenke1898.pdf, the GLOSSARY from PDF page ~125: entries give his transliteration, English and the line numbers where the word
   occurs — find the entry that lists this word's line). The phonetic signs must spell his transliteration; a word whose signs
   cannot give it is re-read. Where the 1909 print is unclear, the 1898 hieratic plates (Part I) decide.
4. A sign with no Unicode character: take the nearest standard sign, list its code under "approx" for that word, and say what
   the type shows in "unsure". A sign you cannot identify at all: put "unsure" on the word with what you see; if more than
   3 words in the part are like that, block the smallest piece (rule 7 of ../README.md), not the part.
5. Layout: "q" records how the type groups the signs of the word, by glyph index: "-" between groups set side by side,
   ":" between signs stacked top to bottom inside a group, "*" between signs side by side inside a stacked group.
   Omit "q" for a single sign or a plain left-to-right string.
6. Rubrics: if Moldenke marks red ink (underlining, per his explanatory note), set "rubric": true on those words.
7. Write source/established/two-brothers-09.json in the layout given at the top of hooks.py, with "start", "end" (page, plate = papyrus
   page, line, lastWord = Moldenke's transliteration of the last word, note = a few words of what it says) and "skipped".
8. `python3 ../run3/r3.py pin two-brothers two-brothers-09` checks it and pins it. LOG.md: pages used, words, differences between the two
   readers and how many the third reader decided each way, signs marked approx/unsure, lost stretches.
