# popol-vuh-028: review

## Pass 1

I read conventions.md (including "The modern-letters toggle" and the house renderings table), runbook.md (Reviewer), the Run 3 RUNBOOK §2 "Reviewer", packet.md (the pinned text and the establishment log), drafter-notes.md, groups.py, units.json (54 units), and 027's review.md as the model. I compared against the published 001–027 by script: every mt against every published mt of the same form (case ignored), and the t / l / i / n of every form a note cites. I read Brasseur 1861 (OCR lines 29760–30200: his chapters 7 and 8 whole, with his notes) for meaning and to check every quotation of him in the notes. I did not need the page images: no letter was in question beyond what the log already records. No modern translation was opened or recalled. gloss.json, which the glosser is writing, was neither read nor touched.

I made the edits with one script: `json.load`, exact substring replacements each asserted unique (mt entries changed by token and old value, each asserted unique), `json.dump(ensure_ascii=False, indent=1)`. The script asserted that no `t` changed and that every mt still has exactly as many entries as WORD_RE finds tokens. Two mt entries changed (U17, U21). units_src.py has not been updated to match.

### Checks run
- **mt.** One form differs from all its published values, the one the drafter names: coyobeh koyob'ej (U7; 026.1 qoyob'ej). It stands (ruling 9). Where a form has more than one published value, each choice fits its sense: ca qa 'we/our' (U4, U24, U45, U53, U54) and ka (U6, U15, U16); quib qib' 'ourselves' (U8, U45) and kib' elsewhere; cu ku 'carry' (U15, U51) and k'u elsewhere; caam kaam 'carry'; xe xe' 'base' only in v xe qui chami (U10); chi chik in chi cut / chi cu / chi curi; ha ja' 'water' (U13); cab kab' (U30, U48, by the letters); xoc xok 'entered' (U26); oc oq; cam k'am (U25); ic ik' (U54); ꜩucuh tzukuj 'seek' (U24), not the house ꜩucuh 'provider'.

  I checked the 74 novel token/toggle pairs by hand against the letter rule. Restorations are confined to certain words: q'equmal (027's queꜫumal), chuch'ax for chuchax and ꜭhuꜭhax (the house chuꜭhaxic; ruling 7), roq'ej / oq'ej (ruling 6), Amaq' (house amac), k'axk'ol (published caxcol), k'ab'awil for cabavil. One toggle was wrong: Caquixha Kakixja, where 025 gives Kaqixaja and Vucub Caquix is Kaqix (change 9). Everything else is respelled letter for letter, including the doubtful popon, paxin, chami, tziko, uk, kumej, kaal, Xku, Xki, Cholom, kunab'al, kok, xtakatob', yakalem, xkixb', mokem, kub'ar, chilik, kayal, kekam, kuxlab', kab'.
