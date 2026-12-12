## Pass 2 (a): units 0–34

Reviewer pass 2 (a) covers units 0–34 of units.json: packet words w0–w249, Maspero p. 16 l. 2 – p. 18 l. 2. It also covers the 82 glossary keys listed under "A_units_0_34" in pass2-split.json: 57 top-level entries and 25 "__broaden__" entries. Units 35–64 and the B keys belong to the other reviewer, and nothing in them was touched.

Unit numbers are 0-based, as in units.json and review-1a.md.

What was checked:
- every word of the 35 units against the packet: signs, roles, tr, reading, Maspero's transliteration and French, and `say` by the classroom rule;
- every grammatical label in the notes;
- `l` word by word, and `i` against `l`;
- house renderings, against conventions.md, ../ani/conventions.md, the published sinuhe-01–04 and the Ani glossaries (for lemma keys);
- the (?) marks;
- pass 1's own changes (review-1a.md);
- every A-key glossary entry, against each use in the whole of units.json (units 35–64 included) and against the signs;
- remembered modern-translation wording, in units and glossary alike.

The edits are made by `scripts/pass2_a.py`, which loads units.json and gloss.json fresh and edits both in place. The script:
- asserts every text it replaces (whole morph glosses where they are rewritten, the replaced part otherwise);
- asserts that the sign codes and their order are unchanged (no glyph is touched);
- asserts that units 35–64 and the top-level fields (titleEn, part, about) are untouched;
- asserts that every gloss.json entry that is not this reviewer's is untouched. That covers top-level keys outside A and outside the three new keys below, broadenings outside the A "__broaden__:" list, and the whole "__doubts__" block, which is left for the coordinator to delete. The script therefore runs the same before or after pass 2 (b);
- asserts that the three keys it retires (bꜣḥ, mḥꜥ, iꜣbty) are no longer used, and that the three it creates (bꜣḥwt, mḥi, iꜣby) are used and are not in known-lemmas.json or the B list;
- asserts that every lemma used anywhere has an entry, that no gloss.json key is unused, and that every word of units 0–34 whose final entry has several senses carries its own morph gloss;
- writes nothing until all of its assertions have passed.

The paths come from the env vars `UNITS_JSON` and `GLOSS_JSON`.

**Run.** The script was first run on scratch copies, and every assertion passed. It was then run once on the real files, after pass 2 (b) had already been applied to them. The real result is byte-identical to the scratch result (md5 34df9a1c… for units.json, 8311d4d9… for gloss.json). `selfcheck.py` on the real files reports:
- 1710 signs in the units, the packet and the established file alike;
- no self-check errors;
- 0 validator errors and 0 warnings;
- no multi-sense lemma without a morph gloss.

Units 0, 2, 4, 8, 11, 12, 14, 15, 16, 17, 19, 20, 21, 22, 24, 27, 29 and 31 changed, and no other unit changed. In the glossary:
- the top-level entries nꜣ, šꜣꜥ, sfṯ, bs and mnw changed;
- the keys bꜣḥ, mḥꜥ and iꜣbty were replaced by bꜣḥwt, mḥi and iꜣby, each in the same place in the file;
- the broadenings smi and fḫ changed.

**The new keys bꜣḥwt, mḥi and iꜣby are not in pass2-split.json. The coordinator should know this before reconciling.**

### Pass 1's changes: verified
These were all checked again and upheld:
- **iwnw·k (U9).** The tenon-topped sign is read as the pillar O28, after the readers' description and Maspero's anouou. The (?) is in the unit, so the entry needs none.
- **The sw of U17.** Taking sw as the earth (sꜣṯw), with the decree as the alternative, is upheld.
- **U23–24.** The nfr wr adjectival sentence with the infinitive phrase as its subject (?) is upheld.
- **O34 tr z** in the seven words, and **(iw)** in `l` of U0, U13 and U21.
- **U2.** The (?) on wnḥt.
- **U3, U4, U14, U16, U27.** The rebuilt `i` lines.
- **The `say` table.**
- **The speaker boundaries.**
- **The rebuilt remembered-wording lines** of U7, U19, U22, U29, U31, U32 and U34.

