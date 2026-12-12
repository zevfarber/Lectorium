## Pass 2 (a): units 0–25, the top-level fields, and the glossary keys first used in units 0–25

Reviewer pass 2 (a) covers:
- units 0–25 of units.json (packet words w0–w183, Maspero p. 20 l. 3 – p. 21 l. 10);
- titleEn, part and about;
- every gloss.json entry, broadening and doubt whose lemma first occurs in units 0–25.

Units 26–67 and the keys first used there belong to pass 2 (b).

**Pass 2 (b) ran first.** By the time this pass ran, pass 2 (b) had already been applied to the real files, with the coordinator's leave. Its changes that touch this range:
- It moved hd im·k ṯni from U25 to the head of U26, making the couplet one unit.
- U25 now holds ḥw·n·k ḫꜣswt ir·n·k wꜥrt and ends "… and taken flight."
- It made its own glossary changes (šrr→šri, ḫnt, sššt, mḏyt, twt).

This pass works on that state.

What was checked:
- every word of the 26 units against the packet: signs, roles, tr, reading, Maspero's transliteration and French, and `say` by the classroom rule;
- every grammatical label in the notes and morph glosses;
- `l` word by word, and `i` against `l`;
- house renderings (conventions.md, the published sinuhe-01–05, the Ani glossaries);
- the (?) marks;
- pass 1 (a)'s changes;
- remembered modern-translation wording;
- every glossary key in scope, against all of its uses in units.json and against Maspero's French.

**Edits.** The edits are in `scripts/pass2_a.py`. The script:
- loads both files fresh, immediately before the edits, and writes them straight after;
- asserts every old text it replaces;
- asserts that the sign codes and their order are unchanged;
- asserts that units 26–67 equal the current file;
- asserts that no gloss.json key outside this reviewer's set changed, so pass 2 (b)'s keys are untouched;
- asserts that every lemma used has an entry, that no key is unused, and that every word of units 0–25 whose final entry has several senses carries a morph gloss.

It was first run on scratch copies of the current files and then once on the real files. The two results are byte-identical:
- units.json md5 29c70dcb…
- gloss.json md5 bde2ff2b…, before the step below.

The coordinator then asked for the "__doubts__" block to be deleted. `scripts/pass2_a_doubts.py` does this:
- it re-loads gloss.json and asserts the twelve doubt keys;
- it deletes the block and changes nothing else.

gloss.py was **not** rerun.

**selfcheck.py** (real files, after both scripts):
- signs: 1440 in the units, 1440 in the packet, 1440 in the established file;
- 68 units and 403 words;
- self-check errors: none;
- validator: 0 errors and 0 warnings;
- multi-sense lemmas without a morph gloss: none;
- lemmas not in known-lemmas.json: 52. This is pass 2 (b)'s 51 + dwꜣw.

What changed:
- units 3, 4, 11, 14, 15, 16, 17, 19 and 25;
- the top-level field about;
- in gloss.json, the entries bnr, fꜣi, dwꜣ, wmtt and bꜣḥ, the new key dwꜣw (placed right after dwꜣ), and the broadening of stꜣ;
- the "__doubts__" block, which was deleted.

### The doubts in this range: decided
- **dwꜣ "morning" (U11): rekeyed to dwꜣw.**
  - Ani keys "tomorrow, the morning" as dwꜣw. U11's reading stays dwꜣ, as printed (N14 G1 N5, no w).
  - The new entry is Ani's entry whole, followed by " · also written dwꜣ, without the w, with the sun as classifier (Maspero dâouî 'le matin'; dâouî sapou-snaou 'le lendemain matin')".
  - The "morning" sense was removed from dwꜣ. dwꜣt (U67) stays under dwꜣ.
- **fdw: kept.**
  - The published Ani glossary has only ifdw, "the four sides, the four quarters". That is a different word (a noun), even though it is built on "four".
  - Ani has no key ifd or fdw, so by the coordinator's rule the numeral stays fdw (Maspero fadouou, `say` fedu).
- **bꜣḥ: Ani's key "presence", kept.**
  - The unused second word "phallus (… whence bꜣḥwt 'virility')" was dropped. This follows the sinuhe-05 pass 2 precedent of dropping unused homographs (mnw).
  - bꜣḥwt has its own key, and the entry still names the phallus as the classifier.
