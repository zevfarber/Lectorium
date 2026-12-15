# two-brothers-06 — review

## Pass 1

Scope: units.json (via spec_a.py / spec_b.py / gen.py), drafter-notes.md, against packet.md (Moldenke 1898), conventions,
known-lemmas.json and published parts 01–05. gloss.json not reviewed (pass 2). Changes made in the specs; gen.py re-run
(49 units, 451 words, 1486 signs, sign sequence matches); drycheck.py: OK, no non-glossary errors.

Checked and found sound: every sign's role/tr against its reading (house codings of qnw, ḥn, wnwt, sḫrw, ḥrr, hꜣyt, ṯbw,
ḥqt, nꜣ, tꜣ N16, pꜣ-rꜥ-ḥr-ꜣḫty, sp-sn match parts 01–05); all 60-odd "as at line N" cross-references in the notes
(each verified against the published parts); Moldenke remarks quoted in notes (ent "carelessness", [Ȧ]npu oversight,
ḥûaut "perhaps identical", šrit "only in this phrase", râu's stick "from the preceding word", en "introduces the subject")
traced to the glossary-reader notes; renderings (Pharaoh / per-aa, Pre-Harakhti, Anubis, Bata, Valley of the Cedar,
"life, prosperity, health", r iqr sp-sn as "to excellence · twice" in l, passive sḏm·f shown bare in l as part 05 l. 81).
Grammar labels checked: wn·in / wn·in·tw / ꜥḥꜥ·n chains, iw + subject + ḥr + infinitive, iw·tw impersonal, Third Future
after nty without r, bw + sḏm·f past negative, conjunctive mtw·tw, imi + sḏm·f, rdi + sḏm·f, i.šmt participle, i.ḏd
relative form, pronominal object before nominal subject (ḫdb sn Bꜣtꜣ). Nothing bowdlerised (mw "fluid … the seed" kept)
or sensationalised.

### Changes
- U43 (w409) · morph · minor · wꜥ n ṯbw: the n of the indefinite wꜥ n was given lemma n (preposition 'to'); parts 02–05
  give it ny (genitive) everywhere · removed the N_TO override in spec_b, so it takes ny from COMMON.
- U31 (w304) · say · minor · mrwt·st said `meruset`, dropping the t of mrwt · `merutset`.
- U4 (w47) · n · minor · the note said "bn + sḏm·f is the negative 'they do not know'"; the house glossary (nn) and Late
  Egyptian use bn + sḏm·f mainly as the negative future, so the label was misleading · reworded: with rḫ the negated
  sḏm·f means 'they do not know'; elsewhere bn + sḏm·f is mostly the negative future.
- U28 (w272) · i · minor · "had been put into her hand" turned the narrative iw ḥr dit (sequential past) into a
  pluperfect · "were put into her hand".
- U6 (w74) · i · minor · "the quarrels" dropped the doubt that l and the note keep on ḫrꜣwt (and U1, U3 mark it) ·
  "the quarrelling (?)".
- U6 (w76–77) · i · style · "day after day" for m-mnt, rendered "every day" in U3 · "every day".
- U10 (w106–108) · i · style · "beyond measure", a stock idiom; the house renders r iqr sp-sn "very much (indeed)"
  (part 05) · "very sweet indeed".

### Drafter's doubts — settled or left marked doubtful
- w17 / w308 iw·tw + A40 as "one" = the king: accepted; notes give Moldenke's "his majesty was".
- w18 / w42 / w74 ḫrꜣwt "quarrel (?)": accepted, doubtful in l / i (now also U6 i).
- w68 / w427 ḥwꜣwt as one word ("sick (?)" / "stench"): accepted; Moldenke himself suggests it.
- w75 m-di·f with unsounded X1 Z7: accepted (Moldenke dutuf noted).
- w78–81 wn·in ḥr smn n·f with no subject, n·f reflexive: accepted as the likeliest reading; Moldenke's view in the note.
- w86 ḫꜣst "desert ground (?)": accepted, doubtful in l / i.
- w98 hꜣy·ṯi read with ·tw "one": left doubtful. The published parts give the same ending lemma ·ti (stative) in
  nfr·ṯi (l. 13) and wꜥ·ṯi (l. 80); a stative ("it having gone down") is the other possibility. Note says not sure. Owner.
- w103 gm as passive sḏm·f: accepted (as ḫdb, part 05 l. 81); the alternative is in the note.
- w141 ns = ny-sw, w143 šri + B1 "daughter": accepted. l keeps "child", i "daughter"; refused to change l (the
  classifier, not a separate sign, gives the sex).
- w157 nḏ ḥr·k "greeting (?)": left doubtful, marked in l / i. Owner.
- w184 ḥnꜥ with no suffix: accepted; the note says the sense wants "with him".
- w199 n·n "to us": accepted.
- w228 bw iit, past negative: accepted (bw sḏm·f negates the past sḏm·f).
- w238 split ḫdb | sn: accepted (dependent-pronoun object before the noun subject, as gm sw ky l. 88).
- w264 nt before ṯnt-ḥtr kept as genitive: left doubtful, Moldenke's "carelessness" in the note. Owner.
- w269 iw·st before st-ḥmt: left doubtful in l and note.
- w272 iw ḥr dit with no subject, impersonal: accepted.
- w276 sꜥb "ornaments (?)": Moldenke only; doubtful in l / i.
- w283 / w290 tꜣ st-ḥmt and irm·st: accepted.
- w312–313 šps ꜥꜣt "Great Noble Lady": accepted.
- w328 ḏd·i → ḏd, w364 ḥꜣty·i → ḥꜣty, w388 npw → Inpw: misprint rule applied correctly (signs kept, note opens
  "The papyrus writes …").
- w339 sḥkḥk·f read sksk·f "destroy it (?)": left doubtful. Owner.
- w348 ḥmt "copper", w432 ḥꜥw "weapons (?)", w435 ṯwy (lemma ṯbwt), w443 rꜣ-ꜥ: accepted; ḥmt and ḥꜥw need broadenings in
  gloss.json (pass 2).
- w261 / w345 mšꜥ written A12 A1 only: accepted, reading-not-sure in the note.

### Refused findings
- U10 l "found" for a passive sḏm·f: kept; part 05 l. 81 shows the passive bare in l ("killed") and the note explains.
- w322 sḫrw with Z7 unsounded although the reading has w: kept; identical to published part 05 l. 79.
- w203 ḥn W24 tr n against qnw's W24 tr nw: kept; each matches its published precedent (part 02 l. 20, l. 23).