Pass 1 left four loose ends. Its `l` / `i` changes in U0, U22 and U24 were not carried into the notes and glosses of the same units, and its own list of lines it left as they were included lines that echo remembered wording (U15, U20; see below). All four are fixed below.

### The "__doubts__" items in the A keys: decided

- **mḥꜥ vs mḥi (U14): rekeyed to mḥi.**
  - mḥꜥ is not a word anyone can confirm. It is Maspero's reading maḥaâou, nothing more.
  - The house files a word under its dictionary form and keeps the print's spelling in `reading`: ḫꜥs·t under ḫws (U9), sfꜣ·tw under sfṯ (U8), ṯni under tni, ḫsbd under ḫsbḏ.
  - Two things point to mḥi 'be concerned for': the loop has the shape of the whip V22 (mḥ), and the sense fits ḥr ḫꜣwt. Maspero's own French ('se chagriner … souci') gives the same sense.
  - The reading stays mḥꜥ and `say` stays `meha`, so the arm is kept as printed.
  - What changed:
    - the lemma, in units.json and gloss.json alike;
    - the morph gloss and the note, which now say that the arm is not part of mḥi and that Maspero reads it;
    - the entry, which gives mḥi with the spelling mḥꜥ and Maspero's French, and keeps (?) on reading and sense.
  - The key mḥ (Ani: 'fill') was not used, because it is a different word.
- **bꜣḥwt under bꜣḥ (U0): split, new key bꜣḥwt.**
  - The word in the text is the derived feminine noun bꜣḥwt 'virility', Maspero's 'dérivé de bahou, phallus'.
  - The key bꜣḥ is Ani's 'presence', a different word again.
  - Filing 'virility' under bꜣḥ made one key carry three words, two of them not used in this part.
  - bꜣḥ is used nowhere else in the part, so its entry is replaced by "bꜣḥwt — virility, potency (?) (noun f.; derived from bꜣḥ 'phallus' …)".
  - U0's morph gloss loses its "second word … as bꜣḥ 'presence'" clause.
- **sfꜣ under sfṯ (U2, U8): kept as one key; the split was refused.**
  - The oil and the verb 'slaughter' are two words, but they are two words of the same spelling, sfṯ. sfꜣ is only how the print spells the verb here, as sft is how it spells the oil.
  - The house's way with homographs is one key and "a second word of the same spelling" (kꜣt, sr, wi, imn). The entry already does this.
  - Splitting would mean inventing a key sfꜣ for a word whose dictionary form is sfṯ.
  - The only change is that the oil's "noun m." becomes "noun", in the entry and in U2's gloss. The signs do not show the gender, and Maspero has a feminine plural.
- **iwn, šd, nꜣ: accepted as the glosser left them.** The (?) is in the unit (iwn), in the sense (šd 'read out'), and in the entry (nꜣ). nꜣ's entry was also made general (see below).

### Changes: units

**Major (remembered wording)**
- **U11 · l, i, n, morph gloss of bs.**
  - Wrong: "Asiatics will not inter you" is a remembered rendering.
  - Done: bs is 'bring in, introduce' (Maspero 'introduire'). `l` is now "not · shall-bring-in-you · Asiatics", and `i` "Asiatics will not bring you into the tomb (?);". The note and gloss say "of the dead, to bring into the tomb (?)".
- **U15 · i.**
  - Wrong: "This decree reached me as I stood in the midst of my tribe" is a remembered rendering. Pass 1 had kept it as "any literal rendering".
  - Done: rebuilt from spr r and the stative of circumstance: "This decree came to me while I was standing in the midst of my tribe." `l` keeps "reached".
- **U20 · i, n.**
  - Wrong: "Truly, good is the one, patient of heart, who rescues me from death!" keeps the frame of a remembered "Truly good is the kindly one who …".
  - Done: rebuilt as ḫr ḥm + an adjectival sentence: "Now truly, good is he who is patient of heart, who rescues me from death!". The note's "The kindly one is the king" now reads "The one patient of heart is the king".

