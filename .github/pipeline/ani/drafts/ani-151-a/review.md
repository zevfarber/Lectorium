# Review — ani-151-a

## Pass 1

Word numbers are the packet's (w0–w107) unless "draft w" is said. The draft splits packet w7 into ḥwn·n·i + (n)·k, so its words run one higher from there on. This pass joins sḫr + n (packet w61–w62), so the draft now has 108 words again.

Checked:
- **Signs.** I checked by script that the concatenated glyph codes equal the packet's sequence: 351 signs, identical before and after this pass. No code or order was changed.
- **q values.** All match the packet word by word. The w7 split is re-indexed correctly: `0-1-2:3-4:5` for ḥwn·n·i, and the lone basket has no q, as every one-sign word in the packet has none. The new join sḫr·n gets `0:1-2-3-4`, from `0:1-2-3` + "—", as sḫr·n in ani-155-156-029b-166.
- **Rubric and restored.** The rubric flags are exactly the packet's: ḏd in at w0–w1, w34–w35 and w88–w89. Each of the three units says in its note that the papyrus writes these words in red. The restored flags are on exactly the bracketed glyphs: N35 and A1 of sꜣq·n·i (w17), the basket of ṯbty·k (w27), and the seated man of ꜣny (w91). Each note says these are Budge's restoration.
- **Glyphs.** Every role and tr was checked against the reading:
  - O34 is tr z throughout, including in ks, ṯs·i, sḫr and the ·sn of im·sn.
  - Every det has empty tr.
  - Each comp repeats a consonant its multiliteral carries: n after wn, r after ẖr / pr / wsr, s after wsr, ꜣ after ḥꜣ, mꜣ and ꜥ around mꜣꜥ, w after ḫrw / sw, t and m around tm, i and n around in, t after nbt-ḥwt, f after ḫsf, and ḥ before the log D32 of ḥpt.
  - Every Z1 is either a det with empty tr or `suff ·i` where it is read as ·i (ii·i, wn·i, iw·i; Z4A in iw·i), as the conventions allow.
  - The codings follow published precedent: ꜣst with Q1 `log ꜣs`; tmw/itm (ani-017-b); nfw; mḥyt; šrt (ani-084); fnḏ with the hand (ani-147-b); smꜣꜥ-ḫrw; wsr with U15 det; rr with V10 (ani-017-f, ani-061); ḥꜣ with D1; ṯs with V13 O34 U39 U15 (identical to ani-017-c); ksi; nis with A26; iḫ with Y1 (ani-078-a); im·sn; int (ani-015-d); ḥtp; mꜣꜥt; wdi with Z9 U15; and the ·kwi codings.
- **Morph.** Every word's morph covers all its glyphs, checked by script after the edits.
- **Lemmas.** Every lemma key was checked against known-lemmas.json:
  - The genitive is not needed in this part. The dative n·k is `n`; mꜥ and im·sn are `m`; irt "deeds" is `ir`, whose entry has irt; ṯbty is `ṯbt`; tmw is `itm`; wsr·tw is `·ti`.
  - Not in known-lemmas.json: `tkꜣ` and `šꜥy`, both expected.
- **say.** The say forms were checked against the conventions and the published parts (Atum, Isis, Nephthys, Osiris, Ani, Nut, Ptah; khefetyuek and fenedjek as published). Two ·kwi forms broke house practice (see Changes).
- **l, i and notes.** `l` was checked word by word and `i` against `l` for sense and force. Every grammatical label in every note was checked:
  - the sḏm·n·f forms;
  - the sḏm·f of ii, wn after a verb of motion, and rdi + sḏm·f;
  - the passive sḏm·f smꜣꜥ-ḫrw·k;
  - the statives ḫr, ks, wsr·tw, psš·(k)wi and wd·kwi;
  - the participle prt;
  - the infinitives nis·k, smꜣꜥ-ḫrw, ḫsf, psš and wdt;
  - iḫ + wish;
  - n sḏm·f as past negation;
  - verb + dependent pronoun + noun subject (precedent ḥpt tw mꜣꜥt, ani-015-a);
  - ink + iw·i.
