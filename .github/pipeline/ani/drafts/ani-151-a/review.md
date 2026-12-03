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

## Pass 2

Checked fresh, without relying on pass 1. Unit numbers are the draft's (U0–U21); word numbers are the draft's (w0–w107).

- **Signs, morph, q (by script):** the concatenated glyph codes of units.json equal the packet's sequence, 351 signs, before and after this pass. Every word's morph covers all of its glyphs exactly once. Every q uses exactly the indices 0…n-1 of its word. Every q matches the packet word by word, apart from the two re-indexed places: the w7 split ḥwn·n·i | (n)·k (`0-1-2:3-4:5` and none) and the sḫr·n join (`0:1-2-3-4`).
- **Rubric and restored:** the flags are exactly the packet's. Rubric is on ḏd in at packet w0–1, w34–35 and w88–89. Restored is on N35 and A1 of sꜣq·n·i, the V31 of ṯbty·k, and the A1 of ꜣny in the IV heading. The notes of U0, U7 and U17 say red. The notes of U3, U5 and U17 say restored.
- **Glyph roles and tr:** every word was checked against its reading and against the published codings by grep over ani-*.json: ꜣst, wsir, ꜣny, nbt-ḥwt (as ani-134), tmw (as ani-017-b), mḥyt (as ani-015-a), nfw (as ani-018-introduction), šrt (as ani-084), ḫftyw·k (as ani-015-a), ẖr, tꜣwy, ḥꜣ / ḥꜣ·k, rr (V10 r + r, as ani-018-b, ani-147), ṯs (as ani-017-c, ani-084), im·sn, int, iw·i, ink, rdi·n·i, di·i, smꜣꜥ-ḫrw, nṯrw, sw. O34 is tr z throughout. Every det has empty tr. Every comp repeats a consonant its sign carries. A written but unread letter keeps `phon` with its tr (G1 in ḫftyw·k, X1 in wd·kwi, G43 in psš·k), as the house does. No change.
- **Readings against signs and Budge:** every departure from Budge is argued in its note: fnḏ, mḥyt singular, ḥꜣty, ṯbty, psš, the ·kwi forms, iḫ, ks, šꜥy and rdwy. One unargued gap was found, nṯrw (see Changes).
- **Grammatical labels:** every label in every note was checked and found sound. They are:
  - sḏm·f of ii, and wn·i after a verb of motion;
  - the sḏm·n·f forms;
  - rdi + sḏm·f;
  - the passive sḏm·f, written like the active;
  - the statives ḫr, ks, wsr·tw, psš·kwi and wd·kwi, with 2nd person ·tw;
  - the feminine participle prt agreeing with mḥyt;
  - the infinitives nis·k, smꜣꜥ-ḫrw, ḫsf and wdt (wdt is the 3ae-inf. infinitive in t);
  - dependent pronoun before noun subject;
  - n sḏm·f as the past negation (house rule);
  - ink + iw·i + sḏm·f.
- **l and i:** `l` was checked word by word, and `i` against `l` for sense and force. Supplied words are in parentheses. The emendations are translated as read, as the misprints rule asks. No change was needed.
- **Budge and modern wording:** `l` and `i` have none. The about, though, had Budge's "the valley of the tomb" (see Changes).
- **Unsupported claims:** the about and every note were read for claims that neither the text nor the packet supports. Pass 1's two items (the about's "around the mummy" and U0's "beside their figures") are fixed here. Three more of the same kind were found: the bier in U8, the "valley of the tombs" and "the dark" in U14, and the sand on the tomb floor in U15.
- **Names, say, house renderings:** Isis, Osiris, Nephthys, Ani, Nut, Ptah and Atum are as published. The say forms match the published forms where a precedent exists: iieni, redieni, dii, inek, iui, imsen, tawy, khefetyuek, sekheren, reduy, inet, ha, hak, Atum, mehyt, nefu, sheret(y). "Said by N" is used for ḏd in N. iw·i is "(iw)-I" in `l`, Wsir N is "the-Osiris · N", and "true of voice" is used throughout.
- **Gloss:** every entry in gloss.json was checked against the text, the grammar and the format of known-lemmas.json. Both __broaden__ values begin with the old entry copied whole (checked by script), followed by " · ". Every lemma in units.json is either in known-lemmas.json or in gloss.json. Only tkꜣ and šꜥy are new.