**Minor**
- **U0 · n, morph gloss (fḫ).**
  - Wrong: pass 1 made `l` "have-cast-off-you" and dropped "lost" from `i` as remembered wording, but the note still said "fḫ·n·k 'you have lost'" and the gloss said "to lose, cast off".
  - Done: the note now says "'you have cast off'" and the gloss says "to cast off, strip off". The broadening of fḫ was changed the same way.
- **U0 · lemma, morph gloss (bꜣḥwt).** Rekeyed as decided above.
- **U12 · l, i, n.**
  - Wrong: "you will not be put in a ram's skin when you are wrapped (?)" leans on a remembered "wrapped in the skin of a ram". ḏr is 'swathe' (Maspero 'envelopper, ensevelir').
  - Done: `l` "your-swathing (?)", `i` "when your swathing is done (?).", and the note to match.
- **U14 · lemma, morph gloss, n.** Rekeyed to mḥi, as decided above.
- **U27 · lemma, morph gloss, say.**
  - Wrong: iꜣbty had a new key, but the house key for this word is Ani's iꜣby ("… · also iꜣbty 'eastern, of the east'"). `say` `iabti` broke the classroom rule.
  - Done: the lemma is now iꜣby, and the gloss names the spelling iꜣbty. `say` is `iabety`, as in ani-026.
- **U29 · morph gloss (tꜣ-mri).**
  - Wrong: "'the land of the mr-fields' (?)" was an etymology with no ground in the signs or in Maspero.
  - Done: removed. The gloss is now "Egypt (place name; Maspero Tamouraî …)".
- **Morph glosses, U16–U24 (counted once).**
  - Wrong: six words had no gloss although their final entry has several senses. wi, sw and bꜣk are broadened in this part, with 'mummy-case', 'himself' and 'to work'. The popup would have offered 'mummy-case' for "myself".
  - Done: a gloss was added to each, with the sense used:
    - U16 wi 'myself' and U20 wi 'me';
    - U17 sw 'it';
    - U19, U22 and U24 bꜣk 'servant'.

    The B-range uses of the same keys (bꜣk ×7, wi ×2, smsw) already carry glosses from pass 2 (b), so none is missing.

**Style**
- **U0 · morph gloss (is).** "iw min is 'and today, indeed'" kept the "and" that pass 1 removed from iw. It now reads 'today, indeed'.
- **U2 · n, morph glosses (wḏꜥ, sfṯ).** "assign(ed)" is not in wḏꜥ (Maspero 'peser, décider, juger'), so the note and gloss now say only "set apart (?)". The oil's "noun m." becomes "noun" (see above).
- **U4 · i.** "the sky above you" is now "the sky over you", matching `l` "over-you". This also moves the line off a remembered wording.
- **U8 · i.** "at the entrance to your offering-stones" is now "at the door of your offering-stones", matching `l` "the-door" and U6's rꜣ.
- **U12 · morph gloss (inm).** "plural inmw" did not match `l` / `i` ("the skin") or the entry. It is now "skin, hide, fleece (noun m.; inmw, plural or collective; …)".
- **U21 · say.** pḥwy `pehwi` is now `pehui`, as published in sinuhe-04.
- **U22 · n, morph glosses (smi, n).**
  - Wrong: pass 1 made smi "answer" in `l` / `i`, to avoid the stock heading, but the note and glosses still said "reply" ('the reply to the decree').
  - Done: all now say "answer". The broadening of smi was changed the same way.
- **U24 · n, morph gloss (ḫm).** Pass 1 replaced "unwittingly" by "without knowing" in `i`. The note and gloss now do the same.
- **U31 · i.** "(lit. the fullness of their arms)" is now "(lit. their fullness of arm)": ꜥ is written with one stroke, and ·sn belongs to the whole compound.

**Counts (units): 35 units checked; major 3, minor 7, style 9.**

### Changes: glossary (A keys)

All 82 entries were checked against every use in units.json (57 top-level, 25 broadenings). This includes the B-range uses of the shared keys: is, šd, m-ꜥ, wꜣst, ḥwt-ḥr, m, wi, rꜣ, wnn, sw, bꜣk, mitt, smsw and ḏt. Each broadening keeps the old known entry whole + " · " + the new sense, and the script asserts this.

