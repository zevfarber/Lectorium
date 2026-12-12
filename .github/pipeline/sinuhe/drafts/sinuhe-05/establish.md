# Establish — sinuhe-05: Maspero pp. 15–19

Maspero 1908, continuous text, printed pp. 15–19 (PDF pages 83–87 of source/raw/maspero1908.pdf; PDF page = printed page + 68).

Start: right after the last word established by sinuhe-04: its end is p. 16 (PB), line 2, last word “samîrouou” (khnoumou-k me samîrouou 'tu te joindras aux amis (du roi)' closes the sentence that runs from p.15 l.13 (iroui éiouît ra Kamît mââ-k khounou khopir-nak ame-f sanou-taou ra raouîti-ouériti ...). The next part starts with M17 G43 'aou maini iâsou shâ-nak tanoui' ('tel aujourd'hui certes tu as commencé à vieillir', Glossaire p.16 l.2), which runs on to fakhou-nak bâhouît (p.16 l.3). No verse-point printed.).
End: at the verse-point (Maspero's small dot above the line, the scribe's red verse-point) that ends a sentence on your last page. Never stop inside a sentence. Read on to the next page as far as that needs.
The page ranges in parts.json are a first pass: the page itself decides. Record the pages you really used.

What is the text: the hieroglyphic text Maspero prints on pp. 1–26 under the running head of the page number, with his line
numbers in the margin. OUT: his footnotes (variants of the other manuscripts, given in hieroglyphs: leave them out, but list in
"skipped" any footnote that says his text follows a manuscript other than the Berlin papyrus for a stretch, with the lines), the
Appendice (Cairo ostracon, Amherst fragments, Ramesseum papyrus printed separately, pp. 27–42) and the Glossaire. Signs he sets
in [ ] or hatched are restorations or damage: keep restored signs with "restored": true; a stretch he marks lost is a word
{"signs": [], "lost": true, "unsure": "what the print shows and how long"}. "plate" holds the manuscript his text follows at
that point (PB unless a footnote or his introduction says PR or OC — the opening, before PB begins, is PR).

Procedure — the printed page is the authority for every sign:
1. Render each page with PyMuPDF at zoom 2 (`python3 ../run3/page.py` or fitz directly), cropped to the text block; then read
   one printed row at a time at zoom 3–4.
2. TWO independent readers (two subagents on the strongest model, neither sees the other's output) each write every word: the
   signs as Gardiner codes in reading order, the page, the manuscript ("plate") and the line on Maspero's page. Maspero prints
   no word division: divide words as the grammar does (a suffix pronoun stays in its word; determinatives close a word). Mark
   "verse": true on the word a verse-point follows.
3. Diff the two readings word by word (`python3 hooks.py diff A.json B.json`). For every difference a third reader looks at a
   tight crop of that word only and decides. Then fill "budge" (his transliteration, e.g. "âmou") and "gloss" (his French) for
   each word from Maspero's Glossaire (same PDF, from PDF page ~111: entries cite "p. N l. M" of his text — find the entry that
   cites this word's page and line). The phonetic signs must spell his transliteration; a word whose signs cannot give it is
   re-read. Use "" where the Glossaire has no entry (names are under their own letters).
4. A sign with no Unicode character: take the nearest standard sign, list its code under "approx" for that word, and say what
   the type shows in "unsure". A sign you cannot identify at all: put "unsure" on the word with what you see; if more than
   3 words in the part are like that, block the smallest piece (rule 7 of ../README.md), not the part.
5. Layout: "q" records how the type groups the signs of the word, by glyph index: "-" between groups set side by side,
   ":" between signs stacked top to bottom inside a group, "*" between signs side by side inside a stacked group.
   Omit "q" for a single sign or a plain left-to-right string.
6. Rubrics: Maspero's type has no red; the opening and the closing formula are rubrics in the Berlin papyrus — set
   "rubric": true on them only if his footnotes say so.
7. Write source/established/sinuhe-05.json in the layout given at the top of hooks.py, with "start", "end" (page, plate, line,
   lastWord = Maspero's transliteration of the last word, note = a few words of what it says) and "skipped".
8. `python3 ../run3/r3.py pin sinuhe sinuhe-05` checks it and pins it. LOG.md: pages used, words, differences between the two
   readers and how many the third reader decided each way, signs marked approx/unsure, lost stretches.
