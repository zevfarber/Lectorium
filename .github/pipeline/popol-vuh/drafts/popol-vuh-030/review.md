# popol-vuh-030: review

## Pass 1

I read conventions.md whole, including "The modern-letters toggle" and the house renderings table. I also read:
- runbook.md ("Reviewer") and the Run 3 RUNBOOK §2 "Reviewer";
- packet.md, establish-log.md, drafter-notes.md, groups.py, units_src.py and units.json (64 units);
- 029's review.md, as the model.

I compared every mt by script against every published mt of the same form in 001–029 (case ignored). I also checked by script every published passage and glossary entry that a note cites. I read Brasseur 1861 (OCR lines 30880–31530: his third book, chapter 10, and his fourth book, chapters 1 and 2 with their notes) for meaning and to check every quotation of him. I looked at the page images with Pillow in a scratch venv:
- i0096 whole, at 4× for the blot before `ri ahquixb` and at 1× for `xquihquiba`;
- i0095 for `quehe ri vacan`, `mixhouic` and the blot before `Hacaviꜩ`;
- i0094 for `xibin ta rib`.

No modern translation was opened or recalled. gloss.json was neither read nor touched.

I made the edits with one script. It used `json.load`, exact substring replacements each asserted unique, mt entries changed by token and old value (each asserted unique), and `json.dump(ensure_ascii=False, indent=1)`. The script asserted that no `t` changed and that every mt still has as many entries as WORD_RE finds tokens. Three mt entries changed (U1, U38, U48). units_src.py has not been updated to match.

### Checks run
- **mt against the published parts.** Only the three forms the drafter names differ from every published value: catoh k'atoj (U4, U18, U21; published q'atoj 'felling'), calaxic qalaxik (U7; published kalaxik 'their being born'), oc oq' (U29; published oq, ok). All three stand (rulings 2, 3). Where a form has more than one published value, each choice fits its sense:
  - ca: qa 'we/our' in speech, ka for the ongoing aspect and for 'two';
  - cah: qaj 'come down' (U16, Brasseur kah) and kaj 'they want' (U34, Brasseur c'ah);
  - cam: k'am 'take' (U42, U45, U50, U57; Brasseur qam each time);
  - cat: k'at 'burn';
  - chi: chi' 'mouth' (U10, U60);
  - ꜩucuh: tzukuj 'seek' (U25) and tzuquj 'feed' (U49);
  - quix: kix; he: je' 'tail' (as 014.35); chiquih: chikij 'behind them'; vcamic: uk'amik 'taking' (as 025.1, 027.23).
- **New forms (68 token/toggle pairs), checked by hand against the letter rule.** The restorations allowed are those that are certain or published:
  - the oq' 'cry' family: roq'ib'al, koq'ib'ej, koq'eb'ej (published oquibal oq'ib'al, coquic koq'ik; Brasseur r'ogibal, c'ogebeh);
  - chik'owik (published icouic ik'owik; Brasseur ch'iqouic);
  - K'ajolal (ꜭahol k'ajol; Brasseur Qaholal);
  - releq'axik and eleq'ik (**published**: 019's elecaxic eleq'axik and elecai eleq'ai, 027's eleꜫom; the drafter missed these and cited only the modern word);
  - tz'um (house ꜩuum, vꜩumal utz'umal);
  - ja' for haa (the double vowel; house ha 'water').
  
  Three restorations were not certain:
  - catonic k'atonik: Brasseur reads another word with another letter (change 1);
  - xquelecah xkeleq'aj: the same doubt as 027's xrelecah, which was published by the letters (change 11);
  - Naquitah Nakitaj was not a restoration but a k/q slip against the published naqui naqi (change 8).
  
  Everything else is respelled letter for letter, including the doubtful vonovoh, ralahobizah, xnam, vmucu, camob, vcaah, lacaben, vorom/vonon, zital, acah, zepezoh, cuchun, bolo, maih, ꜩiꜩa/ꜩiꜩ, vacuh, hic, chaconizah, houic, pich, zuꜩ, muzmul, cocotah, zachix, vchaquic, chalamicat and Pazilizib.
- **README 5b (U51).** The note opens with the manuscript reading xquihquiba, and the image (i0096, l.6) has it: `catecut xquihquiba vtaquexic`. Nothing else in the text departs from the hand.
- **Establishment log.** Every item is in its unit's note:
  - the four Ximénez paragraphs and the 17 of ours;
  - the blots (U10, U21, U43, U31, U64) and the supralinear a of vcaah;
  - every letter decision and every reading against Brasseur;
  - the doubtful list, and the speech marks.
  
  The log has two slips. Its line numbers for i0096 do not match the image: xquihquiba is on l.6, not l.12, and the blot is in the third line of the `Nabe cut` paragraph, not l.17 (ruling 8). It also says Brasseur has his cuatrillo in uqueh / c'uqueh, which is wrong (ruling 1).
