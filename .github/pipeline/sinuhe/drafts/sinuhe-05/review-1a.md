## Pass 1 (a): units 0–34

Reviewer pass 1a covers units 0–34 of units.json: packet words w0–w249, Maspero p. 16 l. 2 – p. 18 l. 2. Units 35–64 belong to the other reviewer, and nothing in them was touched. The top-level fields (titleEn, part, about) were not touched either.

Every word was checked against the packet: its signs, Maspero's transliteration and his French, the two readers' files and third-pp1617.json where a sign was doubtful. Renderings were checked against conventions.md, ../ani/conventions.md and the published sinuhe-01 to sinuhe-04 (and the Ani parts for `say` and glossary keys).

All edits are made by script, in place: `scripts/pass1_review_a.py`.
- Each replacement asserts its old text (and, for glyphs, the old role and tr).
- The script asserts that the sign codes and their order are unchanged.
- It asserts that units 35–64 and the top-level fields are exactly as loaded, so it can run before or after the other reviewer's script.
- The path comes from the env var `UNITS_JSON` and defaults to the real units.json.

The script was first run on a scratch copy. All assertions passed, and `selfcheck.py` pointed at the copy gave the same result as below. It was then run once on the real units.json. The result is identical to the scratch result. On the real file, `selfcheck.py` reports:
- 1710 signs in the units, the packet and the established file alike;
- no self-check errors;
- 0 validator errors and 0 warnings;
- no multi-sense lemma without a morph gloss.

The new lemma iwn is the only addition to the list of lemmas not in known-lemmas.json, which now has 86 entries. Ani's glossary has iwn "pillar, column".

NB: after this script runs, `words-1.spec` and `units_text_1.py` are behind units.json. Do not rebuild units.json from them.

### Speaker boundaries (checked, as asked)
The drafter's boundaries are right:

| Units | Words | Maspero | What it is |
|---|---|---|---|
| U0–U14 | w0–w94 | p. 16 l. 2 – l. 11 | The decree. It ends at iwt·k. |
| U15–U18 | w95–w121 | p. 16 l. 12 – p. 17 l. 2 | Narrative. It opens with spr·n wḏ pn, `p: true`, and ends with r ḏd "saying". |
| U19–U21 | w122–w151 | p. 17 l. 2 – l. 5 | Sinuhe's words. They run from irt nn mi m (`p: true`) to m ẖnw, and the quotation marks open and close there. |
| U22 | w152–w162 | p. 17 l. 5–6 | The heading of the reply: mitt n smi n wḏ pn … ḏd·f (`p: true`). |
| U23–U34 | w163 on | from p. 17 l. 6 | The letter. It runs on into the second half. |

The coordinator should know two things:
- `scripts/README.md` and `drafter-brief.md` both say that half 1 runs "through the end of the king's decree" and that half 2 is "Sinuhe's reply". That is wrong. The decree ends at w94, and the reply has already begun on p. 17 l. 5, inside half 1. The units are right; only those two files are wrong. They are outside this scope, and I did not touch them.
- The decree units have no quotation marks, which matches the end of sinuhe-04. Sinuhe's words (U19–U21) and the letter (from U23) have them. The second half must close the letter's quotation.

### Major

- **unit 9 (w62) wḏw·k → iwnw·k · reading, glyph tr, say, lemma, gloss, l, i, n.**
  - Wrong: the draft read the word-sign as the stela O26 (wḏ) "by the sign", against Maspero. Both readers describe the sign as "a tall dark slab with a cross on top". That cross is the tenon of the pillar O28 (iwn), not the rounded top of a stela, and Maspero reads anouou "colonnes".
  - Done:
    - O26 (approx; the code is kept) is now log **iwn**;
    - reading iwnw·k, say `iunuk`, lemma **iwn** (the Ani key, "pillar, column");
    - `l` "your-pillars", `i` "your pillars (?)";
    - the note gives the reason.
- **unit 17 · l, i, n, gloss (sense).**
  - Wrong: "and I laid it open (?) upon my breast" took sw as the decree. sw is a masculine "it", and the nearest masculine noun is sꜣṯw "the ground", named just before (dmi·n·i sꜣṯw).
  - Done:
    - `l` "I-put · it · spread-out (?) · on · my-breast";
    - `i` "and put it, spread out (?), upon my breast.";
    - the note says that "it" is most likely the earth, put on the breast as a gesture of abasement (?). The decree stays as the alternative (?).
  - The wording was built so as not to echo the remembered "spread it on my chest".