**Minor**
- **bꜣḥ → bꜣḥwt** (decided above).
- **mḥꜥ → mḥi** (decided above).
- **iꜣbty → iꜣby.** This is the house key (Ani). The entry gives 'eastern; the Easterner', the spelling iꜣbty, Maspero's French, and Ani's "· also left, on the left hand".
- **bs.** "of the dead, to inter (?)" is now "of the dead, to bring into the tomb (?)", the same remembered wording as in U11.
- **šꜣꜥ.** "· also beginning (noun; m šꜣꜥ 'at the beginning')" cited an idiom that nothing here attests. It is now "· also beginning (noun)".
- **fḫ (__broaden__).** "to cast off, lose" is now "to cast off, strip off", as in U0.

**Style**
- **nꜣ.** "Maspero reads the group with the next sign as one word …" pinned the entry to U13. The entry is now "these, this (demonstrative pronoun; standing alone as a noun, 'these things', 'this') (?); Maspero has no separate entry for it". The split stays argued in the U13 note.
- **sfṯ.** "noun m." is now "noun" (see above).
- **mnw.** "· a second word of the same spelling: monument(s)" was used nowhere in the part and is not in the house entry (Ani: Min only). It made U28's Min need a morph gloss. It was dropped.
- **smi (__broaden__).** "answer, reply to a letter" is now "answer to a letter", as in U22.

**Counts (glossary): 82 entries checked; minor 6, style 4.**

**Total pass 2 (a): major 3, minor 13, style 13.**

### Findings considered and refused, or left for the coordinator
- **D35 N35 read n, in U10, U11, U12 and U32. For the coordinator.**
  - The group is the usual writing of the negation nn, where n alone is D35.
  - nn sḏm·f is the future negation ("will not …"), and nn + noun is "there is no …, without …". Both fit these lines exactly.
  - Read as n, the house's own rule (Ani Spell 175: "n sḏm·f is the past negation") clashes with U11's gloss "n sḏm·f 'he will not …'".
  - sinuhe-04 pass 2 (a) read the same group as n (its U3), and Maspero's "ane" does not separate the two. Changing it here would split the house, so the readings were left. The coordinator should rule for the whole work.
- **nwyw (U6) as a writing of mww, the funeral dancers. Not adopted, as in pass 1.** The identification comes from outside the signs and from remembered modern renderings, so it cannot be used. The (?) stays.
- **U19, "whose heart strayed to strange lands".** This was rebuilt by pass 1. It follows `l` and the th entry, and no closer literal rendering differs further. Kept.
- **U4 (mummy-case of gold), U5, U6, U10, U25, U28 and U30.** These were checked again for remembered wording. Each follows `l` word by word in a way that a literal rendering would. Kept, apart from U4's "over you" (see above).
- **U0, "your virility" in `i`.** bꜣḥwt has no suffix, but English needs a determiner, and (?) is on the line. Kept.
- **ꜣw (U13).** This is the house key (Ani "ꜣw — to be long … (verb 3ae-inf, ꜣwi …)"), so it was not rekeyed to ꜣwi.
- **wnḫw for wnḥt (U2).** Kept. Ani's wnḫ is the verb, the noun 'clothing' has its own key, and the reading and entry carry (?).
- **ḥm (U20) with the arm not read, while mḥꜥ (U14) keeps its arm in `reading`.** This is pass 1's choice for a particle that this print always writes with the arm. It was left, because U14 now follows the ḫꜥs·t precedent for a verb.
- **ꜥbꜣ "· a second word … to pass through (?)".** This is Ani's entry for the key. Kept.
- **The `say` of the rest.** All 250 words were checked. Only `iabti` and `pehwi` changed.
- **Outside these files.**
  - Pass 1's notes still stand: the README and drafter-brief misdescribe the halves, the G1 bird in nḥḥ (U32) is worth another look, and `signs.py add` is still needed for A32, C9, D27, E11, F5, O7 and Z15H.
  - `words-1.spec` and `units_text_1.py` are now further behind units.json.
