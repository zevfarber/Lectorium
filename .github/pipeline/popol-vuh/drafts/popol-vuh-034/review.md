# popol-vuh-034: review

## Pass 1

I read all of conventions.md, including the house renderings table and "The modern-letters toggle". I also read:
- the Run 3 RUNBOOK §2 "Reviewer" and the work's runbook.md (ACTION draft, Reviewer);
- packet.md (the pinned text and the establishment log), drafter-notes.md, groups.py, units_src.py, make_units.py and units.json (38 units);
- 033's review.md, as the model.

For consistency I used the published 001–033 and popol-vuh-glossary.json. I read Brasseur 1861 (OCR lines 32800–33330: his book 4, chapter 6, the K'iche', the French and the footnotes) to check meaning and every quotation of him. I opened no page image: the log decides every letter in question, and no change here depends on a letter. I opened and recalled no modern translation.

I made every edit in units_src.py by script, with exact substring replacements, each asserted unique (10 replacements). I regenerated units.json with make_units.py, which printed
`OK: 38 units, 12 paragraphs, 618 words, longest 55 (U28); paragraph starts at U1, 7, 11, 13, 17, 19, 22, 26, 29, 31, 33, 35`.
`t` comes from cut.json, which I did not touch. groups.py is unchanged, because every cut holds: the units follow the sentences, the `;` joins keep each couplet whole (U8, U10, U15, U19, U27, U29, U32), and U28 (55 words) has no stop inside it. No mt entry changed.