- **units 23–24 · i, n, glosses (grammar).**
  - Wrong: rḫt wꜥrt tn … in kꜣ·k is an infinitive, with its object after it and its agent introduced by in, and it had no predicate. The draft's `i` turned it into a finite passive: "This flight … is known to your ka". It also made nfr wr a free exclamation, "Very good indeed!", and "indeed" is not in the Egyptian.
  - Done: nfr wr is read as the predicate of an adjectival sentence, with the infinitive phrase as its subject (?):
    - U23 `i` "'In peace! It is very good";
    - U24 `i` "that this flight, which the servant here made without knowing, is known to your ka, good god, lord of the Two Lands,";
    - the notes and the glosses of nfr, wr and rḫt say this, and the U23 note says why the bare exclamation fails.

    "Unwittingly" was also replaced by "without knowing", which follows m ḫm·f.
- **unit 7 · i (remembered wording).** "The offering list will be read out for you" is now "The requirements of the offering will be read out for you,", which follows `l` "the-requirements · of-offering". The note still explains dbḥt-ḥtp as the offering list.
- **unit 19 · l, i, n, gloss (remembered wording).**
  - Wrong: "whose heart went astray into alien lands" echoes remembered wording.
  - Done:
    - `i` "'How is such a thing done for the servant here, whose heart strayed to strange lands?";
    - `l` "lands · strange";
    - the gloss and the note of ḏrḏry say "strange, foreign".
- **unit 29 · i (remembered wording, and `i` against `l`).** "the islands of the sea" is remembered wording, and `l` has "the-Great-Green". It is now "… of the islands of the Great Green,". Ani's glossary also has wꜣḏ-wr "the Great Green".
- **unit 31 · i, n, gloss (remembered wording).**
  - Wrong: "may they endow you with their gifts" is remembered wording, and "endow" is not in `l` "may-they-join · you · with".
  - Done: `i` "may they join you with their gifts (lit. the fullness of their arms),". The note and gloss now say "join X with, give X a share in (?)".
- **unit 32 · i (remembered wording).** "eternity without limit, everlastingness without end" is now "eternity with no limit to it, everlastingness with no end to it!". This follows n ḏrw·f / n ḥnty·s, with their suffixes, as the drafter's own glosses had it.
- **unit 34 · i (remembered wording).** "You have subdued all that the sun-disk encircles" is remembered wording, and "all" is not in the Egyptian. It is now "What the sun-disk encircles, you have subdued."

Count: 9.

### Minor

- **The bolt O34 had tr s in 7 words · glyph tr.**
  - Wrong: the house rule (../ani/conventions.md) is that O34 keeps tr **z**. sinuhe-01 to sinuhe-04 have it 45 times and never as s.
  - Done: tr z in qrs and sbi (U1), ḫsbd (U4), ḫꜥs·t (U9), sr (U12), sꜣṯw (U16, comp) and sš (U17). The readings and `say` keep s.
  - Units 35–64 have no O34 with s.
- **units 0, 13, 21 · l (iw).**
  - Wrong: iw is glossed "opens a statement (particle; not translated)", but `l` rendered it "and" (U0) and "now" (U13, U21).
  - Done: `l` now has "(iw)", as sinuhe-01 and sinuhe-02 do.
  - With this, the `i` lines were also changed:
    - U0: "And now, today, … you have lost your manhood (?)" is now "Today, indeed, you have begun to grow old; you have cast off your virility (?).". The "And now" came from iw. "Manhood" did not match `l` "virility", and "lost your …" echoed remembered wording, so `l` is now "have-cast-off-you", which follows fḫ "loosen, cast off" (Maspero 'détacher').
    - U13: "This roaming of the earth has gone on long (?)" is now "This has lasted long, this tramping of the earth (?).". This follows `l`: nꜣ is the subject, ꜣw the stative, and ḥwt tꜣ stands in apposition.
    - U21: "let me end my days in the Residence (lit. …)" is now "Your ka will let me bring my body to its end in the Residence.'". "End my days" is an English idiom that is not in the Egyptian.
