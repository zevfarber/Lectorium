# Táin Bó Cúailnge — conventions

Set up 2026-12-23 at the owner's request (thread "Queue the Táin Bó Cúailnge"). These rules hold for every part until a
published part or the owner changes them; copy new house renderings in at the end.

## The edition
- **Version:** the Book of Leinster (LL; written about 1160), the one full, continuous telling, from the Pillow Talk to the fight of
  the bulls. The older version (Lebor na hUidre, Yellow Book of Lecan) is not used, not even to mend a line, except where
  Windisch himself prints it in his text.
- **Edition:** Ernst Windisch, *Die altirische Heldensage Táin bó Cúalnge nach dem Buch von Leinster* (Leipzig: S. Hirzel,
  1905). The Irish is on the odd pages 3–911, 6,212 numbered lines; his German faces it on the even pages. Page 435 is
  only his preface to the fight with Fer Diad. Record: `../text-sources.json`.
- **Pages:** `source/pages/nNNNN.jpg`, n = printed page + 101 (1882 × 3115 pixels). `source/raw/windisch1905-ocr.txt` is the
  machine-read text of pp. 1–1120, German, notes and word-list included.
- **Passages not from LL.** LL has lost a leaf after its p. 74 (Windisch pp. 299–315) and lacks shorter stretches (among
  them parts of pp. 551–561, 637–639 and 787–821). Windisch prints these from later copies, mostly the Stowe manuscript (St.), in later
  spelling (dh, gh, bh, agus). The running head names the manuscript: where it has no "LL.", check the notes. We print
  what he prints. The first unit of such a stretch says so in its note ("A leaf is missing here from the Book of Leinster;
  these lines come from a later copy, in later spelling"), and the first unit after it says that LL resumes.

## The text (print → established text)
- Only the large type above the short rule. Drop the running head, line numbers, small raised note numbers, manuscript page
  references in brackets, "(I.)"-style section and paragraph numbers, and headings that stand wholly in parentheses (Windisch's own).
  Headings without parentheses ("Incipit Táin bó Cualnge.", "Comrád chindcherchaille.") are in the manuscript: keep each as
  its own paragraph.
- Letter for letter otherwise: length marks where printed (they are irregular; that is not an error), æ and ǽ, dotted ḟ and
  ṡ, ṅ with its dot, capitals and punctuation as printed. No dotless ı. Italics (letters Windisch supplied for the scribe's
  abbreviations) are not shown.
- **7 → ocus** (Ocus at the start of a sentence), **.i. → idón**: written out, because the reader taps and says words. In the stretches from later
  copies, where the print's own spelled-out word is agus, 7 → agus.
- **( )** letters or words Windisch adds: keep them, drop the brackets. **[ ]** what he strikes out: leave it out. Log both; a whole
  word added or struck is mentioned in the unit's note.
- Line-end hyphens are joined; hyphens inside a word are kept (n-oen, t-sluag, lat-su). A hyphen at a line end before an
  emphatic ending (-sa, -su, -som, -si) or after n-, t-, h- is a real hyphen: keep it.
- **Speech** gets our “ ”, outside the comma or stop as the sense needs: “Fírbriathar, a ingen,” bar Ailill, “is maith ben ben dagfir.”
  No other punctuation is added, except by pipeline README rule 5 (a mark clearly dropped).
- **Verse:** each printed verse line is a line; a stanza is a block. The word or letter after a poem's last line that only repeats its
  opening ("D." for Damb-ró, "Cinnus.") is the scribe's sign that the poem is over: leave it out and log it.
- **Numbers.** Roman numerals (xx., .l., c.) stay as printed letters without their points; the unit's note and the glossary entry give the
  number word in Irish (e.g. "l — coíca 'fifty'"). Never write an Arabic figure.
- Clear misprints: pipeline README rule 5b.

### Windisch's corrections (pp. 1113–1115; images source/raw/windisch1905-p1113.jpg … p1115.jpg)
He compared his printed text with the manuscript facsimile again. Apply these silently in the established text (they are the edition's own final readings)
and log them. Check the wording on the image; a dotted letter is easy to miss.
- 223 slúag · 245 da tá · 264 do banchuireo · 440 airríg · 442 tricha · 482 ardat tágadar · 495 and 689 reman stays (not struck out) ·
  711 furri · 717 Ailill · 747 di a íarthur (di goes with tarlaic) · 748 trian · 898 and 906 Follomain · 900 ecraiscid (one word) ·
  976 liathroite · 1039 do thíctu · 1064 gabail · 1098 na harm · 1119 don trescarput · 1169 a phopa Conaill · 1306 cechtar ·
  1318 innili · 1343 iarum · 1416 a gillai · 1459 and 1461 fri · 1490 foclassa búrach · 1495 daig ar dot-roset ·
  1617 and 1625 ócthigerna · 1646 ocus for is "and" · 1677 cidam · 1884 Ḟergusa · 1885 itúsa · 1944 Is and (for Ocus and) · 2009 co mor ·
  2076 d'ḟúapairt · 2149 mac Ḟir bend · 2447 inn aidchi sin · 2592 cach n-alt · 2734 barruachtur · 2751 cathetarnaid ·
  2894 Ailella ocus Medba · 2972 i n-dúnud · 2983 Ailella · 3053 and 3721 noco · 3231 mac ṅ-Damain · 3242 see image · 3250 rachúaid ·
  3254 and 3266 rapad · 3713 rapa · 3380 anaill · 3452 in fáth (f without dot) · 3725 srebraide · 3775 Ó thánic ·
  3807 ff. gora, goro (one word) · 3963 da rochar · 4334 and 4380 oac féinne · 4342 dá lámaib · 4428 atrácht · 4523 one N only: Niamglonnaig struck out ·
  4552 básed · 4563 Gárig · 4618 ra gabastar · 4665 miḟurtacht · 4950 first ḟeinne without length mark · 5017 ar Maig ǽ · 5054 a Ḟergais ·
  5253 rí fosta Fernmaige · 5285 na laim · 5531 (mac) tri m-brugad · 5669 comair · 5905 trí · 5969 atbert-sum · 6012 trí bhithin ·
  6060 remum-sa · 6184 Cruachna ǽ.
- Lines 11, 24, 31, 53, 57, 87, 122, 130, 217: hErend (not hErenn). Line 288 Cuchulaind, 3744 Conculaind.
- No length mark, though printed: cet 169, 436–442, 518, 1063; no 667–699, 773; Cuchulaind 672, 681, 683, 785; Cualnge 403; bo C. 1066;
  in t-ṡluaig 2005; sluagad 414; gabail 431.
- Only "perhaps", so NOT applied (mention in a note if it helps): 200, 1388, 3820, 5066. Lines 2963, 1803 and 4202 only describe the manuscript.
- His line count skips 397–399 and has one line too many at 830–835: do not look for missing text there.

## Establishing a part
Two readers who see neither each other nor the OCR (A strongest model, B Sonnet), then a three-way comparison with the OCR; every
difference settled on an enlarged crop and logged. Length marks and dots are where readers slip: look at them on the crop,
do not reason them out from a dictionary. Where another line spells the word differently, that is the scribe, not an error.

## Units and translation
- **Unit:** in prose a sentence (a speech with its "bar Ailill" is one unit); a long chain is cut at its strongest pause, at about thirty
  words. In verse a stanza of four short lines is one unit; a longer stanza is cut in half at the sense. Catalogues (the muster, the place-names,
  the arming) are cut into natural groups, never abridged.
- **`l` (literal):** Irish order as far as English bears it: verb first where it can be heard ("Went-they then"), "is" fronting kept ("It-is he who…"),
  possession as "is at/with", conjugated prepositions unpacked ("to-him", "on-her"), compounds hyphenated ("pillow-talk"). Never gibberish.
- **`i` (idiomatic):** on every unit. Strong, plain storytelling English, a little old-fashioned, with the teller's dry humour. The
  heaped-up alliterating adjectives are the style: keep the heap in `i`, thinned only where English would collapse. Verse in `i` keeps its lines, without rhyme.
- **Never bowdlerize:** beheadings, wounds, Medb's offers of her own body, the warp-spasm. Translate what is there.
- **`n` (notes):** what a tutor would point at, briefly: changes at the front of a word (lenition, the n- and h- before vowels), verb-first order,
  the copula is against atá, infixed pronouns, verbs built with ro/ra, old and new forms side by side (Middle Irish mixes them). "You'll see
  this constantly" the first few times, then a nudge. Culture: cumal (a slave-woman as a unit of value), geis, fosterage, single combat at the
  ford, the Ulstermen's pangs, ogam, the síd. Place-names that the story explains: say what the name means.
- **Uncertain words** are many (the scribe himself was guessing at some). Say "meaning uncertain; perhaps …" and never hide it. The chanted obscure
  passages (rosc) are translated as far as they go, with a note.
- **Sole source:** the Irish. Aids: Windisch's word-list (pp. 913–1104) and German (meaning check only); the dictionaries of the Royal Irish
  Academy for meanings; Thurneysen's Handbuch (1909) for grammar. No English translation of the Táin is opened, old or new, while drafting
  (Dunn, Faraday, Hull, Gregory; O'Rahilly, Kinsella, Carson). Several are famous: if an English phrase arrives fully formed, rebuild it.
- **Glossary** (`tain-glossary.json`, flat `{form: entry}`): every form, lowercased, hyphenated forms whole; entry = "dictionary form — meaning
  (case/tense/person; what the changed first letter shows)". 100% coverage is gated. Where a form has two uses in the text, give both.

## Names
In `t` as printed. In `l` and `i` one form throughout, the usual Old Irish one:
Cú Chulainn · Medb · Ailill · Fergus (mac Róich) · Conchobar · Fer Diad · Láeg · Findabair · Lugaid · Cormac Cond Longas · Dubthach ·
Conall Cernach · Lóegaire · Súaltaim · Deichtire · Scáthach · Aífe · the Morrígan · Lug · Etarcomol · Nath Crantail · Fer Báeth · Lóch ·
Cethern · Fíngin · Mac Roth · Dáire mac Fiachna · Findbennach (the White-horned) · Donn Cúailnge (the Brown Bull of Cúailnge) ·
Ulster / the Ulstermen (Ulaid) · Connacht · the men of Ireland (fir hÉrenn) · Emain Macha · Crúachan · Cúailnge · Mag Muirthemne.
On a name's first appearance its note gives a rough modern-letter pronunciation, marked "roughly" (Medb: roughly "Methv", th as in *this*).
Epithets are translated in the note (Cú Chulainn "the Hound of Culann").

## Honesty note (part 001, in `about`)
Two or three sentences: the tale is far older than this copy; this is the version one scribe wrote into the Book of Leinster about 1160, as
printed in 1905; the spelling is irregular and some words are best guesses. Mention that the scribe ends (part 069) by saying in Irish that it is to be kept
exactly, and in Latin that he himself does not believe a good deal of it.

## Pronunciation and audio
One convention: the spelling read with the sounds of early Irish (Thurneysen 1909), stress on the first syllable. `langCode` is null. No audio yet;
when the owner wants it, choose the voice by the phoneme check (`phone_score.py`). The run never builds audio.

## House renderings (fixed before drafting; runs add to them)
| Irish | `l` | `i` |
|---|---|---|
| bar / ar X | said X | said X |
| fir hErend | the men of-Ireland | the men of Ireland |
| ocus | and | and (or nothing) |
| iar sin / and-sin | after that / then | then |
| comrád chindcherchaille | pillow-talk (cherchaill = pillow) | the pillow talk |
| ces Ulad / noenden | sickness of-the-Ulstermen | the pangs of the Ulstermen |
| riastrad | contortion | the warping (never "warp-spasm") |
| gae bulga | gae bulga | the gae bulga (left in Irish; what it means is unknown) |
| láech / curad | warrior / champion | warrior / champion |
| gilla / ara | lad / charioteer | lad / charioteer |
| fír fer | truth of-men | fair play (note: the rule of single combat) |
| tarb / Dond Cualnge | bull / Brown-one of-Cúailnge | bull / the Brown Bull of Cúailnge |
| omm (maith omm) | indeed | true enough / indeed |
| rath ocus tidnacul | grace and giving | favours and gifts |
| (ar) (ban)tincur mná | (on) goods of-a-wife / woman-goods | (living on) a wife’s own goods |
| coibche | bride-gift | bride-gift (what the man pays; here Medb pays it) |
| eneclann / díri | honour-price / compensation | honour-price / fine |
| cumal | slave-woman | slave-woman (note: also a unit of value) |
| cóiced | a fifth | province |
| amus / rígamus | mercenary / royal-mercenary | soldier / king’s fighter |
| findruine | findruine | findruine (left in Irish; a pale precious metal) |
| Crúachu, Crúachan | Crúachu / Crúachan | Crúachu / Crúachan (as the line has it) |
| maith (noun), seóit, móine, indmassa | goods; treasures, possessions, wealth | wealth; treasures, goods, riches |
| Dond Cualnge (after its first naming) | the-Brown-one of-Cúailnge | the Brown Bull of Cúailnge, the Brown Bull (Donn Cúailnge only where the name itself is given) |
| echlach | messenger | messenger |
| samaisc | heifer | heifer |
| sét | treasure | treasure |
| ar áis / ar écin | by consent / by force | freely / by force |
| trícha cét | thirty hundred | district (note once: thirty hundreds) |
| carpat tri secht cumal | a chariot of-three seven slave-women | a chariot to the value of three times seven slave-women |
| ces (noínden) | sickness (of-childbed-days) | the pangs |
| banḟáid | woman-seer | seeress |
| forderg / ruad | very-red / red | deep red / blood-red |
| cia ḟacci ar slúag | how see-you our host? | how does our army look to you? |
| ríastarde | the contorted-one | the Warped One |
| síd | síd | síd (left in Irish) |
| Mane (print) | Maine | Maine |
| lorg | troop | troop |
| place-names (the route, 005) | the clear parts translated; a name whose meaning is uncertain stays Irish | the Irish name (English only for the Shannon, Slane, north and south) |
| Slechta | the-Hewings | Slechta, the Hewings |
| Galian | the Galian | the Galian |
| slúagad | hosting | march (sometimes hosting) |
| airrí | under-king | under-king |
| mairg | woe | it is an evil thing / woe |
| mac n-Usnig | the sons of-Usnech | the sons of Usnech |
| gérmenma | sharp-thought | sharp thought |
| popa | master | father (Súaltach); old friend (to Láeg) |
| id | ring | ring |
| coirthe | pillar-stone | standing stone |
| bandáil, comdáil, herus | woman-tryst, meeting, tryst | tryst, meeting |
| sáraigid / sárugud | slight / slighting | slight |
| ardmes, airdmes | estimate | reckoning |
| mesc | confused | muddled |
| búaid + gen. | victory of-X | best in X |
| rígnia | royal-warrior | royal champion |
| gabul; benn | fork; point | fork; prong (in the lay also point) |
| clár clé | left board | left side-board |
| coscur | trophy | trophy |
| geiss | taboo | forbidden |
| co bráth | till doom | until doomsday |
| minbruan ocus minscomart | small-crumbs and small-smashing | splinters and smithereens |
| briscbruan ocus minscomart | brittle-crumbs and small-smashing | matchwood and smithereens |
| brathlecc bidbad | the slab-of-doom of enemies | the judgement stone of enemies |
| cath dobérad dóib, reme no maissed, ocus ní fair no ráinfithe | battle he-would-give to-them, before-him it-would-break, and not on-him would-be-routed | he would give them battle, and they would break before him, and the rout would not be his |
| ceist didiu | question then | the question is, then: |
| liach a écnach na écmais | a-grief his reviling in-his absence | it is a pity to speak ill of him when he is not here |
| dalta | foster-son | foster-son |
| doilig, dulgium | hard, harder | troublesome |
| serrite | sprite | sprite |
| maccrad | boy-troop | boy-troop |
| mac bec | the boy little | the little boy |
| fáesam, commairge | protection, safeguard (“on”) | protection, safeguard (“under”) |
| airmirt | ban | ban |
| ánruth | champion | champion |
| bunsach | staff | toy spear |
| faidche | green | green |
| ataimem | we grant it | we agree to it |
| no-bar-beraid fóe | carry-yourselves under-him | go for him |
| the closing sentence of the boyhood tales (011, 64–67) | as in 011 | keep the wording of 011 |
| cerd | smith | smith |
| árchú | slaughter-hound | slaughter-hound |
| cluiche puill | the-game of-the-hole | the hole game |
| slichtlorg | track | track |
| dálaid (dális, dalastar, ra dál) | appoints | tells to come after / is to come after |
| dún, dúnad; cathair (the smith's house) | fort; city | stronghold; city |
| na gabtib rointi | in-his pieces divided | in scattered pieces |
| popa (to Culann, Conchobar) | master | father |
| breith brithe (rucais, bertha) | to give judgement | to give judgement |
| gasced / airm do gabail | take arms | take arms |
| Féne | the Féni | the Féni |
| diṅgbail | my match | what is fit for me |
| fulgetar dó, ro ḟulṅgetar dó | held-out for-him | held out for him |
| fergeilt | grass-pasture | grass |
| buaid n-eṅgnama | victory of-prowess | best in feats of arms |
| airm co n-gab sút; sed écin | arms has-taken that-one?; it-is necessity | is it arms that he has taken, that one there?; he has, to be sure |
| foraire; Áth na Foraire | watch; the-Ford of-the Watch | watch; Áth na Foraire, the Ford of the Watch |
| maccáin | laddie | laddie |
| Fertais Locha Echtrand | Fertais Locha Echtrann | Fertais Locha Echtrann |
| co brunni ṁ-brátha | till the-breast of-doom | until doomsday |
| Meic Nechtain Scene | the-Sons of-Nechta Scéne | the sons of Nechta Scéne |
| mairg atbir ón | woe that-you-say that | it is an evil thing you say |
| cóir duit arechus dúin | right for-you heed for-us | you ought to be on your guard with that man |
| midlachda tánac | cowardly I-came | you have come like a coward |
| deil cliss; manáis; crúisech neme | rod of-the-feat; broad-spear; spear of-venom | feat-rod; broad spear; spear of venom |
| rothmol corcarda / corcra | a-wheel-ball crimson | one round crimson ball |
| pettai no aigi chena | pets or deer only | pets, or only deer |
| ceird bic / máir | a-feat little / great | a small / great feat |
| frithalter | he-is-met | he is met and seen to |
| óic Ulad | the-young-warriors of-the-Ulstermen | the young warriors of Ulster |
| mac imlesan; tibre | son-of-iris; tibre | pupil; spot (uncertain) |
| in Mórrigu | the Morrígan | the Morrígan |
| robud; fatchius | warning; caution | warning; be on (one's) guard |
| taball | sling | sling |
| dofuit la / fri | falls with / against | falls by (his hand) |
| crutti cáinbili | the-Harpers Cáinbili | the Cáinbili harpers |
| togmall | togmall | togmall (left in Irish; which animal is uncertain) |
| búada (of the bull) | virtues | virtues |
| crandord | humming | deep music |
| airtraig (uncertain) | shores | shores |
| amdabach | roof of shields | roof of shields |
| dunad ocus longphort | camp and quarters | camp and quarters |
| les, lías, machad | enclosure, byre, yard | fold, byre, yard |
| coma | terms | terms |
| imdentar / imdenta | let-be-assessed | set the price |
| ócthigern | young-lord | lordling |
| crantabaill | staff-sling | sling |
| ar galaib oenḟir | in feats of-one-man | in single combat |
| celi-siu, chéli-se | vassal | (whose) man |
| blechtach / sescach | milch-stock / dry-stock | milch cattle / dry cattle |
| caincomrac | fair-meeting | friendship |
| torandchless | thunder-feat | thunder-feat |
| cumala ocus banmogaid | slave-women and woman-slaves | slave-women and bondmaids |
| cuir, glinni, ratha, trebairi | contracts, guarantees, bonds, sureties | contracts, guarantees, bonds, sureties |
| ceist didiu (standing alone) | question then | that is the question, then |
| popa (to Fergus) | master | master |
| buanbach | buanbach | buanbach (left in Irish; a board game) |
| fotalbéim, faebarbéim, muadalbéim | long-blow, edge-blow, middle-blow | long blow, edge-blow, middle-blow |
| do duit i fecht sa | off to-you in time this | off with you now |
| do choscur ocus do chommaidim | your trophy and your boasting | the trophy of you and the boast of you |
| siabarda | devilish | devilish |
| ar bith t'imdegla | because of your protecting | to protect you |
| assec cona thasséc | restoring with its giving-back | with every restoring goes the giving back |
| bir culind | spit of-holly | spit of holly |
| i rói madma ocus techid | in a-way of-breaking and of-flight | in rout and in flight |
| fíal, féile | seemly, seemlier | seemly, seemlier |
| cian gar | far near | for as long or as short |
| máidim … fri | boasting against | taunt with |
| táthbéim | side-blow | side-blow (uncertain) |
| rót n-urchair | a-length of-a-cast | a full cast |
| clettín | little-dart | little dart |
| certgæ | short-spear | short spear |
| cáinte | satirist | satirist |
| Áth Sólomṡét | the-Ford of-Quick-Treasure | Áth Sólomṡét, the Ford of the Quick Treasure |
| ubullchless, foenchless, tétchless, rothchless | apple-feat, slant-feat, rope-feat, wheel-feat | apple-feat, slanted shield-feat, rope-feat, wheel-feat |
| ích n-errid | salmon-leap of-a-chariot-warrior | hero’s salmon-leap |
| ic folmaisi gona | at attempting of-wounding | trying to kill |
| command, caratrad, comaltas, cairdes | fellowship, friendship, fosterage, alliance | fellowship, friendship, fosterage, alliance |
| mallacht a chommaind … fair | a-curse of-his fellowship … on-him | the curse of his fellowship … be on him |
| gaibes láim for a chuit | takes a-hand on his share | has a hand in serving his food |
| atáthar ag a rádha fri | they-are at its saying to | they are telling |
| ulcha smertha | beard of-smearing | smeared beard |
| ascid | boon | boon |
| teilg traigid | let-go a-foot | draw back a foot |
| sod, saidhi | bitch | bitch |
| Áth Traiged | the-Ford of-the-Foot | Áth Traiged, the Ford of the Foot |
| fírbreth | true-judgement | true ruling |
| dee ocus andee | gods and not-gods | gods and not-gods |
| gæ Aife | the spear of-Aífe | the spear of Aífe |
| Áth Cró | the-Ford of-Gore | Áth Cró, the Ford of Gore |
| cuillend (uncertain) | destruction | destruction |
| Breslech Maige Murthemne; in Breslech Mór | the-Slaughter of-Mag Muirthemne; the Slaughter great | the Slaughter of Mag Muirthemne; the Great Slaughter |
| geniti glinni | spectres of-valley | the spectres of the valley |
| thromthoirthim cotulta | heavy-fit of-sleep | heavy fit of sleep |
| rothnúall corcra (uncertain) | a-wheel-ball crimson | one round crimson ball |
| a trí comlín | their three equal-numbers | three times their own number |
| carpat serda | the chariot bladed | the scythed chariot |
| catha ocus comraic ocus comlaind | of-battle and of-combat and of-contest | of battle and combat and contest (keep the order of the line) |
| teora búada araidechta | three victories of-charioteering | the three mastering feats of charioteering |
| innell chró Bodba | the instrument of-the-pen of-Bodb | the engine of the Bodb’s fold |
| colg dét | sword of-tooth | tooth-hilted sword |
| fúathbróc, fúathróc | apron | apron |
| riastarda | was-contorted | warping, was warped |
| cuach cera (meaning unknown) | a-cup cera | cuach cera (left in Irish) |
| Seisrech bresslige | the-Six-Bed of-the-Slaughter | the Six-Bed of the Slaughter |
| Imṡlige Glennamnach | the-Hewing of-Glennamnach | the Hewing of Glennamnach |
| in Cath for Gáric ocus Irgáirich | the Battle on Gárech and Irgárech | the Battle on Gárech and Irgárech |
| caindle bodba; circul ṁ-bodba | candles, circle of-the-Bodb | the candles, the circle of the Bodb |
| birchruadib | hard-spits | hard points |
| dírime na tána | uncountable-thing of-the Cattle-Raid | the uncounted things of the Cattle-Raid |
| úaburdelb drúidechta | the-proud-shape of-druidry | the haughty shape of druidry |
| damdabach scíath | a-vat of-shields | roof of shields |
| dillat óenaig | clothing of-assembly | festival clothes |
| Dubthach Dael / Dóel; Dóelteṅga | Dubthach Dael; Beetle-Tongue | Dubthach Dael / Dóel (as the line has it); Beetle-Tongue |
| foendelach | wanderer | wanderer |
| cathetarnaid | ambush | ambush |
| Carpat serda connice sin | The Chariot Scythed as-far-as that | The Scythed Chariot, as far as that |
| Imroll Belaig Eoin | the-Misthrow of-Belach Eóin | the Misthrow of Belach Eóin |
| Tuige im Thamon; Áth Tamuin | a-Covering about Tamun; the-Ford of-Tamun | the Covering of Tamun; Áth Tamuin, the Ford of Tamun |
| cimbid (the man sent to the ford to die) | prisoner | victim |
| teichid re | flees before | runs from |
| Ferchu Loṅgsech; Cinnit Ferchon | Ferchú the-Exile; the-Cinnit of-Ferchú | Ferchú the Exile; the Cinnit of Ferchú (left in Irish) |
| ac fostúd ocus ac immḟuirech | at holding and at delaying | holding and delaying |
| Comrac Clainne Calatín | the-Combat of-the-Clan of-Calatín | the Combat of the Clan of Calatín |
| neim | venom | poison |
| ria cind nómaide | before the-end of-nine-days | before nine days are out |
| intiuch Bhodbha | sheath of-Bodb | sheath of the Bodb |
| ell chondailbi | surge of-kin-love | surge of love for his own kin |
| Fiachu, Fiacho, Fiacha mac Firaba | Fiachu son of-Firaba | Fiachu son of Firaba |
| fiach (Glas's cry; Medb, Fergus) | Fiach; debt | Fiach; debt |
| Fuil Iairn | Fuil Iairn | Fuil Iairn (note: Blood of Iron) |
| Comrac Ḟir Diad | the-Combat of-Fer Diad | the Combat of Fer Diad |
| Fir Domnann | the-Men of-Domnann | the Fir Domnann (left in Irish) |
| oenmumme | one-foster-mother | the same foster-mother |
| coṅganchnessach | horn-skinned | (had) a skin of horn |
| áer; glám dícend | satire; reviling dícend | satire; glám dícend (left in Irish) |
| árach; ráth; cor (Fer Diad's bargain) | bond; surety; guarantor | bond; surety; guarantor |
| lám (in a bargain) | hand | surety |
| cluiche na n-átha | the-game of-the fords | the game of the fords |
| ma-ra-batar dó | for-which-they-were to-him | what they wanted him for |
| ail ocus anim ocus athis | blame and blemish and disgrace | blame and blemish and disgrace |
| cathrói | battlefield | battlefield |
| trommchoblach (uncertain) | heavy-voice | heavy voice |
| is suail nach fatha conais | it-is little that-not a-cause of-strife | it is very nearly a cause of strife |
| locherthair | will-be-mangled | will be mangled |
| pupall (of a chariot) | tent | canopy |
| forbhfer frithalma | serving-man of-attendance | serving-man in attendance |
| maccáemi | youths | youths |
| crua; airrthe; aillsiu; conugud (unknown) | left in Irish | crua; otherwise … |
| na tair chucum | not come towards-me | do not come to me |
| lat-su do roga gascid chaidchi (indiu) | with-you your choice of-weapons till-night (today) | the choice of weapons is yours until night (today) |
| ga gasced ar a ragam | what weapon on which we-shall-go | to what weapons shall we go |
| airigthi gascid | choice-feats of-weapons | choice feats of arms |
| Srubdaire, Srub Dare | Srub Daire | Srub Daire |
| scurem de ṡodain badesta | let-us-stop from that now | let us stop that now |
| scurem ám écin, ma thanic a thrath | let-us-stop indeed surely, if has-come its time | let us stop, to be sure, if the time has come |
| á dorblas na matne muche go tráth funid nóna | from the-half-light of-the morning early till the-hour of-setting of-evening | from the half-light of early morning till the hour of evening sunset |
| i n-oenscur; ic oentenid | in one-paddock; at one-fire | in one paddock; at one fire |
| murniucha, murnecha (unknown) | left in Irish | … |
| tortbullecha (first half uncertain) | mighty-striking | hard-smiting |
| lomthru | bare-doomed | utterly doomed |
| comall ṅ-gáith (uncertain) | fulfilment of-the-wise | fulfilment of the wise |
| leborscíath | long-shield | long shield |
| cluchi inn átha | the-game of-the ford | the game of the ford |
| ba sé dlús n-imaric daronsatar | was it the-closeness of-fighting they-made | they fought at such close quarters |
| do thetarrachtain a chind do bualad | to reach his head to strike | trying to get at his head, to strike it |
| a ṡiriti ṡiabarthi bic | O sprite bewitched little | you bewitched little sprite |
| colg dét | sword of-teeth | tooth-hilted sword |
| fuathbróic; muadchloich | apron; noble-stone | apron; noble stone |
| sidhchairdi, carait ṡídhchaire | síd-friends | friends of the síd |
| féth fiada | féth fiada | left in Irish (the spell of invisibility) |
| indell / indioll in gæ bulga | the-setting of-the gae bulga | setting, making ready the gae bulga |
| tre ladhair a choisi | through the-fork of-his foot | in the fork of the toes of his foot |
| a indioll ar n-dul ón gæ bulga | its setting after going from-the gae bulga | that the gae bulga had lost its setting |
| béim din scíath | a-stroke of-the shield | thrust his shield |
| iar n-assu | after ease | too late |
| (go m-bad) ra áth a tuáid; aníar | with-the ford from-the north; from-the-west | on the north side of the ford; on the west side |
| mórmenma, menma mór | great-spirit, spirit great | high spirit |
| ac écáine ocus ac airchisecht | at lamenting and at grieving | lamenting and grieving |
| ba dirsan / dursan dait | was sad for-you | it was sad for you |
| go brunni ṁ-brátha ocus betha | till the-breast of-doom and of-life | until doomsday and the end of life |
| Dursan a éo óir | sad, O brooch of-gold | Sad it is, O brooch of gold |
| trecun | abandoning | forsaking |
| Oenḟer Aife | the-One-Man of-Aífe | the One Man of Aífe |
| fadbaigid | strips | strips |
| gat im ganem | a-withe about sand | a withe tied round sand |
| Cluchi cach gáine cach, go roich Fer diad issin n-áth | a-game each, a-sport each, till came Fer Diad into-the ford | A game was each, a sport was each, till Fer Diad came into the ford |
| tri díríme na tána | three uncountable-things of-the Cattle-Raid | three uncounted things of the Cattle-Raid |
| cró cotaig; cath cró | fold of-covenant; battle-fold | a fold of covenant; the battle-fold |
| aided | violent-death | death |
| fuil, pl. fuli / fuile (Cethern) | bloody-wound(s) | bloody wound(s) |
| fáthliaig | seer-doctor | seer-doctor |
| leiges, liaig | doctoring, doctor | to doctor, doctor |
| derglomnocht (Cethern) | red-bare-naked | red and stark naked |
| cned, crécht, álad | stab, cut, wound | stab, cut, wound |
| Fecha latt dam in fuil-seo no, a mo phopa Fingin | look with-you for-me the bloody-wound this too, O my master Fíngin | Look at this bloody wound for me too, master Fíngin |
| Ra-ta-fetammar in dís sain ale | we-know-them the pair that then | we know those two, then |
| ba buaid ocus coscur ocus commaidium leo, gea dofæthaiste-su da lamaib | was a-victory and a-trophy and a-boast with-them, though you-should-fall by-their hands | they would have thought it a victory and a trophy and a boast if you had fallen by their hands |
| ba duthracht leo, gea … | was a-wish with-them, though … | it was their wish that you should fall … |
| sainmuntir | special-household | household troop |
| Fuli tana | The-Bloody-Wounds of-the-Cattle-Raid | The Bloody Wounds of the Cattle-Raid |
| smirammair | marrow-vat | vat of marrow |
| dergleges | red-healing | red healing |
| imscing (for imscimm) | mantle | mantle |
| Caladgleo Cethirn | the-Calad-Fight of-Cethern | the Hard Fight of Cethern |
| Fiacalgleo Fintain; Ruadrucce Mind; Bángleo Rochada | the-Tooth-Fight of-Fintan; the-Red-Shame of-Menn; the-White-Fight of-Rochad | the Tooth-Fight of Fintan; the Red Shame of Menn; the White Fight of Rochad |
| Airecur n-arad (uncertain) | the-Airecur of-the-charioteers | the Airecur of the Charioteers |
| gæ for renn ocus gæ for erlond | a-spear on the-point and a-spear on the-butt | a head at the point and a head at the butt |
| nar bad athis do X dunad ocus longphort d’ḟalmugud dó | that-not would-be a-disgrace to X camp and quarters to-empty for-him | that it would be no disgrace to X if the camp and quarters were emptied for him |
| for Gárig ocus Ilgarig | on Gárech and Irgárech | on Gárech and Irgárech |
| Mellgleo n-Íliach (mell “lump, ball”) | the-Lump-Fight of-Iliach | the Lump-Fight of Iliach |
| Oislige / Ossligi Amargin (uncertain) | the-Oislige of-Amargin | the Oislige of Amargin |
| clocha ocus corthi ocus táthlecca | stones, standing-stones, flagstones | stones and standing stones and great flagstones |
| diburgun (with stones) | throwing | throwing (shooting, with weapons and slings) |
| Cú rúi, gen. Chonruí; Amairgin / Amargin; Cruthni | Cú Rúi; Amargin; the-Cruthin | Cú Rúi; Amargin; the Cruthin |
| scuir; miḟurtacht | stop!; harm-help | stop!; the reverse of help |
| Sírrobud Sualtaim | the-Long-Warning of-Súaltaim | the Long Warning of Súaltaim |
| Fir gontair, mna berdair, bæ aegdair, a Ultu | men are-struck-down, women are-carried-off, cows are-driven, O Ulstermen | Men are being struck down, women borne off, cows driven away, you men of Ulster! |
| ba leór leis | was enough with-him | what would content him |
| lecc na n-gíall | the-flagstone of-the hostages | the Stone of the Hostages |
| stúaga urchuill (uncertain) | hoops of-hindrance | hoops of hindrance |
| dunadgnuis; tulmong | fort-face; forehead-hair | wide face; forelock (of the earth, the world) |
| Findchad Fer bend uma | Findchad Man of-Horns of-bronze | Findchad, the Man with Horns of Bronze |
| co X co a Y (the muster, 053–054) | to X to his Y | to X at his Y |
| inber; tochur | river-mouth; causeway | river-mouth; causeway |
| Bolg, Builg (without Fir) | Bolg | the Bolg (note: the Fir Bolg) |
| briugu; costud a ríg | hospitaller; the-gathering of-their king | hospitaller; to gather to their king |
| Áth Féinne | the-Ford of-the-War-Band | Áth Féinne, the Ford of the War-Band |
| carpdech n-imrindi | of-chariot-fighters bristling-with-points | chariot-fighters, bristling with points |
| issin matin-sea mon airther | in-the morning-this about-the morrow | on this morning that is coming |
| Feidilmid Nóchruthach | Feidlimid Nine-shaped | Feidlimid of the Nine Shapes |
| glaschéo; cíach; fánglenn | grey-mist; mist; steep-glen | grey mist; mist; steep glen |
| tulmoṅga maige Mide | the-forehead-hairs of-the-plain of-Meath | the forelocks of the plain of Meath |
| Act ciatberam-ni and-so | but though-say-we-we here | but whatever we say here |
| rímechlach / primechlach | chief-messenger | the chief of the messengers |
| acallaim Ulad | addressing of-the-Ulstermen | to talk with the men of Ulster (meeting them in battle) |
| cimbid (men to be taken alive); dán cimbeda | prisoner; the-lot of-a-prisoner | prisoner; a prisoner’s lot |
| iss ed mod (nar) (uncertain with nar) | it-is scarcely | scarcely |
| dunibuali urslocthi (make-up uncertain) | a-fold-of-men opened | an open fold of men |
| bar cind Ulad | ahead of-the-Ulstermen | ahead of the men of Ulster |
| cliathbernadach cét | hurdle-breachers of-hundreds | breachers of hundreds |
| buden (each company Mac Roth describes) | company | company (“band” only in “each band round its leader”) |
| Óclach (opening a portrait) | a-young-warrior | a warrior |
| ulcha degablach | a-beard forked | a forked beard |
| gelscíath go tuagmilaib (uncertain) | a-white-shield with animal-shapes | a white shield with animal-shapes |
| bha dergintliud do dergór fria gelchness | under red-ornament of red-gold against-his white-skin | with red-worked ornament of red gold, next to his white skin |
| gossarda (unknown) | gossarda | gossarda (left in Irish) |
| Dessid in læch sin … dessetar a buden imbe | sat the warrior that … sat his company about-him | that warrior sat down …, and his company sat down about him |
| Tanic buiden aile and dana isin tulaig cetna i Slemuin Mide (058 on) | came a-company other there moreover into-the hill same in Slemain of-Meath | another company came there too, on to the same hill in Slemain of Meath |
| Cia sút ale; Ra-ta-fetammar ám ale | who that-yonder then; we-know-him indeed then | Who is that yonder, then?; We know him indeed, then |
| cach / cách thanic and | each that-came there | is the man who has come there |
| X … atúaid and-sain (closing an answer) | X … from-the-north there | It is X, …, in the north |
| Caindell rígthaige; Ture rígthige | a-candle, a-pillar of-a-royal-house | a candle, the pillar of a king’s house (note: a shining or huge spear) |
| cur lám for debaid / ugra | a-putting of-hands on strife / conflict | a laying of hands to a quarrel / conflict |
| fethana; fonasca | windings; bands | windings; bands |
| bhaloss, manáisech, caiclámach, bhachuaslae, threbraid (of clothes; uncertain) | as in the Irish | left in Irish |
| cetherlethan (uncertain); sond catha | four-broad; a-stake of-battle | foursquare; a stake set up for battle |
| tailc ocus tarbech forrópartatar / forḟópartatar | strongly and stormily they-attacked | with strength and storm they fell upon |
| fodb (cutting tool) | a-fodb (a-tool in 042) | an axe |
| anisc, forlomma, galiud, i fadi, brainech, dubartacha, hitte / itte, cuncan (unknown or damaged, 059) | as in the Irish | left in Irish |
| tilach, boccóit (of a shield) | a-hill; a-grey-boss (líathboccóit) | a hill; a grey boss |
| roth creda | a-wheel of-tin | a wheel of tin |
| iurn athlegtha | iron re-melted | twice-melted iron |
| bánargait | white-silver | white silver |
| ruadderg | blood-red | blood-red |
| dásachtach | frenzied | frenzied |
| oenmuntind, thuidmechtaid, bláriud, threbnaid, dírna, cruimmthir, rigthi, luirg, ruitte, inchoisc, fachaslái (unknown or uncertain, 060) | as in the Irish | left in Irish |
| Tainic buiden ele isin telaigh i Slemain Midi (later copies, 061) | came a-company other into-the hill in Slemain of-Meath | another company came on to the hill in Slemain of Meath |
| Cia sud; Ro fetar-sa sin (later copies) | who that-yonder; I-know that | Who is that yonder; I know that |
| dét, colg dét (of a sword) | of-tooth | tooth-hilted |
| iallacranna; aráidi; ferbolg | sandals; cloaks; bag (sheath, of a sword) | sandals; cloaks; bag (sheath) |
| uainecda, faol, morglindidhe, airdcenn, treabarda, brefecha, temerdha, engacha, fetha, daimthinn (unknown or uncertain, 061) | as in the Irish | left in Irish |
| tuachles; all Bodhba; bruth biasta (names of Conall, 062) | cunning-feat; cliff of-the-Bodb; rage of-a-monster | cunning; the cliff of the Bodb; the rage of a monster |
| blæ (garment); imalta; nímo carat anairich; i fathad / i fotha (uncertain, 062) | as in the Irish | blæ; hilt-pieces; left in Irish; left out, with a note |
| sról ríg | satin of-kings | kings’ satin |
| roth nét; caistél; cathbúaile, cúalgae (063) | wheel of-combat; castle; battle-pen | war-wheel; castle; battle-pen (cualgæ left in Irish) |
| dorblasta (uncertain) | dusky-gleaming | darkly gleaming |
| trethnasa, asoilecthi, mosach, treth, eochraidi, irúatha (unknown or uncertain, 063) | as in the Irish | left in Irish (docairt and aurraindi in `l` only) |
| costudach; coscarach | following-rich; triumphant | rich in followers; triumphant |
| ri fót fóenlige i Fiurt Sciach | with the-length of-lying-flat in Fert Sciach | wearied with the length of his lying in Fert Sciach |
| fáschúi ocus fásguba | empty-weeping and empty-wailing | weeping and wailing falsely |
| toilg, tolg (in a battle-line); láith gaile | a-breach; warriors of-valour | a breach; warriors of valour |
| Cossan archena a Chucuc; ni tár dot gasciud, ní haisc dot inchaib | contend further, O Cúcuc; not disgrace to-your arms, not reproach to-your honour | Fight on, Cúcuc; it is no disgrace to your feats of arms and no reproach to your honour |
| is mithig dóib a thechta | it-is high-time for-them its going | it is high time for them to go to it |
| ríg Macha; comeirget | the-kings of-Macha; let-arise | the kings of Macha; let … rise up |
| scritha, minardini, ebhlatt / eblait, gonben (unknown, 064) | as in the Irish | left in Irish |
| nert don t-ṡeón ocus don t-ṡolud | strength to-the omen and to-the good-sign | strength … to the sign and to the omen |
| túath-themracha (damaged: tuaidibrecha) | look-out-mounds | look-out mounds |
| slaide, slechtad, tóchtad, tinme, airlech, essargain | hewing, cutting-down, hacking, lopping, slaughtering, smiting | to hew and to cut down, to hack and to lop, to slaughter and to smite |
| noecharptig; ferchutredaig | nine-chariot-fighters; ferchutredaig | the nine chariot-fighters; ferchutredaig (left in Irish; a kind of bodyguard) |
| Caladbolg; in Ócháin | Caladbolg; the Ócháin | Caladbolg; the Ócháin (Conchobar’s shield; its “ears” are ears) |
| bráthbémmenda Bodba | doom-blows of-the-Bodb | doom-blows of the Bodb |
| tái do lám go fæn | turn your hand flatly | turn your hand flat |
| crislach na Craebruade | the-inmost-ring of-the-Cráebrúad | the inmost ring of the Cráebrúad |
| na tri Mæla Mide | the three Bald-Ones of-Meath | the three Máela of Meath |
| ráeib, á ái, sethracha, aicclech, anchellach (unknown or damaged, 066) | as in the Irish | left in Irish (craum- and bhius in `l` only) |
| tuaga; bacca (over the wounds) | hoops; hooks | hoops; hooks |
| scíath díten dar éis | the-shield of-protection on the-track of | the shield of guarding in the rear of |
| gondnoim-sea (uncertain) | I-guard-it-I | I will guard it |
| Áth Mór; na trí Máeláin Átha Lúain | the-Ford Great; the three Bald-Ones of-Áth Lúain | Áth Mór; the three Maeláin of Áth Lúain |
| boga, dét “food” (unknown or uncertain, 067) | as in the Irish | left in Irish |
| Findbennach Aí / Ái | the Findbennach of-Aí | Findbennach of Aí, the White-horned (then: the White-horned) |
| resse gémmend (uncertain, 068) | speeches [?] of-bellowings | speeches of bellowing |
| tuargab a chend go díiṅg (uncertain) | raised-he his head fiercely [?] | he threw up his head fiercely |
| Bricriu mac Garbada | Bricriu son of-Carbad | Bricriu son of Carbad |
| foclassa búrach dóib | was-dug a-digging by-them | they dug a digging |
| brissis búrach fair | he-broke a-raging on-him | got the better of him in the raging |
| fer (fidchell piece) | man | man (note: a gaming-piece) |
| dam (of the two bulls) | ox | bull |
| gleicc na tarb | the-wrestling of-the bulls | (see) the bulls wrestle |
| blascbeim brátha | a-crashing-blow of-doom | a crashing blow of doom |
| meirbflech a astair (uncertain) | the-weariness [?] of-his journey | the weariness of his journey |
| fogeist | spear-shaft | spear-shaft |
| conid aided X and-sain | so-that-it-is the-violent-death of-X there | and that is the death of X |
| Taul Tairb | Taul Tairb | Taul Tairb, the Bull’s Forehead |
| lón, luan; tromm; láraic; clíathach (069) | hip; liver; thighs; rib-side | hip; liver; thighs; ribs |
| ina ascarnaig (uncertain, 069) | in-his ascarnach [?] | all in pieces |
| cnómaidm (of a heart) | a-nut-burst | cracked like a nut |
| ús | tale | story |
| praestrigia demonum | tricks of-demons | the tricks of demons |
