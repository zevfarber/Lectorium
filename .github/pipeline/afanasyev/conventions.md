# Afanasyev, *Народныя русскія сказки*: conventions for every tale

The pilot `kolobok.json` (repository root; draft in `drafts/kolobok/`) follows these rules and is the
model of shape, register and depth. **Read it before drafting.** Decided 2026-12-08 (pilot thread
"Add Afanasyev's Russian fairy tales").

## Edition and text

- Text = the **first edition**, *Народныя русскія сказки*, ed. A. N. Afanasyev, 8 parts (выпуски),
  Moscow 1855–63. Public domain everywhere. The early parts were reprinted inside the run of the first
  edition; we read whichever printing our scan is, and the tale's `source` line names it exactly
  (part, printing, publisher, year, tale number, pages, scan). Part IV = 2nd printing (изданіе 2-е
  К. Солдатенкова и Н. Щепкина), Moscow, Gracheva, 1860: `source/raw/narodnyiarusski02afangoog.pdf`
  (Parts IV and V; PDF page = printed page + 5 in Part IV, + 185 in Part V). Part V = Выпускъ V,
  Moscow, Gracheva i Komp., 1861 (its title page names no second printing).
- **Never** take the words from the OCR text (`*_djvu.txt`), Wikisource, or any modern edition (the
  1984 Nauka edition on Wikisource is modern-spelled and editorially re-punctuated). The OCR is only a
  finding aid. The text is read **letter by letter from the page images** (`pdftoppm -r 400`), and
  established in `source/<id>.txt` (format below) before any drafting.
- Spelling is kept exactly as printed: ѣ, і, ѳ, ѵ, the final ъ, -аго/-ыя endings, the printer's stress
  marks (á, ò, ѝ: keep acute or grave as printed), «» and — as printed, capitals as printed (dialogue
  often starts lower-case after «). Normalise only typographic spacing (`поскреби ,` → `поскреби,`;
  `! . . .` → `!...`).
- **Misprints** (README rule 5b): the transcription in `source/<id>.txt` keeps the print; the
  correction goes in `emend.json` (`{"id", "print", "read", "page", "note"}`, `print` unique in the
  tale), and the unit's `n` opens with `The print has «X», a misprint for «Y», corrected here.` A
  doubtful reading is not a misprint: keep the print and say so in the note.
- **Afanasyev's footnotes** (his glosses of dialect words, e.g. колобокъ, коробъ, сусѣкъ) are not in `t`
  (footnote markers are left out). Record each as `@footnote` in the source file; its content goes into
  the `n` of the first unit holding that word, attributed: "Afanasyev's own footnote: …".
- The collector's line at the end of a tale (`(Записана въ … губерніи …)`) is a unit of its own, last,
  `p: true`, translated, with a note on the place and the collector.
- Afanasyev's numbered variants (а, б, в …) of one tale number: one part per number while it stays
  under ~90 units; otherwise one part per variant, ids `<slug>-a`, `<slug>-b`, …

## Source file format (`source/<id>.txt`)

`#` lines are comments (say which scan and PDF pages); `@title КОЛОБОКЪ` as printed; `@footnote <n>
<word as in the text> | <footnote text as printed>`; then the tale: one line per printed paragraph,
paragraphs separated by a blank line; each verse line starts with `| ` (a verse block belongs to the
paragraph above it). `parts.json` pins `sha256` of the text blocks (`afa_lib.source_sha`).

## Units

- Prose: the sentence, cut at the print's own punctuation. Split a reply from its speech tag only where
  the print starts a new speaker (as in the pilot); keep units under ~60 words.
- Verse (songs, rhymed formulas): one stanza or block = one unit, `t` lines joined with `\n`; `l` keeps
  exactly the same number of lines; `i` should too.
- The build sets `p`, `v`, `mt`, `say`, `tr`, `wordSay`, `wordClips`: the drafter never writes them.

## Modern spelling (`mt`) and the voice (`say`)

- `mt` = each printed word in post-1918 spelling, produced by `afa_lib.modern`: ѣ→е, і→и, ѳ→ф, ѵ→и,
  final ъ dropped, printed stress marks become acute. Everything that is not letter-for-letter goes in
  `mt-overrides.json` (printed form lowercased → modern form): ё where it is said (ушелъ→ушёл,
  еще→ещё, наберется→наберётся), -ён after hushers in participles (мѣшонъ→мешён), -аго→-ого/-его,
  -ыя/-ія→-ые/-ие in adjectives, ея→её, онѣ→они, однѣ→одни, приставки на з/с (разсказъ→рассказ),
  modern word joining (съ-дуру→сдуру, ту-же→ту же). One override serves every tale: check the file
  before adding.
- A modern form that is right in one tale only (жены = жёны ‘wives’ here, жены́ ‘of the wife’ elsewhere) goes in the
  top-level `mtHere` of that tale's `units.json` (`{"жены": "жёны"}`). A word printed with a bracket at its very end
  («идитя(е)») has its token («идитя(е») in the shared file as before, and the whole of it, closing bracket included,
  in `mtHere`, so that no stray “)” is left in `say` and `tr`.
- `mt` changes **spelling only**, never grammar or dialect: старухою, сѣрой→серой, хорошенькой stay
  as they are (the notes explain them).