- **README 5b.** None taken into the text; the variant names are printed as written and each note says so.
- **Establishment log.** I checked every item against its unit's note. Present: the three indents (U1, U5, U20) and the 21 paragraphs of ours (checked by script against the "Our paragraph" openings); catat in the margin (U9), bu above (U47), the struck word (U6), cubar oc and maha cut (U46), the + over qui (U42); every ruꜭ/ruc and ꜭh/ch item; the gods' spellings, Tulan Zuyva, ꜭoh ꜭohe, the ꜭo forms, ꜭaxcol, quecumal, ꜫuz, cab, cuxlab and its vowel, ꜭuxlal, roqueh, ꜩico, ꜩac, zivan, huiub, meuahic, xevax, cabavil, biyh; all the readings against Brasseur. Missing: the absent image 0086 and the page join at relic / vla chumil (U7, change 4); caxcol's a/u vowel (U9, change 6); the ꜩ of aꜩiac and ꜩalam chosen with Brasseur (U47, change 19).
- **Brasseur quotations.** I checked every one against the OCR. These hold: 'tinrent conseil', 'du mandat ou de l'avertissement', 'se glorifièrent, en se nommant', 'On parla de même à Ilocab', 'notre esprit est un', Cakchequeleb / Gagchequeleb and his fire-wood note, 'Voilà donc', 'd'abord', 'épiant', 'nous nous sommes séparés', gatat, 'se brisait', chamiy, 'la souche de leurs bâtons qu'ils sentaient', his note on two sea-crossing traditions, 'éparses', 'roulées sur les sables', binatizah, 'Pierres rangées', 'sables arrachés', 'l'eau s'étant partagée', hu uq, huma, 'un peu d'eau qu'ils avalaient', 'ramassés', 'Ils observaient un grand jeûne', meuahic, ahmeua, 'les jeûneurs', gekumal, 'où leur dieu continuait à leur parler', 'il fut dit entre Tohil, Avilix et Hacavitz', koh qohe-vi, 'en quelque lieu secret', 'Vos yeux ne (seraient-ils) pas remplis de tristesse', 'si nous étions pris par l'ennemi', 'dans ces murs', 'puisque nous sommes forcés de sortir (d'ici)', ka tzukuh, 'se chargeant de son dieu', Pauliz and 'erreur du copiste', 'grande pyramide', volcancito, 'là ils fondèrent aussi une ville', x-euax, 'une montagne découverte', 'pour être caché', ch'uchax, 'ils célébrèrent ce cachement de la ravine', 'abri secret', qunabal, 'il n'y avait qu'une courte distance', 'ville de Tan', Amag Uquincat, 'seulement à une courte distance de la montagne', x-taqatob, 'ils s'étaient arrêtés', 'l'Etoile du matin', ch'el, 'repos', r'ogeh, 'les gémissements', 'la clarté à venir', 'leurs visages se couvrirent de confusion', 'une grande angoisse', 'se sentant abattus', 'Jusque-là ils étaient venus', guz, 'Comment donc', ta qui que chauic, 'le sanglottement de (leurs) voix', ma-ha cut, cubar-oc, 'il n'y avait point à soulager leurs cœurs', 'voilà les dieux assis', 'les hautes herbes', the atziak / tillandsia note, 'sans qu'on leur ait pu donner des planches', 'disaient-ils', Nabec ri, 'Grande est leur gloire', gab, quxlab, 'leur puissance et leur force', 'leurs voyages et leurs marches', 'dans le froid', 'Leur pensée se repose', 'ne sont ni fatigués, ni abattus', qu'ekam, 'qu'ils portent', cu chaxic. Brasseur's ilonic (U44) is garbled in the OCR (Попіс) but consistent with it. Imprecise: U4 called the garbling Brasseur's "print" (it is the OCR; change 2); U28 left out 'artificielles' and his 'mot à mot … maison de feu' (rewritten in change 13); U26 gave 'the Ravine of Hiding' without saying it is his 'Ravin de la Cachette' (change 12); U51 did not follow his division qu'ekam, which it quotes (change 21).
- **Cross-references.** These hold: 001 xqui cuch, colehe, euaxibal, zaquiribal; 002's forest animals; 007 ec and Brasseur's note there; 008 ꜩalam 'sideways', ruxlab; 009 chamiy; 012 yacatah; 014 caxcol, xibin; 015 huna icah, ꜩac, ziquix; 016 cuchu, catat, yopih; 017 xoq'; 018 catat, cubulic; 019 ꜫuz; 010 / 018 zic 'cigar'; 022 aꜩiac, biyh; 023 cobizah, xu binaah, binahzah, xcoh vbi, ahbiz, ahmoquer, ahlabal; 025 Caha Paluna, Caquixaha, zachel, Ah Ꜯiquinaha, ahquix; 026 Coyobeh, Queche, Vvcub Zivan, canah, the gods' owners; 027 Ꜫaꜫchequeleb (U20), menahic, queꜫumal, ilavachin, chalaxoc, hu chob, xiocotah, xe bocotah, ꜩaꜩ chi zacboch, huyubal, xcocotah, Icoꜫih. Wrong or imprecise: U21 "k'oj, as in 021 and 025" (025.27 is koj; change 10); U22 "tocob, 006" (006 has tocobah, tocob is 007's; change 11); U15 "016's and 019's 'carry, take'" (019's cu caam is 'he receives (?)'; change 8); U40 "written icoquih as there" (027 writes Icoꜫih; change 16); U54 "the published maui ca vachin ꜫih" (024.6 has quih; change 22).
- **Grammatical labels.** I checked every label against its form. Wrong: U4 xꜭha glossed as a passive ('it was said'), where the form is the active x- + ꜭha, as in U19 (change 1); U34 xeuax "with the plural xe-", where it is x- + euax as U30 says (change 14); U51 quecam as que + cam, against Brasseur's qu'ekam and U25's recaxic (change 21); U21 ꜭoh as 'we are' doubling the verb (change 10). The rest hold: x- completive; ca- ongoing; x(c)- future (xcoh, U44); ch- (chuxic, chel); c- / q- / qu- before a vowel (coyobeh, quilavachih, xcoyobeh); xca- 'we'; ergative r- / v- / qui- / a- / i-; passives xuꜭhax, xevax, xe ahauax, canabixic; -inac perfect; -ibal / -abal (Euabal, Zaquiribal); -zah (binahzah); -ic nouns; the negative frames ma … tah, mana … ta.
- **l word by word, and l ↔ i.** I checked every unit. U12's i "lay in a line (?)" did not render colehe 'winding', which l and the note have (change 7). U47's l had a closing quotation mark with no opening one in `t` (change 18). U5's i was clumsy ("the Rabinaleb's too became their name", change 3). U40's i turned completive xeꜭha into "so they say" (change 15). The rest match.
- **Couplets.** All are kept in `i`: mahabi va, mahabi echa (U9); Xa ta coh bec / xa ta pu coh yacatahic (U20); chi quecumal, chi aꜫabal (U18); Ꜩaꜩ chi cumaꜩ / ꜩaꜩ puch chi balam (U34); the triple xa hun (U40); qui varam, qui yacalem (U41); qui ꜭux, qui pam (U42); nima biz, nima moquem (U43); chuvi biz, chuvi moquem, chuvi puch oqueh zic (U45); pa tac zivan, pa tac quechelah and xa pa ec, xa pa aꜩiac (U47); nim qui ꜫih, nim puch cab (U48); ꜩaꜩ qui naual / ꜩaꜩ puch qui binibal, qui chacabal, chi teunic / chi xibinic (U49); chilic, cayal and cu caam, quecam (U51); ca mam, ca cahau (U53); ꜫih, ic, ꜭhumil (U54).
- **House renderings.** Kept: Vꜩ bala 'Very well'; amac 'the nations', chuti amac, nima amac; oxib chi Quiche 'the three K'iche''; queꜫum, aꜫab; naual 'spirit power'; tinamit 'citadel'; echa 'food'; Acaroc 'Alas!'; relebal ꜫih 'the east'; Tulan Zuiva; Tohil, Auilix, Hacauitz; the four and their wives; Cacchiqueleb; Ik'oq'ih (not 'morning star' as a name); ahquixb, ahcahb 'the Ahquix and the Ahcahb'; ꜫih, ic 'the sun and the moon'; cabauil 'god'. One departure: U49's qui binibal, qui chacabal "their ways of walking and of standing" for the house 'what people walk by, what people stand by' (change 20). U9's va 'bread (?)' departed from the published va 'food' (004, 014, 015, 016 'meal') (change 5).
- **Remembered English.** None found. "Let us be going; let us be rising up", "Would it not grieve you", "Put us each in his own place" and "a chill and a terror was their presence" are each built from the K'iche' and agree with l.

