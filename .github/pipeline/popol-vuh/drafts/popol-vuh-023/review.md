# popol-vuh-023: review

## Pass 1

I read conventions.md (including "The modern-letters toggle" and the house renderings table), runbook.md (Reviewer), the Run 3 RUNBOOK §2 "Reviewer", packet.md (the pinned text and the establishment log), drafter-notes.md, units.json (48 units), groups.py, and 022's review.md. I also read the published 001–022, mainly 001, 004, 005, 007, 009–017, 019–022, and popol-vuh-glossary.json. I used Brasseur 1861 (OCR lines c. 27300–27670, his chapter 14) only to check meaning. I looked at one page image, i0072 (cropped with Pillow), for U14 `quix oc vi`. No modern translation was opened or recalled.

I made the edits with a script: `json.load`, then exact-substring replacements, each asserted unique, then `json.dump(ensure_ascii=False, indent=1)`. The script asserted that no `t` and no `mt` changed, and that every `mt` still has exactly as many entries as WORD_RE finds tokens. units_src.py has not been updated to match. gloss.json was not touched.

### Checks run
- **mt.** By script, I compared every mt with every published mt of the same manuscript form in 001–022 (case ignored). **No value differs from all the published values of its form.** Where a form has more than one published value, each choice fits its sense:
  - ca: qa 'we/our' in ¶2–¶4; ka 'ongoing' in U23 and U47.
  - chi: chik only in `Are chi cu` (U30), with the c shared, as in 007.29.
  - cat k'at 'burn', as 010.58 and 012.60, not kat 'you'.
  - catit katit (narrative), as 014/015.
  - cam and camoc: kam, kamoq 'die', as 007.9, not 017's k'amoq 'take'.
  - chac chak in U14 ('work', as 017.47) and in U33 ('beat', as 009.21 and 010.52).
  - oc: ok 'enter' in U14; oq after -inac in U44.
  - quih q'ij in U11, U17 and U46, as 016.38 and 017.9. 022's kij was a word not understood.
  - ic ik' 'moon', as 004.
  - ha Ja in a name.
  - quech kech, cochoch kochoch, cumal kumal, que ke, qui ki, quib kib'.

  I checked the 63 new tokens by hand against the letter rule. Marks are restored only for certain words:
  - k'at, in xk'aton and xuk'at.
  - chaqi'j, in xchaqi'j (published 003–017).
  - ch'umil, in uch'umilal (published 004, 007).
  - q'ij, in q'ijiloxik.
  - k'ab'awil, in xk'ab'awilax.
  - K'asam (see Decisions below).

  Uncertain words are respelled by the letters, with nothing restored: Chitaa, pakol, kolotajel, kochib'al, x, akam, xjeraxik, tolob', noj, tzako, ajmoker, chak, chapom, taon, likarinaq, tza, ajtza, xib'al, kekail, ajmoxwach, ajlatzab', kulutajik, kakal, Chatam, xojeroq, ketax, uwikik, xkiwik, wika, Xchataj, Junajpuil, kachb'il. Ejectives that Ximénez himself wrote (ꜭ, ꜫ) are respelled, never dropped.
- **README 5b.** U30's note opens "The manuscript has chata vleu, a misprint for Chatam Vleu, corrected here." U39's note opens "The manuscript has pucba chah, a misprint for Pucbal Chah, corrected here." Both are the required form, as 017, 018, 020 and 022, and both cite README rule 5b and QUESTIONS.md. In both, `t` carries the corrected name.
- **Establishment log.** Every item is mentioned in its unit's note, as the drafter's list says. I checked each one in the units:
  - U1: byh/biyh.
  - U2: the doubled xchi ca biyh, and the indent.
  - U3, U22: Xhunahpu.
  - U8, U23: coquic.
  - U11: quih; chuxic and chu hom (a/u); ruꜭ; ico chibal; the isolated x; the stroke over the first quic.
  - U14: ahmoquer and chacna vmac.
  - U16: licarinac.
  - U17: ꜩa.
  - U18: cabavil inked over, and the struck oher.
  - U19: zaquilah moxvach, and quecail with plain c.
  - U21: cacal.
  - U23: catit.
  - U27: xubinahʒah, and the underlined names.
  - U33: quetax.
  - U34: the indent, and the mark over ri.
  - U35: xbe/xhe, the blot, and the supralinear chah.
  - U38: vhunahpuil.
  - U41: quihiloxic.
  - U45: the blot on nicah zac.
  - U46: xegoheui, and hun cu quih.
  - U47: cachacanic.
