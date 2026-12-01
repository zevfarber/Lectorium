# popol-vuh-035: review

## Pass 1

I read all of conventions.md, including the house renderings table and "The modern-letters toggle". I also read:
- the Run 3 RUNBOOK §2 "Reviewer" and the work's runbook.md (ACTION draft, Reviewer);
- packet.md (the pinned text and the establishment log), drafter-notes.md, cut.py, groups.py, units_src.py, make_units.py and units.json (68 units);
- 034's and 033's review.md, whose rulings bind.

For consistency I used the published 001–034 and popol-vuh-glossary.json. I read Brasseur 1861 (OCR lines 33195–34045: book 4, chapter 7 and the first half of chapter 8, the K'iche', the French and the footnotes) to check meaning and every quotation of him. I opened three crops of the page images, for the drafter's Q1 and Q7: 0110 ll.8–14 (ruq, Xeꜭha), 0112 ll.9–22 (ruq twice, chuꜭhaxic, xe cha) and the foot of 0113 (correction 8). I opened and recalled no modern translation.

I made every edit in units_src.py by script, with exact substring replacements, each asserted unique (21 replacements). I regenerated units.json with make_units.py, which printed
`OK: 68 units, 28 paragraphs, 1025 words, longest 33 (U56); paragraph starts at U1, 3, 5, 7, 10, 13, 16, 18, 21, 24, 26, 29, 32, 34, 37, 39, 42, 45, 47, 50, 53, 55, 57, 60, 62, 63, 66, 68`.
`t` comes from cut.json, which I did not touch. groups.py is unchanged: every unit is a sentence or a `;` join that keeps a couplet whole, no unit straddles a paragraph, and the title lists are cut at Ximénez's indents. No mt entry changed.