- **Brasseur quotations.** I checked each one against the OCR. These hold:
  - 'leur résolution', 'la collocation de Tohil', 'saluer', 'ils resplendissaient', 'seulement leur miraculeuse face aussi parla';
  - his notes on rachac noh, on noh as the seventeenth sign, and on yia / pericón;
  - 'notre gloire', 'devant tous les hommes', ch'y na, 'veillez', 'nous (lui) donnerons vos enseignements', m'oh y qut, 'Ne nous donnez pas en spectacle', 'quand nous serons irrités', 'ne nous laissez choir en aucune embûche';
  - 'les femelles des cerfs et les femelles des oiseaux', the sentinels sentence, 'symboles', ch'y qut, m'y qut, 'car vous aurez autre chose à faire', 'vous apporterez leur sang et leur vie devant notre face', 'ceux-là viendront nous embrasser qui sont encore à nous';
  - Qaholal, 'Sous la forme de jeunes garçons ils se transfiguraient', 'la chasse', 'cette chasse était reçue par les sacrificateurs', 'ils allaient répandre le sang', 'au bord de la pierre', 'Leur sang ayant donc été bu par les dieux', holom-ocox and his note (Tête de serpent; ocox 'champignon'), 'où ils avaient été colloqués', his note on the symbols as statues of the first fathers, lagaben, 'ils ne demeuraient point dans leurs maisons';
  - 'taons, frelons, abeilles' (as chrysalides) and his note on eating them, the start of his fourth book, 'beaucoup de villes s'étaient fondées, chacune à part', 'se réunissait', 'qui s'arrondissaient sur tous les chemins', ch'iqouic, 'ils criaient', 'chemin faisant', c'ogic, queheri, 'ils souhaitent en finir avec nous';
  - tziza, ka achihilal, 'Qui donc blâmera les morts', 'recueillirent leur sang avec des éponges et remplirent la coupe au bord de la pierre', 'Suivez leurs voies' and the note on chakonizah qui he, 'avec le sang qu'on nous introduisit', 'qu'ils se frottent donc du sang', the Pazilizib / Xipe Totec note;
  - r'elegaxic, 'il y avait leurs têtes qu'ils jetaient séparément sur le chemin', 'Le tigre les a dévorés', 'bien tard seulement', 's'en aperçurent', 'ce sont certainement eux qu'alimentent les sacrificateurs', 'Où donc', the 'retournés comme des pas faits pour tromper' sentence;
  - zutz, 'brouillards', 'une petite pluie froide', 'en poursuivant', 'au bord des tribus qu'ils décimaient', elegic, the Ch'Atinibal note, 's'évanouissaient', 'la nouvelle se répandait soudainement', 'faire tomber dans le piége', 'Tous les sacrificateurs dirent à la face des tribus', 'Tous se convoqueront et se lèveront'.
  
  These were wrong or imprecise:
  - U1 gave his reading as qatonic; he prints gatonic, with the tresillo (change 1).
  - U13 said his uqueh has his cuatrillo; his qu is a plain k, as in his queh (change 2).
  - U32 dropped his '(les gens de)' from a quotation (change 6).
  - U33 called his K'iche' garbled and his French unmatched; both are garbled in the OCR, and his verb cannot be read (change 7).
  - U40 placed his note on the youths at the wrong line (change 9).
  - U57 had 'the colonial writers' for his 'les auteurs', and called chalamicat "not a K'iche' word", which goes beyond his 'paraît d'origine nahuatl' (change 12b).
  - U58 had him say the gods kept their sons safe; he writes '(ceux-ci) sauvèrent leurs fils' and does not say who (change 13).
- **Cross-references.** These hold: 001/029 Vae cute; 002 iꜫihila; 003 ꜫol and qui quiquel, qui comahil; 006 catinic, chu chi ha, xcah 'they wanted' (006.33, 014.6); 014 xqui vachibeh, qui he, chaquic; 017 v oquibal; 018 tocob ca vach; 021 mich; 022 ca xibih quib; 023 ral quim, ral tolob, cachbil; 024 zolmucuh; 025 vcamic qui naoh; 027 caluh, chi ꜩiza i chuc / i xiquin, xcocotah; 029 caton, cato, xoc, qui huyubal qui tacahal, the Ahquix of Tamub (029.40) and of the Yaqui (029.34). The glossary entries cited as published also hold: china, chah, culu, cul, tala, vcoc, hab, hec, rachac, ꜩucuh, coh, xibin, chacon, mix, xcolo, coloba, quiamul, libahchi, binaah, vꜩihel.
- **Grammatical labels.** I checked every label against its form. Three were wrong or incomplete:
  - U14 analysed cuqueh as c- + vqueh. c- stands only before a vowel, and U23 has qui cuqueh (change 3).
  - U14 gave quix as 'you (pl.)' without its ongoing c- (change 4).
  - U47 gave vacan as v- 'its' + acan, but 'its' before a vowel is r- (racan) (change 14).
  
  The rest hold: x- completive; ca- / c- / que- ongoing; chi- with i- 'you (pl.)' run in (chi ya, chi cut, chi chac); xque future; ergative v- / r- / qui- / c- / qu- / ca- / i-; xe- / xoh / coh / quix absolutive; the passives in -x- (ꜩucuxic, relecaxic, vtaquexic, vꜭhaxic, xe vꜭhax); -bal / -ibal nouns (cohbal, roquibal, zachbal, Ratinibal); -il / -al abstracts (abahil, Caholal); -izah causatives (ralahobizah, chaconizah, camizah); -ibeh (coquibeh); -on (v yaon); mana … ta; the plural e before the titles.
