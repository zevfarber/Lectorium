# Review 2 — Spell 79 (spec_A.py w0–w115, spec_B.py w116–w196)

Second reviewer pass. I read review-1-79.md and re-checked its 17 changes. All of them stand: the B 0 reading as written, sḫprw as passive, ḥꜣpw st, ir·ṯn, the N35 and W24 complements, the dr·ṯn wish and the say forms. After my edits, `build.py spec_A.py spec_B.py` gives OK (A 15 units / 118 words, because of the ind / ḥr·X splits; B 12 units / 81 words), and `check.py spec_A.py spec_B.py` reports 0 problems. The new lemmas are unchanged: bd, styt, swri, swꜣḏ, ṯḥḥ, ꜣtꜣ.

## Unit changes

Format: unit (spec, index) · field · severity · what was wrong · what was done

1. A 0 (w1, w9), A 6 (w44 n), B 8 (w170), B 10 (w190) · morph · **major** · The genitive n 'of' was given the lemma `n`. That lemma's glossary entry is "not; negates the verb … · the preposition 'to, for'", so the reader's gloss for 'of' would have said "not". The published parts use `ny` for the genitive about 290 times. · The shared constant N in both specs now has morph `ny:0`. The prepositional n in n·ṯn and n·f stays `n`. The A 0 note now calls this n "the genitive".
2. A 1 (w13), A 5 (w36), A 6 (w42), A 7 (w53–54) · words/reading/say/n · minor · The greeting was built as one hyphenated word, `ind-ḥr·k` / `ind-ḥr·tn` / `ind-ḥr·ṯn`. The hyphen is reserved for compound names. Every published part (ani-001-a, ani-015-a/b, ani-017-c) has two words: `ind` and `ḥr·k`. At line 6 Budge himself prints two groups, and the spec had joined them "as in the lines before". · Each greeting is now split into ind (`p:i p:nḏ c:ḏ c:d`, said inedj) and ḥr·k / ḥr·tn / ḥr·ṯn (said herek / herten / hertjen). For line 6 the two established words are used as they are. The notes for A 1, A 5, A 6 and A 7 were reworded to match: A 1 says that Budge's single group is split, and A 7 says that his two groups are kept.
3. A 0 · l/i/n · minor · ḏꜣḏꜣt was rendered "council". The published parts (ani-017-c, ani-018-a/b) render it "tribunal". · l and i now say "tribunal". The note glosses the word as 'tribunal' and describes it as the council of gods that sits in judgement.
4. A 2 (w17) · l/n · minor · The tense did not match: l had "creator", the note had "the participle 'who creates'", and i had "who created". · l is now "who-created". The note now says "the active participle, 'who created'".
5. A 4 · n · minor · The note said "Atum made himself out of nothing". That is not the Egyptian picture: Atum came into being from the primeval waters. · The note now reads "Atum brought himself into being out of the primeval waters".
6. A 7 (w56) · n · minor · Z11 was called "the owl-like sign im". Z11 is two crossed planks, and B 1 describes it correctly. · The note now says "the crossed planks im (Z11)".
7. A 12 (w85), B 0 (w116) · n · minor · M18 was called "the reed-pair ii" / "the double reed ii". M18 is a single reed combined with walking legs. · Both notes now say "the sign ii (M18, a reed with walking legs)".
8. A 10 (w79) · n · minor · The phrase "the reader saw an ear of grain" leaked pipeline language into a note meant for the public reader. · The note now reads "a tall ear-shaped sign coded Aa2 (approximate; it may be an ear of grain)".
9. A 11 · l · minor · The supplied preposition was written "(in)". In this part, parentheses in l mark Egyptian words left untranslated (A 1 "(in)" is the written particle in). Supplied words take square brackets, as in published ani-hymn-to-ra "[see]". · Changed to "[in]".
10. B 4 (w143) · n · minor · The note ruled out reading the seated man as the suffix ·i ("since the subjects follow") without giving the alternative. As ·i, the clause would read "I exult over him", with "goddesses and women see him" as a second clause. · The note now gives that reading, says why the seated man is taken as a classifier, and marks the reading as doubtful.
11. B 8 (w163) · say · minor · The say was `sewri`, which writes w before a consonant. spec_D has `sureni` for the same verb, and published swḏꜣ is `sudja`. · Changed to `suri`.
12. B 4 · n · style · The note contained "(q re-indexed)", which is build jargon. · Removed.
13. A 9 · l · style · l had "powerful-am-I" while i and the note had "mighty". · l is now "mighty-am-I".
14. A 14 · i · style · "…which are not known (?), which are brought into being…" stacked two "which" clauses. · Now reads "…not known (?) and which are brought into being among you."
15. B 5 · l · style · l had "in · the-seat" while i had "on the throne". · l is now "on · the-throne · of-Ra".

