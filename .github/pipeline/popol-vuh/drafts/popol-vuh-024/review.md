# popol-vuh-024: review

## Pass 1

I read conventions.md (including "The modern-letters toggle" and the house renderings table), runbook.md (Reviewer), the Run 3 RUNBOOK §2 "Reviewer", packet.md (the pinned text and the establishment log), drafter-notes.md, units.json (47 units), groups.py, and 023's review.md as the model. I compared against the published 001–023 by script (every mt, and the l / i / n of every form cited in a note), and read popol-vuh-glossary.json where a sense was in question. I read Brasseur 1861 (OCR lines 27702–28110, his third part, chapters 1–2) only to check meaning. I did not need the page images. No modern translation was opened or recalled. gloss.json, which appeared in the folder during the review, was neither read nor touched; it is for pass 2.

I made the edits with a script: `json.load`, then exact-substring replacements, each asserted unique, then `json.dump(ensure_ascii=False, indent=1)`. The script asserted that no `t`, no `mt` and not the `about` changed, and that every `mt` still has exactly as many entries as WORD_RE finds tokens. units_src.py has not been updated to match.

### Checks run
- **mt.** By script, I compared every mt with every published mt of the same manuscript form in 001–023 (case ignored). **Only xcut → xk'ut (U9, U15) differs from all the published values of its form.** The published xkut is 'struck' or 'ground'. Here the word is cut 'show', which is published as k'ut in 018.26's xqui cut v vach, so xk'ut stands (refused 1). Where a form has more than one published value, each choice fits its sense:
  - ca: ka 'ongoing' in U6, U8, the first ca of U43, and U47's Ma ca. It is qa 'we/our' in U19, U20, U24, U25, the second ca of U43, and U47's ca ꜯac, ca bit. Brasseur's ka / ca spellings agree.
  - quilo kilo 'they' (U31, Brasseur qu'ilo). xquilo xqilo 'we' (U43, Brasseur x-k'ilo). xquetamah is xqetamaj in U43 (Brasseur x-k'etamah) and xketamaj in U47 (Brasseur x-qu'etamah).
  - cab kab' 'honey'. vcab ukab' 'second'. cho cho 'lake'. cah kaj ('sky' and 'four'). catit qatit in speech. ha ja' (see decision 3). Qui ꜩih is Qi tzij, as quiꜩih is qitzij throughout. vi is wi' only as 'head' (U6). coh is koj, both 'we' and 'put' (published 005, 006, 017, 018).

  I checked the 87 new tokens by hand against the letter rule. These are restored, and each is a certain word or follows the published form:
  - xna'ojix and chi'inik (published naoh na'oj; MS ii for the glottal stop).
  - ch'ab'al, naqaj, ch'utin, loq'olaj and q'alaj.
  - Aq'ab' (aꜫab written letter for letter with plain c; Ximénez's 'Tigre de la nuit').
  - tz'uk (001's cah ꜯuc).
  - k'amowanik and k'amowaj (published camo k'amo; Brasseur's q = ꜭ).
  - Q'ukumatz and Tepew (the names).
  - xq'aleik (see refused 2).

  Everything else is respelled letter for letter. That includes Kitze, Iki, Majukutaj, kel, kuxlab', ukaal, ruch'a, rapenal, kalal, kanaisaj, pukuj, kilaj, kako, k'ojei, Juchalik, solwachij, solmukuj, kilixtaj, naon and riy. Ejectives that Ximénez wrote (ꜭ, ꜫ, ꜯ) are always respelled, never dropped. muc 'look' is muk, as in the published mucunic, and not 'bury' muq.
- **README 5b.** xcaleic (U2) and vcaal (U16) are left as written. Each note says the form is a candidate misprint and is doubtful.
- **Establishment log.** Every item is mentioned in its unit's note, as the drafter's list says. I checked each one, including the plain c of the first Cucumaꜩ with its a/u (U2), quibi (U2), the two vbeel (U9, U15), quz (U12), hulul (U13), rugha / rapenal (U17), the h-like t of vꜯaquic (U19), xavhuquel (U25), go quxlab (U30), the ah/oh of Ahꜯac (U45), the blot and cahꜩuc (U46), and our two paragraph breaks (U12, U19).
- **Cross-references in notes**, checked against the published text. These hold:
  - 002 Mix yopih, 005 xꜩac, 001 ry Iyom, 001 Hunahpu Vtiu, 019 ticon, 021 queex, 015 maui ahilan, 007/008 zcaquin chic, 001 xa vtuquel remanic palo, 021 e chaom, 023 quix taon, 020 mucum, 020 xecah, 009/015 libahchi, 001 vpa cah, vpa vleu, 004 vxecah, 002 qui ꜭhabal, 001 calah, 023 chitaa, 002 i vila, 020 zilobic, 001/002 caꜯac, cabit, 001 cah ꜯuc, cah xucut, 011/022 puz.
  - Six were wrong: U12 (008), U20 (005, 022), U30 (012), U31 (010), U45 (001), U8 (015 only). These are changes 2, 4, 9, 14, 15 and 18.
- **Grammatical labels**, checked against each form. Wrong:
  - U26 alanic: it is antipassive 'gave birth', not 'be borne' (change 12).
  - que in que vꜭhaxic (U18, U25): it is k- + e 'they', not 'thus' (changes 6, 10).

  The rest hold:
  - the ergative qui- / absolutive xe- pairs of U4.
  - the passives xnaohix, xꜩucux, xqueex, xe ꜩonox, xe ꜭaholaxic.
  - the root passive (intransitive) xe ꜯaquic, xe bitic.
  - -inac in nohinac, oquinac.
  - -ibal / -abal / -ubal in vachibal, quetamabal, mucubal, binibal.
  - the agent noun camol.
  - the ordinals vcab, rox, vcah.
  - quix / coh / xoh, k- + ix / oj.
  - chiuila and qui vilo with iv- before a vowel.
  - the loss of -o in quil before more words (U40).
- **l word by word, and l ↔ i.** U4 had l "grieved(?)" against i "deliberated" (change 1). U17's i did not follow the note (change 5). U38 and U18 added or dropped a word (changes 16, 7). The rest match.
- **Couplets.** All are kept in `i`:
  - ta … ta (U1).
  - mi … mi and xcaleic / xꜫale (U2).
  - chi queꜫumal, chi aꜫabal (U3).
  - the two pairs of U4.
  - ꜫana hal, zaqui hal throughout.
  - ꜩaꜩ chi … / ꜩaꜩ naipuch chi … (U12).
  - chuti … nima … ×2 (U15).
  - the two pairs of U17.
  - the three xa lines (U20).
  - mahabi … mahabi (U25).
  - the three verb pairs of U28.
  - xquiz quilo, xquiz quetamah (U31).
  - zolvachih / zolmucuh and vpam cah, vpam vleu (U32).
  - the three pa pairs (U34).
  - ma quix … ma quix (U36).
  - camul / oxmul (U41).
  - the xoh / coh lines (U42).
  - nah, nacah and nim, chutin (U43).
  - mi xoh … mi xoh and at … at (U45).
  - cah ꜩuc, cah xucut (U46).
- **House renderings.** These are kept:
  - Alom, Ꜭaholom; Ꜯacol, Bitol; Ahꜯac, Ahbit (`l` "He-who-builds, He-who-shapes").
  - Tepeu, Q'ucumatz.
  - queꜫum, aꜫab.
  - zaquil al, zaquil ꜭahol.
  - vinac ꜯac, vinac bit.
  - naual 'spirit power'.
  - binibal.
  - chuꜭhaxic.
  - ꜫih, ic.
  - puz is 'sacrifice' only for the verb (decision 6).
- **Remembered English.** None found. "The four corners and the four sides" and "the womb of the sky" are 001's renderings of the same words. The Brasseur-derived guesses (fruit names, 'strength and vigour', 'hidden things', 'drinks') are marked and attributed.

### Changes (unit · field · severity · what was wrong · what was done)
1. **U4 · l, i, n · minor.** xe naohinic, xe bizon is the same couplet as 001.27 (xe naohinic, xe bizonic), published as "they pondered, they worried". The draft had l "they-grieved(?)" and i "they deliberated", which disagreed with each other and with 001. Changed l to "they-pondered, they-worried also here" and i to "they pondered, and they worried here." The note now cites 001's couplet.
2. **U8 · n · style.** "yac is 'fox (?)' as in 015": 015 writes iac, and yac is 016's spelling. Changed to "as in 015 (written iac there) and 016".
3. **U12 · i · style.** "full of good things": quz is 'sweet' (l "sweet(-things)", and the note). Changed to "full of sweet things".
4. **U12 · n · minor.** "the quz 'sweet' of 008 and 012": 008 writes cuz (008.58), and quz is 012's. Changed to "of 012 (008 writes cuz)".
5. **U17 · i · minor.** The note says the English follows Brasseur's 'la chair et les muscles', but `i` had "the sinew (?) and the fat (?)". Changed `i` to "the flesh (?) and the muscle (?) of the people".
6. **U18 · l, n · minor.** que in que vꜭhaxic was labelled 'thus'. It is k- + e 'they', as in 003's quix vꜭhaxic 'you shall be called' (k- + ix) and this part's xe vꜭhaxic. l "thus they-are-called" became "they-are-called", and the note now gives the analysis.
7. **U18 · i · style.** Ta 'then' was dropped. Changed to "Then the Mother of children and the Father of sons, Tepeu and Q'ucumatz, as they are called, did this."
8. **U19 · i, n · minor.** `i` "our first mother and father" reads as one couple. The four men are meant, as the drafter says (decision 10), and U24 renders the same words as plural. Both are now "our first mothers and fathers".
9. **U20 · n · minor.** racan, vꜫab was cited as "(005, 022)". Neither part has racan. The published pair is 008's racan vcab (008.61). Corrected.
10. **U25 · l, n · minor.** The same que 'thus' as change 6. l is now "they-are-called", and the note refers to U18.
11. **U25 · i · style.** "we call them men, and men on their own" doubled a word that the K'iche' has once (xa vtuquel achih chi ca biyh). Changed to "they are men on their own, as we say."
12. **U26 · l, n · minor.** alanic was labelled 'be borne', with l "they-were-borne". The form is al + -an + -ic, the intransitive (antipassive) 'give birth', with ixoc put first: 'it was not a woman who gave birth'. Brasseur has 'La femme ne leur donna pas le jour', and `i` already said so. That form is set against the passive ꜭaholaxic + rumal. l is now "Not woman gave-birth(-to-them)", and the note gives both forms.
13. **U27 · l · style.** puz in xa puz, xa naual has l "wonder-power" in 001.44, the same pair, and `i` "sacred power" there. l is changed to "wonder-power" for consistency. `i` keeps "sacred power" (001's).
14. **U30 · n · minor.** "012's vꜭuxlal": vꜭuxlal is in 008, not 012. Corrected.
15. **U31 · n · minor.** "010's xquiz cut v vach": the phrase is 018.33's. Corrected.
16. **U38 · i · style.** "not clear to you?": the 'to you' is not in ma ꜫalah huyub, tacah. Removed.
17. **U41 · n · minor.** "Brasseur explains camo from cam 'take, receive'" misreports him. He says qamo for qamouah properly means 'offrir ou porter' ('Se porte (ou offre) plat à vous'). The note now gives that.
18. **U45 · n · minor.** "as the gods call Xmucane and Xpiyacoc grandmother and grandfather (001)": the words catit, camam are in 002 (Catoc ta cut pa ꜩih, Iyom, Mamom, catit, camam, Xpiyacoc, Xmucane). Corrected to 002 and quoted.

### Findings refused
1. **xcut → xk'ut (U9, U15).** Kept. This is cut 'show', published k'ut in 018.26, and Brasseur's 'leur montrèrent le chemin' supports it. The published xkut is a different verb.
2. **xcaleic → xq'aleik (U2).** Kept, although the meaning is a guess. The root is shown by its couplet partner xꜫale, two lines on, which Ximénez writes with the tresillo. The q' is that attested letter, not a restoration on sense alone. Brasseur's 'ennobli' points to the same root.
3. **Acab restored (Aq'ab'), Iqui not (Iki).** Kept. Acab is aꜫab letter for letter, with plain c for the tresillo (as 018's acab-looking aꜫab). Iqui does not match a known word letter for letter, so 'moon' is only Ximénez's gloss.
4. **quel kept kel** against Brasseur's Qel and the modern k'el 'parakeet'. Kept, because the identification is a guess.
5. **U30 `i` "their sight reached its mark".** Kept. xopon 'it arrived' needs a goal in English, and the clause is about sight reaching its object.
6. **U4 `l` "they-pucuh(?)-it", U5 "calal(?)", "canaizah(?)".** Kept. Leaving an unknown word bare in `l` and giving the guess in `i` is house practice (023's ahmoquer(?)).
7. **U3 `i` "They gathered, they came"** without plural xe-. Kept. The note says the reading is inferred.
8. **U42 coh bizonic "we-ponder" / "we think"** against 001's 'worried'. Kept. In the men's mouths, the answer to the gods' questions is plain thought, and 001's note gives 'ponder anxiously'.
9. **U29 chaom "handsome (?)"** where 021 is unmarked. Kept. The word is not otherwise known, and the mark is the safer course.
10. **U2 xꜩac.** Brasseur's x-tzak could stand for ꜯac 'build'. Kept as pinned: the letter is the tz ligature, and the guess is marked.
11. **k'amowanik / k'amowaj.** Kept. They follow the published camo k'amo (002), and Brasseur's q is ꜭ.

### Drafter's open decisions
1. **zaquil al, zaquil ꜭahol (U2).** Keep the house rendering. Left for the owner, as in 023 (refused 7 there).
2. **xꜩac vꜩinic 'has come due (?)'.** Agree. The guess is marked in l, i and n.
3. **ha cut vquiquel (U11).** **Left for the owner.** The parallel are cut … ; ha cut … (U10–U11) favours Brasseur's pointing word. No published part has ha as a pronoun, though, and 'water' is what the letters most often mean. Both readings are in the note, and the line is marked. If the owner takes Brasseur's reading, `i` would become "This became its blood …", and the toggle would need a ruling.
4. **riy (U10).** Agree that it is read as ri 'the' (doubtful). The toggle keeps riy, because the reading is not certain.
5. **Ꜭo quxlab (U30).** Agree.
6. **puz 'sacred power' (U27).** Agree in `i`. `l` now uses 001's "wonder-power" (change 13).
7. **Animal names (U8).** Agree, with (?) where marked.
8. **Fruit names (U13).** Agree. They are attributed to Brasseur.
9. **The four names.** Agree (see refused 3).
10. **ca nabe chuch, cahau.** Ruled plural both times (change 8).
- **Tepeuh → Tepew.** Accepted. The name is certain, and "Tepewj" is not a form. The note says the MS has the h.

### Proposed house renderings (drafter-notes.md): view
I endorse all thirteen, with three amendments:
- ca nabe chuch, cahau should be "our first mothers and fathers" both times.
- xa puz, xa naual should have `l` "only wonder-power, only spirit-power", as 001.
- the pair xe naohinic, xe bizon(ic) should be added to the table as 001's "they pondered, they worried".

For the glosser:
- alanic is the antipassive 'give birth', not a passive.
- que in que vꜭhaxic is k- + e 'they'.
- camo: Brasseur's gloss is 'offer, carry'.

### Counts (pass 1)
- major: 0
- minor: 12 (changes 1, 4, 5, 6, 8, 9, 10, 12, 14, 15, 17, 18)
- style: 6 (changes 2, 3, 7, 11, 13, 16)
- total changes: 18 (24 field edits)
- refused: 11
- left for the owner: decision 1 (zaquil al) and decision 3 (ha 'water' or pointing word)

## Pass 2

I checked all 69 novel entries and the 12 `__broaden__` entries in gloss.json against the revised units.json (the mt, `l`, `i` and `n` after pass 1), novel-forms.json and popol-vuh-glossary.json, by script and by hand. For forms the drafter listed as new senses, and for others whose use here is new, I also checked whether the published glossary entry already covers this part's use. I edited gloss.json by script: load, asserted unique replacements, then `json.dump(ensure_ascii=False, indent=1)`. After the edits the script asserted three things:
- every novel entry's modern form equals an mt that the text uses for that token (case ignored);
- every broadening begins with the published glossary entry copied whole plus " · ";
- every new reading's modern form is an mt of the token in this part.

units.json needed no further change (see the re-read below), so no `t` or `mt` changed.

### Checks run
- **Keys.** All 69 keys in novel-forms.json are present. No entry is extra, and none is already in the glossary.
- **Modern forms.** All of them match the mt. xmolomanik and juchalik differ from the mt only in capitals, because the mt is sentence-initial. majukatajil was capitalised in the entry and is now lower case (change 8).
- **Broadening prefixes.** All 12 of the glosser's entries are exact (xcut, cab, vachin, vachinic, vachibal, ticon, quel, pan, chire, quil, camo, mucum). So are the 6 added here.
- **The three pass-1 points.**
  - alanic: the published entry ('being borne, bearing … xe alanic "they were borne"') does not give the antipassive 'gave birth' with the woman put first, so it is broadened (change 13).
  - que: the published entry already has "ke — k- 'ongoing' + e 'they', before a verb", which covers que vꜭhaxic. vꜭhaxic 'being called' is also covered. No change.
  - camo: the camouanic entry repeated pass 1's misreport ('from cam "take, receive"') and is corrected (change 11). The camo broadening ('thanks … the root of k'amowanik') makes no claim about Brasseur and is kept.
- **New senses.** I compared every known form in the part against its published glossary senses. These are already covered:
  - que 'they', vꜭhaxic 'called', puz 'sacred power', vi 'head' (wi'), ha 'water', echa 'food', tinamit, chaom, pec 'pataxte', tapal, yac, vtiu, quz, ꜩaꜩ, coh 'put', xquiz, quilo, xquilo, xquetamah (both persons), cho 'lake', vxecah, xecah, qui 'truly' (qi), catit, camam, ꜭaholaxic, acab, vꜩinic, aponoc, vbeel, nao, tiha, xel, chique, camol, vꜩihel, vachibal (broadened), libahchi, racan, vꜫab, ahilan, xicou, vpam, zilabic, bizonic, ꜩonox, cumal, and the rest.

  Not covered: alanic, riy, xꜩac, mucunic, vquiquel and vilo (changes 13–18).
- **Re-read of units.json.** I re-read all 47 units after pass 1, against the glossary entries and the published parts. The cross-references I had not checked in pass 1 hold (010 and 021 camol que; 021 queex cahim hal; 001 calah; 002 i vila; 023 chitaa; 004 vxecah). The pass-1 edits read cleanly in context. I found nothing new to change.

### Changes (item · severity · what was wrong · what was done)
1. **xꜩucux · minor.** The entry analysed the form as "tzuk 'seek' + -ux, passive". The root is tzukuj (the published ꜩucuh), and the passive is -x. Corrected.
2. **pucuh · style.** The entry mixed the spellings ("xqui tzucuh"). It now quotes the manuscript form xqui ꜩucuh.
3. **bizon · minor.** The entry had 'deliberate (?)', which pass 1 change 1 replaced. It now reads "worry, ponder anxiously; b'is + -on, intransitive", with the couplet of 001.
4. **xyopihic · style.** The entry quoted "002's mix yopij", a modern respelling presented as a quotation. It now quotes the manuscript: Mix yopih ravaxic, vzaquiric.
5. **xqueex · minor.** The entry quoted "021's keex jim jal". 'jim' is invented: 021's mt is kajim, and the manuscript has queex cahim hal. Corrected to the manuscript form.
6. **vꜫabchial · minor.** The entry had "sinew, muscle … after Brasseur 'les muscles'". After pass 1 change 5, `i` gives vꜫabchial as "flesh (?)", which is Brasseur's first word, 'la chair'. The entry now gives "(?) flesh", after 'la chair'.
7. **vꜫanaal · minor.** The entry had "fat, flesh … after Brasseur 'la chair'", which is the reverse pairing. It now gives "(?) muscle", after 'les muscles', and q'ana 'yellow' as the note has it.
8. **mahucatahil · style.** The modern form was capitalised (Majukatajil), but it is a common word. Lower-cased.
9. **taonic · minor.** The entry said the word was "written with an h-like t". The establishment log says that only of U28's taon; U36 and U42 have no such note. The claim is removed, and the morphology now follows the published taon entry.
10. **mucuna · minor.** The entry gave "muk 'look' + -a", which drops the -un of mucun. It now gives "mukun 'look' (muk + -un) + -a", as the U38 note has it.
11. **camouanic · minor.** The entry said "Brasseur explains camo from cam 'take, receive'". He says it means 'offer, carry' (pass 1 change 17). Corrected.
12. **ꜩuc · minor.** The entry had "corner (?)" for a word whose ejective the toggle restores as certain, and which `l`/`i` give unmarked. The (?) is removed.
13. **alanic (new broaden) · minor.** Added "alanik — gave birth; al + -an + -ik, the intransitive (antipassive) … mana ixoc xe alanic 'it was not a woman who gave birth', set against the passive k'ajolaxik + rumal" (pass 1 change 12).
14. **riy (new broaden) · minor.** The glossary has only 'her grandchildren', and U10 reads riy as ri 'the'. Added the reading, marked (?) and doubtful, with the note that the toggle keeps riy.
15. **xꜩac (new broaden) · minor.** The glossary has only 'it fell, came away', and U2 uses the word for 'has fallen due'. Added, marked as a guess.
16. **mucunic (new broaden) · minor.** The glossary has only "looking on, being looked at (inferred, uncertain)". Here the word is plainly intransitive 'look' (xe mucunic 'they looked', ma quix mucunic 'do you not look?'). Added.
17. **vquiquel (new broaden) · style.** The entry was pinned to 'her blood'. Added 'its blood, the blood (of people)'.
18. **vilo (new broaden) · minor.** The glossary has only 'I see it'. U39's qui vilo is k- + iw- 'you (pl.)' + il + -o, as the note says. Added.

### Findings refused
1. **xbiyh "x- completive + b'iyj".** Kept. The entry does not claim a person prefix, and 'told' is the sense in U8.
2. **ꜭohei "k'oj 'be'"** and **quilah "ki 'sweet'"**. Kept. Each repeats its unit's own marked guess (U36, U14), and both are flagged (?).
3. **xmolomanic and xulic as "it was a gathering / a coming".** Kept. This is U3's inferred reading, and it is marked.
4. **The glosser's broadenings** (xcut, cab, vachin, vachinic, vachibal, ticon, quel, pan, chire, quil, camo, mucum). All kept. Each is exact, general, and fits its use in this part.
5. **recha 'his food'** (published) for U8's 'its food'. Not broadened. r- 'his, its' is a pronoun choice, not a new sense.
6. **zilabic '(?) stirring'** (published) for U42's 'we move'. Not broadened. The published entry already gives the sense, and its doubt applies to 020's reading.

### Counts (pass 2)
- major: 0
- minor: 14 (changes 1, 3, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 18)
- style: 4 (changes 2, 4, 8, 17)
- total changes: 18 (gloss.json: 12 entries changed, 6 broadenings added; units.json: none)
- refused: 6