- **l word by word, and l ↔ i.** I checked every unit. They agree, except where the notes were corrected above. Each (?) in a note is carried in both l and i, except U31's 'fox', which the house marks (change 17).
- **Couplets.** All are kept in `i`:
  - U2 xbe quila / xbe pu qui ꜫihila; U6 ca huyubal, ca tacahal; U7 nim ca ꜫih / nim pu calaxic;
  - U11 ral quim, ral torob and xnam queh, xnam ꜯiquin; U16 v quiquel, v comahil; U22 chi qui cat … chi qui cat puch;
  - U25 vꜩilah va, vꜩilah a, and the three ral; U26 the two maui calah; U30 the three roquibal; U31 the four xa;
  - U34 roquibal coh, roquibal balam, xa hun / xa caib; U37 ca xiquin, ca chuc and ca covil, cachihilal; U39 qui xiquin, qui chuc;
  - U45 xa hun / xa caib chu binic; U46 the two Catecut ta; U52 racan queh / racan balam; U54 the four xa chi vinaquir;
  - U35's Hutaꜫih frame; U64 hu chob, ca chob.
- **House renderings.** Kept throughout: Tohil, Auilix, Hacauitz in i (Aulix, Hacaviꜩ in t only); ahquixb, ahcahb; amac 'the nations'; tinamit 'citadel'; naual 'spirit power'; queh, ꜯiquin 'the deer and the birds'; coh, balam 'the puma and the jaguar'; vtiu 'coyote'; yac 'fox (?)'; echa 'food'; puz 'sacrifice'; cabauil 'god'; vꜫexvach 'stand-in (?)'; caluh 'embrace (?)'; ꜩuum 'skin'; ca ꜩucuh 'provide for'; camouan 'gave thanks'; Tulan; chob 'division'.
- **Remembered English.** None found. "Do not let us fall into a snare (?)", "keep watch (?) against deceit (?)", "Follow (?) their tracks (?)" and "A jaguar has done it (?)" are built from Brasseur's French, which is attributed, or from the K'iche', and they agree with l.
- **About.** It said "these mountains and plains shall be theirs" after "the gods give the four", which reads as the four's; the K'iche' has ca huyubal 'our (the gods') mountains'. It also said the nations "take counsel to kill the gods", but U62's counsel is on killing the four, and U63's plan is to bring down the gods (change 18).

### Changes (unit · field · severity · what was wrong · what was done)
1. **U1 · mt, n · minor.** catonic was k'atonik, after 029's caton k'aton, and the note had Brasseur read 'qatonic'. Brasseur prints gatonic (his g is the tresillo) as a different word, 'leur résolution', and the note itself calls the sense inferred. mt is now katonik by the letters. The note gives his letter correctly and says why nothing is restored.
2. **U13 · n · minor.** The note said "Brasseur reads uqueh with his cuatrillo". In his spelling qu is a plain k (his queh 'deer', quehe), and his q alone is the cuatrillo. The note now says so. mt ukej stands.
3. **U14 · n · minor.** cuqueh was analysed as "c- 'their' (qui- before a vowel) + the vqueh of U13". c- belongs only before a vowel, so the form must be c- + uqueh, with vqueh taken whole as a stem. U23 then puts qui- 'their' before it again (qui cuqueh). The note now gives the analysis as uncertain, with Brasseur's c'uqueh, and says it may be a word of its own.
4. **U14 · n · style.** quix was labelled only 'you (pl.)'. Now "the ongoing c- (qu- before i) + ix 'you (pl.)'", as the published quix.
5. **U23 · n · style.** qui cuqueh was not explained. Added: qui- 'their' before a word that already begins with c- (U14).
6. **U32 · n · style.** The quotation dropped Brasseur's parenthesis. Now 'pour attirer dans le piége (les gens de) nos tribus'.
7. **U33 · n · minor.** "Brasseur's K'iche' is garbled here, and his French does not match." Both are garbled in the OCR: 'Mana чш (а б xibin À ta tib', 'ils ne genu point de ce qu'ils font'. His French may well say 'they do not [fear]', so "does not match" could not be shown. The note now says his line is unreadable and gives the frame the English rests on (U32's xa … ta chi qui bano).
8. **U38 · mt, n · minor.** Naquitah was Nakitaj, against the published naqui naqi (22 tokens) and the note's own "naqui 'what, who' (as in naquipa)" (naqipa). Brasseur has Nakitah, and his k is a q. mt is now Naqitaj.
9. **U40 · n · style.** The note put Brasseur's question about new sacrificers on this line. His note (2) is attached to the next line ('ces signes de leurs œuvres'). The note now says so.
10. **U44 · n · style.** releq'axik was justified only by "the modern eleq'". The restoration is published: 019's elecaxic eleq'axik. The note now cites it.
11. **U48 · mt, n · minor.** xquelecah was xkeleq'aj. Brasseur prints x-qu'elezah with z, as his r'elezah for 027's xrelecah. With z the word would be 026's xrelezah 'bring out', and that doubt is why 027 published xrelecah by the letters (xrelekaj). mt is now xkelekaj, and the note gives the reason. The sense 'stole' is unchanged (Brasseur 'Ils volèrent').
12. **U57 · n.** (a) **style:** elequic eleq'ik now cites 019's elecaxic and elecai. (b) **minor:** "chalamicat … is not a K'iche' word" and "by the colonial writers" went beyond Brasseur, who says 'paraît d'origine nahuatl' and 'les auteurs le traduisent en espagnol par brujo, encantador'. Now in his terms.
13. **U58 · n · minor.** "Brasseur takes it that the gods kept their sons safe on the mountain: the four, as the gods' sons." He writes 'et que (ceux-ci) sauvèrent leurs fils là-haut sur la montagne' and does not say who. Now quoted, with that said.
14. **U47 · n · minor.** vacan was "v- 'its' + acan", but 'its' before a vowel is r- (racan in U52). The note now says the v- is irregular, that r and v look alike in this hand (as the log says for quehe ri), and that Brasseur prints queheri akan with no v. The established letters and mt waqan stand (ruling 4).
15. **U55 · n · style.** cocotah had no morphology. Added Brasseur's division c'okotah, c- 'they' + ocotah.
16. **U64 · n · style.** "A blot before ri ahquixb". At 4× on i0096 the blot sits right after ronohel, where the r of ri would stand; only the i is clear. Brasseur prints ronohel ahqixb with no ri. The note now says this. ri stays as established (ruling 8).
17. **U31 · i · style.** "only the fox" did not carry the house (?) that U30 and the table have. Now "only the fox (?)".
18. **about · minor.** "these mountains and plains shall be theirs" is now "shall be the gods' own". "The nations take counsel to kill the gods" is now "take counsel on how to kill the four and plan first to bring down the gods".

