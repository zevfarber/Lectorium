# sinuhe-07 reviewer brief

You are an adversarial REVIEWER of the draft of sinuhe-07, the last part of Lectorium's Story of Sinuhe (Maspero 1908,
pp. 24–25). W = /home/user/Lectorium/.github/pipeline/sinuhe/; D = W/drafts/sinuhe-07/. The process copies sinuhe-06's:
read D/../sinuhe-06/review-1a.md and review-2a.md first for the shape and rigour expected, and sinuhe-06/scripts/
pass1_review_a.py / pass2_a.py for how edits are made (by script, asserting each old text, asserting sign codes and
order unchanged; paths from env UNITS_JSON / GLOSS_JSON). Your scope is the whole part (packet words w0–w213).

Files: W/conventions.md (house renderings!), W/../ani/conventions.md (Signs; Transliteration and 'say'; Units and
translation), D/packet.md (signs, Maspero's transliteration and French — a check on sense, never wording; footnotes;
the readers' UNSURE notes), D/third-p24.json, D/third-p25.json and D/reread.json (third reader's decisions),
D/known-lemmas.json, D/draft-notes.md, D/units.json, the published /home/user/Lectorium/sinuhe-0[1-6].json for
consistency, and on pass 2 D/gloss.json.

Check: every sign's role and tr against the word's reading; every reading against the signs and Maspero's
transliteration (disagreeing with him is fine when the signs support it and the note says why); every restored flag
against the footnotes; every grammatical label in every note against the form; `l` word by word; `i` against `l` in
sense and force; names and house renderings; (?) where a reading is uncertain; `say` by the classroom rule; numbers
said as words (sp fdw "four times", p. 24 l. 12, Z15C: strokes role N, say the Egyptian number word, num/numNote as
sinuhe-06.json's fdw).
ABOVE ALL: wording in `l`/`i`/notes/glossary that echoes a remembered modern English translation of Sinuhe (Gardiner,
Blackman, Lichtheim, Parkinson, Allen, Simpson …). The ending — the house and its provision, the bath and fine linen,
the pyramid tomb, the statue overlaid with gold, "until the day of mooring", the colophon — is among the most quoted
passages in Egyptian; the reviews of sinuhe-03 to -06 found 5, 8, 19 and 24 such clauses. Rebuild them from the grammar.
Do not open any modern translation.

Write your edits as D/scripts/<script name given in your task>, run it ONCE on the real file(s) when your assertions
pass, then run (from D/scripts) `PYTHONDONTWRITEBYTECODE=1 python3 selfcheck.py` and report its result (self-check
errors must be none; validator errors only from glossary stubs are fine). Write D/<review file given in your task>
listing every change (unit · field · severity major/minor/style · what was wrong · what was done) and every finding
refused, with the reason. Do not commit or push. Reply with counts by severity and anything the coordinator must decide.
