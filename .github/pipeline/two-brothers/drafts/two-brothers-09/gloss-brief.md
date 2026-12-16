# Glossary fields — two-brothers-09 (Moldenke 1898 transliteration and English for each established word)

Work from `.github/pipeline/two-brothers/`. The words of this part (Moldenke 1909 pp. 44–52, papyrus pages XVII–XIX and the verso, Moldenke's
lines 154 onward) are in `drafts/two-brothers-09/gloss-worklist.json`: idx, page, plate, line, signs (Gardiner codes), tr (a reader's
Leiden transliteration, a guess), and sometimes "prev": what the pinned parts 01–08 gave for a word with the same signs (a
suggestion only — check it: the same spelling can be a different entry or a different sense).

For each word in your range, find the entry of Moldenke's 1898 Glossary (`source/raw/moldenke1898.pdf`, GLOSSARY from about
PDF page 125; render pages with `python3 ../run3/page.py source/raw/moldenke1898.pdf <pdfpage> --zoom 2 --out X.png`, crop with
`--clip x0,y0,x1,y1 --zoom 4`, and look with the Read tool; PNGs go in
SCRATCH (given in your task)) whose line references include THIS
word's line. Give:
- "budge": Moldenke's transliteration exactly as he prints it (his old letters: ȧ, â, ā, ḥ, s̲h̲, ə, etc.; a word with a suffix:
  the stem + "-" + the suffix as he gives it, e.g. "nebd-sset"; a compound he lists as one entry, as one: "em tuf", "râ neb");
- "gloss": his English, short, in the shape "Noun, masc.: brother" / "Verb: to come" / "Prep.: at"; with a suffix:
  "<stem gloss> + -f: he; his". Use "" for both where the Glossary has no entry (say why in "note").
- "note" (optional): anything odd — a word whose signs cannot spell his transliteration (say exactly which sign; such a word
  must be re-read, so describe it), a line number he does not list, an entry he files under another form.
Do not change any sign or word division. Never open or recall a modern edition (Gardiner's Late-Egyptian Stories is not used).
Efficient method: the Glossary is alphabetical in his transliteration; many words repeat (pꜣy.f, ḥr, r, n, iw.f …) — find each
entry once and reuse it for every occurrence whose line it lists.

Write JSON `{"<idx>": {"budge": "...", "gloss": "...", "note": "..."}}` for EVERY idx in your range to the file named in your
task, check it parses (python3 -m json.tool) and covers every idx, and reply with a short summary (entries found, words with
no entry, words whose signs do not fit his transliteration). Do not modify any other file and do not commit.
