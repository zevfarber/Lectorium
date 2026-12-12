## Pass 2 (units 0–46)

Reviewer pass 2 (a) covers units 0–46 of units.json: packet words w0–w259, Maspero p. 12 l. 1 – p. 13 l. 13. It also covers the 82 glossary keys listed under "A_units_0_46" in pass2-split.json: 55 top-level entries and 27 "__broaden__" entries. Units 47–89 and the B keys belong to the other reviewer, and nothing in them was touched.

Unit numbers here are 0-based, as in units.json and review.md. The "__doubts__" block in gloss.json counts from 1, so its "unit 8" is U7 here and its "unit 61" is U60.

What was checked:
- every word of the 47 units against the packet: signs, roles, tr, reading, Maspero's transliteration and French, and `say` by the classroom rule;
- every grammatical label in the notes;
- `l` word by word, and `i` against `l`;
- house renderings, against conventions.md and the published sinuhe-01–03;
- the (?) marks;
- pass 1's own changes;
- every A-key glossary entry, against each use in the whole of units.json and against the signs.

The edits are made by `scripts/pass2_a.py`, which loads units.json and gloss.json fresh and edits both in place. The script:
- asserts every text it replaces;
- asserts that the sign codes and their order are unchanged;
- asserts that units 47–89 are untouched;
- asserts that every gloss.json key outside the A list is untouched, in the top level, in "__broaden__" and in "__doubts__". The script therefore runs the same before or after the other reviewer's script;
- writes nothing until all of its assertions have passed;
- leaves the "__doubts__" block for the coordinator to delete.

The paths come from the env vars `UNITS_JSON` and `GLOSS_JSON`.

**The script was run once, on scratch copies only. The real files are unchanged** (md5 checked after the run).

On the copies:
- Units 0, 4, 6–10, 15, 17, 19, 28, 35, 38, 41, 45 and 46 changed, and no other unit.
- The glossary entries kꜣt, ngꜣw, nsywt, nḥbt, mniw and ḥb changed, and "__broaden__" lost ẖrt.
- A copy of selfcheck.py pointed at the copy reports:
  - 1971 signs in the units, the packet and the established file alike;
  - no self-check errors;
  - 0 validator errors and 0 warnings;
  - no multi-sense lemma without a morph gloss.
- The real validator was also run in memory with the copied gloss.json (with "__doubts__" left out). It reports:
  - 0 errors and 0 warnings;
  - 258 glossary entries for 258 lemmas;
  - every new lemma has an entry, and every gloss key and broadening is used.

### Pass 1's changes: verified
These were all checked again and upheld:
- **minb / mniw (U23, U32, U36).** One value, *mn*, for the bracketed bar. The (?) marks and Maspero's anebou are in the note.
- **Rebuilt lines.** The `i` lines of U6, U12 and U45, and `l` / `i` of U22, U24, U30, U42 and U44.
- **tr and roles.** S29 is tr s and O34 is tr z throughout. In U0, D36 is a classifier. In U42 the verb is th·n·f.
- **Rekeyings.** U1 is ngꜣw. U24 is spri.
- **The `say` changes.**
- **U9's stative label.**

### The ḫrt / ẖrt question (U7 and U60): decided as one word, key ḫrt
Both places have the same signs: the ring Aa1 (ḫ), r, t and the roll. Maspero has one word, kharouît 'ce qui est sous…, condition, qualités, besoins', and he cites it both for kharouît abouî-f (p. 12 l. 6) and for nazou-kharouît (p. 14 l. 9). So it is one word, and the two places take one key.

The signs decide which key:
- The known ẖrt is written with the sign ẖr (T28) in every published use: sinuhe-03 u28 and Ani ×4.
- The house's lemma for the Aa1 spelling is ḫrt, "condition, state, affairs; what belongs to one" (ani-125-address).
- nḏ ḫrt 'ask after the condition of' (U60) is that word.

Filing Aa1 r t under ẖrt would make the print's ḫ stand for ẖ in a word the house already spells with ḫ. That is not the same as mꜣẖ or sẖkr, where the lemma has only one spelling. **U7 therefore takes ḫrt.** Its reading and `say` (`kheret`) do not change. The other reviewer's U60 already has ḫrt, so no change is needed there.