- **Page check (U14).** On i0072 the line reads `chacna vmac quixoc vi mana`, and the letter after `quixo` is the same plain c as in `vmac`. It is not the tresillo that Brasseur's `og` would need. `oc` stands as established, and mt ok is right.
- **House renderings.** These are kept:
  - Vꜩ bala "Very well" (U10).
  - vbac vvach "his eyes" (U36).
  - zaquil al, zaquil ꜭahol "the clear light of the children, the clear light of the sons" (U13, U41).
  - chacatah- "brought low" (U44, about).
  - ꜫih, ic "the sun and the moon" (U46).
  - omuch ꜭaholab "the four hundred boys" (U47).
  - Xhunahpu → Hunahpu in `i`, with the note (U3, U22).
  - qui cahau "their fathers".
  - choh "the oven (?)" (U24, as 021).
  - xot "griddles" (U12).
  - Zipacna and Pucbal Chah kept.
- **Cross-references in notes**, checked against the published text:
  - 004 cobizah.
  - 011/012 Pucbal Chah.
  - 007 xcolotah.
  - 016 ca tahin.
  - 022 Tocob nu vach.
  - 012 ivech, quic holomax.
  - 019 xnoh.
  - 001 ahbiz.
  - 014 caxcol rail, mi xbizonic, ca xibin.
  - 010 tucur.
  - 015 tacchih, maixic, xcube, ziquix.
  - 016 canahoc.
  - 017 chu nicahal vpa cochoch (017.60), cazlic, chaquihic.
  - 013 cacal, chivi.
  - 003 chacanic.
  - 007 the Motz.
  - 020 culoc, cuba.
  - 004 ꜫihil.

  Four were wrong (changes 1–4).
- **Grammatical labels**, checked against each form. Wrong or loose: U27 `l`, U37 xuric, U42 `l` (changes 5, 14, 10). The rest hold:
  - xi camizah (ergative i-).
  - quix ca zach (object ix, doer ca).
  - xoh macunic (-un- + -ic).
  - chapom -om.
  - taon, xcaton, ca ziquin, the antipassives.
  - xcabauilax, xcubax, quix ziquix, the passives.
  - xchacatahinac -inac.
  - cahavarem c- + ahau + -arem.
  - camul.
  - natabal -bal.
  - xe banou, the agent focus (as 015/022).
  - are … vi focus (U26, U29, U30).
- **Couplets.** All kept in `i`:
  - xchi ca biyh ×2 (U2).
  - qui rail, qui caxcol (U5).
  - quix ca zach / quix camizah (U7).
  - mana nim … / mavi nim … (U11).
  - the xa lines and ral quim, ral tolob (U12).
  - zaquil al, zaquil ꜭahol (U13, U41).
  - zachic / maixic (U16).
  - oher … oher (U17).
  - chi mac, chi labal (U18).
  - nimal, cacal (U21).
  - canahoc / xcanah (U39).
  - nabe … nabe (U41).
  - i camic, i zachic (U43).
  - vpam cah, vvach vleu (U46).

  U45's xe acan … xe acan had been varied to "climbed … rose", and it now repeats the verb (change 12).
- **Remembered English.** None found. "Have pity on us" is 007's and 022's, "So be it" is the published Ta chuxoc, and the French-derived guesses (bees, shelling maize, painted faces, descendants, funeral honours) are marked and attributed.

