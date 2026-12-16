# Glosser brief — two-brothers-08

Work from `/home/user/Lectorium/.github/pipeline/two-brothers`. Do not commit; modify no file except the one you write.
Never open or recall a modern translation or modern edition of the tale.

Inputs: `drafts/two-brothers-08/units.json` (the drafted part: each word's reading, morph lemmas, and the units'
`l`/`i`/`n`), `drafts/two-brothers-08/known-lemmas.json` (lemmas already in the glossary, with their entries),
`drafts/two-brothers-07/gloss.json` (model of entry style), and `drafts/two-brothers-08/drafter-notes.md`.

Task: write `drafts/two-brothers-08/gloss.json`:
`{"<lemma>": "<lemma> — <meaning> (<grammar>)", ..., "__broaden__": {"<known lemma>": "<old entry whole> · <new sense>"}}`
- one entry for EVERY morph lemma used in units.json that is not a key of known-lemmas.json (list them by script;
  cover all of them, check by script, report the count);
- entries are general to the word, never pinned to a line of this text; short; Late Egyptian grammar named
  plainly (e.g. "definite article", "First Present", "Third Future", "stative ending");
- a known entry that does not cover this part's use: copy the old entry WHOLE and append " · " + the new sense,
  under "__broaden__";
- do not invent etymologies, citations, Coptic forms, or references to scholars; if unsure of a sense, say "(?)".
Check the file parses and covers every missing lemma, then report briefly.
