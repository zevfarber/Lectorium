# popol-vuh-032: review

## Pass 1

I read all of conventions.md (the house renderings table and "The modern-letters toggle" included). I also read:
- runbook.md ("ACTION draft", Reviewer) and the Run 3 RUNBOOK §2 "Reviewer";
- packet.md (the pinned text and the establishment log), drafter-notes.md, cut.py, groups.py, units_src.py, make_units.py and units.json (31 units);
- 031's review.md, as the model.

For consistency I used the published 001–031 and popol-vuh-glossary.json. I read Brasseur 1861 for meaning and to check every quotation of him: OCR lines 32030–32250 (his book 4, chapter 3, both K'iche' and French) and 32354–32425 (the opening of chapter 4, for the cotcomih claim). I opened no page image, because no letter was in dispute beyond what the log already decides. No modern translation was opened or recalled. I neither read nor touched gloss.json.

I made every edit in units_src.py by script, using exact substring replacements each asserted unique. I then regenerated units.json with make_units.py, which printed
`OK: 31 units, 4 paragraphs, 589 words, longest 34 (U12); paragraph starts at U1, 5, 9, 24`.
`t` comes from cut.json, which was not touched. No mt entry changed. groups.py is unchanged.

### Checks run
- **mt against the published parts (by script, 001–031, case ignored).** Only the two forms the drafter names differ from the published values: coquibeh qoq'ib'ej (U2, U22) and catem katem (U8). Both stand (refused findings R4, R5). Where a form has more than one published value, each choice fits its sense:
  - ca: qa in the speeches and ka for the ongoing aspect;
  - quib: qib' only where the nations speak of themselves (U2, U21);
  - chique / chiquech: chike / chikech;
  - quech kech; quil qil; xcam xk'am; cam k'am;
  - vi: wi' 'head' in U8, U22 and U28, and wi elsewhere;
  - chi chik in U19 (R3); chacab chaq'ab'; ꜭux k'u'x; ꜭoh koj 'we' (as 025, 028); xoc xok; oc oq; he je.
- **New forms, checked by hand against the letter rule.** These restorations rest on certain words and stand:
  - ismachi' and chuchi' (chi' 'mouth'); xeleq'an and eleq'an (published elecaxic eleq'axik); k'astajik (house);
  - xkolo for xꜭolo (R1); yachwach for iachvach (the i is consonantal, as the published yachvach); k for qu.
  
  Everything else is respelled letter for letter. That includes vic wik, coxtun koxtun, laibarilo laib'arilo, cotcomihic kotkomijik and quehbeh kejb'ej.
- **House renderings.** The following match the table: Ahquix and Ahcahb; poy, aham che; tinamit 'citadel'; chacatah- 'brought low'; popon 'took counsel'; ꜭaztah (here 'woke', and the note says so); retal 'sign'; cabauil 'god'; Balam Quitze and the others' names and their mt. puvac did not match the published 'silver' and is changed (change 1).
- **Couplets in `i`.** These are kept: chi chab, chi pocob (U2, U9, and U28 reversed); qui varam, qui yacalem (U12); xa ꜩalam, xa chut (U26); xa poy, xa pu aham che (U28); the three questions of U20; the triplet of U8.
- **Establishment log.** Every item is in its unit's note: the start (U1) and the end (U31); the missing image 0102 (U19); the paragraphs and the margin bracket (U1, U5, U9, U24); the three struck words (U1, U10, U19); the three blots (U4, U8, U24); readings 1–44, at the units the drafter lists. Two items needed attention:
  - Item 34 (U22): the note did not give Brasseur's k'oquibeh against the hand's plain c (change 8).
  - Item 35's blot (U24): the note put it "before conohel", a word that is not in U24 (change 9).