### Changes (unit · field · severity · what was wrong · what was done)
1. **U18 · n · minor.** cabauil was cited as the word "of 011". It occurs in 001.25 and 005.2, and not in 011. Changed to "(001, 005)".
2. **U15 · n · minor.** "as in 010's rax camic 'sudden death'": rax camic is in 009.36, and 010 has no rax. Changed to 009.
3. **U33 · n · minor.** xqui chac 'defeated' was called "the uncertain word of 017". 017.47's chac is 'work' (v chac cumatz). The 'beat, win' chac is 009's que ca chac and 010's xqui chac, both with the toggle chak. The note now cites them.
4. **U48 · n · minor.** achbil was called "new". The root is published as the verb 'accompany': cachbilah (005.39), cachbilan (014.26) and achbilai (021.16). The note now says so. The noun 'companion' is still marked as inferred, and mt kachb'il is consistent with 014's kachb'ilan.
5. **U27 · l · minor.** xcabauilax has no e- (3sg), but `l` had "they-were-made-gods". The note itself says 'it was made a god'. Changed to "it-was-made-god". `i` keeps the plural canes, which are the sense.
6. **U28 · l · style.** `l` "Living(?) Cane" disagreed with `i` "Living Cane" (unmarked) and with the note ("The root is certain"). The text itself explains the name by the sprouting (U31). The mark is removed, and the (?) on Chatam stays.
7. **U30 · i · minor.** `i` "because on Chatam Vleu they had planted the canes, Cazam Ah" added a 'because' that is not in the K'iche' (there is no rumal) and moved Cazam Ah. The line is a naming: "Chatam Vleu: Cazam Ah on Chatam Vleu, they planted the canes there". Changed `i` to "And she named it Chatam Vleu: Cazam Ah on Chatam Vleu, where they had planted the canes."
8. **U35 · i, n · minor.** `i` "they wanted his face to be made" gave xrah a doer. Published 017.43 reads xrah + noun as the construction with no doer of its own ('it was to be'), and Brasseur has 'on voulut'. Changed `i` to "and his face was to become again just as it had been". The note says so.
9. **U39 · i · minor.** `i` had "the hearts … which were left behind; they stayed on at Pucbal Chah". v ꜭux is singular, xcanah is 3sg, and the bare 'they' would read as the boys, who leave. Changed to "the heart of their fathers, which was left behind; it stayed on at Pucbal Chah". The canahoc / xcanah pair is kept.
10. **U42 · l · minor.** `l` had "to-them … their-heart". chirech is 3sg, and v ꜭux is 'his heart', as the unit's own note says. Changed to "to(-him) their-fathers … his-heart". `i` keeps the plural, as the note explains.
11. **U44 · i · style.** "their parting counsel": 'parting' is not in the K'iche'. Removed.
12. **U45 · i · minor.** `i` had "climbed up from here", against `l` "hither(?)", which is the opposite direction (Brasseur 'par ici'). The couplet xe acan … xe acan was also varied to "climbed … rose". Changed to "Then they climbed up this way (?), here into the midst of the light, and at once they climbed into the sky."
13. **U47 · i · style.** "rose up as well (?)": 'as well' is Brasseur's 'également', and there is no word for it in the K'iche'. Removed.
14. **U37 · n · minor.** Xuric was glossed "'it reached, it was found'", a passive gloss for the active x- + v- + ric. The note now gives "'he (one) reached it' … active, with the doer not named" and says the English turns it. `i` ("his name came back to him") is kept as the natural English for the recovery (see refused 6).
15. **U11 · n · style.** "as in 022's mayo quih … the toggle gives q'ij" could be read as saying 022's toggle gave q'ij. It gave kij, for a word not understood. The note now says that here the word is certain, as in 016's tiquil quih and 017's qui quih.
16. **U38 · i · style.** "his mouth could no longer say the name" added a modal that is not in maui xu biyh chi. Changed to "his mouth said no more the name".

### Findings refused
1. **U14, the focus reading (drafter's point 1).** Kept. are + vi is the house's focus frame (U26, U29, U30 in this part, and published 015/022), and are is not a vocative. On i0072 the verb is plainly `oc`, not Brasseur's `og` (ꜫ). His address reading and 'pleurez-le' both need a different text. The note gives both readings, and the sense fits the sentence: Xibalba keeps only the wicked.
2. **U45–U46, who rises (point 4).** Kept as drafted. The subject has run unbroken through U40–U44 (the boys speak, set at rest, counsel), and chique 'to them' in U46 has no new antecedent. The grammar leans to the boys but does not decide, and the note says so. Brasseur's '(leurs pères)' is reported. The about follows the brief.
3. **U48 cachbil xuxic (point 5).** Kept. xuxic is plainly 'became' (completive), not Brasseur's pluperfect 'had been'. 'Their' most naturally refers to the two who rose. If those are the fathers, Brasseur's reading follows anyway. The note gives both.
4. **Cazam → K'asam (point 6 in the notes; drafter's offer of Kasam).** Kept. The text itself explains the name by the sprouting (U31 rumal xpe vtux ah). The root is ꜭaz 'live', and 017's cazlic → k'aslik is the precedent for this hand's plain-c spelling of the root. Only the ejective of a certain root is restored. The -am is respelled as written.
5. **cacal (U21).** I kept mt kakal and 'glory (?)'. 013 kept kakal for the same spelling, and the word is not certain. Two senses ('angry' 013, 'glory' here) are both guesses, and both notes say so. Restoring marks would require a certain word. The new sense is for the glosser's `__broaden__`.
6. **U37 `i` "First his name came back to him".** Kept. The active form has an unnamed doer, and English has no neutral impersonal ("one reached his name" is stiff). The sense of recovery is preserved, and the note now states the form (change 14).
7. **zaquil al, zaquil ꜭahol in U41 (point 3).** I kept the house rendering. It is fixed in the conventions table and published in 001/004 (004.32 uses it after rumal too). "The children of light, the sons of light" would be a new house rendering, and only the owner can change the table. It reads stiffly but correctly. *For the orchestrator:* this may be worth raising.
8. **U9 qui biyh la, "qui, k- 'ongoing' + i- 'you (pl.)'".** Kept. With the 2pl i cahau just before, k- + i- (ergative) is the natural analysis, and la is the published respectful particle. A 3pl 'respect' form would give the same toggle.
9. **U25 `i` "made a fire" for xcaton (`l` "burned(-offerings)").** Kept. The antipassive leaves the thing burned unnamed, 'made a fire' renders that, and it is Brasseur's sense ('ayant allumé').
10. **U17 xrah "singular for the lords as a body".** Kept. Unlike U35, xrah here has an object (ꜩa) and a beneficiary (vinac), and Brasseur's 'ils aimaient' supports a doer. The line is marked (?).
11. **U33 'defeated' for chac.** Kept. The house ban on 'defeated' is for chacatah- ('brought low'), and chac 'beat' is a different verb (010 has 'beaten'; either is fair).
12. **U24 `i` "the canes had put out shoots, and then they had dried up again; and when the boys were burned … put out shoots once more".** Kept. The order of drying and sprouting looks inverted against 017's sign, but that is what the text says, and Brasseur has it too.

