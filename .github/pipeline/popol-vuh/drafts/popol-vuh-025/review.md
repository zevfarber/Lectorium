# popol-vuh-025: review

## Pass 1

I read conventions.md (including "The modern-letters toggle" and the house renderings table), runbook.md (Reviewer), the Run 3 RUNBOOK §2 "Reviewer", packet.md (the pinned text and the establishment log), drafter-notes.md, units.json (51 units), groups.py, and 024's review.md as the model. I compared against the published 001–024 by script (every mt, and the t / l / i / n of every form cited in a note), and read popol-vuh-glossary.json where a sense was in question. I read Brasseur 1861 (OCR lines 28100–28800, the end of his third part's chapter 2 and all of chapter 3) only to check meaning and to check every quotation of him in the notes. I did not need the page images. No modern translation was opened or recalled. gloss.json, which appeared in the folder during the review, was neither read nor touched; it is for pass 2.

I made the edits with a script: `json.load`, then exact-substring replacements, each asserted unique, then `json.dump(ensure_ascii=False, indent=1)`. The script asserted that no `t` and no `mt` changed, and that every `mt` still has exactly as many entries as WORD_RE finds tokens. units_src.py has not been updated to match.

### Checks run
- **mt.** By script, I compared every mt with every published mt of the same manuscript form in 001–024 (case ignored). **Only two forms differ from all their published values**, the two the drafter flagged: quetamabal → qetamab'al (U6) and quetal → qetal (U45). Both stand (rulings below). Where a form has more than one published value, each choice fits its sense:
  - ca: qa 'we/our' in U1, U5 (second ca), U12, U45. ka 'ongoing' in U3 and U5 (ca rah, first ca of ca ca nao). Brasseur's ka / ca agree in every case.
  - vcamic uk'amik 'taking' (015's sense; Brasseur u qamic, his q = ꜭ), not 006/007's ukamik 'death'.
  - quilo kilo 'they' (U2). quetaam ketaam 'they' (U33). quech qech 'ours' (U18). cuꜭ quk' 'with us' (U6; Brasseur kuq, 's'égaler à nous'). quil kil (U51). chique, chiquech chike, chikech 'to them'.
  - ha ja 'house' in nim ha (U24). xe xe' 'root' only in v xe vticaribal (U11). Cah kaj throughout (sky). oc oq, vi wi, cu k'u, ꜭux k'u'x throughout. qui ki throughout.
  - ꜭoh koj (U27): see the rulings.

  I checked the 98 new forms by hand against the letter rule. Restorations are confined to certain words or follow a published form: amaq' (Brasseur amag), na'ob'al and xna'ojin (published na'oj, 024's xna'ojix), ch'ax (as uch'axik), tz'ib'aj, tz'ononik (published tz'onoj, tz'onox), Tz'ununija, Aj Tz'ikinaja, Ch'umilaja (published ch'umil; the house Sotz'i Ja is the precedent for a name built on a certain word), tzuqun (published tzuqul), q'eqa, q'equmal, K'iche', Kaqchikeleb', Ik'oq'ij (every letter written). aia → aya is Ximénez's i for y (as 003's ieioh yeyoj). Everything else is respelled letter for letter, including the doubtful koon (against the published k'o'l of cool), k'uxlaan, kiritajik, yojo, xwab'ax, lemo, chuj, Ajkix, uka, nimaqil (nimac nimaq + -il), and all the names of ¶4–¶7 not built on a certain word. Ejectives that Ximénez wrote (ꜭ, ꜫ, ꜯ) are always respelled.
- **README 5b.** Both corrections (U2 vvach vvach vleu, U48 chipa caculha) are in the pinned text, and both notes open "The manuscript has …, a misprint for …, corrected here", as 014, 017, 018. U2 quoted a longer span than it corrected (change 3); U48 miscounted the earlier occurrences (change 15).
- **Establishment log.** Every item is mentioned in its unit's note, as the drafter's list says. I checked each against the log: vcamic (U1); xata and the doubled vvach (U2); ꜯac (U3); cabauil lower case (U4, U14, U44); the plain-c poc- words (U4, U18, U21, U25, U29); ta zaquiroc and the raised mark (U4); xvabax (U8); vticaribal (U11), vticaric (U23); ta qui xeꜭaztahic and both culel (U13, U15); Ꜩununiha, Caquixaha (U16); the five caret-like marks (U17, U19, U22, U27, U36); rie xocohauab (U17); quech (U18); Ahquix, Ahcahb (U19); relebal ꜫih (U21); Cauiquib, Nimhaibab, nim ha (U24); pocol, quirol (U25); vca amac, Cacchiqueleb, Ah Ꜯiquinaha, Tuhalha (U26); ꜭoh ꜭha (U27); ꜩibah (U29); chi ꜫecumal (U30); qui coon and the blotted word (U32); pa qui chiri, qui vꜭhabal, ꜫeca (U34); vxecah (U35); ziquih oc (U38); quiguxlaan (U40); ꜩononic, ꜩonoh, ahloꜫ ꜩih(e), ahxob (U41); cohauila cohata (U43); maha ꜩaco (U44); the supralinear ya (U45); the stroke after zac (U47); aia, Cucumaꜩ a/u, raht (U48); xe quilonic (U50); quil avachin, Iꜭoꜫih, the struck word (U51); Ximénez's indents (U1, U8) and our ten paragraph breaks.
- **Cross-references in notes**, checked against the published text. These hold: 015 vcamic; 024 Huchalic; 024 mucubal; 007/008 zcaquin; 024 ca ꜯac; 002/010 labe; 002 pocotahic; 001/002 chauaxoc; 024 Vꜩ ca ca nao; 002 banoh; 024 xe vꜭhaxic; 001 qui ꜭoheic; 002 mucun, 024 mucunic; 001 calah; 024 quetamabal, vtiqueric, qui ꜯaquic, ca nabe chuch; 018 culel; 001 xe naohinic; 006/014 varam; 006 xquicam; 020 hebel; 022 ꜭaztah; 001 xquicot; 024 nohinac; 010/012 quia; 003 xꜫecumaric; 007 binouic; 001/024 ꜩucul, cool; 007 pacalic; 024 vachibal; 002 qui ꜭhabal; 021–022 cay; 024 vxecah; 022 qui huyubal; 008 chuti huyub, nima huyub; 007 bec; 005 xquil; 003 natal; 002 ravaxic, vzaquiric; 024 xe ꜩonox, loꜫolah; 002 ahnim, ahxob; 020 Acaroc; 004/016 ꜩac; 010 pizcalih; 013 quetal, qui ꜩihel; 017 hoc; 001 lianic; 024 vꜩilah; 009 Voc; 002 ziquinic; 001 vpa cah, vpa vleu; 006 coh ꜭha. Wrong or missing: U4 (003 for 002), U48 (four for six), U50 (012's zelevachin not cited). Changes 4, 15, 16.
- **Brasseur quotations**, every one checked against his text and French. All hold except U45's "Brasseur k'etal": he prints ketal (change 14).
- **Grammatical labels**, checked against each form. Wrong: U6 cuꜭ "ca- 'our' before uꜭ" (q- before a vowel); U27 nimaquil "nima + -quil" (nimac + -il); U43 auila "vila (il + -a)" and ata "ta + -a"; U7 que vꜭhaxic as 'they are spoken of' after the list of names; U5 rah given as the bare verb. The rest hold: x- completive, xe- / qui- pairs, the passives xuxlabix, chax, xvabax (inferred), chalax; -ibal / -abal / -ebal / -ubal; -enac in elenac; -ol in ꜩihol; -ab and -eb plurals; ch- + a- in Chaya tah; moh = ma + oh; quixoquil, rixoquil; chu chax.
- **l word by word, and l ↔ i.** Every unit checked. U27's l did not match its note (change 12); U13's i departed from l (change 9); U7's second que vꜭhaxic was mistaken (change 8); U50's i did not follow the published sense (change 16). The rest match.
- **Couplets.** All are kept in `i`: xa ta … / xa ta … (U2); xa ꜯac, xa bit (U3); que pocotahic, que quiritahic and ta chauax oc, ta zaquiroc (U4, U45, U49); xmoyic / xmoyomobic (U9); v xe vticaribal (U11); qui ꜯaquic, qui bitic and ca mam, ca cahau (U12); culel, quixoquil (U13); chuti amac, nima amac (U18); vmam, vcahau ×4 (U24, U25); pocol, quirol (U25); qui ꜭoheic, qui binouic (U31); ꜩucun, qui coon (U32); ꜫeca vinac, zaqui vinac and qui vachibal / qui vꜭhabal (U34); ꜭo … ꜭo (U35); chuti huyub, nima huyub (U36); che, abah (U38); qui meal, qui ꜭahol (U41); at … at (U42); coh auila, coh ata (U43); maha ꜩaco, moh a pizcalih (U44); quetal, ca ꜩihol and chi be ꜫih, chi be zac (U45); raxal be, raxal hoc (U46); lianic, zaclianic / vꜩilah, zac vꜩilah (U47); ꜭazlem, vinaquirem (U48); xe quilonic, xe ziquinic (U50); vpa cah, vpa vleu and vinac ꜯac, vinac bit (U51).
- **House renderings.** Kept throughout: Alom, Ꜭaholom; Ꜯacol, Bitol; Heart of Sky / Heart of Earth; Tepeu (l Sovereign); Q'ucumatz (Cucumaꜩ, plain c, as 024); Youngest / Green Thunderbolt; vbac vvach 'eyes'; ꜭazlem, vinaquirem 'life, all that is made'; Ratit Ꜫih, Ratit Zac; binibal; vinac ꜯac, vinac bit; vpa cah 'the womb of the sky'; vxecah 'the world beneath the sky'; ꜭaztah (mt k'astaj); ca nabe … 'our first … fathers' plural (024); cabauil 'god'; relebal ꜫih 'where the sun comes out' (008); the four men's names with their mt.
- **Remembered English.** None found. The phrases that sound familiar ("they did not know what they had come so far to do", "do not forsake us", "as long as the sun goes") are each built from the K'iche' and the cited Brasseur French, and the guesses are marked.

### Changes (unit · field · severity · what was wrong · what was done)
1. **about · minor.** "the Rabinal, the Cakchiquel" used exonyms (Brasseur's French spelling for the second) where `i` keeps the manuscript forms (drafter decision 9). Changed to "the Rabinaleb, the Cacchiqueleb".
2. **about · style.** "the great star that goes before the sun" is Brasseur's 'précurseur', not the text, which says chalaxic ꜫih 'the birth of the sun'. Changed to "the great star at the birth of the sun".
3. **U2 · n · style.** The 5b opening quoted "xata zcaquin vvach vvach vleu" as a misprint for "vvach vleu", setting a five-word span against a two-word one. It now reads "The manuscript has vvach vvach vleu, a misprint for vvach vleu, corrected here".
4. **U4 · n · minor.** Ta chuxoc "the formula of the creators' decisions (001, 003)": 003 has only Vꜩ are chuxoc, not the formula; it is 002's (002.16, 002.29, 002.35). Changed to "(001, 002)".
5. **U3 · n · style.** "The gods have heard the men's thanks in the last part (they know everything, the great and the small)": the parenthesis read as if the gods were the ones who know everything, and the line actually repeats the gods' own complaint of 024.47 (Mavi vꜩ ri, mi xqui biyh). Rewritten to cite it and say the men know everything.
6. **U5 · n · style.** rah was glossed as the bare verb 'want'. It is r- 'it' + ah 'want', as in the published que rah. Corrected.
7. **U6 · n · minor.** cuꜭ was analysed as "ca- 'our' before uꜭ". Before a vowel the prefix is q- (as the same note says of quetamabal). Corrected to "q- 'our' before a vowel + uꜭ".
8. **U7 · l, i, n · minor.** que vꜭhaxic after the list of creators was taken as a second 'they are spoken of' ("so they are spoken of, as they made…"). After names, que vꜭhaxic is 'as they are called' in 024.18 and 023.19 (the house chuꜭhaxic). l is now "they-are-called", i "the Builder and the Shaper, as they are called, as they made over again…", and the note cites 024 and 023. The first Xe vꜭhaxic 'they were spoken of' is unchanged.
9. **U13 · i · style.** "their wives were made" for quixoquil puch xuxic, where l (and the same verb in the line) is 'came to be'. Changed to "and their wives too came to be".
10. **U16 · n · style.** "tzunun 'hummingbird'" was neither the MS spelling nor the modern one. Changed to "ꜩunun 'hummingbird' (modern tz'unun)".
11. **U20 · n · style.** "the sacrificers and other peoples were many" stated Brasseur's 'sacrificers' as fact, against the drafter's own rule (Brasseur's reading in the U19 note only). Changed to "the Ahquix, the Ahcahb and the other peoples".
12. **U27 · l, n · minor.** nimaquil was analysed "nima 'great' + -quil", and l had "its greatness" while i and n have 'the great ones'. The form is nimac 'great', plural (001's e nimac etamanel, mt nimaq) + -il, written qu before i. Note corrected; l "its great-ones" both times.
13. **U43 · n · minor.** auila was analysed "a- + vila 'see' (il + -a)" and ata "a- + ta 'hear' + -a". The v is the w before the vowel (a- + v + il + -a), and ata has no ending written (a- + ta). Corrected; coh is also given as c- + oh.
14. **U45 · n · minor.** "Brasseur k'etal": Brasseur prints ketal (ch'a ya-tah ketal ka tzihol), his k for q. Corrected; the qetal reading is not affected (his k is q).
15. **U48 · n · minor.** The 5b note said Chipi Caculha appears "four times before" (copied from the log). It is six (001.30, 001.47, 002.10, 008.21, 009.16, 012.30). Corrected, with the parts.
16. **U50 · l, i, n · minor.** zelavachin was called new and guessed 'peering'. It is 012.71's zelevachin (que zelevachin conohel, 'waiting and watching (?)', toggle selewachin), with a for e, and Brasseur's French here ('dans l'attente du lever du soleil') agrees with 012's sense. l "waiting-and-watching(?)", i "only waiting and watching (?) for the dawn", and the note cites 012. The mt selawachin stays (letters as written).
17. **U51 · i · style.** "…the womb of the earth, what the people built, the people shaped walk by" read as a garden path. Added "and of" so vbinibal hangs on ꜩihol re like vpa cah, vpa vleu.

### Findings refused
1. **ꜭoh → koj (U27).** Kept. The word is coh 'we' (Brasseur koh cha 'comme nous leur disons'; 006.49's coh ꜭha 'we say'), and 002.1 / 002.8 are the precedent for a cuatrillo-shaped letter printed ꜭ with the toggle koj because the word is certain. The note says so.
2. **Queche → K'iche' (U18).** Kept. It is the same name in a vowel variant (Brasseur's note: the name is written with e or with i), and Ximénez writes Quiche two units later. "K'eche'" is not a form. The toggle shows the word, and the note records the e, as 024's Tepeuh → Tepew.
3. **Cacchiqueleb → Kaqchikeleb' (U26).** Kept. The name is certain (Brasseur Cakchiqueleb, the Kaqchikel), and c/qu for /q/ is Ximénez's normal spelling; supplying q is choosing the letter, not restoring a lost one, as Q'ukumatz.
4. **The supplied ejectives and glottal stops** (amaq', tz'ib'aj, tz'ononik, ch'ax, q'eqa, na'ob'al, xna'ojin, Tz'ununija, Aj Tz'ikinaja, Ch'umilaja). Kept. Each is a certain word or a name built on one, and each follows a published mt (tz'onoj / tz'onox in 016–024; ch'umil; na'oj; uch'axik; queca q'eqa) or the house Sotz'i Ja. 021's ꜩonoxic tzonoxik is the outlier in the published parts, not this part. k'uxlaan without the glottal of k'u'x is consistent with that: the derived word is not certain.
5. **quetamabal → qetamab'al (U6).** Kept. The speakers are the gods and the knowledge is theirs: Brasseur k'etamabal and 'à nous dont la sagesse s'étend au loin', with cuꜭ quk' 'with us' just before. U11's quetamabal 'their knowledge' keeps 024's ketamab'al.
6. **quetal → qetal (U45).** Kept. The prayer is in the men's voice and quetal is paired with ca ꜩihol 'our …'; Brasseur ketal ka tzihol (his k = q) 'notre descendance et notre postérité'.
7. **U18 l "They multiplied(?) people"** for an agent noun pocol. Kept. The note gives both, and the doubt is marked.
8. **U40 i collapses revaxic vzaquiric** into "the dawn that lay hidden". Kept: the established text has no comma, and the drafter's reading (with Brasseur's 'ce qui cachait le lever du jour') takes the two words as one phrase, not a couplet; the alternative (002's pair) is in the note.
9. **U41 i "they were loving, obedient and reverent"** against 002's "one who obeys and one who reveres". Kept: here e ahloꜫ, e ahnim, e ahxob are predicates of the people, and adjectives keep the four-part line readable.
10. **U51 l "(quil avachin)(?)".** Kept, as house practice for a doubtful word (024 refused 6).
11. **U30 quia "Many" without (?) in i** while l has it. Kept: 010 and 012 render quia 'many' unmarked; the note says inferred.

### Drafter's open decisions
1. **culel 'spouse' (U13, U15).** Agree; for the glosser's `__broaden__`.
2. **qui 'many (?)' (U28, U34, U46).** Agree, following Ximénez as Brasseur reports him; Brasseur's 'sweet' is in the note.
3. **quetal, ca ꜩihol 'our sign, our word (?)'.** Agree (refused 6).
4. **ꜩihol 'herald (?)'.** Agree; marked, Brasseur's 'qui illumine' in the note.
5. **revaxic vzaquiric.** Agree (refused 8).
6. **v xe vticaribal** of the four men. Agree; inferred, Brasseur's reading in the note.
7. **ꜭoh → koj, Queche → K'iche', Cacchiqueleb → Kaqchikeleb'.** Agree (refused 1–3).
8. **Acaroc 'Ah'.** Agree.
9. **Names in `i`.** Agree; the about now follows it (change 1).

### Proposed house renderings (drafter-notes.md): view
I endorse all fifteen, with one addition: zelevachin / zelavachin (012, 025) 'waiting and watching (?)', mt as written (selewachin, selawachin).

For the glosser:
- que vꜭhaxic after names is 'as they are called' (U7).
- nimaquil is nimac + -il; cuꜭ 'with us' is q- + uꜭ.
- zelavachin is 012's zelevachin, a broadening, not a new sense.

### Counts (pass 1)
- major: 0
- minor: 9 (changes 1, 4, 7, 8, 12, 13, 14, 15, 16)
- style: 8 (changes 2, 3, 5, 6, 9, 10, 11, 17)
- total changes: 17 (23 field edits)
- refused: 11
- left for the owner: none new; the drafter's decisions 1–9 are agreed above.

## Pass 2

I re-read all 51 units after pass 1 (K'iche' against `l` word by word, `l` against `i`, the grammar in the notes, the couplets, the mt). I checked all 98 novel entries and the 14 `__broaden__` entries in gloss.json against the units, novel-forms.json, known-forms.json and popol-vuh-glossary.json, by script and by hand. For the forms the glosser left out, and for every other known form in the part, I checked whether the published glossary already covers this part's use. I read Brasseur 1861 only for meaning (the peoples' list near OCR l. 28312, and zelavachin). No modern translation was opened or recalled.

I made the edits with one script: `json.load`, then exact replacements, each asserted unique, then `json.dump(ensure_ascii=False, indent=1)`. The script then asserted the following:
- no `t` and no `mt` changed;
- every mt still has as many entries as WORD_RE finds tokens;
- every novel entry's modern form is an mt of that token (case ignored);
- every broadening begins with the published entry copied whole plus " · ";
- every new reading's modern form is an mt of the token in this part.

### Checks run
- **Keys.** All 98 keys in novel-forms.json are present. None is extra, and none is already in the glossary.
- **Modern forms.** All of them agree with the mt, and only capitals differ. The one capital that mattered was the acaroc broadening (Akarok), now lower case (gloss change 23).
- **Broadening prefixes.** All 14 of the glosser's entries are exact, and so are the 6 added here.
- **Pass-1 rulings not carried into the gloss.** The glosser wrote from the pre-review units in four places: nimaquil (nima + -qil, 'greatness'), zelavachin ('peering', not 012's word), auila (no w), and the chauax and yoho morphology. All four are corrected below.
- **Units.** The pass-1 edits read cleanly in context. The mt, couplets, house renderings and cross-references hold. I found three small faults in the English and one wrong label in `l`.

### Units: changes (unit · field · severity · what was wrong · what was done)
1. **U26 · l, i · style.** "Tziquinaha" is Brasseur's spelling (Ah-Tziquinaha), and it drops the ejective of the ꜯ that the text prints. The English writes a printed ejective in a name, as Q'ucumatz and 009's Ahalq'ana do. Both layers now read "Tz'iquinaha".
2. **U26 · i · style.** "Uchabaha" was also Brasseur's spelling (his l. 28312). The manuscript and `l` have Vchabaha, and names keep Ximénez's v in English (Vucub Caquix, Voc). Changed to "Vchabaha".
3. **U34 · l · minor.** In qui vachibal vinac, `l` had "many(?) its-look people". The v of vachibal is the w of wach: the mt is wachib'al, with no possessive, unlike vꜭhabal uch'ab'al. Changed to "many(?) look people".
4. **U51 · i · style.** "…and of what the people built, the people shaped walk by" still read as "the people built (something)". It now reads "and of what they walk by, the people built, the people shaped", which keeps the house vinac ꜯac, vinac bit and the binibal phrase.

### Units: findings refused
1. **U48 "Mother of children, Father of sons"** without "the", against the house "the Mother of children and the Father of sons". Kept. In a vocative list of names the articles fall away (as "Youngest Thunderbolt, Green Thunderbolt" in the same line), and the couplet is kept.
2. **U51 "Ik'oq'ih" in English.** Kept. It writes the ejectives the manuscript marks, as Q'ucumatz and Ahalq'ana do, and keeps Ximénez's h, as names do.
3. **U28 chirih "behind" in `l` and "from" in `i`.** Kept. 'Gone out from alongside each division' is a fair English for the relational noun, and the note gives 'behind, alongside'.

### Gloss: changes (key · severity · what was wrong · what was done)
1. **hucha · style.** The example quoted a modern respelling as text ("hucha chik chi qa b'an chike"). It now quotes the manuscript: Hucha chic chi ca ban chique?
2. **vxi · style.** The meaning was pinned to the line ('they become'; the 'they' is que's). It now reads '(?) become'.
3. **quiritahic · style.** The suffix was given as -taj, which drops the -i- of quir-i-tah-ic. Corrected to -itaj.
4. **chauax · minor.** The entry gave no morphology. Added "ch- 'let, shall' + aw 'sow' + -ax, passive, written apart from oc", as the U49 note analyses it.
5. **quiritaric · minor.** The entry misquoted the text: it is vue maui chi quiritaric, not "que quiritaric". It also had 'if not, they spread', where the units read 'unless they spread', and the suffix was -ik for -itar + -ik. All three corrected.
6. **yoho · minor.** The entry made ca in ca yoho "c- 'ongoing'". The mt is qa, and U5 has ca- 'we'. Corrected: yoj + -o, with ca- 'we'.
7. **hunamatah · style.** The morphology mixed spellings (hun, -atah), and the quotation dropped the x of xchi hunamatah. Both corrected.
8. **lemo · style.** "the likeness of breath clouding a polished mirror" was a note on one line, not a gloss. It is replaced by the phrase vvach lemo 'the face of a mirror'.
9. **xocohauab · style.** The morphology was in manuscript letters (xocohau + -ab'). Changed to xokojaw + -ab', plural.
10. **pocol · style.** The agent-noun ending was not named. Added "+ -ol, agent noun".
11. **quirol · style.** The entry gave no morphology. Added "kir 'spread out' (cf. quiritahic) + -ol, agent noun".
12. **ahquix · minor.** The entry called the form a "plural". It has no plural ending (Brasseur's ahqixb is not the text). Changed to "a title".
13. **chax · minor.** The entry gave "ch- + ax", which treats the ch of the root ch'a as a prefix. Corrected to "ch'a 'say' + -x, passive", noting that the ch- + u- are in chu.
14. **zachel · minor.** The entry misquoted "mana zachel". The text has mavi zachel. Corrected.
15. **nimaquil · minor.** The entry repeated the analysis pass 1 had rejected: "nima + -qil", 'its greatness'. It now gives nimaq 'great' (plural) + -il, written qu before i, 'the great ones', as U27's note, `l` and `i`.
16. **ꜩucun · minor.** "written with plain tz" says nothing, because ꜩ is tz and tzuqun has no ejective. The entry also gave both halves of the couplet as this word's meaning. It now reads '(?) provide, feed; tzuq + -un', with the couplet shown as such.
17. **pacaba · minor.** The entry misquoted "chi cah pacaba". The text has chi cah chi qui pacaba qui vach. Corrected.
18. **auila · minor.** The entry gave "a- + il + -a" without the w that pass 1 (change 13) restored. It now reads "a- + w (before the vowel) + il + -a", and the quotation follows the printed division coh auila.
19. **ata · style.** The quotation followed the hand's run-together cohata. It now follows the printed division coh ata, with the written form given after it.
20. **zelavachin · minor.** The entry had '(?) peering', which pass 1 (change 16) replaced. It now reads "(guess) waiting and watching; 012's zelevachin with a for e", with Brasseur 'dans l'attente'.
21. **avachin · minor.** 'peering' was taken from the old zelavachin entry, and `i` has 'watched (?) for'. It now reads "(?) watching for … doubtful", and notes Brasseur's division.
22. **moh · style.** The garbled gloss "'not us you forsake (?)'" now reads 'do not forsake us (?)'.
23. **acaroc (broaden) · minor.** The new reading had a capitalised modern form (Akarok, an interjection), an unmarked sense, and a mixed-spelling quotation ("Akarok! At Ꜯacol"). It now reads "akarok — (inferred) ah, hail … (Acaroc! At Ꜯacol, at Bitol!), after Brasseur 'Salut!'".
24. **pizcalih (broaden) · style.** "'do not you forsake us'" now reads 'do not forsake us'.
25. **qui (broaden) · minor.** The new reading quoted "qui vinac", which is not in the text. It now quotes the four places where qui is 'many (?)': qui chiri (U34), qui vachibal vinac (U34), Qui chic elenac (U28), Qui ta raxal be (U46).
26. **huyubal (broaden) · style.** Dropped as needless. The published entry already has 'mountain', and huyubal vinac 'mountain people' is that sense.
27. **chuh (new broaden) · minor.** The published entry knows chuh only in the tree name Chuj Q'aq' Che. U36's quehe ri e chuh 'like the mad (?)' is a new sense. Added it as a guess, after Brasseur 'comme des insensés'.
28. **tepeu (new broaden) · minor.** The published entry is only the creator's title. In U22 Tepeu is one of the peoples of the east, as the note says. Added.
29. **ahau (new broaden) · style.** In U22 Ahau is the name of a people, and in U24 Ahau Quiche is the name of a great house. The published entry is 'lord, ruler'. Added.
30. **cumaꜩ (new broaden) · minor.** The published entry has 'snake, serpent; second half of Q'ukumatz'. In U26 Cumaꜩ is one of the peoples (Brasseur lists it with them, l. 28312). Added.
31. **maha (new broaden) · minor.** The published entry has 'not yet' only. In U44 Maha ꜩaco is rendered 'do not let (us) fall'. Added, marked doubtful, with Brasseur's m'oh.
32. **pa (new broaden) · style.** In U34 (Ta xꜭohe pa qui chiri) pa is printed from the hand, is not in Brasseur, and is left out of the English. None of the published senses fits. Added "(unclear) … left unrendered".

### Gloss: findings refused
1. **vxic.** Not broadened. The published entry has 'becoming, coming to be' (xe uxik 'they came to be'), which is U17's xe vxic.
2. **ha.** Not broadened. The published entry has "ja — house". nim ha 'great house', a lineage and its hall, is that word, and the note explains it.
3. **hebel.** Not broadened. The published entry has '(inferred) fine, handsome; perhaps … pretty', which is U14's e hebel chi ixoc.
4. **mam.** Not broadened. The published entry has 'grandfather' and Brasseur's 'old end of a line', which covers U12's ca mam and the founder sense. vmam has its own novel entry.
5. **vcamic.** Not broadened. The published entry already has uk'amik 'its taking, the taking of' (015), which is U1's sense.
6. **The glosser's other broadenings** (culel, quetamabal, quetal, labe, hoc, ꜩaco, ꜭoh, quil, cay, vca). Kept. Each is exact, general enough, and fits this part's use.
7. **xquicam 'received'** (U14) against the published 'they took'. Not broadened: it is the same sense.
8. **chirih** (U28). Not broadened. The published 'behind it; on, over' covers the `l`.
9. **cabauil.** The published modern form is capitalised (K'ab'awil) and the mt here is lower case. Not a sense, so not broadened. The published entry is left to the owner.

### Counts (pass 2)
- Units:
  - major: 0
  - minor: 1 (change 3)
  - style: 3 (changes 1, 2, 4)
  - 5 field edits in all; no `t` or `mt` changed
  - refused: 3
- Gloss:
  - major: 0
  - minor: 18 (changes 4, 5, 6, 12, 13, 14, 15, 16, 17, 18, 20, 21, 23, 25, 27, 28, 30, 31)
  - style: 14 (changes 1, 2, 3, 7, 8, 9, 10, 11, 19, 22, 24, 26, 29, 32)
  - 32 changes in all: 22 novel entries changed, 3 broadenings changed, 1 broadening dropped, 6 broadenings added (19 now)
  - refused: 9
