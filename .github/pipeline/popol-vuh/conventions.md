# K'iche', *Popol Vuh* — conventions (pilot, 2026-10-26)

First Mayan text in Lectorium. Zev chose the Ximénez manuscript over Brasseur's printed edition, and
manuscript letters with a modern-letters toggle (2026-10-26).

## Edition of record

**The manuscript itself**: Newberry Library, Ayer MS 1515, the only surviving copy of the K'iche'
text, in the hand of Fray Francisco Ximénez (Chichicastenango, c. 1701–03), K'iche' in the left
column, his Spanish in the right. Read from the Library of Congress / World Digital Library images
(`loc.gov/item/2021668226`, IIIF `service:gdc:gdcwdl:wd:l_:19:99:5:wdl_19995:ayer_ms_1515_vol_2_NNNN`;
the text starts at image 0009 = fol. 1r). No one owns the manuscript's text.

Second witness, for checking only: **Brasseur de Bourbourg, *Popol Vuh: le livre sacré* (Paris,
1861)**, archive.org `Ayer_F1465_P814_1861` (OCR in `_djvu.txt`). Brasseur respells the K'iche'
(q for k', g for q', k for q, hyphenated morphemes) and normalises; he is never the text. Later
editions (Schultze Jena 1944, Recinos, Edmonson, Tedlock, Christenson, Sam Colop) are in copyright and
are not consulted for wording.

## What the text looks like

- **Ximénez's spelling, kept**: c/qu for /k/ and often /q/; v for u and w (`vbi`, `vleu`, `vinac`);
  z for s; h for j; b for b'; double vowels for a glottal stop (`vbinaam`, `caam`, `cool`).