- `say` (what the voice reads) = the modern spelling without stress marks, one token per printed token.
- `tr` = scholarly romanisation of the modern spelling (ž š č x c šč ʺ y ʹ è ju ja ë j), as a line
  under the text (`trStyle: "line"`).
- Pronunciation convention: standard modern Russian (Moscow norm). Voice: Google
  `ru-RU-Chirp3-HD-Aoede` for every tale (`.github/scripts/build_audio.py`, `VOICES["ru-RU"]`).

## Translation

- `l` literal: follows the Russian word order where English can bear it; shows aspect (‘will-eat-up’,
  ‘struck-up’), the dative and genitive relations, diminutives (‘little-window’), never gibberish.
- `i` idiomatic: real English with the warmth and rhythm of a told tale; lightly old-fashioned where
  the tale is, never childish, never cute. Keep the repetitions: they are the form of these tales.
- Never bowdlerize: the tales are often coarse or cruel; translate what is there.
- Fixed epithets get one house rendering each, kept every time: косой заяцъ ‘squint-eyed hare’, сѣрой
  волкъ ‘grey wolf’, косолапый медвѣдь ‘club-foot’ (the bear), лиса ‘the fox’ (she); колобокъ stays
  ‘kolobok’ in `i`. Formulas: Жилъ-былъ ‘Once there lived’; только … его и видѣлъ ‘that was the last …
  saw of it’; жить-поживать да добра наживать ‘lived and prospered’. Add each new one here. Added 12-09: кумъ/кума ‘kinsman/kinswoman’ (fond куманёкъ/кумушка ‘dear kinsman/kinswoman’); бурмистръ ‘bailiff’; Котофей Ивановичъ ‘Kotofey Ivanovich’; Михайло Иванычъ ‘Mikhailo Ivanych’; лисица-дѣвица ‘fox-maiden’; давай Богъ ноги … и былъ таковъ ‘ran for dear life, and he was gone’; живутъ, хлѣбъ жуютъ ‘living still, and chewing their bread’; Это присказка, сказка вся впереди ‘That’s the patter; the tale is all still to come’; ау / аукать ‘halloo’; О … in a title ‘About …’; сорокъ сороковъ ‘forty times forty’; видимо-невидимо ‘beyond counting’; бѣлокаменныя палаты ‘the white-stone palace’; крѣпко-накрѣпко ‘good and tight’; любезный (address) ‘my good’; по сказанному, какъ по писанному ‘to the letter, as if it were written down’; бывалъ-живалъ / живалъ-бывалъ ‘Once upon a time there lived’; въ нѣкоторомъ царствѣ, въ нѣкоторомъ государствѣ ‘In a certain kingdom, in a certain realm’; лиска ‘the fox’ (narration), ‘fox dear’ (address); сожгутъ и спалятъ ‘burn up and scorch to cinders’; Змѣй Змѣёвичъ / Воронъ Вороновичъ / Кокотъ Кокотовичъ ‘Serpent Serpentovich / Raven Ravenovich / Rooster Roosterovich’; наѣлся, напился и спать повалился ‘ate his fill, drank his fill, and tumbled down to sleep’.
- Sole-source rule: no published English translation of these tales is opened or recalled for
  wording (many exist: Magnolia, Guterman, Ralston, Haney…). An English sentence that arrives fully
  formed is rebuilt from the Russian. Before publishing a famous tale, check the songs and refrains for
  a distinctive echo of a known version and rephrase it.

## Notes (`n`)

At Role 1 depth: what this reader needs in order to read these words. Point at the recurring things
with a "you will meet it constantly" flag the first few times (lively present tense, -то/-ка/-же
particles, diminutives, aspect pairs, the dative of the person affected, the genitive after нѣтъ,
doubled verbs полежалъ-полежалъ), the pre-1918 letters on first meeting in each tale (briefly),
the peasant world (печь, лавка, сѣни, изба, сусѣкъ), and the folk forms (сѣрой, -ою). Not every unit
needs one.

## Glossary (`afanasyev-glossary.json`, shared by every tale)

Key = the printed form lowercased (pre-1918 letters, printed accents). Entry:
`<dictionary form in modern spelling, with stress> — <meaning>; (<parse>)`, under 260 characters,
general to the form, never pinned to a passage. A form already in the glossary is broadened, never
rewritten: in `gloss.json` put the old entry whole + " · " + the new reading under `"__broaden__"`.
Coverage must be 100% (the build refuses otherwise).

House renderings added 2026-12-09 (push): тянетъ-потянетъ "he heaves and he hauls"; кумъ/кума "kinsman/kinswoman" ("dear" for the fond forms); Какъ аукнулось, такъ и откликнулось "As the halloo went out, so the answer came back!"; лиса Патрикѣевна "Fox Patrikeyevna"; «кто, кто, кто въ терему?…» "Who, who, who lives in the tower? Who, who, who lives up high?"; Скоро сказка сказывается, нескоро дѣло дѣлается "The tale is quickly told, but the deed is slowly done"; тепло ли те, дѣвица "Is it warm for you, maiden?"; Морозъ-красной носъ "Frost Red-Nose"; Морозко stays "Morozko"; жить да быть, да добра наживать "lived on and prospered"; баба-яга "Baba Yaga"; куколка "little doll"; Baba Yaga's ride "in a mortar she rides, with the pestle she urges it on, with the broom she sweeps her trail away"; утро вечера мудренѣе "the morning is wiser than the evening"; вѣрные мои слуги, сердечные други "Faithful servants of mine, my bosom friends".

