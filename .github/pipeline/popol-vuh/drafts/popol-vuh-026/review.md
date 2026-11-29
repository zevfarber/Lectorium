# popol-vuh-026: review

## Pass 1

I read conventions.md (including "The modern-letters toggle" and the house renderings table), runbook.md (Reviewer), the Run 3 RUNBOOK §2 "Reviewer", packet.md (the pinned text and the establishment log), drafter-notes.md, units.json (60 units), groups.py, and 025's review.md as the model. I compared against the published 001–025 by script: every mt against every published mt of the same form, and the t / l / i / n of every form a note cites. I read popol-vuh-glossary.json where a sense was in question (cut, quetaam, ꜩucun, ꜩucuh, coon). I read Brasseur 1861 (OCR lines 28725–29480, his third part's chapter 4 and chapter 5 to `mavi x-mainic`, with his notes) for meaning and to check every quotation of him in the notes. I did not need the page images. No modern translation was opened or recalled. gloss.json, which the glosser is writing, was neither read nor touched.

I made the edits with one script: `json.load`, exact substring replacements each asserted unique (one mt entry replaced after asserting its old value), `json.dump(ensure_ascii=False, indent=1)`. The script asserted that no `t` changed and that every mt still has exactly as many entries as WORD_RE finds tokens. units_src.py has not been updated to match.