### Changes — units

- **about · about · minor:** "the guardians who stand around the mummy" described a scene that the text and the packet do not give. "from the valley of the tomb" was Budge's English. Done: "gods and other guardians of the dead each speak a few lines of protection to him", and "a flame that drives the enemy back from the valley".
- **U0 · n · minor:** "short speeches … are written beside their figures around the mummy" made a claim about the vignette that the packet does not support. Done: "it is made of short speeches by the gods and other guardians of the dead, each a promise of protection."
- **U6 (w34 nṯrw) · n · minor:** the reading is the plural "the gods", but the signs are the flag, the god and one stroke (Z1). The plural is not written, and the note did not say where it comes from. Done: the note says no plural strokes are written (one reader saw Z3) and that the plural is taken from the sense, with Budge (neteru).
- **U8 · n · minor:** "goes about the bier as a mourner and a guard" brought in a bier that the text does not mention. Done: "mourns her brother and guards him."
- **U15 · n · minor:** "Sand was strewn on the floor of the tomb." is a claim that neither the text nor the packet supports. Done: the sentence is struck. The note now ends on the doubt.
- **U14 · n · style:** "the desert valley of the tombs" was close to Budge's phrase and added a claim. Done: "int 'valley, wadi' (Budge: …)". "The flame keeps the dark and its dangers away" was also unsupported. Done: "The flame guards the dead by driving his enemy back."

No sign, role, tr, q, morph, reading, say, `l` or `i` was changed. The sign sequence was re-verified after the edits: 351, identical.

### Changes — gloss

- **tkꜣ · entry · minor:** "written with t and a brazier sign … the ꜣ may be unwritten" described this part's spelling, and it left out the k. Done: "tkꜣ — flame, torch (noun m.; with the brazier as classifier; Budge: teka)".
- **šꜥy · entry · minor:** "written with š, the two strokes y, the arm ꜥ and three grains" spelled out this occurrence. Done: "šꜥy — sand (noun; with grains of sand as classifier; Budge: śāi)".
- **__broaden__ ḥwn · new sense · minor:** the new sense had three faults. It quoted this part's form ("ḥwn·n·i 'I have fanned'"). It used Budge's "waft" as a house meaning. It joined a homograph with "also", although "fan" is not the noun "youth" or the verb "be young". Done: the old entry is kept whole, followed by " · a second word of the same spelling: to fan (?) (verb; written with the wing as classifier, from which the sense is guessed; Budge: ḥun)".
- **__broaden__ ḥꜣty · new sense · minor:** the new sense quoted a coined form "(ḥty)" and did not mark the reading as doubtful. Done: the old entry is kept whole, followed by " · also written phonetically, without the ꜣ, with the lungs and windpipe (F36) as classifier (a doubtful reading; Budge: ḥeti, 'lungs')".

### Rulings on findings refused

- **U7 "Said by Nephthys (to) the Osiris Ani":** I considered translating what stands, as U17 does. Refused: the speech's "my brother Osiris" fixes the speaker, the note gives the construction as doubtful, and pass 1's ruling holds.
- **say `ii-i` for ii·i:** the hyphen has no published precedent, and nothing contradicts it either. A plain `iii` would be unreadable. Kept.
- **n + stative (n psš·kwi, n wd·kwi):** both are kept as the drafter and pass 1 read them, marked doubtful in `l` / `i`. The construction is unusual, but nothing in the signs gives a better reading. No note added.
- **U4 "one of the company of Osiris", U10 "the authority of a king", U3 and U19 Seth myth:** these are background sentences of the kind the conventions allow ("the religious background in a sentence"), and they do not claim anything about this plate. Kept.
- **D1 "back of a head" in U8:** this is the published wording (Spells 17 and 22). Kept.
- **ḥꜣty broaden dropped entirely?** Considered, since pass 1 found the entry adequate. Refused: the known entry says "written with the forepart of a lion", which this writing contradicts, so a spelling note is needed. It is kept, made general and marked doubtful.

Counts (pass 2): units — major 0, minor 5, style 1; gloss — major 0, minor 4, style 0.