### Drafter's open questions (decisions)
1. **U14:** keep the focus reading (refused 1).
2. **Names of the canes:** agree. Each is glossed once in apposition, and after that only the names are used. The l/i mismatch in U28 is fixed (change 6).
3. **zaquil al in U41:** keep the house rendering. Flagged for the owner (refused 7).
4. **Who rises:** keep the bare 'they' and the note (refused 2).
5. **cachbil xuxic:** keep (refused 3).
6. **pacol 'avengers (?)':** keep. It is an agent noun in -ol, and the root is unknown.

### Proposed house renderings (drafter-notes.md): view
I endorse all seven: pacol 'the avengers (?)'; the names of the canes kept and glossed once (Nicah Ha, Nicah, Cazam Ah, Chatam Vleu); ahꜩa, ahtucur 'the ones of evil (?), the ones of the owl' (no peoples' names in `i`); xcabauilax 'were worshipped as gods'; pom 'copal'; vchumilal cah 'the stars of the sky'; cachbil 'their companions'. For the glosser: cachbil/achbil should be tied to the published cachbilah/cachbilan (change 4), and chac 'beat' in U33 is 009/010's sense, already in the glossary.

### Counts (pass 1)
- major: 0
- minor: 11 (changes 1, 2, 3, 4, 5, 7, 8, 9, 10, 12, 14)
- style: 5 (changes 6, 11, 13, 15, 16)
- total changes: 16 (17 field edits)
- refused: 12

## Pass 2

I checked all 59 novel entries and the 13 `__broaden__` entries in gloss.json against the revised units.json (the mt, `l`, `i` and `n` after pass 1), novel-forms.json and popol-vuh-glossary.json, by script and by hand. I edited gloss.json and units.json by script: load, asserted replacements, then `json.dump(ensure_ascii=False, indent=1)`. After the edits the script asserted three things:
- every novel entry's modern form equals an mt the text uses for that token (case ignored);
- every broadening begins with the published glossary entry copied whole plus " · ";
- every new reading's modern form is an mt of the token in this part.

### Checks run
- **Keys.** All 59 keys in novel-forms.json are present. No entry is extra, and none is already in the glossary.
- **Modern forms.** All of them match the revised mt. Two of them now match only because the mt itself was changed (change 1).
- **Broadening prefixes.** All 13 of the glosser's entries are exact, and so are the 3 added here.
- **Re-check after pass 1.** I re-ran the make_units checks with my own script, without running make_units.py, which would have overwritten units.json from units_src.py. Every `t` equals its cut.json pieces joined. No unit straddles a paragraph. The units tile the 14 paragraphs (652 words). Every paragraph's first piece starts a unit. Every mt count matches WORD_RE, and the first-letter case of every mt follows its token. No `t` changed.
- **New senses (the broaden list).** I compared every known form in the part against its published glossary senses. Covered already, so no broadening is needed:
  - quic 'rubber'
  - oc 'enter'
  - ruꜭ 'and, besides'
  - chirech 'to him'
  - xuric 'it reached'
  - camul
  - chel
  - ive
  - chivi 'any more'
  - vtux
  - ah 'cane'
  - ha 'house'
  - choh
  - zachic
  - maixic
  - ziquixic
  - nimal
  - cat k'at 'burn'
  - cam 'die'
  - catit
  - quech
  - que
  - xꜭhau
  - canoc
  - xcanah
  - quih q'ij 'sun, day'
  - la
  - xrah
  - acan
  - banou
  - and the rest

  Three were not covered: ral, pixabic and chuvi (changes 10–12). cacal 'glory (?)' had already been added by the glosser.

### Changes (item · severity · what was wrong · what was done)
1. **U9 and U19 mt; mucul and ahmuculic · minor.** The toggle gave mukul and ajmukulik. The published muc 'bury' is muq everywhere (008, 011), and so is the glossary entry for muc. Pass 1 missed this because both forms are new. mt changed to muqul and ajmuqulik, U9's note now says so, and the two gloss entries follow. (t unchanged; counts still match.)
2. **vmac; U14 l · minor.** The entry had "its sin, their sin; u- 'its'", and `l` had "their-sin". u- is 3sg. The entry now reads "his (its) sin; u- 'his, its'", and `l` reads "his-sin". The note's free 'their sin' is kept for the sense.
3. **pacol · minor.** The entry compared it to "Ajtzak 'Builder'", a modern form that does not exist. The published Ꜯacol is Tz'aqol. Corrected.
4. **ꜩaco · minor.** The entry gave it "(?) bees, breed (?)". It cannot be both. The unit assigns 'breed' to ꜩaco, and 'bees' only to the phrase. Rewritten: "(?) breed, multiply; with rib' 'itself' …", with Brasseur's French as the guess.
5. **noh · style.** The entry gave no sense of its own. "(?) bees (?), after Brasseur" was added before the existing text.
6. **cahavarem · minor.** The morphology was muddled ("kajaw 'lord' (k- 'their' before a vowel + ajaw)"). It now reads "k- 'their' (ki- before a vowel) + ajaw 'lord' + -arem". The meaning is now 'their lordship', since the form carries the k-. The entry also notes that this is the published cahauarem with v.
7. **cachbil · minor.** Pass 1 change 4: the entry now links achb'il to the published achb'ilaj and achb'ilan 'accompany' (cachbilah, cachbilan, achbilai), and marks 'companion' as inferred.
8. **tacchinel · minor.** The entry was unmarked, with "takchi- 'urge on'" given as certain. The glossary's takchij is itself a guess. The entry is now marked (?), cites takchij as a guess, and gives the agent ending -inel.
9. **culoc (broaden) · minor.** The example read "'they climbed up from here'", which is the `i` that pass 1 change 12 corrected. It now reads "'they climbed up this way (?)'".
10. **ral (new broaden) · minor.** The glossary has only "her child, the child of a woman". U12 uses ral for the young of the grass and the wilderness. Added.
11. **pixabic (new broaden) · minor.** The glossary has only the intransitive verb. U44 has qui pixabic 'their counsel', a noun with a possessor. Added.
12. **chuvi (new broaden) · minor.** U15's chuvi 'about, concerning' (heed what was said about the blood holomax) was not covered by 'on top of' or 'after'. Added, marked inferred.
13. **xcaton · style.** It was pinned to 'she'. The form has no person marked (3sg). Changed to "burned, made a fire (of offerings)".
14. **xucat · style.** It was pinned to 'she'. Changed to "he/she burned it", and the example is kept.
15. **hunahpuil · style.** The entry was glossed "his Hunahpu-ness", but the form has no u-. Made general, with u Junajpuil as the example.

### Findings refused
1. **xchacatahinac "(?) had been brought low".** I left the (?) in. The glossary's chacatah is itself "(uncertain)", so the mark is consistent.
2. **cazam "(?) living".** I left the (?) in. The root k'as is certain, which justifies the toggle (pass 1, refused 4), but the -am ending is not otherwise known.
3. **Hapax entries that quote their line** (tahic, noh, taon, cochibal and others). Kept. For a word met once, the example is the only evidence, and the meanings are stated generally.
4. **The drafter's proposed broadenings for quic 'rubber', oc 'enter', choc, cuyu, mac and chac.** The glosser handled choc, cuyu, mac and chac. quic and oc are already covered by published senses, so no broadening was added for them.
5. **camoc (broaden) gives a third value, kamoq 'died', beside the optative kamoq.** Kept. The published entry has 'let him die', and this part's use is a plain statement (pass 1). The broadening says so.
6. **quecail, quetax, ahmoquer and the other unrestored new words.** Their entries respell by the letters and say why, so they are kept.

### Counts (pass 2)
- major: 0
- minor: 11 (changes 1–4, 6–12)
- style: 4 (changes 5, 13–15)
- total changes: 15 (units.json: U9 mt + n, U19 mt, U14 l; gloss.json: 12 entries changed, 3 broadenings added)
- refused: 6