### Findings refused
1. **racan rakan → raqan (U52).** Brasseur (r'akan, c'akan, his k a q) and the modern word both have q. The published value, though, is rakan in 15 tokens, and the house rule is consistency. Kept, and listed for QUESTIONS.md (ruling 4).
2. **catoh k'atoj → katoj by the letters (U4, U18, U21).** Refused (ruling 2).
3. **U12 l "guard-it" without 'you-'.** chi chahih may be chi + i-, as chi ya, but Brasseur writes ch'y before canah too, where no 'you' can stand. Not certain enough to change.
4. **camob kamob', vcaah ukaaj, chakonisaj, uchakik, ukok, jek, where Brasseur has q / g / k.** Kept by the letters. Brasseur's letters are a reading, and none of these words is certain (029 ruling 3).
5. **ka 'two' in ca chob (U64) restored toward ka'.** Kept by the letters. The note says 'as in caib'.
6. **U64 i "be left behind the rest"**, with no word for 'the rest' in K'iche'. Kept: chique 'to/behind them' is rendered with Brasseur's 'en arrière des autres', and l has the plain words.
7. **U33's reading (fear) against Brasseur.** Kept (ruling 6).
8. **units_src.py out of step with units.json.** Not changed: I was to touch units.json and review.md only.

### Flagged items: rulings
1. **vqueh / cuqueh 'deer'.** **The rendering 'the deer (?)' and the toggles ukej, kukej stand.** No ejective is involved. Ximénez has plain qu, and so does Brasseur: his uqueh is u + queh, with his plain qu for k. The log's claim that Brasseur has his cuatrillo here is wrong (for QUESTIONS.md). The grammar of cuqueh is the open point (change 3). With 'symboles' in the note only, the house row may go in as proposed.
2. **New ejective restorations.**
   - **k'atonik → katonik** (change 1). Brasseur's gatonic reads another word with another letter, so the word is not certain.
   - **k'atoj stands** (catoh 'offering'). It is published 029's k'at 'burn' family, the co-text xqui cato (k'ato) is in the same sentence, and Brasseur's qatoh agrees letter for letter. The published catoh q'atoj 'felling' is a different word; the glosser broadens.
   - **K'ajolal stands** (ꜭahol k'ajol, Brasseur Qaholal; certain).
   - **roq'ib'al, koq'ib'ej, koq'eb'ej stand** (published oq'ib'al, koq'ik; Brasseur's g).
   - **chik'owik stands** (published ik'owik; Brasseur's q).
   - **releq'axik, eleq'ik stand.** They are already published: 019 eleq'axik, eleq'ai; 027 eleq'om.
   - **xkeleq'aj → xkelekaj** (change 11), as 027's xrelecah.
   - **tz'um, ja' stand** (house).
