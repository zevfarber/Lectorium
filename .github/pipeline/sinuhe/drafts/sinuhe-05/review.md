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
## Pass 1 (b): units 35–64

Reviewer pass 1b covers units 35–64 of units.json: packet words w250–w507, Maspero p. 18 l. 2 – p. 20 l. 3 (Sinuhe's letter and the return of the narrative). Units 0–34 are the other reviewer's, and nothing in them was touched.

Every word was checked against the packet: its signs, Maspero's transliteration and French, the readers' UNSURE notes and third-pp1820.json. Renderings were checked against conventions.md, the Ani conventions and the published sinuhe-01–04. No modern translation was opened.

All edits are made by script, in place: `scripts/pass1_review_b.py`.
- Each replacement asserts its old text.
- The script asserts that the whole sign sequence (codes and order) is unchanged.
- It asserts that units 0–34 and the part's head fields (titleEn, part, about) are byte-for-byte as loaded, so it can run before or after the other reviewer's script.
- The path comes from the env var `UNITS_JSON` and defaults to the real units.json.

The script was run once on a scratch copy (then deleted), then once on the real units.json. `selfcheck.py` on the real file reports:
- 1710 signs in the units, the packet and the established file alike;
- no self-check errors;
- 0 validator errors and 0 warnings;
- no multi-sense lemma without a morph gloss.

NB: after this script, `words-2.spec` and `units_text_2.py` are behind units.json. Do not rebuild units.json from them.

### Major

- **unit 36 · l, i, n, morph gloss (grammar).**
  - Wrong: wnn was labelled "the sḏm·f opening a clause of circumstance, 'while … was'", and `i` gave siꜣ·f an object that is not written: "perceives (it)". wnn is the form of wn that makes a noun clause (or a future); a clause of circumstance wants iw or wn.
  - Done: the wnn clause is the object of siꜣ·f. `l` "… perceives-he · as · the-Majesty · of · the-palace / that-is · the-servant · here · afraid · to-say · it"; `i` "… perceives, as the Majesty of the palace, / that the servant here is afraid to say it." The note and the gloss of wnn now say so.
- **unit 38 · i (remembered wording, and `i` against `l`).** "himself gives understanding to the one who works for him" left `l`'s progressive "is · making-wise" for remembered wording. Now "… is himself making wise the one who works for him."
- **unit 44 · l, i, n, morph gloss (remembered wording).** "it was not planned" echoed remembered wording. ḫmt is "think, intend" (known lemma; Maspero 'penser', 'sans y penser'). Now `l` "was-thought-of-it", `i` "Now this flight that the servant here made: it was not thought of; it was not in my heart." The gloss and note follow.
- **unit 45 · l, i, n (remembered wording; `i` against the grammar).**
  - Wrong: "I did not devise (?) it; I do not know what parted me (?) from my place" is remembered wording. Also, "what parted me" makes ·i an object, but the note itself reads rwd·i as a sḏm·f with ·i as subject ("that I parted from").
  - Done: `l` "not · contrived-I (?) · it · not · knew-I · went-away-I (?) · from · my-place"; `i` "I did not contrive (?) it; I did not know that I was going away (?) from my place." The note now:
    - calls n rḫ·i the n sḏm·f of the past (sinuhe-02 rendered the same n rḫ·i as a present; here the passage tells of the flight as past);
    - says ·i is the subject of rwd: he did not know he was leaving, as in a dream (the next unit);
    - says why it is not rwḏ "be firm" (sinuhe-04; known lemma "sometimes spelled rwd"): the walking legs and r "from" point to motion.
- **unit 46 · i (remembered wording).** "It was like a dream." also dropped sšm. Now "It was after the fashion of a dream."
- **unit 50 · i (remembered wording; `i` against `l`).** "Only my limbs were trembling (?)" is remembered wording; `l` has "except-that". Now "Except that my limbs quivered (?), my feet were running, / my heart was leading me,".
- **unit 51 · l, i, n, morph gloss (remembered wording).** "the god who had ordained this flight was drawing me on" is remembered wording. stꜣ is Maspero's "tirer à la cordelle", hauling on a rope (house gloss in sinuhe-04: "drag, draw, haul"). Now `l` "dragging-me", `i` "the god who ordained this flight was dragging me along." (Also a minor fix to the note's quotation of sinuhe-04; see Minor.)
- **unit 52 · i (wrong word).** "Nor was I proud of heart (?)": the word is sꜣ "back" (`l` "high · of-back"), not "heart". Now "Nor was I high of back (?)." (gr is carried by "Nor"; the note keeps Maspero's 'orgueilleux').
- **units 55, 56 · l, i, n, morph glosses (remembered wording).**
  - "Whether I am in the Residence or in this place, it is you who cover this horizon" is remembered wording.
  - Rebuilt from mk + dependent pronoun + adverbial: `i` U55 "Look, I may be in the Residence; look, I may be in this place (?):". The two mk glosses and the note now say "two cases set side by side".
  - U56: ḥbs is "clothe" first (the cloth classifier; Maspero 'étoffe, vêtement, voile'). `l` "who-clothe", `i` "it is you, indeed, who clothe this horizon." (is is now in `i`.) The gloss and note follow.
- **units 57, 58 · l, i, n, morph glosses (remembered wording).** "is drunk when you wish it" and "is breathed when you say so" are remembered wording. The sḏm·f in a clause of circumstance is now rendered as a condition: `l` "if-you-desire" and "if-you-say"; `i` "the water in the river is drunk if you desire it." and "The air in the sky is breathed if you say so." U57 also says "The sun-disk" (itn, as `l`).
- **unit 61 · i (remembered wording).** "One lives on the breath that you give" is remembered wording, and `l` has "of · what-you-give" (genitive n + relative form). Now "One lives on the breath of your giving."
- **unit 63 · i (remembered wording).** "I was allowed to spend a day in Iaa handing over my property to my children" is remembered wording. Rebuilt from rdi·tw "it was given": "Leave was given me to spend a day in Iaa, handing over my things to my children." ("things" as the lemma ḫt and `l`.)

Count: 13 (counting U55–56 and U57–58 as one each).

### Minor

- **unit 38 · n, morph gloss (w288, ḏd·f → ḏs·f).** The reading ḏs·f is kept: no speech follows, Maspero reads zasou-f 'lui-même', and the sentence allows no other. But in this type the bolt (a bar with a double knot, as in sšsꜣ in the same unit) and the hand D46 (a dark knobbed bar) are close, and the readers coded the sign D46 approx without an UNSURE note. So the sign may be the bolt itself, misread, rather than a misprint. The note now:
  - opens with the print's reading, as README 5b asks ("The print has ḏd·f at the end, a misprint for ḏs·f, corrected here.");
  - gives both possibilities: a misprint for the bolt, or the bolt itself misread.

  The code D46 is kept with tr d, because the signs are not changed. The gloss says "its s here printed like the hand d, a misprint or a misread bolt". See the coordinator points.
- **units 59, 60 (w460–461) · glyphs, q, morph, n: the walking legs moved from tn to iwt.**
  - Done as the drafter asked. D54 is now the first glyph of iwt (det), and the sign sequence is unchanged across the unit boundary:
    - tn is X1 N35, q "0:1", lemma tn with no gloss (as every other tn);
    - iwt is D54 G43 X1, q "0-1-2", with gloss "written with the walking legs, w and t, its reed not written; the legs printed first (?)".
  - Both notes now say this, and cite the packet's UNSURE and Maspero's Glossaire s.v. éiouît.
- **unit 41 · glyph role, morph gloss, n (wḏ).** The G43 after V25 is the complement of wḏ's w. It is not "written, not read" (the drafter's house point). Its role was phon, now comp, and the gloss and note no longer say the w is unread. (Published sinuhe-04 u74 codes the same w phon. That is harmless, but by the Signs rule it is comp.)
- **unit 41 · i, n.**
  - "command that there be brought (?)" dropped the ·f the note discusses. Now "Now may Your Majesty command that he be brought (?): Meki from Qedem, Khenti-aiaush from Khent-kashu, Menus from the two lands of the Fenkhu."
  - The note now says that the y of ḫnty "he of Khent-" is not written, and that the reading supplies it from the land's name (?).