- **unit 2 · l, i, n ((?) on an uncertain reading).** wnḥt "wrappings" is the drafter's fifth least certain reading, but it had no (?) in `l` or `i`. Both now have "wrappings (?)". The note adds that Maspero's ouîtou reads only w and t, as if the word were wt "bandage", with the two birds unexplained (?).
- **unit 3 · i (`i` against `l`).** ir·tw n·k šms wḏꜣ is a passive with šms as its subject. The draft's `i`, "A procession will escort you …", made a new subject and verb. It is now "An escort for the going will be made for you on the day of burial.".
- **unit 4 · l, i.** tp m ḫsbd has no suffix, so "its-head" / "its head" is now "a-head" / "a mummy-case of gold with a head of lapis lazuli, the sky above you,".
- **unit 14 · i, n.**
  - Wrong: `i` "for your body" added a "your" that `l` and the Egyptian do not have (ḥr ḫꜣwt).
  - Done:
    - `i` is now "Take thought (?) for the body, and come (?)!".
    - The note now says that the loop (coded V12) has the shape of the whip V22 (mḥ), which is printed as a loop with a crossed tail in mḥtt in sinuhe-03. That supports the value mḥ. It also gives mḥ(i) "be concerned for", with the arm not read, as the possible word (?).
- **unit 16 · i.** rdi wi is "put myself", as in `l`, so "threw myself" is now "put myself".
- **unit 27 · l, i, n (grammar label).**
  - Wrong: ẖnm·s is an active sḏm·f of wish, "may she join", but `l`, `i` and the note had a passive, "may she be joined to your head".
  - Done: "may-she-join · your-head" / "may she join your head,".
- **unit 34 · n.** The note spoke of "the next drafter's half", which is pipeline talk and must not appear in a published note. It was removed.
- **say (11 words).** The classroom rule puts e between consonants inside the stem. The Ani parts have šnbt·i `shenebeti`, fnḏ·k `fenedjek` and nis·tw·k `nisetuk`, and the sinuhe-04 review has spr·n·i `sepereni`. A god with a settled modern name takes it.

  | Word | Was | Now |
  |---|---|---|
  | wnḥt | wenhet | wenehet |
  | ḫsbd | khesbed | khesebed |
  | msgt | mesget | meseget |
  | nis·tw | nistu | nisetu |
  | spr·n | speren | seperen |
  | šnbt·i | shenbeti | shenebeti |
  | ḏrḏryt | djerdjerit | djeredjerit |
  | imḥt | imhet | imehet |
  | fnd·k | fendek | fenedek |
  | ḥnty·s | hentis | henetis |
  | ḥr-wr-rꜥ | Horwer-Ra (coined; the drafter asked) | Haroeris-Ra, the name `i` and the gloss already use |

  iwnw·k `iunuk` (see Major) is new. Clusters before a suffix (ḏd·sn `djedsen` in sinuhe-04, ẖnm·sn, šd·n·tw·f) were left as they are, which is the published practice.

Count: 10.

### Style

- **unit 18 · i.** "shouting for joy" did not match `l` "rejoicing". It is now "I went round my camp rejoicing and saying:".
- **unit 22 · l, i.** "reply" is now "answer": "Copy of the answer to this decree." This matches the part title ("Sinuhe's answer") and avoids the stock heading.
- **unit 33 · i.** "be spoken of (?)" did not match `l` "may-be-repeated (?)". It is now "be told again (?)".
- **unit 29 · glyph role.** G36 in wꜣḏ-wr was log wr. It is now phon wr, as in wr (U23), wrrt (U28) and all of sinuhe-01 to sinuhe-04.
- **unit 13 · n.** The note now says that the same dark block F40 is ꜣw in ꜣwt-ꜥ (p. 17 l. 13). That supports the drafter's split nꜣ + ꜣw.

Count: 5.

**Total: major 9, minor 10, style 5.**

### Drafter's points considered and left as they are

- **Least certain 1, nꜣ ꜣw ḥwt tꜣ / mḥꜥ ḥr ḫꜣwt iwt·k (U13–14).**
  - The split of w88 is accepted, and now supported in the note (F40 = ꜣw, as in ꜣwt-ꜥ).
  - mḥꜥ is kept as the reading and as the lemma key. The note now offers mḥ(i) with the arm not read. **The glosser and coordinator must choose the key: mḥꜥ, which the drafter cannot confirm as a word, or mḥi.**
  - iwt·k as an exhortation is kept, with (?).