3. **calaxic qalaxik, oc oq'.** **Both stand.** qa- before a vowel is q- ('our birth'; Brasseur k'alaxic, his k a q). oq' 'cry' is Brasseur's que og uloc 'ils criaient' and 029's xoc.
4. **vacan waqan vs rakan.** **waqan stands**, beside kaqan in the same line, and Brasseur's akan has his k = q. racan stays rakan in U52 for consistency with 15 published tokens, though Brasseur and the modern word have q. **For QUESTIONS.md:** published racan rakan (15 tokens) against cacan kaqan (5 + 030) and 030's vacan waqan. The owner may want racan → raqan throughout. The v- of vacan is irregular, and the hand may be racan (change 14). On i0095 the letter is closer to v than to the r of the ri before it, so the established text stands.
5. **Brasseur-only readings (U9 china, U10, U12, U21, U39, U41, U43, U47, U53).** **All stand as guesses.** Each one is marked (?) in l and i, called a guess or inferred in the note, attributed to Brasseur in words I checked against his text, and respelled by the letters in mt. U9 china is read ch- + i- + na after his ch'y na, and the toggle keeps the published china. U43's 'rub' is his 'qu'ils se frottent'. U47 keeps only the jaguar and not his 'dévorés', which is right because houic is unknown.
6. **U33 xibin ta rib.** **The drafter's reading stands.** The hand has `mana quiꜩih ta chi xibin ta rib chi qui bano` (i0094), as printed. Brasseur's line cannot be read in the OCR, in K'iche' or in French, so it is no evidence against the reading (change 7). The reading rests on published xibin 'frighten' with rib, as 022's xibih quib. Its frame parallels U32 (xa michbal … ta chi qui bano 'it is only a trick … that they do'), so 'it is not out of fear that they do it' fits.
7. **U64 speakers.** **The drafter's reading stands.** The grammar makes ronohel ri ahquixb, ahcahb the subject of Xeꜭha, Brasseur agrees ('Tous les sacrificateurs dirent à la face des tribus'), and 029 gives Tamub and the Yaqui their own Ahquix and Ahcahb. 031 opens with the nations gathering and summoning one another, which Brasseur prints as `Conohel x-e cuchu quib, x-e tako pu quib`, the same verbs as the call. That makes the nations' own priests the natural speakers.
8. **The blot "0096 l.17 before ri ahquixb".** **It belongs at U64, as the drafter placed it.** On i0096 the only blot near an ahquixb is in the third line of the `Nabe cut` paragraph, immediately after ronohel. It covers where the r of ri would be, and the i stands clear after it. U51's `cacan ri ahquixb` (l.7) and U49's `ri ahquixb` at the start of l.2 are clean. The log's line numbers for this page are off: xquihquiba, which the log puts at l.12, is on l.6. For QUESTIONS.md, the log should be corrected, and the owner may wish to know that Brasseur has no ri there.