House renderings added 2026-12-22: Долго ли, коротко ли "Whether it was a long time or a short"; бѣлая уточка "the little white duck"; живящая / говорящая вода "life-giving water / speaking water"; Кря, кря "Quack, quack"; думу думаемъ "we’re thinking a thought"; огни калиновые "fires of guelder-rose"; ни слѣда, ни памяти "neither trace nor memory".

House renderings added 2026-12-22 (no. 26): Козьма Микитичъ "Kozma Mikitich"; студень "jellied meat"; себѣ на умѣ "knew what he was about"; по добру, по здорову "with a whole skin"; жить-поживать да лиха избывать "live on and on, and be rid of ill".

House renderings added 2026-12-23 (no. 27): ни спышѝтъ, ни сдышѝтъ, ровно мертвый лежитъ "there’s not a puff in him, there’s not a breath in him, he lies there just as if he were dead"; въ тѣ-поръ "and then"; липка "the lime tree"; сѣнокосы (people) "the mowers"; Ла́яна "the Laya folk"; the bare infinitive of a cumulative chain (листъ нести къ рѣчкѣ) "the leaf must be carried to the river".

House renderings added 2026-12-23 (no. 32, for all three tellings): ершъ "the ruff", Ершъ Ершовичъ Щетинниковъ "Ruff Ruffovich Shchetinnikov"; соро́га "the roach", налимъ "the burbot", окунь "the perch", щука "the pike", карась "the crucian carp", моли "small fry"; рыба-сомъ съ большимъ усомъ "the catfish with the big whiskers"; понятой "court witness" (свидѣтель "witness"); московскія крѣпости, письменныя граматы "Moscow deeds, written charters"; не во вѣкъ не гарывало "Never in all its days has … burned"; не унываетъ, на Бога уповаетъ "doesn’t hang his head, he trusts in God"; кто ерша знаетъ да вѣдаетъ, тотъ безъ хлѣба обѣдаетъ "Anyone who knows the ruff, and knows him well, dines without bread"; вдова честная "honest widow".

House renderings added 2026-12-23 (no. 32 b): ершишка "wretch of a ruff"; Петръ-осетръ праведный "Peter Sturgeon the righteous"; судъ праведный "the righteous court"; севрюга, калуга, язи, головли "sevruga, kaluga, ides, chubs"; плотичка-сиротичка "little orphan roach"; челобитная "petition"; на тебя есть просители "There are people with a complaint against you"; въ коргахъ "among the snags"; верша "basket-trap", ѣзъ "weir".

House renderings added 2026-12-23 (no. 32 c): ершишко-плутишко, худая головишко "rascally wretch of a ruff, sorry wretch of a head"; Бѣлозеръ-Палтосъ-рыба "the Belozer Halibut" (she); рыба-семга "the salmon" (she); во мхи и болота, (и) пропасти земныя "into the mosses and the bogs, (and) into the chasms of the earth"; думать думу заедино "put their heads together and thought a thought"; книги, отписи и паспорты "books, papers, passports"; пятисотскій "constable"; гарьюсъ "the grayling"; Пришелъ X "Along came X". A figure in the text gets its number word through the unit's `numSay` ({"1729": "тысяча …"}), which build_afanasyev.py puts into `say` and `tr`.

House renderings added 2026-12-23 (no. 35, mushrooms): боровикъ "the cep"; бѣлянка "white milkcap"; рыжикъ "saffron milkcap"; волнушка "pink milkcap"; опёнокъ "honey mushroom"; груздь "milk mushroom"; царь-горохъ "Tsar Pea"; Приходите … ко мнѣ на войну "Come to me …, come to the war!".

House renderings added 2026-12-23 (no. 36 a–g, jingles): прибаутка "jingle"; Государь ты нашъ "Our lord and master"; бабушка (address) "granny"; по міру (ходить) "go begging"; миленькой "my sweet", мой дорогой "my dear"; коза, лубяные глаза "goat, with your eyes of bast"; Галка-копалка "Jackdaw, dig-and-claw"; гуси лебеди "the geese and swans"; ширинка "kerchief". A jingle's Latin letter stays at its head in the text and in both English lines.

House renderings added 2026-12-23 (no. 36 h–o, jingles): Заинько сѣринькой "Little grey hare"; Аннюшенька удала "Annyushenka, that bold one"; Тень-потетень "Ting-a-ting-ting"; хоть пей, хоть лей, хоть окачивайся "drink it, or pour it, or souse yourself in it"; вино по три денежки ведро "vodka’s three half-kopecks a bucket"; какъ огонь горячи "hot as fire"; типунъ "the pip"; божатка "godmother"; овинъ "drying barn"; бражка "home brew".

