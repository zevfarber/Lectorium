# Establish — videvdad-02-2: Vd. 2.20–31, Geldner pp. 10–13

Read conventions.md first. The page image is the authority for every letter.

Starts: § 20. Ends: the end of § 31.
Page images:
  p. 10: source/pages/g010.png
  p. 11: source/pages/g011.png
  p. 12: source/pages/g012.png
  p. 13: source/pages/g013.png

Each page: running head, two columns of Avestan (the LEFT column comes first; the script runs right to left inside a column),
section numbers in the outer margins, then the variant readings in small type with Latin letters. Read ONLY the large text.

1. Crop each column at full resolution in strips of five or six lines (Pillow; paths under /tmp/videvdad-02-2-… only). Write each
   printed line down as conventions.md, "Letters", says.
2. Reader A (strongest model) and reader B (strongest model, a separate subagent), neither seeing the other: drafts/videvdad-02-2/reader-A.txt and
   reader-B.txt, in the format of the established file (hooks.py, top). B reads the lines from the last to the first,
   so that the sense cannot carry the eye. Readers write what is printed and expand nothing: the omission sign is written ….
3. `python3 hooks.py compare videvdad-02-2` lists every difference. Settle each on a fresh enlarged crop and log it in
   drafts/videvdad-02-2/establish-log.md: place · A · B · settled · why; UNSURE where the print does not decide it.
4. Fill the shortened passages (conventions.md, "Shortened passages") in {…} and log each with the place the words were taken from.
5. Write source/established/videvdad-02-2.txt. Then `python3 hooks.py render videvdad-02-2` draws the established text in Avestan type,
   line by line; compare every line with the page once more and log what that changed.
6. Set "name" (a short English name for what this part is about) in parts.json; `python3 ../run3/r3.py pin videvdad videvdad-02-2`.
