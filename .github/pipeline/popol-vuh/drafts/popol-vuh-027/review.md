# popol-vuh-027: review

## Pass 1

I read conventions.md (including "The modern-letters toggle" and the house renderings table), runbook.md (Reviewer), the Run 3 RUNBOOK §2 "Reviewer", packet.md (the pinned text and the establishment log), drafter-notes.md, groups.py, units.json (38 units), and 026's review.md as the model. I compared against the published 001–026 by script: every mt against every published mt of the same form (case ignored), and the t / l / i / n of every form a note cites. I read popol-vuh-glossary.json where a sense or a toggle was in question (nicvachinel, cacchequeleb). I read Brasseur 1861 (OCR lines 29364–29760: the end of his chapter 5, all of chapter 6, with his notes) for meaning and to check every quotation of him in the notes. I did not need the page images. No modern translation was opened or recalled. gloss.json, which the glosser is writing, was neither read nor touched.

I made the edits with one script: `json.load`, exact substring replacements each asserted unique, `json.dump(ensure_ascii=False, indent=1)`. The script asserted that no `t` changed and that every mt still has exactly as many entries as WORD_RE finds tokens. No mt entry was changed. units_src.py has not been updated to match.

### Checks run
- **mt.** One form differs from all its published values, the one the drafter names: xuꜩonoh xutz'onoj (U20; published xutzonoj in 008.58, 012.39, 020.26). It stands for this part (ruling 1). Where a form has more than one published value, each choice fits its sense:
  - ca is qa 'we/our' in U5 (chi ca ꜩonoh, ca vach), U6, U7 (chi ca tocobah), U8, U10, U11, U16, and ka 'ongoing' in U3, U7 (the supralinear ca), U9, U14, U15, U27, U38.
  - cah is qaj 'we want' in U9 (as 021, 022) and kaj 'they want' in U13 (as 006's xcah 'they wanted' and 014). chique is chiqe 'to us' in U7 and chike 'to them' in U15; cochoch qochoch (U6, U30, as 010.34); quil qil 'we see' (U30, U36) and kil 'they see' (U37).
  - xe is xe' 'under' only in Tohil's couplet (U13, U15), as 016's xe che, xe caam; chi is chi' only in qui chi 'their mouth' (U4); cam k'am 'take' (U17, U27) and vcamic uk'amik 'taking' (U23, as 015 and 025, not 006/007's ukamik 'death'); xoc xok 'entered' and xoq' 'wept' (U35, as 017.30); Ha Ja 'house'; cuꜭ kuk'; quib kib'; cu k'u.

  I checked the 75 novel tokens by hand against the letter rule. Restorations are confined to certain words or follow a published form: q'eqal (black; the drafter is right that modern q'eq has a plain final q, against the log's q'eq'al); amaq'el; Ik'oq'ij (house, 025); ch'umil; uk'ama, k'amowan, k'amowab'al (k'am, 026's xuk'amo); ik'o, xk'o (ik'ow, k'o); Sotz'ila (house sotz'); tenaq (published petenaq). Kaqchikeleb' for Caꜫchequeleb is the known name as 025 and 026 give it (refused 2). Everything else is respelled letter for letter, including the doubtful luklutik, chakchot, ukatat, maj, tukok, xukula, kaluj, tikal, chokob'ej, kiyaluj, xrelekaj, liblotik, tuxik, tijowoq, xnikwachixik, wataj, menajik, jalow, xyokotaj, ukomajil, b'okotaj, taja, tzisa, chuk, kajb'oq, xkokotaj, saqirisai, xukanajib'ej.