House renderings added 2026-12-23 (no. 36 p–z, jingles): Хома да Ерёма "Foma and Yeryoma" (Khoma in `l`); честные братаны "good honest brothers"; изварецъ "brew"; ласкова теща "kind mother-in-law"; кудель "flax-tuft"; кулажка "malt pudding"; молодка "young wife"; Это присказка, сказка будетъ впереди "That’s the patter; the tale is still to come"; супоросная свинья "sow big with young"; родителей поминать "keep the memorial feast for the forebears".

House renderings added 2026-12-23 (no. 37): докучная сказка "tiresome tale"; сказка про бѣлаго бычка "the tale of the white bull-calf"; тутъ и сказкѣ конецъ "that’s the end of the tale"; куликъ "sandpiper"; елецъ "dace".

House renderings added 2026-12-23 (no. 38): байка "yarn"; старина стародавняя "old, old times"; То вамъ не чудо, не диковинка "That’s no wonder for you, that’s nothing strange"; Я видалъ чуда чуднѣе того "I have seen wonders more wondrous than that"; чисто поле "the open field" (`l` ‘clear field’); по поднебесью "high up under heaven"; заѣзокъ "weir"; осѣкъ "stake fence"; мутовка "whisk" (`l` ‘stirring-stick’); рогозяный "of matting"; насъ молодцевъ "us good lads"; тороватый "open-handed".

House renderings added 2026-12-23 (no. 39): Солнышко "the Sun" (`l` ‘the dear-Sun’; he), Мѣсяцъ "the Moon" (he); крупка "groats"; Чѣмъ тебя подчивать? "What shall I treat you to?"; оладьи "pancakes"; Нечего дѣлать / Дѣлать нечего "There was nothing for it"; и самъ туда-жъ "must needs do the same"; знай + verb "just keeps …ing"; перстикъ "a small finger"; сѣдала "the roost"; лучина "splint".

House renderings added 2026-12-23 (no. 40): Волга, Вазуза "the Volga", "the Vazuza" (both she); море Хвалынское "the Khvalynsk Sea" (the Caspian); почетъ "honour"; какъ слѣдуетъ "just as one should".

House renderings added 2026-12-23 (no. 41, Ukrainian): кобыляча голова "the mare’s head" (it); дидова / бабина дочка "the old man’s / the old woman’s daughter"; попряхи "a spinning party"; починки "spindles" (yarn on the spindle); перелазъ "log crossing"; пилъ "the sleeping bench"; Дивчино, дивчино! "Girl, girl!"; Невелика пани — и сама … "You’re no such great lady: you can … yourself!"; панночка "fine young lady"; гавъ, гавъ "Bow, wow!". For a tale in Ukrainian the notes give the modern Ukrainian word (checked in Hrinchenko 1907–09), and the `source` line says that the voice is Russian and the translation is from the Ukrainian.

House renderings added 2026-12-23 (no. 43): старуха-говоруха "the chattering old woman"; лѣшій "the leshy" (`l` ‘forest-spirit’); избушка на курьихъ ножкахъ "a little hut on hen’s legs"; пирогомъ подперта, блиномъ накрыта "propped up with a pie, roofed with a pancake"; гусли "gusli"; гостинецъ "a gift"; подъ святые посадить "sit … down under the icons"; моя сударыня "my lady".

House renderings added 2026-12-23 (no. 47, Ukrainian): панокъ "squire"; дурень "the fool"; груба "the stove" (he sits *in* it); глупа ничь "the very dead of night"; царина "the village fence"; the three horses "black as a jackdaw", "chestnut" (рыжій), "grey" (сивый); побривъ "trudged off"; the refrain полизъ у грубу спати "crept into the stove to sleep"; теремъ, чи стовпъ "a tower, or rather a pillar"; печатка "the seal"; шкапа "nag", шевлюга "old jade"; намигся на жинку "was at his wife again"; въ золотѣ та въ среблѣ "in gold and silver"; суставъ "joint"; будинки "palace"; по бородѣ текло, а въ ротѣ не було "down my beard it ran, but none got into my mouth".

House renderings added 2026-12-23 (no. 55, for all three parts): Емеля "Emelya", Емельянъ "Emelyan"; дуракъ "the fool"; по щучьему велѣнью, а по моему прошенью "By the pike’s decree, and at my plea" (`l` ‘by the pike’s bidding, and by my asking’); да а вы-то что? "And what about you?"; я лѣнюсь "I don’t feel like it" (`l` ‘I am-lazy’); невѣстки "his sisters-in-law"; красной кафтанъ, красная шапка и красные сапоги "the red caftan, the red cap and the red boots"; принужденъ былъ "had no choice but to"; вёдры "buckets"; чрезвычайно "uncommonly"; the pike is ‘she’. Added with part 2: дубинка "the cudgel"; полѣнья "the logs"; король "the king"; староста "the village elder"; посланной (отъ короля) "the king’s messenger"; винныя ягоды "figs"; милостивой государь "gracious sir"; потихоньку "under his breath"; королевская дочь "the king’s daughter". пожалуста keeps its spelling in `mt`, as in the earlier tales. Added with part 3: принцесса "the princess"; сдѣлай милость "Be so kind"; какъ-же не такъ "Not likely!"; хрустальной мостъ "the crystal bridge"; министры "the ministers"; кибитка "covered sledge"; засмолить "seal up (with tar)"; уста сахарныя "sugar lips"; скатерти браныя "patterned cloths"; благополучно "in peace" (in part 1 also "in comfort").