### Changes (unit · field · severity · what was wrong · what was done)
1. **U4 · l, n · minor.** Xꜭha was "It-was-said" and the note read it as passive, but xꜭha is the active x- + ꜭha (U19's "It-spoke"); the passive would be xꜭhax. l now "It-spoke again then (to) Ilocab"; the note says the form is active with no speaker named, hence the impersonal English (Brasseur 'On parla'). i stands.
2. **U4 · n · style.** "Brasseur's print is garbled here": the garbling is in the OCR. Corrected.
3. **U5 · i · style.** "and the Rabinaleb's too became their name" was clumsy. Now "and the Rabinaleb's as well; that became their name".
4. **U7 · n · minor.** The log's page join (no image 0086; 0085 runs straight on to 0087 between relic and vla chumil, nothing lost) was in no note. Added.
5. **U9 · i, n · style.** va was "bread (?)", "a guess at the English", where every published va 'food' is 'food' / 'meal'. i now "they had no meal, they had no food"; the note cites 004, 014, 015.
6. **U9 · n · minor.** The log's a/u vowel in caxcol was missing. Added, with the seven published caxcol.
7. **U12 · i · minor.** "stones that lay in a line (?)" did not render colehe 'winding (?)' (l and note). Now "the stones winding (?) this way over the sand (?)".
8. **U15 · n · style.** "cu caam is 016's and 019's 'carry, take'": 019's is 'he receives (?)'. Corrected.
9. **U17 · mt, n · minor.** Caquixha was Kakixja, against 025's Kaqixaja and Kaqix for the caquix 'macaw' the note itself cites. mt now Kaqixja; the note says why.
10. **U21 · mt, l, n · minor.** ꜭoh was k'oj 'we are' beside ꜭohe 'stay' (l "we-are we-stay"), citing 025, whose ꜭoh ꜭha is koj 'we say'. See ruling 3. mt koj, l "Not (ta) here we stay there", note rewritten.
11. **U22 · n · style.** "tocob 'pity', 006": 006 has tocobah, tocob is 007's. Corrected.
12. **U26 · n · style.** 'the Ravine of Hiding' is Brasseur's 'Ravin de la Cachette'; attributed.
13. **U28 · l, i, n · minor.** caꜫha was 'a great red house (?)', analysed as caꜫ 'red', which ignores the tresillo and Brasseur's 'maison de feu'. See ruling 2. l "great caq'-house(?)", i "on top of a great caq'ha (?)", the note sets out both guesses and Brasseur's note in full ('artificielles', 'mot à mot', gag-ha, volcancito). mt kaq'ja unchanged.
14. **U34 · n · minor.** xeuax "with the plural xe-": it is x- + euax, the passive of U30. Corrected.
15. **U40 · i · style.** "so they say" for completive xeꜭha (Brasseur 'disaient-ils'). Now "so they said".
16. **U40 · n · style.** "written icoquih as there": 027 and this part write Icoꜫih. Now "written with plain c as there".
17. **U42 · n · style.** Brasseur's r'ogeh supports the restored q' only through his g = ꜫ; the note now says so (ruling 6).
18. **U47 · l · style.** A closing ” with no opening mark (`t` has none). Removed.
19. **U47 · n · minor.** The log's ꜩ in aꜩiac and ꜩalam, chosen with Brasseur's atziak, tzalam, was missing. Added.
20. **U49 · i · style.** "their ways of walking and of standing" for the house 'what people walk by, what people stand by'. Now "many too what they walk by, what they stand by".
21. **U51 · n · minor.** quecam was que + cam 'take', while the note quoted Brasseur's qu'ekam, which divides qu- + ekam; ecam is the root of U25's recaxic. Corrected, with his 'qu'ils ont reçu' for cu caam (019's 'he receives (?)'). l and i stand.
22. **U54 · n · style.** "the published maui ca vachin ꜫih": 024.6 writes quih. Corrected.

### Findings refused
1. **chuchax, ꜭhuꜭhax → chuch'ax (U26, U33).** Kept. See ruling 7.
2. **xecha toggle xecha (U8) beside chuch'ax.** Kept: it is the published xecha (seven places), cha 'say' with plain ch.
3. **cab kab' (U30, U48).** Kept. U30's v cab 'second' is the published kab'. U48's cab is doubtful ('hand, strength (?)'), and Brasseur's gab (q'ab') is a reading, not the letter; by the letters, kab'.
4. **xbinaah xb'inaaj with the double a (U5)** beside vbinaam ub'inam. Kept: binaah is b'inaaj in five published places (015, 017, 023).
5. **U14 i 'a mouthful (?)'** against Brasseur's 'un peu d'eau' for hu uq. Kept: ri xa huna ixim makes the one thing swallowed a single bit of maize, and 'mouthful' is his 'bouchée de maïs'; the note gives his water reading.
6. **U45 i turns the question into "…? …!".** Kept: the English opens with the question, and the exclamation carries the force of the lament.
7. **Caquixha → Caquixaha in i (U17).** Kept: the house keeps 025's names, as with the gods' names; the note gives this part's spelling.
8. **U51 cu caam 'receive' with Brasseur.** Kept 'carried' in i, as U15; his reading is now in the note.
9. **U40 Brasseur's ch'el** (his apostrophe marks the ch- prefix, not an ejective). Kept: the note reports his print without drawing a letter from it.

### Drafter's open questions: rulings
1. **Hacauitz in English despite Hacaviꜩ.** **Hacauitz.** The house table (026) lists Hacavitz as avoided, and a scribal v/u is not a new name. Pauilix and Pahacauitz follow; the toggles stay letter for letter (Awlix, Pawlix, Paawlix, Pajakawitz), as the drafter has them.
2. **caꜫha (U28).** **Kept in K'iche' in i, as caq'ha (?), not 'a great red house (?)'.** The letters c + ꜫ fit neither cac 'red' (plain final, 008) nor ꜫaꜫ 'fire' (tresillo first); the same spelling is the first syllable of 027's Caꜫchequeleb, which Brasseur takes as 'fire', and his own literal reading is 'maison de feu', with the native volcancito. Either etymology is a guess, so neither belongs in i. The note gives both and Brasseur's 'pyramide' (change 13). House row amended below.
3. **ꜭoh ꜭohe (U21).** **coh 'we' + ꜭohe 'stay': toggle koj k'oje.** The speech has coh 'we' twice in the line before (coh bec, coh yacatahic); Brasseur reads koh with his letter for plain c against qohe with his cuatrillo; and 025.27's ꜭoh ꜭha was ruled koj ch'a. The ꜭo + oh reading (005, 021) suits only a clause without another verb (change 10).
4. **Xcu (U27).** **As drafted**: x- + cu written as one, doubtful, toggle Xku by the letters; Brasseur's x-cu canah-oc agrees in the division.
5. **Xqui tinamit (U29).** **As drafted**: 'their citadel came to be', the x- called unexpected, Brasseur's x-qui tinamit and 'là ils fondèrent aussi une ville' in the note, toggle Xki by the letters. Neither reading is better grounded, and the note says so.
6. **roqueh → roq'ej, oqueh → oq'ej (U42, U45).** **Keep the restoration.** The word is certain: 017's and 027's xoq' 'wept', and Brasseur's r'ogeh / ogeh, whose g is ꜫ, give the uvular ejective; the final -ej is respelled. Brasseur's support is now explicit in U42 (change 17).
7. **chuchax, ꜭhuꜭhax → chuch'ax (U26, U33).** **Keep.** The word is the house chuꜭhaxic (chuch'axik in eleven published places), and the log asked for it; the toggle shows the certain modern word, as 027 kept Kaqchikeleb' and Ik'oq'ij against the hand. Each note says what the hand has. cuꜭhaxic kuch'axik (U52) by the letters, as drafted.
8. **The speech splits U20–U23 and U44–U45.** **Accepted.** Each cut falls at our full stop, question mark or exclamation; no couplet is split (U20 ends on its couplet; U21's coh i ya vi and U23's echo are not a couplet), the quotation marks balance across the units, and the joined units would run to 60 and 47 words.
9. **coyobeh koyob'ej (U7) against 026's qoyob'ej.** **Keep, for the sense.** Here the narrator speaks of them (Brasseur chi c'oyobeh, 'attendant'); 026's is the four's own 'let us wait'. xcoyobeh xkoyob'ej (U35, U40) follows.
10. **The nine proposed house renderings.** I endorse eight as proposed: Chi Pixab; popon; meuahic, ahmeva; Euabal Zivan (add: 'Ravin de la Cachette' is Brasseur's); Pavlix / Paavlix, Patohil, Pahacaviꜩ; Hacaviꜩ (with v); Zaquiribal; Amac Tan, Amac Vquincat. Amend the ninth:
    - **caꜫha (028)** · caq'-house(?) · a great caq'ha (?) (kept in K'iche'; 'red house' and Brasseur's 'house of fire', 'pyramid' in the note; mt kaq'ja) · pyramid, red house in `i`.

For the glosser:
- xꜭha (U4) is the active 'spoke, said', not a new passive sense; drop the drafter's broadening "'it was said (to)'".
- ꜭoh in U21 is coh 'we' (koj), as 025.
- quecam is qu- + ecam 'carry' (recaxic's root), not que + cam.
- xeuax is x- + euax, not plural xe-.
- caꜫha: kaq'ja, meaning unknown ('red house' or 'house of fire', both guesses).
- Caquixha: Kaqixja.

### Counts (pass 1)
- major: 0
- minor: 10 (changes 1, 4, 6, 7, 9, 10, 13, 14, 19, 21)
- style: 12 (changes 2, 3, 5, 8, 11, 12, 15, 16, 17, 18, 20, 22)
- total changes: 22 (27 field edits, of which 2 are mt entries; no `t` changed)
- refused: 9

## Pass 2

I re-read all 54 units fresh after pass 1's 27 field edits: K'iche' against `l` word by word, `l` against `i`, every note's labels against the forms, the couplets, and every mt. I re-ran the pass-1 mt comparison against 001–027 by script. I checked all 74 entries of gloss.json and its 9 `__broaden__` entries against the units, the pass-1 rulings, novel-forms.json, known-forms.json and popol-vuh-glossary.json, by script and by hand. For every known form in this part I compared its mt with the modern forms of its published (or broadened) entry by script, and read the entry against this part's use where the sense differs. I read Brasseur 1861 (OCR l. 29760–30200) again only to verify quotations in the gloss. No modern translation was opened or recalled.

I made the edits with one script: `json.load`, exact replacements each asserted unique (some entries rewritten whole), `json.dump(ensure_ascii=False, indent=1)`. The script asserted that:
- the gloss keys are exactly novel-forms.json's 74 plus `__broaden__`;
- every novel entry's modern form is an mt of that token (case ignored);
- every broadening begins with the published entry copied whole plus " · ".

The script also checked that, after the broadenings, every mt of every known form is a modern form in its published or broadened entry. units.json was not changed in this pass.

### Checks run
- **Units after pass 1.** The edits read cleanly in context: U4's active xꜭha, U9's 'meal', U12's 'winding (?)', U17's Kaqixja, U21's koj and 'we stay', U28's caq'ha (?), U34's x- + euax, U40's 'so they said', U47's l without the stray mark, U49's house couplet, U51's qu- + ecam. On the second read I found nothing new in l, i, n or mt. The mt comparison still finds only coyobeh koyob'ej (ruling 9 of pass 1).
- **Gloss: modern forms.** 73 of 74 novel entries agree with the mt. caquixha still had Kakixja (gloss change 1). Every known form's mt is covered by its published entry or a broadening.
- **Gloss: pass-1 rulings carried in.** koj for ꜭoh: the published ꜭoh entry already has "koj — we; coh 'we' … in ꜭoh ꜭha" (025), so no broadening is needed. Kaqixja: not carried (change 1). quecam qu- + ecam: not carried (que + kam 'take', change 2). xeuax x- + euax: not carried (e- 'they', change 3). caꜫha: not carried ('red house', change 4). The xꜭha broadening 'it was said (to)': dropped (change 12).
- **Gloss: morphology and invented forms.** xtacatob was analysed with "taqatob' (Brasseur's print)", a modern form taken from Brasseur, which also contradicted the mt (change 5). caꜫha had "kaq' 'red'", but red is kaq (008) (change 4). eval was "the root of ewaxib'al"; the root is ew (change 6). vcanahic's example parsed vcanahic v nabe as one phrase, against U28 (change 8). The rest hold, including the -inaq perfects, the -ax passives, -ab'al / -ib'al, the x- + k- of xcoyobeh, and kub'ukux, ilow, yakataj, b'okotaj.
- **Gloss: general to the form.** chami named the line break, and cabavil named the line start where its -vil falls (changes 9, 10). The bu of cubucuxinac, the struck letters of cubar and the ink blot of ahauax are each the form's only spelling, so they stay.
- **Brasseur quotations in the gloss.** These hold: 'tinrent conseil', 'épiant', 'nous nous sommes séparés', 'qu'ils sentaient', 'roulées sur les sables', 'Pierres rangées', 'arrachés', 'sables', 'l'eau s'étant partagée', hu uq, 'un peu d'eau qu'ils avalaient', 'ramassés', 'jeûne', 'les jeûneurs', gekumal, 'en quelque lieu secret', 'si nous étions pris par l'ennemi', 'forcés de sortir', 'se chargeant de son dieu', 'avec ordre', 'grande pyramide', x-euax, 'pour être caché', ch'uchax, 'abri secret', qunabal, 'ville de Tan', Amag Uquincat, 'ils s'étaient arrêtés', 'repos', r'ogeh, 'les gémissements', 'la clarté à venir', 'se couvrirent de confusion', 'une grande angoisse', 'se sentant abattus', ilonic, 'Comment donc', 'il n'y avait point à soulager leurs cœurs', 'assis', quxlab, 'dans le froid', 'pensée', 'fatigués, abattus', qu'ekam, 'qu'ils portent', cu chaxic, 'planches', the tillandsia note, 'célébrèrent', gab 'puissance'. Wrong: pavlix made Brasseur say the manuscript "may be a slip for Pauliz", but he says the manuscript writes Pauliz and asks whether that is a slip (change 7). zic's 'le sanglottement de voix' dropped his '(leurs)' (change 11).
- **The nine broadenings.** All nine old parts are the published entries copied whole (checked by script). New readings: ꜩalam 'plank', aꜩiac 'hanging moss', coc 'a short way', zic 'cry', cab 'strength', cobizah 'exalt', cubulic 'at rest' and coyobeh koyob'ej agree with the units. xꜭha 'it was said (to)' is not a new sense: the form is the active 'said' of the published entry (pass-1 change 1), so it is dropped. No missing broadening: ꜩac 'wall' (015), va 'food', xcoh 'was put', ꜭoh koj, caam 'carry', huna 'one', ꜫuz 'delight', cuch 'join', canah 'leave, stay', nao 'feel' and catat 'burning' are already in the published entries.

### Units: changes
None.

### Gloss: changes (entry · severity · what was wrong · what was done)
1. **caquixha · minor.** Kakixja, against the units' Kaqixja (pass-1 change 9) and 025's Kaqixaja. Now Kaqixja, with kaqix 'macaw' as in Vucub Caquix.
2. **quecam · minor.** "ke 'they' + kam 'take, carry'", against Brasseur's qu'ekam, which the entry itself quotes, and against pass-1 change 21. Rewritten: k- 'they' (written qu, before a vowel) + ekam 'carry', the root of rekaxik.
3. **xeuax · minor.** "x- completive + e- 'they' + ew". It is x- + ew + -ax, the same word as xevax (pass-1 change 14). Rewritten.
4. **caꜫha · minor.** "(guess) red house; kaq' 'red'", an invented modern form (red is kaq), and against pass-1 ruling 2. Rewritten: the meaning is unknown, the letters fit neither kaq 'red' nor q'aq' 'fire', with Brasseur's 'maison de feu', 'grande pyramide' and volcancito, and the word is kept in K'iche' in the English.
5. **xtacatob · minor.** "x- + taqatob' (Brasseur's print)" gave a modern form taken from Brasseur that is not the mt, and said "x-taqatob in his print" twice. Now x- + takatob', not otherwise known, with his x-taqatob once.
6. **eval · minor.** "the root of ewaxib'al": eval is ew + -al. Now "from ew 'hide', the root of ewaxib'al".
7. **pavlix · minor.** Misreported Brasseur's note. Now: the manuscript writes it Pauliz, and he asks whether this is a copyist's slip.
8. **vcanahic · minor.** The example "vcanahic v nabe 'its first leaving'" joined the two halves of U28 wrongly. Now "Cholom vcanahic 'its leaving in order'".
9. **chami · style.** Named the line break of one occurrence. Removed.
10. **cabavil · style.** "where the -vil falls at a line start" pinned the entry to one line. Now "written with v".
11. **zic (broadening) · style.** 'le sanglottement de voix' is now 'le sanglottement de (leurs) voix'.
12. **xꜭha (broadening) · minor.** "(inferred) it was said (to)" made the active xꜭha a passive (pass-1 change 1). Dropped. The published "said" covers U4 and U19.
13. **ꜭuxlal · style.** "k'ux 'heart' + -lal" gave the modern form of a different entry (k'ux 'gnaw'; heart is k'u'x). Now "ꜭux 'heart' + -lal".

### Findings refused
1. **cumeh 'swallow, a mouthful'.** Kept. It is marked a guess, and it is attributed to Brasseur's 'avalaient' and his 'bouchée'.
2. **hacaviꜩ "the tz form at the end".** Kept. It is clumsy, but true of the letter.
3. **cubucuxinac, cubar, ahauax** carry spelling facts of their single occurrence. Kept: each is that form's only spelling, so the fact is general to the form.
4. **cuxlab "k- 'their'".** Kept. It is the ergative before a vowel, as quilavachih's ki-.
5. **bocotahic "(?)" and "guess" both.** Kept. They are redundant but not wrong.

### Counts (pass 2)
- units: 0 changes
- gloss: major 0, minor 9 (changes 1–8, 12), style 4 (changes 9, 10, 11, 13); 13 changes in all, one of them a broadening dropped (74 novel entries, 8 broadenings remain)
- refused: 5
- build: `BUILT popol-vuh-028: 54 units → popol-vuh-028.json`; validate: `PASS`