- **Least certain 2, ḏr·k (U12).** The join follows the Glossaire (zârou-k) and the third reader (V7 as the classifier). It is kept, with (?).
- **Least certain 3, nwyw / nwy (U6, U28).** Kept, with (?). For the coordinator: it is conceivable that the single n over the unknown outline sign is a cursive water sign (mw). That would point to another word for the dancers, which I have not adopted. The signs do not give mw, the same sign stands in nwy after n and before nw, and that identification would come from outside the signs.
- **Least certain 4, msgt "sledge (?)" (U5).** Kept, with (?). The sense comes from the context, and the note says that Maspero has a tree.
- **Least certain 5, wnḥt (U2).** The reading was kept. The (?) and Maspero's ouîtou were added (see Minor).
- **sḫꜣ n·k / sbi n·k as imperatives with a dative (U1).**
  - Kept. The note argues the point: the n·k stands apart, unlike šꜣꜥ·n·k and fḫ·n·k, and Maspero's sḏm·n·f is given.
  - "go over to the honoured state of the dead (?)" carries (?).
- **ḫꜥs·t (U9).** The misprint rule was not applied. Maspero's khâousou keeps the â, so this is his reading of the papyrus and not a fault of the type. The note says that the word is usually ḫws. The stative t of a plural keeps its (?).
- **sfꜣ·tw (U8), ṯni (U0), sft (U2), ḫsbd (U4), sꜣṯw (U16), thꜣ·n (U19), tm (U26).** The reading follows the print, and the lemma has the dictionary form. Each case is noted, and this agrees with the sinuhe-04 practice.
- **nḥḥ with the bird coded G1, tr nḥ (U32).** Kept. In sinuhe-04, L2 was read mr from the word, and the note there said so. The note here does the same, with (?). The reader did not mark the bird as unsure, so **the coordinator may want the bird looked at again.** A G21 would end the problem.
- **n with the arm (U19, w126).** Kept, with (?) in the note. The reasons against ꜥn "again" are given.
- **irt·i after rdi (U21), wḥm with no tw (U33), šd "read out" (U15), sš (U17), ḏꜣḏꜣt with nw and O29 not read (U28).**
  - All kept, each with (?) where it is uncertain.
  - ḏꜣḏꜣt: Maspero's zazânouîtou does read the nw, but he also has an î for which no sign exists. The council ḏꜣḏꜣt is the known word (Ani), so the reading stands.
- **inmw (U12).** The lemma gloss calls it a plural, and `l` / `i` have one skin. That was left as it is: the w and the strokes can be a collective for a single ram's fleece.
- **Joins and the one-word bs tw (U11).** Accepted. The q layout stacks W15 with X1.
- **Restored signs.**
  - All agree with the packet's footnotes: V28 of bꜣḥwt; i, n, r of inr; im (w128); the Z3 of nbw; N35A of wꜣḏ-wr; f, n, d of fnd·k; Y2 and the first Z2 of ꜣwt-ꜥ·sn (the second Z2 belongs to ·sn).
  - F39 of imꜣḫt is not marked, which is correct.
- **Numbers.** psḏt·f has N9 as P:psḏ and Z15H as num psḏ, with `say` "pesedjetef". There is no figure anywhere.
- **Remembered wording checked and left.** These lines follow `l` word by word, and any literal rendering would give them:
  - U4 "a mummy-case of gold … the sky above you";
  - U10 "There will be no dying for you in a foreign land";
  - U15 "This decree reached me as I stood in the midst of my tribe";
  - U20 "Truly, good is the one, patient of heart, who rescues me from death!";
  - U25 "beloved of Ra, favoured of Montu, lord of Thebes";
  - U28 "Wereret lady of Punt";
  - U30 "may they give life and dominion to your nose".
- **ABOUT.** It is top-level and shared with the other half, so it was not touched. Its "came on him like a dream" concerns p. 19 (half 2).
- **Signs not in the sign list.** A32, C9, D27, E11, F5, O7 and Z15H are not yet in signs-egyptian.json. Someone must run `signs.py add` before publication, as the selfcheck docstring says.