Consequences:
- U7's morph gloss and note are rewritten (see below).
- The "__broaden__" entry for ẖrt (my key) is no longer used anywhere in the part, so the script deletes it. If ẖrt is still in use when the script runs, the script keeps the entry and prints a warning instead.
- The B entry ḫrt ("condition, state, affairs; what belongs to one …") already covers U7 through "what belongs to one". The other reviewer may add "ḫrt ib 'what belongs to the heart', its wish" as an example, but this is not required.
- The script first asserts that a top-level ḫrt entry exists. If pass 2 (b) has rekeyed U60 to ẖrt and dropped ḫrt, the script stops before writing anything, and the coordinator must reconcile.

### Changes: units

**Major:** none.

**Minor**

- **U7 (ḫrt) · lemma, morph gloss, n.**
  - Wrong: the word was filed under ẖrt (see above).
  - Done:
    - The lemma is now ḫrt.
    - The gloss reads: "condition, affairs, what belongs to one (noun f.; with ib, ḫrt ib 'what belongs to the heart', its wish, intent; Maspero 'l'intention de son cœur') (?)".
    - The note now says that this is the same word as nḏ ḫrt on p. 14 l. 9, and that it is not ẖrt, which is written with ẖr.
- **U8 · n (grammar label).**
  - Wrong: ḫm was called a sḏm·f. In in iw nṯr ḫm šꜣt·n·f, the noun subject comes first, after iw, and the verb has no suffix. A sḏm·f has its subject after the verb.
  - Done: the note now reads ḫm as the stative, with its ending unwritten. Like rḫ, the stative of a verb of knowing takes an object: 'is ignorant of'.
- **U19 · n (grammar label).**
  - Wrong: ḥꜣty nb mꜣẖ n·i was called "A sḏm·f". The construction is the same as in U8: a noun subject first and a bare verb.
  - Done: the note now reads mꜣẖ as the stative, 'every heart was burning'. It adds that ib nb mr n·i (U21) is built the same way.
- **U9 · i (i against l).**
  - Wrong: "He knows what it is like (?) for each one (?)" added "for each". The Egyptian has mi wꜥ 'like one'.
  - Done: "He knows what it is, like (?) one (?).'", which follows `l`.
- **Morph glosses, U4–U46 (counted once).**
  - Wrong: 13 words had no gloss, although their final entry has several senses. The popup would have shown, for example, "the smn-goose" under U4 smn, "Herit" under U6 ḥryt, and "lifetime" under U41 ꜥḥꜥw.
  - Done: a gloss was added to each, with the sense used:
    - U4: ptr 'what?' (?) and smn 'make firm'
    - U6: ḥryt 'fear'
    - U9: pw 'it is'
    - U10: qꜣs 'string (a bow)'
    - U17: pw 'it is' and iwt 'coming'
    - U28: ḥwt·f 'strike', the infinitive
    - U35: ḥknw 'praise'
    - U38: in·n·i 'bring; carry off'
    - U41: ꜥḥꜥw 'wealth'
    - U45: ḥqr 'hunger'
    - U46: ḥꜣyt 'nakedness'

**Style**

- **U0 · i.**
  - Wrong: `i` "a bull of the herd (?) … other cattle (?)" did not match `l` "the-livestock (?) … cows (?)", or the glossary (ꜥnḫw 'livestock', kꜣt 'cow').
  - Done: "like a bull of the livestock (?) in the midst of other cows (?)".
- **U6 · l.**
  - Wrong: wḥm sꜣ is two words, and `l` had one ("turning-back (?)").
  - Done: `l` now reads "repeating · the-back (?)", as in the note and the gloss. `i` keeps "turn back (?)".
- **U15 · i.**
  - Wrong: "both its halves" did not match `l` "its-two-sides" (gs 'side'), and "and gathered" broke the pluperfect of U14 and U16.
  - Done: "and had gathered the foreign lands of its two sides (?);".
- **U38, U41 · i, n (house rendering).**
  - Wrong: mnmnt is "cattle" in `l` here and in the published sinuhe-01–03, but `i` and the notes had "herds".
  - Done: `i` and the notes now have "his cattle" and "my cattle".
- **U46 · i.**
  - Wrong: "because he is naked" and "white cloth" did not match `l` "because-of · nakedness" and "white-linen".
  - Done: "because of nakedness", as in U45's "because of hunger", and "white linen".

**Counts (units): 47 units checked; outright wrong in 4 (U7, U8, U9, U19); major 0, minor 5, style 5.**

### Changes: glossary (A keys)

All 82 entries were checked against every use in units.json: 55 top-level entries and 27 broadenings.
- Each of the 27 broadenings keeps the old known entry whole + " · " + the new sense. The script asserts this.
- The senses fit every use, including the uses in units 47–89 of the shared keys (m, n, r, ḥr, ir, im, ini, iwi, pw, ḥtp, ḥwi, ḫr, mn, mr, min, wsḫ, wꜥr, ꜥšꜣ, ptr, sḫr).

