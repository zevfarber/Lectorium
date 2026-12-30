# The Poetic Edda — conventions

Read `../run3/norse-conventions.md` first; this file adds what is particular to this work. The Hávamál (`../havamal/`, `havamal-*.json`) was read from the same book on the same day under the same rules:
its published parts are the model.

## The edition
F. Detter and R. Heinzel, *Sæmundar Edda mit einem Anhang*, vol. 1: Text (Leipzig: Georg Wigand, 1903). Scan: `source/raw/saemundareddamit01dettuoft.pdf` (the first 219 PDF pages of the archive.org file); PDF page =
printed page + 22. It keeps closely to the Codex Regius, order of stanzas included. Berichtigungen: PDF pages 20–21. Volume 2 is their commentary (archive.org, same item): a public-domain meaning aid. Record: `../text-sources.json`.
In: Völuspá (pp. 1–9) and the poems from Frá dauða Sinfjǫtla to Hamðismál (pp. 95–164), parts 01–30; and, since 2026-12-30, the rest (parts 31–67): the gods' poems and Vǫlundarkviða (pp. 24–74), the Helgi poems (pp. 74–95),
and six poems from the book's appendix (Anhang, pp. 167–191), which are not in the Codex Regius. The Hávamál is its own work; the loose fragments on pp. 192–197 are left out.
- **The appendix poems** come from other copies: Baldrs draumar from the manuscript A; Rígsþula from W; Grottasǫngr from the Prose Edda; Hyndlulióð from Flateyjarbók; Grógaldr and Fiǫlsvinnsmál only from late paper
  copies, and their age is disputed. The `about` of each says so in one sentence, and does not call them part of the Codex Regius (the shared source line speaks of the collection's main manuscript).
- **Grottasǫngr** and its prose may also stand in our Prose Edda (`prose-edda-*.json`): compare it first, so that the two agree in English where the Norse is the same.
- Titles as in the parts' "title" fields; the print's own (“Þórr dró Miþgarzorm”, “Frá Uǫlundi”, “Frá Uǫlsungom”) are named in the note to the first unit.
- Lokasenna, Hárbarðslióð and Skírnir's curse are coarse on purpose. Translate what is there.

## From the print to the text (as for the Hávamál)
The readers copy the print exactly (u, þ, ǽ). The established text then changes three things and nothing else:
1. **v for consonantal u:** uar → var, huat → hvat, suá → svá, tuau → tvau, Uǫlsungr → Vǫlsungr. A vowel u stays (undir, hugr).
2. **ð for þ inside and at the end of a word:** bráþr → bráðr, maþr → maðr, uiþ → við. þ stays at the start of a word and at the start of the second part of a compound (allþǫrf, fimbulþulr).
3. **ǽ → æ or œ** by the word's history (mǽr → mær; fǽdda → fœdda, dǿma-type words → œ). Log the doubtful ones.
Kept: -om and -o endings, i for j (sitia, miǫk), -z middles, er / es as printed, uneven double letters.
- Page layout: two columns, left first. Marginal names in small italics (Geitir:, Sigurdh:, Högni:) say who speaks and are the editors': leave them out; the note says who is speaking. Titles in large type (Gripis spá, Capitulum, Frá Guðrúno) are in the
  manuscript: a title that opens a poem is left out of the text (it is the part's title); one that stands inside a poem is its own paragraph.
- `# n` is Bugge's number, the one in brackets ("23 (B. 21)" → `# 21`). A stanza that joins two of Bugge's takes the first; a passage without a number of its own gets no `# n`. The numbers may jump back: that is the manuscript's order.
- Speech: the edition's ‘ ’ become “ ”; inside a speech ‘ ’.
- Gaps: a row of points or stars stays as "…" on its own line; `l` keeps it.

## Translating
- One stanza is one unit; the prose between stanzas is cut in sentences. Verse `l` keeps the lines. `i` is plain, strong prose or free lines, no rhyme, no archaic words for their own sake.
- Meter in a word at the start of each poem: fornyrðislag, málaháttr, ljóðaháttr.
- Völuspá: many words are disputed (the names of the dwarfs, ginnungagap, the end of the poem). Say so in the note; give the literal picture in `l`. Its opening and its Ragnarok stanzas are famous in English: fix our renderings from the grammar before drafting, record them here.
- The dwarf list is translated as a list of names; the glossary gives the sense where it is clear.
- Names as in Völsunga saga's conventions; Vǫluspá is "Völuspá" in English text.

## House renderings (fixed with part 01, from the grammar)
| Norse | `l` | `i` |
|---|---|---|
| Hlióðs bið ek allar helgar kindir | A hearing ask I all holy kindreds | I ask all the holy families for silence |
| Þá gengo regin ǫll á rǫkstóla, ginnheilog goð, ok um þat gættuz (refrain) | Then went the powers all to the judgment-seats, the most-holy gods, and about that took-counsel | Then all the powers, the high and holy gods, went to their seats of judgment and considered |
| Valfǫðr | Valfather | the Father of the Slain |
| regin / goð / æsir | the powers / gods / æsir | the powers / gods / the Æsir |
| iǫtunn / þurs | giant | giant |
| heimr (nío heima) | home | world |
| miǫtviðr | measure-tree | tree of measure |
| gap ginnunga | gap … of-ginnungar | a vast empty gap (the note explains) |
| ørlǫg | fate | fate |
| ǫnd, óðr, litr | breath, spirit, colour | the same |
| íviði, lá | left in Norse, meaning unknown | the same |
| Iðavǫllr, Yggdrasill, Urðr, Verðandi, Skuld, Hœnir, Lóðurr, Burr, Ymir, Brimir | as in the Norse, nominative | the same |
| vitoð ér en(n) eða hvat? (refrain) | Know you yet, or what? | Do you know yet? Or what? |
| Geyr (nú) Garmr miǫk fyr Gnipahelli, festr mun slitna, enn freki renna (refrain, B. 44, 49, 58) | Barks (now) Garmr much before Gnipahellir, the rope will tear, and the greedy-one run | (Now) Garmr barks loudly in front of Gnipahellir. The rope will tear and the greedy one will run. |
| fiǫlð veit hón frœða, fram sé ek lengra um ragna rǫk, rǫm sigtíva | Much knows she of-lores, forward see I further about the powers' fate, the strong, of-the-victory-gods | She knows many old things. I see further ahead, to the powers' last fate, the hard one, of the gods of victory. |
| Herfǫðr, Heriafǫðr / Sigfǫðr | Host-father / Victory-father | the Father of Hosts / the Father of Victory |
| Herian, Hárr, Hroptr, Fimbultýr | as in the Norse, nominative | the same; Fimbultýr: the Mighty God |
| seiðr (síða) | seiðr-work | work magic (the note explains) |
| gandr | wand | wand |
| læ | harm | harm, ruin |
| tívorr | left in Norse, meaning unknown | the same |
| valtívar | slain-gods | gods of the slain |
| Gimlé, Niðafiǫll, Iðavǫllr | as in the Norse | the same |
| Frakland, Frakkland | Frakland | the land of the Franks |
| fylkir / gramr / hilmir / iǫfurr / þengill | ruler / lord / prince / prince / prince | king, prince, as the English needs |
| leið at huga ok lengi (lengra) seg: hvat mun enn (meirr) vera æfi mínnar? | Lead to mind and at-length (longer) say: what will still (more) be of-my life? | Think carefully and tell me more: what else will there be in my life? |
| verða at bana (+ dat.) | become as killer | be the death of |
| Verst hyggiom því (B. 24, 40) | Worst think-we of-that | I like that least of all |
| at sógoro | with things-so | like this |
| litr, lit (when they change places) | shape | looks |
| hers oddviti | of-the-host leader | leader of armies |
| hamr | shape | shape |
| skǫp / munat skǫpom vinna | fates / One-will-not the fates beat | fate / No one can win against fate |
| Andvarafors, Andvaranautr | Andvarafors, Andvari's-gift | Andvari's Falls, Andvaranautr |
| linar logi | water's flame | bright fire of the water (the note explains) |
| dís | dís | woman, or dís (plural dísir) for the beings |
| hét (names in prose) | was-called | was named |
| heill at sverða svipon | omens at the swinging of-swords | signs of luck when swords swing |
| Hnikarr, Fengr, Fiǫlnir; Huginn; Gramr | as in the Norse, nominative | the same |
| ship kennings (seglvigg, vágmarr, sætré, hlunnvigg) | sail-steed, wave-horse, sea-tree, roller-steed | the picture kept (the note explains) |
| ið gialla gull ok ið glóðrauða fé, þér verða þeir baugar at bana (B. 9, 20) | the ringing gold and the ember-red treasure, to-you become those rings to death | the ringing gold and the treasure as red as embers, those rings will be the death of you |
| allz þik fróðan kveða ok vel mart vita (B. 12, 14) | since you wise they-call and well much to-know | since people say that you are wise and know a great deal |
| fara til heliar heðan (B. 10, 34, 39) | fare to Hel from-here | go from here to Hel |
| ráða (three senses) | counsel / betray / own, rule | advise / betray / have |
| hvatr, óblauðr | bold, un-soft | bold, brave |
| Óskopnir, Bilrǫst, Riðill | as in the Norse, nominative | the same |
| igða, igðor / Ǫnnur:, Þriðia:, Fiórða: | igða, igðor / The second:, … | bird, birds / The second bird:, … |
| hǫfði skemra láti hann (B. 34, 38) | By-a-head shorter let he | He should make … a head shorter |
| Yggr, Hindarfiall, Sigrdrífa, Vingskornir | as in the Norse, nominative | the same |
| fólkvítr / hǫrgefn / lindar váði | battle-wight / flax-Gefn / the linden's harm | warrior maiden / the lady in linen / the enemy of the linden tree |
| sigrúnar, ǫlrúnar, biargrúnar, brimrúnar, limrúnar, málrúnar, hugrúnar | victory-, ale-, help-, surf-, limb-, speech-, mind-runes | victory, ale, helping, surf, branch, speech, mind runes |
| skaltu kunna / rísta | shall-you know / carve | Learn … / Cut … |
| vetrim, valbǫst | left in Norse, meaning uncertain | the same |
| stafir (blunn-, líkn-) | staves | runes, letters |
| hrælundir | corpse-groves | the same (the note explains) |
| Vanir, Heiddraupnir, Hoddrofnir, Rungnir, Árvakr, Alsvinnr, Gungnir, Auða | as in the Norse, nominative | the same |
| Þat ræð ek þér it fiórða (B. 22–37) | That counsel I you as-the fourth | My fourth piece of advice for you: |
| með bleyði borinn | with cowardice born | a born coward |
| várar | pledges | word, promises |
| vargdropi | wolf-drop | the outlaw's son (the note explains) |
| auðstafir, dólgviðir | wealth-staves, battle-trees | men, fighting men |
| vel skolot (skoloð) nióta (B. 8, 10) | well shall-you have-joy | May you have much joy of |
| Giúka dóttir, Buðla dóttir | Giúki's daughter, Buðli's daughter | the same |
| herglǫtuðr | host-destroyer | destroyer of armies |
| Gothormr, Niflungar, Guðrúnarkviða, Atli | as in the Norse, nominative | the same |
| Gotar / Rín | Goths / the Rhine | the same |
| Þeygi Guðrún gráta mátti … (refrain, Guðr. I 2, 5, 11) | Yet-not Guðrún to-weep was-able | Even so Guðrún could not weep |
| hrør fylkis | the corpse of-the-ruler | the king's body |
| at + accusative (at iǫfur dauðan) | after | now that … is dead, after …'s death |
| Giaflaug, Herborg, Gullrǫnd, Herian | as in the Norse, nominative | the same; Herian: Odin |
| Húnaland, húnskr | Húnaland, Hunnish | the land of the Huns, Hunnish |
| tresk | left in Norse, meaning unknown | left out, "…" |
| málvinr | speech-friend | the friend I used to talk with |
| Herians dís | Herian's dís | Odin's maiden (the note explains) |
| misseri (siau) | half-years (seven) | three and a half years |
| Guðrúnarkviða / Sigurðarkviða in skamma | the lay of-Guðrún / the short lay of-Sigurðr | The Lay of Guðrún / the Short Lay of Sigurðr |
| Ár var, þatz (opening formula) | Early it-was, that | It was long ago. |
| eiða svarna, unnar trygðir (Sig. sk. 17, 20) | oaths sworn, made pledges | the oaths that were sworn and the pledges that were made |
| Guðthormr | Gothormr | Gothormr (as in Brot) |
| sofa lífi | sleep life | sleep one's life away |
| svelta | die | die |
| Rínar málmr | the Rhine's metal | the metal of the Rhine |
| Freys vinr | Frey's friend | the same |
| herbaldr | war-Baldr | god of battle |
| Eino því Hǫgni annsvǫr veitti (Sig. sk. 17, 45) | With-one-thing to-that Hǫgni an-answer gave | Hǫgni had one answer to that |
| langrar gǫngo letia | hold-back from-the-long walk | hold back from the long walk |
| menskǫgul / mǫrk menia | the necklace-Skǫgul / the forest of-necklaces | the lady of the necklace(s) |
| þióðkonungr | king-of-peoples | great king |
| dátt (Sig. sk. 26) | left in Norse, meaning uncertain | left out, "…" |
| salkona | hall-woman | woman of the hall |
| Giúkungar | sons-of-Giúki | sons of Giúki |
| aldri týna (Sig. sk. 51, 62) | life to-lose | lose one's life |
| neit, hlunnblik (Sig. sk. 52, 69) | left in Norse, meaning uncertain | left out, "…" |
| borg (Sig. sk. 65, 66) | stronghold | pyre |
| inn húnski | the Hunnish-man | the man of the Huns |
| Svanhildr, Oddrún, Iónakr, Bikki, Jǫrmunrekkr, Menia | as in the Norse, nominative | the same |
| helvegr | the Hel-road | the road to Hel |
| ef þik vita lystir (Helr. 2, 5, 6) | if you to-know it-pleases | if you want to know it |
| brúðr ór steini / Vár gullz | bride out-of stone / Vár of-gold | woman of the rock / lady of gold |
| her allz viðar | the host of-all wood | the destroyer of every tree |
| Hlymdalir, Skatalundr, Valland, Hildr | as in the Norse, nominative | the same |
| Dráp Niflunga | The killing of the Niflungar | the same |
| ormgarðr | snake-yard | pit of snakes |
| óminnisveig | draught of forgetting | drink of forgetfulness |
| Erpr, Eitill, Vingi, Knefrøðr, Glaumvǫr, Kostbera, Þióðrekr | as in the Norse, nominative | the same |
| hugða ek (telling a dream) | thought I | I dreamt that |
| vera fyr (of dreams) | be for | mean |
| hirðaðu (Guðr. II 28, 31) | care-not | do not … |
| iórbiúg (Guðr. II 24) | horse-bent | left out, "…" |
| lyngfiskr | heather-fish | fish of the heather (the note explains) |
| Grímildr, Hálfr, Valdarr, Iarizleifr, Eymóðr, Iarizskárr, Hlǫðvér, Haddingi, Fívi, Vinbiǫrg, Valbiǫrg | as in the Norse, nominative | the same |
| iarl | jarl | jarl |
| iarknasteinn | precious-stone | precious stone |
| Herkia, Saxi | as in the Norse, nominative | the same |
| hléz (Oddr. 4) | left in Norse, meaning unknown | left out, "…" |
| moldvegr | earth-road | road, ground |
| óskmær | wish-maiden | wish-maiden (the note explains) |
| hringbroti / bauga deilir / sverða deilir | ring-breaker / rings' sharer / swords' sharer | breaker of rings / giver of rings / who gave out swords |
| linnvengis Bil | snake-field's Bil | lady of gold (the note explains) |
| Borgný, Oddrún, Heiðrekr, Vilmundr, Geirmundr, Hlésey; Mornaland | as in the Norse, nominative | the same |
| áringreypr (Atlakv. 1, 3, 16) | hearth-gripping | around the hearth (benches), tight (helmets); the note explains |
| mélgreypr | bit-gripping | that champs its bit |
| valhǫll (Atlakv. 2, 14) | the-slain-hall | the great hall (the note explains) |
| Myrkviðr | as in the Norse, nominative | the forest of Myrkviðr |
| dafar / dafa darraðr, þref | left in Norse, meaning uncertain | left out, "…" |
| liðskiálfar | left in Norse, meaning uncertain | left out, "…" |
| meðr (for menn) | men | people |
| Fiǫrnir, Kiárr, Danpr, Gnitaheiðr | as in the Norse, nominative | the same |
| óneiss (Atlakv. 12, 17) | without-shame | blameless, without reproach |
| rosmofiǫll | the-rosmo-mountains | the … mountains (the note explains) |
| rógmálmr / rógþorn | strife-metal / strife-thorn | the metal over which men fight / spear |
| eyrskár, sigtífa (Atlakv. 29, 31) | eyrskár left in Norse; of-the-victory-gods | left out, "…" |
| hvílbeðiar hulkvir | the-steed of-the-rest-bed | the horse of the bed of rest (the note explains) |
| fiarghús | temple-houses | temples |
| Hialli, Sigtýr, Ullr, Glaumr, Myrkheimr, Buðlungar | as in the Norse, nominative | the same |
| Atlamál in grœnlenzko | the-Atli-speeches the Greenlandic | the Greenland Atlamál |
| þau Hǫgni | they-and-Hǫgni | she and Hǫgni |
| hugða ek, hugðak (Atlam. 14–28) | thought I | I dreamt that |
| munn os mǫrg hefði, yrða ek þik kvikvan, við Gunnarr (Atlam. 17, 21, 22) | word for word | the note says what is uncertain |
| bǫrr skialdar | the-tree of-the-shield | bearer of the shield |
| kvað at orði | spoke in words | spoke up / spoke |
| Bera, Snævarr, Sólarr, Orkningr, Limi | as in the Norse, nominative | the same; fiǫrðr Lima: Limi's fiord |
| þeir Atli | they-and-Atli | Atli and his men |
| orð kvað (þá, hitt) … (Atlam. 37, 39) | words said … | said |
| mægð | marriage-kinship | family one has married into |
| hvergætir | cauldron-keeper | keeper of the cauldron |
| hǫgom vér hálft yrkiom (Atlam. 58) | let-us-hew we half let-us-work | left out, "…" |
| Beiti, Vingi | as in the Norse, nominative | the same |
| dagmegir (Atlam. 65) | the-day-lads | the men of the household |
| ilkvistir | sole-twigs | toes |
| stórhuguð, kapsvinna | great-minded, violently-wise | proud, of fierce purpose |
| manni (Atlam. 70) | with-bondwomen | with serving women |
| dylia mun(k) þik eigi, dóttir Grímil(l)dar (Atlam. 80, 91) | hide-from will-I you not, (the) daughter of-Grímhildr | will not hide it from you; Grímhildr's daughter |
| sem þú sízt skyldir (Atlam. 82, 85) | as you least should | as you least of all should have done |
| Hniflungr | Hniflung | the young Hniflung |
| Lýgr þú nú (Atlam. 97, 102) | Lie you now | Now you are lying |
| hersir | chieftain | chieftain |
| inn húnski (Atlam. 100) | the Hunnish-man | the man of the Huns |
| þrámæli | defiant-talk | defiant words |
| Iǫrmunrekkr, Iǫrmunrekr | Jǫrmunrekkr | the same |
| Hamðir, Sǫrli, Randvér, Erpr (son of Iónakr) | as in the Norse, nominative | the same |
| inn hugomstóri | the great-of-mind | proud (Hamðir) |
| hvítom ok svǫrtom á hervegi, grám, gangtǫmom, Gotna hrossom (Guðrhv. 2, Hamð. 3) | with-white and black on the-army-road, grey, tame-in-gait, horses of-the-Goths | order of the English free; hervegr: army road |
| bœkr inar bláhvíto (Guðrhv. 4, Hamð. 7) | coverlets the blue-white | coverlets, white and blue |
| á tái | on the-path | on the path before the house |
| Goððióð | the-Goth-people | the people of the Goths |
| hvǫt | urging | urging |
| Hróðrglǫð | as in the Norse, nominative | the same |
| trýtti æ trǫno hvǫt (Hamð. 17) | trýtti ever of-the-crane the-urging | left out, "…" |
| brǫnga (Hamð. 20), hléð (Hamð. 22) | left in Norse, meaning uncertain | left out, "…" |
| kvistskæða (Hamð. 5) | the twig-harming-one | the one who hurts the branches |
| grey norna | the-dogs of-the-norns | the same |
| Sigurðr of himself in the third person | kept | kept where English bears it, else "I, me" |

Dwarf names: `l` gives the English sense where it is fairly clear, `i` keeps the Norse form; the glossary explains.
Cross-references in notes use Bugge's numbers, the ones in the margin.
