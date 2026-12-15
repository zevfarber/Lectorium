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

## Pass 2

Scope: a fresh read of units.json (all 49 units, 451 words: signs/roles/tr, readings, grammar labels, l, i, n, house
renderings against parts 01–05; line references checked against the worklist's per-word lines) and a full check of
gloss.json. Script check: every morph lemma not in known-lemmas.json has an entry (23 new lemmas, none missing, none
extra); every __broaden__ key is a known lemma and each starts with the old entry whole. units.json unchanged (no spec
edit, gen.py not re-run). drycheck.py: OK, 0 errors (0 missing-glossary).

### Changes (gloss.json)
- gloss · ḫpr (__broaden__) · major · the added sense "narrative wn·in + subject + ḥr + infinitive with ḫpr, 'it came
  about that'" is invented: in U0 ḫpr m is "the scent came to be in (the clothes)", in U3 ḫpr takes an infinitive
  (ḫrꜣwt) · rewritten: "also ḫpr m, to come to be in, get into … · also with an infinitive after it, to come to (doing)
  (?) (iw·tw ḥr ḫpr ḫrꜣwt …)".
- gloss · ḫrꜣ (__broaden__) · minor · ḫrꜣwt labelled "(noun)"; the notes (U1, U3, U6) read it as the infinitive, used
  as a noun only in U6 · "also ḫrꜣwt, quarrelling, a quarrel (?) (the infinitive, also used as a noun)".
- gloss · ḥmt (__broaden__) · minor · "copper, bronze (tools) (noun)" was appended to the 'female servant' sense, so it
  read as a further sense of that word; house style marks a homonym · "a further word of the same spelling: copper,
  bronze; tools of copper (noun; written with the ingot sign)".
- gloss · ḥꜥw (__broaden__) · minor · "weapons" given as a sense of ḥꜥw 'body' with "the same spelling", but U47's note
  says the wood classifier marks another word · "a second word of the same letters: weapons, gear (?) (noun m.; written
  with the wood sign)".
- gloss · šri (__broaden__) · minor · "daughter (šrit; noun f.)" implied the text writes šrit; it writes šri + the
  seated woman (U14) · "also, with the woman as classifier, girl, daughter (noun f.; properly šrit)".
- gloss · m-irm (__broaden__) · minor · "irm alone (written without the m)" was wrong: irm itself ends in m (G20); what
  is missing is the m- in front · "also irm alone, 'with' (without the m- in front)".
- gloss · nḏ · minor · labelled "(verb)" while giving a noun sense; "ask after the face" (the note's literal sense) lost
  · "to ask after, greet (verb); nḏ ḥr, to greet, literally 'ask after the face' …; also used as a noun, a greeting
  (?) (the reading is doubtful)".
- gloss · ·tw (__broaden__, added) · minor · the known entry does not cover the spelling ·ṯi in hꜣy·ṯi (U9, morph ·tw)
  · added "also written ·ṯi, with the rope ṯ and the reed (?) …".
- gloss · tw (__broaden__, added) · style · tw·f 'himself' (U48) not in the entry, which has only tw·k 'yourself' ·
  added "tw·f also 'himself' (reflexive object: fꜣi tw·f …)".
- gloss · mw (__broaden__) · style · "(the water sign, said of the essence of a god)" no grammar, vague · "also the
  fluid of procreation, seed (mw n nṯr nb 'the fluid of every god')".
- gloss · wꜣḥ (__broaden__) · style · "to spare, leave alive (?) (verb)" · "also to leave (someone alive), spare (?)".
- gloss · ḥwꜣ · style · the heart sense of U6 ("sick (?)") missing · added "of the heart, sick, wretched (?)".
- gloss · ṯbwt · style · the lemma is shown under the reading ṯwy · added "also written ṯwy, without the b".

Checked and kept: sty, sgnn, ḥry, mryt, smn, r-ꜥq, sš, wpwty, ḥm, mšꜥ, ṯnt-ḥtr, sꜥb, nhm, mri, dhn, šps, sksk, iꜥi,
irp, ḫꜥw; broadenings m-sꜣ, rḫ, bw. Drafter's other broadening candidates are already covered by the known entries:
ny (ny sw, nt, nw), ky (kti), ꜥn (again), m-di (spelling only), ḫr (carrying), ·st (written s alone, U26).

### Units — no change
Re-checked pass 1's settled points and found no new error. All "as at line N" references in this part agree with the
per-word line numbers (e.g. nbd/ḥbsw at l. 94: line 94 begins at the n before tꜣ nbd).

### Refused findings
- U39 i "on the instant" for m tꜣ wnwt šrit: a little idiomatic, but no house rendering exists and the note gives the
  literal 'in the small hour'; kept (owner may prefer "at once").
- U26 w263 int·s with lemma ·st for a lone s: no ·s lemma exists in the house glossary, and ·st's entry covers the
  feminine suffix; kept.
- gloss m-sꜣ "because of (?)": kept with its "(?)", though l / i give "because of" without one; the sense is
  Moldenke's and the hedge is harmless in a general entry.

### Left for the owner (from pass 1, unchanged)
w98 hꜣy·ṯi (·tw or stative); w157 nḏ ḥr·k; w264 nt before ṯnt-ḥtr; w339 sksk·f.