- **unit 42 · i, morph gloss of pw, n, say.**
  - `i` "every one (?) of whom came to be what he is" paraphrased ḫpr. Now "They are rulers, witnesses (?), each one (?) of whom came into being through the love of your ka."
  - The pw gloss ('A pw B', 'B is A') contradicted `i`, which reads ḥqꜣw pw as a sentence on its own. The gloss is now "pw as the subject …: 'A pw', 'they are A'". The note gives the A pw B reading as the same thought.
  - say mtrw `metru` → `meteru`, by the classroom rule (sinuhe-04 mtrw·i `meterui`).
- **unit 35 · i, glyph role.**
  - "This is the prayer of" added an article that the Egyptian and `l` ("a-prayer") do not have. Now "This is a prayer of …".
  - imnt: R14 carries only imn (tr imn), so the X1 after it is phon t, not comp. This is as in sinuhe-01 imntt / imnty.
- **unit 56 · glyph tr.** ꜣḫt: N27 tr ꜣḫ → ꜣḫt, as in sinuhe-01 and -02, with the X1 as its complement.
- **unit 62 · glyph role, n.**
  - wꜣst: wꜣs has no t, so the X1 is phon t, not comp.
  - The note now adds that mr may also be a wish ("may Ra, Horus and Hathor love …"), since the letter closes with a blessing. The statement in `l` / `i` is kept.