**Minor**
- **mniw.** "plural mniw" is not a form: the plural is shown here only by the man and the dashes. The entry now reads "herdsman (noun m.; the plural written with the man and the dashes) (?); Maspero has no entry for the group".
- **nsywt.** "the y not always written" claimed a spelling with y that nothing attests. The y exists only in the key, which was chosen to keep the word apart from nswt 'king'. The entry now:
  - says that the word is written nswt, with the horn classifier that sets it apart from nswt 'king';
  - says that the key's y is not written;
  - adds that the reading and sense rest on Maspero.
- **nḥbt.** "the body-part curl as classifier" names a sign that does not exist. The print's sign is unidentified, coded Z7 (approx), which is the coil w. The entry is now "neck, nape (noun f.; Maspero 'cou')".
- **ẖrt (__broaden__).** Removed: U7 now takes ḫrt, and ẖrt is not used anywhere else in the part.

**Style**
- **ngꜣw.** "read so where only gꜣw is written, the n taken as unwritten (?)" pinned the entry to U1, whose morph gloss already says this. The entry is now general: "long-horned bull, long-horned cattle (noun m.; with the bull as classifier); Maspero has no entry".
- **kꜣt.** "also written without its ꜣ, kt (?)" described one line, and it collided with kt 'other' (fem.). The clause was dropped, and the U0 note keeps the spelling point.
- **ḥb.** "written with the festival bowl, so also 'to hold a feast, celebrate (?)'" read like a second sense of 'mourn'. The entry now reads "to mourn (?) (verb; Maspero 'être en deuil de'); written with the festival bowl, it may instead be 'to hold a feast, celebrate' (?)".

**Counts (glossary): 82 entries checked; outright wrong 3 (mniw, nsywt, nḥbt); minor 4, style 3.**

**Total pass 2 (a): major 0, minor 9, style 8.**

### "__doubts__" items in the A keys: resolved
- **kꜣt (U0; its "unit 1").** Kept, with this note.
  - The masculine ky before the feminine kꜣt is odd, and the unit says so: its note calls the pair perhaps corrupt, and `l` / `i` carry (?).
  - The signs are clear: k, t, the beast and strokes. kꜣt follows Maspero's kait 'vache'.
  - No other reading of the group gives better Egyptian, so the signs and the reading stand.
  - The entry needed only the style fix above.
- **ḫrt (U7 and U60).** Decided as one word under the key ḫrt (see above). The B entry ḫrt stands, and the A broadening of ẖrt goes.

### Findings considered and refused
- **U3, n with a noun + stative (n pḏty smꜣ).** A sentence like this would more often be negated with nn. The print has D35 N35, which is n, and the stative already carries (?). No change.
- **U24, m-ḫt before a sḏm·n·f.** A preposition followed by the sḏm·n·f is an admissible construction, and the note states it plainly. Kept.
- **U36, mniw·f 'his herdsmen (?)' and ḥb 'mourned (?)'.** Pass 1's reading is kept. It follows from the one value mn, and both alternatives (mryw·f, and 'held a feast') are in the note.
- **U27, ꜥwn ib 'greed of heart (?)'.** This sense is not Maspero's: he restored the word and gives no French for it. The sense comes from the regular compound and carries (?) in `l`, `i`, the note and the entry. Kept.
- **U17, `l` "it-was" for pw; U43, `l` "is-washed" against `i` "is content"; U37, `l` "put" against `i` "took (into his embrace)".** Each is the literal word in `l` and the idiom in `i`, and the notes explain each one. Kept.
- **The nsywt key itself.** The key carries a y that the print never writes. Renaming it would need a key that collides with nswt 'king', or an artificial key. The entry now says plainly that the y is not written (see above). The coordinator may prefer to file the word as "a second word of the same spelling" under nswt, as the house does for other homographs. That would touch a key in units 23 only, and it was not done here.
- **`say`.** All 258 words in the range were checked against the classroom rule and the published forms. ·sn attached without e (`djedsen`) agrees with sinuhe-01–03 (`habsen`, `shemetsen`). No changes.
- **`ln` and `p`.** Every unit's `ln` matches the line of its first word in the packet, and the five `p` flags are where the episode turns. No changes.
- **T8 in the sign list.** This is outside these files. Someone must still run `signs.py add` before publication, as the drafter and pass 1 say.