### House renderings for conventions.md
I endorse the drafter's twelve proposed rows, with these amendments:
- **vqueh, cuqueh (030)**: as proposed, adding "(cuqueh also with qui-: qui cuqueh)" and "plain qu in the MS and in Brasseur".
- **qui catoh (030)**: as proposed (mt k'atoj). Add a separate line: **catonic (030)** · their-burning(?) · their burning (?) · mt katonik by the letters (Brasseur gatonic 'résolution').
- **relecaxic, elequic, xquelecah (030)**: mt releq'axik, eleq'ik (as 019's elecaxic, elecai), but **xkelekaj** by the letters (as 027's xrelecah; Brasseur's z).
- **ꜭaholab as the gods' form (030)**: limit it to the gods' appearance. 'boys' stays the house word for the twins and the four hundred boys.
- **chalamicat (030)**: as proposed. The note gives Brasseur's 'les auteurs' and 'd'origine nahuatl', not 'colonial writers'.
- **vacan (030)**: add to the Ꜩaꜩ / foot line: racan rakan (published), cacan kaqan, vacan waqan. The split is noted for the owner.

### For QUESTIONS.md
- 030 establishment log: line numbers on i0096 do not match the image. xquihquiba is l.6, not l.12, and the blot before `ri ahquixb` is in the third line of the `Nabe cut` paragraph, not l.17. The blot covers the r of ri, and Brasseur prints ronohel ahqixb with no ri.
- 030 establishment log: "Plain qu kept where Brasseur has q (= ꜭ): vqueh, cuqueh" is wrong. Brasseur's uqueh / c'uqueh have his qu, a plain k.
- Published racan rakan (15 tokens, 001–029) against cacan kaqan and 030's vacan waqan. Brasseur (r'akan, c'akan) and the modern word have q. The owner may want racan → raqan.

### Counts (pass 1)
- major: 0
- minor: 10 (changes 1, 2, 3, 7, 8, 11, 12b, 13, 14, 18)
- style: 9 (changes 4, 5, 6, 9, 10, 12a, 15, 16, 17)
- total changes: 19 (in 18 numbered items). These include 3 mt entries (U1, U38, U48) and the about; no `t` changed.
- refused: 8

## Pass 2

After pass 1's edits I re-read all 64 units fresh: K'iche' against `l` word by word, `l` against `i`, every note's labels against the forms, the couplets, and every mt. I re-ran the mt comparison against 001–029 by script. I checked all 68 entries of gloss.json and its 13 `__broaden__` entries against the units as they now stand, the pass-1 rulings, novel-forms.json, known-forms.json and popol-vuh-glossary.json, by script and by hand, with a real check of every morphology the glosser gave. For every known form in this part, I compared its mt with the modern forms of its published (or broadened) entry by script, and then read each entry to see whether its *sense* covers this part's use. I re-checked the Brasseur quotations in the gloss and the units against the OCR (l. 30880–31540). No modern translation was opened or recalled.

I made the edits with one script: `json.load`, exact replacements each asserted unique, `json.dump(ensure_ascii=False, indent=1)` for both files. The script asserted that:
- no `t` and no mt changed, the about is unchanged, and every mt length still matches WORD_RE;
- the gloss keys are exactly novel-forms.json's 68 plus `__broaden__`;
- every novel entry's modern form is an mt of that token;
- every broadening begins with the published entry copied whole plus " · ".

### Checks run
- **Units after pass 1.** Pass 1's edits read cleanly in context (U1 katonik and gatonic, U13–U14 on vqueh/cuqueh, U33, U38 naqitaj, U47 vacan, U48 xkelekaj, U57, U58, U64 and the about). The mt comparison still finds only the three ruled forms: catoh k'atoj, calaxic qalaxik, oc oq' (pass-1 rulings 2, 3). Two labels had been passed over. ivachbil was "i- + achbil", which leaves the v unexplained; the published ivech is "iw- 'your (pl.)' + ech" (changes 1, 2). A scan of (?) in `l` against `i` found six places where a doubt marked in the note and in one layer was missing from the other (changes 3–7). In the rest, `l` keeps the K'iche' word and `i` marks it, which is the house practice.
- **Brasseur in the units.** I re-read the passages pass 1 checked, plus 'Demandons la force et la valeur' (U37 Ca ꜩonoh 'let us ask'), 'laissez-nous la laine de ces cerfs' (U12), 'une petite pluie froide' (U54), 'qu'echaah … ce dont ils se nourrissaient' (U25), 'Chi v'Atinibal … Ch'Atinibal … sud-ouest de Cubulco' (U60) and 'chalamicat … chalamacat … d'origine nahuatl' (U57). All hold.
- **Gloss: modern forms.** 65 of 68 entries matched the mt. The three that did not had missed pass 1's changes: catonic k'atonik (now katonik), naquitah nakitaj (now naqitaj) and xquelecah xkeleq'aj (now xkelekaj). The glosser had worked in parallel with pass 1.
- **Gloss: invented roots and morphology.** The glosser's own guesses list (wonowoj … k'atonik) got a word-by-word check against the units, the published glossary and Brasseur. Invented roots or segments: nakitaj "nak + -itaj", ivachbil "wach + -b'il", vmucu "mukuj", camob "kamb'al-type", vcaah "kaaj 'drinking'", chicovic "k'ow", vtaquexic "taq + -ex", atin "at- + -in", chaconizah "chi + chakon-" (chi is not in the key), chahih "chaj + -ij, verb of care". Glottal stops claimed against the unit: biin, beel, biynic (biynic is written with y, not a double vowel). Wrong meaning: quechaah was "they seek out" (it is 'their food', c- + echa), ꜫihila was "day-keeping" (it is 002's 'honour'), vonon was "hornet" (U35 puts it in vorom's place, Brasseur 'taons'), muzmul was "black rain, mud" (that is quecal hab and xocol; muzmul hab is 'fine rain'), houic "has done it" (that is the whole phrase). Wrong labels: cuqueh "ku- 'their'" (pass-1 change 3), caholal "plural", quixoquila "-a (plural)", vacan "my/its", xnam's modern "tzikin" (tz'ikin), roquibal and ꜩucuxic citing a non-existent "ru" phrase. Lines pinned in place of a general sense: ralahobizah "let us fall", hec "in the summons of U64". Everything else holds: wonowoj, torob', kokotaj, chalamikat, sachix, uchakik, jowik, waqan, pich, musmul, b'olo, sepesoj, kuchun, lakab'en, maij, wakuj, jik, yaon and the rest are the units' own toggles, respelled by the letters, and each is now marked (?) or (inferred) wherever the unit marks it.
- **Gloss: pass-1 rulings carried in.** catonic: carried Brasseur as "qatonic" (pass-1 change 1); fixed. cuqueh: did not carry the c- + uqueh analysis (change 3); fixed. naquitah, xquelecah: fixed with the mt. vacan: the v- / r- point (pass-1 change 14) now in the entry. relecaxic, elequic: hold (019's elecaxic).
- **The broadenings.** All 13 old parts were the published entries copied whole (checked by script). New readings: calaxic, china, culu, hab, vcoc, oc, xibin, ca hold. catoh, cul, ꜩucuh, tala and hec needed changes (changes 49–53). **Five broadenings were missing**, because the mt matched a published modern form while the sense did not: quila (published only 'alas' and 'let us see'; here 'they see him'), coc (published 'smell', 'turtle', 'a little'; here 'enters'), noh (published 'bees (?)'; here the unknown noh of rachac noh), xbe (published 'he went'; here 'they went', the e not written), xcanah (published 'it was left'; here 'shall be left' after ma habi … ta). Added (changes 54–58). No other is needed. I read every published entry for the known forms of this part: chique 'among us' is covered by chiqe 'to us'; al 'young (of the deer)' by al 'child (of a mother)'; ꜭaholab 'youths' by 'boys, young men'; xiquin 'edge' by 'corner'; naht 'far (in time)' by 'far'; chah 'answer for' by 'say, answer (?)'; cah 'they want', cut 'show', cam 'take', mi 'do not', tac 'send', ꜩam 'tip', choc 'enter', racan, cacan are all published.
- **General to the form.** After the edits no entry names a unit. Entries cite their own phrase as an example, as the published glossary does.

### Units: changes (unit · field · severity · what was wrong · what was done)
1. **U7 · n · style.** ivech was "i- + ech". Now "iv- (i- before a vowel) + ech", as the published entry (iw-).
2. **U8 · n · minor.** ivachbil was "i- 'your (pl.)' + achbil", which leaves the v unexplained. Now "iv- 'your (pl.)' (i- before a vowel, as ivech) + achbil".
3. **U14, U22 · l · style.** cuqueh was "their-deer" in `l` but "(?)" in `i`, and "their-deer(?)" in U23. Now "their-deer(?)" in both, as the proposed house row (`l` its-deer, their-deer(?)).
4. **U48 · i · style.** xu na vi rib is "sensed it (?)" in the note and `l`; `i` had "become aware of it" with no mark. Now "become aware (?) of it".
5. **U54 · l, i · minor.** The note gives muzmul 'fine' (?), and the drafter's guess list has it, but neither `l` ("fine rain") nor `i` ("a fine drizzle") marked it. Now "fine(?) rain" and "a fine (?) drizzle".
6. **U62 · l · style.** xux tah: the note calls it doubtful and `i` has "came out (?)"; `l` had no mark. Now "it-became(?) (tah)".
7. **U63 · l · style.** vchaquic: the note calls it a guess and `i` has "defeat (?)"; `l` had "its-defeat". Now "its-defeat(?)".

### Gloss: changes (entry · severity · what was wrong · what was done)
8. **quechaah · major.** "they seek out, they search for; ke- 'they' + chaaj, the verb of seeking". The unit (and Brasseur, 'ce dont ils se nourrissaient') has 'their food': c- + echa 'food' + -ah. Rewritten.
9. **catonic · minor.** k'atonik, against the unit's katonik (pass-1 change 1), and Brasseur given as "qatonic". Now katonik by the letters, with his gatonic as another word.
10. **naquitah · minor.** nakitaj, against the unit's naqitaj (pass-1 change 8), and an invented "nak + -itaj". Now naqitaj, naqui 'what' + tah, with Brasseur Nakitah.
11. **xquelecah · minor.** xkeleq'aj, against the unit's xkelekaj (pass-1 change 11); "ke- 'they' … -aj, transitive". Now xkelekaj, qu- 'they' + elec + -ah, with Brasseur's z and the reason for the letters.
12. **ꜫihila · minor.** "day-keeping, the keeping of days; q'ij + -il + -a". The unit has 002's iꜫihila 'honour', Brasseur 'saluer'. Rewritten.
13. **ivachbil · minor.** "wachb'il 'companion' (wach 'face, fellow' + -b'il)", an invented derivation. Now iw- (written iv) + achb'il, as cachbil.
14. **ralahobizah · minor.** "let us fall into a snare" pinned the line's 'let us' and did not give the -izah the unit names. Now "make fall into a snare", the causative -izah, Brasseur quoted.
15. **xnam · minor.** Modern "tzikin" for ꜯiquin (tz'ikin), and "feminine prefix" stated as fact. Now the unit's "the x- that begins women's names", Brasseur's 'les femelles', inferred.
16. **vmucu · minor.** "mukuj 'look'", a root not in the text or the glossary. Now mucu 'look', as in zolmucuh.
17. **cuqueh · minor.** "ku- 'their' + kej" (pass-1 change 3). Now c- + uqueh, uncertain, with qui cuqueh.
18. **caholal · minor.** "-al, plural/abstract ending"; the unit has 'youth, boyhood', abstract. Fixed, with the plain c and Brasseur Qaholal.
19. **camob · minor.** "perhaps kamb'al-type noun from kam 'take'": invented, and the 'take' verb is k'am. Now "perhaps from cam 'take, receive' (k'am)", Brasseur's 'reçue'.
20. **vcaah · minor.** "kaaj 'drinking' (?); aa marks the glottal". The unit says caah is not otherwise known and the second a is supralinear. Rewritten.
21. **biin · minor.** "with the double vowel of the glottal stop". The unit says only that it is written with two i. Fixed.
22. **beel · minor.** "with the double vowel of the glottal stop; b'e + -el" contradicted itself. Now b'e + -el.
23. **quixoquila · minor.** "-a (plural); the x written after k-": both invented. Now ixoqil + a final a as written, Brasseur qu'ixokila.
24. **chicovic · minor.** "chi + k'ow 'pass' + -ik". The unit: chi + icouic, the i shared. Fixed.
25. **roquibal · minor.** "ru roq'ib'al", a phrase not in the text. Now roquibal vtiu.
26. **vonon · minor.** "hornet". The unit: in vorom's place, Brasseur 'taons' for both. Now 'horsefly (?)'.
27. **chaconizah · minor.** "chi + chakon- + -isaj, causative-like" put chi into the word. Now chacon + -izah, Brasseur's note quoted.
28. **houic · minor.** "has done it": that is the whole phrase Balam mix houic. Now "not understood".
29. **vacan · minor.** "my/its foot; w- + aqan". 'my' is not in the text. Now the irregular v- 'its' (pass-1 change 14).
30. **vtaquexic · minor.** "taq 'send' + -ex + -ik", invented. Now taqueh 'follow' + -x + -ic, as the unit.
31. **muzmul · minor.** "black rain, mud" (that is quecal hab and xocol). Now 'fine (of rain)' (?), Brasseur 'une petite pluie froide'.
32. **biynic · minor.** "with double vowel". It is written with y. Fixed.
33. **atin · minor.** "root at- + -in", invented. Now 'bathe', as catinic.
34.–49. **style:** cohbal (the root written "coj", neither MS coh nor modern koj; now koj); ꜫaꜫanih ("verb of becoming" dropped, Brasseur quoted); torob (now cites tolob of ral quim, ral tolob); chahih ("chaj + -ij, verb of care" → the modern chajij, compare chah); ꜫexvach (now cites vꜫexvach); ꜩucuxic ("ru tzukuxik" → v ꜩucuxic, qui ꜩucuxic); lacaben (pinned "in the house by day" → general, Brasseur lagaben); cuchun (adds cuch + -un, as the unit); coquibeh and coquebeh (pinned "of the coyote, the fox" dropped); maih (adds the maihah letters and Brasseur); ꜩiꜩa (adds ꜩiza and the doubtful first letter); cachihilal ("achij 'man' + -ilal" → from achi, the a shared); yaon ("(?) gift, offering" → (inferred) ya + -on, as the unit); cocotah (adds c'okotah and xcocotah); vchaquic (now cites chaquic, Brasseur).
50. **cul (broadening) · minor.** "set, placed; in the offering set before the gods". In U23 it is the deer (deerskins) set on the mountain, Brasseur 'colloqués'. Fixed.
51. **ꜩucuh (broadening) · minor.** "verb, house ca ꜩucuh 'our feeder, our provider'" mixed the house noun with the new verb. Now "feed, provide for; a verb, in que ca ꜩucuh 'they feed them'", Brasseur 'alimentent'.
52. **tala (broadening) · minor.** "in ꜭo tala": no such phrase. Now "opening a question (Tala ꜭo vi …)", Brasseur 'Où donc'.
53. **catoh, hec (broadenings) · style.** catoh's new reading now gives cat + -oh and "(inferred)"; hec's named "U64". Both made general.
54. **quila (new broadening) · minor.** 'they see him', k- + il + -a.
55. **coc (new broadening) · minor.** 'enters', k- + ok.
56. **noh (new broadening) · minor.** the unknown noh of rachac noh, after Brasseur's note.
57. **xbe (new broadening) · minor.** '(they) went', the e not written.
58. **xcanah (new broadening) · minor.** 'shall be left' after ma habi … ta.

### Findings refused
1. **U12 i "let the hair of the deer be left to us".** 'to us' is not in the K'iche'. Kept: it is Brasseur's 'laissez-nous la laine de ces cerfs', and `l` has the plain words.
2. **covil "kow 'hard, strong' + -il".** The root is not in the unit or the published glossary. Kept: kow 'strong' is the modern dictionary word, a meaning and not a rendering, and kowil is certain as 'strength' (Brasseur 'la force').
3. **yia "a plant burned as incense".** Brasseur says 'anis sauvage' and his note 'une herbe'. Kept: not wrong, and the entry names pericón.
4. **U38 `l` "Who(?)", `i` "Who" with no mark.** Kept: the doubt in `i` sits on 'answer (?)', and the gloss now marks naquitah (?).
5. **U58 `l` "it-was-freed" without (?), `i` "kept safe (?)".** Kept: `l` is the published sense of xcolo, and `i`'s mark covers the inference.
6. **More broadenings for chique 'among us', al 'young', ꜭaholab 'youths', xiquin 'edge', naht 'late'.** Not needed; each published sense covers the use.
7. **racan rakan (pass-1 refusal 1).** Not reopened; it stays for QUESTIONS.md.

### For QUESTIONS.md
Nothing new beyond pass 1's three items (the log's i0096 line numbers and the blot under ri; the log's claim of Brasseur's cuatrillo in uqueh; racan rakan against cacan kaqan and vacan waqan).

### Counts (pass 2)
- units: minor 2 (changes 2, 5), style 5 (changes 1, 3, 4, 6, 7); no `t`, mt or about changed
- gloss: major 1 (change 8), minor 33 (changes 9–33, 50–52, 54–58), style 18 (the 16 entries of 34–49, and catoh and hec in 53); 52 changes in all: 42 of 68 novel entries rewritten, 5 broadenings corrected or tidied, 5 broadenings added (18 in all)
- refused: 7