- **Brasseur quotations.** I checked every one against the OCR. All are accurate except the one in U30 (change 11). These hold:
  - 'Comment donc les réduirons-nous?'; ta tpe; 'telle qu'elle est maintenant'; 'nous les assaillirons, nous les tuerons'; 'nous nous armerons'; Mapa oh qui?;
  - 'Qu'il n'y en ait ni un ni deux d'entre nous qui reste'; x-qam; x-u vik; 'soldats' and the camizanel note; Pu e qo; x-colo with 'pour sauver leurs enfants';
  - zeaquin; 'qui leur servait (de forteresse)'; xacucha; 'et pourtant'; e cavutal 'ornées'; 'le métal précieux de leurs armures'; 'admirable était l'apparence'; 'tous en état véritablement de tenir leur parole';
  - galabil; ch'uxic; gihila 'adorerons'; 'si seulement nous le faisons prisonnier'; ca qu'etamahi; the cha note; ch'agab-ta; 'dans la pensée d'entrer de force durant la nuit'; 'passèrent la nuit en route';
  - 'sans qu'ils s'en aperçussent'; x-e qiz; 'raser'; 'sourcils'; ruq qu'izmachi; 'leurs autres ornements'; 'la poignée de leurs masses'; chamiy; ri; qahizabal; 's'étant éveillés'; x-e qaztahic; 'ils cherchèrent à prendre';
  - 'Qui donc nous a dépouillés?'; qamouic; 'Qui donc nous a ainsi rasés?'; Are-laibarilo; 'Seraient-ce peut-être'; ch'utzinic; 'N'aura-t-on pas bientôt fini de nous épouvanter avec eux?'; 'Assaillons les sommets de leur ville';
  - 'ils étaient certainement capables tous de tenir leur parole'; cubal; qoxtun 'fortifications'; 'palissades et de troncs d'arbres'; 'environnant'; 'ils les rangèrent'; pu cu; 'on les orna des métaux précieux des villes'; qui qama y be;
  - 'Ils retranchèrent les approches de la ville'; X-e chax-oc with 'Leurs cœurs reçurent la réponse'; M'yx bizonic; ch' y coh va with 'voici ce que vous leur mettrez à ceux-là'.

### Changes (unit · field · severity · what was wrong · what was done)

