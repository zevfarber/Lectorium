# Establish — chunhyang-012 (scan images 0023-L, 0024-R, 0024-L, 0025-R)

The part opens with the word after **광치가 찬난하야 졍신이 살난한지라** (the last words of the
previous part; they stand near the start of 0023-L). It runs to the end of the sentence that is open at the
foot of the last column of 0025-R: if that sentence runs on,
follow it onto the next page (the page after 0025-R: after an R page comes the L of the same image, after an L page the R of the next image) and stop where it ends
(a sentence ends at a final verb ending: -다, -라, -지, -냐, -고나, -로다, -더라…; when in doubt, at the end of a
speech or of the narrator's sentence that closes a scene).

## Inputs
- Page images: source/pages/0023-L.jpg, source/pages/0024-R.jpg, source/pages/0024-L.jpg, source/pages/0025-R.jpg. Each is the text block of one printed page (right page R, left page L of a scan image),
  about 10 columns, read top to bottom, columns right to left. The next page after NNNN-R is NNNN-L, then the R of
  the next image. Look at each page whole first, then in strips:
  `python3 strip.py <page> <k>` writes /tmp/strip-<page>-<k>.png, the k-th of four vertical strips counted from
  the right (k = 1…4), enlarged; read every strip. The image is the authority for every letter.
- The pilot, chunhyang-001.json, and the parts already established (source/established/) are the model of
  spelling and word division; notes.md "Text" has the rules.

## What to write
source/established/chunhyang-012.json:
{"name": "<a short English name for what happens in the part, e.g. 'Mongnyong sees Chunhyang on the swing'>",
  "leaves": "<the leaves it covers, from the leaf numbers in the page margins, e.g. 2a–4a; in volume 2 'II 3b–5a'>",
  "after": ["광치가", "찬난하야", "졍신이", "살난한지라"],
  "paras": ["<printed text, words divided by single spaces>", "<next paragraph>", …]}
- Spelling exactly as printed. ㆍ and ㆎ syllables: write the shorthand {X} — X is a modern syllable whose ㅏ stands
  for ㆍ, whose ㅐ for ㆎ ({하} = ᄒᆞ, {해} = ᄒᆡ, {생} = ᄉᆡᆼ, {때} = ᄯᆡ, {깨} = ᄭᆡ), or conjoining
  jamo directly. Where the woodcut hides the dot, read the edition's regular spelling (notes.md lists them).
- 〻 (U+303B) for the print's repeat mark, inside the word it doubles (계〻승〻{하}사).
- No punctuation, figures or Chinese characters: the print has none. Drop the margin matter (춘향上 / 춘향下, leaf
  numbers, the fish-tail marks), and the title line at the start of volume 2 (log that you dropped it).
- Word division by modern spacing, as in the pilot; a paragraph break where a new scene, speech or song begins
  (the print has none — they are editorial, keep them sparing, every 5–15 sentences).
- A syllable you cannot make out after enlarging: write your best reading and list it in
  drafts/chunhyang-012/establish-log.md as unsure. Never fill a gap from memory or from a modern edition of the tale.

## Then
`python3 ../run3/r3.py pin chunhyang chunhyang-012` — it checks the letters, the join with the previous part, and the
length. Copy the name into the part's "name" in parts.json. Log decisions and unsure readings in
drafts/chunhyang-012/establish-log.md; LOG.md line as in run3/RUNBOOK.md.