### Checks run
- **mt against the published parts (by script, 001–034, case ignored).** One form differs from every published value: cucah kuk'aj (U35), on purpose (ruling Q-cucah). Where a form has more than one published value the drafter's choice fits the sense: ca ka/qa; xcah xqaj (U2, U16) / xkaj (U19); chi chi/chik; cam kam; quetal qetal; qui k'i (U22, U45, U47, U57, by 034 R2).
- **New forms, by hand against the letter rule.** The restorations rest on certain words or on the house: ruk', kuk'iya / kuk'ia, k'amowab'al, Q'ukumatz (both spellings), K'iataq, K'iche'eb', nuk'b'al / xnuk' (Brasseur nuq = nuꜭ), xk'utux, Ismachi', Q'umarkaaj; the tresillo words (q'aq'wachinik, q'akwachin, q'aq'ar, Q'alel) respell what the hand has. Everything else is by the letters (the drafter's list holds), including chaoj / ch'aojil, Kale, Stayul, wuq (c read as q, nothing restored).
- **House renderings.** These match: ꜫaꜫal, tepeual 'glory and majesty'; pocob; camizanel; amac, chuti amac, nima amac; naual; Ahpop, Ahpop Camha; tinamit 'citadel'; cabauil; chuꜭhaxic; ral v ꜭahol; xcob 'set apart (?)'; Cucumaꜩ → Q'ucumatz; Hacauiꜩ → Hacauitz; Aulix → Auilix; Cavec; Cauiquib as written (034 R1). Two did not (changes 3, 6). naht … xqui ban departs on purpose (Q5).
- **Couplets in `i`.** All are kept: the ꜩelal / cayeual and chaoh / yuhuh lines (U8, U9); zac / amac (U9); the envy couplet (U10); maha … maha pu (U11); the two retal (U12); rumal Ilocab twice (U13); xe telechexic / xe canabix (U20); xe alabilaxic / xe vinaquix (U22); chirih ahau / chirih zivan tinamit (U23); xmaixic / xcutux (U24); the two xma ꜭo vi (U27); xqui puzu / xqui camizah and ꜫaꜫal / tepeual (U31); chiri … chiri puch and rahil … rahil (U35); camouabal / pacubal and the two retal (U37); the three quib (U38); the three oh (U39); ric / il (U41); the three v xe (U44); the houses / the god's house and ta xe vlic / ta xqui tiquilibeh (U45, U46); e qui / e pu ꜩaꜩ, moloxic / hachahox (U47, U48); tem / chacat (U55).
- **Remembered English.** Nothing in `i` reads as a remembered rendering. Every marked phrase is built from the K'iche' or from Brasseur's French, and the notes say which.
- **Establishment log.** Every item is in its unit's note, at the units the drafter lists (start U1, end U68; indents U1, U42, U60, U62, U63, U66, U68; README 5b U31, U56; corrections 1–8; the image-over-Brasseur readings; the divisions; the doubtful title grouping U61, U64). Both README 5b notes open in the house formula ("The manuscript has X, a misprint for Y, corrected here").
- **Brasseur quotations.** I checked every one against the OCR. One was respelled (change 4); two notes were attached to the wrong place (change 2). The rest hold, allowing for OCR noise ('considérabie', 'Grand-Elu de JVihaib').
- **Cross-references.** I checked every "(0NN)" and "(published)" claim by script: vꜩilah (024), lianic (001, 025), Macu xel apanoc (014), coquibeh (030), xcoquibeh (032), xcocotah (027, 028, 034), xꜩacat (033) and ꜩacatahic (012), chuva (009, 018), tiquilibeh (034), Humah, maihah, zahcab (008), harub, xcolotah, tohbal, veeh, rahil (034), nicahal, xoheroc (023), Xoher oc (034), vꜩam, chaquimal and ꜫaꜫvachibal (014), camovabal (027), quetal, ꜩihel, culel (018, 025), roo culel (018), xcah 'they wanted' (014). One was wrong (change 7).

### Changes (unit · field · severity · what was wrong · what was done)

1. **U3 · n · minor (drafter's Q1).** The note said ruq is "ruꜭ, written here with a q". The hand does not have a q: on 0110 (and 0112, twice) it has the same g-shaped cuatrillo as Xeꜭha at the head of the sentence and chuꜭhaxic in U42. The q is the established text's (Brasseur prints ruq, his q = ꜭ). The note now says so and names the other units (U4, U31, U43). `t` is unchanged; see "For the owner".
2. **U41, U43 · n · minor.** U41 gave Brasseur's remark that Izmachi went on being lived in as his note to this sentence. His note here (p. 306, n. 3) says the troubles that drove Gucumatz from Izmachi are told in the next chapter; the "still inhabited" remark is in his later footnote on the bones and skulls (¶20). U43 carried the first footnote as if it were attached there. Both notes now say where each remark sits.
3. **U19, U24, U26, U42 · l, i · minor.** The people were "the Quiche" in `l` and `i` ("the name of the Quiche", "the lord of the Quiche", "the Quiche lord", "by the Quiche"). The published parts never print Quiche in `i` except in the lineage name Ahau Quiche, and this part's about has K'iche'. Now K'iche' in all four (Ahau Quiche untouched).
4. **U37 · n · style.** Brasseur was quoted 'nos remerciements'; he prints 'remerciments'. Corrected.
5. **U37 · i · minor.** "over our daughters and our sons" added a possessive: chuvi ixocal, achihal is 'over womanhood, manhood', with no ca 'our' (Brasseur 'sur les filles et les garçons'). Now "over the daughters and the sons".
6. **U44 · i · minor.** v xe ꜭazlem vinaquirem was "the beginning of life and creation". The house row ꜭazlem, vinaquirem has `i` 'life, all that is made' (025 etc.). Now "the beginning of life and of all that is made".
7. **U51 · n · minor.** "the root of 022's paxin 'parted'": 022 has no paxin. It is published in 028 U8 and 029 U33 ('parted (?)'), and 026 U23 has xqui paxih vi quib 'they broke apart'. Corrected and the mark added.
8. **U68 · n · minor (drafter's Q7).** Correction 8 was placed "near the foot of this column", vaguely. The image (0113, foot) shows the ha above ahauab in `zaquiquib ahauab`, in this unit. The note now names the word and the line.
9. **U35 · n · minor.** The note gave Brasseur's 'prix de leurs sœurs' but not that he divides c'anab (c- 'their' + anab), which is the grammar behind his 'their sisters' and the reason `i` has 'their'. Added, with the drafter's alternative (the captive of U20) kept.
10. **U9 · n · style.** The note said the zac / amac pair returns in ¶17 without saying it is rendered differently there. Now it says U44 keeps the house 'the nations'.
11. **U21 · n · style.** "xtiquer 'it began' is new, the tiquer of xtiquer beside the xticar …" was circular. Reworded: new as a spelling, beside the published xticar, both with plain c.
12. **U22 · n · minor.** alabil was said to be built on al 'child' "with -ab", "the word for young men in service", a claim with no source. The glossary has ala 'youth, young man'. Now "taken as ala 'youth, young man' (published) with the plural -b and -il … 'made into young men (in service)'"; the whole stays inferred.
13. **U40 · n · minor (drafter's Q5).** The time sense of naht rested on Brasseur alone. 030 U48's ca v naht 'only much later' is published precedent for naht of time; it is now cited.

### Findings refused (with the reason)

- **R1. U2 xcah 'went down (?)' → Brasseur's 'pulverized' (drafter's departure 6).** Refused. Brasseur prints x-qah (his q = ꜭ, so k'aj) and calls the phrase a way of saying 'build in stone and lime'. The hand has plain c, which can stand for k' but need not, and the published xcah xqaj 'went down' (014) is a known word. The note gives his reading and his sense, and `i` marks the verb; that is enough. 026/013's 'began' would be a third guess.
- **R2. cucah kuk'aj against the published quk'aj (drafter's departure 2).** Refused; it stands. The drinkers are the three houses, the speech marks are absent, and chi qui veeh vi qui va beside it has qui 'their'. c- before a vowel is 'they' here as cuquiya is 'their drink'; Brasseur's c'uqah has his c' for the prefix. Choosing the person by the sense is what ca ka/qa already does.
- **R3. U40 naht … xqui ban: back to the house 'they spread far (?)'.** Refused. The house row was set on 034's context (spreading over the mountain and a quarter of the citadel). Here the next clause is the finding of a new citadel, Brasseur reads 'longtemps', and naht of time is published (030 U48). The (?) stays. The house row should carry both senses (below).
- **R4. U62, U67 colehe 'in order (?)' against the published 'winding' (departure 3).** Refused. The published sense is inferred from paths and streams (001, 028); here it is said of the great houses one by one, Brasseur reads 'classées chacune en son rang' / 'dans l'ordre de', and the mark is there. mt kolej is unchanged. A glossary broadening, not a contradiction.
- **R5. U9 amac 'peace (?)' against the house 'nation' (departure 4).** Refused. 'Only nation was in their hearts' has no sense; the mark and the note say what is done. U44 keeps the house word.
- **R6. mt Ismachi' (Q2).** Refused; stands. It is the published mt of the same letters (032 izmachi ismachi'), and the toggle should not spell one manuscript word two ways. The name is certain; only its etymology is Brasseur's.
- **R7. mt Q'umarkaaj (Q3).** Refused; stands. The name is certain and the house supplies q' for plain-c Cucumaꜩ; the double a is kept, as the house keeps caam kaam.
- **R8. chaoh → ch'aoj everywhere (Q4).** Refused. The sense 'quarrel' is inferred from Brasseur, so the word is not certain enough to restore; ch'aojil stands only where the hand has the cuatrillo.
- **R9. Cale Camha → Q'ale / Q'alel (Q6).** Refused. The hand distinguishes it from Ꜫalel in the same line; that it is the same word is a guess. Kept as written, as Coaviquib (034 R1).
- **R10. qui k'i in U22, U45, U47, U57.** Refused; 034 R2 binds. Each place has Brasseur's 'many'.
- **R11. U16 ma nabe xcam ta: follow Brasseur's 'avant que de périr'.** Refused. `i` renders the words as they stand (ma … ta, nabe 'first'); the note gives Brasseur's other reading.
- **R12. U61, U64, U66, U68 titles: more of Brasseur in `i`.** Refused. 034 R3 binds (titles kept, Parra letters respelled); only the transparent parts are glossed in `l`, and Brasseur's French is in the notes, marked as his.
- **R13. The about states sisters and daughters, and the fifth generation, plainly.** Refused for sisters (033 R9: the about is a plain summary and the units mark doubt); the fifth generation already has its (?).

### Rulings on the drafter's questions
1. **ruq (Q1).** The established text prints ruq five times; the hand has the cuatrillo (crops of 0110 and 0112), so the reading the published parts print is ruꜭ. `t` is not changed. mt ruk' stands; U3's note corrected (change 1). The owner should re-pin (below).
2. **Ismachi' (Q2).** Stands (R6).
3. **Q'umarkaaj (Q3).** Stands (R7).
4. **chaoh (Q4).** chaoj by the letters, ch'aojil where the hand has ꜭh (R8).
5. **naht … xqui ban (Q5).** 'They stayed a long time (?)' stands, with 030 U48 now cited (change 13, R3).
6. **Cale Camha (Q6).** Kept as written (R9).
7. **Correction 8 (Q7).** It falls in U68, in the ahauab after Zaquiquib (image checked; change 8).
- **cucah kuk'aj** stands (R2). **qui k'i** stands (R10). **colehe** 'in order (?)' stands (R4). **amac 'peace (?)'** stands (R5). **The title lists** follow 034 R3 (R12). **xcah (U2)** stays 'went down (?)' (R1).

### For the owner
- **ruq → ruꜭ (pinned text, five places: ¶2 twice, ¶12, ¶17 twice).** The hand has the g-shaped cuatrillo, identical to the one in Xeꜭha and chuꜭhaxic on the same pages; ruq is a transcription slip, probably from Brasseur's ruq. A re-pin is the clean fix; until then U3's note explains it and the toggle shows ruk'.
- **xe cha → xeꜭha (pinned text, ¶15 and ¶16, U37 and U39).** On 0112 the hand writes `xegha` (g-shaped cuatrillo) in both places, the same shape as the Xeꜭha of ¶2; the established text prints xe cha (Brasseur x-e cha) and the log does not mention it. I did not touch the notes, since the text is pinned; the mt cha follows every published cha. Worth checking at the re-pin.
- **034 U38's note** still quotes the opening of 035 as Chiꜩmachi; 035's log reads Chi Izmachi.
- **The drafter's candidate house rows** match the part as reviewed and can go into conventions.md, with these adjustments:
  - naht … xqui ban: amend the existing row to "they spread far (?) (034); for a long time (?) where time is meant (035; 030 ca v naht 'much later')";
  - ruq: "= ruꜭ; the established text's q for the cuatrillo (mt ruk')";
  - ꜭazlem vinaquirem in 035 keeps the existing row ('life, all that is made').

Pass 1: 0 major / 10 minor / 3 style, 13 refused

## Orchestrator, between passes: established text corrected from the image and re-pinned
The routine's own model checked the reviewer's crops of 0110 and 0112: the hand writes `rug` (g-shaped
cuatrillo, as in the `xegha` beside it) and `xegha`. These were transcription slips in our own
establishment (Brasseur's ruq and x-e cha copied as letters), not manuscript readings. They are corrected in
source/established/popol-vuh-035.txt, `ruq` → `ruꜭ` (5 places, ¶2 ×2, ¶12, ¶17 ×2) and `xe cha` → `xeꜭha`
(¶15, ¶16), and re-pinned (6d688c06b037). packet.md and cut.json were regenerated by script, and t still
comes only from the cut. mt for U37 and U39 is now xech'a (one word where there were two). The U3 note on ruq
is cut down to "ruꜭ 'with' (toggle ruk'), as in the other parts", and U37's "xe cha 'they said'" becomes
"xeꜭha 'they said' (published)". 1023 words (was 1025).