## Glossary changes (gloss-fixes-79.json)

1. qbḥ (__broaden__) · **major** · check.py merges BROADEN with dict.update, so spec_D's qbḥ sense ("give cool water") overwrote spec_A's. As a result, gloss.json has no Qebehu / "Cool Waters" place-name sense, which the A 7 word needs. · The full value is now the known entry · D's sense · A's sense.
2. r (__broaden__) · minor · The same collision happened here: spec_D's r·f sense overwrote spec_A's ir·ṯn spelling (reed + mouth). · The full value is now the known entry · D's sense · A's sense.
3. m (__broaden__) · minor · The A 11 note reads im·i as 'against me', but the glossary had no hostile sense for m. · Added "also 'against' (of hostility: im·i 'against me')" to the B 'm' BROADEN, after the existing im sense. The full value is in gloss-fixes.
4. tp (__broaden__) · minor · The new sense was tied to this one line ("tp mšrw … at nightfall") and did not start as a sense. · It is now "also the beginning, the first part of a span of time (with a word of time: tp mšrw 'the head of the evening', nightfall)". The spec_B BROADEN was changed to match.
5. bd (top-level) · minor · The words "offered beside incense and natron" tied the entry to this line. · The entry now reads "a cleansing substance, a kind of natron or salt (?)…", and the spec_A HINT matches.

The other entries were checked and kept as they are: styt, swri, swꜣḏ, ṯḥḥ and ꜣtꜣ (top-level), and sfḫ, bꜣ, nty, šnyt and sṯs (broadens). In all of them the grammar is right, the uncertainty is kept and the meanings are general to the lemma.

## Considered and refused

- **B 0 rḫ ṯn read as written.** I re-examined review 1's change 1. The line-14 parallel makes ḫr·ṯn likely, but rḫ(·kwi) ṯn is good Egyptian and the slip rule needs a reading the sense allows only one way. The note gives both readings. Kept.
- **bd and setjes, both left untranslated in i, in different forms.** A uses the transliteration and B uses the say form. The say form "bed" would read as an English word, so making them the same would confuse the reader. Kept.
- **B 10 ḥꜥꜥwy, read -wy although the signs run Z4 then G43.** Published ani-015-d writes it the same way, so it was kept for consistency.
- **A 12 i "the wrong done against you".** The added "done" is a fair rendering of isft r·ṯn. Kept.
- **The say for sꜥḥ (`seah`).** Published parts vary (sahu, sahef, seah, seahef). Review 1's choice follows ani-147. Kept.
- **The say for ḫꜥ·kwi (`khakwi` against published `khakui`).** Published parts are themselves split: they have both ꜣḫ·kwi `akhkwi` and `khakui`. This spec follows the -kwi of A. Kept.
- **A 6 ꜣtꜣ, the r before n nḥḥ, and the A 1 particle in.** All of these were already marked doubtful, and I have no better reading from the grammar.
- **Pipeline note (not mine to fix).** check.py's `BR.update` makes a later spec's BROADEN of the same lemma silently replace an earlier one. Separately, spec_D's swr·n·i tags O34 as `p:s`, not `z`. That belongs to the C/D reviewer.