- **Budge's wording.** No Budge wording is in `l` or `i` ("saith", "triumphant", "thee", "homage", "waft"), and no remembered modern phrasing. One "waft" in a note was not attributed to Budge and is now marked as his.
- **Approximate and UNSURE items.** Each is named in its note: P5, F51, N37, Aa28, N33, A16, D1, V10, A26, U39, W10, Q7, N25, D56, D32, and the dashed Z1. Where the readers disagreed, the note says so: D46 in ḏd, M18, Y1 and U15. The scribal-slip notes open "The papyrus writes X; read Y." (U2, U18, U19). A second slip in the same unit is introduced with "the papyrus writes".
- **Anubis gap.** The note on the unit before the gap (U6) says in one sentence what other papyri have there.

### Changes

- **U13 (w61–w62) · words + note · minor:** The draft kept the n of the sḏm·n·f as a word of its own, lemma `sḏm·n·f`. The house joins sḏm·n + noun subject into one word. The same phrase, sḫr·n ptḥ, is joined in ani-155-156-029b-166 (Spell 166), and that join was a pass-1 fix there. Done: the words are joined as `sḫr·n`, say `sekheren`, q `0:1-2-3-4`, morph sḫr[0–3] + sḏm·n·f[4]. The note now says Budge prints the n apart and that it is joined here as in Spell 166. The sign sequence was re-verified: 351, identical.
- **U7 (II heading) · i + note · minor:** `i` "Said by Nephthys to the Osiris Ani" supplied a "to" that is not written: the papyrus has in, "by". Done: `i` now reads "Said by Nephthys (to) the Osiris Ani, true of voice:", and the note says "to" is supplied in parentheses.
- **U11 · i · minor:** `i` "So may you be true of voice" supplied "you" silently. The note says no subject is written. Done: "So may (you) be true of voice among them."
- **U15 · i · minor:** `i` "drives him back from the feet" supplied "from" silently. The note says no preposition is written. Done: "(from) the feet (?)".
- **U2 · l + i + note · minor:** The note calls the verb ḥwn "fan" doubtful, but `l` and `i` showed no doubt. Done: `l` "have-fanned(?)", `i` "I have fanned (?) breath". The note's "'fan, waft'" put Budge's word in as a gloss of the house's own; it now reads "'fan' (doubtful; Budge: 'waft')". "Lost beside the n of ·n·i just before" was inexact, since the seated man stands between that n and the basket. It now reads "perhaps dropped by the scribe after the n of the sḏm·n·f".
- **U3 · l + note · minor:** `i` marks "breast (?)" but `l` did not. Done: `l` "breast(?)". The note did not say what the two reeds of ḥꜣty·k do, and it did not give the other verb the same signs can write. Done: the note now says the reeds are "the y of the ending, set before the t". It also adds that s-q without ꜣ could be sqꜣ "raise, lift up" (published with A28 as its classifier), and that "gather" is kept, with Budge, because the sign here is not that man. Either reading is doubtful.
- **U14 · note · minor:** ḫsf sw after tkꜣ pn was labelled only as the infinitive. The active participle, "this flame, which drives him back", is just as possible and gives the same English. Done: the note adds it.
- **U18 · l + note · minor:** The note reads psḫ as psš without facing the published verb psḫ "loosen, spread out (the hair)" (ani-017-f, a known lemma), written with the same p-s-ḫ and walking legs. Done: the note now gives that verb and says why it does not fit ("I am not …", "I have not let you be …" ask for "divide"). `l` "divide(?)" now matches `i` "divide (?)".
- **U19 · note · minor:** The emendation psḫ·kwi → psš·k drops two written signs. The note did not say why what stands cannot be translated, which the misprints rule asks for. Done: the note now says rdi takes a sḏm·f with a suffix, not the stative. It also notes that basket + chick could be the old dependent pronoun kw "you" (the drafter's own alternative in U2), which would account for the w. The sense is the same either way. The reading is unchanged (see rulings).
- **U9 · note · minor:** "Isis and Nephthys stand at the two ends of the bier, one at the head and one at the foot" is a claim about the plate that neither the packet nor the text supports. The same kind of claim was struck from the about in the last part's pass 2. Done: "Isis and Nephthys, the two sisters of Osiris, guard the dead together."
- **about · minor:** "Nephthys, who … watches behind him": the text says "I have come to be your protection behind you". Nothing in it says she watches. Done: "and is his protection behind him".
- **U0 · i · style:** "Words spoken by Isis:". Every published ḏd in N heading is "Said by N:", apart from the Spell 125 introduction, and this part's own II and IV headings use "Said by". Done: "Said by Isis:".
- **U7, U16, U17 · l · style:** `l` had "Osiris · Ani", but the house writes "the-Osiris · Ani" for Wsir N. Done in all three.
- **U14, U16, U21 · l · style:** `l` rendered iw·i as "am · I", and in U16 as "(iw) · I". The house writes "(iw)-I" (ani-044 iw·i m iwꜥ: "(iw)-I · as · heir"). Done: "(iw)-I · as · protection · your" in U14 and U21, and "I · (iw)-I · embrace · I" in U16.
- **U10 · i · style:** `i` "bow down" is a plain present. The note and `l` call ks a stative ("are bowed down" / "bowed"). Done: "The Two Lands are bowed down at your call."
- **U12, U20 · l · style:** `i` marks "(?)" but `l` did not. Done: "knit(?)" in U12, and "striking(?)" and "struck(?)" in U20.
- **U19 w98, U20 w105 · say · style:** "peseshkui" and "wedkui" broke house practice for ·kwi (rekhkwi, iikwi, aperkwi, wakwi: w before a vowel stays w). Done: `peseshkwi` and `wedkwi`.

### Drafter's doubts and other findings: rulings

- **w7 split ḥwn·n·i | (n)·k:** Accepted. The note opens with the misprints formula and gives the kw alternative. Budge's own "to thee" agrees. A bare-basket word with the dative n in parentheses follows the house's "(i)" readings (rr·n·(i) in ani-061, dmḏ·n·(i) in ani-023). For the glosser: the known `ḥwn` is "youth; be young", and it needs a `__broaden__` (or a second word) for "to fan (?) (verb; written with the wing H5; Budge: ḥun, 'waft')".
- **w10 fd·k → fnḏ·k:** Accepted. The hand d for ḏ is not a slip: ani-147-b writes fnḏ·f with the hand. The missing n is the slip. The note says both, and Budge marks the word sic.
- **w11 mḥyt singular (Budge meḥit-u):** Accepted. ani-015-a and ani-023-024 write mḥyt with the sail and no plural, so the coil and strokes here are classifier-like repeats of nfw. The note says so and gives Budge's plural.
- **w19 ḥꜣty·k "breast (?)" for Budge's "lungs":** Accepted with the doubt. No word for lungs is spelled ḥ-y-t. ḥꜣty without its ꜣ and with the y set before the t is a possible scribal spelling, and F36 is a classifier of the chest organs. The note says the word is doubtful and gives Budge's "lungs". The reeds' function was added (above).
- **w27 ṯbty·k "two sandals":** Accepted. S33 log + S33 det is a dual writing, and the only lemma the signs give is ṯbt "sandal" (Budge's "feet" is a sense, not a reading). `i` "sandals" is fine.
- **w28 passive sḏm·f smꜣꜥ-ḫrw·k:** Accepted. A causative with a suffix and no object or agent is best read as passive, and that agrees with Budge's letters. The note offers the wish as an alternative.
- **w53 iḫ as the wish particle:** Accepted. It is the house reading (ani-078-a, ani-078-c, ani-124: "So may …"), and the known lemma has no "how!". With no subject written, "(you)" is now in parentheses in `i`.
- **w68–69 no m; "I, this flame, am your protection":** Accepted. Nothing stands before tkꜣ, and apposition to the speaker is the reading that supplies nothing. Budge's "[with]" is named in the note. The W10 code given `phon k` follows house practice for approximate codes (pass-1 ruling on G41 in ani-155-156-029b-166), and the note says the word needs k.
- **w74–77 ḫsf sw šꜥy as verb + object + subject:** Accepted. Dependent pronoun before noun subject is the standard order, and the precedent the note cites (ḥpt tw mꜣꜥt, ani-015-a) exists and matches. The unprepositioned rdwy is flagged as unsettled; "(from)" is now marked as supplied in `i`.
- **w95/97/100 psḫ → psš, w97 psš·(k)wi:** Accepted, with the doubt kept. The note now also deals with the published psḫ "loosen". Reading what stands would mean "I am not loosened; I have not let you be loosened", which makes no sense in a speech of protection and has no support beyond one doubtful passage of Spell 17. The "(k)" in parentheses follows the house's "(i)" for an unwritten letter.
- **w100 di·i psš·k with w + stroke unread:** Accepted, with the kw alternative added to the note (above). I refused to recode G43 and Z1 as det: the house keeps a written but unread letter as `phon` with its tr (ani-042-a and ani-155 rulings). Keeping them under the ·k morph rather than a lemma of their own is the only way to cover them without inventing a lemma.
- **w104 wd·kwi kept as written ("I am not struck"):** Accepted, and this is the right application of the misprints rule. "n + stative" makes sense as it stands and pairs with n psš·kwi, so the text is translated as written, and Budge's "[will I let] … thee" is named. That psš·k is emended in the line before is not an inconsistency: there, rdi forbids the stative.
- **w98 n di·i as the past negation:** Accepted. This is the house rule from Spell 175 (n sḏm·f past, n sḏm·n·f general present). "I have not let" carries it.
- **II and IV headings "said by":** Accepted. U17 keeps "Said by the Osiris Ani" as written and the note gives the doubt. U7 makes Nephthys the speaker: her name stands in the heading, and the speech says "my brother Osiris". The supplied "to" is now in parentheses. The asymmetry between U7 and U17 is justified by the written name in U7.
- **w102 wdt "strike (?)":** Accepted. wdi with Z9 U15 is the house's "put, cast; inflict" (ani-015-a, ani-017-b, ani-023-024), and "strike" is in the note as a sense taken from the classifiers. For the glosser: the `wdi` entry covers it ("inflict"), so no broaden is needed.
- **w31 wsr·tw with U15 det:** Accepted. The packet's decision is the reviewer-own U15, and the published wsr has U15 as det (ani-015-b, ani-044). The note says the readers saw D40.
- **w37 ꜣny with A1 (packet decided A1 over A2):** Accepted. A1 is the packet's decision, and the published parts vary (A1, A2, A51).
- **Refused: giving ḫsf in U14 a participle reading in `l`.** "repelling" serves both the infinitive and the participle. Only the note was changed.
- **Refused: changing U6's "have-been-vindicated".** It is a faithful passive gloss, and `i` "made true of voice" uses the house epithet.
- **Refused: adding an "approximate" mark for P5 at mḥyt.** It is said once, at nfw in the same note, which is enough.
- **Not changed, for pass 2:** the about's "the guardians who stand around the mummy" and the U0 note's "written beside their figures around the mummy" describe the vignette. Conventions say Ani's text includes the words beside the vignette figures, so I let them stand. Pass 2 may tighten them if it wants only what the packet shows.

### Lemmas
- **New (glossary entries needed):** `tkꜣ` (flame, torch; written here without its ꜣ, with the brazier classifier; Budge: teka), `šꜥy` (sand; Budge: śāi).
- **Known but too narrow (__broaden__):** `ḥwn` (to fan (?), with the wing H5; Budge: ḥun, "waft"). `sꜣq`, `psš`, `rd`, `ksi`, `iḫ`, `ṯbt`, `int`, `ḥꜣty` and `wdi` are adequate.

Counts (pass 1): major 0, minor 11, style 7.
