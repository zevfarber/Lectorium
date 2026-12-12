# Third reader brief — sinuhe-07 (decide every difference between readers A and B)

Work folder: /home/user/Lectorium/.github/pipeline/sinuhe (run commands from there). Read drafts/sinuhe-07/establish.md and
drafts/sinuhe-07/reader-brief.md (the conventions for signs, "q", "approx", "unsure", "verse", "restored", "plate") and the docstring
at the top of hooks.py. Calibration: source/established/sinuhe-04.json, sinuhe-05.json and sinuhe-06.json show how recurring Maspero type forms
were coded (e.g. the vertical knotted stroke = Z1, not Y2; the forearm of rdi/di = D37; the Z-shaped place classifier = N25;
the "spiked stick" and similar forms — look up how sinuhe-04 coded them before inventing a new code). The model of a decision
record is drafts/sinuhe-05/third-pp1617.json. Do NOT open any modern edition or translation.

Inputs: drafts/sinuhe-07/reader-A.json, reader-B.json, drafts/sinuhe-07/diff.txt (python3 hooks.py diff A B).
Scan: source/raw/maspero1908.pdf, PDF page = printed page + 68. Render tight crops with
python3 ../run3/page.py source/raw/maspero1908.pdf <pdfpage> --zoom 6 --clip x0,y0,x1,y1 --out <file.png> (images in your scratch dir).

Job:
1. For EVERY place in the diff, look at a tight crop of exactly those words and decide: A, B, or your own reading (signs, word
   division, q). Where A and B AGREE but you see an error while you are looking, fix it too and count it as "agreed_fixed".
   Where both readers left a stretch weak, re-read the whole stretch row by row.
2. Footnotes: decide "restored" and "plate" from Maspero's footnotes on each page (a sign Maspero supplies = restored; a word
   taken from PR or another manuscript = that plate). List every footnote in "skipped" as {"page","line","footnote","note"}.
3. Word division as the grammar does (suffix pronoun stays in its word; determinatives close a word). You may use Maspero's
   Glossaire (PDF pages 111–252, alphabetical by his transliteration; entries cite "p. N l. M") ONLY to settle word division
   and which of two seen signs it is — never to add a sign you do not see in the type.
4. Write TWO files:
   - drafts/sinuhe-07/merged-<page>.json: {"words": [...]} the full established word list for your stretch in reading order, every
     word in the hooks.py layout (page, plate, line, signs, q, approx, unsure, verse, restored) WITHOUT budge/gloss.
   - drafts/sinuhe-07/third-p<page>.json: {"decisions": [{"place","chosen":"A|B|own","why"}], "tally": {"A":n,"B":n,"own":n,
     "agreed_fixed":n}, "skipped": [...], "end": {...} (p. 25 only: the last word of the story), "notes": "..."}
   Write JSON with a python script (ensure_ascii=False, indent=1) and check it loads; check every code with hooks.glyph(code)
   (a code with no Unicode glyph is not allowed: use the nearest one and list it in approx).
Report back only: word count, tally, number of words with unsure/approx, any place still unreadable.

## sinuhe-07: how the work is split
- drafts/sinuhe-07/bylines.txt (made by `python3 drafts/sinuhe-07/bylines.py A B`) shows both readings side by side, one printed
  line at a time, SAME or DIFFERS. If the word lists drift, hooks.py diff loses alignment: work from bylines.txt, and treat every
  DIFFERS line as a place: RE-READ IT WHOLE, sign by sign, from a tight crop at zoom 6 (in two or three pieces); then decide, word
  by word, A, B or own. One decision per differing word (place = "p. N l. M wK").
- Settled code families from sinuhe-06 (apply them): G17 owl vs G43 quail by head and tail; lying hand D46; knobbed bar D52/D53 in
  bꜣḥ; flat knotted base Y1; vertical knotted stroke Z1; looped cord V13; forearm of rdi/di D37; Z-shaped place classifier N25.
- Two third readers work in parallel, one per printed page (p. 24, p. 25). The page and output names are in your task. Your
  stretch is every word whose "page" is your page (p. 24 starts right after ꜥḥꜥw.f at p. 24 l. 1).