House renderings added 2026-12-23 (no. 18, for both parts): Сивка-бурка, вѣщая каурка "Sivka-Burka, prophetic Kaurka" (he); батюшкино благословеніе "my father’s blessing"; стань передо мной, какъ листъ передъ травой "Stand before me as the leaf stands before the grass"; изо рту полымя пышетъ, изъ ушей дымъ столбомъ валитъ "out of his mouth the flame blazes, out of his ears the smoke pours in a pillar"; не вздумать, не взгадать, ни перомъ написать "past conceiving, past guessing, past writing with a pen"; въ цвѣтно платье нарядился "dressed himself in bright clothes"; рукой махнулъ, ногой толкнулъ "waved his hand, gave a kick of his foot"; Милолика-царевна "Princess Milolika"; заповѣдные луга "the reserved meadows"; полати "the sleeping-shelf"; суженой "destined husband", нарѣченный женихъ "promised bridegroom"; гдѣ тебѣ … достать "Where would you ever get …"; ни пиво варить, ни вино курить "no beer to brew and no spirits to distil". Added with part 2: уточка-золотыя пёрушки "the little duck with the golden feathers"; свинка-золотая щетинка "the little sow with the golden bristles"; кобылица златогривая "the mare with the golden mane"; Не продажная, а завѣтная "She’s not for sale; she’s under a vow"; Сколько завѣту? "How much is the vow?"; въ вашу по̀ру — братецъ вамъ "I’m of an age with you: a brother to you"; водовозница "the water-cart nag"; сказано-сдѣлано "No sooner said than done"; пиръ пировать "feast a feast"; медъ-вино "mead-wine"; только усы обмочилъ "I only wetted my moustache".

House renderings added 2026-12-23 (no. 23, for all its parts): Морской Царь "the Sea Tsar"; Василиса Премудрая "Vasilisa the Wise"; царь-государь (address) "Sovereign Tsar" (`l` ‘tsar-sovereign’); the eagle is ‘he’; въ нѣкое время я тебѣ пригожусь "some day I’ll be of use to you"; небось испужался? "that frightened you, didn’t it?" — "It did"; ни много, ни мало прошло времени "Neither much time went by, nor little"; за тридевять земель "beyond thrice nine lands"; поле чистое "the open field"; дубовой столъ "oaken table"; борзыя собаки "greyhounds"; меньшая / середняя / старша̀я сестра "youngest / middle / eldest sister"; сундучокъ "little chest"; задній / передній дворъ "the back yard / the front yard"; съ честью, съ ласкою "with honour and with kindness". A bracketed letter gives the standard word to the modern line and the voice (испуж(г)ался → испугался), as with та(е)перь.
Added with part 2: Водяной Царь "the Water Tsar" (also for «Водяной» alone; `l` ‘the Water-one’); царевичъ "the tsarevich"; Объѣдало, Опивало, Морозъ-Трескунъ "Gobbler, Guzzler, Crackling Frost" (`l` ‘Eat-All, Drink-All, Frost-the-Crackler’); колпица "spoonbill"; чего дома не знаешь "what you do not know of at home"; дѣло пытаешь, или отъ дѣла лытаешь? "Are you seeking a deed, or shirking a deed?"; ударились о сырую землю "struck themselves against the damp earth"; красная дѣвица "fair maiden"; добрый молодецъ "the fine young fellow"; поладить "come to terms"; гаркнула-свиснула молодецкимъ посвистомъ "shouted and whistled with a bold fellow’s whistle"; за единую ночь "in one single night"; слезами заливается "in floods of tears"; вѣрой-правдою "well and truly"; голова долой "off with your head"; лице въ лице, волосъ въ волосъ "face for face, hair for hair"; какъ-же мнѣ не плакать "How should I not weep".
Added with part 3 of the first telling: въ-тѣ-поры … какъ я молодъ былъ "back in the days when I was young"; родимые "my dears"; погоня "the pursuers" (`l` ‘the pursuit’); гонцы "the riders"; только и видѣли, что "All we saw was"; предать лютой смерти "put to a cruel death"; рѣка медовая, берега кисельные "a river of honey with banks of oat jelly"; сыта "honey-water"; духъ испустилъ "gave up the ghost"; баня чугунная "the cast-iron bathhouse"; молодые "the young couple"; королевна "princess"; кликнуть кличь "have it cried abroad"; голубь и голубка "a cock dove and a hen dove"; пиръ на весь міръ "a feast for all the world"; бѣлыя руки "white hands".
Added with part 1 of the second telling: мужикъ "the peasant"; царица (the eagle’s sister) "the queen"; ларчикъ "casket" (`l` ‘little-casket’; сундучокъ stays "little chest"); мѣдный / серебреный / золотой городъ "the copper / silver / golden city"; на двадцать пять верстъ "twenty-five versts of it"; за̀ городъ "out of the city"; камѐнье самоцвѣтное "precious stones" (`l` ‘stones self-coloured’); сколько душѣ угодно "as much as your heart desires"; не на животъ, а на̀ смерть "not for life but to the death"; близко ли, далеко ли "whether near or far"; не-въ-кую пору гожусь я тебѣ "Some day I’ll be of use to you"; Ничего … садись на меня "Never mind … Sit on my back"; что̀ за нами и что передъ нами … "what is behind us and what is before us, what is above us and what is below us"; расчитаться "settle accounts".
Added with part 2 of the second telling: царь земли невѣрной "the tsar of the infidel land", царь невѣрный "the infidel tsar"; молодецъ "the young fellow" (добрый молодецъ "the fine young fellow", in address "my fine young fellow"); царевна "the princess"; на всѣ на четыре стороны "free to all the four winds"; пѣняй на себя "you have only yourself to blame"; не кручинься "Don’t grieve"; глядь "lo and behold"; догонщики "the pursuers"; голубь съ голубкою "a cock dove and a hen dove"; божья церковь "a church of God"; поворачивай оглобли домой "he had to turn about and drive home" (`l` ‘turn the shafts home’).
Added with part 1 of the third telling: птичій / звѣриный царь "the tsar of the birds / of the beasts" (`l` ‘bird tsar, beast tsar’); не вели казнить, вели миловать "Do not bid me be punished, bid me be heard with mercy"; безчестье "the dishonour" (and the payment for it); охотникъ "the hunter", младъ охотничекъ "my young hunter"; чистое поле "the open field"; видимо-невидимо "beyond counting"; Господь съ тобой "the Lord be with you"; не возьму грѣха на́ душу "I won’t take a sin upon my soul"; добромъ заплачу̀ "I’ll repay you with good"; куда не шелъ "let it go"; Таково-то и мнѣ "That’s just how … it was for me"; ни живъ, ни мертвъ "more dead than alive"; море-окіанъ "the ocean-sea"; богатырь "bogatyr".
Added with part 2 of the third telling: въ тридевятое царство, въ тридесятое государство "to the thrice-ninth kingdom, to the thrice-tenth realm"; свѣтъ ты мой милый, братецъ любезный "Light of my life, my dear, dear brother"; слезы горючія "burning tears"; свѣтъ божій "God’s daylight" (part 1, прощаться со свѣтомъ божіимъ: "God’s world"); благодѣтель "benefactor"; казна "treasure"; сырая земля "damp earth"; какъ-бы не такъ "Not likely!"; Батюшки свѣты! "Good heavens above!"; воинство "host", рать "army"; окаянный (the devil) "the Accursed One", лукавой "the Evil One", чортъ "the devil", старшо́й "the chief"; нѣтъ какъ нѣтъ "not a sign of"; цѣпная собака "watchdog" (`l` ‘chain dog’).