- **unit 39 · i, n.**
  - `i` "under his guidance" did not match `l` "his-counsel" (sḫr). It is now "… and it is given to me under his counsel there (?)" (di·tw "one gives").
  - The note said the unread arm in nḏ is "as the arm in Qedem". But Qedem's arm keeps tr ꜥ (house rule), while here it is a det with no value. The note now says only that it is printed and not read (?).
- **unit 47 · i.**
  - "as when" is not in the Egyptian: mi + sḏm·f is "as … sees".
  - "the marshes" should be singular, because ḫꜣt is singular (`l` "the-marsh").

  Now "as a man of the Delta sees himself in Elephantine, / a man of the marsh in the Southern Land (?)."
- **unit 53 · i, morph gloss.** "his land": no suffix is written, and `l` and the note have "the land". Now "A man who knows the land is afraid (?)". The tꜣ gloss "here one's own land (?)" was removed.
- **unit 59 · i, n.**
  - `i` "the dependants" dropped ·i (`l` "my-dependants (?)"). Now "The servant here will hand over my dependants (?), whom the servant here has gained (?) in this place." ("gained" for ir "made" is now marked (?).)
  - The note on ḏꜣtyw adds that the bird's own values (pꜣ, as in the Ani parts, or ḫn) give no word for people that suits the line.
- **unit 51 · n.** The note quoted sinuhe-04 as drafted ("the god, whichever you are, who ordained my flight"). The published text is "O god, whatever god ordained my flight", and the quotation now follows it.

Count: 12.

### Style

- **unit 40 · i.** "Horus who takes possession" → "Horus who seizes" (`l` "who-takes"; Maspero 'prendre, saisir').
- **unit 64 · i.** "all my property" → "all my things", as in U63 and `l`.

Count: 2.

**Total: major 13, minor 12, style 2.**

### Points from the drafter, checked and kept