1. **U10, U17, U18, U19, U20, U22, U28, U29 and the about · l, i, n, about · minor.** puvac was 'precious metal' in `i` and 'metal' in `l`. Every published part has 'silver' (004 U28, U31; 005 U6; 006 U26; 027 U8, U9), and the glossary's puwaq is 'silver, precious metal (said mostly of silver)'. 'Precious metal' is Brasseur's French. I replaced 'precious metal' / 'metal' with 'silver' throughout `l`, `i`, the notes' glosses and the about. The note's quotations of Brasseur ('métaux précieux', 'the precious metals of the towns') are kept as his. The U10 note now says the English keeps 'silver', as 004–006 and 027. The drafter's proposed house row for puvac is not adopted (see "For the owner").
2. **U18 · i · major.** "From the necks (?) of their staffs *too* they took the silver" turned xere 'only this, just this' into its opposite. The K'iche' (and `l`, "only-this") puts the staffs in focus, and Brasseur reads it as 'only' ('ce ne fut que la poignée de leurs masses qu'ils prirent'). Now: "It was from the necks (?) of their staffs that they took the silver;".
3. **U18 · n · minor.** The note glossed xere … vi as 'just there' and did not say what xere does. Now: 'only from there did they take the silver'. The note says that xere puts the staffs first, quotes Brasseur's 'ce ne fut que la poignée…', and adds that this sits awkwardly beside U17's silver loosed from their necks.
4. **U17 · n · minor.** cul 'neck' was given as settled. The same letters are the house cul 'cloak, cloth' of 031, and Ximénez's plain c cannot tell the two apart. The note now says so, gives Brasseur's 'de leur col', and calls 'neck' inferred here and in U18–U19. (`i` already has 'necks (?)' for the staffs. For the men's necks 'neck' is Brasseur's plain reading and is left unmarked in `i`; the note carries the doubt.)
5. **U17 · n · minor.** The note said v michic was taken "in the sense Brasseur gives, 'raser', 'to shave'", but `l` and `i` have 'plucking'. Now: Brasseur renders 'raser'; the English has 'plucking', the sense taken for michouic; either is inferred.
6. **U17 · l · style.** "with their beard" lacked the hyphen of the possessed form. Now "with their-beard", as the rest of `l`.
7. **U20 · n · minor.** The note gave camouic as cam + -ou- + -ic but did not say what the -ou- form does after a question word. A reader would take xoh 'us' as the taker. Added: after 'what' or 'who', the -ou- form makes the one asked about the doer, so xoh 'us' is the one taken; the same holds for michouic, and for xelecan, whose -an does that work for a longer verb. This agrees with the glossary's michowik ('the -ou- ending naming the doer').
8. **U22 · n · minor (log item 34).** The note did not give the letter reading. Added: the hand has plain c, where Brasseur prints k'oquibeh.
9. **U24 · n · minor (log item 35).** "A blot at the head of the line, before conohel" pointed at a word that is not in U24. Now: "at the head of this manuscript line, before the conohel that closes U23".
10. **U30 · n · minor.** ꜭoh was labelled "coh 'we'". The form is c- (ongoing) + oh 'we', as the glossary's koj. Now: "coh, c- (ongoing) + oh 'we'".
11. **U30 · n · style.** "In the next chapter he uses the same verb" put the verb in Brasseur's mouth. In fact it is the K'iche' text of the next chapter (X-cotcomih chirih tinamit), which he renders 'Ils environnèrent les remparts de la ville'. Reworded to say so, with the quotation.
12. **U9 · n · minor.** e cauutal: the -tal was called "a state" without support. Now "read as an ending of state, 'arrayed' (inferred)".

### Findings refused (with the reason)

- **R1. U6 xꜭolo → mt xkolo.** By the letters, the cuatrillo would give xk'olo. Refused. The line repeats 030's xcolo 'was freed, saved' word for word, kol 'save' is a certain word, and the published parts already let the word decide over a g-shaped cuatrillo (ꜭoh → koj 'we' in 025 U27 and 028 U21). The note says what the hand shows and why the toggle differs.
- **R2. cauubal kauub'al (U10) beside this part's kawutal, kawtaj, kawxik, kawub'ej.** Refused. The drafter follows the published value (009 U40), and the part's new forms follow 031's cauuxic kawuxik. The difference is in the published record, not in this draft; it is listed for the owner.
- **R3. U19 mahabi chi puvac → mt chik.** This restores a whole consonant. Refused: the published precedent is the same turn (012 U21 mahabi chi vchac → chik), and Brasseur's 'il n'y avait plus' confirms 'any more'.
- **R4. coquibeh qoq'ib'ej against published koq'ib'ej (030).** Refused. In U2 and U22 the nations speak of themselves, and the parallel que ca camizah fixes the person as 'we'. The new xcoquibeh 'they' (U13) has xkoq'ib'ej.
- **R5. catem katem against published qatem (018).** Refused. qui 'their' stands before it, so the c is not 'our'. The word is respelled by the letters and called a guess.
- **R6. U1, U2 and U21: que glossed 'them' / 'they' without naming its k- (ongoing).** Refused. The wording matches 031 U8's published note (que 'them' + ca- 'we'), and the glossary's ke entry gives the full analysis.
- **R7. U3 i "be left behind the rest" against `l` "to-them" and Brasseur's 'd'entre nous'.** Refused. It is the published 030 U64 rendering of the same formula (ma habi hu chob, ca chob … xcanah chique), and the note quotes Brasseur.
- **R8. U26 xchi quehbeh: the person is not shown (no u-; qu could be 'they').** Refused as a change. The note already calls the verb a guess, and nothing firmer is available.
- **R9. The about states "resolve to take Tohil captive" without a mark of doubt.** Refused. An about is a plain summary (as 031's "let him be their god"), the reading is Brasseur's, and U11 marks it.
- **R10. U31 chi coh va: coh as koj 'we' (as U30) rather than 'put'.** Refused. 'We' does not parse with chiquech 'to them', and Brasseur's 'voici ce que vous leur mettrez' supports 'put'. `l`, `i` and the note already mark it (?).
- **R11. U2 n: chab 'arrow' is called "after Brasseur", though his French here has 'arcs'.** Refused. The phrase refers to the published entry (after Brasseur's note on cha 'arrow'). The drafter's proposed house row already lists 'bows' as avoided.

### For the owner
- **puvac.** The drafter proposed a house row 'precious metal'. I changed the part to the published 'silver' (change 1). Suggested row: `puvac | silver | silver (004–006, 027, 032; Brasseur's 'métal précieux' only in the notes) | precious metal, gold`.
- **cul.** It is 'cloth, cloak' in 031 (house) and 'neck' here (Brasseur, for both the men and their staffs). The plain c cannot tell them apart. You may want a row covering both senses (mt kul for both, by the letters).
- **The drafter's other proposed rows** (chab/pocob, camizanel, yachvach/iachvach, coxtun, banoh ꜩih) are consistent with the part as reviewed and can go into conventions.md.
- **The cuatrillo respelled to plain k by the word** (xꜭolo → xkolo, as ꜭoh → koj): the published parts already do this. You may wish to state it in "The modern-letters toggle".
- **cauubal kauub'al (published 009)** against kawuxik (031) and this part's kaw- forms: a small published inconsistency, left as it is.

## Pass 2

In this pass I re-read units.json from scratch and checked gloss.json (38 novel entries and 10 `__broaden__` entries, as delivered) entry by entry. I checked them against the units, popol-vuh-glossary.json and Brasseur. All edits were made by script with unique-match assertions. I regenerated units.json with make_units.py, which printed `OK: 31 units, 4 paragraphs, 589 words, longest 34 (U12); paragraph starts at U1, 5, 9, 24`. No `t` or `mt` entry changed.

### Checks run (gloss.json)
- **Keys.** Every key is a lowercased token form of this part. No novel key is already in the glossary, and no form of the part lacks an entry or a published entry.
- **Heads.** Every novel entry's head equals the mt the units give that token.
- **Broadenings.** All 10 begin with the published entry copied whole, then " · ".
- **puvac.** It needs no new entry: the published puwaq 'silver, precious metal (said mostly of silver)' agrees with the pass-1 'silver'.
- **Known forms against the published senses.** For each known form I matched the sense this part uses against the published senses with the same mt. Two were not covered (changes G11, G12). The rest are covered:
  - cuch; canah; chique; xcam 'was taken'; quia; skakin; taqo; banoh; calabil; quihila; canabih;
  - tah 'let it be'; chacab; ꜭoh koj 'we'; coh 'put' (inferred); ꜩalam 'plank'; xchi; rih;
  - qui 'many (?)'; na 'feel'; chuꜩinic 'it comes to an end'; cubul; chami; michbal; cama; ꜩonoh; ꜭolic.

### Changes (unit / entry · field · severity · what was wrong · what was done)

1. **U17 · i · minor.** 'eyebrows' had no mark of doubt, though `l` has (?) and the note calls mucuvach a guess. Now "their eyebrows (?)".
2. **gloss naohixic · morphology · minor.** It said "na'ojix 'be thought' + -ik, a passive": it named -ik as the passive. Now "na'oj 'thought' + -ix, the passive, + -ik".
3. **gloss xꜭolo · meaning/morphology · minor.** "The ejective is not restored" had it backwards: the hand has the cuatrillo (k'), and the toggle drops it because the word is kolo. Also, 'were freed' was unmarked. Now "(inferred) were freed, kept safe … the toggle gives the word kolo, not the letter k'".
4. **gloss xelecan · morphology · minor.** It called eleq'an a verb root with "the form with no ergative prefix", which hides what -an does. Now "eleq' 'steal' + -an, the form used when the doer is the one asked about", matching the U20 note (pass 1, change 7).
5. **gloss elecan · morphology · minor.** It mixed spellings ("elec 'steal' + -an") and did not name the form. Now "eleq' 'steal' + -an, the form used when the doer is the one pointed at".
6. **gloss cauutal · morphology · minor.** It said "-tal, a state" as fact. Now "read as an ending of state (inferred)", as the U9 note after pass 1.
7. **gloss michic · uncertainty · minor.** 'plucking, shaving' was unmarked, though the note calls both inferred. Now "(inferred)".
8. **gloss vic · uncertainty · minor.** 'arm, array' was unmarked. It rests on Brasseur and 023's own '(?)'. Now "(inferred) arm, array, adorn".
9. **gloss chinac · uncertainty · minor.** 'who' was unmarked. Now "(inferred) who".
10. **gloss behoh · wording · style.** The entry was garbled ("he read as je, not otherwise known" seemed to say that he is not otherwise known). Rewritten: "(guess) splendid; in he behoh 'splendid (?)', where the division is doubtful (the hand runs he-/behoh over a line); not otherwise known; after Brasseur 'admirable'".
11. **gloss naohin · generality · style.** The entry was pinned to the line ("they pondered … the xe is 'they' completive, separate"). Now general: "ponder, take thought; na'oj 'thought' + -in, which makes the noun a verb (xe naohin 'they pondered' …)".
12. **gloss __broaden__ cul · uncertainty · minor.** The new 'neck of a staff, its grip' was unmarked. Now "(inferred)", as the pass-1 U17 note.
13. **gloss __broaden__ chah · added · minor.** It was missing. The published senses (torch, ash, say, keep, 'bring about, contrive') do not cover U1's 'bring down (?)'. Added: old entry + " · chaj — (guess) bring down, reduce; in naquipa que ca chah 'how shall we bring them down', after Brasseur 'réduirons'".
14. **gloss __broaden__ chuxoc · added · minor.** It was missing. The published 'let it be' does not cover U1's 'as it has become (?)'. Added: old entry + " · chuxoq — (inferred) as it has come to be; ta chuxoc after a description …, after Brasseur 'telle qu'elle est maintenant'".

gloss.json now has 38 novel entries and 12 `__broaden__` entries.

### Findings refused (with the reason)
- **xcoquibeh 'they cried it, fell on with cries' is unmarked, though U13 `l` has (?).** Refused. The (?) in `l` belongs to the doubtful division chacab tah, not to the verb, whose sense is that of 030 and U2.
- **The aon broadening 'who' could suggest that Aon alone means 'who'.** Refused. It says that the pair is read together and keeps 'where' beside it, as the published apa 'who; in apa china … the pair is read together'.
- **bizonic: the published 'worrying, pondering' against Tohil's 'do not grieve' (U31).** No broadening. 'Do not grieve' is the published rendering of the same words in 026 U30 and U39, so the gap is old. The owner may wish to broaden it at the next glossary pass.
- **oc after xeꜭhax (U31) is not exactly one of the published senses of oq.** Refused. The published oq 'now, then; a particle … after an imperative or question' and the -oq of direction cover a particle after a verb, and the note does not claim more.
- **The units, read again, need no other change:**
  - The couplets hold in `i`.
  - The pass-1 'silver' is consistent across `l`, `i`, the notes and the about.
  - The xere fix in U18 reads correctly against U17 and U19.
  - Nothing in `i` reads as a remembered translation.

### conventions.md
I added six rows to the house renderings table: puvac 'silver' (004–006, 027, 032); and the drafter's chab and pocob, camizanel, yachvach and iachvach, coxtun, and banoh ꜩih, in the table's four-column format. The cul question ('cloth' in 031, 'neck' here) is left to the owner and has no row.
