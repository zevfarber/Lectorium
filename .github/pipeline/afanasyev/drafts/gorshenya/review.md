# Review: gorshenya (Горшеня, tale 48, 68 units)

Adversarial review, two passes, 2026-12-09. Read: runbook.md §2, conventions.md (incl. house renderings), source/gorshenya.txt,
emend.json (no entry for this tale), mt-overrides.json, afa_lib.py, validate_afanasyev.py, QUESTIONS.md, drafts/gorshenya/units.json
and mt-add.json. Edits by script (/tmp/rv-gor/fix1.py, fix2.py); `t` asserted unchanged and the units' `t` joined is identical to
the `afa_lib.emended` blocks joined. Both footnotes (title → unit 0; шаберъ → unit 15) are given, naming Afanasyev. No published
translation was opened or recalled; nothing in `l`/`i` arrived as a remembered sentence. Nothing bowdlerized (none needed).

## Changes to units.json

| Unit | Field | Severity | Finding | Done |
|---|---|---|---|---|
| 67 | n | major | Unsourced identification of the collector ("Pyotr Mikhailovich Yazykov, a Simbirsk landowner and brother of the poet Nikolai Yazykov, who gathered songs and tales"): nothing in the book or the folder sources it; QUESTIONS.md (Kharitonov precedent, repka/kurochka reviews) says cut | Cut; replaced by what the book shows: initials and surname only, the only tale under his name in this scan (Parts IV–V, checked in the OCR as a finding aid). Also "today the Ulyanovsk region" → "its chief town, Simbirsk, is today's Ulyanovsk" (the province ≠ the modern region); Головино hedged "most likely" (Головина could be the genitive of Головин) |
| 15 | n | major | "the teller hammers the same word five times over": the line has six forms (худо ×3, худой ×2, худая) | "six times over (худо, худой, худая)" |
| 51 | l, i, n | major | «въ спорѣ дѣло»: `i` "a wager is a wager" contradicted its own note ("most likely ‘it is all by the bargain’"); no wager is made in the tale, only terms argued out (сладили) | `l` "in dispute the-matter" (the basic sense of споръ); `i` "a bargain is a bargain"; note: споръ ‘dispute, argument; wager’, most likely "all by what they argued out"; the alternative (споръ ‘success, good speed’) and the stray mark kept |
| 6 | n | major | Proverb explained as fact ("is turning things over"), and "the tale bears it out: later the potter sings while a boyar pulls his cart" — that does not bear out a saying about dozing | Hedged "Its sense is probably …, may be turning things over"; ending: "the dozing potter does turn out the sharpest man in the tale" |
| 11 | i | major | "no frost can blight my crop": the potter's point is that he has no crop | "and the frost can do me no harm" |
| 17 | n | minor | «какъ будетъ съ дѣтьми жить»: one reading given as "most likely" with an invented subject | Kept the reading (как = ‘once, when’; she lives with the children), said the clause has no subject, added "‘Once I (or one) can live with the children’ is also possible; the text does not settle it" |
| 35 | l, n | minor | «Богъ за товаромъ»: `l` "behind the-wares" against the note's "at the wares"; the greeting's sense asserted flatly | `l` "God (be) at the-wares"; note: за + instr. as in за работой, "evidently a greeting … as Богъ въ помощь is said to a man at work; the potter's answer shows he takes it as one" |
| 36 | n | minor | "The standard answer to a greeting": unsourced "standard" | "A polite answer" |
| 49 | n | minor | «што ни жадала»: the noun reading lacked its reason | Added: as a verb (past of жадать) жадала would be feminine and could not be said of the boyar, hence the noun (‘greedy one’). Hedge ("doubtful phrase", "most likely") kept |
| 27 | n | minor | ли gloss "do you give much time?": дашь is perfective future | "will you give much time?" (дашь is perfective, so future) |
| 5 | i | minor | "Taking a nap, were you?" is progressive; вздремалъ is perfective past ‘dozed off’, and the potter's reply in `i` is "I dozed off" | "Dozed off, did you?" |
| 1 | n | minor | Иванъ Васильевичъ = Ivan IV stated as fact (Ivan III was also Vasilyevich) | "in folk tales the tsar of this name is Ivan IV" |
| 4 | n | minor | смиреньемъ called "the folk form": -ьемъ was common in the literary language of the time too | "a spoken variant …; common in the period, not only in folk speech" |
| 9 | n | minor | середовой "with the folk adjective ending -ой": unverified (the word may be end-stressed, where -ой is the standard ending) | Claim cut |
| 19 | n | minor | Riddle explanation given flat; правѝльному called "a folk stress" | "So, most likely: …"; "a stress of the teller's speech or the time" |
| 32 | n | minor | «въ дому» "домъ has the special locative ending -у": the standard locative is въ домѣ | "an old and folk locative in -у (standard въ домѣ)" |
| 39 | n | minor | возмешь "the folk spelling … shown so in the modern line": the modern line now shows возмёшь (see mt below) | "a spelling of возьмёшь without the soft sign, said the same; the modern line keeps the print's letters and adds only ё (возмёшь)" |
| 44 | n | minor | Speaker and addressee of «— Ты для меня, а я для тебя.» asserted; the print gives only a dash | "in the potter's voice (the dash): said to the boyar …, or perhaps to himself, with the tsar in mind" |
| 59 | n | minor | Task: explain чемъ | "the prepositional of что after на, modern чём; not чѣмъ ‘than; with what’, which the old spelling writes with ѣ" |
| 61 | n | minor | строевая одежда = "robes of rank" asserted | "probably …; it may simply mean his best clothes" (`i` "robes of rank" kept) |
| 18 | n | trivial | мозголовъ etymology asserted | "apparently a folk coinage" |
| 55 | n | trivial | поднялъ: object supplied as fact | "most likely he lifted his song" |
| 56 | n | trivial | услыхалъ "the folk услышалъ": услыхать is ordinary colloquial | "услыхать, a common spoken twin of услышать" |
| 50 | n | trivial | "accusative (себя)": себя is the same in both cases | "(себя, the same in form)" |
| 2 | l | trivial | по дорогѣ "on the road" | "along the-road" |
| 6 | l | trivial | "not fear him" (imperative) | "don't fear him" |
| 8 | l | trivial | давно with the present glossed "long-ago" | "long" |

