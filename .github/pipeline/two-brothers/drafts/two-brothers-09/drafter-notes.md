# Drafter notes — two-brothers-09 (Moldenke ll. 154–188, w0–w565)

Built by `gen.py` from `spec_a.py` (w0–w312) and `spec_b.py` (w313–w565). Signs, q, rubric, approx and restored come from
`source/established/two-brothers-09.json` by script; the final sign-sequence assertion passes (1858 signs). 53 units, 559
drafted words (566 established: 2 lost words, 7 joins, 2 splits).

## For the run
- **Sign glossary:** S37 (w532, w545) and V11 (w255) are not yet in `signs-egyptian.json` (the packet says so). drycheck's only
  non-glossary errors are these three "not in the sign glossary" lines; add the signs with `../run3/signs.py add egyptian …`
  (outside the drafter's folder).
- **Gaps (gaps.json entries to add):**
  1. unit 23 (ln 167, starts w272; lost word w279, l. 168): "Papyrus line 168: about seven groups written in red, which
     Moldenke prints in hieratic and could not read ('impossible to read')".
  2. unit 49 (ln 185, starts w544; lost word w555): "Papyrus verso line 1 (Moldenke's line 185): the owner's name after his
     titles, a hatched stretch about five signs long (Moldenke: 'totally effaced')".
- gen.py now skips established words with `lost: true` (no signs) and asserts that the unit containing one has `gap` and "[…]"
  in `l` and `i`; `gap` is passed into units.json.
- Restored is flagged per word in the established file, so every sign of a restored word carries `restored` (as part 08);
  the notes say which signs Moldenke actually brackets.

## Scenes (`p: true`)
w0 (l. 154, the trees reported) · w49 (l. 156, the king rides out; the tree speaks) · w152 (l. 161, the oath and the felling) ·
w225 (l. 165, the splinter and the conception) · w289 (l. 169, the birth) · w366 (l. 174, crown prince) · w386 (l. 175, king's
death, the trial, Anubis succeeds) · w488 (l. 180, colophon) · w531 (l. 184, owner's titles) · w556 (l. 186, verso memoranda).

## Joins and splits
- Joins: r-ḏd w8+w9, w305+w306; m-ḏd w187+w188; n·st w200+w201; ḥr-sꜣ w371+w372, w391+w392; wḏꜣ + the scribe's ∩∩∩ w474+w475.
- Splits: w510 (D4 N35) → ir | n "made by"; w527 (D4 N35 I9) → ir | n·f "makes for him".

## Slips corrected (reading only, signs untouched)
- w17 ꜥꜣyw written with T21 (wꜥ) for O29: read ꜥꜣyw (Moldenke "uâaiu", by mistake); T21 given tr ꜥꜣ.
- w155 hrw with the hatched disk Aa1 for the sun (and G43 where Moldenke saw an owl): read hrw; Aa1 as det.
- w223 i.ḏd·st with plural strokes: read ·st "she" (Moldenke).
- w230 nn without ḥr-sꜣ and the rushes: read (ḥr-sꜣ) nn (Moldenke).
- w271 šps with a seated god after the woman: read šps (Moldenke).
- w292 qnw with X1 for the roll: read qnw (Moldenke "qennutu"); X1 as det.
- w361 dhd for dhn: read dhn·f (Moldenke); the second D46 given tr n.
- w475 ∩∩∩ after wḏꜣ: the scribe's mistaken classifier (Moldenke: taken from the line before); joined to wḏꜣ, unsounded.
- Not treated as slips (kept, doubt in the note): w489 pw = Q3 Z7 (Moldenke lists "pe", Q3 alone; the high Z7 may belong to
  iw); w266 ꜥq without legs (Moldenke "by a mistake of the scribe"); w172/w339 nfr with a borrowed seated king.

## Doubts I could not settle (one per line)
- w4 tpyt "first-rate" — sense of tpy said of the trees is a guess (Moldenke "chief").
- w20 biꜣyw — group-written plural with ꜥꜣt (fem. sg.) after it; glossary entry biꜣt may need the plural.
- w22 n ḥm·f — "for his majesty" taken as dative; Moldenke genitive.
- w47 wdnw — the noun "offerings" in the verb slot after iw·tw, no ḥr; "made offerings" (?).
- w65 sšd "window" — Moldenke "niche, throne"; V6 approx read šd from his sign list.
- w66 ḫsbdt — X1 read t (extra t on ḫsbḏ).
- w67–w68 mḥ wḏw "filled (with) a wreath (?)" — wḏw rests on Moldenke's utu; mḥ "wear" is his.
- w72 ḫḫ "neck" — w and two strokes taken as unsounded; Moldenke reads a dual.
- w73 mtw·f before ḥr + noun in narrative — conjunctive where iw·f is expected.
- w75 wrrt "chariot" — Z4 unsounded.
- w77 ḏꜥm "electrum" — Moldenke reads usemu "gold-metal"; the Z7 is unsounded.
- w114–w115 the tree speaks with no subject written.
- w121 tꜣ grg "the liar" — Moldenke "wickedness".
- w126 ḫbꜣ·tw r·t "wronged by you" — the whole clause doubtful; G40 left unsounded.
- w128–w139 pꜣ dit i.irt šꜥd n pr-ꜥꜣ — the construction and what was cut (the cedar of l. 142) are inferred; strokes after šꜥd unsounded (Moldenke: maybe a pronoun).
- w140–w141 sḫr st r·i — as part 08 l. 143 (doubtful there too).
- w172 iw·tw nfr m-di·st "the king was pleased with her" (?).
- w189–w202 the dictated oath: i.irt as relative auxiliary; kꜣ·k "so you shall say" (?) closing it.
- w218 ipdw "furniture" (?) — Moldenke "threshold, beams (?)".
- w220 "heeded" for sḏm.
- w239 ꜣbw "workmen" — U23 approx read ꜣb after Moldenke's sign list; the craftsmen's drill sign may be meant.
- w251–w257 ḥr ꜥḥꜥ ptr sw with the subject (ḥmt-nswt tꜣ šps) after it — unusual order.
- w255 V11 half-cartouche before nswt in ḥmt-nswt, unsounded.
- w261 ꜣḏꜣ "splinter" — known only from Moldenke; the first bird read ꜣ.
- w278 iwr — sense "conception" from Moldenke and context.
- w280 iw·tw with the seated woman as classifier.
- w289 wn·in before the time formula and again after it (w295).
- w297/w312 msy — two reeds read y; lemma msi new.
- w320 in tw·f — written as one word with a space in the reading.
- w326 ḫnmmt — reading chosen as ḫnmmt (signs show ḫnmm + strokes).
- w340–w344 ḫpr m rnn·f "set about rearing him" — Moldenke reads renen-f "his name" ("gave the child a name"); doubtful.
- w352 n·f as object of mrwt.
- w356 m tꜣ wnwt "at once" set with the following clause; could close the one before.
- w363 šps after sꜣ-nswt, with a small A1 over n, unsounded.
- w365 kš — X1 unsounded; said "Kush".
- w395 skm·f "he completed (years)".
- w413 wn·in·tw "then one (the new king) said".
- w420–w423 "my great officials of his majesty" — literal.
- w428 ꜥm with strokes: "let (them) know".
- w445–w449 ir ḫrw im·sn "they gave judgement (?)" — Moldenke "pass sentence".
- w476 n ꜥnḫ "from life" (?) — the n may be part of the scribe's slip.
- w484 st·f — second t and the high Z7 unexplained.
- w487 mniwt "mooring" = death, after Moldenke.
- w488 iw (legs only) "come".
- w498 Qꜣgꜣbw — A28 and the Aa28-like sign left unsounded; name reading uncertain.
- w507 Ḥri "Hori", w509 Mr-m-ipt "Meremipet", w512 Innꜣ "Ennana" (O50 unsounded) — readings and English forms uncertain.
- w517/w526 sḫꜣw "book" — Y3 read sḫꜣ.
- w529–w530 iry ḫrꜣwt "companion of quarrelling" = adversary.
- w535/w548 wnmy — R14 approx read wnm (Moldenke's unem); final N35 taken as complement.
- w538/w550 G14 read mr for imy-r.
- w540/w552 sr "great (?)" — Moldenke "oldest"; house sr doubtful.
- w543 Sty-mr-n-Ptḥ — the lens under the hoe (D21 approx) read n; Moldenke has Seti-mer-Ptaḥ without n.
- w560 ḥtp "ḥtp-loaves".
- Numbers said: 2 snwy (w16, w214), 30 mꜥbꜣ (w466), 17 mḏw sfḫ (w558), 50 dyw (w561), 48 ḥmw ḫmnw (w565), all with NUMNOTE.

## New lemmas (41)
dyw, imy-r, innꜣ, ipdw, iwr, kš, mnꜥt, mr-m-ipt, msi, mḏw, mꜥbꜣ, nswt, pr-ḥḏ, pt, pwi, qꜣgꜣbw, rnn, rpꜥt, skm,
sty-mr-n-ptḥ, sšd, sḫꜣw, tpy, wnmy, wrrt, wḏw, ḏḥwty, ḏꜥm, ḥmw, ḥri, ḫbꜣ, ḫmnw, ḫnmmt, ḫrw, ḫsbḏ, ḫw, ḫḫ, ḫꜥ, ṯꜣy (both
"male" and "carry", as in ṯꜣy-ḫw "fan-bearer"), ꜣbw, ꜣḏꜣ.

## Known entries that may need broadening
biꜣt (plural biꜣyw) · wdnw (used of making offerings) · wḏꜣ (the verb "proceed, depart") · iwi (iw pw "it has come", the
colophon) · grg (tꜣ grg "the false one") · ḥtp (a kind of loaf) · kꜣ (kꜣ·k "so you (shall say)") · mni (mniwt "mooring", death).