### Checks run
- **mt.** Only four forms differ from all their published values, the four the drafter lists: quila qila (U5), cohom kojom (U24), ꜩucuh tzuquj (U32), xucut xuk'ut (U54). All four stand (refused 1–4). Where a form has more than one published value, each choice fits its sense:
  - ca is qa 'we/our' in U3, U5, U11, U29 (second), U32, U47, U49, U52, and ka 'ongoing' in U29 (ca nicou), U35, U44, U45. Brasseur's ka / ca agree in each case.
  - que is ke everywhere except chahal que qe 'for us' (U6; Brasseur ke). quetaam is qetaam, which is 018.51's and 021.21's 'we know'. quech kech, chique chike, cuꜭ kuk', quib kib', cumal kumal 'they / them'.
  - cam kam 'die' (U29). cab q'ab' 'hand'. quix k'ix 'shame'. caam k'a'm 'vine' and xe xe' 'under' (U53, as 016). vi wi' 'head' only in pa qui vi (U36). cu ku only in qui cu (U24, as 021). Otherwise cu is k'u.

  I checked the 101 new tokens by hand against the letter rule. Restorations are confined to certain words or follow a published form: xuk'amo, xuk'aam, k'amb'al (camol k'amol); na'onel (na'oj); uk'ab'awil, ik'ab'awil; uq'aq'; tz'onoy (tz'onoj); saqb'och (saq); tz'u'm, utz'umal (see below); Kaqchikeleb' (025). Everything else is respelled letter for letter, including the names (Tojil, Awilix, Jakawitz, Akawitz, Nikajtakaj, Suiwa, Yaki) and the doubtful xrukaj, xjalkatij, kojom, kawub'al, nikow, jilo, xub'ak, mikik, lexlot, siksot, koykot, xkokon, wajawaj, xmainik. One letter choice was wrong (change 2: Coyobeh).
- **README 5b.** The single correction (MS nica-/cahtacah) is in the pinned text, and U14's note opens "The manuscript has Nicacahtacah, a syllable written twice, corrected here", with Brasseur's Nicahtagah. This holds.
- **Establishment log.** I checked every item against its unit's note. All are present, as the drafter's list says, including the struck word and the marginal `+ quibiih` (U31), the (Demonium loquens est) gloss and the struck hun vinac (U54), mivah / abah with the marginal ahavah (U56), Acauiꜩ without h (U59), the four indents (U8, U9, U17, U35) and our eleven breaks.
- **Brasseur quotations.** I checked every one against the OCR and his French. All hold except three. U56: "is he not your lord" is not his (change 18). U19: "Brasseur notes the same" (that Nicahtacah is not among the three); he has no such note (change 9). U60: "after Brasseur mavi x-mainic" is cited for 'without delay', but his sense is 'sans (pour cela) cesser d'exister' (change 21). U40's "as a fire-drill is turned" is not his image (change 13).
- **Cross-references.** These hold: 002/013/019 chahal; 019 chahin; 016 xcoz; 010 Ho na; 007/024 ꜩucuh; 025 quetal; 010 ꜩihon 'lit'; 016/017 tao; 025 ꜩihol; 010/018 camol; 016 quel; 018 halan; 021 cul qui cu; 016 cul; 024 vꜩilah; 015 cohom; 020 Acaroc; 004/012 zach; 025 ca qui biyh; 016/020 vꜩin; 007 chih; 003/015 cacan; 025 zcaquin; 017 xu cul; 010 canah; 005–007/013 ꜭaxtoꜭ; 001 vꜩuquic; 016 xe che, xe caam; 001 vcutunizaxic; 025 ꜩucun, qui coon. Imprecise: U3 "house chahal" (it is not in the table), U12 (006 left out), U33 (the creators' formula is 002's), U15 and U54 (precedents not cited). Changes 3, 4, 6, 11, 16.
- **Grammatical labels.** I checked every label against its form. Wrong or incomplete: U1 Coyobeh "c-" (it is the 'we' prefix); U13 "x- + r- + u-cah"; U17 vbinaam 'its name' (published 'named'); U43 "c- + uꜭ" (c- not glossed). Changes 2, 5, 7, 14. The rest hold: x- completive; ca- ongoing; xe- / qui- pairs; chi optative; mi / mix negative imperatives; passives xe culaxic, ꜭaxtoꜭax, xe vꜭhax; -ibal / -bal (ꜩuquibal, vinaquiribal, cambal); -el and -oy agent nouns (etamanel, naonel, ꜩonoy); -inac (chupinac); -ezah causative; -ar (xnimar); -ichal; -um (ꜩucum); -on (chapon, cholon); positional ꜭol.
- **l word by word, and l ↔ i.** I checked every unit. U28's i added "had it" (change 10). U55's i inverted the sense of iꜩucun against 025 and Brasseur (change 17). U59's i misread the possessor (change 20). U58's i put the narration in the messenger's mouth (change 19; see the rulings). The rest match.
- **Couplets.** All are kept in `i`: che, abah; ca nabe chuch, cahau (U3); the parallel lines of U14; vmam, vcahau and qui mam, qui cahau (U15, U16); xhalcatih … / halahoh … (U21); the three clauses of U24; at … at (U32); in icabauil … in ivahaual, each with ta chuxoc (U33); que ꜫaꜫal, que quicotic (U34); que lexlot, que ziczot (U44); cacan qui cab (U45); xa hun … / xa pu hun …, ca ꜩuquibal, ca vinaquiribal (U52); xe che, xe caam (U53); icabauil / iꜩucun, vꜫexvach, natabal, Ꜯacol ive, Bitol pu ive (U55, U58); Tulan Zuiva, Vvcub Pec, Vvcub Zivan (U8, U26).
- **House renderings.** These are kept throughout: tinamit 'citadel'; amac 'nations'; relebal ꜫih 'the east'; oher ꜩih 'the ancient word'; naual 'spirit power'; meba 'poor men'; Vꜩ bala 'Very well'; camouah 'gave thanks'; ca nabe chuch, cahau; ꜭhabal 'speech'; Ꜯacol, Bitol 'the Builder and the Shaper'; teu 'the cold'; Acaroc 'Alas'; xe che, xe caam; Ahquix, Ahcahb; the four men's names with their mt; zoꜩ, as Zoꜩi Ha (mt sotz'); vzamahel 'messenger'.
- **Remembered English.** One stock phrase: U50's "What have we done?" for Hupacha xca bano 'how did we do it' (change 15). Nothing else. The familiar-sounding lines ("Let us wait for the dawn", "Here is what we sought", "Truly I am your god; so let it be") are each built from the K'iche' and agree with l.

### Changes (unit · field · severity · what was wrong · what was done)
1. **about · style.** It said the messenger was "winged like a bat" as fact, but the wings are a doubtful reading (U58). Changed to "with wings (it seems) like a bat's".
2. **U1 · mt, n · minor.** Coyobeh was analysed with an unglossed "c-" and given the toggle Koyob'ej, yet the gloss is 'let us wait'. The c is the 'we' prefix before a vowel (q-), as 018/021's quetaam qetaam. Brasseur's K'oyobeh is his k' for ka- run into the vowel, exactly as the drafter reads his k'ila in U5 (quila qila). mt Koyob'ej → Qoyob'ej; the note now says so.
3. **U3 · n · style.** "the house chahal 'guardian'": chahal is not in the house table. Changed to "chahal 'guardian' (002, 013, 019)".
4. **U12 · n · style.** "the coc of 007 and 013 (there 'its going in (?)')": the 'going in' reading is 006's (013 cites it). Changed to "the vcoc of 006, 007 and 013".
5. **U13 · n · minor.** "x- + r- + u-cah" split the ergative ru- wrongly. Changed to "x- + ru- 'he' + cah".
6. **U15 · n · style.** The qetaan reading did not cite its precedent. Added that quetaam 'we know' is qetaam in 018 and 021.
7. **U17 · l, n · minor.** vbinaam was 'its name' in l and the note, but the published form (001.23 are vbinaam vi) is 'named, called', and i already has "were named". l is now "Thus-then named there three", and the note cites 001.
8. **U24 · i · style.** "They had only skins (?) to cover them" put the doubt on the one certain word. The doubt is hamah and qui cu, so the (?) now follows "to cover them".
9. **U19 · n · minor.** "Nicahtacah is not among the three; Brasseur notes the same": Brasseur has no such note (his notes here are on Tulan, Tohil, the cok, Avilix / Hacavitz / Nicahtagah, and the date). The attribution is struck.
10. **U28 · i · minor.** "Only those of Tohil had it" added a possession that is not in the line (l "they there-are"; Brasseur "seulement étaient là ceux de Tohil"). Changed to "Only those of Tohil were there".
11. **U33 · n · style.** ta chuxoc was "the formula of the creators (025)". The formula is 002's (025 review, change 4), and 025 has it too. Changed to "(002, 025)".
12. **U39 · i · style.** Plain Vꜩ was rendered "Very well", which is the house rendering of Vꜩ bala (U33). Changed to "Good" (l 'Good'; Brasseur 'C'est bon').
13. **U40 · n · style.** "as a fire-drill is turned" was offered as Brasseur's sense. He says bak is turning 'comme une tarière' (an auger). The note now says so.
14. **U43 · n · style.** cuꜭ was analysed "c- + uꜭ 'with'", leaving c- unglossed. Changed to "c- 'their' (k- before a vowel) + uꜭ 'with'".
15. **U50 · i · style.** Hupacha xca bano was "What have we done?", a stock phrase, where l (and the published Hupacha of 001 and 002) has 'how' (Brasseur 'Comment donc avons-nous fait'). Changed to "How have we done this?"
16. **U54 · n · style.** The xuk'ut toggle cited only 001's vcutunizaxic. Added 018.26's xqui cut v vach 'they showed their faces' (published k'ut), the same verb.
17. **U55 · l, i, n · minor.** iꜩucun was "he who provides for you". The form is 025's ꜩucun, where the men feed the gods (glossary: 'provide, feed … of feeding the gods'), and Brasseur reads it so here ('c'est celui que vous soutenez'). l is now "this your-providing(?)" and i "the one you provide for (?)". The note gives both readings, with U32's ca ꜩucuh as the other direction.
18. **U56 · n · minor.** The note said Brasseur reads m'yv' ahauah 'is he not your lord'. His French is "Tohil, que vous avez pris pour seigneur" ('whom you have taken for lord'). The quotation is corrected. i (marked (?)) still takes ahau 'lord'.
19. **U58 · i, n · minor.** The first sentence was rendered in the messenger's mouth: "“He has wings (?) …". See ruling 2. i now reads "He had wings (?) like the wings of a bat. “I am a messenger, …", and the note says why and that the established text should move its mark.
20. **U59 · i, n · minor.** "Tohil, Auilix and Hacauitz grew greater in their hearts" made the gods the subject. But chi qui ꜭux ri Tohil … is the possessor construction of chi qui vach ri Balam Quiꜩe in U54 and U60, 'in the hearts of Tohil …', and Brasseur agrees ('le cœur de Tohil, d'Avilix et de Hacavitz s'exalta'). i now reads "the hearts of Tohil, Auilix and Hacauitz grew great again", and the note gives the construction. l was already literal.
21. **U60 · n · minor.** xmainic 'delayed' was "after Brasseur mavi x-mainic", which cites his letters for a sense he does not give. The note now quotes his 'sans (pour cela) cesser d'exister'. The drafter's 'without delay' stays, inferred.

### Findings refused
1. **quila → qila (U5).** Kept. q- 'we' + il + -a fits 'let us see', and it is the reading change 2 extends to Coyobeh. 013's Quila kila is an unexplained cry, a different word.
2. **cohom → kojom (U24).** Kept. It is not the drum (015): the sense is wearing clothes (Brasseur 'dont ils pussent se vêtir'). Respelled letter for letter, nothing supplied.
3. **ꜩucuh → tzuquj (U32).** Kept. k or q is a choice of letter for Ximénez's c, not a restoration, and the sense here is 'provider, nourisher' (Brasseur 'notre soutien et notre nourricier'), the root of 025's tzuqun and 001's utzuqik. U5's 'seek' keeps tzukuj.
4. **xucut → xuk'ut (U54).** Kept. It is the verb 'show', published k'ut in 018.26 and uk'utunisaxik in 001. xukut 'side' is another word.
5. **ꜩuum, vꜩumal → tz'u'm, utz'umal (U24).** Kept. See ruling 3.
6. **U31 ꜭo ivech chi zach ri ꜫaꜫ qui biih** as Tohil's promise. Kept. Both readings are in the note, and the line is marked (?).
7. **U7 Xqui tao vꜩihol hun tinamit** as 'they heard tell of a citadel'. Kept. Brasseur's reading is in the note, and the word order allows both.
8. **U47 i drops the question.** Kept. The pinned text has "?", but the sense the note adopts (Brasseur 'Ne nous faites point d'affront maintenant que …') is a plea, and a negative plea in English reads as a statement.
9. **U57 "in exchange for fire"** for cambal ꜫaꜫ 'means of taking fire'. Kept. It is a fair English for what they are to give in order to take fire, and l keeps the literal sense.
10. **U4 "Only their hearts grew weary"** (xa 'only'). Kept. It is close to Brasseur's 'mais seulement', and it reads.
11. **U24 l "(tac)"** while the note calls tac the plural. Kept. Cloths is already plural in l, and (tac) shows the particle, as the published l does with untranslated particles.
12. **Cacchequeleb → Kaqchikeleb' (U20), Queche → K'iche' (U15, U18), que → qe (U6).** Kept, as in 025 (refused 2–3), and Brasseur ke.

### Drafter's open decisions: rulings
1. **Hacauitz vs Hacavitz in `i`.** **Hacauitz.** The house pattern changes only the colonial letters (ꜩ→tz, ꜫ→q'; Q'ucumatz, Camalotz, Tziz) and keeps Ximénez's u and v as printed. The log prints u in medial position (cabauil, Auilix), so Auilix and Hacauitz go together. (Vucub is the reading of vv, not a respelling.) Acauiꜩ → Hacauitz in `i` follows 022's Xhunahpu → Hunahpu, and `l` keeps Acauitz.
2. **The U58 bat sentence inside the quotation.** **Narration.** ꜭo vxic has the third-person v- 'his'. In the messenger's mouth it would have to describe someone else, and there is no one. Ximénez's reading, as Brasseur reports it ('his wings were like the wings of a bat'), describes the messenger, and Brasseur's French is narration ('Son être était …'). The quotation marks are ours (conventions), so this is an establishment slip, not a reading. I may not change `t`, so I changed `i` and the note (change 19). **For the owner:** move the opening “ in source/established/popol-vuh-026.txt from before `Ꜭo vxic` to before `In zamahel`, re-pin, and re-cut U58's `t`. Until then, `t` and `i` place the mark differently in this one unit.
3. **ꜩuum, vꜩumal: keep tz'u'm, utz'umal.** 'Skin, hide' is certain here (Brasseur 'la peau des bêtes' for both; the modern word is tz'u'm, tz'umal). The toggle rule supplies ejectives and glottal stops in certain words (as 025's amaq', ch'ax and tz'ib'aj). The double u is Ximénez's sign of the glottal stop, as in caam k'a'm and ꜭux k'u'x. It is not the uncertain-word case (025's k'uxlaan).
4. **qetaan / qetaam vs 025's ketaam.** **Keep qetaan, qetaam.** The writer speaks of his own day, Brasseur's French has 'nous' ('que nous connaissons encore aujourd'hui', 'nous les connaissons'), and the published 018.51 and 021.21 already give quetaam as qetaam 'we know'. 025's ketaam is a different person (the men who did not know). Change 6 adds the precedent to the note.
5. **Vucub Pec, Vucub Zivan in `i`**, with 'Seven Caves, Seven Ravines' in the note. Agreed, as Vucub Caquix.
6. **U31, U7, U56 readings** (decisions 4–6). Agreed (refused 6–7; U56's Brasseur quotation corrected in change 18).
7. **ca ꜩucuh → tzuquj; Ahquix, Ahcahb for every spelling; Cacchiqueleb.** Agreed (refused 3, 12).

### Proposed house renderings (drafter-notes.md): view
I endorse all fifteen, with two amendments:
- ca ꜩucuh, ca coon; iꜩucun: the `i` for iꜩucun is "the one you provide for (?)" (change 17). The row should read "our provider, our sustainer (?); the one you provide for (?)".
- Add ꜩuum, vꜩumal (026) 'skin, its skin' → skins (mt tz'u'm, utz'umal).

For the glosser:
- coyobeh is qoyob'ej, with q- 'we'.
- iꜩucun is 'the one you provide for (?)' (025's sense), not 'your provider'.
- vbinaam here is 001's 'named'.
- qui ꜭux ri Tohil is 'the hearts of Tohil' (U59).

### Counts (pass 1)
- major: 0
- minor: 10 (changes 2, 5, 7, 9, 10, 17, 18, 19, 20, 21)
- style: 11 (changes 1, 3, 4, 6, 8, 11, 12, 13, 14, 15, 16)
- total changes: 21 (27 field edits, one of them an mt entry)
- refused: 12
- left for the owner: the U58 quotation mark in the established text (ruling 2).

## Pass 2

Since pass 1 the opening quotation mark in U58 was moved in the established text (now `Ꜭo vxic, quehe ri vxic zoꜩ. “In zamahel …`), the part was re-pinned, and U58's `t` updated. I re-read all 60 units fresh: K'iche' against `l` word by word, `l` against `i`, the labels against the forms, the couplets, stock English, and every mt (same form, same mt within the part, apart from the sense splits pass 1 checked). I checked all 70 novel entries and the 5 `__broaden__` entries in gloss.json against the units, novel-forms.json, known-forms.json and popol-vuh-glossary.json, by script and by hand. For each of the 221 known forms I read the published entry against this part's use. I read Brasseur 1861 (OCR l. 28938–29425) only to verify quotations used in the gloss. No modern translation was opened or recalled.

I made the edits with one script: `json.load`, exact replacements each asserted unique (three gloss entries rewritten whole), `json.dump(ensure_ascii=False, indent=1)`. The script asserted that:
- no `t` and no `mt` changed;
- every mt still has as many entries as WORD_RE finds tokens;
- the gloss keys are exactly novel-forms.json's 70 plus `__broaden__`;
- every novel entry's modern form is an mt of that token (case ignored);
- every broadening begins with the published entry copied whole plus " · ", and its new modern form is an mt of the token here.

### Checks run
- **U58 after the re-pin.** `t` and `i` now agree (narration, then “In zamahel …”). `l` still opened the quotation before There-is, and the note still asked the established text to move its mark. Both fixed (units change 3).
- **Units otherwise.** The pass-1 edits read cleanly in context. Labels, couplets, house renderings and the mt hold. I found one wrong label in `l` (U3) and one `i` that added a word not in the line (U5).
- **Gloss: modern forms.** One disagreed with the mt: coyobeh had koyob'ej against the mt Qoyob'ej (pass 1 change 2). All others agree.
- **Gloss: pass-1 rulings not carried in.** The glosser wrote from the pre-review units in six places: coyobeh (q-), iꜩucun ('your provider'), vahavah (Brasseur's 'is he not your lord'), xubac (the fire-drill), xmainic (Brasseur's mavi x-mainic cited for 'without delay'), xrucah (x- + r- + u-). All six are corrected below. hacauiꜩ had Brasseur's Hacavitz against ruling 1.
- **Broadening prefixes.** All 5 of the glosser's entries are exact, and so are the 5 added here.
- **Brasseur quotations in the gloss.** These hold: 'en bon ordre', 'que descendit', 'peau' / 'ornement' / 'se vêtir' (l. 29091–29093), 'leur feu brillait déjà', 'qui éteignit le feu', 's'éteignit', 'se réchauffèrent' (miquic, l. 29224), 'engourdis', 'se remplit de tristesse', 'induits en erreur', 'notre éducation', 'celui que vous soutenez'. Wrong: vahavah, xubac, xmainic (gloss changes 3–5).

### Units: changes (unit · field · severity · what was wrong · what was done)
1. **U3 · l · style.** chi chahin was "guarded" in `l`, while the note has 'to guard, to keep' and U5's identical chi chahin has "to-guard". Changed to "to-guard".
2. **U5 · i · style.** "let us find what we may burn offerings (?) before" added "offerings", which is not in the line. coh ꜩihon ta chuvach is 'we may kindle (?) before it' (`l`, the note). Changed to "let us find one before whom we may kindle fire (?)".
3. **U58 · l, n · minor.** After the re-pin, `l` still opened the quotation at “There-is …”, against `t` and `i`. The note still said the established text opens it before Ꜭo and should move its mark. `l` now opens at “I messenger …”. The note now reads "The sentence is the narrator's, and the quotation opens at In zamahel: …", and keeps the reasons.

### Units: findings refused
1. **U3 l "(oc)"** while the note glosses Mahabi … habi oc 'not yet'. Kept. The particle is shown as written and the note explains it.
2. **U56 "let them give to you (?)"** against Brasseur's 'ce qu'elles vous ont donné à vous'. Kept. The sentence is marked doubtful in `l`, `i` and the note, and the drafter's reading is open to the words.
3. **U4 "Only their hearts grew weary"**, U11 "Here is what we sought", U33 "so let it be". Kept, as pass 1 found (each built from the K'iche' and agrees with `l`).

### Gloss: changes (key · severity · what was wrong · what was done)
1. **coyobeh · minor.** The modern form was koyob'ej against the mt Qoyob'ej (pass 1 change 2), and the example quoted the toggle ("Koyob'ej na usaqirik"). The modern form is now qoyob'ej, and the example quotes the manuscript (Coyobeh na vzaquiric).
2. **iꜩucun · minor.** It read 'your provider … (are iꜩucun 'he is your provider')', against pass 1 change 17 and U55. It now reads "(?) the one you provide for", as 025's ꜩucun, with Brasseur 'celui que vous soutenez' and the other reading named.
3. **vahavah · minor.** It cited Brasseur's ahauah as 'is he not your lord', which is not his (pass 1 change 18). It now quotes 'que vous avez pris pour seigneur', 'whom you have taken for lord'.
4. **xubac · minor.** It said "as a fire-drill is turned", which pass 1 (change 13) found not to be Brasseur's, and it gave Ximénez's Spanish as Brasseur's. It now says that Brasseur's note gives Ximénez's dando vueltas en su zapato and takes bak as turning like an auger ('comme une tarière').
5. **xmainic · minor.** It cited "Brasseur mavi x-mainic" for 'without delay' (pass 1 change 21). It now marks the sense as inferred and quotes his 'sans (pour cela) cesser d'exister'.
6. **xrucah · minor.** The morphology was "x- + r- + u- + qaj", the split pass 1 (change 5) corrected. It now reads "x- completive + ru- 'he' + kaj, perhaps qaj 'come down'", which matches the mt xrukaj.
7. **hacauiꜩ · minor.** The English name was Hacavitz, Brasseur's spelling, against ruling 1 and every `i`. Changed to Hacauitz.
8. **ahcab · minor.** It called the Ahcahb "a K'iche' people". The published ahcahb is a title paired with Ahquix. It now reads "a title, the Ahcahb of 025 …, beside the Ahquix".
9. **ahcah · style.** "the Ahquix and Ahcahb of 025 as written here" glossed one word as two. It now reads "Ahcahb; a title … written so here (ahquixb, ahcah) …".
10. **vꜫaꜫ · minor.** "the q-shaped letter printed ꜫ" is not in the log or the notes, and U27 says ꜫaꜫ is written throughout with the ɛ-shaped tresillo. The claim is struck, and the example vꜫaꜫ amac 'the fire of the nations' is added.
11. **quy · style.** The example's "'all the many nations'" did not match `i`. It now reads "'all the nations were many (?) by now'".
12. **tulan · style.** "the citadel of the gods' giving" was garbled. It now reads "name of the citadel where the gods were received (Tulan Zuiva)".
13. **xhalcatih · style.** The example had "'their speech was changed'" for xhalcatih vꜭhabal. It now quotes ri amac with it: "'the speech of the nations was changed'".
14. **xucaam · style.** The example "'received it, for Tamub'" misread re Tamub. It now reads "ri xucaam chicut re Tamub 'which those of Tamub received'", as U15.
15. **cacchequeleb · style.** "Kaqchikel; name of a people (Cakchiquel)" now follows 025's form: "the Kaqchikel people; with plural -eb' …, doubtful (Brasseur Cakchequeleb); given as 025's Cacchiqueleb".
16. **ulic · style.** "they arrived here" pinned the form to its clause (the 'they' is xe's). It now reads "arriving here … (xe ulic 'they arrived here')".
17. **ꜭaz · style.** The example "e ꜭaz 'they are alive'" dropped the negative of the line. It now reads "mahabi e ꜭaz chi vi 'there was no life left in them'".
18. **ꜩucuh (broaden) · style.** The new reading put the (?) on 'provider' and gave 'sustainer', which is coon's half of the pair. It now reads "(inferred) provider; a noun …", with the (?) on coon in the example, and "not the tzukuj 'seek'".
19. **ꜫaꜫal (new broaden) · minor.** The published entry has only 'glory, majesty'. U34's que ꜫaꜫal 'were warmed by fire (?)' is a new sense (Brasseur 'se réchauffèrent', l. 29209). Added, marked doubtful.
20. **vcoc (new broaden) · minor.** The published senses are 'its going in' and 'its shell'. U12's 'his carrying frame (?)', after Brasseur's cok, is new (his note, l. 28938: the cok "est une sorte de cage ou de hotte"). Added as a guess.
21. **cana (new broaden) · minor.** The published senses are 'left behind' and 'yellow'. U56's cana chi 'until' (Brasseur 'jusqu'à ce que', reading cuna) is new. Added, marked (?).
22. **chire (new broaden) · minor.** None of the four published senses fits U57's chire na 'what (?)' (Brasseur 'ce qu'elles viendront donner'). Added, marked (?).
23. **mi (new broaden) · style.** None of the published senses covers U50's Mi xoh zachic?, where the note has mi marking the question. Added, inferred.

### Gloss: findings refused
1. **xcamouic** (U15, 'was received') against the published 'it was he who took'. Not broadened. It is the same form and verb; the -ow- of the emphasised doer fits vmam, vcahau, the receivers.
2. **camol** (U8, 'receivers of god') against 'taker, one who takes'. Not broadened: k'am 'take, receive' is one sense.
3. **chahin, quel, cul, vxic, vꜩin, vꜩinic, quetaam, vbinaam, que, zach, ꜩaꜩ, ꜭha, xe, vi, tah.** Not broadened. The published entries already cover this part's use: chahin 'guarding'; quel 'hang (inferred)'; cul '(guess) cloth'; vxic '(inferred) its wings'; vꜩin 'be finished, done for'; quetaam 'we know'; vbinaam 'named' (pass 1 ruling); que 'qe — for us'; zach 'lose, be lost'; ꜩaꜩ 'many, much'; ꜭha 'says'; xe' 'the foot, bottom of'; vi 'wi' — head'; tah 'ma … taj', with mahabi.
4. **ric, naonel, biih.** Kept. The analyses are short but correct, and each is general to the form.
5. **The other novel entries.** Kept. Each modern form agrees with the mt, the sense and doubt agree with `l`, `i` and the note, and the morphology holds.

### New house renderings (beyond drafter-notes.md)
None beyond pass 1's two amendments (iꜩucun 'the one you provide for (?)'; ꜩuum, vꜩumal → skins, mt tz'u'm, utz'umal).

### Counts (pass 2)
- Units:
  - major: 0
  - minor: 1 (change 3)
  - style: 2 (changes 1, 2)
  - 4 field edits in all; no `t` or `mt` changed
- Gloss:
  - major: 0
  - minor: 13 (changes 1–8, 10, 19–22)
  - style: 10 (changes 9, 11–18, 23)
  - 5 broadenings added (10 in all)
- Refused: 3 for the units, 5 for the gloss
