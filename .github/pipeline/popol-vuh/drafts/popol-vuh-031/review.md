# popol-vuh-031: review

## Pass 1

I read conventions.md whole, including "The modern-letters toggle" and the house renderings table. I also read:
- runbook.md ("Reviewer") and the Run 3 RUNBOOK §2 "Reviewer";
- packet.md, establish-log.md, drafter-notes.md, groups.py, units_src.py and units.json (59 units);
- 030's review.md, as the model.

I compared every mt by script against every published mt of the same form in 001–030 (case ignored). I looked up by script every published form and glossary entry that a note cites. I read Brasseur 1861 (OCR lines 31460–32010: the end of his book 4 ch. 1, all of ch. 2 with its notes, and the opening of ch. 3) for meaning and to check every quotation of him. I looked at the page images with Pillow in a scratch venv:
- i0098, lines 15–22, for `xquih-/quiba chahonic xquiꜩonoba quib` (the 5b) and the plain ch of `chahon`, `chahonic`;
- i0099, lines 1–15 and the two lines with `chiꜩe cuꜭ re e caib` / `capohib que chahonic`.

No modern translation was opened or recalled. gloss.json was neither read nor touched.

I made the edits with one script. It used `json.load`, exact substring replacements each asserted unique, and mt entries changed by token and old value (each asserted unique). It wrote with `json.dump(ensure_ascii=False, indent=1)`. The script asserted that no `t` changed and that every mt still has as many entries as WORD_RE finds tokens. Two mt entries changed (U28, U37). units_src.py has not been updated to match.

### Checks run
- **mt against the published parts.** Only the five tokens the drafter names differ from every published value. All five stand (see "The drafter's five departures" below). Where a form has more than one published value, each choice fits its sense:
  - ca: qa 'we/our' in the speeches, ka for the ongoing aspect;
  - chique / chiquech: chiqe / chiqech 'to us' only in the maidens' report (U31) and in the four's words for the maidens to say (U42), chike / chikech elsewhere;
  - quech kech; xcam xk'am; cam k'am; xcah xkaj 'they wanted' (not xqaj 'come down');
  - chi chi' 'mouth, edge' in chu chi ya / chu chi vi ca a (U7, U27, U30);
  - vcab ukab' 'its second' (not uq'ab' 'hand'); cot kot; Xquil xqil 'we saw'; ꜩucuh tzukuj 'seek'; oc oq after the command (U36), ok 'enter' (U49); xoc xok.
