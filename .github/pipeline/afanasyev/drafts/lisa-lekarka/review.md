# Review: lisa-lekarka (2026-12-09, adversarial reviewer, two passes)

Checked: every unit's Russian against `l` word by word (case, aspect, tense, particles), `l` against `i`, every
grammatical claim in the notes, all 10 footnotes (placement per `validate_afanasyev.py`: every one sits in the
first unit with its word and names Afanasyev; quotations checked against `source/lisa-lekarka.txt`), `mt-add.json`,
house renderings against kozma-skorobogatoy-a/-b and conventions.md. `t` untouched (the script asserts it); the
units' tokens still match the source exactly. Edited by script (/tmp/rv-lb/edit.py).

## Changes

### Major
- Dash replies, units 11, 15, 18, 25, 28, 31, 33: `i` kept the print's opening dash («— A long way yet…»). Every
  other tale in the collection (all 27 drafts checked) renders a dash reply in `i` as an English quotation. Now
  “…” (31, 33: “She’s stirring a bit!” says the fox, …).

### Minor
- 0 `l`: «Was-wont-to-be-lived-wont-to-live» was gibberish (conventions: «never gibberish»). Now
  «Used-to-be-used-to-live».
- 0 `n`: «a fuller form of … Жилъ-былъ» and «the -ывать/-ивать verbs mean ‘it happened, now and then, once’»
  were loose. Now: a variant of Жилъ-былъ made from the iterative verbs бывать, живать, whose past gives an
  indefinite ‘once, long ago’.
- 0 `n`: «ѣ (next unit: попелушкѣ)»: unit 1 has no ѣ; попелушкѣ is in unit 2. Now «(below: попелушкѣ, совсѣмъ)».
- 7 `n`: «(на́ небо, на́ небе)» presented на́ небе as the general Russian stress, which it is not (на не́бе). Now
  «as in standard на́ небо, за́ руку; here the print gives it in на̀ небѣ too».
- 36 `n`: «тѣ is the old plural of тотъ (modern те)»: it is the same plural, only spelled differently. Now «the
  plural of тотъ, spelled те since 1918».

### Small
- 7 `l`: «little-stalk» for корешку. Now «little-root», the literal sense (the note says it is the stalk here).
- 18 `i`: «Halfway yet!» could be read as ‘not even halfway yet’. Now “Half the way still!”.
- 27 `l`: «at the feet». Now «into the feet» (въ ноги, as the note says).
- 37 `n` (fn 10, variant 1): «fell to the floor (на земь)». Now «to the ground».

## Checked and found right (no change)
- Footnotes 1–10: quotations verbatim («Ко́чень (кочанъ)», fn 4 whole, «Вар: „послѣднія ступеньки.“» with the
  inner «» given as „“, «покатилась старуха по лѣстницѣ, только костье трещитъ», «по лѣстницѣ», fn 10's
  «тѣмъ и кончилось», «спи, очко, спи!», «спи, очко, спи другое, спи третье! и проч.», «Сличи также съ
  началомъ сказки подъ № 9»); translations right. Fn 7 is marked at «не далече» (unit 21) but the validator puts
  it in the first unit with the word (15, «Далече, старуха!»); the note at 15 says so and 21 points back. Fn 10's
  summary of both variants checked sentence by sentence against the source (one correction above). No. 9 is
  Лиса-плачея, ‘The Fox as Mourner’ (parts.json).
- `mt-add.json`: разшиблась→расшиблась (prefix spelling), костье→костьё, дохлебываетъ→дохлёбывает (ё),
  моетъ-не→моет не (word joining, like ту-же→ту же): all spelling only, right. Every other token's modern form
  checked: no ё or ending missed.
- Grammar notes checked true here: до полу / изъ дому (-у genitive), на полу (locative), до потолку / на потолку
  (folk -у for standard -а / -ѣ), dative + infinitive (6, 11, 25), perfective future for repeated action (8),
  на-…-ся (9), заплачу̀ vs запла́чу (27), старухины (29), short participle оглоданы and the singular neuter
  съѣдено with two subjects (36), отворь (34), прыгъ (35), примельчалось agreeing with костье (22).
- Nothing bowdlerized: the fox eating the old woman, the gnawed bones, all there.

## Refused / left
- 24 `i` «a little fox» for лиска (later «the fox»): kept; it carries the diminutive on first meeting.
- 31 `i` «the rest of», «herself»: small additions that the Russian supports (she had been gnawing; she makes
  the salamata for herself). Kept.
- 8 `i` «a pair of millstones»: жорновцы is plural, and millstones work in pairs. Kept.
- 26 `n` «as if a tag ‘says the fox’ had been meant to follow»: hedged («as if»). Kept.
- Title with a hyphen (parts.json) though the print has a dash: the `about` names the printed form. Kept.

## Decisions
- Бывалъ-живалъ (and живалъ-бывалъ in bukhtan-bukhtanovich): `i` «Once upon a time there lived», kept as a house
  rendering distinct from Жилъ-былъ ‘Once there lived’. It is the plain English formula, not an echo of any
  particular translation.

## Second pass
Re-read every unit after the edits: no new findings; the token check and the footnote-placement check (the
validator's own rule, run on the draft) pass; English quotation marks balance in `i`.

## Pass 2 — glossary
Checked every gloss.json entry against every use of the form in all four tales (lekarka, placheya, bukhtan,
medved), and every published entry the tale uses against its use here. Edited by script (/tmp/gc6/s/edit.py;
backups /tmp/gc6/*.orig). Merge simulated 1→4 onto the published glossary as build_afanasyev.py does: no
redefinition, broadens chain, every token covered, all entries ≤260 and ’ only.
- кочешокъ/кочешка/кочешку: lemma кочешо́к (stress on the suffix, like корешо́к), diminutive of ко́чень/кочан
  (fn 4); dropped the passage-bound «the plant that grows to the sky»; кочешокъ is nom./acc.
- на̀: covered only на̀ небѣ and gave «usually на небе́» (wrong: на не́бе). Now covers на̀ небо and medved's на̀ поле too.
- далече: lemma was далеко́; now дале́че (folk/old form of далеко́).
- разшиблась: lemma now modern расшиби́ться, past расши́блась (the print's раз- noted).
- топоръ: nom./acc. (medved 15 is nominative). кости: nom./acc. pl. (unit 36, medved 45).
- лиска: now covers the address use in bukhtan. попелушка: etymology по́пел (folk пе́пел).
- Broadens: одно reworded with its parse; new: посадилъ ‘plant’ (unit 1) and какъ ‘when, whenever’ + fut. (unit 10);
  какъ is now chained lekarka → bukhtan → medved. курочки broaden moved to lisa-placheya (its only use).
- Accepted: шаньга, саламата, примельчаться, огладывать (folk обгладывать), попелушка (doubts settled as drafted),
  бывалъ-живалъ, all others.