House renderings added 2026-12-23 (no. 20): Никита-Кожемяка "Nikita the Tanner", Кожемяка "the Tanner" (`l` ‘Nikita-Kozhemyaka’); змѣй "the serpent" (he); красная дѣвка "fair maiden"; Кіевъ "Kiev"; лютый змѣй "the fierce serpent"; бѣда неминучая "disaster … no escaping"; Долго-ли, коротко-ли "Whether it was a long time or a short"; море Кавстрійское "the Kavstrian Sea"; сажень "sazhen", пудъ "pood"; валъ "rampart"; царевна "the princess", as in no. 23.

House renderings added 2026-12-23 (no. 21): Мальчикъ-съ-пальчикъ "Finger-Boy" (`l` ‘Boy-the-size-of-a-finger’; title "The Boy as Small as a Finger"); Богъ въ помочь "God be your help"; видомъ не видано, слыхомъ не слыхано "never seen by eye, nor heard by ear"; малъ да удалъ "small but bold"; добрые мо́лодцы (address) "my fine fellows"; баринъ "the gentleman"; сѣрый (the wolf) "the grey one"; во все горло, во всю глотку "at the top of his voice"; требуха "the tripe"; вѣкъ доживать "lived out their days".

House renderings added 2026-12-23 (no. 22, for both parts): Хитрая наука "The Cunning Craft"; хитрости "cunning arts"; дѣдъ да баба "an old man and an old woman"; встрѣчной "the stranger" (`l` ‘the one met’); колдунъ "the sorcerer"; хозяинъ "the master"; хлопнуться о завалинку "strike himself against the earth bank"; добрый мо́лодецъ "fine young fellow"; перо въ перо, хвостъ въ хвостъ, голова въ голову "feather for feather, tail for tail, head for head"; ростъ въ ростъ, волосъ въ волосъ, голосъ въ голосъ "height for height, hair for hair, voice for voice"; нѣтъ-нѣтъ, да "every now and then"; кажись, это мой "That one’s mine, it seems to me"; Узналъ, узналъ, дѣдушка! "You’ve found him, grandfather, you’ve found him!"; на вѣки вѣчные "for ever and ever".
Added with part 2: баринъ "the gentleman"; ударился о̀ земь "struck himself against the ground"; оборотиться / обернуться / перекинуться "turn into"; шельмецъ "rogue"; Много-ли, мало-ли прошло времени "Whether much time went by or little"; откуда не возьмись "out of nowhere"; барышники "horse-dealers"; грѣхъ меня попуталъ "The devil tempted me" (`l` ‘sin me entangled’); красныя дѣ̀вицы "fair maidens"; купеческая дочь "the merchant’s daughter"; Тѣмъ сказкѣ конецъ, а мнѣ водочки корецъ "And there the tale has its end, and I have a dipper of vodka".