- **w288 ḏd·f → ḏs·f.** The reading is kept. The note now allows for the bolt itself misread (see Minor).
- **w355 rwd vs Maspero's aoudou.** Kept, with (?). The lion E23 gives rw and no ꜣ, so the drafter's argument is sound. rwd stays a key of its own, beside known rwi "go away" and rwḏ "be firm". The note now says why it is not rwḏ, and `i` was rebuilt (see Major).
- **w257 šd.** Kept, with (?). The third reader saw the lizard I1, and one reader had seen a waterskin-like sign (the third reader's label "F30/A17 … A55/I1 K1 D36"). The note is honest that I1 K1 D36 are taken as Maspero's forms of the waterskin, the dark tapering hand d and the arm. Ani's glossary already has šd "take, take away, rescue", which fits.
  - The I1 glyph carries no approx flag even though its value is not the lizard's. I left the approx flags as copied from the packet; the note says it.
- **w454 ḏꜣtyw.** Kept as Maspero's zaâtiou (?), with (?) in `l` / `i` / note. The bird's own values give nothing better (note extended).
- **w460 walking legs.** Moved to iwt (see Minor).
- **Forearms coded D36 read di / d** (w313 rdit, w414 di·n, w476 dd·k, w490 rdi·tw). Kept as coded: role phon, tr di / d, with the note "printed like ꜥ, read di by sense". This has precedent in sinuhe-01–02 (D36 phon di in rdit, rdi·n·f). The sign codes cannot change in units.json. See the coordinator points.
- **Other least-certain readings** (U39 whole clause; tnw / mtrw; n ꜥꜣ; in·tw·f; names; rswt / idḥy; tꜣ-ḫnty / ḫꜣt; mk … mk; m-sꜣ; gr; snḏ s rḫ tꜣ; htht / sḫs / nftft). All are kept, with (?) as drafted. Only the wording changes listed above were made.
- **Joins and splits** (n + s; qmd·i + s; wpw-ḥr; mk + wi twice; ꜥnḫ·tw). All accepted: each follows the grammar, and mk + wi follows sinuhe-04.

### Findings refused

- **U54 "Ra has put the fear of you throughout the land, and the dread of you in every foreign land."** Left as it is. The wording is close to familiar renderings, but the line is a formula, and "put … the fear of you … the dread of you" is the literal of di·n rꜥ snḏ·k … ḥryt·k. Any English for it will look the same.
- **U48 "I was not afraid; no one ran after me" and U49 (repeated from sinuhe-02 u28).** Kept. U48 is built from sḫs·tw "one ran" and differs from remembered wording. U49 must match the published sinuhe-02.
- **U62 "this august nose of yours".** Kept. It is the literal of fnd·k pw špss.
- **W24 coded comp nw in tnw, ṯnw, ẖnw and mnws.** Strictly the pot is the biliteral, with N35 and G43 its complements. But all the published parts (sinuhe-01–04, ṯnw and ẖnw) code it this way, so it is kept for consistency.
- **iṯ: X1 comp t after V15 (iṯ).** Kept: it is as published in sinuhe-02 and -03.

### For the coordinator

1. **w288.** If anyone can look at Maspero p. 18 l. 5, the sign could be recoded O34 in the established file. Then ḏs·f would need no misprint note. Units.json cannot change a code.
2. **w313, w414, w476, w490.** The established file codes the forearm D36 where sinuhe-02–04 (and this part's own w296) recoded it D37 by sense. This is an upstream (established file / packet) decision. Half 1 may have the same.
3. **Lemmas for the glosser.** These keys now carry a sense beyond their known entry:
   - tnw: Ani "where?", here "number; each";
   - bꜣk: the verb "work";
   - špss: the adjective;
   - ḫmt: "think", with the numeral "three" in the same key;
   - st: written ist.

   The new keys rwd, qmd and ḏꜣtyw are each (?).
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
## Pass 2 (b): units 35–64

Reviewer pass 2 (b) makes a second full pass over units 35–64 of units.json: 30 units, packet words w250–w507, Maspero p. 18 l. 2 – p. 20 l. 3 (the rest of Sinuhe's letter and the return of the narrative). It also checks the 41 glossary keys listed under "B_units_35_64" in pass2-split.json: 29 top-level entries and 12 "__broaden__" entries. The other reviewer covers units 0–34 and the A keys, and nothing of theirs was touched.

Unit numbers are 0-based, as in units.json and review-1b.md.

What was checked:
- every word against the packet: signs, roles and tr, the reading, Maspero's transliteration and French (as a check on sense only), the readers' UNSURE notes;
- every grammatical label in the notes and morph glosses;
- `l` word by word, and `i` against `l`;
- house renderings, against conventions.md and the published sinuhe-01–04 (Tjenu, Qedem, mk with the unread arm, nfw, the sḏm·tw·f, rdi read di by sense, `say` of names);
- the (?) marks and `say` by the classroom rule;
- pass 1 (b)'s own changes (review-1b.md);
- every B-key entry against each of its uses in the whole of units.json (all uses fall in 35–64) and against the signs;
- the glosser's "__doubts__" that concern B keys;
- remembered modern-translation wording, in units and glossary alike. No modern translation was opened.

All edits are made by `scripts/pass2_b.py`:
- It loads units.json and gloss.json fresh and edits both in place; paths come from the env vars `UNITS_JSON` and `GLOSS_JSON` (default: the real files).
- Every replacement asserts its old text (morph glosses assert their old gloss, or its absence).
- It asserts that sign codes and their order are unchanged, that units 0–34 and the head fields (titleEn, part, about) are as loaded, that only B keys change (top level and "__broaden__", each broadening still the known entry whole + " · "), that no key is added or removed, and that "__doubts__" is untouched (left for the coordinator to delete).
- It writes nothing until all assertions have passed. It runs the same before or after the other reviewer's script.
- A word in 35–64 whose entry has several senses but no morph gloss prints a warning (none printed).

The script was run once on scratch copies, then once on the real files. It changed units 35, 36, 39, 41, 42, 44, 45, 47, 55, 57, 59, 60, 63 and 64, and the top-level entries idḥy, qmd and tnw. `PYTHONDONTWRITEBYTECODE=1 python3 selfcheck.py` on the real files reports:
- 1710 signs in the units, the packet and the established file alike;
- SELF-CHECK ERRORS: none;
- VALIDATOR errors: 0, warnings: 0;
- multi-sense lemmas without a morph gloss: none.

### Pass 1 (b)'s changes: checked and upheld
- The rebuilt `l` / `i` of U36 (wnn noun clause as the object of siꜣ·f), U38, U44 (ḫmt 'think'), U45 (qmd, rwd·i as subject sḏm·f), U46, U50, U51 (stꜣ 'drag'), U52 (sꜣ 'back'), U55–56 (mk … mk; ḥbs 'clothe'), U57–58 (sḏm·f of circumstance as a condition), U61 and U63: each checked again against the grammar and for remembered wording.
- The ḏs·f misprint note (U38), the walking legs moved to iwt (U59–60), wḏ's w as comp (U41), imnt's and wꜣst's t as phon (U35, U62), ꜣḫt tr (U56), the `i` fixes of U35, U39, U41, U42, U47, U53, U59, U40 and U64, and mtrw `meteru`.
- Pass 1's refusals (U54 formula, U48/U49, U62 "this august nose of yours", W24 comp nw, iṯ's X1 comp) are upheld; see "Findings refused".

### Changes: units

**Major:** none.

**Minor**
- **Morph glosses, U35–U64 (counted once).**
  - Wrong: 13 words carried no gloss although their final entry (known, broadened or this part's) has several senses, so the popup would show, for example, "servant · to work, serve" under every bꜣk im, "me, I · mummy-case, coffin" under U55 wi, and "eldest · the Eldest, Semsu (god's name)" under U64 smsw. selfcheck.py looks only at known / Ani entries and did not list them.
  - Done: the sense used, each:
    - bꜣk (U35, U36, U39, U44, U59 ×2, U60): "servant (noun m.; bꜣk im 'the servant here', a writer speaking of himself)";
    - U41 mki: "Meki (personal name; an Asiatic of Qedem)";
    - U42 mrwt: "love (… m mrwt kꜣ·k 'through love of your ka'; Maspero 'me-marouît, par amour pour')";
    - U57 mrwt·k: "love (… n mrwt·k 'for love of you'; Maspero here 'ne-marouîte-k, à ton gré')";
    - U45 rwd·i: "to go away, depart (?) (verb; here the sḏm·f with ·i as its subject, the object of rḫ·i; not rwḏ 'be firm')";
    - U55 wi ×2: "me, I (1st sg. dependent pronoun; mk wi 'look, I …')";
    - U64 smsw: "eldest (adjective, after its noun; sꜣ·i smsw 'my eldest son'; Maspero 'le fils aîné')".
- **U36 snḏ · morph gloss.**
  - Wrong: the gloss gave the stative as "'was afraid'"; `l` and `i` (rebuilt by pass 1) have the present, "is afraid".
  - Done: "'is afraid'".
- **U47 idḥy · `l`, n (remembered wording, possible).**
  - Wrong: "a Delta-man" in `l` and the note is the shape of a remembered modern rendering of this couplet. `i` already had "a man of the Delta".
  - Done: `l` "a-man-of-the-Delta"; the note quotes "'as a man of the Delta sees himself in Elephantine'". The glossary entry follows (below).

**Style**
- **U45 · n.** The note listed the signs as "E23 (rw), w, w, d" without saying why the reading has one w. Now "w as its complement, a second w (written, not read: the reading has one w)", as the house rule for a spelling-only w.
- **U63, U64 · n.** The notes said "my property" where `l` and `i` (after pass 1) say "my things" for ḫt. Now "my things" in both notes.

**Counts (units): 30 units checked; outright wrong in 2 (U36 gloss tense, the 13 missing glosses); major 0, minor 3, style 2.**

### Changes: glossary (B keys)

All 41 entries were checked against every use in units.json (all their uses are in 35–64) and against the signs. Each of the 12 broadenings keeps the known entry whole + " · " + the new sense (asserted), and each fits its uses: imntt (U35 imnt), siꜣ (U36 noun, participle, sḏm·f), ꜥꜣ (U37, U38 adjective; U43 the verb with the speech classifier), nḏ (U39 nḏ rꜣ), mrwt (U42, U57 'love'; U60 'wish'), ist (U44 is), sšmw (U46 sšm), m-sꜣ (U48 'after'; U64 'over' (?)), ꜣḫt (U56), nftft (U50), st (U36, U37 pronoun; U45, U55, U59 ist 'place'), špss (U62 adjective).

**Minor**
- **qmd (doubt).** "reading and sense uncertain" was wrong for the reading: q, m, d are clear in the print and Maspero reads the same consonants. Now "qmd — to think out, devise, contrive (?) (verb; with the man with hand to mouth as classifier; Maspero qâmadou 's'affliger, prendre le deuil'; the reading is his too, the sense uncertain)".

**Style**
- **idḥy.** "Delta-man" (see U47). Now "one of the Delta marshes, a man of the Delta (noun m.; nisba of idḥw …)".
- **tnw (doubt).** "number, count; each, every (?) (noun; …)" called "each, every" a noun sense. Now "number, count (noun) · with a noun, each, every (?) (…) · a second word of the same spelling: where? (interrogative adverb)".

**Counts (glossary): 41 entries checked; outright wrong 1 (qmd); minor 1, style 2.**

**Total pass 2 (b): major 0, minor 4, style 4.**

### "__doubts__" in the B keys: decided (the block is left for the coordinator to delete)
- **tnw.** Kept as a new top-level entry with two words: 'number; with a noun, each (?)' first (Maspero 'comptes, nombres: tout ce qui', and the only sense that fits U42), and Ani's published 'where?' as a second word of the same spelling. Grammar reworded (above).
- **ḫmt.** Agreed: the known entry already has "three · a second word of the same spelling: to think, expect, intend"; U44's morph gloss picks "think". No broadening needed.
- **rwd.** Kept. The lion E23 gives rw, not the ꜣ of Maspero's aoudou; the walking legs and r 'from' point to a verb of motion, not rwḏ 'be firm'. Ani's rwd 'be firm' (a spelling of rwḏ) stays as a second word of the same spelling; U45 now has a morph gloss that picks the first and says it is not rwḏ.
- **qmd.** Kept 'think out, devise, contrive (?)', with Maspero's 's'affliger' in the entry: the speech/thought classifier and the object s (the flight) want a verb of thinking out. Only the "reading uncertain" clause was wrong (above).
- **ḏꜣtyw.** Kept as Maspero's zaâtiou (?), with (?) in `l`, `i`, note and entry. The bird's own values (pꜣ, ḫn) give no word for people that suits the line, and the entry already says the value ḏꜣ is his.
- **ḫꜣt.** Kept 'marsh, marshland (?)', resting on Maspero's khâît. The signs (M12 ḫꜣ, w, t, place classifier, strokes) give ḫꜣt, and the place classifier and the parallel with idḥy support a kind of land. The (?) stays in the entry; the U47 note records that the word is printed from PR l. 66.
- **šd** is an A key (A_units_0_34), and its doubt concerns unit 15's 'read out'. From this half only U35 uses it ('who rescues (?)'), and the entry's first sense, 'take, take away; to rescue', covers that. Not touched.

### Findings refused
- **U54 "Ra has put the fear of you throughout the land, and the dread of you in every foreign land."** Upheld as pass 1 left it. It is the literal of di·n rꜥ snḏ·k ḫt tꜣ ḥryt·k m ḫꜣst nbt, a formula; any English for it will look the same.
- **U48 "I was not afraid; no one ran after me."** Upheld. "No one ran" is the plain English of the impersonal n sḫs·tw "one did not run"; a stiffer wording would only avoid a likeness by giving up real English.
- **U60 `i` "a homecoming (?)" for iwt "a coming".** Kept: the (?) and the note give the reasoning, and the context is the return. `l` keeps "a-coming".
- **U43 n ꜥꜣ ṯnw n·k rendered as a present.** Kept. The note takes ꜥꜣ as the verb 'be great' denied, not as an n sḏm·f of the past. With an adjective-verb, the present reading ('Tjenu is no great thing to you (?)') suits the comparison that follows (iw·s mitt ṯsmw·k), and the (?) is there.
- **`say` of s 'man' (`se`) beside the pronoun s(y) (`es`).** Left as drafted: the published parts have both forms (sinuhe-01 `se`, sinuhe-03/04 `es` and `se`). The coordinator may settle one.
- **rdwy·i `redwii`.** Kept: it follows sinuhe-02 and the rule (w before a vowel). sinuhe-04 has `reduii`, so the published parts differ.

### For the coordinator
1. **"__doubts__"** is untouched; delete it after both pass-2 scripts have run. All B-key doubts are decided above.
2. **šd's doubt** belongs to the A reviewer. U35's use fits the entry's first sense whatever they decide.
3. Pass 1 (b)'s points 1 and 2 still stand: w288 (D46 for the bolt in ḏs·f) and the forearms coded D36 where the sense wants D37 (w313, w414, w476, w490) are upstream sign-code decisions that units.json cannot make.
4. selfcheck.py looks for multi-sense entries only in known-lemmas / Ani, not in gloss.json. pass2_b.py checks against gloss.json too, so its warning list should be the one to trust for 35–64 (it printed none).
