# popol-vuh-038: review

## Pass 1

### What I read
- conventions.md in full, including the house renderings table and "The modern-letters toggle"; runbook.md (ACTION draft, Reviewer); ../run3/RUNBOOK.md §2 "Reviewer".
- packet.md (the pinned text and the establishment log), establish-log.md, drafter-notes.md, cut.py, groups.py, units_src.py, make_units.py and units.json (58 units).
- 037's and 036's review.md, which bind, and the QUESTIONS.md entries for 033–038.
- For consistency: the published 001–037 and popol-vuh-glossary.json.
- Brasseur 1861, OCR lines 35250–35910: book 4, the prayer, the end of chapter 11 and chapter 12 (the Cavek genealogy and the nine great houses), with the K'iche', the French and the footnotes.
- Page images 0119–0122, each looked at whole at 40%. I enlarged crops (ImageMagick, 1.5–4×, normalised) at these places:
  - 0120 ll.1–14 (chaꜩiloh, ziquiy, chayaa, ꜭaxtoconel, catovic, que a yatah);
  - 0120 l.20 (aulix);
  - 0120 l.28 (chuvi … chui puch);
  - 0120 ll.31–35 (lochal ×2, Ꜫalel, chireꜫalixic);
  - 0121 l.1 (xqui ꜩuba xqueleꜫah c ahauarem);
  - 0121 ll.11–12 (chutin);
  - 0119 foot (Acarroc) and 0119 l.16 (037's locbal), at 40% only;
  - 0122 whole (the genealogy and the houses).

I opened and recalled no modern translation.

### Edits
- I made every edit in units_src.py by script: exact substring replacements, each asserted unique (15 replacements). The pre-review file is units_src.pre1.py.
- make_units.py printed `OK: 58 units, 36 paragraphs, 804 words, longest 30 (U27); paragraph starts at U1, 11, 13, 15, 17, 19, 23, 26, 27, 28, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 44, 45, 46, 47, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58`.
- No `mt` changed and no `t` changed. cut.json and groups.py are untouched. I did not touch gloss.json.

### Checks run
- **mt against the published parts (by script, 001–037, case ignored).** Only four forms differ from every published value: ꜩiloh tziloj, cual kual, choquic chokik and vac waq. All four are deliberate and justified by sense, as the drafter says. Where a form has several published values, the choice fits the sense in each place:
  - chi chi / chik / chi';
  - ca ka / qa; cab kab' 'two'; xe xe' 'root' / xe 'they';
  - caam k'a'm 'vine' / Kaam in the name; choc chok 'enter' (U4) / choq' 'weep' (U12); oquic okik;
  - xcah xqaj; xcam xk'am 'taken'; cac kak; ha ja.

  ꜩucuh tzuquj follows the house row (ca ꜩucuh … mt tzuquj), although most published occurrences of the verb 'seek' have tzukuj (see "For the owner").
- **Restorations, by hand against the letter rule.** These rest on certain words, the house or published names:
  - the certain words, and Q'ukumatz, K'iq'ab', Q'alel;
  - Akarok for Acarroc (rr = r, the house word); K'okawib' for Cocauib; Yaki for Iaqui.

  Everything else is respelled by the letters, as the drafter lists it. The new forms show no invented glottal stops.
- **House renderings.** These match:
  - the fast counts, nine / thirteen / seventeen score days (?) in U11, as 037 R4;
  - the prayer's opening 'Ah' (025), Pizom Q'aq'al, Tohil / Auilix / Hacauitz, xe che / xe caam, vpam cah / vpam vleu, xa zac / xa amac 'only light, only peace (?)', Cabauil 'god';
  - ꜩucul / cool and ꜩucuh / coon, meuahic, cal qui ꜭahol, patan, ahauarem, the four titles, chuti amac / nima amac, zivan tinamit, rahil 'price (?)', xquelecah, ꜫaꜫal tepeual, naual ahauab;
  - Cucumaꜩ → Q'ucumatz, Quicab, Cotuha, Ztayul, Conache, hutacle / cahle / role / vacle, nimha, chinamit, ꜭaholaxel, ahpopol, Nim Chocoh Cavec, Lolmet Quehnay, Popol Vinac, Yaqui.

  One departure is changed (change 13, Cocauib). No `l` or `i` has "Quiche" for the people, or Gucumatz, 'king', 'magic' or 'slaves'.
- **Couplets in `i`.** All are kept as couplets:
  - every couplet of the prayer (ꜫanal / raxal, mial / ꜭahol, ꜩiloh / maquih, ꜭazeic / vinaquiric, poc / vinaquir, ꜩucul / cool, the four pa- places, xe che / xe caam, the three me- couplets, chiquih / chi qui vach, il / ꜩap, raxa be / raxa hoc, a cuil / av iꜩmal, cha chi / cha vach, the two Hearts, pam cah / v pam vleu, cah ꜩuc / cah xucut, xa ta zac / xa ta amac);
  - the three fast counts, ꜩuba / quelecah, ticaric / nimaric, choquic / camiheic, leel / tazel, the two vachin lines, and the pairs of names.
- **Grammar labels.** I checked every one against its form:
  - ch- + a- 'may you'; tah 'the wish'; me as m(a) + e (a guess, said so);
  - -ic nouns; -ix / -ax / -ex passives (recalixic, hiꜩaxic, xyaquex); -ih verbs (meuaih, patanihic); -n on xtiquiban (as 036 R10);
  - -ol / -el agents (yaol, ꜭaxtoconel); r- / c- / qu before a vowel; que = k- + e; xe absolutive; the ordinals r ox, r o, v vac.

  All hold.
- **Brasseur quotations.** I checked every French quotation and every K'iche' spelling attributed to him against the OCR:
  - the prayer's French and his notes (1)–(4) (Acarrok, atoob, qaxtokonel, the rays / hair, xa-ta zak);
  - logbal, r'ekalixic, De deux en deux, Tuhalaha, tzubu, guhcab, tuvic, quval, qubul-chactic, x-qu'elegah;
  - the chapter-12 French, the genealogy notes (Iztayub and the euphony, Xtayub, Huit-Lianes, Sept-Température, Cavatepech and Ximénez's 'Adornado de Argollas', Oxib-Quieh and Beleheb-Tzi, Donadiu / Tonatiuh, the burning or hanging, Tecum and Tepepul, 1558);
  - Cuha 'maison gardée', Tziquina 'maison des oiseaux', the titles' French, and his omission in U48.

  All hold, except that the U20 note's "jambes (ou tibia) de …" hid his one gloss of tuvic (change 11).
- **Cross-references, by script.** I checked:
  - 001 (v xe oher ꜩih, vxenabal, xchicatiquiba, cah ꜯuc / xucut) and 024's cah ꜩuc;
  - 002 ziquiy and the ꜩucul / cool pairs (001–003, 024);
  - 012 hoxol; 025 raxal be / hoc; 029's nations and Yaqui Tepeu; 032 qu izmachi;
  - 033 and 034's Ꜭocavib / Cocaib; 035 U62 vachin; 037 U33 naual ahau; 037's recaleh, reꜫalem and locbal.

  Two are wrong: U13 (037's couplet, change 5) and U20 (honey in 024, not 032, change 10).
- **Establishment log.** Every item is in its unit's note, at the units the drafter lists.
  - The README 5b note (U22) opens in the required form: "The manuscript has cotuh, a misprint for Cotuha, corrected here". On 0121, `cotuh chu-` is confirmed.
  - The line references I counted agree with the log (lochal 0120 ll.31–32).
- **(?) between `l` and `i`, by script.**
  - U14 had its two guesses unmarked in `l` (change 6).
  - The le 'generation' lines mark (?) in `i` only at the first mention (U32), and taz is marked every time. I let this stand (R4).
- **About.** It agrees with the units, except for one dropped doubt and the Cocauib name (changes 1, 2).

### Changes (unit · field · severity · what was wrong · what was done)
1. **about · minor.** The about read "through Cocauib", against the house name (see 13). Now "through K'ocavib".
2. **about · style.** "went in two by two" dropped the doubt marked in U14 (E ca cab 'two by two (?)'). Now "went in two by two, it seems".
3. **U9 · n · minor.** The note did not say that the hand seems to write `aulix` (0120 c. l.20), against the pinned Auilix: a-u-l-i-x with a mark above the i, as in 030's established Aulix. The note now says so. `t` is unchanged; see "Establishment".
4. **U12 · n · minor.** The note did not say that the second chuvi is written `chui` on the image (0120 c. l.28). Enlarged, the first word has c-h-u-v-i and the second c-h-u-i. The note now says so; see "Establishment".
5. **U13 · n · minor.** "037 U36 has the same couplet, lochal … locbal" was false. 037 U36 reads `locbal ꜩac, locbal pu ahauarem`, both with b. Now "locbal … locbal".
6. **U14 · l · style.** `l` "They two two … its-being-borne" gave as certain what `i` and the note mark as guesses. Now "They two two(?) … its-being-borne(?)".
7. **U14 · n · minor.** The note said only that the letter "could be ꜫ". Enlarged (0120 c. l.35), it is the hand's ɛ, the same shape as the Ꜫalel two lines above, and unlike the plain c of `cacab` on the line between. The note now says this, and that reꜫalixic (037's reꜫalem) is the likely reading. See "Establishment".
8. **U16 · n · style.** "The nations as in 025 and 029 (house;": no house row covers Tamub, Ilocab and the rest. Now "(published;".
9. **U18 · n · minor.** The note gave xquelecah with no comment on the letter. Enlarged (0121 l.1), the letter before `ah` is the hand's ɛ, the tresillo, and it differs from the plain c of `c ahauarem` straight after it. Brasseur prints x-qu'elegah, his g being our ꜫ. The note now says so, and that xqueleꜫah (the eleq' 'steal' of 019) is the likely reading. See "Establishment".
10. **U20 · n · minor.** "the cab 'honey' of 032" was wrong; the published cab 'honey' is 024 U13. Corrected.
11. **U20 · n · minor.** Brasseur's note was quoted "jambes (ou tibia) de …, jambes avec émeraudes, avec perles". The ellipsis dropped "poignée", his only gloss for tuvic. Now quoted whole, with "'legs (or shin-bones) of handle (?)'".
12. **U20 · n · style.** The note gave no Brasseur spelling for cual. It now says that he prints quval, with his q, our ꜭ, the letter of the published k'wal. This is useful because the toggle keeps kual by the letters.
13. **U32 · i, n · minor.** `i` "Cocauib" departed from the house:
    - Row 273 gives "K'ocaib, K'ocavib … (Ꜭocaib (Cocaib) …)", and 034 rendered plain-c Cocaib "K'ocaib".
    - Cocauib differs from Ꜭocavib only in plain c for the cuatrillo and u for v, both letters of the same value in this hand.
    - So this is 036 R1's case (one man, one name, as Q'ucumatz for plain-c Cucumaꜩ), not 036 R2's (letters that differ).

    `i` is now "K'ocavib". The note says the name is printed as written and that the English and the toggle give K'ocavib, K'okawib' (house). `l` keeps the written form, as 034 did.
14. **U37 · n · minor.** The note took the log's view as settled: "no separate v 'its' is written". But vvc can be v 'its' + vc 'seven':
    - vclahu (U11) writes vc for seven;
    - every other line of the list has v / r 'its' before the number;
    - Brasseur prints u vuk-hal.

    The note now gives this possibility. The word division is a matter for the establisher.

Pass 1: 0 major / 10 minor / 4 style, in 14 numbered changes (change 13 covers two fields) made with 15 replacements.

### Findings refused (with the reason)
- **R1. Acarroc mt Akarok (Q5).** Stands. rr is no K'iche' sound: it is Ximénez's spelling of the r of the house word Acaroc. The published mt is reused, as conventions require where the sense is the same.
- **R2. ꜩiloh tziloj, against 015's tz'iloj (Q5).** Stands. The sense here differs and is not known, so the letters are respelled and nothing is restored.
- **R3. Tepeu Iaqui in `i`, mt Yaki.** No change. i for y is one letter value, but the house keeps variant name spellings as written in `i` (Ztayul / Iztayul, Coaviquib, Aꜩih Vinac). Only Cocauib has a house row that names the restored form.
- **R4. (?) on le only at first mention in `i` (U33–U45).** No change, following the 033 (5) precedent. The sense 'generation' is also carried by 036's cahle / role / vacle (house). taz, a different word, stays marked every time.
- **R5. The U12 reading of `ta xqui ban qui patan huhun chi ahauab` (Q4).** Stands. huhun chi ahauab in apposition to the subject is good K'iche' word order. Brasseur's people-as-subject reading needs a word for 'to', which the text does not have. The doubt is marked, and his reading is in the note.
- **R6. U1 `l` "Ah(?)" against the house `l` "Alas".** No change. The house row allows 'Ah' at the head of a prayer (025), and the (?) in `l` is harmless.
- **R7. Cha ya a as two words (Q1).** No change to the units, because `t` is pinned. See the ruling below.
- **R8. ꜭaxtoconel, canoc, catovic (log letters).** No change. On the crops these are genuinely ambiguous (ꜭaxtoꜭonel's second letter, canoc's hooked first letter) or show plain c (catovic). The log's choices stand.
- **R9. lochal (Q2).** No change; see the ruling. Enlarged, 0120 ll.31–32 has the open-arched h, the h of `ch ahauarem` below it, both times.
- **R10. Generation counts (Q7).** Note only, as drafted.

### Rulings on the drafter's questions
1. **`Cha ya a` / `chayaa` (U4).** The hand has `chayaa` as one run (0120 l.7, confirmed). Two lines earlier the same hand writes `chayatah`. Ximénez's doubled vowel is his glottal stop (conventions), and the verb is ya' 'give'. So the run is most likely cha yaa, one word, ya'. **Recommendation to the owner / establisher:** re-pin `Cha yaa` (word division is ours). Then U4 loses one mt token (`ya a` → `ya'`), `l` drops "(a)", and the note drops "the second a is left unrendered". Until then the drafted units stand.
2. **lochal (U13).** Keep `lochal`: the image has h both times. 037's `locbal` (0119 c. l.16) looks the same as this word even at 40%. The owner may want 037's reading looked at again. That is not this part's call. 'price (?)' stands.
3. **Variant names in the toggle.** One rule, which the drafter's choices already follow: restore the published form where the variant differs only in letters of the same value in this hand (c / ꜭ in a certain name, u / v, i / y, rr / r). Respell by the letters where a sound differs (Rabineleb e / a, Tuhalaha's extra a). So K'okawib', Yaki, Akarok, Rab'ineleb', Tujalaja. In `i`, the same rule applies only where a house row names the restored form (Cocauib → K'ocavib, change 13).
4. **U12 patan.** The lords' duty, marked (R5).
5. **ꜩiloh, Acarroc.** As drafted (R1, R2).
6. **xe 'root' as xe'.** Stands. 035's mixed values can be brought into line by the owner; this is not a blocker.
7. **The generation count.** Note only (R10).

### Establishment (for the owner / orchestrator)
Two letters are clear on the image, and the pinned text has them wrong. Both are of the 037 `xenabic` kind:
- **0121 l.1, U18: `xquelecah` should be `xqueleꜫah`.**
  - In the crop (0121 x 500–1600, y 250–360, at 1.5×) the hand has `xqueleɛahcahauare`. The letter before `ah` is the ɛ-shaped tresillo, while the `c` of `c ahauarem` straight after it is a plain c.
  - Brasseur prints x-qu'elegah, his g being our ꜫ, so he agrees.
  - The log does not list the word.
  - On a re-pin: U18 mt `xkelekaj` → `xkeleq'aj` (the published eleq'ik, releq'axik, 019 / 030). The note's last sentence on the letter can become "with the tresillo (house xquelecah, written so in 030)". The house row 238 could add "xqueleꜫah (038)".
- **0120 c. l.35, U14: `recalixic` should probably be `reꜫalixic`.**
  - In the crop (0120 x 780–1380, y 2770–2970, at 2.5×) the letter after `chire` has exactly the shape of the ɛ of `ꜫalel` two lines above, and not the plain c of `cacab` between them.
  - The log noted the doubt but followed Brasseur's k. Under the runbook, though, the image decides and Brasseur only breaks a tie between ambiguous shapes, and this shape is not ambiguous.
  - On a re-pin: U14 mt `rekalixik` → `req'alixik` (037's reꜫalem req'alem). In the note, "ecal" becomes "eꜫal" and the letter sentence is dropped.

Two doubtful readings, not certain slips:
- **0120 c. l.20, U9: `Auilix`.** The hand seems to write `aulix` (a-u-l-i-x) with a mark above the i (crop x 690–1020, y 1690–1810, at 4×). 030's established text has Aulix 14 times (mt Awlix). If the establisher reads aulix, U9's mt becomes `Awlix`, as 030; `i` stays Auilix (house).
- **0120 c. l.28, U12: `chuvi puch` (second).** The hand seems to write `chui` (crop x 400–1500, y 2330–2440, at 1.5×), whereas the first word in the line is clearly `chuvi`. Brasseur has chuvi both times. On a re-pin, mt `chuwi'` → `chui` by the letters, or kept as chuwi' if it is ruled the same word.

Also for the owner:
- **0122 / U37: word division `vvc hal`.** v vc hal ('its seventh change') would match the rest of the list and Brasseur (change 14).
- **The ꜩucuh toggle.** The house row has tzuquj, but published 007, 024, 026, 028, 030, 031 and 034 have tzukuj for the verb 'seek' (9 times), and tzuquj appears only at 026 U32 and 030 U49 (the 'provider' sense). This part follows the house (U15). The difference between 'seek' and 'provide' may be intended; the owner may want it stated in the row.

### House renderings (changes to the drafter's candidate rows)
- **The genealogy names row:** Cocauib → `i` "K'ocavib" (as house row 273), mt K'okawib'. It should not be listed among the names "kept as written" in `i`.
- **The lochal row:** "037 lochal / locbal" should read "037 locbal".
- **The xquelecah row (238):** if 0121 is re-pinned, add xqueleꜫah (038), mt xkeleq'aj.
- The other candidate rows stand after pass 1.

## Pass 2

### What I read
- conventions.md (house renderings, toggle, Glossary), runbook.md (Reviewer, Glosser), ../run3/RUNBOOK.md §2; packet.md as re-pinned (e3f9845b1dda), drafter-notes.md, pass 1 above, units_src.py, units.json, gloss.json, novel-forms.json; 037's review.md (pass 2); popol-vuh-glossary.json and the published 019, 030, 035–037 where a cross-reference needed it.
- Brasseur OCR at the two re-pinned words: he prints `chir'ekalixic` (his k, our plain q) in U14 and `x-qu'elegah` (his g, our ꜫ) in U18.
- I opened and recalled no modern translation.

### Re-pin sync (the routine's action on pass 1's two slips)
- units_src.py, by script (exact unique replacements, asserted; the file before this is units_src.pre2.py):
  - **U14 · mt** `rekalixik` → `req'alixik`; **n** now describes the re-pinned reꜫalixic: r- + eꜫal (037's recaleh, reꜫalem) + -ix + -ic, toggle req'alixik as 037's req'alem; the tresillo on 0120 c. l.35, unlike the plain c of cacab; Brasseur's r'ekalixic with his k; "the established text was corrected from the image in this firing, as 037's xenahic".
  - **U18 · mt** `xkelekaj` → `xkeleq'aj`; **n** now describes xqueleꜫah: the house xquelecah (030) written with the tresillo, toggle xkeleq'aj; the tresillo on 0121 l.1, unlike the plain c of c ahauarem; Brasseur's x-qu'elegah, his g our ꜫ; corrected in this firing, as 037's xenahic.
- gloss.json: key `recalixic` replaced by `reꜫalixic` (req'alixik); `xqueleꜫah` (xkeleq'aj) added (xquelecah had no entry, being a known form). Every one of the 79 forms in the regenerated novel-forms.json has an entry, and there are no extra keys.
- aulix (U9) and chui (U12) stay notes only, not re-pinned.

### Checks run (by script)
- **gloss modern form = unit mt**, for all 79 novel entries: every entry's head equals the mt the units give every occurrence of that token. For the 18 `__broaden__` entries, the new reading's head equals the mt at the occurrence it covers (caam's two values, k'a'm U3 and Kaam U40, are each covered by a reading).
- **`__broaden__` against popol-vuh-glossary.json**: every value is the old entry whole + " · " + exactly one new reading. No novel key is already in the glossary.
- **All 58 units re-read** for grammar labels, l word by word, l↔i, couplets, house renderings, mt and (?) marking; all gloss entries read against l / i / n.

### Changes (unit/entry · field · severity · wrong · done)
1. **U18 · n · minor.** "the eleq' 'steal' of 019's eleq'ik": 019 publishes eleq'axik (and eleq'ai); eleq'ik is 030's. Now "019's eleq'axik".
2. **U29 · l · style.** `ta choquic` was "when it-enters", a finite verb, where the note (and the house of U14) takes choquic as ch- + oquic, a verbal noun, parallel to chi camiheic 'dying'. Now "when (ch-)entering, when (chi) dying".
3. **gloss iaqui · minor.** "in the title Tepeu Iaqui, the name of a great house": Tepeu Iaqui is the lord's title; the house is unnamed (U57). Now "the lord of the ninth great house of the Caviquib".
4. **gloss tuic · minor.** The gloss kept the ellipsis "jambes (ou tibia) de …" that pass 1 (change 11) removed from U20's note, hiding Brasseur's only gloss of the word. Now "'jambes (ou tibia) de poignée' gives it as 'handle (?)'".
5. **gloss donadiu · minor.** The entry gave "the Spanish captain who came against the K'iche'" as the text's sense; the text says only that Donadiu came, and the identification is Brasseur's (as the about and U43 attribute it). Now "a name: the one who came when Oxib Quieh and Beleheb Tzi were reigning … (Brasseur's note: Tonatiuh … Pedro de Alvarado, the Spanish captain, his)".
6. **`__broaden__` a · style.** The new reading said "a single word ya'a 'give'", against U4's note and pass 1 ruling 1 (yaa = ya'). Now "a single word yaa, ya' 'give'". The old glossary entry is unchanged in front of it (verified).

Pass 2: units 0 major / 1 minor / 1 style; gloss 0 major / 3 minor / 1 style. Plus the re-pin sync above (U14, U18 mt and n; two gloss keys), done as directed, not counted as findings. make_units.py: `OK: 58 units, 36 paragraphs, 804 words, longest 30 (U27); paragraph starts at U1, 11, 13, 15, 17, 19, 23, 26, 27, 28, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 44, 45, 46, 47, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58`.

### Findings refused (with the reason)
- **P2-R1. U50 l "Bird House" beside U49 l "Cuha".** No change: l glosses the transparent parts of a title or name and keeps the rest (house row 314); ꜯiquin 'bird' and ha 'house' are known, cuha is not.
- **P2-R2. "generation" without (?) in `i` from U33 on.** No change: pass 1 R4 (033 precedent), and the gloss `le` carries the (?).
- **P2-R3. gloss xyaquex "(inferred)" against "(?)" in the units.** No change: both mark the reading as not certain, and the root yac 'lift' is inferred, which is what the label says.
- **P2-R4. gloss xata "(?) only" while U19's `i` "only so" is unmarked.** No change: the gloss is general to the form, and U17 marks it; the sense 'only' is secure from xa, the doubt is about ta written with it.
- **P2-R5. aulix (U9), chui (U12).** Notes only, as directed; not re-pinned.
