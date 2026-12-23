# The Poetic Edda (Völuspá and the Sigurðr poems) — conventions

Read `../run3/norse-conventions.md` first; this file adds what is particular to this work. The Hávamál (`../havamal/`, `havamal-*.json`) was read from the same book on the same day under the same rules:
its published parts are the model.

## The edition
F. Detter and R. Heinzel, *Sæmundar Edda mit einem Anhang*, vol. 1: Text (Leipzig: Georg Wigand, 1903). Scan: `source/raw/saemundareddamit01dettuoft.pdf` (the first 188 PDF pages of the archive.org file, cut 2026-12-23); PDF page =
printed page + 22. It keeps closely to the Codex Regius, order of stanzas included. Berichtigungen: PDF pages 20–21. Volume 2 is their commentary (archive.org, same item): a public-domain meaning aid. Record: `../text-sources.json`.
In: Völuspá (pp. 1–9) and the poems from Frá dauða Sinfjǫtla to Hamðismál (pp. 95–164). The other poems of the collection can be added later.

## From the print to the text (as for the Hávamál)
The readers copy the print exactly (u, þ, ǽ). The established text then changes three things and nothing else:
1. **v for consonantal u:** uar → var, huat → hvat, suá → svá, tuau → tvau, Uǫlsungr → Vǫlsungr. A vowel u stays (undir, hugr).
2. **ð for þ inside and at the end of a word:** bráþr → bráðr, maþr → maðr, uiþ → við. þ stays at the start of a word and at the start of the second part of a compound (allþǫrf, fimbulþulr).
3. **ǽ → æ or œ** by the word's history (mǽr → mær; fǽdda → fœdda, dǿma-type words → œ). Log the doubtful ones.
Kept: -om and -o endings, i for j (sitia, miǫk), -z middles, er / es as printed, uneven double letters.
- Page layout: two columns, left first. Marginal names in small italics (Geitir:, Sigurdh:, Högni:) say who speaks and are the editors': leave them out; the note says who is speaking. Titles in large type (Gripis spá, Capitulum, Frá Guðrúno) are in the
  manuscript: a title that opens a poem is left out of the text (it is the part's title); one that stands inside a poem is its own paragraph.
- `# n` is Bugge's number, the one in brackets ("23 (B. 21)" → `# 21`). A stanza that joins two of Bugge's takes the first; a passage without a number of its own gets no `# n`. The numbers may jump back: that is the manuscript's order.
- Speech: the edition's ‘ ’ become “ ”; inside a speech ‘ ’.
- Gaps: a row of points or stars stays as "…" on its own line; `l` keeps it.

## Translating
- One stanza is one unit; the prose between stanzas is cut in sentences. Verse `l` keeps the lines. `i` is plain, strong prose or free lines, no rhyme, no archaic words for their own sake.
- Meter in a word at the start of each poem: fornyrðislag, málaháttr, ljóðaháttr.
- Völuspá: many words are disputed (the names of the dwarfs, ginnungagap, the end of the poem). Say so in the note; give the literal picture in `l`. Its opening and its Ragnarok stanzas are famous in English: fix our renderings from the grammar before drafting, record them here.
- The dwarf list is translated as a list of names; the glossary gives the sense where it is clear.
- Names as in Völsunga saga's conventions; Vǫluspá is "Völuspá" in English text.