House renderings added 2026-12-23 (no. 24, Ukrainian): Покатыгорошко "Pokatygoroshko" (title "Pokatigoroshek (Roll-Along Pea)"); змій "the serpent" (he); нора "den" (`l` ‘burrow’); чередникъ "herdsman", пастухъ "shepherd", свинарь "swineherd"; Идуть да идуть — колы … "On and on they go, and there is …"; сестры отыймать "to win back our / my sister"; булава "mace"; токъ "floor" (`l` ‘threshing-floor’); росте не по часамъ, а по минутамъ "grows not by the hour but by the minute"; Изъјижъ …, такъ отыймешъ "Eat up …, and you’ll win her back"; Винъ изъјивъ, подяковавъ да-й пишовъ "He ate it up, said thank you, and went on"; молодецъ! (praise) "Well done, my lad!".

House renderings added 2026-12-23 (no. 27 of Part V, for both parts): Иванъ-царевичъ "Ivan Tsarevich"; Елена Прекрасная "Elena the Beautiful"; медвѣдь-желѣзная шерсть "Iron-Fur", "Iron-Fur the bear" (it); бычокъ-третьячокъ "the little three-year bull"; мужичокъ-кулачокъ "the little Fist-Man" (`l` ‘little-peasant-little-fist’), кулачокъ alone "Fist"; самъ съ ноготокъ, борода съ локотокъ "himself no longer than a fingernail, and his beard as long as an arm to the elbow"; бѣгутъ безъ оглядки "ran, and never once looked back"; атаманъ "the ataman". A word cut by the editor («др....») is cut in both English lines too, and the note says so.
Added with part 2: живая и мертвая вода "living water and dead water"; известь / извести "do away with"; жаръ-птица "the Firebird" (she; `l` ‘heat-bird’); богатырь-дѣвка "the bogatyr-maid" (`l` ‘hero-girl’); мертвой зубъ "a dead tooth"; почитай мужа "Honour your husband!"; размыкать по чистому полю "dragged to pieces over the open field"; Я тамъ былъ, медъ пилъ, по усамъ текло, а въ ротъ не попало "I was there, I drank mead; down my whiskers it ran, but none got into my mouth".

House renderings added 2026-12-23 (no. 28, for both parts): Царь-медвѣдь "the Bear Tsar" (he; `l` ‘tsar-bear’); Марья-царевна "Princess Marya" (`l` ‘Marya-tsarevna’), beside "Ivan Tsarevich"; царица "the tsaritsa"; чего въ домѣ не знаешь "what you do not know of at home"; красный звѣрь "noble game"; ясный соколъ "bright falcon"; выше дерева стоячаго, ниже облака ходячаго "higher than the standing tree, lower than the moving cloud"; какими судьбами вы здѣсь очутились? "what fate has brought you here?"; Откуда нѐ взялся "Out of nowhere came"; на травкѣ-на муравкѣ "on the green, green grass"; Куда тебѣ! "You’ll never do it!"; въ поднебесьи "up under heaven"; съ косточками "bones and all".
Added with part 2: бычокъ-др....нокъ "Little Bull Sh…ter" (`l` ‘little-bull-sh....ter’, with the print’s points); царскіе дѣти "the tsar’s children"; утиральникъ "towel", гребешокъ "comb"; огненное озеро "lake of fire"; живите-не тужите "Live in it, and don’t grieve"; шестиглавой змѣй "six-headed serpent" (he); хатка на курьихъ лапкахъ, на собачьихъ пяткахъ "a little hut on hen’s feet, on dog’s heels"; повернись къ лѣсу задомъ, ко мнѣ передомъ "Turn your back to the forest and your front to me"; баба-яга, костяная нога "Baba Yaga, the bony-legged"; русской духъ "the Russian scent"; Почто пришелъ "Why have you come"; жить-поживать, добра наживать "lived on and prospered"; издатель (collection line) "the editor".

House renderings added 2026-12-23 (no. 17 of Part V): Чудесная дудка "The Wondrous Pipe"; жилейка "reed pipe", then "pipe" (`l` ‘reed-pipe’); попъ "the priest", попадья "the priest’s wife"; овчаръ "shepherd"; чоботы "boots", чоботки "little red boots" (with червонни); зрадница "traitress"; the refrain "Gently, gently, shepherd dear, play! / Do not wound my poor heart to the quick! / My sister was a traitress to me / For the fair berries, for the little red boots!"; поискать въ головкѣ "look through your hair"; издатель "the editor", as in no. 28.

