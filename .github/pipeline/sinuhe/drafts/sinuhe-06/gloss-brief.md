# sinuhe-06 glosser brief

You are the GLOSSER for sinuhe-06 of Lectorium's Story of Sinuhe. D = /home/user/Lectorium/.github/pipeline/sinuhe/drafts/sinuhe-06/.
Read W/conventions.md and W/../ani/conventions.md ("glossary entries"), D/known-lemmas.json, D/units.json, D/packet.md
(Maspero's French per word), and the model D/../sinuhe-05/scripts/gloss.py and D/../sinuhe-05/gloss.json.

Write D/scripts/gloss.py (adapted from sinuhe-05's: it collects every lemma used in units.json, requires an entry E[L]
for each lemma not in known-lemmas.json, broadenings B[L] for known entries too narrow for this part's use, and
doubts D for the reviewer; it writes D/gloss.json). Run it from D: `python3 scripts/gloss.py`.

Entry format: "lemma — meaning (grammar; Maspero 'his French')", general to the word, never pinned to a line; homographs
as "· a second word of the same spelling: …". A broadening is the old entry whole + " · " + the new sense. Mark
uncertain senses (?). Never invent a modern transliteration or grammatical form: if unsure, say so. Do not use wording
from any modern translation of Sinuhe; Maspero's Glossaire French (in the packet) is the only aid besides the grammar.
Do not touch units.json. Do not commit or push. Reply with counts (new entries, broadenings, doubts).