- **README 5b.** None taken into the text. The tulan zu va spelling is in U24's note.
- **Establishment log.** I checked every item by script and by hand against its unit's note. All are present, as the drafter's list says, including the struck word and supralinear la cu / ca (U7), the struck ri amac (U9), the two blots and the caret-like mark (U15), the struck word after relebal ꜫih (U38), Ximénez's indent (U5) and our paragraphs. The missing image 0086 is not a reading of this part's text (the part ends on 0085; the page join falls in 028), so no note needs it.
- **Brasseur quotations.** I checked every one against the OCR and his French. All hold except one: U20's "(Brasseur Cakchequeleb … Gagchequeleb)" implies he reads the fire-pun here, but his text here has Cakchequeleb (`ri Cakchequeleb`), and Gagchequeleb is in his next chapter (`Ta x-binaah chi curi Cakchequeleb : Gagchequeleb`, the start of 028) (change 6). U20's "concludes" overstated his 'Ceci ferait croire' (change 7). The rest hold: utzin, gekal, 'la pluie … qui se gelait', 'non comptable (était) le froid', 'se rencontrèrent', 'tremblottantes', qo-vi, u gatat, 'le déchirement de leurs cœurs', 'leurs bouches et leurs regards étaient remplis de tristesse', c'ulic, 'à la dérobée', Tn, 'Y a-t-il eu donc et s'est-il trouvé', k'ochoch, Nakila cu ch'y cu yao, 'Que nous donnerez-vous donc', 'de l'argent', ca k'ah, 'Tout à l'heure nous le demanderons', 'Les tribus dirent à leur tour : C'est bien', c'ah, 'voudront-elles s'unir (à moi)', 'ceinture', 'aisselle', 'poitrine', 'au couteau des sacrifices', Ma ca r'ahon, galuch, 'qu'elles m'embrassent' and his note on the children, Qu'y cha, 'Dites-leur', tiqal, 'peu-à-peu', bih, 'en entendant', 'Elles ne tardèrent pas longtemps', qam, r'elezah, 'déroba', the Zotzil / Tzinacantan note and the 'amphibologique' note on the symbol, 'tout doucement', uqama, chakic, 'ne se donnèrent pas pour vaincus', 'pour être ouvert', x-qotix, 'dans toute son horreur', tihou-oc, 'tenté', 'énigmatiquement proposée', 'leur mort d'épouvante et de majesté' and his note on gagal tepeual, petenak, va-tah, 'de ne point manger', meuahic, 'jeûne perpétuel', 's'alternaient', 'étoile brillante du matin', amagel, qohe, 'où l'on écrasa', x-yogotah, 'mit sous le joug', 'le sang, la vie, la poitrine et l'aisselle', Нола chr Tulan, 'aussitôt', 's'arrachèrent de là', k'il, koh tiqe-vi, 'où nous la planterons', 'avant toute chose', ch'y taha, 'arrangez', tziza, 'piquez', 'vos coudes', qahb-oc, 'offrez le sacrifice (de votre sang)', qamouabal, 'devant Dieu', x-og, 'leurs cœurs gémirent', x-c'ogotah, zakirizay as one word, 'on laissa (du monde) en chemin', 'endormis', 'leur espérance était la même', 'ce lieu qui est à une grande distance', and the end of his chapter 6.
- **Cross-references.** These hold: 020 ꜩaꜩ chi zacbocom and Maui ahilan teu; 026 zacboch, hab, teu, vꜩin, miquic, xubiyh, chirech, relic, canah, xa ho, hunam, Ma qui coh quix, xucamo; 003 / 022 culu, rico, and 022's maui xuculu, ma pu xurico; 006 tocobah; 018 qui vah; 005 ta cul; 008 Naquipa, culuba; 015 toloc 'trunk'; 018 hu; 025 chob, zelavachin, Iꜭoꜫih, Raxa Nanavac, chalaxic; 022 xcotix vloc vꜭux, xpuz; 015 / 025 vcamic 'taking'; 005 ꜫaꜫal; 023 xchatah; 009 cahauarem; 001 vticaribal, petenac; 019 tique; 009 / 014 ahbix; 017 xoc 'cried'; 005 nimarizai; 012 yacatah; 018 the tag rule. Imprecise: U5 "as the published culic" (010's culic was not understood), U28 "etamabal is new" (009 and 024 have quetamabal) and "acabal … as in 015, 019 and 025" (015 and 019 have acab; acabal is 003 and 009's), U33 Cabauil "as a name" after 001 (001 renders it 'the god'). Changes 2, 11, 12, 13.
- **Grammatical labels.** I checked every label against its form. Wrong: U15 xqui tunic glossed as a future, with x- completive (change 5); U23 "nic-" as a prefix, where nicvach is the root of the published nicvachinel 'diviners' (change 8); U24 "pe + -tenac", where the root is pet (xe petic) and the perfect ending -enac (change 9); U37 quil as "qui- 'they'", where it is k- before a vowel + il (change 14). The rest hold: x- completive; ca- ongoing; xchi- future; chi optative; xe- / qui- pairs; c- / q- before a vowel (culic, cah, cochoch, quil, cul, cuꜭ); ergative r- / v- / xu-; xix 'you (pl.)'; passives xe vꜭhax, xcotix, xpuz, xchacatah; -ibal / -abal (vvachibal, etamabal, camovabal, relebal); -om (eleꜫom); -ou (halou); -iza causative (zaquirizai); -ibeh (xucanahibeh); the negative frames mana … tah and maha chi.
- **l word by word, and l ↔ i.** I checked every unit. U2's l had 'frozen' where i and the note have the noun 'ice' (change 1). U6's i "Was it not so" did not render xucula (change 3). U24's i added "the custom", Brasseur's bracketed (l'usage) (change 10). U33's 'God' (change 13). The rest match.
- **Couplets.** All are kept in `i`: que luclutic, que chacchot (U3); chi qui mah qui chi, chi qui mah qui vach (U4); xucula / xurico, xa hun cochoch / xa pu hun ca huyubal, ꜯaquic / bitic (U6); xe qui toloc, xe pu qui mezquel (U13, U15) and vxe vtoloc, vxe vmezquel (U21), chu toloc, chu mezquel (U22); chi tunic / chi ca caluh, chocobeh / culuba (U16); ꜫaꜫal tepeval (U23); zelavachin / ilavachin (U24); xchatah / xiocotah, nima amac / chuti amac, ꜫaꜫal / cahauarem (U27); queꜫumal / acabal (U28); vhutic i xiquin / ꜩiza i chuc (U32); xoc / xoc (U35).
- **House renderings.** Kept throughout: amac 'the nations'; teu 'the cold'; zacboch 'hail'; Vꜩ bala 'Very well', plain Vꜩ 'Good' (U8, U17); chacatah 'brought low'; puz 'sacrifice'; ꜫaꜫ 'fire'; relebal ꜫih 'the east'; queꜫum, aꜫab 'the darkness, the night'; nima amac, chuti amac; Acaroc 'Alas!'; zelavachin 'waiting and watching (?)'; Iꜭoꜫih Ik'oq'ih (not 'morning star' as a name); camouan 'give thanks'; Tulan Zuiva, Tohil and the four names with their mt; Caꜫchequeleb 'the Cacchiqueleb'; Zoꜩi Ha's sotz'; xe che's 'beneath'.
- **Remembered English.** None found. "This is not our home; let us go and see where we shall be planted", "Alas! Not here shall we see the dawn" and "Have pity on us, then!" are each built from the K'iche' and agree with l.

### Changes (unit · field · severity · what was wrong · what was done)
1. **U2 · l · style.** zacbocom was "frozen(?)" in l, an adjective, where i and the note have the noun 'ice' (020's l keeps the word as a noun). Changed to "ice(?)".
2. **U5 · n · style.** culic was "as the published culic", but 010's culic (xa et culic) was left not understood. The note now says so and marks the reading here inferred.
3. **U6 · i · style.** "Was it not so, was it not found (?)" did not render xucula 'it met' (l "Not it-met(?)"), and the (?) sat on one half of the couplet only. Changed to "Was it not met with (?), was it not found (?)".
4. **U9 · n · style.** The struck ri amac was explained as fact ("because Ximénez had begun to write the wrong speakers"). Now "perhaps because".
5. **U15 · l, n · minor.** xqui tunic was glossed as a future ("they-shall-join", "'they will be joined'"), but the form has x- completive. l is now "they-were-joined"; the note gives x- + qui- + tunic, 'it is not now that they are joined', and Brasseur's 'ce n'est pas actuellement (que se fera) leur union' for the English's sense. i stands.
6. **U20 · n · minor.** "(Brasseur Cakchequeleb … Gagchequeleb)" made him read the fire-pun here. His text here has ri Cakchequeleb; Gagchequeleb is in the next chapter's passage (028). Corrected.
7. **U20 · n · style.** "Brasseur's note concludes" for his 'Ceci ferait croire'. Now "says this would suggest ('ferait croire')".
8. **U23 · n · minor.** xnicvachixic was analysed "x- + nic- + vach + -ix + -ic", with an unknown prefix nic-. nicvach is the root of the published nicvachinel 'diviners' (002, 009, 021; built on vach, uncertain). The note now says so, 'it was divined, set forth (?)', which suits Brasseur's 'énigmatiquement proposée'.
9. **U24 · n · minor.** petenac was "pe 'come' + -tenac, the ending of a perfect". The root is pet (xe petic, U35) and the perfect ending -enac, as 001's petenac. Corrected, with 001 cited.
10. **U24 · i · style.** "came the custom that they did not eat" put Brasseur's bracketed (l'usage) into the English; the line has no such word (l "There come (-tenac) there Tulan Zuiva not then they eat"). Changed to "It came from there, from Tulan Zuiva, that they did not eat;".
11. **U28 · n · style.** "etamabal is new": the form is new, but the word is 009's and 024's quetamabal 'their knowledge'. Cited.
12. **U28 · n · style.** "acabal … plain c, as in 015, 019 and 025": 015 and 019 have acab, and 025 has neither; acabal is 003's and 009's. Corrected.
13. **U33 · l, i, n · minor.** Cabauil was "God", after Brasseur's 'Dieu' and "001's use as a name". 001.25's capitalised Cabauil is 'the god', and every other published cabauil is 'god' / 'the god'. See ruling 3. l "before-it god", i "before the god", and the note cites the precedents and keeps Brasseur's 'devant Dieu' as his.
14. **U37 · n · minor.** chi quil 'they see' was "here qui- 'they'". The word is k- 'they' before a vowel (written qu before i) + il, as U30's q- 'we' + il. Corrected.

### Findings refused
1. **xuꜩonoh → xutz'onoj (U20).** Kept. See ruling 1.
2. **Caꜫchequeleb → Kaqchikeleb' (U18)**, though the hand has the tresillo (letter for letter Kaq'chekeleb'). Kept. It is the certain name of a people, and 025 and 026 give it Kaqchikeleb' from other spellings. A letter-for-letter toggle would make three spellings of one people; the toggle of Ꜫaꜫchequeleb (U20) keeps the play, and the note explains it.
3. **The speaker of Xa ta ba chi ca ꜩonoh (U10).** Kept as the pinned text has it. See ruling 2.
4. **Icoꜫih → Ik'oq'ij (U25, U26)** over a plain c. Kept. The name is certain, and it is 025's Iꜭoꜫih (house). The note says the hand differs.
5. **quecal → q'eqal (U2)**, against the log's suggested q'eq'al. Kept. The drafter is right: modern q'eq has a plain final q.
6. **U23 vcamic 'the taking'** against Brasseur's 'leur mort'. Kept. It is 015's and 025's vcamic 'taking', and U27 says xqui cam vi qui ꜫaꜫal, 'they received their glory', of the same thing. Brasseur's reading is in the note.
7. **U13 note "cut out under the ribs and the arm".** Kept. It describes the sacrifice, not the word toloc, and l and i keep 'girdle (?)'.
8. **U26 i "their faces were always turned"** ('turned' is Brasseur's bracket). Kept. English needs a verb for co vi qui vach 'their face was there', and it adds no new idea, unlike U24's 'custom'.
9. **U12 "O Tohil"** for at Tohil. Kept. It is a plain vocative, not archaic for its own sake.
10. **U17 "Good, and quickly"** for Vꜩ, xa huzu. Kept. It is close enough to 'good, only quickly' (Brasseur 'C'est bien, vite').
11. **U5 tucoc left out of i.** Kept. It is not understood, and l shows it.
12. **U18 Brasseur's Zotzil note** paraphrased as "a Cacchiquel lineage that he traces to Tzinacantan". Kept. It is a fair short form of 'maison de Zotzil … sortie de Tzinacantan … qui fonda le royaume … des Cakchiquels', and it is attributed to him.

### Drafter's open questions: rulings
1. **xuꜩonoh → xutz'onoj.** **Keep xutz'onoj, for this part only.** The verb is certain ('ask for'), and within this part the same verb is tz'onoj four times (U5, U10, U11, U12), as in 016, 017, 020, 025 and 026 (ꜩonoh, ꜩonox, ꜩonoy, ꜩononic). A reader toggling U20 should see the same verb as U12. The published xutzonoj (008, 012, 020) and the tzonox / tzonoxik / tzonob'ex of 021–023 are the outliers, and the split is already recorded in QUESTIONS.md (020, item 5: "008 should be brought in line later"). The published parts are not edited here. **For the owner:** one pass over 008.58, 012.39, 020.26 (xuꜩonoh) and 021.4, 021.7, 021.25, 022.3, 023.36 to give tz' throughout.
2. **The speaker of Xa ta ba chi ca ꜩonoh (U10).** **The pinned text stands, and the note gives both readings, as it now does.** The pinned punctuation follows the house tag rule (018: Ximénez's tags close the speech before them). On it, U10 is the nations' and U11 the four's, and l, i and the note follow that consistently. Brasseur's division (Xa ta ba … to the four, 'Tout à l'heure nous le demanderons'; xeꜭha chicut ri amac introducing the nations' Vꜩ bala) is given in full, with the reason it is attractive (the four do then ask Tohil). It is the stronger reading in sense, but it needs a tag that introduces what follows, which Ximénez does not do elsewhere. **For the owner,** if the establishment is reopened: the alternative would move the closing mark after ꜩonoh to end the four's words and open “Vꜩ bala.” as the nations'. The drafter's alternative `i` is in drafter-notes.md.
3. **Cabauil: 'the god'.** 001.25 prints the capitalised Cabauil and renders it 'the god', and 023, 025, 026 all give cabauil as 'god' / 'the god'. 'God' in English brings in the Christian God, which is Brasseur's 'Dieu' and Ximénez's world, not the line's. Changed (change 13). The capital in `t` is the establisher's and stays.
4. **The doubtful U5–U7 words.** Agreed as drafted, with one change. tucoc: printed as written, left untranslated in i, tucoc(?) in l, toggle tukok. xucula, xurico: read as 022's couplet, marked (?), with Brasseur's sense; U6's i now renders both verbs (change 3). la cu above the struck word and the supralinear ca (U7): printed in place, mt ka, the note calls the ca doubtful and gives Brasseur's cu. eleꜫom 'stealthily (?)' and qui left as a particle: agreed.
5. **The seven proposed house renderings.** I endorse all seven, with these amendments:
   - xe qui toloc, xe pu qui mezquel: as proposed.
   - tunic; caluh: as proposed. The note on U15's xqui tunic is now completive (change 5).
   - ꜫaꜫal tepeval; ꜫaꜫal cahauarem: as proposed; add "vcamic ꜫaꜫal tepeval 'the taking of glory and majesty' (not Brasseur's 'death')".
   - Zoꜩila Ha; Ꜫaꜫchequeleb; Icoꜫih, Raxa Icoꜫih; camovabal: as proposed.
   - Add **Cabauil (capitalised, 027)** · god · the god (as 001.25) · God.

For the glosser:
- xnicvachixic is built on nicvach (nicvachinel 'diviner'), not a prefix nic-.
- petenac / pe tenac: pet 'come' + -enac.
- xqui tunic in U15 is completive.
- Cabauil here is 'the god'.
- Brasseur reads Cakchequeleb at U20; Gagchequeleb is his spelling in 028.

### Counts (pass 1)
- major: 0
- minor: 6 (changes 5, 6, 8, 9, 13, 14)
- style: 8 (changes 1, 2, 3, 4, 7, 10, 11, 12)
- total changes: 14 (17 field edits; no `t` and no `mt` changed)
- refused: 12
- for the owner: the tz'onoj split in 008, 012 and 020–023 (ruling 1); the U10 quotation marks if the establishment is reopened (ruling 2).

## Pass 2

I re-read all 38 units fresh after pass 1's 17 field edits: K'iche' against `l` word by word, `l` against `i`, every note's labels against the forms, the couplets, and every mt (no `mt` was changed in pass 1). I checked all 62 entries of gloss.json and its 2 `__broaden__` entries against the units, the pass-1 rulings, novel-forms.json, known-forms.json and popol-vuh-glossary.json, by script and by hand. For each of the 185 known forms I read the published entry against this part's use, and compared its modern forms with this part's mt by script. I read Brasseur 1861 (OCR l. 29364–29760) again only to verify the quotations in the gloss. No modern translation was opened or recalled.

I made the edits with one script: `json.load`, exact replacements each asserted unique (some gloss entries rewritten whole), `json.dump(ensure_ascii=False, indent=1)`. The script asserted that:
- no `t` and no `mt` changed;
- every mt still has as many entries as WORD_RE finds tokens;
- the gloss keys are exactly novel-forms.json's 62 plus `__broaden__`;
- every novel entry's modern form is an mt of that token (case ignored);
- every broadening begins with the published entry copied whole plus " · ", and its new modern form is an mt of the token here;
- after the broadenings, every mt of every known form is a modern form in its (published or broadened) entry.

### Checks run
- **Units after pass 1.** The edits read cleanly in context: U2 'ice', U6 'met with (?)', U15 completive, U20 Cakchequeleb, U23 nicvach, U24 pet + -enac and the dropped 'custom', U33 'the god', U37 k- + il. One leftover: U23's `i` still had "devised", where pass 1's note now reads 'divined, set forth (?)' after Brasseur's 'énigmatiquement proposée' (units change 1). Nothing else was found.
- **Gloss: modern forms.** All 62 novel entries agree with the mt. One known form's mt is in no published modern form: xuꜩonoh xutz'onoj (U20) against xutzonoj (ruling 1). Broadened (gloss change 22).
- **Gloss: pass-1 rulings carried in.** nicvach root: not carried (xnicvachixic had a prefix nik-, change 1). pet + -enac: not carried (tenac, change 2). Completive xqui tunic: now in tunic's entry (change 10). Cabauil 'the god': the published cabauil 'god, deity' covers it, so no broadening. Brasseur's Cakchequeleb at U20: now in ꜫaꜫchequeleb's entry (change 5). xutz'onoj: change 22.
- **Brasseur quotations in the gloss.** These hold: 'tremblottantes', 'déchirement', 'tristesse', 'à la dérobée', 'aisselle', 'qu'elles m'embrassent', 'peu-à-peu', 'ne tardèrent pas', 'tout doucement', 'ceinture', 'pour être ouvert', 'tenté', 'énigmatiquement proposée', 'jeûne perpétuel', 'mit sous le joug', 'la vie', 's'arrachèrent', 'arrangez', 'piquez', 'coudes', 'offrez le sacrifice', 'où l'on écrasa'. Wrong: chocobeh's 'en écoutant' (his text has 'en entendant', change 3).
- **The two glosser broadenings.** The prefixes of toloc and xchatah are the published entries, copied whole. The new readings agree with the units. xchatah's example dropped a vi (change 18).

### Units: changes (unit · field · severity · what was wrong · what was done)
1. **U23 · i · minor.** "when Tohil devised it (?)" was left over from before pass 1's change 8. The note now reads xnicvachixic as 'it was divined, set forth (?)' and says that the English follows Brasseur's 'énigmatiquement proposée'. "Devised" is neither. Changed to "when Tohil set it forth (?)". `l` keeps "it-was-nicvachix(?)".

### Units: findings refused
1. **Placeholders in `l` beside guesses in `i`** (U4 its-catat(?) / 'anguish (?)', U23 nicvachix(?), U27 chatah(?), yokotah(?), comahil(?)). Kept. The drafter does this throughout for words that are not understood: `l` shows that the word is unknown, and `i` and the note give Brasseur's guess as a guess.
2. **U15 i "not now will they be joined"** against `l` "they-were-joined". Kept, as pass 1 found. The note gives the completive and Brasseur's sense for the English.

### Gloss: changes (key · severity · what was wrong · what was done)
1. **xnicvachixic · minor.** The morphology was "x- + nik- + wach + -ix + -ik", with an invented prefix. This is the pass-1 error (change 8). It now reads "x- completive + nikwach, the root of nikwachinel 'diviner' (built on wach; uncertain), + -ix passive + -ik", with the sense 'was divined, set forth' to match U23.
2. **tenac · minor.** It read "the ending of a perfect after pe 'come'". The ruling is pet + -enac, and tenac is only the second half of the divided petenac. It now says so, with Brasseur's petenak.
3. **chocobeh · minor.** It quoted Brasseur as 'en écoutant'. His text has 'en entendant' (U16's note quotes it correctly). Corrected.
4. **caꜫchequeleb · minor.** It said "name of a people, kept as written", against the toggle Kaqchikeleb' (pass 1, refused 2). It now follows the published cacchequeleb: "the Kaqchikel people; with plural -eb', written with ca + the tresillo (Brasseur Cakchequeleb); given as 025's Cacchiqueleb".
5. **ꜫaꜫchequeleb · style.** The entry said nothing on Brasseur. It now says he prints Cakchequeleb here and does not mark the play. The meaning is "the Kaqchikel people", in the published form.
6. **ico · minor.** The morphology was "ik'ow 'pass' without -ik", but ico lacks the w of ik'ow, not an -ik. It now reads "written without its w where more words follow in the clause (… xe icouic at the clause's end)", as U19's note.
7. **taha · minor.** The grammar was misnamed "imperative". It is chi + the verb, the optative, used as a command (U32 l "(chi) make-ready(?)"). Corrected.
8. **ꜩiza · minor.** The same "imperative" error. Corrected, and the line-bound remark "the first letter is doubtful" is now "doubtful reading", with Brasseur's tziza.
9. **zaquirizai · minor.** The morphology was "-is causative + -ai", against U36's note (-iza causative + -i). It is now "-isa causative + -i, the -isai of nimarisai".
10. **tunic · style.** The example "chi cah qui tunic 'they will want to be joined'" dropped the Ma of the question. It is now "ma chi cah qui tunic 'will they not want to be joined'", and the completive mana camic tah xqui tunic is added (pass-1 ruling).
11. **xucula · minor.** The entry read "(?) there was a meeting … kul 'meet' + -a", with a suffix -a. U6's note has culu 'meet' with a for its last u, and its l and i have 'it met (?)' and 'was it not met with (?)'. Rewritten to match.
12. **tihouoc · style.** "the letters are cramped in the hand" was bound to the line. It is now "doubtful reading".
13. **ꜭhumil · style.** "plain ch elsewhere in the part" was bound to the part. It is now "where chumil and vchumilal have plain ch".
14. **zoꜩila · style.** "the house Zotzila Ja" mixed English and modern spelling. It is now "sotz' 'bat' + -il + -a, as Sotz'i Ja; name of a house".
15. **cahboc · style.** "offer, give up" lost what is offered (U33 'offer your blood (?)'). It is now "offer (one's blood) in sacrifice", with Brasseur's qahb-oc and his full phrase.
16. **rilic · style.** "r- 'it'" is now "r- 'its'", the ergative/possessive the entry itself translates ('its seeing').
17. **hunelic · style.** The morphology "jun + -el + -ik" was the glosser's own and is not in the notes. It is now "perhaps".
18. **xchatah (broaden) · style.** The example misquoted the line (xchatah vi xiocotah nima amac). It now reads "xavi chila xchatah vi, xiocotah vi nima amac".
19. **culic (new broaden) · minor.** The published entry has "not understood". U5 reads culic as 'their coming' (inferred, pass 1 change 2). Added: "kulik — (inferred) their coming; k- 'their' (before a vowel) + ul 'arrive here' + -ik …".
20. **tique (new broaden) · minor.** The published entry is 019's 'full, heaped (?)'. U30's coh tique vi is 'where we shall be planted', taken with tik 'plant' (utikarib'al) after Brasseur. The glosser left it out, though the drafter listed it. Added, inferred.
21. **camic (new broaden) · minor.** The published entry has only 'died, dying'. U15's mana camic tah is 'not now'. Added: "kamik — now; the adverb of wakamik … not 'died'".
22. **xuꜩonoh (new broaden) · minor.** The published modern form xutzonoj is not this part's mt, xutz'onoj (ruling 1). Added: "xutz'onoj — he asked for it; … with the tz' of ꜩonoh". **For the owner:** when 008.58, 012.39 and 020.26 are brought to tz' (ruling 1), the entry should become the tz' segment alone.

### Gloss: findings refused
1. **cabauil** not broadened. The published 'god, deity' covers U33's 'the god' (ruling 3), and the capital is the text's.
2. **quin** (U14, 'me' as the object) not broadened. The published "kin — I; k- + in" is the same absolutive in.
3. **vbic, vxe, xurico, rah, cha, ca, qui, la, vah, chique, cah, chi, cochoch, quil, vcamic, ꜫaꜫal, xoc, culuba, culu, cul, co, ꜭohe, chirech, xcotix, xchacatah, canoc, huzu, coh** not broadened. The published entries already cover this part's use: vbic 'thither'; vxe' 'its foot, base'; xuriqo 'he found it' (no doer); raj 'want'; cha the quotative; ka the unclear particle; ki the particle in questions; la the unexplained particle; waj 'you (pl.) want'; chiqe / chike; qaj / kaj; chi' 'mouth'; qochoch; qil / kil; uk'amik 'taking'; q'aq'al 'glory'; xoq' 'cried'; kulub'a 'receive'; kulu 'meet'; kul 'it comes'; k'o; k'oje; chirech 'to him'; xkotix 'was cut out'; xchakataj; kanoq; jusuk; koj 'we (shall)'.
4. **icoꜫih "the morning star"** in the meaning. Kept. The house rule avoids 'morning star' as the name in `i`, and the published iꜭoꜫih entry glosses it the same way.
5. **vatah "(inferred) to eat"** with taj inside the form. Kept. The morphology says so, and it matches U24.
6. **"plain c in the manuscript" remarks** (quecal, caluh, vcama, camouan, amaquel, xco). Kept. They describe the form's own spelling, not one line.
7. **The other novel entries.** Kept. Each modern form agrees with the mt, the sense and doubt agree with `l`, `i` and the note, and the morphology holds.
8. **The published petenac** ("root pe 'come' + -enaq") against ruling pet + -enac. Not touched, since it is published. **For the owner:** correct it at the next glossary pass.

### Counts (pass 2)
- Units:
  - major: 0
  - minor: 1 (change 1)
  - style: 0
  - 1 field edit; no `t` or `mt` changed
- Gloss:
  - major: 0
  - minor: 13 (changes 1–4, 6–9, 11, 19–22)
  - style: 9 (changes 5, 10, 12–18)
  - 4 broadenings added (6 in all)
- Refused: 2 for the units, 8 for the gloss
- For the owner: the xuꜩonoh entry once ruling 1's published fix is made; the published petenac morphology.