## mt-add.json

- **Dropped as already global with the same value** (one override serves every tale): все→всё, чемъ→чём, поетъ, придетъ, привезъ,
  повезъ, везетъ. On the brief's worry: both global entries are right everywhere, not only here. In the old spelling ‘than / with
  what’ is чѣмъ (with ѣ) and plural ‘all’ is всѣ, so printed чемъ is always the prepositional чём and printed все always всё. In this
  tale все occurs three times (unit 17 «все съ тобой» ‘always’, 33 «все глиняная» ‘all of it’, 47 «все много» ‘still’): всё in each;
  чемъ once (59): на чём. The plural «всѣ деньги» (49) has ѣ and goes to все by rule.
- **возмешь**: drafter's возьмёшь (adds ь) changed to **возмёшь**. Adding a letter is a spelling normalisation beyond the ё rule, and
  the global file already has возметъ→возмёт (no ь); the two are said the same, so the voice is unaffected. Kept consistent.
- Kept (right, not global): бьетъ→бьёт, все-таки→всё-таки, уйдешь→уйдёшь, перышки→пёрышки, на-голо→наголо.
- Checked every token's `mt` through `afa_lib.modern`: nothing else needs ё or a fix. Folk forms stay (што, нечево, худова, едакихъ,
  середовой, царской, глиняны, полну, выбѣгъ, скидай, услыхалъ, правѝльному → прави́льному).

## Drafter's doubts, settled

- **P. M. Yazykov**: "brother of the poet" cut (above). Not "plainly safe" under the QUESTIONS.md rule: nothing in the folder sources it.
- **«што ни жадала»**: kept as a hedged noun reading with its reason (unit 49); `i` "greedy-guts" kept.
- **«въ спорѣ дѣло»**: settled as above (unit 51), alternative kept in the note.
- **«какъ будетъ съ дѣтьми жить»**: hedged, two readings (unit 17).
- **«Богъ за товаромъ»**: greeting to a trader, hedged "evidently" (unit 35).

## Findings refused

- глиняны (23) and полну (40) called "short form": right. The old short adjective was declined and used as an epithet in folk speech
  (полну чашу); both notes kept.
- «полно» (41) stressed по́лно: right; kept.
- Riddle explanations (19, 20, 60, 65, 66): plain and consistent with each other; kept with the added hedge in 19.
- `sayNames` includes шабер, шабра, мозголов (not names): harmless (audio_qc only forgives them); kept.
- `about`, `title`, `titleEn`: right; no house rendering applies in this tale beyond those already used (none of the listed epithets
  or formulas occur). No new house rendering proposed.
- The Moskvityanin "a Moscow monthly journal" (unit 0): right for 1843; kept.

## Second pass

Re-read every `l`, `i`, `n` against the Russian after the first edits. One fix: the comparison greeting written «Богъ на помочь»
changed to the usual «Богъ въ помощь» (unit 35). Footnotes, `t` tiling and token identity re-checked: unchanged and complete.
Not built or validated (out of the reviewer's brief).

## Pass 2 — glossary
Checked all 144 new entries and 7 broadens against every occurrence in the four tales of this batch; merge simulated 1→4 (volk, volk-duren, gorshenya, foma-i-yerema) onto the published glossary (no redefinition, broadens chain, every token covered, all ≤260). Edited by script (backup /tmp/gc7/gorshenya.gloss.json):
- отдать dropped: volk (built first) defines it, and a different text here would be refused as a redefinition; volk’s ‘give up, hand over’ covers «а двѣ отдать».
- Vocative uses covered: горшеня, осударь, великій, бояринъ, ямщикъ now "nom./voc." (ямщикъ’s "here in address" cut).
- Lemmas/stress: едакихъ → э́дакий (folk spelling едакий); на-голо → наголо́ (‘bare, to the skin’; на́голо is ‘drawn’, of swords); Головино settled as Голови́но, gen. Голови́на, still "most likely a village name" as the note hedges; шабёр, повиня́т (повини́ть, impersonal 3rd pl.) kept.
- Passage-bound wording cut: прилетятъ, гуси (riddle reading belongs in the note), п, м (now general: the letter as an initial); съѣздилъ quote spelled as printed.
- Published entries near the limit, left as they are; uses here they do not cover (the build does not require it): «Богъ за товаромъ» (за + instr. ‘at, busy with’, unit 35); «на себѣ» (prep. ‘on oneself’, unit 49).