- **The colonial (Parra) letters** are printed with their Unicode forms: ꜩ (tz), ꜯ (tz'),
  ꜭ (k'), ꜭh (ch'), ꜫ (q'). In Ximénez's cursive the cuatrillo ꜭ looks like a g, the tresillo ꜫ like
  a 3/ɛ or a q, and the tz' is the tz ligature with a small comma. Where the hand is ambiguous,
  Brasseur's transliteration (his q = ꜭ, g = ꜫ) decided; Brasseur is unreliable as a text and was used only to choose between letters. tz' is printed only where the word is a
  known tz' word and the comma is consistent with the hand.
- **Unmarked ejectives stay unmarked**: Ximénez writes `calah` (q'alaj), `ramac` (ramaq'), `Quiche`
  (K'iche'). The text shows what he wrote; the modern toggle supplies the mark.
- **Word division, punctuation, capitals and quotation marks are ours.** Ximénez runs particles into
  words across line breaks and punctuates lightly. Capitals: sentence start and names (including the
  divine titles Vꜭux Cah, Vꜭux Vleu, Vꜭux Cho, Vꜭux Palo).
- **His corrections are taken in**: `xevi`, written above the line with a caret, is printed in place
  and the note says so.

## The modern-letters toggle (ꜩ→tz)

Each unit carries `mt`: one modern ALMG spelling per word token, in order. The reader shows `mt[wi]`
in place of each word when the toggle is on; tapping still looks up the manuscript form. Rules:
respell every letter (ꜩ→tz, ꜯ→tz', ꜭ→k', ꜭh→ch', ꜫ→q', v→u/w, z→s, h→j, b→b'); supply an
unmarked ejective or glottal stop **only where the word is certain** (K'iche', uk'u'x, q'equm,
aq'ab', ub'i', winaq, ja', che'); a word whose modern form is uncertain is respelled letter for
letter and nothing is restored. A conversion function would get k/q and the ejectives wrong, which is
why the data is per word.

## Sectioning

The manuscript's own divisions: Ximénez's paragraphs and his marginal numbers, and the capitalised
headings (ARE V XE OHER…, ARE V ꜨIHOXIC VAE). Parts are episodes, ids `popol-vuh-NNN`. The pilot is
fol. 1r–2v line 1: the preamble and the making of the earth, ending `…rutzinic vbanatahic cumal.`
just before the animals (`Ta xquinohih chic vchicopil huyub…`).

## Segmentation

Prose with a strong couplet structure. The tap-unit is the sentence, cut at Ximénez's full stop or
our full stop/semicolon; a long litany of names is cut at a syntactic joint (the pilot cuts the
creators' names after `qui bi,`). Couplets are never split across units. `p: true` follows
Ximénez's paragraphs and headings.

## The two English layers

- `l` follows K'iche' order and shows the morphology with hyphens where it carries meaning
  (`we-shall-write`, `its-planting-place`, `they-said`); possessive prefixes appear as `its-`/`their-`.
- `i` is real English, lightly elevated, never archaic for its own sake. **Couplets stay couplets**
  in `i` — the doubling is the poetry ("the Builder and the Shaper", "in the darkness, in the night").
- Names stay K'iche' in English (Hunahpu, Xpiyacoc, Xmucane, Tepeu, Q'ucumatz, Huracan); epithets are
  translated (Heart of Sky, Heart of Earth, Builder, Shaper, Bearer, Begetter, Thunderbolt).

## House renderings — fixed before drafting

| K'iche' (MS) | `l` | `i` | avoided |
|---|---|---|---|
| Ꜯacol, Bitol | Builder, Shaper | the Builder and (the) Shaper | Framer and Former, Maker and Modeler, Creator and Former |
| Alom, Ꜭaholom | Child-Bearer, Son-Begetter | the Mother of children and the Father of sons | Bearer and Begetter, She Who Bears / He Who Begets |
| Vꜭux Cah / Vꜭux Vleu | Heart of-Sky / Heart of-Earth | Heart of Sky / Heart of Earth | Heart of Heaven |
| Tepeu | Sovereign | Tepeu | — |
| Ꜫucumaꜩ | Quetzal-Serpent | Q'ucumatz | Sovereign Plumed Serpent, Gucumatz |
| Caculha | Thunderbolt | Thunderbolt | Lightning (for the name) |
| Chipi Caculha / Raxa Caculha | Youngest Thunderbolt / Green Thunderbolt | same | Newborn, Sudden |
| oher ꜩih | old word | the ancient word | — |
| Popo Vuh | Council Book | the Popol Vuh | — |
| ilbal | seeing-instrument | the means of seeing | — |
| queꜫum, aꜫab | darkness, night | the darkness, the night | — |
| zaquil | white / light | the clear light | — |
| ꜭazlem, vinaquirem | life, creation | life, all that is made | — |
| Iyom, Mamom | Midwife, Grandfather | the Midwife, the Grandfather | Grandmother of Day |
| Maꜩanel, Chuquenel | Keeper, Coverer | Keeper and Coverer | Protector, Shelterer |
| Ah Raxa Laꜫ / Ah Raxa Ꜩel | He-of Green Plate / He-of Green Bowl | He of the Green Plate / He of the Green Bowl | Lord of the Green Plate |
| chuꜭhaxic | it-is-said | as they are called / as it is said | — |
| naual | spirit-power | spirit power | genius, magic |
| queh, ꜯiquin | deer, bird | the deer and the birds | — |
| Ahꜯac, Ahbit | He-who-builds, He-who-shapes | the Builder and the Shaper (`l` keeps them apart from Ꜯacol, Bitol) | — |
| Ratit Ꜫih, Ratit Zac | Grandmother of-Day, Grandmother of-Light | Grandmother of the Day, Grandmother of the Light | — |
| ahꜫih | day-keeper | the day-keeper | — |
| vinac ꜯac, vinac bit | person built, person shaped | a person built, a person shaped | — |
| vvarabal, vyacalibal | its-sleeping-place, its-standing-place | its place to sleep, its place to rest | — |
| poy, aham che | effigy, carved wood | the effigies carved of wood | mannikins |
| ꜩite | tz'ite' | the tz'ite' (kept in K'iche') | coral tree (in `i`) |
| ahꜩite | he-of-tz'ite' | the one of the tz'ite' | — |
| ahꜫol | he-of-resin | He of the Resin | — |
| Ahtoltecat | He-of-Toltecat | the Toltec | — |
| Chiracan Xmucane | Chiracan Xmucane | Chiracan Xmucane (Chiracan untranslated, meaning unknown) | — |
| Xecotcovach, Camaloꜩ, Coꜩbalam, Tucumbalam | names kept | Xecotcovach, Camalotz, Cotzbalam, Tucumbalam (not translated) | — |
| Vucub Caquix (Vvcub Caquix) | Seven Macaw | Vucub Caquix (kept; the note gives 'Seven Macaw') | — |
| ꜭoy | monkey | the monkeys | — |
| ꜫaa (003: caa) | grindstone | the grindstones (mt kaa in both parts) | — |
| xot, boh | griddle, pot | griddles, pots | — |
| xcub | hearthstone | the hearthstones | — |
| binibal, chacabal | means-of-walking, means-of-standing | what people walk by, what people stand by | — |
| zaquil al, zaquil ꜭahol | white child, white son | the clear light of the children, the clear light of the sons | — |
| ꜫih, ic | sun, moon | the sun and the moon | — |
| vetal | its-sign | their sign | — |
| Zipacna, Cabracan, Chimalmat | names kept | Zipacna, Cabracan, Chimalmat (not translated) | — |
| Hunhunahpu (005, where the actor is Hunahpu) | as written | Hunhunahpu, as written; the note says so | silently correcting to Hunahpu |
| Zaqui Nimac, Zaqui Nima Ꜩiz | names kept | Zaqui Nimac, Zaqui Nima Tziz (mt Tz'iis, the known name of 001/003) | — |
| vb | blowgun | the blowgun | — |
| ahau | lord | the lord | king |
| lal ahau | you(sir) lord | my lord (lal alone: the respectful 'you') | Your Majesty |
| ahꜭun | healer | a healer (mt ajk'un by the letter; the modern word is ajkun) | doctor, physician |
| naual atit, naual mama | spirit-power old-woman, spirit-power old-man | an old woman of spirit power, an old man of spirit power | magicians, wonder-workers |
| omuch ꜭaholab | four-hundred boys | the four hundred boys | Four Hundred Youths (as a capitalised name) |
| Vꜩ bala | good bala | Very well | — |
| vbac vvach | its-bone his-face | his eyes | eyeball |
| vꜫexel | its-replacement | a replacement, in exchange | — |
| Teuh Ha | Cold House | the Cold House (mt Tewj Ja) | — |
| Balami Ha | Jaguar House | the Jaguar House | — |
| Zoꜩi Ha, Zoꜩin Ha | Bat House | the Bat House (mt Sotz'i Ja, Sotz'in Ja; 020) | — |
| Camazoꜩ | Camazotz | Camazotz (name kept, mt Kamasotz'; Brasseur's gloss in the note) | Death Bat |
| coc (020) | turtle | the turtle (mt kok) | tortoise |
| Xulu, Pacam (021) | names kept | Xulu, Pacam (mt Xulu, Pakam; Brasseur's glosses in the note, as his) | — |
| chohim abah, choh (021) | heated stone, oven(?) | the heated stone (as 018); the oven (?) | — |
| vinac car | fish-men | fish-men | — |
| meba | poor | poor men | beggars |
| xahoh / xahol | dance / dancer | the dance / the dancers | — |
| ahaual ha | lords' houses | the houses of lords | palaces |
| Puhuy, Cux, Yboy, Xꜩul, Chiꜩic (021) | names kept | Puhuy, Cux, Yboy, Xtzul, Chitzic (dance names; Brasseur's glosses in the note, as his) | — |
| puz, puzu (022) | sacrifice | sacrifice | kill, immolate |
| ꜭaztah / caztah v vach (022) | come-alive its-face | come back to life (mt k'astaj for both spellings) | be resurrected |
| ꜩy (022) | dog | dog (= ꜩi, mt tz'i') | — |
| yvahil (022) | your-payment | your payment | reward, wages |
| maihah / maiha (022) | marvel | marvel at | be amazed |
| qui vholom ahau (022) | their-head lord | their chief lord | king |
| al, ꜭahol (ival i ꜭahol; cal qui ꜭahol) (022) | child, son | children and sons (the note gives Brasseur's 'vassals') | vassals in `i` |
| halvachibal quib (022) | change-of-face themselves | changing their own form | metamorphosis |
| Xhunahpu (022) | Xhunahpu | Hunahpu (as 021; the note says so) | — |
| at ahau (022) | you lord | lord (as 011, 019) | my lord, Your Majesty |
| qui cabichal | the-two-of-them | the two of them (014, 020–022) | their companions |
| chacatah- | brought-low | brought low | defeated |
| pacol (023) | avengers(?) | the avengers (?) | — |
| Nicah Ha, Nicah, Cazam Ah, Chatam Vleu (023) | Middle House, Middle, Living Cane, Chatam Earth | names kept; glossed once in apposition (Middle of the House, Middle, Living Cane, Levelled Earth (?)) | translating the names throughout |
| ahꜩa, ahtucur (023) | of-evil(?), of-owls | the ones of evil (?), the ones of the owl | Itza, Tucur as peoples (Brasseur's guess, in the note only) |
| xcabauilax (023) | it-was-made-god | were worshipped as gods | deified |
| pom (023) | copal | copal | incense |
| vchumilal cah (023) | its-stars sky | the stars of the sky | — |
| cachbil (023) | their-companions | their companions | — |
| ꜫana hal, zaqui hal (024) | yellow ear, white ear | the yellow ears and the white ears (of maize) | — |
| Paxil, Cayala (024) | names kept | Paxil, Cayala (mt Paxil, Kayala) | — |
| yac, vtiu, quel, hoh (024) | fox(?), coyote, parakeet(?), crow | the fox (?), the coyote, the parakeet (?), the crow | — |
| Balam Quiꜩe, Balam Acab, Mahucutah, Iqui Balam (024) | names kept | Balam Quitze, Balam Acab, Mahucutah, Iqui Balam (mt B'alam Kitze, B'alam Aq'ab', Majukutaj, Iki B'alam) | — |
| Cucumaꜩ (plain c, 024) | Quetzal-Serpent | Q'ucumatz (mt Q'ukumatz; the note says so) | — |
| ca nabe chuch, cahau (024) | our-first mother, father | our first mothers and fathers | — |
| xa puz, xa naual (024) | only sacred-power, only wonder-power | only by sacred power, only by spirit power (as 001; not 022's 'sacrifice') | — |
| xe naohinic, xe bizon (001, 024) | they-pondered, they-worried | they pondered, they worried | deliberated |
| camo; camouanic, camouah (024) | thanks; giving-thanks, they-thanked | thanks; gave thanks | — |
| loꜫolah (024) | precious | precious | — |
| tinamit (024) | citadel | the citadel | town |
| echa (024) | food | food | — |
| vpam cah, vpam vleu (024) | its-inside sky, its-inside earth | the womb of the sky, the womb of the earth | — |
| vxecah / xecah (024) | the-world / foot-of-sky | the world beneath the sky | — |
| culel, quixoquil (025) | their-spouses (?), their-wives | their spouses, their wives (culel 'spouse' is inferred; mt kulel) | — |
| amac; chuti amac, nima amac (025) | nation; small nations, great nations | the nations; the small nations and the great nations (mt amaq') | tribes |
| vca amac (025) | its-branch(?) nation | the branches (?) of the nations | — |
| nim ha (025) | great houses | the great houses | — |
| chinamit, chob chinamit (025) | clan, division clan | the clans, the divisions of the clans | — |
| Ahquix, Ahcahb (025) | names kept | Ahquix, Ahcahb (Brasseur's 'sacrificers' in the note only) | — |
| the four wives' names (025) | names kept | not translated | — |
| ꜫeca vinac, zaqui vinac (025) | black people, white people | black people and white people | — |
| ahloꜫ, ahnim, ahxob (025) | lovers, obeyers, reverers | loving, obedient and reverent | — |
| chi be ꜫih, chi be zac (025) | (chi) goes sun, (chi) goes light | as long as the sun goes, as long as the light goes | — |
| Chipi Nanavac, Raxa Nanavac (025) | Youngest Nanavac, Green Nanavac | Youngest Nanavac, Green Nanavac | — |
| Iꜭoꜫih (025) | Ik'oq'ih | Ik'oq'ih, the great star | morning star as a name |
| relebal ꜫih (025) | its-going-out-place sun | where the sun comes out, the east | — |
| zelavachin / zelevachin (012, 025) | waiting-watching (?) | waiting and watching (?) | peering |
| Tulan Zuiva, Vvcub Pec, Vvcub Zivan (026) | Tulan Zuiva, Seven Cave, Seven Ravine | Tulan Zuiva, Vucub Pec, Vucub Zivan (note: 'Seven Caves, Seven Ravines'; mt Tulan Suiwa, Wuqub' Pek, Wuqub' Siwan) | Seven Caves in `i`; Tollan |
| Tohil, Auilix, Hacauiꜩ, Nicahtacah (026) | names kept | Tohil, Auilix, Hacauitz, Nicahtacah (mt Tojil, Awilix, Jakawitz, Nikajtakaj; Acauiꜩ → Hacauitz in `i`) | Avilix, Hacavitz, glossing the names |
| camol re cabauil; xucamo (026) | receivers of god; he-received-it | to receive gods; received (mt k'amol, xuk'amo) | — |
| ꜫaꜫ (026) | fire | fire (mt q'aq') | — |
| zacboch (026) | hail | hail (mt saqb'och) | — |
| teu (026) | cold | the cold (as Teuh Ha) | frost |
| ꜭhabal (025, 026) | speech | speech | language, tongue |
| ca ꜩucuh, ca coon; iꜩucun (026) | our-provider, our-sustainer(?); your-provider | our provider, our sustainer (?); the one you provide for (?) (mt tzuquj, koon, itzuqun; 025's ꜩucun, qui coon) | nourisher |
| vꜫexvach, natabal (026) | its-substitute-face(?), remembrance | the stand-in (?), the remembrance | representative, shadow |
| vzamahel Xibalba; ri Xibalba (026) | its-messenger Xibalba; the Xibalba | the messenger of Xibalba; the one from Xibalba | demon (Ximénez's Latin gloss, note only) |
| vxic zoꜩ (026) | its-wing(?) bat | the wings (?) of a bat | — |
| Yaqui vinac (026) | Yaqui people | the Yaqui people (mt Yaki winaq) | Nahuas, Toltecs (Brasseur, note only) |
| oxib chi Quiche; roxichal Queche (026) | three (chi) K'iche'; its-three-together K'iche' | the three K'iche' | — |
| ahquixb / ahquix / ahcab / ahcah (026) | as written | the Ahquix and the Ahcahb (as 025) | sacrificers in `i` |
| Acaroc (020, 025, 026) | Alas | Alas! (025's prayer opening "Ah" excepted) | — |
| xe che, xe caam (016, 026) | under tree, under vine | beneath the trees, beneath the vines | — |
| ꜩuum, vꜩumal (026) | skin, its-skin | skins (mt tz'u'm, utz'umal; the double u is the glottal stop) | hides |
| xe qui toloc, xe pu qui mezquel; vxe vtoloc, vxe vmezquel; chu toloc, chu mezquel (027) | under their-girdle(?), under their-armpit | beneath their girdles (?), beneath their armpits; at the girdle (?), at the armpit (mt tolok, meskel) | ribs, sides, breast in `i` |
| tunic; caluh (027) | joining; embrace(?) | to be joined; to embrace (?) | unite oneself |
| ꜫaꜫal tepeval; ꜫaꜫal cahauarem (027) | glory, majesty; glory, lordship | glory and majesty; glory and lordship (mt q'aq'al tepewal); vcamic ꜫaꜫal tepeval 'the taking of glory and majesty' (not Brasseur's 'death') | splendour, sovereignty |
| Zoꜩila Ha (027) | Zotzila House | the house of the Zotzila (mt Sotz'ila Ja) | Zotzil (Brasseur's lineage name, note only) |
| Ꜫaꜫchequeleb (027) | Q'aq'chequeleb | the Cacchiqueleb (mt Q'aq'chekeleb'; the pun on ꜫaꜫ in the note) | — |
| Icoꜫih, Raxa Icoꜫih (027) | Ik'oq'ih, Green Ik'oq'ih | Ik'oq'ih, Green Ik'oq'ih (mt Ik'oq'ij, as 025's Iꜭoꜫih) | morning star as a name |
| camovabal (027) | thanksgiving | your thanksgiving (mt k'amowab'al) | — |
| Cabauil (capitalised, 027) | god | the god (as 001.25) | God |
| Chi Pixab (028) | Chi Pixab | Chi Pixab (glossed once 'At the Counsel'; mt Chi Pixab') | — |
| popon (028) | took-counsel | took counsel (mt popon) | held a council |
| meuahic; ahmeva (028) | fasting; fasters | a great fast; the ones who fasted (mt mewajik, ajmewa) | — |
| Euabal Zivan (028) | Euabal Zivan | Euabal Zivan, the Ravine of Hiding (Brasseur's sense; mt Ewab'al Siwan) | — |
| Pavlix / Paavlix, Patohil, Pahacaviꜩ (028) | as written | Pauilix, Patohil, Pahacauitz (mt by the letters) | Pavilix, Pahacavitz |
| Hacaviꜩ (028, with v) | Hacauitz | Hacauitz (house, as 026; mt Jakawitz) | Hacavitz |
| caꜫha (028) | caq'ha(?) | a great caq'ha (?) (word kept; Brasseur 'maison de feu' / 'pyramid' and 'red house' only in the note; mt kaq'ja) | pyramid, red house in `i` |
| Zaquiribal (028) | Dawning-place | the Place of Dawning | — |
| Amac Tan, Amac Vquincat (028) | names kept | Amac Tan, Amac Vquincat (mt Amaq' Tan, Amaq' Ukinkat) | — |
| zacbizan, zacbizani, zacbizanic (029) | zacbizan(?) | danced (?) (Brasseur's 'danser' in the note; mt saqb'isan…) | dance as certain |
| cat, cato, caton; catan, vcatanal (029) | burned; hot, his-heat | burned (their copal); hot, his heat (mt k'at, k'ato, k'aton, k'atan, uk'atanal) | — |
| xabahir, xabahiric (029) | turned-to-stone | were turned to stone (mt xab'ajir, xab'ajirik) | petrified |
| v cabavilal (029) | its-godhead | the gods of (the puma, the jaguar …) (mt u k'ab'awilal) | divinity |
| Zaqui Coxol (029) | Zaqui Coxol | Zaqui Coxol (name kept; Brasseur's 'White Fire-Rubber' in the note; mt Saqi Koxol) | translating the name |
| Queleꜩu (029) | Queletzu | the bird called Queletzu (mt Keletzu) | — |
| caꜩ cachac (song); caꜩ, qui chac (narrative) (029) | our-elder-brothers, our-younger-brothers; their-… | our elder brothers and our younger brothers; their … (mt qatz qachaq'; katz ki chaq') | kinsmen |
| Camacu (029) | Camacu | the song called Camacu (Brasseur's 'we see' in the note; mt Kamaku) | — |
| Yolcuat Quiꜩalcuat (029) | Yolcuat Quitzalcuat | Yolcuat Quitzalcuat (Brasseur's Quetzalcoatl in the note) | Quetzalcoatl in `i` |
| Amac Dan (029) | Amac Dan | Amac Tan (house, 028; mt Amaq' Dan by the letters) | — |
| Huntoh (029) | Huntoh | Huntoh (mt Juntoj; Brasseur's 'One Rain' in the note) | — |
| Ꜩoꜩiha Chimalcan (029) | Tzotziha Chimalcan | Tzotziha Chimalcan (name kept; mt Tzotzija Chimalkan; 027's Chamalcan) | Bat House in `i` |
| Ahpozoꜩil, Ahpoxa (029) | names kept | Ahpozotzil, Ahpoxa (mt Ajposotzil, Ajpoxa) | — |
| coxichal; qui cahichal (029) | the-three-of-them; their-four-together | the three of them; the four of them (mt koxichal, kajichal) | — |
| vqueh, cuqueh (030; also qui cuqueh) | its-deer, their-deer(?) | the deer (?) (the deerskin that stands for the gods; plain qu in the MS and in Brasseur; his 'symboles' in the note only; mt ukej, kukej) | symbols, effigies in `i` |
| qui catoh (030) | their-offering | their offering (mt k'atoj, the k'at 'burn' family; not 015–016's catoh q'atoj 'felling') | — |
| catonic (030) | their-burning(?) | their burning (?) (mt katonik by the letters; Brasseur gatonic 'résolution' in the note) | — |
| ꜩiꜩa, xqui ꜩiꜩ (030; 027 ꜩiza) | pierce | pierce (their ears, their elbows) (mt tzitza, tzitz, by the letters) | prick (027's guess, kept there) |
| ral vorom / ral vonon, ral zital, ral acah (030) | child vorom, child zital, child acah | the young of horseflies (?), of hornets (?), of bees (?) (Brasseur's names, marked; mt worom, wonon, sital, akaj) | larvae, chrysalides |
| relecaxic, elequic, xquelecah (030) | its-being-stolen, stealing, they-stole | the stealing (of people); they stole (mt releq'axik, eleq'ik as 019; xkelekaj by the letters, as 027's xrelekaj) | abduction, rapt |
| chalamicat (030) | chalamicat | sorcerers (?) (Brasseur: 'les auteurs' translate it brujo, encantador; 'd'origine nahuatl'; mt chalamikat) | — |
| Pazilizib (030) | name kept | Pazilizib (the skin's name; mt Pasilisib'; Brasseur's Xipe Totec only in the note) | — |
| holom ocox (030) | head ocox | holom ocox (kept; Brasseur's 'snake's head' and ocox 'mushroom' in the note) | snake's head in `i` |
| yia (030) | yia | yia (kept; Ximénez's pericón, via Brasseur, in the note) | anise |
| Chi Ratinibal Tohil (030) | At-His-Bathing-Place Tohil | Chi Ratinibal Tohil, glossed once 'the Bathing Place of Tohil' (mt Chi Ratinib'al Tojil) | — |
| ca covil, cachihilal (030) | our-strength, our-manhood | our strength, our valour (mt qa kowil, qachijilal) | — |
| ꜭaholab as the gods' form (030) | youths | youths, only for the gods' appearance (Caholal vach 'the likeness of youths', mt k'ajolal); 'boys' stays for the twins and the four hundred boys | boys (for the gods) |
| racan, cacan, vacan 'foot' (030) | his-foot, our-foot, its-foot | (mt rakan as published 001–029; kaqan; 030 vacan waqan beside cacan — split open for the owner, QUESTIONS.md 030) | — |
| Cavec, Cavec Queche vinac (031) | Cavec | the Cavec, the Cavec K'iche' people (lineage name kept; mt Kaweq; Brasseur's 'royal house' note in the note only) | Cavek, translating |
| capoh, capohib (011–013, 031) | maiden, maidens | maiden, maidens (mt q'apoj, q'apojib') | virgins, girls |
| Xtah, Xpuch (031) | names kept | Xtah, Xpuch (mt Xtaj, Xpuch; Brasseur's etymologies in the note only) | translating the names |
| mial; meal (012, 031) | daughter | daughter(s) (mt mi'al; meal kept as meal) | — |
| cul (031) | cloth | the cloak(s) (the painted cloths; the cloths to be washed, U14); ꜩiban cul 'the painted cloaks' (mt kul, tz'ib'an kul) | mantle, blanket |
| ꜩib, ꜩibah, ꜩiban, ꜩibal, ꜩibam (031) | paint | paint, painting (mt tz'ib'…) | write, draw (in this episode) |
| retal (031) | its-sign | a sign (the token the maidens are to bring) | pledge, gage |
| chaha, chahon, chahonic (031) | wash | wash, washing (mt chaja, chajon, chajonik, by the letters) | — |
| raibal (031) | desire | desire (mt raib'al) | lust |
| e naual vinac (004, 026, 031) | they spirit-power people | the men / people of spirit power | wizards, prodigious men |
| puvac (004–006, 027, 032) | silver | silver (mt puwaq; Brasseur's 'métal précieux' only in the notes) | precious metal, gold |
| chab, pocob (010, 032) | arrow, shield | arrows and shields (mt chab', pokob') | bows (for chab) |
| camizanel (032) | killer | killers (mt kamisanel; Brasseur's 'soldats' in the note only) | soldiers |
| yachvach, iachvach (009, 032) | headdress(?) | headdresses (?) (mt yachwach for both spellings) | crowns |
| coxtun (032) | wall | the wall (mt koxtun) | fortress |
| banoh ꜩih (032) | deed word | made their word a deed | kept their word |
| ahlabal (028, 032, 033) | warmonger | warriors | makers of war |
| vonon, zital (030, 033) | horseflies(?), hornets(?) | the horseflies (?) and the hornets (?) ((?) in `i` at first mention in 033) | wasps, bees |
| cocob (033) | gourd(?) | the gourds (?) (mt kokob') | calabashes |
| culelabal (033) | means-of-opposing(?) | their weapon against the nations (?) | — |
| ahpatan (033) | tribute-payers | tributaries | vassals |
| camel (033) | ones-to-die | deserved to die | mortals |
| zach, zachic (of the four, 033) | vanish | vanished, their vanishing | died |
| pixabic (of the four, 033) | took-leave | gave their last counsel, took their leave | — |
| Pizom Ꜫaꜫal; Pizom (033) | Wrapped Glory; Bundle | the Pizom Q'aq'al, glossed once 'the Bundle of Glory'; the Pizom (mt Pisom Q'aq'al) | Majesty Enveloped |
| nabal, nababal (033) | remembrance(?) | the remembrance (?) | memorial |
| Ꜭocaib (Cocaib), Ꜭocavib, Ꜭoacul, Ꜭoacutec, Ꜭoahau (033) | names kept | K'ocaib, K'ocavib, K'oacul, K'oacutec, K'oahau (v kept, as Cavec) | Qocaib |
| Caviquib, Nihaibab (033) | names kept | Caviquib, Nihaibab (mt Kawikib', Nijaib'ab') | Cavek, Nihaib |
| qui xoquil, cal cual (033) | their-wives, their-children their-sons | their wives and their children (mt ki xoqil kal k'wal) | — |
| ca chui, ox chui (033) | two chuy, three chuy | two chuy, three chuy (?) (Brasseur's 8000 in the note only) | 16,000 / 24,000 in `i` |
| Cahaual Queh (033) | Lord-of Deer | the Lord of the Deer (?) | King of the Deer |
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
| naht … xqui ban (030, 034, 035) | far they-did-it | they spread far (?) (034); they stayed a long time (?) where time is meant (035; 030 ca v naht 'only much later') | — |
| xcobic, xe cobic (033, 034) | it-was-cob(?), they-cob(?) | set apart (?) (mt xkob'ik, kob'ik; 034's note gives Brasseur's possible 'changing the names') | designated as certain |
| Chi Izmachi, Izmachi (034, 035) | At Izmachi | Izmachi (glossed once 'At the Beard'; mt Chi Ismachi') | Chitzmachi, translating the name |
| Cumarcaah (035) | Cumarcaah | Cumarcaah (mt Q'umarkaaj; Ximénez's etymology via Brasseur in the note only) | Utatlan, Gumarcaah |
| Cotuha; Iztayul / Ztayul; Conache (035) | names kept | Cotuha; Iztayul and Ztayul as written; Conache (mt Kotuja, Istayul / Stayul, Konache) | normalising Ztayul |
| Beleheb Queh (035) | Beleheb Queh | Beleheb Queh, glossed once 'Nine Deer' (mt B'elejeb' Kej) | — |
| Cucumaꜩ, the lord (035) | Q'ucumatz | Q'ucumatz (the lord who bears the god's name; mt Q'ukumatz) | Gucumatz |
| nimha (035; 025 nim ha) | great-house | the great houses (mt nimja) | palaces |
| huvinac cahib (chi nimha) (035) | one-score four | twenty-four (great houses) (mt juwinaq kajib') | — |
| xahauar, xe ahauar, xahauaric (035) | he-became-lord | reigned (mt xajawar, ajawar, xajawarik) | became king |
| ꜫaꜫal, tepeual (035; 027 tepeval) | glory, majesty | glory and majesty (mt tepewal) | — |
| moxvachinic, ꜫaꜫvachinic; qui moxvachibal; xe ꜫacvachin (035; 014 ꜫaꜫvachibal) | mox-facing(?), fire-facing(?); envy(?); they-envied(?) | envy (?), jealousy (?); their envy (?); envied (?) one another | — |
| chaoh, yuhuh; v ꜭhaohil (035) | quarrel(?), tumult(?) | quarrel (?), tumult (?) (mt chaoj, yujuj; ch'aojil only where the hand has the cuatrillo) | — |
| xa zac, xa amac (035) | only light, only amac(?) | only light, only peace (?) (v xe zac, v xe amac in the same part keeps the house 'the nations') | nation (in this pair) |
| xenahic, xenahinac (035) | its-taking-root(?) | the beginning, took root (mt xenajik, xenajinaq) | cradle |
| pocob labal; pocobaxic (035) | shield war; being-shielded | the shield of war; the fortifying (?) (mt pokob'axik) | — |
| puzunic (035) | sacrificing | the sacrificing (mt pusunik; house puz) | immolation |
| teleche vinac; xe telechexic, xe canabix (035) | captive people; taken-captive(?), made-captive(?) | the captives; taken captive (?), made prisoners (?) | slaves |
| zivan tinamit (035) | ravine citadel | the ravines and the citadel | fortress |
| naual ahauab (035) | spirit-power lords | lords of spirit power (as e naual vinac) | magician kings |
| rahil canab, rahil mial; anam, mial (035) | its-price canab(?), its-price daughter | the price (?) of sisters (?), the price (?) of daughters (Brasseur's 'sœurs', marked) | bride-price as certain |
| cuquiya / cuquia (035) | their-drink | their drink (mt kuk'iya, kuk'ia) | — |
| camouabal (035; 027 camovabal) | our-thanksgiving | our thanksgiving (mt k'amowab'al) | — |
| Ca culel quib (035) | our-spouse ourselves | Let us be joined (?) to one another | Let us unite |
| Señor Obispo (035) | Lord Bishop | the Lord Bishop (Spanish kept in mt) | — |
| the Cauiquib, Nihaibab, Ahau Quiche and Zaquic titles (035) | transparent parts glossed, the rest kept | kept in K'iche' (the Ahpop, the Ah Tohil, the Nim Chocoh Cavec, the Popol Vinac Chituy, the Lolmet Quehnay, the Vchuch Camha, the Ahau Q'alel, the Cale Camha, the Yacolatam Vtzam Pop Zaclatol, the Tzutuha …); Brasseur's French in the note only, marked | Brasseur's 'Grand-Élu', 'Ministre', 'Majordome' in `i` |
| Ꜫalel (Ꜫalel Ahau, Ahau Ꜫalel, Ꜫalel Zaquic); Cale Camha (035) | Q'alel; Cale | the Q'alel Ahau, the Ahau Q'alel, the Q'alel Zaquic; the Cale Camha (plain c, as written) (mt Q'alel; Kale) | Galel |
| Zaquiquib, Zaquic (035) | names kept | the Zaquiquib, Zaquic (mt Saqikib', Saqik) | Zakik |
| colehe v nimha (035) | in-order(?) its-great-house | their great houses in order (?) (mt kolej) | — |
| Quicab, Quiꜫab (036) | Quicab | Quicab (both spellings; mt K'iq'ab'; Brasseur's 'Feux des Mains' in the note only) | Quiq'ab, K'iq'ab' in `i` |
| E Ꜫaꜫ Quicab (036) | E Fire Quicab | E Q'aq' Quicab, kept as written as one name (Brasseur E-Gag-Quicab; the plural reading of e in the note) | Q'aq' Quicab |
| Cavizimah, Tepepul (036) | names kept | Cavizimah, Tepepul (mt Kawisimaj, Tepepul) | — |
| huvuc (036) | one-seven(?) | every seven days (?) | — |
| cahle, role, vacle; hutacle (035, 036) | its-fourth(?), its-fifth(?), its-sixth(?); each-generation(?) | the fourth (?), fifth (?), sixth (?) generation; every generation (?) (mt kajle, role, waqle, jutaqle) | reign |
| ahzivan, ahtinamit (036) | ravine-dwellers, citadel-dwellers | the people of the ravines, the people of the citadel | vassals |
| cumaꜩil, cotal, balamil (036) | serpent-ness, eagle-ness, jaguar-ness | the nature of a serpent, of an eagle, of a jaguar | — |
| varanel, ilol ahlabal (018, 036) | watchers, seers warmonger | the watchers, those who watched for the warriors | sentinels |
| vaban (036) | post(?) | posts (?) (mt wab'an) | — |
| lacabei, lacabeh (030 lacaben, 036) | to-occupy(?) | occupy (?) | colonise |
| queheri … quehe pu … (ca quehoh, ca ꜩalam) (036) | like … thus also … | as our entrenchments (?), so … our palisades (?) and our walls | castles |
| Aꜩih Vinac (036; 035 Ahꜩic Vinac) | Atzih Person | the Atzih Vinac, as written (mt Atzij Winaq) | — |
| the places of ¶11 (036) | names kept | Chuuila, Pamaca, Zacabaha, Zaculeuab, Chuvi Miq'ina, Xelahu, Chuva Tzac, Tzolohche, Colche, Petatayub (mt Kaoqeb', Saqab'aja, Saqulewab' with q by Brasseur's k; Brasseur's identifications in the notes only) | Chichicastenango, Quetzaltenango, Momostenango in `i` |
| xꜫaꜫaric, xtepeuaric; xe ꜫaꜫaric, xe tepeuar (036) | it-became-glorious, it-became-majestic | grew glorious and grew majestic (mt xq'aq'arik, xtepewarik, q'aq'arik, tepewar; the verbs of house ꜫaꜫal tepeual) | — |
| coyoual, cachihilal (036) | our-fury(?), our-valour | our fury (?) and our valour (mt qoyowal, qachijilal; Brasseur's 'force' in the note only) | strength, might |
| v chi ꜭha, v chi caam / cam (037) | its-mouth arrow(?), its-mouth cord(?) | the men of the arrow (?) and of the sling (?) (mt u chi' ch'a, u chi' k'a'm / kam; Brasseur's 'chefs-de-lances et chefs-de-frondes' in the note only) | lancers, slingers |
| ꜭhahal (037; = chahal) | guards | guards (mt ch'ajal by the letters; the word is chajal) | sentinels |
| canab, teleche (as nouns and verbs, 037) | prisoner(?), captive | prisoners (?), captives; took prisoners (?), took captives | slaves |
| quecalem, queꜫalem, reꜫalem, calem (037) | their-office(?) | office (?) (mt kekalem, keq'alem, req'alem, kalem by the letters) | dignity as certain, nobility |
| chap, chapic, xchapic (of titles, 037) | take, taking | taken (?) (into office) | seize power |
| ꜩac (037) | building | the building (mt tz'aq; the root of Ꜯacol; the 'wall, building' of 015, 028, there inferred and tzaq); Nimac Ꜩac Tohil glossed once 'the Great Building of Tohil' | temple, pyramid, edifice |
| Ꜩutuha (building, 037; title, 035) | Tzutuha | Tzutuha (kept; mt Tzutuja) | Flowering Water, Fountain |
| Cahbaha (037) | Cahbaha | Cahbaha (kept; mt Kajb'aja; Brasseur's 'House of Sacrifice' in the note only) | — |
| cahbic, que cahbic, xe cahbic (037) | they-make-offering(?) | made offerings (?) (mt kajb'ik; the cahb of Ahcahb) | sacrificed, immolated |
| mevahic, mevahibal (028 meuahic) | fasting, fast | fasted, the fast (mt mewajik, mewajib'al) | — |
| beleh vinac, oxlahu vinac, vclahuh vinac; hubeleh (037) | nine score, thirteen score, seventeen score; one-nine | nine score days (?), thirteen score days (?), seventeen score days (?); for nine (days?) — 038's prayer must keep these | nine men (Brasseur, note only) |
| tulul, ahache, ꜫinom (037) | zapote, ahache(?), jocote(?) | zapotes, ahaches (?), jocotes (?) | — |
| auazinic (037) | keeping-awas(?) | a sacred observance (?) (mt awasinik) | holy work |
| Popol Vuh (037; 001 Popo Vuh) | Council Book | the Popol Vuh | — |
| ilol rech, taol rech (037) | seer of-it, hearer of-it | its watchers and its listeners | spies |
| the garrison places of ¶2 and Xebalax, Xecamac, Chulimal (037) | names kept | as written (Brasseur's identifications in the notes only) | modern town names in `i` |
| Acarroc (038; house Acaroc) | Ah(?) | Ah (at the head of the prayer, as 025) (mt Akarok, the published form) | Hail |
| ꜫanal, raxal (038) | yellowness, greenness | the yellow and the green (mt q'anal, raxal; Brasseur's 'la gloire et la félicité' in the note only) | glory and felicity |
| ꜭaxtoconel (038) | deceiver | the deceiver (mt k'axtokonel; Brasseur's 'le tentateur' in the note only) | the devil, the tempter |
| me (038) | not-they | let them not (mt me) | — |
| leel, tazel; le, taz (038; 036 cahle, role …) | its-generations(?), its-ranks(?); generation(?), rank(?) | the generations (?) and the ranks (?); the second … fourteenth generation, the sixth / eleventh rank (?) (mt leel, tasel, le, tas) | reign, dynasty |
| vvc hal ahauarem (038) | seventh change lordship | the seventh succession (?) of the lordship (mt wuq jal ajawarem) | — |
| Donadiu (038) | Donadiu | Donadiu (kept; Brasseur's Tonatiuh, Pedro de Alvarado, in the note only) | Alvarado, Tonatiuh in `i` |
| Castillan vinac (038) | Castilian people | the Castilian people (mt Kastillan winaq) | Spaniards in `i` |
| the genealogy names (038): Ztayub, Xtayub, Tecum, Vahxaqui Caam, Vucub Noh, Cauatepech, Oxib Quieh, Beleheb Ꜩi; Don Juan de Rojas, Don Juan Cortes | names kept as written | as written (Cocauib given K'ocavib in `i`, mt K'okawib', as 033–034) (mt Stayub', Xtayub', Tekum, Wajxaqi Kaam, Wuqub' Noj, Kawatepech, Oxib' Kej, B'elejeb' Tz'i'; Spanish kept); calendar names glossed once in the note | normalising, translating |
| Cuha, Ꜯiquina Ha (038) | Cuha, Bird House | Cuha, Tz'iquina Ha (kept; mt Kuja, Tz'ikina Ja; 'House of Birds' in the note) | — |
| the nine great-house titles (038) | transparent parts glossed | the Ahau Ahpop, the Ahau Ahpop Camha, the Nim Chocoh Cavec, the Ahau Ah Tohil, the Ahau Ah Q'ucumatz, the Popol Vinac Chitui, the Lolmet Quehnay, the Popol Vinac Pahom Tzalatz Xcuxeba, the Tepeu Iaqui (as written); Brasseur's French in the notes only | Brasseur's 'Roi des Rois', 'Grand-Élu' in `i` |
| xit, puac, cuhcab (038) | jade(?), silver, honey(?) | jade (?), silver, honey (?) (mt xit, puaq, kujkab') | emeralds, precious metal |
| lochal (038; 037 locbal) | price(?) | the price (?) (mt lochal by the letters; 037 lokb'al) | — |
| ziquiy ave; ꜩucul ave, cool ave (038) | caller yours; provider yours, sustainer yours | those who call on you; those who provide for you and sustain you (?) | worshippers |
| xqueleꜫah, reꜫalixic (038, tresillo on the image; re-pinned) | they-stole; its-being-borne(?) | stole (house xquelecah); to bear (?) (the nation) (mt xkeleq'aj, req'alixik; the eq'al of 037 reꜫalem) | — |
| leabal (039) | its-generations(?) | the line of generations (?) (mt leab'al; le + -abal) | — |
| Chocohib (039) | Chocohib | the Chocohib (plural of Chocoh; mt Chokojib') | the Elect, Grands-Élus |
| alanel (039) | bearers(?) | the bearers (?) (mt alanel; al + -an + -el, the root of Alom; Brasseur's 'commandaient' in the note only) | commanders |
| v chuch ꜩih, v cahau ꜩih (039) | its-mother word, its-father word | the mothers of the word and the fathers of the word | — |
| the Nihaibab and Ahau Quiche genealogy names (039) | names kept as written (Coacul, Coacutac, Coahau, Vucub Ah, Vinac Bam …) | Cochahuh, Cotzibaha, Beleheb Q'ih, Batza, Quema, Caq'lacan, Cocozom, Comahcun, Vucub Ah, Cocamel, Coyabacoh, Vinac Bam; K'oacul, K'oacutac, K'oahau (published K', the hand's vowel); Don Christoual, Don Pedro de Robles (mt by the letters, K'oakul, K'oakutak, K'oajaw as published; Beleheb Q'ih 'Nine Sun' and Vucub Ah 'Seven Cane' glossed once in the notes; Brasseur's etymologies in the notes only) | translating, Qo- forms |
| Caxtilan vinac (039; 038 Castillan) | Castilian people | the Castilian people (mt Kaxtilan winaq) | Spaniards in `i` |
| Santa Cruz (039) | Santa Cruz | Santa Cruz (Spanish kept; the K'iche' town, Brasseur's note) | Holy Cross in `i` |

## Notes (`n`)

What a tutor would point at: the morphology a reader will meet again (x- completive, ca-
ongoing, x(chi)- future, chi optative, ergative v-/r-/qui-/ca- against absolutive xe-, -ibal,
agent nouns, positionals, the plural e and -ac and tac, relational nouns with person prefixes like
ruꜭ, cuꜭ), the couplet, the manuscript letter, and the cultural fact. Quote K'iche' bare in the MS
spelling, English glosses in single quotes. Where a word's meaning is disputed the note says so in
plain words and the renderings say "inferred" or "guess". Names: what is known, and no more.

## Sole-source rule and lexical aids

Draft from the manuscript, with Ximénez's own Spanish column, his *Tesoro de las tres lenguas*, and
Brasseur 1861 as public-domain meaning checks; Basseta's and Coto's colonial vocabularies where
reachable. Modern dictionaries may be consulted for meanings (a dictionary entry is a meaning, not a
rendering). Modern Popol Vuh translations (Tedlock, Christenson, Recinos/Goetz–Morley, Edmonson,
Sam Colop) stay closed; an English phrase that arrives fully formed is suspect and is rebuilt from the
K'iche'.

## Pronunciation and audio

`langCode: null`. Convention: modern K'iche' values for the modern-alphabet spelling (stress final,
ejectives as written, glottal stop where marked). Audio later, after a voice round with Zev.

## Glossary

Work-level `popol-vuh-glossary.json`. Keys: the lowercased manuscript forms as tokenized (ꜩ etc.
included). Values: `modern form — meaning; morphology`.

Tz is always printed ꜩ: Ximénez writes the tz ligature throughout (Ꜫucumaꜩ, Maꜩanel, vꜩ).