### Checks run
- **mt against the published parts (by script, 001–033, case ignored).** Only one form differs from every published value: qui k'i 'many' (U25, U34). It stands (ruling Q3). Where a form has more than one published value, the drafter's choice fits the sense in each case: ca qa/ka; cu k'u; cam k'am 'take' (U3, U18, U21, U36) and kam 'die' (U26); camoc kamoq; caam kaam 'carry' (Brasseur 'qu'ils apportèrent'); chi chi/chik (chik only before cut/cu, as published); oc oq; xe xe; vi wi; caꜩ … chac katz … chaq' (house); ꜩucuh tzukuj; quetamabal ketamab'al; Quix k'ix 'thorn' (as 014, not the kix of quix 'you (pl.)').
- **New forms, checked by hand against the letter rule.** The restorations rest on certain words or on the house, and they stand: uq'aq'al (the tresillo is in the hand), q'atol (009), toq'ob'anik (published toq'ob'), utz'ib'al (house ꜩib family), K'okaib', K'oakutek, K'oajaw (the 033 names, as 033's K'okaib' for plain-c Cocaib), and k'us (the hand has ꜭ). Everything else is respelled letter for letter, including all the insignia words, Koawikib', jiaj, choko, xaet, xyaw / uyaw, kamjail / Kamja, manab'e, junchi, kob'ik, molomanik, chijomanik, tolob'a, tikilib'ej, juchob', kaji, maijanik, rajil, nikwachij, ulaj, jetaq, mamaxel and kajawixel.
- **House renderings.** These match the table: relebal ꜫih 'the east'; qui cahau / ca cahau 'fathers'; caꜩ qui chac; chaca palo 'across the sea'; tinamit 'citadel'; Hacaviꜩ → Hacauitz; retal 'sign'; ꜫaꜫal … rahauarem 'glory and lordship'; queh 'deer'; ca nabe chuch, ca cahau 'our first mothers and fathers'; ꜩibal 'painting'; camol 'receiver'; Ꜫaꜫchequeleb → the Cacchiqueleb; Ahꜯiquinaha 'those of Tz'iquinaha' (029); the 033 names K'ocaib, K'oacutec, K'oahau; Balam Quitze, Balam Acab, Mahucutah; mavi ahilan 'countless'; caxcol rail 'suffering and hardship'; catol ꜩih 'judge' (009; here with (?) for the open o of the log).
- **Couplets in `i`.** All are kept: ꜭo qui naoh / ꜭo pu quetamabal (U8); caꜩ qui chac (U9); Mavi coh camic / coh vlic (U10); the two ta xpe(tic) retal lines (U15); vꜩibal Tulan / vꜩibal (U18); xe cuch vi / xe cuchu quib (U19); que tique vi / xe tique vi (U27); xe molomanic / xe chihomanic, e nabe ca chuch / e nabe ca cahau, xqui toloba / canah oc (U28); que mialanic / que ꜭaholanic (U29); qui mial / qui ꜭahol (U31); xa tocobanic / xa pu maihanic (U32); caxcol rail (U36); e mamaxel / e pu cahauixel (U37).
- **Remembered English.** Nothing in `i` reads as a remembered rendering. 'sons and heirs' is Brasseur's 'fils héritiers', 'the one judge' his 'juge unique', the insignia his footnotes word by word, and each note says so.
- **Establishment log.** Every item is in its unit's note, at the units the drafter lists: start (U1) and end with 035's first line (U38); the three indents (U1, U13, U19); both README 5b corrections (U3, U18); the four supralinear / marginal / blotted readings (U23, U35, U33, U28); the image-over-Brasseur readings (coh vlic, vlari, cahau, every plain-c word); quixoquil as one word (U2, U26); xquiz; the ambiguous letters (vꜫaꜫal, Ꜫaꜫchequeleb, ꜫalibah, ꜩicvil / coh ꜩicvil, ꜭuz, Ahꜯiquinaha, catol, tatil, caxcon); the undivided runs (xaet, aztapulul, macutax, tatam, chiyom, Xoher oc que camoc). The two readings the log calls doubtful (catol, tatil) are said to be doubtful in the notes and carry (?) in `l`.
- **Brasseur quotations.** I checked every one against the OCR, and all hold: 'ils pensèrent à s'en aller'; 'ils ne l'oublièrent point'; the long U2 sentence; 'Fils héritiers', 'celui qui a été procréé', Dios qaholaxel, Dios cahauizel (OCR for cahauixel); 'On trouve écrit ici Coaviquib; ailleurs, Cavikib, Cavek'; the footnote that Qocavib did not go on the first journey east and that this is why his name is left out at the return; Honduras and its gulf; 'ce n'est pas en vain (qu'il y a) des hommes de leur nature'; 'Ils prirent congé'; koh alic; 'Sans aucun doute'; iqouic; 'du Monarque des Orientaux'; Topiltzin Acxitl Quetzalcohuatl and the Empire of the East; 'du juge unique', 'dont la puissance était sans bornes'; 'il leur concéda', 'tout ce qui la représente'; the titles footnote; 'et Nacxit, pour achever, leur concéda les insignes de la royauté'; every insignia footnote (muh, galibah / galibal, zubak, Ximénez's chamcham, tatil-ganabah, tzikvil 'on n'en trouve d'explication nulle part', Balam-holom 'Tigre-tête', pich, macutax, tot, tatam, cuz, buz, caxcon, chiyom, aztapulul / aztatl + pul); 'l'art de peindre de Tulan, son écriture'; 'pour les choses qui avaient été conservées dans leurs histoires'; 'qui là de nouveau prirent le gouvernement des tribus'; Ah-Tziquinaha 'Nid d'oiseau'; xa r'etal; 'et grande aussi devint l'existence des tribus'; 'sans que néanmoins …'; chicut; 'déjà fort nombreux tous ensemble'; x-c'okotah; 's'augmenter', 'étendre leur puissance'; 'leur donnant des noms et changeant les noms'; 'abandonné et délaissé'; 'qu'ils vinrent fonder'; 'Dans les Epines'; 'Au loin ils s'y étendirent dans l'orbe de cette ville'; hu-chob; 'Ils étaient là fort nombreux'; 'quatre collines qui portaient (à la fois) le nom de leur ville'; 'Ils marièrent leurs filles et leurs fils'; the U32 sentence and its footnote on the gifts; iqo; the four quarters' etymologies and the ruins of Cavinal; 'ils étaient à épier …', 'les monts inhabités'; 'déjà vieillissant aussi'; 'ils ne s'accoutumèrent point …'; 'et c'est loin (de leurs premières demeures)'; 'déjà aïeux et pères'. One attribution was wrong (U28, change 6).
- **Cross-references to earlier parts.** I checked every "(0NN)" and "(published)" claim by script against 001–033: ꜭuxlaah (001), ꜭuxlaan (025), moh i zacho and xqui pixabah canoc (033), xya (033), quixoquil (025, 030), xbe (033), rahauarem (009), cahauarem (027), rahaual Xibalba (009), catol ꜩih (009), vvachinel (024), rahpop achih (010), ahzu (014), oquinac (024), ꜩibal (031), xcutun (008), vnimal (011), naht (030 'Far off they did it'), ca v naht (030), xcocotah (027, 028), tique (027, 033), xcobic (033), cachihilal (030), mialanic / ꜭaholanic (033), chob chinamit (025), cahib (009), xchoc (006, 008), culuba (008, 027), culel (025), tocob (007, 014), ico (027), yaluh (033), nicvachinel (009), nicvachix (033), caxcol rail (014, 021), chuvi quix (014), Ahꜯiquinaha (029), Rabinaleb (025). All hold.

### Changes (unit · field · severity · what was wrong · what was done)

1. **U3 · n · minor (drafter's Q2).** The README 5b note said "a slip for". The house formula (README 5b: "The print has X, a misprint for Y, corrected here.") is "a misprint for", and 014, 017, 018, 020, 022, 023, 025 and 033 all use it; 031 U26 is the only "slip". Now "a misprint for xeꜭha ta xe bec, corrected here".
2. **U18 · n · minor (drafter's Q2).** The same, for chupan chupan. Now "a misprint for chupan qui ꜩih, corrected here".
3. **U24 · n · minor.** cuꜭ was glossed "uꜭ 'company' with the plural". The c- is the possessive 'their' (3rd plural), as the notes give it in caꜩ and cahauarem. Now "c- 'their' + uꜭ 'company'".
4. **U25 · n · minor.** The note gave only Brasseur's ¶9 reading of naht … xqui ban. In this sentence his French takes naht with the east before it ('l'Orient lointain où ils avaient fait (leur voyage)'), which bears on the (?) in `i`. That reading is now added as a possibility.
5. **U28 · i, n · minor.** xe cobic was rendered "they were set up (?)", with the note saying "after Brasseur ('où ils se fondèrent')". That phrase of his renders que tique vi in U27 ('ils cherchèrent d'autres collines où ils se fondèrent'). His French has nothing that clearly answers to xe cobic, so 'set up' had no source. 033 U68 gives xcobic as 'set apart (?)'. `i` is now "Then they were set apart (?)". The note now says the English keeps 033's sense with its mark, that Brasseur's 'où ils se fondèrent' belongs to que tique vi, and that the subject is uncertain. The toggle reference is also corrected from "xe kob'ik" to "kob'ik" (xe is its own token).
6. **U30 · l · style.** xchoc was "it-entered" with no mark, but the note says the published sense is future ('it shall go in') and the past here follows Brasseur. Now "it-went-in(?)".
7. **U33 · i · minor.** xe yaluh vi 'they stayed long there' (`l`, as 033 U64 'lived there a long time') was rendered "where they stayed", which loses the length of the stay. Now "where they stayed a long time".
8. **U34 · l · minor.** `l` had "strange(?)" for vlah, while `i` has "unpeopled (?)" and the note gives only Brasseur's 'les monts inhabités'. Nothing in the note supports 'strange'. Now `l` "unpeopled(?)", in line with `i` and the note.
9. **about · style.** The about listed a "seat", where U17 `i` and its note have "the throne (?)" (Brasseur 'le trône'). Now "throne".

### Findings refused (with the reason)

- **R1. Coaviquib → the house Caviquib in `i` (drafter's Q4).** Refused, no change. The published parts print this lineage's name as each place writes it: 025 has "the Cauiquib" (and Nimhaibab), and 033 has "the Caviquib" (and Nihaibab). 033's review R5 kept the v. So the precedent for this name is "as written". The note gives Brasseur's remark and ties it to 033's Caviquib and 025's Cauiquib.
- **R2. qui k'i 'many' against the 947 published ki (drafter's Q3).** Refused, no change. In e qui chic chi conohel, 'their' gives no sense, Brasseur renders 'déjà fort nombreux tous ensemble', and k'i 'many' is a certain word. The toggle supplying the certain word where a published value would show a different word is 033's change 16 (vcamic wakamik). Brasseur's qui cannot decide the ejective either way, since he also writes Quiche.
- **R3. The insignia in `i` in the manuscript letters, not the toggle's spellings (drafter's Q5).** Refused, no change. Words kept in K'iche' in `i` are printed in the manuscript letters, with the Parra letters respelled as in names: holom ocox and yia (030), chuy (033), Camacu (029). So the drafter's tzicvil, coh tzicvil, k'uz, tatil canabah, macutax and so on follow precedent.
- **R4. Chi Quix glossed once (drafter's Q6).** No change. The house glosses a place name of this shape once: Chi Pixab 'At the Counsel' (028), Chi Ratinibal Tohil (030). U28 glosses it once and U33 does not repeat the gloss.
- **R5. U4–U6 K'oacutec, K'oajaw for plain-c Coacutec, Coahau.** Refused. These are 033's names, and 033 already gave K'okaib' for plain-c Cocaib.
- **R6. ꜭuxlaah k'u'xla'aj (U1) beside ꜭuxlaan k'uxlaan (U1).** Refused. Both are the published values (001 U28, 025 U40). Aligning them is a glossary question, not this part's.
- **R7. U23 chuxic 'became' carries no (?) in `i`.** Refused. The note says 'became' is inferred, the sense is Brasseur's 'devint', and `l` keeps the published 'it-shall-be'. The `i` reads the same either way.
- **R8. U17 `i` appositions ("the tatil canabah, coloured earths (?)"; "balms (?)"; "a heron-feather standard (?)") could be read as extra items.** Refused. `l` has the eighteen words in order, and the note says which gloss belongs to which word. Each gloss stands directly after its word with its mark.
- **R9. U3 "toggle k'am, as 026", where 026 U29's bare cam is kam 'die'.** Refused. The reference is to 026's house row (camol, xucamo → k'amol, xuk'amo), the 'receive' cam, which is what the note means.
- **R10. U20 cahau: `i` 'their lords (?)' or K'oahau (drafter's Q1).** No change; left for the owner. The text prints what the hand has, the note gives both readings, and `i` marks its choice. No house rule or precedent decides it. 005's Hunhunahpu was kept as written and 022's Xhunahpu was normalised, but in both the written word was the name. Here the written word is a real word in its own right.

### Rulings on the drafter's questions
1. **cahau (U20).** Open (R10). The conventions and precedent do not decide it. The draft (as written, 'their lords (?)' in `i`) is consistent with the rule that the text shows what the hand has.
2. **README 5b wording.** Decided by README 5b and the published parts: "The manuscript has X, a misprint for Y, corrected here" (changes 1–2). 031 U26's "slip" is the outlier. The owner may want it aligned.
3. **qui k'i.** Decided: k'i stands (R2, by 033's wakamik).
4. **Coaviquib.** Decided: kept as written in `l` and `i` (R1, by 025 Cauiquib and 033 Caviquib).
5. **The insignia in `i`.** Decided: manuscript letters, Parra letters respelled (R3).
6. **Chi Quix.** Decided: glossed once, 'At the Thorns' (R4, as Chi Pixab).

### For the owner
- **cahau in ¶6 (U20)**: 'their lords (?)' (as now) or K'oahau (?), taking it as a slip for Coahau (Brasseur Qoahau)?
- **031 U26's "a slip for"**: the one published README 5b note off the house formula.
- **The drafter's candidate house rows** match the part as reviewed and can go into conventions.md, with these adjustments:
  - catol ꜩih: the house `i` should be 'the judge' (009 has 'the great judges', unmarked). The (?) belongs to this part's doubtful letter, not to the word.
  - Coaviquib: say "kept as written (as 025 Cauiquib, 033 Caviquib)".
  - add xcobic / xe cobic | was-cob(?) | set apart (?) (033, 034).

Pass 1: 0 major / 7 minor / 2 style, 10 refused

## Pass 2

### Checks run
- **units.json, read again in full (38 units).** I checked every grammar label in the notes against its form, `l` word by word against the K'iche', and `l` against `i` for sense and force. I also checked the mt of every token against the letter rule and the house rows, and the couplets in `i` (U8, U9, U10, U15, U18, U19, U27, U28, U29, U31, U32, U36, U37). All are still couplets. Pass 1's rulings stand.
- **Brasseur.** I re-read OCR lines 32800–33300 (book 4, chapter 6, the K'iche', the French and every footnote). Each quotation and each etymology in the notes is there (chi-chac 'à la plaie', humeta-ha 'maison d'écorce', Culba 'borne-frontière', cavinal 'de cau, orner, armer'; the footnote on marriage gifts; 'déjà vieillissant aussi'; and the rest). One reading was not fully used: the U28 sentence (P2).
- **Cross-references.** I searched the published 001–033 for every form this part treats as new or doubtful. 023 U32 already has the same words, xoheroc que camoc, 'who had died long ago' (P1). nicvachinel is 'seers' in 009 and 'diviners' in 002 and 021, which agrees with U34's "009's nicvachinel 'seer'". caminac oc is 'had already died' in 009 U43 and 010 U26, which bears on the oc broadening (G4).
- **gloss.json, every entry (56 + broadenings).** By script, every novel form has an entry and there are no extra keys. Every head word is lowercase and equals the mt that the units give the token. Every `__broaden__` value begins with the published entry, verbatim, followed by " · ". By hand, I checked each meaning against the token's `l`, `i` and note, each morphology label against the note, and each uncertainty mark against the note's wording. This gloss is far cleaner than 033's. No meaning contradicts the units, and no root or label is invented. I found one entry whose mark is lighter than the units' wording, and one missing cross-reference.
- **Known forms not broadened.** I compared all 161 known forms against their published entries and the sense this part gives them. hacaviꜩ is missing a sense (G7). The others are covered. Examples: tique 'be planted'; xcocotah; caam 'carry'; cut 'show'; quix 'thorn'; xquiz 'it was finished'; co k'o; chi = chik; ico; and chire 'because, for'.

### Changes (unit/entry · field · severity · what was wrong · what was done)

Units (units_src.py, 4 exact, asserted-unique replacements). make_units.py printed `OK: 38 units, 12 paragraphs, 618 words, longest 55 (U28); paragraph starts at U1, 7, 11, 13, 17, 19, 22, 26, 29, 31, 33, 35`. No mt changed.

- P1. **U2 · n · minor.** The note presented Xoher oc que camoc as a fresh reading ('Long ago they had died' is inferred). It did not say that 023 U32 prints the same words run together, xoheroc que camoc, as 'who had died long ago', and that the glossary has xoheroc and camoc 'they died long ago' from that part. The note now gives the 023 cross-reference. The (?) stays, because the run is still undivided here.
- P2. **U28 · n · minor.** The note said Brasseur's French has nothing that answers to xe cobic. But 033 U68 has the same pair, xcobic, xbinaah puch ('quand on désigna et qu'on nomma'). Here Brasseur has two verbs, 'leur donnant des noms et changeant les noms', against xe cobic, xe binaah, which may make cob 'change (the name)'. The note now gives this as a guess, quoting 033's French exactly as the OCR prints it. `l` and `i` keep 033's 'set apart (?)'.
- P3. **about · style.** The about listed the insignia (canopy, throne, flutes …) as facts, though every one carries (?) in U17. It now reads "a list of insignia (as Brasseur reads them: canopy, …)".

gloss.json:

- G1. **cobic · meaning/mark · minor.** The entry was "(?) set apart". 033's xcobic, which it builds on, is "(guess) … not understood", and U28 says the subject is uncertain. Now "(guess) set apart, designated; not understood". It cites 033's xcobic, notes the pairing with binaah, and gives the Brasseur alternative 'change (a name)' (P2).
- G2. **xoher · morphology · style.** The entry did not tie the form to the published xoheroc (023). It now says it is the xoheroc of xoheroc que camoc, written apart from oc.
- G3. **__broaden__ xchoc · mark · minor.** The new reading 'went in' had no mark, but `l` has "it-went-in(?)" (pass 1 change 6), and the note rests on Brasseur. The broadening now reads "(?) went in; x- + ch- + ok 'enter', with the sense past", citing Brasseur's 'qui portaient (à la fois) le nom', and no longer says "here".
- G4. **__broaden__ oc · dropped · minor.** oc 'already' (caminac oc) was already published twice under the existing "oq — yet, still; adverb of continuing state": 009 U43 and 010 U26 xcaminac oc 'had already died'. The entry covers this use.
- G5. **__broaden__ ta · dropped · minor.** "with manab'e, marks the negation" repeated the existing "ta — after mawi, marks the negation". manabe is mana 'not' + be, so this is the same negative ta.
- G6. **__broaden__ ca, binaah · dropped · minor.** ca in ca v naht is left unrendered in `l`, which is the existing "ka — (unclear) a particle before a verb or a word of state, left unrendered", and 030's ca v naht stands under it already. xe binaah 'they were named' is the lemma of the existing "name, give a name". The voice comes from xe, not from binaah. 033's xbinaah 'it was named' has its own key.
- G7. **__broaden__ hacaviꜩ · added · minor.** The published entry knows only the god ("name of the god received by Mahucutah"). Here (U19, U24, U28) and since 028, Hacaviꜩ is the mountain and the citadel (qui tinamit, Hacaviꜩ v bi). I added the broadening: the old entry whole, then " · Jakawitz — Hacauitz, the mountain and the citadel of that name …; name kept".

### Findings refused (with the reason)
- R11. **__broaden__ qui k'i 'many' as unnecessary,** since the entry already has "ki — (?) many, diverse". Kept. The mt differs (k'i against ki), and 033 pass 2 broadened for a differing mt (choc choq', vcamic wakamik).
- R12. **__broaden__ petic 'came' as covered by 'coming'.** Kept. The entry is a verbal noun with qui- 'their', and xe petic here is a finished intransitive verb ('they came').
- R13. **__broaden__ coh (unclear) in coh ꜩicvil as needless.** Kept. None of the existing senses of coh ('we', 'put', 'puma') is offered in U17, and the house records an unexplained use as "(unclear)" (compare ca, ku).
- R14. **gloss vyau without a mark.** No change. U16's note gives vyau 'his giving' plainly, and its uncertainty sits on xyau, which is marked "(inferred)".
- R15. **U28 `i` "as our first mothers …" for chire 'for, so that'.** No change. 'as' carries the causal sense that the note gives (chire 'for'), and Brasseur's 'afin de' would force a purpose reading onto completive xe- verbs.
- R16. **vꜫaꜫal gloss mentioning the r-shaped tresillos (a fact of this one occurrence).** No change. The glossary already records letter readings in entries (tic: "the t read with Brasseur where the MS looks like h").

Pass 2: units 0 major / 2 minor / 1 style; gloss 0 major / 6 minor / 1 style (2 entries changed, 4 broadenings dropped, 1 corrected, 1 added); 6 refused. Broadenings kept: 11 of 15, plus 1 added = 12 (qui, cahau, choco, coh, vvachinel, pich, petic, vnimal, chuxic, xchoc, culuba, hacaviꜩ).

## House rows

For conventions.md's house renderings table. These are the drafter's candidates as reviewed, with pass 1's three adjustments: catol ꜩih 'the judge' with no (?); Coaviquib "kept as written"; and the xcobic row added.

| ahauarem; retal ahauarem (034) | lordship; sign lordship | the lordship; the sign of lordship (mt ajawarem) | kingship, royalty |
| ꜭaholaxel (034) | begotten-sons | sons and heirs (mt k'ajolaxel) | princes |
| mamaxel, cahauixel (034) | grandfathered-ones, fathered-ones | grandfathers and fathers (mt mamaxel, kajawixel) | ancestors, patriarchs |
| Nacxit (034) | Nacxit | Nacxit (mt Nakxit; Brasseur's Quetzalcoatl in the note only) | Quetzalcoatl in `i` |
| catol ꜩih (009, 034) | cutter of-word | the judge (mt q'atol tzij; 034's (?) is for the open o of the hand, not the word) | — |
| Ahpop, Ahpop Camha; ahpopol, camhail (034) | titles kept; ahpop-office, ahpop camha-office | the Ahpop and the Ahpop Camha; the office of Ahpop and of Ahpop Camha (mt Ajpop, Ajpop Kamja, ajpopol, kamjail) | king, viceroy |
| vvachinel (rahauarem) (034) | its-showing(?) | all that showed (his lordship) (?) | insignia as certain |
| the insignia (034) | Brasseur's sense, marked (shade(?), seat(?), flute(?) …); the unknown words kept | canopy (?), throne (?), flutes (?), chamcham drum (?), tatil canabah, coloured earths (?), tzicvil and coh tzicvil, balms (?), jaguar head, bird (?), deer, macutax, tot shells (?), tatam, k'uz (?), trumpets (?), caxcon, chiyom, aztapulul, a heron-feather standard (?) | — |
| Chi Quix (034) | Chi Quix | Chi Quix, glossed once 'At the Thorns' (mt Chi K'ix) | Among the Thorns as the name |
| Chichac, Humetaha, Culba Cavinal (034) | names kept | names kept (mt Chichak, Jumetaja, Kulb'a Kawinal; Brasseur's glosses in the note only) | — |
| Coaviquib (034) | Coaviquib | Coaviquib, kept as written (as 025 Cauiquib, 033 Caviquib; mt Koawikib') | Caviquib in `i` |
| naht … xqui ban (030, 034) | far they-did-it | they spread far (?) (034; 030 'Far off they did it') | — |
| xcobic, xe cobic (033, 034) | it-was-cob(?), they-cob(?) | set apart (?) (mt xkob'ik, kob'ik; 034's note gives Brasseur's possible 'changing the names') | designated as certain |