- **New forms, checked by hand against the letter rule.** These restorations are certain or rest on published roots, and stand:
  - Kaweq; mi'al (published vmial umi'al); tz'onob'ej (ꜩonoh tz'onoj); mixk'is (quiz k'is); k'ajol for cahol (as published chi ca coheic k'oje'ik); q'apojib' (capoh q'apoj);
  - saq in saqlokoj and saqilaj; the tz'ib' family (ꜩibah tz'ib'aj); ik'oje'ik; xqak'am, xik'am (cam k'am); iwukaam, xkukaaj (cucaam kukaam);
  - xeuch'axik (xevꜭhax xeuch'ax); kixch'aw; itzij; -inaq in chakachaxinaq (as every published -inac).
  
  xtiq' is the printed tresillo respelled, with nothing restored. Everything else is respelled letter for letter.
  
  **One inconsistency:** chahonic was chajonik in U26 but ch'ajonik in U28 and U37. That restores the modern ch' that the drafter's own notes (U14) and drafter-notes say is not restored, because the hand writes plain ch. I checked i0098: `chahon`, `chahonic` have plain ch. Fixed (change 6).
- **README 5b (U26).** The note opens with the manuscript reading. On i0098 (l.21–22) the hand has `cate xquih-` / `quiba chahonic xquiꜩonoba quib`, as the log says. The correction follows the formula of 020, 022 and 030. Nothing else in the text departs from the hand.
- **Establishment log.** Every item is in its unit's note:
  - the start (U1) and the end (U59);
  - Ximénez's three paragraphs (U1, U23, U38) and our ten (U7, U9, U14, U21, U26, U33, U41, U44, U48, U55);
  - nested speech (U14); the 5b (U26);
  - the six blots and marks (U16, U41, U45, U47, U50, U55);
  - all 37 doubtful readings, at the units the drafter lists.
  
  On i0099 the letter after `chi` in `chiꜩe cuꜭ re` has a descender below the line, as the tz ligature does, and none of the loop of Ximénez's b. The established ꜩ stands, with Brasseur's chi be given in the note.
- **Brasseur quotations.** I checked each one against the OCR. These hold:
  - 'se levèrent'; 'Comment (faire pour) déjouer les piéges'; the Cavek note (the royal house, from its founding to the conquest); 'nos vassaux'; 'Ils n'ont pas fini de nous vaincre';
  - the canabih note ('captiver dans les deux sens, gagner et faire prisonnier'); the harub note ('ne sont pas (un) combien dans leur être'); 'lorsqu'ils s'assemblèrent'; 'Une partie des villes'; X-e cha;
  - 'nous les prendrons d'abord au piége'; tiqar-vi; 'les plus aimables'; zaklogoh; 'que le désir de les (posséder) leur vienne'; 'allons donc'; 'les plus blanches';
  - oh-y chaha; 'allez-vous-en laver'; 'mettez-vous nues'; qu'yx choco; 'appelez-les'; 'Oui'; Ta que cha with 'Alors qu'on leur dise'; tazec; 's'ils désirent'; qo;
  - the Xtah / Xpuch note (tah 'chose douce, agréable', xtah 'vite', puch a conjunction, ichpoch, the Title of the Lords of Totonicapan and Qibatzunah);
  - 's'arrangèrent'; the cariloon note (car 'poisson', ilo 'regarder', 'dévergondage poissard'); 'plaisantaient'; 'en sautillant'; x-qui tiqiba; 'apparurent'; 'quelque peu surpris à la vue'; 'rougirent';
  - 'Elles répondirent'; Chy be yva; x-oh oh u chaxic; zuquba; 'pour faire connaître leur message'; hox-ta and the naual note ('le représentant, le génie, le double du dieu');
  - yvuq; ch'yv'oyobeh; 'leur consultation avec les sacrificateurs'; y qoheic; chi be and 'afin qu'ils arrivent aux villes avec ces deux jeunes filles';
  - 'des frelons et des abeilles'; 'trois paquets d'étoffe'; 'les divers manteaux'; 'qu'ils revêtent donc les manteaux'; 'les étoffes peintes qu'on nommait xcucaah';
  - 'les mains chargées de (l'objet de) leur demande' and the note 'suspendant leurs mains leur demande les vierges'; 'furent déployées'; 'brillante à la vue'; chi quech;
  - 'il allait et venait'; 'Ayant mis à nu ses parties secrètes aux regards de tous'; u quxic; 'son corps fut piqué'; x-tivc u liohil; 'ni supporter'; 'furent interpellées durement';
  - yx qaxtok; y qama-vi; x-be-ta quyibal vi; 'courtiser'; hoxol-chec and 'courtisanes'; takchibal and 'pour le tenter'; 'leur défaite (de Tohil et des siens)'.
  
  These were wrong or incomplete:
  - U4 left out that Brasseur reads ch'y canabih as 'you', 'que vous pussiez le captiver' (change 2).
  - U31 called Chy be yva "his typesetter's slip"; only the OCR can be seen (change 9).
  - U48 said Brasseur's printed text "drops the line"; the OCR has the line, with the word garbled (`Ta P curi tziban qal`) (change 15).
  - U53 said Brasseur has "qal here, qul elsewhere". He also has qal in U43 and U48, where the hand has cul (change 16).
- **Cross-references.** These hold:
  - 030's Naquitah chi cu chah (030.38, 'Who would answer (?) for'); 030's que atin vi, Chi Ratinibal Tohil, e ꜭaholab;
  - 012's vmial, Ve 'yes' (glossary), ahchoce (012.40), hoxol and hoxbal; 013's at ꜭaxtoꜭ; 007's xuracuh vchi (007.11);
  - 020, 022 and 030's xquihquiba; 029's quizic, harub, cot; 022's culun; 004 and 026's naual vinac.
  
  The glossary entries cited as published also hold: cuchu, taco, zachic, chuxoc, chuxic, tah, chuꜩinic, atin, ya, a, chaom, vꜩilah, meal, chivih, retal, naquila, camizah, raih, rain, hebelic, vachinic, tiquiba, zcaquin, chicu, ba, pixabah, aponoc, chopon, vvachibal, xuꜩin, humah, naipuch, xequel, xil, macunic, na, bari, xchihtahic, xbanatahic, rox, xucoh, coh, ꜭoheic, elecaxic, chaquic, chivil, taquiquil, tiohil, chacatah, apa china, choco, chac, chacbal, chaco, tacon, quixbic, xevꜭhax, vꜭhaxic, cucaam, icama, ꜭaxtoꜭ, chec, quia.
  
  One did not: quir is published as 'untie, loosen', not 'spread, unfold' (change 15).
- **Grammatical labels.** I checked every label against its form. These were wrong or incomplete:
  - U13 zaquilah as zaqui + -lah; the intensive is -ilah, as in vꜩ-ilah (change 4);
  - U31 ivila as i- + vil; it is iv- before a vowel + il (change 9);
  - U46 Xquil as q- 'our' + il, with no x-; it is x- + q- 'we' + il, as the glossary has it (change 14);
  - U16 and U19 quix as 'you (pl.)' alone; 030 (change 4) set the label "c- + ix" (change 5);
  - U44 xcucaah as "c(u)- 'they' + caah", against U56's own analysis of ivucaam as iv- + ucaam (change 12);
  - U23 cauuxic's -ux as a passive, stated without a mark of doubt (change 7).
  
  The rest hold:
  - x- completive; ca- / c- / que- / qu- ongoing; ch- / chi optative and command; xe- / xoh / coh / quix absolutive; ergative v- / r- / qui- / c- / ca- / i- / iv- / yv-;
  - the passives in -x (ꜩonox, pixabax, vꜭhax), -tah / -itah / -utah (ilitah, chacatah, xcuyutah) and the passive in sense of tac and xtiꜫ with no ergative prefix;
  - -an / -on with no object written (ꜩiban, chahon, tacon, zonon); -beh (ꜩonobeh, chacbeh, uoyobeh); -bal / -ibal / -obal (chacbal, raibal, tiobal, tacchibal); -al (culal, ꜩibal); -inac; the -oc after a command; ma … ? questions; mi + x-.
- **l word by word, and l ↔ i.** I checked every unit. They agree, except:
  - U19 i moved quiꜩih 'truly' into the condition (change 8);
  - U32 i rendered vue 'if' as 'that' (change 10);
  - U2 i "are being destroyed" did not have the completed mixquiz 'it is now finished' (change 1).
  
  Each (?) in a note is carried in l and i.
- **Couplets.** All are kept in `i`:
  - U1 xe cuchu quib / xe taco pu quib; U2 cal cahol; the vue … ta chuxoc / vue … chuxic pair over U3–U4;
  - U11 e ta … e ta; U18–U19 the two pairs of the charge; U36 / U8 ahquixb, ahcahb;
  - U40 humah vonon, humah zital and vvachibal v ꜩib; U42 the two quixꜭha lines;
  - U48 the three humah; U51–U53 vonon, zital.
- **House renderings.** Kept throughout:
  - Tohil, Auilix, Hacauitz in i (Aulix, Hacaviꜩ in t only); Balam Quitze, Balam Acab, Mahucutah, Iqui Balam; Chi Ratinibal Tohil;
  - Vꜩ bala 'Very well'; ahau, ahauab 'the lord(s)'; amac 'the nations'; cabauil 'god'; ꜫaꜫal 'glory'; naual 'spirit power'; chacatah- 'brought low';
  - ꜭaholab 'youths' for the gods; qui cabichal, coxichal; vonon, zital 'horseflies (?), hornets (?)'; ahquixb, ahcahb 'the Ahquix and the Ahcahb'.
  
  The house 'horseflies (?)' is kept against Brasseur's 'frelons et … abeilles'. That is right: 030 fixed it, and the (?) is carried.
- **Remembered English.** None found. "a wanton show (?)", "fair and lovely (?)", "leaping (?) about", "wantons to be carried off (?)" and "a lure (?)" are built from Brasseur's attributed French or from the K'iche', and they agree with l.
- **About.** It said "let them be trapped first", which is Brasseur's 'piége'. The text (U8) and the English have 'beat' (change 17). Otherwise it matches the units.

### The drafter's five departures from published mt
1. **cal qal (U2): stands.** The speakers are the nations, of their own children (Brasseur k'al, his k a q; 'nos vassaux'). c- before a vowel is 'our' or 'their', and the published kal was 'their'.
2. **ꜩe tze (U37): stands.** The published tze' 'laughter' does not fit, and the reading is doubtful (Brasseur chi be). The letters are respelled with nothing restored. On i0099 the letter has the ligature's descender, as the log says.
3. **vbi ub'i (U44): stands.** In `xcucaah vbi ri ꜩiban cul` it is the directional vbic (published ub'ik) without its c, so the glottal of b'i' 'name' does not belong.
4. **ꜩonoxic tz'onoxik (U45): stands.** The verb is certain, and it is published tz'onoj (13) and tz'onox (2); the glossary's ꜩonox entry says the tz' is supplied on the plain ligature. **For the owner:** the one published ꜩonoxic (021.4, `Vve ꜭoh ꜩonoxic chive`) has tzonoxik, and the glossary key ꜩonoxic says tzonoxik. Either correct 021.4 and the glossary entry to tz'onoxik, or accept two values for one form. The U45 note now says so.
5. **cuxic kuxik (U51): stands.** The published quxik is 'our being' (q- + uxik). Here the word follows v- and its sense is a guess (Brasseur u quxic, his q = ꜭ). So it is respelled by the letters.

### Changes (unit · field · severity · what was wrong · what was done)
1. **U2 · i · minor.** "now that our children and our sons are being destroyed" did not carry the completed mi x- quiz 'it is now finished'. It is now "now that an end has come to our children and our sons?" The couplet is kept.
2. **U4 · n · minor.** The note gave Brasseur's note on canabih but not his reading of the line. He divides ch'y canabih-tah, takes chi as 'you (pl.)', and renders 'plût au ciel que vous pussiez le captiver'. Added, with the reason the English keeps 'we'.
3. **U11 · n · style.** "whose desire is meant is not said, but the youths' desire … is meant" contradicted itself. It now reads: the words do not say whose desire it is; the English takes it, with Brasseur, as the youths'.
4. **U13 · n · minor.** zaquilah was "zaqui + -lah, the intensive of vꜩilah". vꜩilah is vꜩ + -ilah (glossary), so zaquilah is zac + -ilah. Corrected.
5. **U16, U19 · n · style.** quix was labelled 'you (pl.)' only. It is now "c- (qu- before i) + ix 'you (pl.)'", as set in 030's review.
6. **U28, U37 · mt · minor.** chahonic was ch'ajonik. That restores an ejective the part itself leaves out (U26 chajonik; U14 "nothing is restored"; the hand has plain ch). Both are now chajonik.
7. **U23 · n · style.** cauuxic's analysis cau + -ux "a passive" was given as fact. It is now "perhaps a passive … (inferred)".
8. **U19 · i · minor.** "and if they truly desire you (?), give yourselves to them" moved quiꜩih out of its clause (l: "truly give yourselves"), and set the (?) on 'you' rather than on the guessed zec. It is now "and if (?) they desire you, truly give yourselves to them."
9. **U31 · n · minor.** ivila was analysed as i- + vil 'see'; the prefix before a vowel is iv-, + il. Also, "Brasseur's printed text has Chy be yva, his typesetter's slip" cannot be shown, because only the OCR is at hand. The note now has "iv- (its form before a vowel) + il" and "Brasseur's text, as the OCR reads it".
10. **U32 · i · minor.** "that you have seen their faces" rendered vue 'if' as 'that', and Quehe as 'Then'. It is now "‘So let a sign come back, a true one, if you have seen their faces,’", as l.
11. **U27 · n · style.** "The plural xe shows that all three gods come, though Tohil alone is named in U29" stood in a unit that names all three. U29's note already makes the point there. Deleted.
12. **U44 · n · style.** xcucaah "x- + c(u)- 'they' + caah 'carry', … cucaam 'they carry'" did not match U56's iv- + ucaam, or the glossary's cucaam 'carrying it'. It is now "x- completive + c- 'they' (before a vowel) + ucaah, the stem of the published cucaam 'carrying it' and of U56's ivucaam (inferred)".
13. **U45 · n · style.** Added that 021's one ꜩonoxic has tzonoxik (departure 4).
14. **U46 · n · minor.** Xquil was "q- 'our' + il". It is now "x- completive + q- 'we' (its form before a vowel) + il 'see'", as the published entry.
15. **U48 · n · minor.** Two errors:
    - "quir 'spread, unfold' (published quir)": the published sense is 'untie, loosen' (029.4). The note now gives the published sense and this part's.
    - "Brasseur's printed text drops the line": the OCR has the line with the word garbled (`Ta P curi tziban qal`). Corrected.
16. **U53 · n · minor.** "Brasseur has qal here, qul elsewhere." Brasseur also prints qal in U43 and U48 (twice), where the hand has cul, so his letter is no evidence for ꜫal. The note now says so.
17. **about · minor.** "let them be trapped first" is now "let them be beaten there first", as U8 (que ca chac … chiri) and its English.
18. **U12, U59 · n · style.** Two cross-references were mislabelled "house":
    - tac 'the plural particle' (U12) is published, not a house row; it is now "(published)";
    - "house naual vinac" (U59) is now "house naual; naual vinac as published in 004 and 026".

### Findings refused
1. **U28 l "he-xrocoibeh(?)" against i "they were … moved (?)".** r- is singular and i has the gods as a group. The word is a guess after Brasseur's 'ils furent quelque peu surpris', and both layers mark it. Kept.
2. **U31 i "the faces of Tohil and his companions".** qui vach 'their faces' with ri Tohil needs the plural, and the note explains it. Kept.
3. **U36 "Brasseur reads the line as the gods' consultation with them".** His 'leur consultation avec les sacrificateurs' follows the gods' speech, so 'leur' is the gods'. That is a fair reading. Kept.
4. **U14 oh, U15 ca, U39 chi left unexplained.** Each note says the word is not clear, and the English supplies or leaves out only what it says. Kept.
5. **U30 xevꜭhaxic "xe + v- + ꜭha + -x + -ic"** with no meaning for the v-. The v- belongs to the stem of the published passive vꜭhax, and the label is not wrong. Kept.
6. **U4 canabih kanab'ij with ca- read as 'we' (qa).** The word is unknown, so it is kept by the letters. A k/q split inside an uncertain word is not restored.
7. **The drafter's i for U41 (the four give the cloaks to the maidens).** It agrees with Brasseur ('tandis qu'ils remettaient les divers manteaux aux nommées Xtah et Xpuch') and is marked (?). Kept.
8. **units_src.py out of step with units.json.** Not changed: I was to touch units.json and review.md only.

### House renderings proposed in drafter-notes
I reject none. I endorse all nine rows, with one amendment:
- **cul (031):** add "the cloths (to be washed, U14)" beside "the cloak(s)". The i has 'cloths' at the river and 'cloaks' once they are painted.
- **chaha, chahon, chahonic (031):** as proposed (mt by the letters, chaja / chajon / chajonik). The part now follows it in every unit (change 6).

### For QUESTIONS.md
- Published 021.4 ꜩonoxic tzonoxik, and the glossary key ꜩonoxic tzonoxik, against ꜩonoh tz'onoj (13 tokens), ꜩonox tz'onox and this part's tz'onoxik. The owner may want 021.4 and the glossary corrected to tz'onoxik.

### Counts (pass 1)
18 numbered changes (21 fields): major 0, minor 11 (changes 1, 2, 4, 6, 8, 9, 10, 14, 15, 16, 17), style 7 (changes 3, 5, 7, 11, 12, 13, 18). 8 findings refused.

## Pass 2

I re-read all 59 units fresh, after the pass-1 edits. For each one I checked:
- K'iche' → l word by word, and l ↔ i;
- every grammatical label, the couplets and mt;
- that every (?) agrees between l, i and n (by script, then by hand).

Then I checked every gloss.json entry (67 novel, `__broaden__` empty) against four things: the units as they now stand, novel-forms.json, known-forms.json and popol-vuh-glossary.json. I compared every known form's published entry against this part's use of the form. I made the edits with one script, using the pass-1 method and assertions. It also asserted three things:
- gloss keys are exactly novel-forms.json's keys + `__broaden__`;
- every broaden value starts with the published entry verbatim + " · ";
- every novel entry's modern form is an mt of its token (case ignored).

gloss.json had no entry for a form outside the list and none missing. Published files were not touched.

### Checks run
- **Units.** The pass-1 changes read correctly in place. chahonic is chajonik in U26, U28 and U37. No new label, couplet or mt problem was found. Three (?) gaps remained (changes 1–3).
- **Modern forms in gloss.json.** Every one is an mt of its token. One is capitalised from a sentence-initial token: Apachina is now apachina, as the glossary writes konojel.
- **Morphology and sense in gloss.json.** I checked all 67 entries. 40 stand as written. 27 were wrong, stale, pinned to a line, or gave no sense where the text has one (changes 4–5).
- **Known forms.** I read all 227 known forms against their published entries. 14 published entries do not cover this part's use (change 6). These are covered and were left alone:
  - chec 'carry her off (?)'; culun 'come upon (?)'; quixbic '(?) be ashamed'; bala 'indeed'; xquil 'we saw'; chiquech / chique 'to us';
  - cot 'eagle'; vonon, zital; humah 'all alike'; xil passive; vcab 'its second'; xcah 'they wanted'; na 'feel'; vachinic 'show itself'; ꜩonox.
  
  xevꜭhax was not broadened. It is still 'they were told' literally (U31's l), and only the English follows the sense 'they answered'.
- **ꜩonoxic.** I did not broaden it. Its modern form is the open tzonoxik / tz'onoxik question, and that stays for QUESTIONS.md (pass 1).

### Changes (unit · field · severity · what was wrong · what was done)
1. **U29 · l · style.** xe quixbic was "they-were-ashamed" with no (?), though i and the published entry mark it. Now "they-were-ashamed(?)".
2. **U14 · i · minor.** "go and wash" supplied 'go' for the unexplained oh. The note says this is Brasseur's sense, not the K'iche''s. Now "go (?) and wash".
3. **U56 · l, i · minor.** culal "cloak" / "What sort of cloaks" had no (?). The note ("perhaps 'cloak, clothing'") and drafter-notes list it as a guess. Now "cloak(?)" and "What sort of cloaks (?)".
4. **gloss.json · minor (13 entries).**
   - zaquilah: zaqui + -lah → zac + -ilaj, as pass-1 change 4.
   - chaha: "i- 'you (pl.)' + chaha" put the separate token i into the word. Now the verb alone.
   - ivila: i- + vil → iw- + il.
   - chahonic: "another read ch'ajonik, the ch' restored there" was false after pass 1. Now "plain ch, nothing restored".
   - xcucaah: c(u)- 'they' + caah → k- + ukaaj, as U44 now has it.
   - xquiritah: quir 'spread, unfold (published)' → published 'untie, loosen'.
   - zaclocoh, cariloon, chacachaxinac, xrocoibeh, yulinic: each gave "not understood" with no sense, or a sense that is not the text's (xrocoibeh 'went in upon'). Each now gives the guessed sense the units use, marked (?) and attributed to Brasseur.
   - cavec: "founded by the four's descendants" was asserted without a source. Now Brasseur's 'royal house', as his.
   - xpuch: Brasseur's etymologies were labelled "(inferred)". Now "Brasseur's guesses".
5. **gloss.json · style (14 entries).**
   - ponic: sense aligned with U6 ('come together').
   - apachina: lowercased.
   - ticar, cauuxic, xcuyutah: (inferred) added.
   - cauuxic, hoxta: "perhaps a passive".
   - ilitah: a line-specific remark about ca- removed.
   - yvib: ib' 'self'.
   - pixabax: the bare form glossed 'be charged', with no double -x.
   - xevꜭhaxic: morphology as the published xevꜭhax.
   - peic: (?) removed and xoh moved out of the morphology.
   - quixꜭhau: k- (qu- before i) + ix.
   - buzah: Brasseur's 'paquets' added.
   - zolouic: (?) and "perhaps".
6. **gloss.json `__broaden__` · minor (14 entries).** Each is the published entry whole + " · " + this part's reading:
   - cal: qal 'our children';
   - vue: uwe 'yes';
   - oh: unclear, in oh i chaha;
   - quia: guess 'they give', qui ya;
   - cul: kul 'cloth, cloak';
   - choco: guess 'call (them)';
   - xtah: Xtaj, the maiden's name;
   - vbi: ub'i 'thither';
   - ꜩe: tze, the doubtful reading, Brasseur's chi be;
   - cuxic: kuxik, guess 'his self';
   - chah: guess 'bring about';
   - xcam: xk'am 'was taken';
   - tacon: taqon 'sent';
   - ꜩibah: tz'ib'aj 'paint'.

### Findings refused
1. **Broadening xevꜭhax 'they answered' (U31).** Refused: the form means 'they were told', and only the English follows the sense.
2. **Broadening ꜩonoxic for tz'onoxik.** Refused: it is the owner's question (QUESTIONS.md), and the published files are not to be touched.
3. **Restating raibal as r- + aih + -ibal.** Refused: "rah 'want' (raih) + -ibal" agrees with the published raih entries (the r belongs to the stem), and with the note.

### For QUESTIONS.md
- Unchanged from pass 1: published 021.4 ꜩonoxic tzonoxik, and the glossary key ꜩonoxic, against tz'onoj / tz'onox and this part's tz'onoxik.

### Counts (pass 2)
6 numbered changes (4 unit fields, 27 gloss entries, 14 broaden entries): major 0, minor 16 (2 unit changes + 13 gloss entries + the broaden set), style 15 (1 unit change + 14 gloss entries). 3 findings refused.