House renderings added 2026-12-23 (no. 42): Царь-дѣвица "the Tsar-Maiden" (she); Иванъ-купеческой сынъ "Ivan the Merchant’s Son"; дядька "attendant"; названныя сестрицы "sworn sisters"; булавка / булавочка "pin" (`l` ‘little-pin’); за тридевять земель, въ тридесятомъ царствѣ "beyond thrice nine lands, in the thrice-tenth kingdom"; на куричьихъ голяшкахъ повертывается "turning round and round on hen’s shanks"; ягая "the Yaga"; русскаго духу слыхомъ было не слыхать, видомъ не видать, а нынѣ самъ пришелъ "The Russian scent was never heard by ear, nor seen by eye, and now it has come here of itself"; Волей, али неволей? "Of your own free will, or against it" — Сколько волею, а вдвое неволею! "So much of my own will, and twice as much against it!"; куда глаза глядятъ "wherever his eyes led him"; труба "trumpet"; суженая "destined bride"; окіанъ-море "the ocean-sea"; жить да быть, да добро копить "lived on and prospered, and laid up goods in store".

House renderings added 2026-12-23 (no. 34, for both parts): Горе "Misery" (it); бѣдной "the poor man / brother", богатой "the rich man / brother"; хозяинъ (said by Misery) "master"; кабакъ "the tavern"; пропить "drink away"; полушубокъ "sheepskin coat"; имянины "name-day"; опохмѣлиться "drink for / off a hangover" (`l` ‘take a hair of the dog’); однова̀ "one day"; какъ рыба объ ледъ "like a fish against the ice"; малъ ма̀ла меньше "each smaller than the next"; ни кола, ни двора "neither house nor home".
Added with part 2: Горе горемычное "wretched Misery" (`l` ‘Misery miserable’); кладъ "treasure"; червонецъ "gold piece"; пара воловъ "a yoke of oxen"; чистое поле "the open field"; хоромы "a great house" (`l` ‘mansion’); какими судьбами "by what stroke of fate"; до послѣдней нитки "down to the last thread"; вкривь да вкось "awry"; въ гулючки играть "play hide-and-seek"; тулка "hub"; Долго ли, коротко ли "Whether it was a long time or a short"; Куда тебѣ! "Not you!" (no. 28 has "You’ll never do it!").

House renderings added 2026-12-23 (no. 54, for all three parts): Иванъ Сученко "Ivan Suchenko", Поваренко "Povarenko", Царенко "Tsarenko" (stress in the glossary: Суче́нко, Поваре́нко, Царе́нко); Бѣлой Полянинъ "Beloy Polyanin" (Поля́нин); ажъ "and there"; старой дѣдъ "an old, old man", дѣдъ "the old man"; толкачъ "pestle"; ковета "koveta" (meaning unknown, Afanasyev’s own query); полъ (по̀дъ полъ) "sleeping bench" (`l` ‘sleeping-platform’); булка "white loaf"; булава "mace"; лещъ златопёрый "gold-finned bream"; нахаба "a brazen guest"; тотъ свѣтъ "the other world"; браться за … "it’s not the loaf the old man grabs, but him" (`l` ‘of the …, of him takes-hold’).
Added with part 2: ляда "hatch"; дѣвка "a girl"; коло нашего двора "about our yard"; А ты что за спросъ "And who are you to ask?"; змій "the serpent"; фу "Phoo"; русска кость воня̀ "there’s a stink of Russian bone"; русской кости напахалъ "picked up the smell of Russian bone"; Русь "Rus’"; дюже сильный "mighty strong"; дми точокъ "Blow us a threshing floor!"; пруги "borders"; въ пепелъ перепалилъ, на вѣтеръ перепустилъ "burned him up to ashes, and let him go on the wind"; Куда тебѣ … "You, …? Never!"; душечка "my dear", голубка "my dove"; подстаршая "the second eldest".
Added with part 3: га! "Hey!"; сильная / простая вода "the strong water / the plain"; кремень, кресало "a flint, a steel"; трехъ сортовъ шерсть "wool of three sorts"; шматья "clods"; па̀ра пышетъ "steam bursts"; золотарь "the goldsmith"; перстень, кольцо, колечко "ring" (`l` ‘finger-ring, ring, little-ring’); весильный домъ "the wedding house"; ни въ сказкѣ сказать, ни перомъ написать "as no tale can tell and no pen can write"; молодецъ молодцомъ "as fine a fellow as ever there was"; свадьба разъѣхалась "the wedding party broke up and drove away"; рыжій "chestnut"; взять за чубъ "take by the forelock".

House renderings added 2026-12-23 (no. 53, for both tellings): утка съ золотыми яйцами "the duck with the golden eggs"; бѣдной / богатой братъ "the poor / the rich brother"; баринъ "the gentleman"; царевна "the princess"; золотомъ плевать "spit gold"; одинъ какъ перстъ "all alone in the world"; чистое поле "the open field"; Ни много, ни мало "neither a long time nor a short"; каково житье-бытье "how … is getting on"; мать-лиходѣйка "wicked mother"; авось Богъ дастъ "Perhaps, God willing".
Added with the second telling (no. 53 b): Кручина "Sorrow" (he; Горе in no. 34 is "Misery"); Абросимъ "Abrosim"; Фетинья "Fetinya"; Луга "Luga"; прикащикъ "the clerk"; корчага "a big clay pot"; куда глаза глядятъ "wherever his eyes led him"; бить челомъ "bow low to" (`l` ‘strike with the forehead’); государь мой батюшка "My lord and father"; лубочное изданіе "popular picture-book edition".