- **dm: accepted.** "Pronounce (a name)" rests on dm rn and on Maspero's own "énonce ton nom", given under w200.
- **n: accepted, (?) kept.** The D35 N35 n/nn question is still waiting for the owner's ruling (see below).

### Major (remembered wording; rebuilt from the grammar)
- **U11 · i, n, morph gloss.**
  - Wrong: "very early in the morning" is the stock modern rendering of dwꜣ sp-sn.
  - Done:
    - `i` is now "When the land grew light, at the first of the morning (lit. morning, twice), one came calling to me,".
    - The note and the gloss say "the first of the morning (?)". The gloss also gives Maspero's "le lendemain matin".
- **U14 · l, i, n, morph gloss (and the wmtt entry).**
  - Wrong: "The king's children stood in the gateway (?), there to meet me" keeps the frame of a remembered "… waited in the gateway to meet me". "Gateway" is not in Maspero either.
  - Done: wmtt is rebuilt from wmt "thick" and Maspero's "la salle épaisse":
    - `l` is now "the-thick-walled-hall (?)";
    - `i` is now "The king's children stood in the thick-walled hall (?), there to meet me (lit. making my meeting).";
    - the note now says "a thick-walled hall of the palace (?)".
  - U16 keeps "recess (?)". The entry and both glosses now read "a thick-walled place in the palace, a hall or recess (?)".
- **U4 · l, i, n, morph gloss.**
  - Wrong: "an able overseer" leans on a remembered "capable overseer". It is also not the house sense: the house entry for mnḫ is "beneficent, effective, excellent".
  - Done:
    - `l` and `i` now say "excellent";
    - the note now has "mnḫ 'excellent, effective'";
    - the gloss is now "excellent, effective (adjective; …)".

Count: 3.

### Minor
- **U4 · n, morph gloss of imy-r (misnamed construction).**
  - Wrong: "the one in whom is the mouth" turns imy "who is in" round.
  - Done: both now say "literally 'he who is in the mouth'", as the house (Ani) entry has it.
- **U3 · morph gloss of rḫ.** Pass 1 made rḫ·tw impersonal ("that one know") in `l` and in the note, but the gloss still said "in the passive … 'that it be known'". The gloss now says "with the impersonal tw: rdit rḫ·tw 'to cause that one know', to have it known".
- **U15 · l.**
  - Wrong: "the-way · to-the-inner-chamber" puts in a "to" that is not in the Egyptian. wꜣt ꜥ-ẖnwty is a direct genitive.
  - Done: `l` is now "the-way · of-the-inner-chamber". `i` keeps "on the way to the inner chamber".
- **U17 · say.** dwn·kwi `dewenkwi` is now `dunkwi`, as Ani publishes dwn `dun` (ani-026-030b).
- **U25 · morph glosses (·k ×2).** ·k is broadened in this part ("· also written ·ky after a dual noun"), so its final entry has two senses. ḥw·n·k and ir·n·k now carry "you, your (2nd masc. sg. suffix pronoun)", as sinuhe-05 does.
- **about (top level).**
  - Wrong, three points:
    - "the queen and the king's children are brought in": U39 brings in only the children, and U40 is the king speaking to the queen.
    - "sistrums": U46 has "sistra".
    - "[he is] taken to the inner chamber to be provided for": U67 sends someone to the inner chamber to make ready his wealth.
  - Done: the passage now reads "the king's children are brought in, and they and the queen cry out at the sight of him in the guise of an Asiatic; with their sistra and a song they ask the king's grace for him, and the king orders that he be made a companion among the officials, and sends to the inner chamber to make ready his wealth."
- **Glossary bnr.** "Written with the fruit sign as classifier" contradicted U0, where M30 has role log, tr bnr, after its b n r complements. The entry now says "written with the fruit sign M30 (bnr) after its complements".
- **Glossary bꜣḥ.** The unused second word was dropped (see above).
- **Glossary dwꜣ / dwꜣw.** The new key and the change to dwꜣ are described above. The lemma of U11 was changed with them.

Count: 9.

