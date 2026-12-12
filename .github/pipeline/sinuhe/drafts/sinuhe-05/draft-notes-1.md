# sinuhe-05, half 1 (packet w0–w249, Maspero p. 16 l. 2 – p. 18 l. 2): drafter's notes for the reviewer

Output: `scripts/words-1.spec` and `scripts/units_text_1.py` (TITLE, PART, ABOUT for the whole part).
`HALF=1 python3 build.py` writes `units-half1.json`: 35 units, 250 words, 872 signs.
`HALF=1 UNITS=units-half1.json python3 selfcheck.py` reports:
- self-check errors: none;
- validator: one error, the expected one (the other half's signs are missing from sign 872 on);
- no multi-sense lemma is left without a morph gloss.

`build.py` and `selfcheck.py` were not edited.

## Part name, title and ABOUT
- PART: "The end of the decree and Sinuhe's answer (Maspero pp. 16–20)".
- TITLE: "The Story of Sinuhe — The end of the decree and Sinuhe's answer".
- ABOUT: written from the packet's French through w507. It covers the burial the decree promises, the reading of the
  decree, the letter (gods, the flight not planned, "like a dream"), and the day in Iaa handing over goods to the
  children. The second drafter should check that ABOUT matches their reading of p. 19 (the flight "like a dream", the
  king's pleasure).

The packet header says "pp. 15–19", but its own source line says pp. 16–20. I used pp. 16–20.

## Units
The units are cut by sense: no verse-points are printed. `p: true` is set on:
- the first unit (the decree goes on from sinuhe-04's smrw);
- the narrative (spr·n wḏ pn, p. 16 l. 12);
- Sinuhe's words to himself (irt nn mi m, p. 17 l. 2);
- the heading of the reply letter (mitt n smi, p. 17 l. 5).

The decree ends at iwt·k (w94). Sinuhe's speech ends at m ẖnw (w151). The letter runs from w163 into the second half.
The list of gods (w187–w224) is the subject of di·sn (w225), and the unit notes say so.

## Joins and splits
- w85+w86 → ḏr·k. The Glossaire reads one word, zârou-k, with the cord as its uncertain classifier (packet UNSURE).
- w88 split → nꜣ (N35 G1) + ꜣw (F40 G43 Z1). The q cut is clean ("0:1" | "2:3-4").
  - Maspero's single word nâîou "largesse (?)" gives no sense.
  - Read as "iw nꜣ ꜣw ḥwt tꜣ", "this tramping of the earth has gone on long" (?).
  - Please check: this is the boldest division in the half.
- w76 is kept as one word, "bs tw" (verb + dependent pronoun). The q stacks W15 with X1 ("2:3"), so the group cannot
  be cut between them.

## House points applied
- **Forearm of rdi / di coded D37 by sense.** Applied at w39, 79, 105, 111, 146, 225 and 234, and said in each note.
- **Spelling-only w / extra signs.** These keep their tr, are left out of the reading, and are named in the note:
  - the w of wḏ (w96, w156);
  - the second w of smsw (w200);
  - the second ꜣ of bꜣḥwt (w6) and the ꜣ of wnḥt (w21);
  - the two reeds of šnbt (w115);
  - the extra reed of inmw (w81).

  The ꜥ that this print writes with ḥm follows sinuhe-01/03: it is coded P:ꜥ and not read, in ḥm (w135) and nḥm (w139).
- **Numbers are words.** w197 psḏt·f: N9 is coded P:psḏ, the nine strokes Z15H are coded N:psḏ, and `say` is
  "pesedjetef". There is no figure anywhere.
- **Names.**
  - sꜣ-nht "Sinuhe", mnṯw "Montu", ḫꜣst / ḫꜣswt "foreign land(s)", ẖnw "the Residence": as before.
  - New gods and places: Amun, Sobek-Ra, Hathor, Atum, Sopdu, Neferbau, Semsu, Horus the Easterner, Min, Wereret, Punt,
    Nut, Haroeris-Ra, Ta-meri (rendered "Egypt"), the Great Green (wꜣḏ-wr), Thebes (wꜣst, said Waset as in Ani).
  - `say` for ḥr-wr-rꜥ is "Horwer-Ra" (coined; please check).
- **Restored signs.** Each is marked with ! on the sign(s) the footnote names:
  - V28 of bꜣḥwt (w6, n. 2);
  - i n r of inr (w65, n. 4);
  - im (w128, n. 2);
  - the Z3 strokes of nbw (w220, n. 3);
  - N35A of wꜣḏ-wr (w224, n. 4);
  - f n d of fnd·k (w229, n. 4);
  - Y2 and the first Z2 of ꜣwt-ꜥ·sn (w233, n. 4).

  F39 of imꜣḫt (n. 3) is Maspero's reading of signs that are present, so it is not marked. The double n of w105 / w116
  (n. 1) is a variant only.
- **Packet UNSURE items.** Each is dealt with in its note:
  - M26 in qâmâou: read šmꜥw "musicians", by the sign.
  - The zârou-k split: joined, as above.
  - D36 N35 on p. 17 l. 3 (w126): read n "for", with the arm not read (?). The note gives ꜥn "again" as the
    alternative and says why it is refused.
- **Misprint rule.** Not applied: no sign group gives impossible Egyptian. Where the print's letter differs from the
  usual spelling, the reading follows the print and the lemma keeps the dictionary form. The cases:
  - ṯni / tni (w4);
  - sft / sfṯ (w20);
  - sfꜣ·tw / sfṯ (w58);
  - ḫsbd / ḫsbḏ (w36);
  - ḫꜥs·t / ḫws (w63);
  - sꜣṯw printed with t (w110);
  - thꜣ·n / th (w129);
  - tm / itm (w195).

## Least certain readings (all marked (?) in l / i / n)
1. **w87–w94: iw nꜣ ꜣw ḥwt tꜣ / mḥꜥ ḥr ḫꜣwt iwt·k.** The w88 split (above) is uncertain. The first sign of w91 (coded
   V12, a figure-eight loop) is read mḥ after Maspero's maḥaâou, and mḥꜥ is not a word I can confirm. iwt·k is read as an
   exhortation, "come!". The end of the decree is the weakest stretch of the half.
2. **w85+86 ḏr·k "your wrapping (?)".** This is Maspero's zârou (?); the verb is otherwise unknown. ir·tw ḏr·k is taken as
   a clause of time.
3. **w50 nwyw "mourners (?)" and w209 nwy.** The unknown outline sign (coded O40) is read as a cursive w in both (?). In
   nwy it stands before the pot nw.
4. **w41 msgt "sledge (?)".** Maspero has a tree ("sapin (?), cyprès (?)"). The sense comes from the oxen that draw it,
   and the forearm-like sign is taken as a classifier.
5. **w21 wnḥt "wrappings".** w + G21 (nḥ) + ꜣ + t + cloth is read as the word for clothing usually spelt wnḫ. Maspero
   has ouîtou "bandelettes", which gives the sense. The lemma key is wnḫw.

Also uncertain, and noted in the units:
- w207 ḏꜣḏꜣt: the pot nw and the shaft (coded O29) are not read.
- w236 nḥḥ: the bird is coded G1 but read nḥ, by the word (the last part had G21). Its tr is "nḥ"; please check this
  against the house practice on tr.
- w62 wḏw "stelae": by the coded sign O26; Maspero reads anouou, i.e. iwnw "pillars".
- w63 ḫꜥs·t: the stative t is used of a plural.
- w16 wḏꜥ·tw: "set apart". Maspero has "tu es pesé".
- w7–w15: sḫꜣ n·k / sbi n·k are taken as imperatives with a dative. Maspero has sḏm·n·f; the n·k groups stand apart,
  unlike šꜣꜥ·n·k / fḫ·n·k.
- w103 šd: "read out". Maspero has "délivré, remis".
- w113 sš: "spread open". "Pass over" is also possible.
- w147 irt·i after rdit: the t is unexplained.
- w167 rḫt: an infinitive with t.
- w204 imḥt: the place name.
- w222 iww: M4 is read as i.
- w242 wḥm: a passive sense without tw.

## Lemma choices for the glosser
- **New keys, not in known-lemmas.json** (selfcheck lists 56). Several exist in the Ani glossaries with another sense; the
  morph gloss gives this part's sense, and the glosser should add the second word:
  - is "indeed" (Ani: tomb · indeed);
  - tni "grow old" (Ani: Thinis);
  - bꜣḥ "virility" (Ani: presence);
  - bs "inter" (Ani: flame);
  - šmꜥ "musician" (Ani: Upper Egypt);
  - imn "Amun" (Ani: hide);
  - wꜣs "dominion" (Ani: sceptre);
  - wrrt "Wereret" (Ani: crown);
  - imḥt (Ani: region of the world below);
  - ḥr-wr (Ani: an assessor god);
  - ꜥbꜣ "offering-stone" (Ani: pass through);
  - ẖꜣt with the M12 spelling;
  - ḥtp "offering";
  - tpy "who is over".
- **Known keys given a new sense by morph gloss:**
  - wi "mummy-case" (second word);
  - sr "ram" (third word);
  - ḏr "wrap (?)" (second word);
  - wḏ "stela" (second word);
  - kꜣ "ox";
  - šni "encircle" (second word);
  - sfṯ: used for both the oil (w20) and "slaughter" (w58), two words of the same spelling;
  - ḥr: Horus, at w193, w201, w211;
  - iw "island";
  - rꜣ "door".
- **Keys that are possibly new words:** msgt, nwyw, mḥꜥ, ḏrḏry, m-ꜥ (compound preposition), nꜣ (the Ani entry is
  "these, those"), nhm.
