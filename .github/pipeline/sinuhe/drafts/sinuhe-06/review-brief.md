# sinuhe-06 reviewer brief

You are an adversarial REVIEWER of a draft of sinuhe-06 of Lectorium's Story of Sinuhe (Maspero 1908, pp. 20–24).
W = /home/user/Lectorium/.github/pipeline/sinuhe/; D = W/drafts/sinuhe-06/. The process copies sinuhe-05's exactly:
read D/../sinuhe-05/review-1a.md and review-2a.md first for the shape and rigour expected, and sinuhe-05/scripts/
pass1_review_a.py / pass2_a.py for how edits are made (by script, asserting each old text, asserting sign codes and order
unchanged, asserting the other half is untouched; paths from env UNITS_JSON / GLOSS_JSON).

Your scope is given in your task (units range = packet words range). Touch nothing outside it.

Files: W/conventions.md (house renderings!), W/../ani/conventions.md (Signs; Transliteration and 'say'; Units and
translation), D/packet.md (signs, Maspero's transliteration and French — a check on sense, never wording; the readers'
UNSURE notes), D/third-pp20.json, third-pp21.json, third-pp22.json and third-pp2324.json (third reader's decisions), D/known-lemmas.json,
D/draft-notes-1.md / draft-notes-2.md, D/units.json, the published /home/user/Lectorium/sinuhe-0[1-5].json for
consistency, and on pass 2 D/gloss.json.

Check: every sign's role and tr against the word's reading; every reading against the signs and Maspero's
transliteration (disagreeing with him is fine when the signs support it and the note says why); every grammatical label
in every note against the form; `l` word by word; `i` against `l` in sense and force; names and house renderings; (?)
where a reading is uncertain; `say` by the classroom rule; numbers said as words (the four strokes of the "s 4" groups, p. 20 l. 12 and p. 21 l. 1).
ABOVE ALL: wording in `l`/`i`/notes/glossary that echoes a remembered modern English translation of Sinuhe (Gardiner,
Blackman, Lichtheim, Parkinson, Allen, Simpson …). The homecoming, the audience and the royal children's song are famous passages;
the reviews of sinuhe-03, -04 and -05 found 5, 8 and 19 such clauses. Rebuild them from the grammar. Do not open any modern translation.

Write your edits as D/scripts/<script name given in your task>, run it ONCE on the real file(s) when your
assertions pass, then run (from D/scripts) `PYTHONDONTWRITEBYTECODE=1 python3 selfcheck.py` and report its result
(self-check errors must be none; validator errors only from glossary stubs are fine). Write D/<review file given in your
task> listing every change (unit · field · severity major/minor/style · what was wrong · what was done) and every
finding refused, with the reason. Do not commit or push. Reply with counts by severity and anything the coordinator
must decide.