### Style
- **U11 · l.** "and" is now "(iw)". The gloss of iw here does not say "and", and sinuhe-05 shows an untranslated iw as (iw).
- **U19 · n.** "iṯw 'seized'" is now "iṯw 'taken'", following pass 1's `l` and `i`.
- **Glossary fꜣi.** "(of the wind; …)" pinned the second sense to U9, so it was removed.
- **Broadening stꜣ.** "usher in (a person)" is now "bring in (a person)". "Usher" is remembered wording (the procession to the palace). Pass 2 (b) independently made U39 "led in".
- **Glossary wmtt.** The entry now reads "a thick-walled place in the palace, a hall or recess (?)", as in U14 above. Counted here as a glossary change.
- **U16 · morph gloss of wmtt.** The same wording as the entry.

Count: 6.

**Total: major 3, minor 9, style 6.**

### Checked and left as they are
- **Pass 1 (a)'s changes.** All upheld:
  - U3, U11/12, U14, U16, U19 and U25 (rebuilt wording);
  - U4 (iwt as the subjunctive after rdi);
  - U6 (O35 tr zb);
  - U18 (the lizard read as šd);
  - U20 (the infinitive t);
  - U15 (Aa28 = ty);
  - the `say` table.
- **Wording close to remembered lines but forced by the grammar:**
  - U2 "I halted at the Ways of Horus";
  - U12 "four men coming and four men going (?)" (s fdw m iwt, s fdw m šmt);
  - U13;
  - U17 "I did not know myself (?)";
  - U21 "my heart was not in my body …";
  - U22–U24.
- **Other wording checked for remembered echoes and left:**
  - U8, U9 "I set out (lit. took the road)", U10, U16 "recess (?)";
  - U18 "breathing hard (?)", which follows Maspero, not the modern "pleasantly".
- **All 154 `say` lines.** Only dwn·kwi changed. imy-r `imi-er` follows the Sinuhe y→i rule; Ani has `imy-er`.
- **Glyph roles and tr.** All checked against the published precedents (stꜣ, ṯs, iṯ, dhn, ḥw·n·k, mnmnt, ꜥ-ẖnwty, smrw, ḥꜥw, wꜥrt, tni). The mk arm (phon ꜥ, not read) follows sinuhe-03–05.
- **The other glossary keys in scope.** These are accepted as written: ḥdb, wꜣwt-ḥr, pẖrt, imy-r, sḫty, ꜣtp, dm, šbb, ꜥtḫ, iṯ-tꜣwy, iꜣš, fdw, dhn, wꜣḫ, ḏꜥm, dwn, wšd, ꜥḫḫw and bꜣ, and the broadenings ir, m, ꜥḥꜥw, ḥmw, šsp, mꜣꜥ, ḫsf, ꜣd, st, ꜥ, n, mk, ·k, r, sḏm·tw·f and rḫ.
  - ḫsf's "· to rebuff, punish (?)" and ꜥ's "to cry out" serve U31 and U64. Those units belong to pass 2 (b), so these senses were left.
  - tni's first use is now in U26, after the move, so it was not touched.
- **U17 m + bꜣḥ·f against U37 m-bꜣḥ·k.** U17 is two words and U37 is one compound. This follows the packet's grouping (w133/w134 against w235), so it was left.

### For the coordinator
1. **·k morph glosses in units 26–67.** The ·k broadening is mine, but its 21 uses in units 26–67 have no morph gloss: U26 im·k and pḥ·n·k, U27–U30, U37, U38, U50, U53–U58, U62 and U63. The self-check does not flag them, because it tests the known entry, which has one sense. Either gloss them, as sinuhe-05 did, or accept them.
2. **U26 "Old age has fallen upon you".** Pass 2 (b) moved this line, and its `i` has the wording that pass 1 (a) removed as remembered ("has fallen upon you" became "has set upon you"). It is now in (b)'s unit, so I did not touch it.
3. **D35 N35 n/nn.** The owner's ruling is still pending. The n broadening keeps its (?).
4. **"__doubts__" was deleted**, as asked (`scripts/pass2_a_doubts.py`). The decisions on the doubts in pass 2 (b)'s range are in review-2b.md.
5. `words-1.spec` and `units_text_1.py` are further behind units.json. `signs.py add` is still needed for U24 and S18.
