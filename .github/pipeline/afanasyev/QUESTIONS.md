# Afanasyev — questions and decisions for the owner

- 2026-12-08 (pilot): Edition = first edition, read from the scan of Parts IV–V (Part IV in its 2nd printing, 1860). Parts I–III (scans narodnyiarusski01afangoog, iii-1860) and VIII (narodnyiarusski00afangoog) exist at the Internet Archive; Parts VI–VII still need a scan. Not fetched yet: waves 3+.
- 2026-12-08 (pilot): The bear's stanza prints a mark over «На» in «На сметанѣ мѣшонъ»; read as a stray speck (no other stanza has it, and it cannot be a stress mark there), not transcribed.
- 2026-12-08 (pilot): The fox's stanza prints a full stop after «пряжонъ» where the others have a comma; kept as printed, noted.
- 2026-12-09 · doubtful readings left as decided by two readers: kurochka footnote 1 «Дѣдъ; билъ» (damaged semicolon?) and the first «побутусились» (и damaged); repka footnote 4 «рѣнка» (misprint for рѣпка, in a footnote, not emended); morozko «сгѝнулъ» (grave displaced: и or у?); vasilisa «старое бердо» (blot over о dropped), «а́ вся» (thin acute kept); italic letters in dialect words (завтря, охабочку) not marked.
- 2026-12-09 · RESOLVED same day (validator fixed with Zev's go-ahead; the three published) · repka, terem-mukhi, kurochka set to `blocked` although drafted, reviewed and glossed (build passes): `validate_afanasyev.py` (a) locates a correction by the first token of `print`/`read`, so a punctuation-only correction (repka «дѣдка. дѣдко», terem-mukhi's four, kurochka «задворенкѣ.») is looked for in the wrong unit; (b) treats every verse unit as its own block, so kurochka's 47-line song cut into 9 stanza units "does not tile". The validator needs those two fixes (an attended session with the owner's say-so; the push session was not allowed to change the gate). Then rebuild the three and publish — drafts are complete.
- 2026-12-09 · global mt keys to watch: все→всё, ее→её, всемъ→всём (safe while the print writes the plural всѣ), сестры→сёстры (wrong for a future gen. sg. сестры́), b→б and a→а (Latin-typed variant labels; better fixed in the source). Should an override be allowed per tale? Bracketed print readings (скота(ину), встрѣть(чать)) leave a stray ")" in the modern-spelling line; the voice is unaffected.
- 2026-12-09 · decided meanwhile: footnote that is a whole variant (repka fn 4) sits where its marker stands, not at the first unit holding the word — reword the convention? Collector A. Kharitonov: unsourced identifications cut. titleEn without the Russian name for Repka/Teremok (printed title is not Теремокъ).

## 2026-12-09 · after publishing the Fox parts, Winter Quarters, Cat-Cock-Fox, Alyonushka
- lisichka-sestrichka-a…d carry titleEn "The Fox (part N)"; the conventions would suggest "Little Sister Fox". Changing needs parts.json and units.json together, then a rebuild.
- In the Ukrainian passages of lisichka-b the voice reads the bracketed (Russian-leaning) forms, as everywhere else; reading the print's own form instead is the alternative.
- sestritsa-alenushka: the emend «биралъ» → «бралъ» is a judgement call (could be a dialect form); шелкова stress (ё or not) unconfirmed.

## 2026-12-09 · second readings of volk-i-koza, snegurushka-i-lisa, kot-i-lisa, lisa-i-petukh
- kot-i-lisa p. 72: the first reader's «положплъ» (emended to положилъ) is an over-inked и (at 2400 dpi its counter is the slanted sliver of the и in «схорони» on the same line, not the open rectangle of the п beside it). The source now reads «положилъ» and the emend.json entry is removed: the scan's inking again, as in vasilisa.
- Doubtful, decided meanwhile: snegurushka p. 35 a tiny upright dot over the а of «одна» (in «я одна у дѣдушки») taken as a speck, not a stress mark. If it is a worn acute, the text should read «одна́». Also p. 35 «соглашались,» has a faint tick above the comma, taken as a speck, not a semicolon.
- lisa-i-petukh: the omission is printed as two lines of spaced dots (7 + 8) and is given as 15 dots in one run. The drafter may prefer to render it as a single «…» marked omission in `t`. Kept as printed for now. «Ахъ. лиса!» is a full stop (checked at 1600 dpi) and is kept, not emended.

## 2026-12-09 · second readings of lisa-i-teterev, lisa-i-rak, zhuravl-i-tsaplya
- lisa-i-teterev p. 30: the grave over «Бу̀» (second refrain), kept by the first reader, is dropped. At 1200 dpi it is a thin hairline floating above cap height, unlike the printer's solid accents set close to the letter (cf. «не́» p. 90), and like the stray ticks on the same page (one above the dash before the third refrain). If it is a worn grave, the text should read «Бу̀-бу-бу». The third refrain «бу бу-бу» (no hyphen) is kept as printed; not emended.
- lisa-i-rak p. 31: «дабѣгла. а ракъ» full stop before lower case confirmed; kept, not emended (punctuation: could be an emend like repka's «дѣдка. дѣдко» if the drafter prefers).
- zhuravl-i-tsaplya: «Выдь за меня замужъ. — Нѣтъ…» has no closing guillemet (the heron's reply runs on in dash form) and «кормить то» has no hyphen; both confirmed and kept as printed.

## 2026-12-09 · second reading of kozma-skorobogatoy
- Corrected against the first reading (image settles it): p. 43 «всё обѣдаютъ» (not объѣдаютъ); p. 44 «таки много жирнаго поѣла» (no second «я»); fn. p. 45 «не пріѣхалъ? — Ему» (no closing »); p. 49 «зеленый садъ. и стали» (full stop, no comma tail) and the tale's last word «испакостѝла.» (full stop). The two full stops before lower case are kept, not emended (like lisa-i-rak «дабѣгла. а»); the drafter may prefer a punctuation emend.
- p. 48 «зять!, много»: hairline mark after «!» dropped as stray (not a comma; real commas in this sort are heavy with a tail).
- Split proposed (not applied): ~1,390 words, no variants → kozma-skorobogatoy-a (pp. 42–44, the first printed paragraph) and -b (pp. 44–49, from «На другой день»), as vasilisa-prekrasnaya. The variant tale (fn. 5, ~1,450 words, Никита Македонской) stays a footnote in -b, where its marker («царевнѣ») stands, as kot-i-lisa fn. 3 and repka fn. 4; a third part for it is not provided for by conventions (only numbered variants become parts). Its note will be very long — decide whether such footnote-variants should become their own parts.

## 2026-12-09 · second readings of lisa-placheya, bukhtan-bukhtanovich
- bukhtan fn. 3 «веселымъ ппркомъ» (first reading) is an over-inked и: at 3600 dpi the second letter has the width of the и of «тому и» on the same line, narrower than the п before it, with a diagonal break in its counter. The source now reads «пиркомъ» (footnote, no emend needed).
- bukhtan pp. 40–41 «некуды-|што» (italic, hyphen at the line end): compound hyphen or line-break hyphen («некудышто») can't be told apart. Kept as «некуды-што» for now.
- bukhtan p. 40 «есть·ли»: the dot (19×18 px at 1200 dpi, set high) is smaller than the hyphen of «какое-нибудь» on that line (38×32 px), so it was dropped as a speck. If it is a worn hyphen, the text should read «есть-ли».
- lisa-placheya fn. 1 «№ I, д.»: the printed glyph looks like a Latin d (the printer's stand-in for italic д). Given as д. Both emends («онять», «ухватилн») were confirmed at 2400 dpi as real н, not inking.

## 2026-12-09 · second readings of medved-lisa-slepen-i-muzhik, lisa-lekarka
- medved p. 61 «мужи́комъ»: a bold, well-formed acute stands over the second и (at 1200 dpi it is not a speck like the faint mark over «скажи» on the same line), though the stress is мужико́мъ. Kept as printed; the note should say it is a displaced accent. If the house rule is to drop misplaced accents, drop it.
- lisa-lekarka: the first reading had «влѣзъ туда» (p. 33). The print has «взлѣзъ», fixed in the source (sha changed). Footnote 1 «Ко́чень» is an acute, not a grave (fixed).
- lisa-lekarka collector's line «губерніи, шенкурскомъ уѣздѣ»: the mark is round but larger than the stop of «уѣздѣ.» and has a faint tail. Read as a comma, the same reading as «росъ, росъ, до полу/потолку» (sure there: a smaller teardrop that dips below the baseline). A full stop is possible on the image.
- Title «ЛИСА—ЛѢКАРКА» is printed with a dash; parts.json titleRu uses a hyphen, «Лиса-лѣкарка».
- medved is the longer of the two, around 70–80 units, under the ~90 limit. It has no collector's line and ends with eight dots.

## 2026-12-09 · second readings of volk, volk-duren
- Both agree with the first reading letter for letter; no source changes, no emends.
- volk-duren p. 53 «голоднымъ»: an ink blot (solid black at 1200 dpi, no trace of letters) covers «од». Supplied from the gap (two letter widths) and the sense; `t` keeps «голоднымъ» plain, and the unit's note should say the letters «од» are hidden by a blot in the scan and supplied here. If the house prefers brackets in `t` («гол[од]нымъ»), that needs a convention first.
- volk-duren p. 53 «пѣ́сенки»: a real acute (solid wedge), set slightly left over the ѣ; kept. p. 50 «жилъ·былъ»: the print's raised-dot hyphen sort, given as a hyphen. p. 52 hairline over «чего» and dot over «свинья» dropped as specks.

## 2026-12-09 · second readings of gorshenya, foma-i-yerema
- gorshenya: agrees with the first reading letter for letter. Also found: p. 156 «въ спорѣ дѣло» has a grave in the interline over р (not over a vowel), dropped as stray like the one over «всѣхъ»; a stress «спорѣ̀» (dialect спорé) is possible. Size: ~88 sentences in one paragraph-heavy dialogue, so likely at or just over ~90 units; there are no variants to split by, so kept as one part — the drafter should keep dialogue units together where it can.
- foma-i-yerema: the first reading had dropped the printed line of 27 dots (omission, p. 158) and split the song into two blocks; restored as one block with a verse line of 27 dots, following lisa-i-petukh (dots kept in `t`). The drafter may prefer to render it in `l` as an omission mark.
- foma-i-yerema footnote 1 «Пыпена» (е, н clear at 1200 dpi) is a misprint for «Пыпина» (A. N. Pypin); emend.json cannot hold footnote fixes (it matches text blocks only), so the drafter's note should give the correction. «№ 36, q.» kept.
- foma-i-yerema titleRu keeps the printed capitals' «Ерему» (no diaeresis) although the song spells Ерёма throughout; «Ерёму» is the alternative if titles should follow the text's ё.

## 2026-12-09 · second readings of svinya-i-volk, medved
- Both agree with the first reading letter for letter; no source changes, no emends.
- svinya-i-volk footnote «См. ниже № 36, z»: Latin z, confirmed (no. 36 on p. 115 letters its variants x, y, z; z is the pig variant). «ворота̀» grave confirmed.
- medved p. 54 «старикъ да старуха»: an ink blot hides the letter before «а»; «да» supplied from the one-letter gap and the sense. The unit's note should say so (as for volk-duren «голоднымъ»).
- medved footnote 4 «Увидалъ старуха медвѣдя» (1200 dpi: ъ clear): masculine verb with feminine subject, probably a misprint for «Увидала» or the teller's slip. Footnotes cannot be emended; kept as printed. The drafter's note on that unit should mention it.
- medved «Втѣпоры» after the song opens flush left (same printed paragraph); given after a blank line as in kolobok.
- 2026-12-09 koza / odnobokoy-baran (second reading). koza: the dot over the first «гнать» (p. 55) is round, not a wedge accent; dropped as a speck. odnobokoy-baran: (1) p. 66 «јихно́й» → «јихной»: the mark at the н/о junction is a small spur joined to the letter tops, far smaller than the accents on the same line; dropped (doubtful either way). (2) «штовза шолъ» (p. 65) removed from emend.json: a word-division slip, not a letter misprint; kept as printed, the drafter notes it. (3) Kept as first read, still doubtful: «вамъ же́» (acute on же, p. 65), «пиривяжутъ» (blotted и, OCR я), «јяны̀» grave (p. 66). titleRu set to the printed title «Сказка пра аннаво аннабокава барана» (TOC «Однобокой баранъ»).

## 2026-12-09 · foma-i-yerema
- «со высокія горы» is the old genitive singular (= высокой), but the global mt override высокія→высокие (right for the plural in kot-petukh-i-lisa) makes the modern line read «со высокие горы». A per-tale override (or a rule that leaves -ія alone after со/изъ) would fix it; the unit note explains the form.

## 2026-12-09 · second reading of medved-sobaka-i-koshka
- Second reading agrees with the first everywhere; no fixes. p. 77 line end «поживаешь-|хлѣбъ поѣдаешь»: a clear hyphen; kept as «поживаешь-хлѣбъ» (could be read as a comma-less pair «поживаешь, хлѣбъ поѣдаешь»; the drafter may note the formula).

## 2026-12-22 · second reading of belaya-utochka
- Second reading agrees with the first; no text changes. Two emends, both certain at 1200 dpi: p. 146 «пе хотѣла» → «не», p. 148 «Я вѣдьму» → «А».
- p. 147, the second «высятъ»: the last letter is a broken sort that looks like ь. Read as ъ (the first «высятъ», a few lines above, is clear); not emended.
- p. 148 «не осталось отъ ней слѣда, ни памяти» (no «ни» before «слѣда») and p. 147 «говоритъ тоже» (one word) are kept as printed, not emended.
- belaya-utochka, decided meanwhile: titleEn is "The Little White Duck" (was "The White Duckling" in the plan): уточка is a fond word for a grown duck. Uncertain senses are said to be so in the notes: «пласточки» (from пластъ?), «огни калиновые», who «велите» is addressed to. The global override темну→тёмну assumes the stress тёмну; a tale with the folk stress темну́ would need another way.

## 2026-12-22 · second reading of baran-kozel-volki-i-medved
- Second reading agrees with the first everywhere; no emends. p. 82 «накосить»: a slanting stroke high above the gap between и and т is taken as a stray mark (a displaced accent on и cannot be wholly excluded). «въ кулю» beside «въ кулѣ», «цѣлой» beside «цѣлый» are as printed.
- baran-kozel-volki-i-medved, decided meanwhile: «Здравствуй, Козьма Микитичъ!» (no quotes or dash in the print) is given to the wolves; the goat’s name is Kozma Mikitich. The bear is «Mikhailo» here and in kot-i-lisa, but «Mikhaylo» in zimovye-zverey: one spelling should be chosen (published tale left alone).

## 2026-12-23 · second reading of kuritsa-i-petukh
- Second reading agrees with the first but for one mark. p. 86 «скуютъ ко-|су»: a thin even stroke touches the first о. Compared at 1200 dpi with the printed acutes (wedges) and with the stray stroke above «нитки» on the same page: a stray stroke, read «косу» without an accent.
- One emend, certain at 1200 dpi: p. 85 «далъ нитки» → «дамъ». Kept as printed: «дай листу» (the only лист- form with no accent), «спышѝтъ ни сдышѝтъ» (p. 86 l. 1) and «поди, курочка къ кузнецамъ» without their commas, the first two pleas without quotation marks, and Ла́яна / Ла̀яна side by side.
- kuritsa-i-petukh, decided meanwhile: the infinitives спыша́ть, сдыша́ть, сжале́ться are inferred from the printed forms and the glossary says so. The note to the last unit says the tale does not state the cock’s death; that the water came too late is given as an inference.

## 2026-12-23 · yorsh-shchetinnikov (no. 32) established in three parts
- The three tellings (print: a, b, c; pp. 94–105) are three parts, -a, -b, -c, per the conventions (one part per variant when the number runs over ~90 units). Two independent readings agree letter for letter on a and b; five small differences on c, all settled on the image.
- Emends: a «въ тотъ свидѣтели» → «въ томъ», «дошечди» → «дошедчи»; c p. 102, the line «Почему меня на судъ повѣщали?»» set a second time inside the judge's sentence is left out (its words are the ruff's, and the sentence «разселился … въ здѣшнемъ Ростовскомъ озерѣ» runs straight across it). [Withdrawn the same day: see yorsh-shchetinnikov-c below; the line is published as printed.]
- Doubtful, decided: p. 96 «большое» (faint tick, read as dirt; a worn «бо̀льшое» cannot be excluded); p. 105 note 1 «сля́мзить» (clogged я, could be а); p. 104 note 3 «инуть» kept as printed (probably «пнуть»).
- titleEn: "The Tale of Ruff Ruffovich Shchetinnikov (first/second/third telling)", after "Raven Ravenovich"; the surname is from щетина ‘bristle’, for the fish's spines.
- yorsh-shchetinnikov-a, decided meanwhile: «туды-же поняты́хъ» is taken to describe the small fry themselves (as in telling c), the other reading is in the note; «добало», Тросъ-рѣка and the exact sense of «безъ хлѣба обѣдаетъ» are left open and the notes say so; the stresses дровни́шки and доше́дчи are inferred. «граматы» → «грамоты» is treated as spelling.
- Build matter, all tales: when Afanasyev's bracket ends a word («праведную(аго)», «скота(ину)»), the modern line keeps a stray «)». Harmless to the voice; a fix would be in afa_lib.modern_text.
- yorsh-shchetinnikov-b, decided meanwhile: «копи(ы)лишкахъ» is read копылишках and taken as the uprights of the sledge, with Afanasyev's own «Перекладинахъ?» given; «всё выскочитъ» is taken as ‘all the same’ (marked doubtful); the stress of Перша is left open; пискарь and головли are treated as old spellings of пескарь and голавли, not dialect. The closing «»» on p. 98 that was never opened is kept.
- Word clips, telling a: the tap key «праведнуюаго» has no modern form in mt-overrides.json, so its clip is made from the bracketed letters run together. Telling b's bracketed word has its own override; the same line for «праведнуюаго» and «скотаину» would fix the older two at their next rebuild.
- yorsh-shchetinnikov-c, p. 102, FOR ZEV: the print sets the line «Почему меня на судъ повѣщали?»» a second time by mistake, inside the judge's sentence (after «Почему ты разжился и разселился»). README rule 5b would drop it from the reading text, but validate_afanasyev.py cannot pass a correction that takes out a whole line. The check was left alone; the line is published as printed, in square brackets in the English, with a note, and has no entry in emend.json. The voice reads it too. A proposed validator change that would allow exactly this case is saved in the project files as claude/validator-doubled-line.patch; if it is approved, apply it, restore the emend entry (print «разселился\nПочему меня на судъ повѣщали?»\nВъ здѣшнемъ», read «разселился\nВъ здѣшнемъ»), take the line out of unit 20's l and i, and rebuild.
- yorsh-shchetinnikov-c, decided meanwhile: «Прижилось» (Dahl knows only ‘settle in’) is taken as ‘his living ran out’, marked doubtful; «мелкая чета» as ‘small company’, doubtful; «подъ порогомъ» as the rapids; «ста́новъ» as camps, with the old sense ‘district’ given; Корбозерское is not identified. Stresses taken from the rhyme: верста́хъ / столба́хъ, сля́силъ / Ва́ся, Алу́па / слу́палъ. Спира(я) is voiced Спира, умильна(я) умильная, пере(я)славска переяславска. The stray «)» after a bracket at a word's end shows here too (умильная), Спира)).

## 2026-12-23 · second reading of griby (no. 35, p. 107)
- Second reading agrees with the first but for one mark. l. 5 «Отказались рыжики»: the first reading took the mark over the last и for dirt; it is now read as a grave accent, «рыжикѝ». At 1000 dpi it is shorter than the graves of p. 86 («спышѝтъ») and has no thin lower tip, but it leans the same way and its top stands at the same height, and the stress рыжики́ rhymes with «мужики», as every other answer in the tale rhymes. A speck cannot be wholly excluded. Footnote 1 marks the same kind of shifted stress for a rhyme (боровикъ / полковни́къ).
- «мы богатые»: the right-hand stroke of ы did not print (it looks like «мь» and a wide gap); damaged type, read «мы», no emend. Kept as printed: «Отказались» once beside «Отказалися» three times; the missing quotation marks around the mushroom tsar's later calls. Footnote 1 has «полковни́къ» with a clear acute, and the -овъ of «грибовъ» in italics.

## 2026-12-23 · pribautki (no. 36, pp. 107–115) established in three parts
- One tale number with 22 short jingles (a–h, k–u, x–z), about 160 units: three parts, -a (a–g), -b (h–o), -c (p–z). Both cuts fall after a collector's line that covers the jingles just before it, so no such line is parted from its jingles. titleEn: "Jingles (first/second/third part)".
- Doubtful, decided: p. 111 «перегребаетъ,» — a speck stands over the comma; at 1200 dpi it lies about a third lower than the dot of the semicolons on the page, so it is read as dirt. p. 112 «косой воротокъ» — the second о is clogged and looks like е; «дорогой» (p. 108) and «Корнило» (p. 113) show the same clogging. p. 112 «божатка» — the tick over it stands too high for an accent.
- No emends. Afanasyev's note on «вереснякъ» prints «сло-аря» for «словаря» (the в fell out at the line end); it is in a footnote, so only the note's wording is concerned.
- For the draft: the print's Latin letters (a., b., c. …) stay at the head of each jingle in the text. mt-overrides.json has forms for "a" and "b" only; the others need one for the voice, or `say` will carry Latin letters.

## 2026-12-23 · pribautki-a published
- The print's Latin labels c–g are voiced ц, д, е, ф, г (mt-overrides.json), as a, b already are а, б: Latin c, d, f, g are named цэ, дэ, эф, гэ (or жэ) in Russian, so the voice says nearly the Latin letter's name, and the romanised line shows c, d, e, f, g. Part b (h–o) needs the same: suggested h→х, k→к, l→л, m→м, n→н, o→о. A Latin x or z in part c has no single obvious letter; decide there.
- Decided meanwhile, marked in the notes: «дѣдину полянку» as ‘grandad's glade’ (possessive adjective); «здышутъ» as ‘sigh’, following Afanasyev's own query; «ножку подломила» as the flea's own leg, most naturally; whose the sledges are is left open; «въ три ноги бьетъ» (variant footnote) as ‘beating away with three feet’, uncertain; the Perm line taken to cover d–g, the Novgorod line c only, so the origin of a and b is not stated.
- «залетили» (и in italics, no bracket) is voiced as printed, beside летели and доспели, where Afanasyev adds the ѣ.

## 2026-12-23 · pribautki-b published
- Uncertain words, translated with the doubt stated in the notes: «понаплетка» (‘gossip’), «полтиною замѣчать» (“mark it”, where one expects ‘bolt’), «взорятъ» (‘watch’), «трубица гороховая», «Сёмъ-пересёмъ», «капустникъ» (cabbage patch, or a cabbage pie), «заходъ» (‘yard’), «порняй» (‘more briskly’, or ‘stronger’ of the brew).
- «типунъ … не судья»: the note suggests, as our guess, that an older тіунъ / тивунъ ‘steward and judge’ lies behind типунъ ‘the pip’. The text and the English keep the pip.
- The glossary entry себѣ still lacks the prepositional (о себѣ): it is 257 characters long, the limit is 260, and entries are broadened, never rewritten. The unit's note explains the form. To decide: may a full entry be shortened so that a new use fits?
- Labels h–o voiced х, к, л, м, н, о, as suggested under pribautki-a.

## 2026-12-23 · pribautki-c published
- The Latin labels p–z are voiced п, ку, р, с, т, у, икс, игрек, зет: a letter where one matches, else the letter's Russian name.
- «у̀тро(ѣ)сь» is voiced у́тресь and «жи(у)равли» журавли (Afanasyev's bracketed letter, as with «и(ѣ)сть»); «инова», «свинова» are spelled иного, свиного.
- Uncertain, hedged in the notes: «изварецъ» (‘brew’) and whether the impossible orders of jingle r are a riddle; «творѝла» (Afanasyev glosses a noun, we read a verb); «выпадали» (stress); «Курошинскимъ» (place not identified, stress a guess); «съ торгу»; «нашивали» (‘stitched’, or ‘used to carry’); «считается» (‘squaring accounts with’); «мудрость» (‘wonder’). The Vologda line is taken to cover jingle r only.
- The published glossary entry «пирожка» prints the Ukrainian stress as пирі́жок; it should be пиріжо́к. Left as it is, since entries are broadened, never rewritten. To decide: may such a stress be corrected in place?

## 2026-12-23 · second reading of dokuchnye-skazki (no. 37, p. 116)
- The second reading agrees with the first letter for letter, footnotes included.
- «d.» → «b.» (emend.json): the letter is a clear d, but it heads the second of three tales, and the table of contents (PDF page 185) prints «Докучныя сказки: a. b. c.». The third tale has no letter in the print; none is added.
- «сѣнца́»: the stroke that slants into the top of ѣ is much thinner and longer than the grave of «я(е)лѐцъ» on the same page, so it is read as a hair or scratch; the acute on the last а is clear, and so is the one of «польца́», which rhymes with it and with «конца».
- Footnote 2, «говоришь˙ разскажи»: only the upper dot of the colon printed; read as a colon, as in the parallel phrase two lines down. A dot over the у of «докучную» is a speck.

## 2026-12-23 · dokuchnye-skazki published
- Decided meanwhile: «съ конца» (‘from the end’) is kept as printed and explained as the joke and the rhyme, not corrected to съ начала; «я(е)лѐцъ» is voiced елец (Afanasyev's bracketed letter, as before); the rhyme сѣнца́ / польца́ / конца is explained in the notes and not imitated in English.

## 2026-12-23 · second reading of bayka-pro-starinu (no. 38, pp. 116–118)
- The second reading agrees with the first letter for letter, footnotes included. No emends.
- «бычка» (p. 117): the stroke joined to the top of the к looks like a printed acute set one letter early (for «бычка́»). It is left out of the text; the stress is the ordinary one, so nothing depends on it.
- «Устрѣ̀лили» and «ловя̀тъ»: clear graves over ѣ and я. The commas that look like stops («помахиваетъ,», «поитъ,», «примолотъ,») are narrower than the full stops of the same page and reach below the line; read as commas. The poem ends with four points, as printed.
- titleEn "A Yarn of Old, Old Times": стародавнюю doubles the ‘old’ of старину. старина́ is also the singers' own word for an old epic song (bylina), which the note can say.

## 2026-12-23 · bayka-pro-starinu published
- Decided meanwhile, marked in the notes: «чуда» as a folk plural; «поправливаетъ» as the bear steering; «татарина мертваго» as one already dead; the mother as the shaft horse; «на сараѣ» as the hayloft; «рогозяный» as ‘of matting’ (рогожа with з, as elsewhere in Part IV).
- Not checked in a source: the stress of the nominative запряг; the epic song in Kirsha Danilov (p. 317) to which Afanasyev refers. The note only reports his reference.

## 2026-12-23 · second reading of solntse-mesyats-i-voron (no. 39, pp. 119–120)
- The second reading agrees with the first letter for letter, footnotes included. No emends. The doubtful places were looked at a third time, enlarged.
- «какъ-бы́» (three times): clear acutes over the ы; the extra tick on the third is a speck.
- «тёмно-париться-то!»: a hyphen, not a dash, after «тёмно»; kept as printed. «Нечего дѣлать поставила»: no comma; kept as printed.
- «на сѣдала».»: the stop stands after the quotation mark and the footnote number; kept in that order.
- titleEn "The Sun, the Moon and Raven Ravenovich", with the house rendering of Воронъ Вороновичъ (was "Raven Ravenson").

## 2026-12-23 · solntse-mesyats-i-voron published
- Decided meanwhile: the wrong stress of the raven (воро́н, Воро́нович) was corrected in place in four published glossary entries. Broadening would have left the wrong form standing. «пирожка» (see pribautki-c) is left for the owner's answer.
- «сѣдала»: stress се́дало (Efremova); Dahl gives two regional forms. «тёмно» is kept as printed in the modern spelling and the voice, not changed to темно́.

## 2026-12-23 · second reading of vazuza-i-volga (no. 40, p. 121)
- The second reading agrees with the first letter for letter. No emends. «потихоньку,», «ближе,», «испугалась,»: the commas have short tails; settled on an enlargement. «почету достойнѣе» beside «достойнѣе бо́льшаго почета» is kept as printed.

## 2026-12-23 · vazuza-i-volga published
- Decided meanwhile, marked in the note: the Volga's «зимній сонъ» is taken as the river ice; the tale does not explain it.

## 2026-12-23 · second reading of kobylyachya-golova (no. 41, pp. 121–123)
- The two readings agree letter for letter. They differ in two marks: «у хату, а хата» and footnote 8 «Кричитъ, шумитъ.», where the print shows a stop before a lower-case letter. Read as commas that have lost their tails, like «доню,» and several others on the same page.
- «начала» (p. 123): the thin stroke above and between н and а is left out as stray. «пошли» (p. 122): a bar of ink, not a hyphen.
- «посадывъ», «пересадь», «на курячій нижки» look irregular but are kept: possible speech forms, not certain misprints. No emends.

## 2026-12-23 · kobylyachya-golova published
- «оконецы» is read as the window-shutter (віконниця) and marked in the note as most likely; the form is not in Hrinchenko.
- The tale is Ukrainian but is read by the Russian voice, as the Ukrainian passages of lisichka were; the first note and the `source` line say so. To decide: should wholly Ukrainian tales get a Ukrainian voice?

## 2026-12-23 · starukha-govorukha (no. 43, pp. 131–132) established
- «заболитъ» (p. 131): a short stroke stands over the т, perhaps the accent of «заболи́тъ» set one letter late; left out, since it stands over no vowel.
- «бѣжи» (p. 131): the ж is an italic letter from another fount; read as ж.

## 2026-12-23 · starukha-govorukha published
- «заведенныя гусли» is read as ‘wound up’ (as a clock is); ‘struck up’ is possible. «перевертывается» is read as ‘turns about’. Both are marked in the notes as our reading.

## 2026-12-23 · chudesnye-koni (no. 47, pp. 149–155) established
- Corrected as plain misprints: «требя» (p. 153) → «треба»; «И акъ» (p. 154) → «И якъ».
- Kept as printed: «взеливъ» (p. 152, elsewhere «звеливъ») and «составъ» (p. 153, elsewhere «суставъ»; an old word for a joint); «ничъ» beside «ничь» (p. 150); «устривъ» beside «зустривъ» (p. 153).
- «кетують» at the head of p. 150: the first letter is damaged; к is read from the sense. «у кишеню,» (p. 153): a faint point stands over the comma; read as a comma.

## 2026-12-23 · chudesnye-koni published
- Decided meanwhile: «взоравъ» (p. 152) must be ‘tore off’, but could stand for зорвавъ or взорвавъ, so the print is kept and the note says so; «взеливъ» and «составъ» likewise.
- «водовоза» (p. 152) is read as the horse of the water-cart; «крайнёго пальця» as most likely the little finger; «іого жинка» (p. 154) as the tsar's wife. All three are marked in the notes.

## 2026-12-23 · wave 2 (Part V) set up
- Order decided meanwhile: Емеля-дуракъ, then the other wonder tales (nos. 18, 23, 20, 21, 24, 22, 27, 28, 42, 34, 17, 54, 53, 35, 37, 25, 40, 41, 43, 26), then the rest as printed. English titles are provisional.
- Long tales: Емеля-дуракъ runs from p. 250 to p. 262, probably well over 90 units, and has no lettered variants to split by (nos. 35 and 54 are long too). Suggested for the run that establishes it: cut at paragraph breaks into `<id>-1`, `<id>-2`, … with their own source files, and say so in LOG.md. Lettered tales (nos. 6, 13, 16, 23, 30, 31, 53) stand as one part each until they are established, as in Part IV.
- Some Part V tales are not in Russian (no. 24 is in Ukrainian, no. 38 has a Belarusian title); follow the practice of nos. 41 and 47.

## 2026-12-23 · emelya-durak (no. 55), established in three parts
- Split decided meanwhile, as suggested at the set-up of wave 2: emelya-durak-1 (to «началъ скорѣе обуваться и одѣваться.»), -2 (to «опять стала на прежнемъ мѣстѣ.»), -3 (to the end).
- The two readings differed in one place: «посторонились» (p. 254) has a small speck over the third о. Decided: not an accent (the sure accents, «на́ возъ», «на̀ печь», are about three times as large and touch their letter).
- «таперь» (p. 254, line 1) is over-inked; read with а (the letter has the notched left side of an а; the page before has «та(е)перь» and «таперича»). «красной, ни» (p. 254), «его, король» and «Посланной, возвратясь» (p. 261): commas that have lost their tails. «передавилъ» (p. 257) and «тому» (p. 261, line 1): specks, no accent. «едакая» (p. 258) with е, sure.
- The print's round brackets («та(е)перь», «идитя(е)», «(то)») are Afanasyev's own and stay in the text. «содвора» (p. 257) in one word is kept as printed and not treated as a misprint.

## 2026-12-23 · emelya-durak-1, draft
- A word printed with a bracket at its very end («идитя(е)») is one token without its closing bracket, because the reader's own word splitter ends a word there. No word is lost, but the “)” stayed behind in the voice and romanisation lines. For new tales the build now takes it in through `mtHere` (conventions.md, "Modern spelling"); a rebuild of all 60 published parts gives the same files with the old and the new build. Left as they are: the published places that have the stray “)” in `say`/`tr` (nine units: morozko-a 4, morozko-b 32, lisichka-sestrichka-c 105, lisichka-sestrichka-d 18, koza 4, yorsh-shchetinnikov-a 6, yorsh-shchetinnikov-c 15 and 45, kobylyachya-golova 5), and the reader's ѣ button, which still shows “идите)” (that is `reader.html`, outside this work's files).
- «отказаны» is taken in its old sense ‘bequeathed’; «что̀ и мущинѣ въ пору идти» as ‘such that it is hard enough even for a man to go’.

## 2026-12-23 · emelya-durak-1 published
- «что̀ и мущинѣ въ пору идти» can also mean ‘such that it is a man’s job to go’; the note gives both readings, and the translation keeps ‘hard enough even for a man’.
- The change to the build was tested again: the 60 published parts come out the same, byte for byte, with the committed build and with the new one. In six of them a rebuild would differ from the file now published, with either build (morozko-a, lisichka-sestrichka-b, -c, -d, orel-i-vorona, puzyr-solominka-i-lapot), so the cause is older than this change; nothing was rebuilt.

## 2026-12-23 · emelya-durak-2 published
- «Емели» (p. 256, «не велѣлъ сказывать Емели») stands where the dative Емелѣ is needed. Decided: kept as printed, since -и for -ѣ is also a popular ending; the note says so. If it is taken for a misprint, it goes in `emend.json`.
- «двор(ецъ)» (p. 257) is read as дворецъ, by the rule for bracketed readings.
- The second footnote belongs to «изъ городу домой» (unit 18). The validator wants it at the first unit with the word, so unit 13 gives it too and says where it belongs.
- The old glossary entries велѣлъ and велитъ give the dictionary form as вели́ть; it is веле́ть. Old entries are not rewritten, so the correction is in the broadening.

## 2026-12-23 · emelya-durak-3 published
- «непримѣнно» (p. 258) is kept as printed: an irregular spelling, not a clear misprint (p. 261 has непремѣнно twice); the voice and the modern spelling have непременно, and the note says so.
- «лицемъ» is given the modern spelling лицом; «замужство» is kept as an older form of замужество.
- «разнощики» (p. 260), usually ‘pedlars’, is read as servants who carry things about the house; the note says "it seems".
- «кибитка» (p. 258) is translated ‘covered sledge’: that it is on runners is our inference from the winter of part 1, and the note says so.
- The king sets out with his ministers (p. 261) and arrives «съ принцами»; kept, with a note.

## 2026-12-23 · sivka-burka (no. 18), established in two parts
- Split decided meanwhile: sivka-burka-1 (to «живо свадьбу справили.», p. 78), sivka-burka-2 (from «У того царя было два зятя» to the end). It is the only paragraph break in the print.
- The two readings have the same text. Decided on enlargements: «ночь» (p. 74), «сдѣлано;» (p. 80) and «поросятами,» (p. 79) carry blots or ticks, not accents; «зоветъ сивку-бурку:» (p. 78) is a colon of which only the upper dot has printed.
- Quotation marks are unbalanced in two places (pp. 75 and 76) and are kept as printed; златогривая and золотогривая, «прижогъ-припалилъ» and «прижогъ, припалилъ» stand side by side in the print and are kept.
- The footnote on «достаньте мнѣ ее.» (p. 79) is recorded on «достаньте», because «ее» also stands in an earlier sentence of the part.
- English titles are provisional.

## 2026-12-23 · sivka-burka-1 published
- «Не я ли дуракъ?» (p. 76) and «Да не я ли дуракъ былъ?» are taken as ‘Wasn’t it me, the fool?’, since the brothers’ reply is about the horse; the note gives the other reading, ‘Am I not a fool?’.
- «какъ листъ передъ травой»: translated word for word; the note says that the picture is not clear and what its force is.
- «всю избу освѣтилъ» (p. 77): the tale does not say what shines; the note says that it seems to be the place where the ring struck.
- The stress of жеребей is not settled, so its glossary entry carries none. «кличь» has the modern spelling клич.

## 2026-12-23 · morskoy-tsar-i-vasilisa-premudraya (no. 23), variant a established in three parts
- Split decided meanwhile: -a-1 (to «на переднемъ дворѣ.», p. 98), -a-2 (from «Взялъ царь сундучки» to «стали пиръ пировать.», p. 102), -a-3 (to the end of the variant, p. 105). Variants b and c are listed as one part each; each is about as long as two of these, so they may be split when they are established.
- The two readings differed in three places: «раепростился» (p. 98) and «распроеи» (p. 100) have an е in the print and are misprints for с; «дѣ̀вицей» (p. 103, first time) has a real accent.
- Corrected as misprints: those two, «Висилиса», «Висилису» (p. 102), the turned mark in «ронишь?«» (p. 99), «Пускай попариться!» (p. 103), and the full stop for the question mark in the eagle's third «небось испужался» (p. 97). The last one could also be left as printed.
- Decided on enlargements: «что́ старика» (p. 103) has an acute, «что̀ старца-попа» (p. 104) a grave; the tick over «берегъ» (p. 101) is a speck.
- P. 114 of the print (PDF 299, variant c) is smeared sideways in our scan. The words that stay uncertain there must be marked when -c is established; another copy of the 1861 printing would settle them.
- English titles are provisional.

## 2026-12-23 · sivka-burka-2 published
- «Не продажная, а завѣтная» / «Сколько завѣту?»: translated ‘not for sale; under a vow’ / ‘How much is the vow?’. завѣтъ is here the condition set instead of a price; the notes say so.
- «мезинцу», «мезинцовъ», «шолудивую», «вкопаный» are older spellings, kept in the text; the modern line and the voice have мизинцу, мизинцев, шелудивую, вкопанный.
- «карги» (p. 78): Afanasyev’s footnote gives ‘crows’. The glossary has the headword карга́; the stress of the plural is not marked.
- «пока на мелкія части изломаются» (p. 80) is taken as ‘until they break’, without the не of today.
- Two inferences are marked "it seems" in the notes: the gloves hide the cut hands (p. 81), and the company in the carriage sees the fool change (p. 81).

## 2026-12-23 · morskoy-tsar-i-vasilisa-premudraya-a-1 published
- «что̀ всю скотину пріѣлъ» (p. 96): the accent stands on what is plainly the conjunction ‘that’; kept, and the note says so.
- «зачѣмъ тебя не примала» (p. 98) is read as ‘for the reason that she did not receive you’, a reproach.
- «домъ красной» (p. 98): ‘red’, from the fire; красной could also be ‘fine’. The note gives both.
- The full stop of the eagle’s third question (p. 97) is corrected to a question mark; it could also be left as printed.
- The old glossary entry смиловался gave the stress смилова́ться; it is сми́ловаться. Old entries are not rewritten, so the correction is in the broadening.

## 2026-12-23 · morskoy-tsar-i-vasilisa-premudraya-a-2 published
- «колпица» (p. 100) is translated ‘spoonbill’; words of this family were also used of a swan, and the note says so. The glossary gives no stress for it, nor for варокъ (pl. «варкѝ», p. 99): neither could be confirmed.
- «милова̀ть» and «варкѝ» (p. 99) have a printed stress, but the voice reads the line without accents and may say ми́ловать, ва́рки.
- Modern line and voice: «распроси» → расспроси, «гаркнула-свиснула» → гаркнула-свистнула, «лице» → лицо. «завтраму», «ту пору», «на встрѣчу» are left as they are.
- The older glossary entry приговаривать gave the stress приговарива́ть; it is пригова́ривать. The correction is in its broadening.
- sivka-burka-1, unit 55: «добраго» had no modern spelling, so the modern line and the voice had «добраго»; corrected to доброго (override added, part rebuilt).

## 2026-12-23 · morskoy-tsar-i-vasilisa-premudraya (no. 23), variant b established in two parts
- Split decided meanwhile: -b-1 (to «Сказалъ и улетѣлъ.», p. 109), -b-2 (from «Мужикъ долго крѣпился» to the collection line, p. 111).
- Corrected as misprints: «стоѝтъ», мѣдный городъ» (p. 107), «съ серебреными, ключиками» (p. 108), «съ свою избу» (p. 109).
- Decided on enlargements: the stroke by «проси» (p. 108) is a stray, not an accent; the point in «на̀ земь» (p. 106) is not a hyphen; the smudge after «времени:» (p. 109) is a printed space, no letter is lost. The stroke by «проси» stands where the stress falls, so it could also be taken as an acute.
- «подъ нами, — вода» (p. 107) is kept as printed. Footnote 1 of -b-1 is recorded on «съѣлъ», because «зернушко» also stands in an earlier sentence.
- English titles are provisional.

## 2026-12-23 · morskoy-tsar-i-vasilisa-premudraya-a-3 published
- «опробывать» (p. 103), «колодязь» and «въ счастіи» keep their form in the modern line; only the letters are modernised. The glossary gives опробывать without a stress: none could be confirmed.
- «не причинилъ бы зла какого» (p. 103) is read as a fear (‘I’m afraid he may …’).
- «рѣка медовая» (p. 104) is ‘of honey’; it could be ‘of mead’, but the Water Tsar drinks сыта, honey-water.
- «Пускай попариться!» (p. 103) is corrected as a misprint for попарится.

## 2026-12-23 · morskoy-tsar-i-vasilisa-premudraya-b-1 published
- Modern line and voice: «поровнялся» → поравнялся, «серебреный» → серебряный, «расчитаться» → рассчитаться (spelling only); «верстъ» → вёрст, «зернушко» → зёрнушко.
- «камѐнья» (p. 108) is stressed каме́нья by the print, but variant c prints ка̀менья; the voice reads the line without accents. The glossary headword каменье has no stress.
- zhuravl-i-tsaplya, unit 6: «верстъ» had no ё in the modern line and the voice; corrected to вёрст with the new override (that one word; nothing else in the file changes).

## 2026-12-23 · morskoy-tsar-i-vasilisa-premudraya-b-2 published
- «чудно» (p. 109) is read as чудно́ ‘odd’; the print has no stress, and the voice may say чу́дно.
- Modern line and voice: «перейдти» → перейти, «о̀-земь» → оземь; «осьмнадцать», «завтраму», «на встрѣчу», «На утро», «не доста̀ло», «Вдарился» keep their form.
- The glossary gives догонщикъ and the past plural погнались without a stress: none could be confirmed.

## 2026-12-23 · nikita-kozhemyaka (no. 20), malchik-s-palchik (no. 21), khitraya-nauka (no. 22) established
- Split decided meanwhile: khitraya-nauka-1 (to «и пошли они себѣ домой.», p. 93), -2 (from «Шли-шли, и видятъ» to the collection line, p. 95).
- Corrected as misprints: «отонру» (p. 89); «оставатѣся», «повыше, всѣхъ» (p. 91); «внрямь» (p. 93); «дочка сказываетъ», «Где-же», «серно» (p. 95).
- Decided on enlargements: «отонру» and «внрямь» have a cross-bar, н; the last letter of «ѣдетъ» (p. 93) is a damaged ъ, not ѣ; the stroke by «ушла» (p. 85) is a stray, because it stands high over the л and not over the а (it could also be a displaced accent, «ушла̀»).
- Kept as printed: «напаскудѣлъ» (p. 88); «Мальчикъ съ-пальчикъ» once without its first hyphen (p. 89: the correction would change the number of words, which the check refuses, so the note says it); «моря Кавстрійскаго» (p. 86; no sea of that name was found, and the word may be corrupt); the acute on «прохо́дить» (p. 92).
- «ударилаль» (footnote 3 of khitraya-nauka-1) is a misprint for «ударилась»; footnotes are quoted in the notes, so the note must say so.
- English titles are provisional.

## 2026-12-23 · nikita-kozhemyaka published
- «моря Кавстрійскаго» (p. 86) is kept: the letters are clear in the print, no sea of that name is known to us, and the note says that the word may be corrupt. The glossary entry has no stress.
- «зміиной» keeps its и in the modern line (змииной): the print’s bookish form, beside «змѣй».
- Kiev, not Kyiv, in the English of a Russian tale of 1861; the glossary gives both.
- Order: morskoy-tsar-i-vasilisa-premudraya-c (order 71) comes before this tale and is not yet pinned or drafted; p. 114 of the print is smeared in our scan. It was passed over in this firing, not blocked, and nothing of it is left out for the reader: the library shows the tales in the order of parts.json, so it will take its own place.

## 2026-12-23 · malchik-s-palchik published
- The name: "Finger-Boy" in the story, "The Boy as Small as a Finger" as the title. Easy to change by script if another name is preferred.
- «напаскудѣлъ» (p. 88) is напаскудел in the modern line and the voice; the usual form is напаскудил.
- «орётъ (пашетъ)» is read out with its bracket, as printed.
- «Мальчикъ съ-пальчикъ» (p. 89) is left without its first hyphen; the note says so.
- «сердешной», «отсюдова», «въ четверомъ» keep their form in the modern line.
- «рублевъ» is now рублёв in the modern line and the voice. emelya-durak-1, published earlier, had «рублев» in both; rebuilt later the same day with рублёв (units 4, 6, 7).

## 2026-12-23 · khitraya-nauka-1 published
- «покажъ» is покажь in the modern line (like рожъ → рожь), «отцемъ» is отцом.
- «во̀ время» stays two words in the modern line; the voice gets no stress marks and may say во вре́мя (‘during’) instead of во́время (‘in time’). Worth a listen (unit 11).
- «нѣтути», «встрѣчной-та», «одёжей», «сровняется», «на встрѣчу», «опять таки» keep their form.
- «ударилаль» in footnote 3 is quoted in the note of unit 16 as a misprint for «ударилась».

## 2026-12-23 · khitraya-nauka-2 published
- «сердешная», «вить», «не при чемъ», «откуда не возьмись», «на перебой», «показалася», «земи» keep their form in the modern line; «все барышники» (p. 94) is всё ‘nothing but’; «ни-за̀-што» is ни за́ што.
- «ничего не беретъ» (p. 94) is taken as ‘nothing has any effect on him’; ‘he gets nothing’ is possible, and the note says so.

## 2026-12-23 · morskoy-tsar-i-vasilisa-premudraya (no. 23), variant c established in two parts
- Split decided meanwhile: -c-1 (to «проси сундучокъ.», p. 115), -c-2 (from «Долго-ли, коротко-ли» to the end, p. 117).
- P. 114 (PDF 299) is smeared sideways in our scan. Not certain letter by letter: «насыпалъ» (-сып-), «закрома» (-ома), «большущіе» (-льш-), «извелъ» (the first two letters), «хлопнетъ» (-пн-). Both readers have these words, and they fit the outline and the sense; the notes of the units should say that the page is smeared there. «пребываетъ» (twice) is read with пре-, against «прибывать» on the same page; при- cannot be wholly excluded.
- A second copy of Part V (Moscow, Grachev, 1861) is in the Bavarian State Library, bsb10036157: https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb10036157/manifest. Its stated terms are "No Copyright – Non-Commercial Use Only" (https://rightsstatements.org/vocab/NoC-NC/1.0/), so its pages were not opened and nothing was taken from it. For the owner: may it be looked at to check these five words?
- Russian Wikisource's author page also lists a Google Books copy of Part V, 1861; its address could not be reached, so it is not known whether it is a third copy. Internet Archive searches found no other scan of Part V. The Russian State Library and the National Electronic Library (rusneb.ru) could not be reached from here.
- Corrected as misprints: «свѣтъ мы мой милый» (p. 116), «сундуч а» (p. 117). Kept as printed: «миловать крѣпко» (p. 116) without the comma that p. 115 has; the closing quotation mark after «божій вижу.» (p. 115).
- «родомъ» (p. 113) is read with a worn ъ, not as «родомь».
- English titles are provisional.
- Third look at p. 114, same day: the scan of the page is a 1-bit image, so contrast cannot help; the words were enlarged, the smear taken back, and the readings and their rivals rebuilt from clean letters of pp. 93–95. None is certain letter by letter. «насыпалъ», «большущіе», «извелъ» fit better than their rivals; «закрома» rests on the grammar after «три» and on «закромъ», «закромахъ» lower down; «хлопнетъ» has a real rival, «хлопаетъ».
- Decided (README rule 5b, a doubtful reading is not a misprint): all five stay in the text, none goes into emend.json, no gap is marked, and the units' notes must say it. Wording for the drafter:
  - «насыпалъ три закрома большущіе»: "This page is smeared in our scan; «насыпалъ», «закрома» and «большущіе» are read from their outline and the sense, not letter by letter."
  - «извелъ»: "The page is smeared in our scan, and the first two letters of «извелъ» are not certain."
  - «хлопнетъ»: "The page is smeared in our scan: «хлопнетъ» ‘gives one clap’ is the likelier reading, but «хлопаетъ» ‘claps’ cannot be excluded."

## 2026-12-23 · morskoy-tsar-i-vasilisa-premudraya-c-1 published
- The five doubtful words of p. 114 stand in the text with the agreed notes (units 51, 65, 69); «пребываетъ» is noted in 53 and 60. The question about the Munich copy (above) is still open.
- Modern line and voice: «перье» → перьё (stress taken as in звѣрьё; the print has no dots), «ножемъ» → ножом; «куды», «птичее», «божіимъ», «смертію», «помочи», «морю-окіану», «куда не шелъ», «пребываетъ» keep their form.
- «выходилъ» (unit 40) is вы́ходилъ ‘got by walking’; the voice gets no stress marks and may say выходи́лъ. Worth a listen.

## 2026-12-23 · pokatigoroshek (no. 24), ivan-tsarevich-i-elena-prekrasnaya (no. 27) established
- pokatigoroshek is in Ukrainian and follows the practice of nos. 41 and 47: text exactly as printed, translation from the Ukrainian, modern Ukrainian words in the notes, a Russian voice (the `source` line says so). Whether such tales should get a Ukrainian voice is still open (see no. 41).
- «узяла видра» (p. 119) is kept as an accusative plural, ‘took the buckets’ (a woman carries two), though the pea jumps into one, «у видро»; it is not taken as a misprint for «видро».
- Kept as printed: «— Изъјижъ … отыймешъ!»» (pp. 119–120), with a closing quotation mark after a reply that opens with a dash; «Винъ из’ нымъ поздоровалысь», a plural verb.
- Split decided meanwhile: ivan-tsarevich-i-elena-prekrasnaya-1 (to «влюбилась въ голову атамана.», p. 128), -2 (from «Попросила она Ивана-царевича», p. 128, to the collection line, p. 131). The print has only one long paragraph after that point, so the second part is the longer one.
- The editor left out words he would not print: «др....» (p. 128), «б....., п......,» and «онъ....» twice (p. 129). The points are kept as printed; nothing is filled in, and the notes should say so.
- Kept as printed: «Какъ сшибъ … богатырь-дѣвку; она и говоритъ» (p. 130) with a semicolon, «все таки» (p. 129) beside «все-таки», the fox who appears unannounced (p. 131).
- English titles are provisional.

## 2026-12-23 · morskoy-tsar-i-vasilisa-premudraya-c-2 published
- FOR ZEV, the same case as yorsh-shchetinnikov-c: «сундуч а» (p. 117), where the letter к has fallen out and left a gap, is a clear misprint for «сундучка», but validate_afanasyev.py counts words and cannot pass a correction that makes one word of two. The check was left alone: the entry was withdrawn from emend.json, the words are published as printed, and the note of unit 59 opens with the correction.
- Voice, unit 59: `mtHere` turns «сундуч» into «сундучк», so the modern line and the voice have «сундучк а», close to «сундучка́»; without it the voice would say «сундуч а». Worth a listen. A tap on the «а» gives the ordinary entry ‘and’.
- «чрезъ», «на встрѣчу», «таковы», «старшо̀му», «окаянной», «лукавой» keep their form in the modern line; «съумѣешь» is сумеешь, «найдти» найти, «тоже самое» то же самое.
- «ва̀литъ» (unit 34) is stressed on the first syllable in print; the voice gets no stress marks and will probably say вали́т.

## 2026-12-23 · tsar-medved (no. 28), chudesnaya-dudka (no. 17) established
- Split decided meanwhile: tsar-medved-1 (to «и повезъ дальше...», p. 134), -2 (from the second «Прошло ни много, ни мало времени», p. 134, to the collection line, p. 137). The print has no paragraph there: the first paragraph runs from p. 131 to p. 136.
- The bull’s name is printed with points, «бычокъ-др....нокъ»: the editor left out letters he would not print. The points are kept (four, once five); nothing is filled in, and the notes should say so.
- «Спустилъ орелъ Иванъ-царевича» (p. 134) is kept as printed: a misprint for «Ивана-царевича» is possible, but the undeclined first half may be the teller’s. The note should say so. «Нѣтъ близко!» (p. 135) is kept without the comma one expects after «Нѣтъ».
- chudesnaya-dudka, p. 72: the second reader saw accents on «по̀шли» (line 2) and «жи́лейку» (first time). On enlargements the first is a round knob touching the о, the second a small detached mark; neither looks like the printer’s accents on the same page, so both are taken as dirt. Neither can be wholly excluded.
- chudesnaya-dudka: the songs are Ukrainian («червонни» / «чорвонни», «мини», «мого̀», as printed); the notes should give the modern Ukrainian words, as in nos. 41 and 47. The voice is Russian.
- English titles are provisional.

## 2026-12-23 · pokatigoroshek (no. 24, Ukrainian) published
- Kept as printed, each with a note: the dash with a closing quotation mark (unit 62), the plural verb «Винъ из’ нымъ поздоровалысь» (55), the accusative «якъ давъ змія» (85).
- Units 81 and 84 cite Afanasyev’s own notes on the serpent’s floor (Part VIII, p. 366). They were read in the OCR file only: we have no scan of Part VIII. Worth a check when that scan comes.
- For Zev, still open: whether the Ukrainian tales (nos. 24, 41, 47) should get a Ukrainian voice.

## 2026-12-23 · ivan-tsarevich-i-elena-prekrasnaya-1 (no. 27) published
- «др....» (unit 27) is kept with its points, and nothing is filled in; the voice will say «др». Worth a listen.

## 2026-12-23 · ivan-tsarevich-i-elena-prekrasnaya-2 (no. 27) published
- The editor’s cuts are kept: «б....., п......,» (unit 6), «онъ....» (13, 19). Nothing is filled in; the note to unit 6 says what the two verbs most likely are. The voice will say the letters «б», «п». Worth a listen.
- «извести» / «известь», «яйцы», «дошедчи», «вышедчи», «привесть», «смертію» (смертию) keep their form in the modern line; «все таки» (32) is without its hyphen, as printed.
- «Послѣ начала̀» (72): the voice gets no stress marks and may say нача́ла (‘after the beginning’) for начала́ (‘afterwards she began’). Worth a listen.

## 2026-12-23 · tsar-medved-1 (no. 28) published
- «Иванъ-царевича» (unit 68) is kept as printed, with a note. «въ поднебесьи», «изъ-за облакъ», «въ конецъ», «пожалуста» keep their form in the modern line; «ростутъ» → растут, «обжогъ» → обжёг.
- «какими судьбами» (45, 61): the phrase keeps the older stress судьба́ми; the voice gets no stress marks and may say су́дьбами. «весь домъ выходилъ» (29) is вы́ходил, and the voice may say выходи́л. Worth a listen.

## 2026-12-23 · tsar-medved-2 (no. 28) published
- The editor’s cut in the bull’s name is kept: «др....нокъ» (five points in unit 14, no hyphen in unit 12). Nothing is filled in; the voice will read the two halves («др», «нок»). Worth a listen.
- «Нѣтъ близко!» (16) without a comma, and the quotation marks that change sides (8–11), are kept. «въ заперти», «въ очью̀», «подавну», «позадь», «доселева» keep their form in the modern line; «выростетъ» → вырастет.
- The note to unit 85 (Afanasyev’s birth in 1826 in the province of Voronezh, his childhood in Bobrov, and that he took down few tales himself) rests on general knowledge.

## 2026-12-23 · tsar-devitsa (no. 42), gore (no. 34) established
- tsar-devitsa, p. 202, «толкать; но»: the second reader had a comma. A thin tick stands exactly where the upper point of a semicolon would be; read as a broken semicolon. It could be dirt over a comma; the sense is the same.
- gore, p. 161, «посмотри-ко, Горе,»: the print shows a point after «ко», read as a comma without its tail.
- gore split decided meanwhile: gore-1 (to «ни на себѣ, ни на женѣ!», p. 161), gore-2 (from «Поутру проснулось Горе», the print’s own new paragraph). «Горе» is a neuter noun and a person: the notes should say so. The English titles «The Tsar-Maiden» and «Misery» are provisional.

## 2026-12-23 · chudesnaya-dudka (no. 17) published
- Taken before tsar-devitsa and gore-1, -2, which stand earlier in the order: it was already drafted. Order is not changed; tsar-devitsa comes next.
- «все ровно» (unit 4) and «тоже самое» (27) keep their form in the modern line and the voice (today всё равно, то же самое), with notes.
- The five songs keep the print’s Ukrainian and are read by the Russian voice. Worth a listen; «мого» is мого́ and may be misread.
- The note to unit 54 (Afanasyev’s birth in Voronezh province, his childhood in Bobrov, how few tales he took down, the Ukrainian villages in the south of the province) rests on general knowledge.

## 2026-12-23 · tsar-devitsa (no. 42) published
- «въ тоже самое время», «пожалуста», «по праздничному», «окіана-моря», «энто», «Мачиха» keep their form in the modern line and the voice; «имянины» → именины, «зайдти» → зайти, «незваннаго» → незваного, «названными» → назваными.
- «русскаго духу … а нынѣ самъ пришелъ» (47, 54, 64): the masculine fits the scent and the guest; translated of the scent, with a note.
- Four older glossary entries had a wrong stress and were corrected, not broadened: «вѣдаю», «нескоро», «слыхала», «слыхалъ». Meaning and parse are unchanged.
- «дѣвица» has two stresses in Russian; the print marks дѣвѝцами, so the glossary has Царь-деви́ца. The voice gets no stress marks. Worth a listen, with «окиана-моря» and «назваными».
- The title “The Tsar-Maiden”, provisional until now, is kept. The notes on Koshchey’s egg (84), name days (87) and betrothal (11) rest on general knowledge.

## 2026-12-23 · gore-1 (no. 34, part 1 of 2) published
- «имянинахъ», «имянинникъ» → именинах, именинник, «прійдутъ» → придут in the modern line and the voice; «на утро», «отъ того, что», «назавтрее», «родимой», «бѣдной» keep their form.
- For gore-2, decided: «уподчивалъ» → употчевал. It is the old spelling of the same verb (потчевать), not another word, like «имянины». «подчивать», «подчиваетъ» in earlier tales were left letter for letter, and their glossary stress (подчи́вать) should be checked against Dal; not changed here.
- «назавтрее»: the stress наза́втрее is given by analogy with наза́втра. «пропилъ», «пропили» have two accepted stresses; the glossary gives both. Worth a listen.
- One older glossary entry had a wrong stress and was corrected: «все-таки» → всё́-таки. Meaning unchanged.
- The title “Misery”, provisional until now, is kept. The notes on the merchant estate (2), name-days (12), the tavern (42) and Горе-Злочастіе (38) rest on general knowledge.

## 2026-12-23 · gore-2 (no. 34, part 2 of 2) published
- «уподчивалъ» → употчевал, «разстаться» → расстаться, «имянины» → именины in the modern line and the voice; «посмотри-ко», «кажной», «до тла», «по старому, по прежнему» keep their form.
- «наѣдками»: the stress нае́дками is by analogy; no dictionary consulted has the word. Worth a listen.
- «посмотри-ко, Горе» (p. 161): the print’s mark after «ко» looks like a point and is taken as a comma, as the source file says.
- The notes on the gold coin (16), name-days (27), mead (34), the shut-in boaster of other tales (65) and Novgorod province (69) rest on general knowledge.

## 2026-12-23 · ivan-suchenko (no. 54) established in three parts, part 1 published
- Split at the print’s own paragraphs: pp. 241–244, 245–247, 247–250 (about 960, 710 and 760 words). The later Part V orders moved up by two.
- «а́жъ» (p. 244, once): the stroke is higher than the other accents and may be a flaw; kept, as both readings have it. «разомъ родили» (p. 241): the wedge between the words is taken as a speck, not a hyphen.
- «проживать-дни» and «взялъ-половою» (p. 243) look like dashes printed as hyphens; kept in the text and the modern line, with notes. «по своему» stays two words in the modern line.
- «огладала» (for оглодала) is kept as printed, with a note, not treated as a misprint. «ковета» is unexplained: Afanasyev put his own «(?)» after it.
- The stresses Суче́нко, Поваре́нко, Царе́нко, Поля́нин are a choice; the print marks none. The voice gets no stress marks. Worth a listen.
- The Sonnet glosser had 20 of 161 entries corrected in review (mostly the stress of the names, one invented meaning). All were caught before publishing; recent tales had the glossary written by the drafter with 0–2 corrections. If part 2 shows the same, move the role back to the strongest model (README, "Models").

## 2026-12-23 · utka-s-zolotymi-yaytsami (no. 53), beznogoy-i-slepoy-bogatyri (no. 35) established
- Split decided meanwhile: utka by its lettered texts, -a and -b; beznogoy into -1 (to «даромъ вамъ это не пройдетъ!»», p. 169), -2 (to «обѣдъ готовитъ, бѣлье моетъ.», p. 172), -3 (from «Вотъ и повадилась»). The last cut falls inside a printed paragraph, because the print has only four; part 3 therefore opens with a paragraph that the print does not have.
- Corrected as misprints: «нродалъ», «накунилъ» (p. 238); «ни отъ роду» (p. 171); «дубовая шапка сѣлъ» without its comma (p. 173).
- Decided on enlargements: «нродалъ» and «накунилъ» have a cross-bar, н; «можеть» (footnote, p. 165) ends in ь, a misprint for «можетъ» (footnotes are quoted in the notes and not corrected by emend.json); no accent on «человѣкъ» (p. 239) or «деньги» (p. 238), where strokes stand over a vowel that does not carry the stress.
- Kept as printed: «покажъ» (p. 234, as «покажъ» in no. 22); «Взяли-пополамъ раздѣлили» (p. 236) and «къ отцу-къ матери» (p. 237), hyphens probably for a dash: a correction would change the number of words, which the check refuses, so the notes say it; «Катома дядька» once without its hyphen (p. 172); «сильно, что̀ онъ» with the accent (p. 169); «не знали кого царемъ» without a comma (p. 239).
- English titles are provisional.

## 2026-12-23 · utka-s-zolotymi-yaytsami-a (no. 53 a) published
- Taken before ivan-suchenko-2 and -3, which stand earlier in the order: it was already drafted. The order is not changed.
- «взяли-пополамъ» (47) and «отцу-къ» (70) are single words to the reader’s splitter. The modern line has взяли пополам, отцу к; the voice line keeps the hyphen. Worth a listen.
- «царемъ» → царём is a new override; earlier parts were published with царем and are not rebuilt.
- «анбарахъ», «роздыхъ», «яйцы», «обѣдни» (dative), «куды», «одноё» keep their form in the modern line and the voice; «покажъ» → покажь.
- The notes on the cast of the net (5), нужный ‘poor’ (14) and the signet ring (61) rest on general knowledge.
- The title “The Duck with the Golden Eggs”, provisional until now, is kept, with “(first telling)”.

## 2026-12-23 · utka-s-zolotymi-yaytsami-b (no. 53 b) published
- «севодни», «нѣкіимъ», «кланятися», «всеё», «счастіе», «здоровьи», «вороты» keep their form in the modern line and the voice; «придти» → прийти, «прикащикъ» → приказчик. «на яву» stays two words (today наяву), because the number of words may not change.
- Stresses found in no source consulted, given from knowledge: сицевы́й, поня́ться, Фети́нья, Абро́сим. The stress of the man’s name Луга is not known, and the glossary says so. Worth a listen.
- The footnote «въ-правду» (p. 237) is read as ‘really’ (he really did see a duck); Afanasyev does not explain it.
- The notes on feeling a duck for eggs (11), поняться of marrying (21) and кавалеръ (61) rest on general knowledge.

## 2026-12-23 · ivan-suchenko-2 (no. 54, part 2) published
- «вытягайте», «отымешь», «увесь», «русска», «воня̀», «ходоромъ», «сорокопудовая» keep their form in the modern line and the voice; «Взяла-все» keeps its hyphen (взяла-всё).
- вытяга́йте is stressed after Ukrainian витяга́ти; Russian dictionaries list only a perfective вы́тягать, which would give вы́тягайте. Worth a listen. пру́гами, сорокопудо́вый and зми́ев were found in no source consulted and are given from knowledge.
- The notes on scattering a serpent’s ashes (25), the coarseness of дрыхнуть (55) and a kingdom rolled into an egg (64) rest on general knowledge.

## 2026-12-23 · ivan-suchenko-3 (no. 54, part 3) published
- «въ-четверомъ» → вчетвером; «да-й», «покличь», «заглянь», «весильномъ», «шматья» keep their form in the modern line and the voice. «па̀ра» (steam) is read like пара ‘pair’, which is right.
- Stresses found in no source consulted, given from knowledge: загля́нь, веси́льный (in Russian spelling), сорто́в, сообщена́. Worth a listen.
- The notes on the two tubs (12), Sunday weddings (32), Cossack forelocks (65), wedding crowns (72) and Maksimovich’s dates (73) rest on general knowledge.
- ivan-suchenko-2 went live a few minutes before its status in parts.json was set to published and its claim released; both were put right in the commit of part 3.

## 2026-12-23 · beznogoy-i-slepoy-bogatyri-1 (no. 35, part 1) published
- The title has “Hero” (provisional, from parts.json), the text “bogatyr”.
- «балх(к)онѣ» → балконе (the print’s own bracket), «вкопаной» → вкопанной, «нарѣченной» → наречённой. «ожениться», «нѐшто», «стремено», «накладена», «промежду̀» keep their form in the modern line and the voice; «по твоему» stays two words.
- The riddle is not explained in the tale; the note to unit 23 gives our reading and says so.
- Stresses found in no source consulted, given from knowledge: Като́ма, раскручи́ниться, накла́дена, по́ру-вре́мячко. Worth a listen.
- The notes on wedding crowns (42), the boyars’ council (29) and breaking in a horse (43) rest on general knowledge.

## 2026-12-23 · beznogoy-i-slepoy-bogatyri-2 (no. 35, part 2) published
- «съ просонокъ» and «въ припрыжку» stay two words in the modern line (today спросонок, вприпрыжку), because the number of words may not change. «неужли», «милостина», «прыскучему», «замѣсто», «смертію» (смертию) keep their form.
- Stresses found in no source consulted, given from knowledge: прыску́чий, сильномогу́чий, богода́нный, жела́ться, убо́женький, ми́лостина, короле́внин. Worth a listen.
- «названная» is read на́званная by its modern spelling; songs and tales say назва́ная. The glossary gives both.

## 2026-12-23 · beznogoy-i-slepoy-bogatyri-3 (no. 35, part 3) published
- «въ мигъ» stays two words in the modern line (today вмиг); «ажно», «пособляетъ», «волоса», «одёжу», «колодезь», «привесть» keep their form. «Катома дядька» stands once without its hyphen, as printed.
- The voice may misread «спа̀ла» (спа́ла ‘fell’, not спала́ ‘slept’), «на̀ тебѣ» (на́), «за̀ косы» (за́ косы) and «погоню» in unit 43 (погоню́ ‘I shall drive’, not пого́ню ‘pursuit’). Worth a listen.
- Stresses found in no source consulted, given from knowledge: сграба́стать, целю́щий, живу́щий, сми́рненько, спа́ла, волоса́, уве́дать, возмоли́ться.
- The notes on searching the head for lice (8), scattering a witch’s ashes (20) and dead and living water in other tales (22) rest on general knowledge.

## 2026-12-23 · tsarevich-i-ego-sluga (no. 37) established
- Split decided meanwhile: -1 (to «напраслину наговаривають.»», p. 182) and -2 (from «Вотъ задумалъ царь», p. 182), at a paragraph end of the print.
- Corrected as a misprint: «змѣиней» (p. 183), for «змѣиной».
- Decided on enlargements: «казни;» (footnote, p. 179) is a semicolon; no accent on «думать-гадать» (p. 181), where a detached stroke stands high over the у.
- The print sets single letters in italic to mark dialect sounds («узялъ», «хфунтъ», «посылаить», «Доклада̀ють», «отвѣчаеть», «дочерю», «страженіе», «вгодно» …): these forms are kept and are not misprints; the italic itself is recorded in the source comments, not in the text.
- Kept as printed: «накормила-напоила» at a line end (p. 182; perhaps a lost comma); «сдѣлалъ-таки-сдѣлалъ»; «тоже» for то же (p. 182); «думаетъ;» and «царицу;» in the footnote.
- English title is provisional.

## 2026-12-23 · tsarevich-i-ego-sluga-1 (no. 37, part 1)
- Dialect forms keep their shape in the modern line and in the voice: узял, хфунт, посылаить, приказываить, отвечаеть, стережёть, гонить, докладають, поиман, сваво. The exception is «у(въ)», read «в» (key «увъ», with its own override for the word clip).
- «се́мъ-ка» stays «сем-ка» (dictionaries have сём-ка); «израненые» is modernised as израненные.
- Stresses given from the forms, not found in a dictionary: назва́нник, упутля́ть, нака́тинка, присове́тать, мудёр.

## 2026-12-23 · tsarevich-i-ego-sluga-2 (no. 37, part 2) published
- «страженіе», «вгодно», «этую», «помогнётъ», «возьметь», «кострюли», «расказнилъ» keep their shape in the modern line and in the voice; «дядиньки» → дяденьки and «свиснулъ» → свистнул are treated as spelling (as in no. 23).
- Stresses found in no source consulted, given from the forms: страже́ние, вго́дно, слу́жбишка, э́тую, расказни́ть, назва́нник, помогнёт. Worth a listen.
- «не было̀» (67) is printed with the accent on было̀; the voice may say не́ было.
- Vtorov’s dates (1818–1865) in the note to unit 68 rest on general knowledge.

## 2026-12-23 · zmey-i-tsygan (no. 25) established
- Decided on enlargements: no accent in «ну давить» (p. 121), where a flat stroke stands high over the у; «готовъ» (p. 123) with a broken ъ, not ь; the worn dots in «Что-жъ», «неужли-жъ», «длинную-длинную» are hyphens; the specks between «въ» and «избу» (p. 122) and before «голые» (p. 123) are not signs.
- Kept as printed: «ждалъ ждалъ» without a hyphen the first time (p. 122); «Брешишь»; «свиснуть» and its forms; «повыскочутъ»; «пріймутся».
- English title is provisional.

## 2026-12-23 · okamenyeloe-tsarstvo (no. 40) established
- Corrected as a misprint: the collector’s line (p. 197) has its closing bracket but no opening one; «(» supplied before «Записана».
- Decided on enlargements: «стоѝтъ» (p. 196) grave, «стои́тъ» and «уви́дялъ» (p. 197) acute, kept as they stand; no accent on «страшняй», «оживился» or «сказка» (specks, damage).
- The spelling by ear («чево», «ево», «пошолъ», «Вдрукъ», «думатъ», «ешшо», «пушше», «страшшили» …) is the recorder’s and is kept; the brackets in «изжок(г)ъ», «лёк(г)ъ» are the print’s own.
- English title is provisional.

## 2026-12-23 · zmey-i-tsygan (no. 25) published
- «Брешишь» → брешешь, «свисн-» → свистн-, «всего-на́-всего» → всего-навсего are treated as spelling; «какой-такой», «повыскочутъ», «наклали», «пріймутся», «неужли», «нѐшто» keep their form in the modern line and the voice; «по своему», «по твоему», «на встрѣчу» stay two words.
- The voice may say змея́ ‘snake’ for зме́я (accusative of змей) in units 38 and 85. Worth a listen.
- Stresses found in no source consulted, given from the forms: чёртов, цыганёнок, повы́скочить, дру́жка, при́ймутся.
- The provisional English title is kept.

## 2026-12-23 · okamenyeloe-tsarstvo (no. 40) published
- Decided: spelling by ear that sounds the same in standard Russian is modernised (чево → чего, likewise ево, нево, тово, этаво, однаво, живова, крѣпкова, ничево; пошолъ → пошёл; Вдрукъ → вдруг; распросила → расспросила; изжок(г)ъ → изжёг, лёк(г)ъ → лёг). What sounds different keeps its shape in the modern line and the voice: думат, прибегат, подпускат, приезжат, спрашиват, забегат, опеть, кажду, ешшо, пушше, страшшили, страшняй, залезти, увидял, откудова. Older tales left «нечево», «дряннова», «пашолъ» as printed; they were not touched.
- Stresses found in no source consulted: снопу́ха, сту́кот, осо́бливо, промоли́ться, забе́гать. Worth a listen, with «дьявола̀» (nom. pl.; the voice may say дья́вола).
- Zyryanov’s patronymic, dates (1830–1884) and the words about him in the note to unit 37 rest on general knowledge.
- The provisional English title is kept.

## 2026-12-23 · chudesny-yashchik (no. 41) established
- Corrected as a misprint: p. 198 «возьми вонъ ту карету; какъ только сядешь — зашшурся. «Нашъ парень …»: the « stands where the master’s words are over, and they have no marks of their own; read «возьми … зашшурся.» Нашъ парень ….
- Decided on enlargements: «всякѝ» (p. 198, second time) has a grave, set between к and и and given to и; the first «всяки» (p. 197) has only a speck over с; «послѣ̀дѣ» grave; «яшшичокъ» (p. 200) with шш, not щ; no dash after «началъ» (p. 199).
- Least certain word: «шшили» (p. 199, first word), nearly a solid block of ink; read from the widths of the letters and the sense.
- The spelling by ear is the recorder’s (Zyryanov, as in no. 40) and is kept; the bracket in «очуд(т)ился» is the print’s own. «его» once beside «ево», and «прикажетъ» (p. 199) beside «прикажите» (twice), are as printed.
- English title is provisional.

## 2026-12-23 · chudesny-yashchik (no. 41) published
- Decided, on the rule of no. 40 (what sounds the same in standard Russian is modernised, what sounds different keeps its shape). Modernised: the genitives in -во; можотъ, когда-жо, ушолъ, превзошолъ, гостинцовъ, ключь, здравстуй, дватцеть, двѣнатцеть; збирала → сбирала, шшили → сшили; трести, потресли, трехнулъ → трясти, потрясли, тряхнул; прикажите → прикажете (future, by the sense); Неоткуда → ниоткуда. Kept: знат, думат, таскат, болтатся, вешши, яшшик, женшшин, зашшурся, выташшите, нишшу, ешшо, опеть, шопчот, скоряя, скоряй, отнимёт, всяки, другу, како-то, третей.
- «здравстуй» does drop a sound, but is modernised so that the voice does not misread it.
- отваживаться / отвадиться (unit 26) as ‘nurse, bring round’ rests on the sense; the dictionaries looked at give only ‘break a habit’.
- Stresses or forms found in no dictionary consulted: после́д ‘the end’, нездра́шной, защу́риться, то-друго́, шо́пчот, наспу́сканы, вы́таскать. Worth a listen, with «дорогѝ» (unit 6; the voice may say доро́ги), «скоряя», «болтатся».
- The provisional English title is kept.

## 2026-12-23 · soldat-izbavlyaet-tsarevnu (no. 43) established
- Split decided meanwhile: -1 (to «Спокойно, государь-батюшка!», p. 208) and -2 (from «На другую ночь», p. 208), at a paragraph end of the print.
- Corrected as a misprint: «чуть было солдатъ до̀ смерти ни убилъ» (p. 209), for «не убилъ».
- Decided on enlargements: «давай, говоритъ» (p. 207) has a comma with a speck above it, not a semicolon; «выскочатъ» (p. 211) has no accent (the stroke over о is much thinner than the printed accents): these two are the least certain; «ку̀баремъ» (p. 208) has a short grave; the slanting stroke over «проводила» (p. 208) is no accent.
- Kept as printed: «Кто йдетъ?» with й (a sentry’s call as it sounds after a vowel); «неможетъ» ‘is ill’ in one word; «чугунной» and «чугунный прутъ»; «пожалуста»; «То то!» without a hyphen.
- titleEn changed from “The Soldier Rescues the Tsarevna” to “The Soldier Rescues the Princess (part 1, 2)”: царевна is “the princess” in the house renderings. Provisional.

## 2026-12-23 · soldat-izbavlyaet-tsarevnu-1 (no. 43, part 1) published
- Decided, as spelling only, modernised: солдацки → солдатски, щолкнетъ → щёлкнет, распрашивать → расспрашивать, расчету → расчёту, войдти → войти. Kept: йдёт, неможет, баушка, спокою, завтраму, отворену, пожалуста, завсегда. «На утро», «По солдацки», «То то» stay two words.
- «баушка» is stressed ба́ушка in the glossary (from ба́бушка), against the online Dahl’s бау́шка.
- Not confirmed in a dictionary: улепётывать, поти́ше, цара́пка as a hand tool, уре́зать ‘hit hard’; крести ‘clubs’ (unit 55); the use of chalk and glue for a soldier’s kit (unit 48).
- Worth a listen when there is audio: «неможет» (немо́жет), «баушка» (ба́ушка).
- The provisional English title is kept.

## 2026-12-23 · soldat-izbavlyaet-tsarevnu-2 (no. 43, part 2) published
- Decided, as spelling only, modernised: влѣзитъ → влезет (the unstressed ending written by ear), изхлесталъ → исхлестал, разстегивать → расстёгивать. Kept: трожьте, недалеча, накладено, мудрёной, ведёрку; «на встрѣчу» and «право слово» stay two words.
- «внучки» (units 6, 15) is read as внучки́ ‘grandsons’ (внучокъ), not вну́чки ‘granddaughters’. Worth a listen when there is audio, with «ѝзбу» (unit 66; the voice may say избу́).
- Not confirmed in a dictionary: the stress букови́ще; царапка as a tool; накла́дено; ведёрка as a feminine; трожьте.
- The older glossary entry for трещитъ has a headword without its stress mark (треща́ть); left, since old entries are not rewritten.
- The Sonnet glosser’s work needed 17 corrections in 108 entries, mostly small (one wrong case, one wrong verb form); the reviewer’s check of every entry is needed.

## 2026-12-23 · neumoyka (no. 26) established
- No correction to the print. «король» (p. 125, once) stands beside «царь» for the same man: a slip of the teller or a trace of another telling (the variant in the footnote, p. 124, has «король»), not a misprint; kept, and said in the note.
- Decided on enlargements: a full stop, not a colon, after «денегъ дѣвать» (p. 124; the upper dot is out of line and a capital follows; the least certain sign); «что да̀ромъ» (p. 126) with no accent on «что» (a point on the т); no hyphen in «живетъ богатѣетъ» (p. 124).
- English title is provisional.
- Footnote 1 belongs to «въ чистую» (both words in italics); its key in the source file is the single word «чистую», because the validator looks footnotes up by one word.

## 2026-12-23 · neumoyka (no. 26) published
- For the voice, when audio resumes, worth a listen: «въ займы» stays in two words, so it may be read за́ймы for взаймы́ (unit 34); «воза̀» may be read во́за (unit 59; the printed accent is not in `say`); «въ чистую» is чи́стую here, вчисту́ю in the dictionary (unit 1).
- Not confirmed in a dictionary: повязаться съ ‘tie oneself to’ (unit 50), пристать ‘grow tired’ (unit 2).

## 2026-12-23 · gusak (no. 2) established
- No correction to the print. The missing comma in footnote 2, «говоритъ мужикъ выбирай дерево» (p. 20), is probably a slip, but it stands in a footnote, which is only translated; kept.
- Decided on enlargements: a semicolon, not a colon, after «съ сѣномъ» (footnote 1, p. 19; the least certain sign); one grave only on «на̀крѣпко» (p. 20; the stroke above к and р is dirt).
- The keys of the footnotes in the source file are «попомнишь» and «защемилъ», not «гусака» and «руку»: the validator looks for the first unit with the word, and these two occur once.
- English title is provisional.

## 2026-12-23 · skryaga (no. 3) established
- No correction to the print.
- Decided on enlargements: one dash and a speck in «послужу ему — хоть» (p. 22); no accent on «алтарь» (p. 22; the stroke stands high over the р); a full stop before the dash in «бѣдной. — Эхъ» (p. 23).
- English title is provisional.

## 2026-12-23 · ne-lyubo-ne-slushay (no. 4) established
- No correction to the print. The title is printed «СЛУШАИ», without the breve on the last letter (p. 23); it is kept so in the source file, and titleRu has «слушай».
- «упряжъ-то» (p. 24) is printed with ъ where the word now has ь (упряжь): a spelling, not corrected; the modern spelling gives «упряжь-то».
- Decided on enlargements: an acute, not a grave, in «до́ смерти» (p. 23; the only acute of the tale, and the least certain sign); «ноги!» with an exclamation mark whose point is worn away (p. 23).
- English title is provisional.

## 2026-12-23 · gusak (no. 2) published
- For the voice, when audio resumes, worth a listen: «сто̀итъ» may be read стои́т (unit 10; the printed accent is not in `say`); тёплы, дохтур, эдаком are folk forms kept in `mt`; «въ волю» stays two words (unit 33).
- Not confirmed in a dictionary: обоймище ‘a pair of arms’ reach’ (footnote 2, unit 29); from the sense.

## 2026-12-23 · skryaga (no. 3) published
- For the voice, when audio resumes, worth a listen: «до гола̀» may be read го́ла (unit 22) and «нѐ отдалъ» loses its accent (unit 56), since the printed accents are not in `say`; «въ займы» may be read за́ймы for взаймы́ (unit 8), as in neumoyka. Folk forms kept in `mt`: богатой, бедной, всякой, хошь, горючьми, возжалел.
- Not confirmed in a dictionary: снарядить ‘dress (the dead)’ (unit 37), горю́чьми, возжале́ть.

## 2026-12-23 · ne-lyubo-ne-slushay (no. 4) published
- For the voice, when audio resumes, worth a listen, since the printed accents are not in `say`: «Доро̀гой-то» may be read дорого́й (unit 13); «ѝзъ лѣсу» and «до́ смерти» may lose the stress on the preposition (units 32, 23); «попадали» must be попа́дали (unit 9); «медку» is медку́ (unit 40). Folk forms kept in `mt`: бойсь, испустя, просторной, колодязя, бедной, самой.
- Not confirmed in a dictionary: натюкаться ‘get tipsy’ (unit 9), порастрясти (unit 13), валять ‘tear along’ (unit 35); all from the sense.

## 2026-12-23 · narodnye-anekdoty (no. 1) established
- Split decided meanwhile: four parts, each a run of whole anecdotes (a–b, c, d–i, k–aa); one part for each letter would give twenty-four texts, most of them two to five sentences long.
- Corrected as misprints: «ты насъ.»» (p. 11, a closing quotation mark that nothing opened); «я со жгу» for «я сожгу» (p. 15, a hyphen lost at the line end); «кажется. дорого» for «кажется, дорого» (p. 17).
- Decided on enlargements: «на гумно» (p. 15), last letter filled in, could be е; «Ни, человиче!» (p. 7), a comma with a speck over it, not a semicolon; «лучше бъ» (p. 17) without a hyphen; the reflexives вздумаласъ, случилосъ, сдѣлаюсъ and so on really have ъ.
- Left out: the stop after the footnote marker at «мордзвина! ²).» (p. 14), which belongs to the marker.
- «Хохолъ», the old mocking name for a Ukrainian, and the jokes at the cost of Gypsies, Chuvash, Mordvins, Tatars and Mari (Cheremis) are translated as they stand, with a plain note.

## 2026-12-23 · narodnye-anekdoty-1 published
- For the voice, when audio resumes: a Russian voice reads Belarusian (a) and Ukrainian (b). «ѣу» is read еу, «видѣу» видеу, «билѣ» биле; the label b is read as Russian б.
- From the sense, not confirmed: «тай не згадаймо» (unit 14), «пидъ сю штуку» ‘of this kind’ (unit 42). The Ukrainian words were checked in Hrinchenko and Zhelekhivsky (review.md lists those not found: струмена, пранцива, дробына, дурне, узлизъ as spelled). The Belarusian forms кажиць, ѣу, видѣу are uncertain: Nosovich was searched only in raw OCR.
- The note on N. I. Vtorov and on the Ukrainian settlement of Voronezh province (unit 72) is general knowledge.

## 2026-12-23 · narodnye-anekdoty-2 published
- Modern spelling: respelled where only the letters differ (шыть → шить, хошъ → хошь, чово → чего, што-нибуть → што-нибудь, подошолъ → подошёл); kept as dialect sound: толька, многа, ищо, бисъ, топерь, -цца, крычишь, што, хто, and the reflexives in -съ (случилос).
- From the sense, not confirmed: дака = дай-ка (unit 4), шутя ‘easily’ (21), кончики as the ends of the thread (55), вынисти as an infinitive (60); the note on unblessed food and unclean spirits (41) and on the villages round Vasilsursk (72) are general knowledge.

## 2026-12-24 · narodnye-anekdoty-3 published
- «я со жгу тебя» (unit 76) is plainly сожгу with a hyphen lost at the line end, but the validator counts words and refuses two words read as one. Published as printed, with a note; the emend.json entry is withdrawn.
- Not verified: the stress of поко́ле (поколи, unit 35; Dahl’s online copy marks only поко́ль); the stress of обручик, бигемета, усья харесья, коргешки, жерьбій, дѣвуку.
- From the sense, not confirmed: «не замъ» as a clipped не замай (73), «жити» as an infinitive (65), «сдѣлаюсъ съ» ‘settle with’ (9, 76), усья харесья as Іисусе Христе (20). The notes on the Mordvins, the Mari, Cosmas and Damian and the casting of lots are general knowledge.
- Modern spelling: respelled where only the letters differ (рош(ж)ъ → рожь, вёсъ → вёз, лёкъ → лёг, лошать → лошадь, русскова → русского); kept as dialect sound: дз, ц, лутчи, таво, яго, -си, -са, -съ.
- The jokes laugh at Tatars, Mordvins and Mari; translated as they stand, with a plain note.

## 2026-12-23 · lutonyushka (no. 5) established
- No correction to the print. parts.json gave p. 24 only; the tale runs to p. 26.
- Decided on enlargements: no accent on «Знаешь» (p. 25) or on «мужикъ совсѣмъ потонулъ» (p. 26). The marks there are twice as thick as the print’s accents, stand higher and do not taper; one of the two readers took them for an acute and a grave. They are the least certain signs of the tale.
- «сколько не считаемъ» (p. 26) stands beside «сколько ни считали» a line before: an old spelling, not a misprint; kept.
- «вы всѣ на лицо!»» (p. 26) closes a guillemet that was never opened; kept.
- English title is provisional.

## 2026-12-24 · lutonyushka (no. 5) published
- For the voice, when audio resumes: «муку» must be му́ку (unit 29); на́ поле, на́ воду, мо́лодец lose the printed accent in `say` (27, 33, 38, 55); «здорово» is здоро́во (62); «к....» (47) is a bare letter. строютъ, кажной, доброй, цѣлой, всякой keep their folk forms; «по пусту», «на лицо» stay two words.
- Not confirmed: the stress of Лутоня, Лутонюшка and ужище. The word cut by the print, «к....» (unit 47), is taken as a term of abuse and is not guessed at.
- General knowledge, not looked up: the autumn slaughter (2), the artel (49), the greeting at table (51).

## 2026-12-24 · vor (no. 6) established
- parts.json gave p. 27 only; the tale runs to p. 34. Split at the print's own letters a, b, c.
- No correction to the print.
- Decided on enlargements: «тутъ какъ тутъ, стащилъ» (p. 27) has a comma worn to a slanting dot, not a full stop (the least certain sign); «просонокъ» (p. 33): the к is a blot, read by its outline and the sense (the least certain letter).
- «дороги на лежняхъ» (p. 33) is printed without a space, «дорогина»; the space is supplied in the source file, not in emend.json. The reviewer may prefer it there.
- Kept as printed: «плетей?»» (p. 29); «Слушаю-съ! отвѣчаетъ Иванъ, то̀тчасъ» (p. 28); «прикажите» for «прикажете» (p. 27); «осѣдланаго» with one н (p. 29); «лѣзитъ» (p. 30); то́тчасъ once with an acute, once with a grave; «с..... сынъ» with five points (p. 34).
- English titles “The Thief (first, second, third telling)” are provisional.

## 2026-12-24 · vor-a (no. 6, first telling) published
- For the voice, when audio resumes: `say` loses the printed accents, so listen for уса́ (4–7), работа́ть (11), на́ сторону (25), замка́ми (39), плачу́ (40), замко́в (45), на́ спину (65). барской, любимой, ощипанной, всякой, керженской keep their folk endings.
- «прикажите» (11) is read as прикажете, with the question; the text keeps the print.
- Not confirmed: the stress of плугатарь and рогозинный. General knowledge, not looked up in the review: serfdom (9), the Old Believers, their preceptors and the anathema (54, 73).

## 2026-12-24 · narodnye-anekdoty-4 published
- Modern spelling: извощикъ → извозчик, утонишь → утонешь, батинька → батенька, въ-потьмахъ → впотьмах; солонницы keeps its form. For the voice, when audio resumes: the label aa is read «аа», the collector’s «k—z» «к—зет»; the printed accents of на́ реку, на́ спину, за́ волосы are not in `say`.
- Not confirmed in a dictionary: набузовать ‘cram full’ (unit 89; Dahl has ‘beat’), the stress of солонница and of Volkonidin’s name, the Ukrainian words. The word cut by the print, «к......» (unit 2), is taken as an insult to the mother and cut in the English too.
- General knowledge, not looked up: Russians and Ukrainians round Chorny Yar (88), the ring of the shaft bow (85), the measures in litres (62–64).

## 2026-12-24 · vor-b (no. 6, second telling) published
- For the voice, when audio resumes: `say` has no accents, so listen for попа́дали (unit 40), слегу and слеги (58, 64), повода́ (50, 59), на́ пол and на́ лошадь (40, 61). «пріймемъ» stays приймем, a folk form.
- Not confirmed in a dictionary: the stress of слегу and of the plural of слега. The dialect word «рыльи» (footnote 1) is kept in Russian and explained only by the print’s own рель, качели.
- General knowledge, not looked up: «Рады стараться» as the soldiers’ answer (57), міръ beside миръ (12), the devil pictured with horns and a beard (39), Maloarkhangelsk (74).

## 2026-12-24 · vor-c (no. 6, third telling) published
- Not confirmed: the stress of Каныга, Лыга, лежняхъ and побѣгли (marked uncertain in the glossary).
- For the voice, when audio resumes: `say` has no accents, so listen for the printed stresses «вперѐди» (unit 11), «подхо̀де» (12), «поза̀ди» (17). «с..... сынъ» (25) has one bare letter.
- General knowledge, not looked up: who N. I. Vtorov was (30), ф for хв in southern speech (4).

## 2026-12-24 · shut (no. 7) established
- Split decided meanwhile: -1 (to «поѣхалъ.», p. 37) and -2 (from «Вотъ ѣдётъ шутъ», p. 37), at a paragraph end of the print.
- Corrected as a misprint: «епускай, братъ» (p. 39), for «спускай, братъ». The first letter is a closed е on the enlargement; one of the two readers took it for с. It is the least certain letter of the tale.
- Decided on enlargements: no accent on «ѣхать» (p. 34, a stroke fused with the а; the least certain sign), «пятой» (p. 38, a thin hair) or «доплелись».
- Kept as printed: the dialect letters in italics are listed in the headers of the source files; letters in round brackets are the print’s own; «чево-жо», «што» and «ево» beside «чего» and «что».
- English titles “The Jester (part 1, 2)” are provisional.

## 2026-12-24 · shut-1 (no. 7, part 1) published
- «есь таки законы» (50) is read as такіе ‘such’; the particle ‘after all’ is possible.
- Not confirmed: the stress of пресница, повѣтриться, зарабливать (marked uncertain).
- General knowledge, not looked up: groomsmen and charms at weddings (43, 44).

## 2026-12-24 · shut-2 (no. 7, part 2) published
- «(в)скочи» (28) leaves a stray “(” before вскочи in `say` and `tr`: mtHere takes in only a closing bracket, and the build was not changed.
- Uncertain: «не докуль» (48, the note says so); «буры да коуры» as the sound of bubbling (63).
- Not confirmed: the stress of семигривенникъ, скашлялъ, убѣгомъ (marked uncertain).
- General knowledge, not looked up: Cossacks as town police (7), носить of a laying hen (15), weddings убѣгомъ (54).

## 2026-12-24 · fomka-shut, batrak, durachok (nos. 8–10) established
- Split decided meanwhile: batrak-1 (to «изъ него и духъ вонъ!», p. 45) and batrak-2 (from «Плохо дѣло», p. 45), inside the one printed paragraph.
- Corrected as a misprint: «замѣето» (p. 46), for «замѣсто»; both readers saw е.
- «на болото» (p. 40): a mark like an acute stands clear above the а. It is left out as a speck, since every accent of that tale is a grave; the stress на́ болото is possible. Least certain sign of fomka-shut.
- Settled on enlargements where the readers differed: «на̀мъ этотъ» (p. 41, accent kept), «шажкомъ» (footnote, p. 43), «вотъ и послали» (p. 47, the least certain letter of durachok).
- Kept as printed: «Торговаться-торговаться» (p. 42), «сидитъ-не ворохнется» (p. 46, a hyphen for a dash), «здравствуй, купецъ!» without quotation marks (p. 43).

## 2026-12-24 · fomka-shut (no. 8) published
- Uncertain: «Торговаться-торговаться» (56) as a lively infinitive; the note says “may be”.
- Not confirmed: the stress of живилка (marked uncertain).
- General knowledge, not looked up: bladders as bags for liquids (48).

## 2026-12-24 · batrak-1 (no. 9, part 1) published
- Afanasyev’s footnote on the title is a whole variant tale: its content is spread over the notes of both parts, not translated whole.
- Not confirmed: the stress of примайся, полутче (marked uncertain).
- General knowledge, not looked up: the cock with its head under its wing (18).

## 2026-12-24 · batrak-2 (no. 9, part 2) published
- Uncertain: in the footnote’s variant, whether «поминай, какъ звали» is said of the merchant and his wife (so the note, 39) or of the hired man.
- General knowledge, not looked up: devils in mill pools (3).

## 2026-12-24 · durachok (no. 10) published
- Uncertain: the о of «вотъ» (p. 47), clogged; веселка said весёлка (Ushakov) or весе́лка (Dahl).
- General knowledge, not looked up: Karp as a peasant name, the wedding crowns, the verst posts, the place of Chorny Yar.

## 2026-12-24 · nos. 11–13 of Part V established
- Least certain readings: «прусскаго» (p. 50, second time) and «плотину» (p. 59, line 5), where filled ink makes с look like е and п like н, both read as the sense wants; the hyphen in «въ-вечери» (p. 52), a blot; the ending of «Волконидинымъ» (p. 59), smeared.
- «Илья Поповичъ-младъ» (p. 50), where the tale means Алёша, is kept as printed: it may be the teller’s slip. The draft should say so in a note. «пока ни забьютъ» (p. 55, for не) is also kept.
- myena is one part though it has about 100 very short sentences (627 words): the questions and answers can be grouped in the draft.

## 2026-12-24 · pro-fomu-berennikova (no. 11) published
- Uncertain: «прусскаго» (p. 50, second time), looked at again on a larger enlargement and kept; the sense of попрыска (13); the stress of Беренников, попрыска, меляный, зелены.
- Kept as printed: «Илья Поповичъ-младъ» (37), with a note.
- General knowledge, not looked up: Ilya Muromets and Alyosha Popovich in the epic songs, the inscribed posts there, Yakushkin’s dates, Likhvin as the present Chekalin.

## 2026-12-24 · myena (no. 12) published
- Uncertain: the stress of серебраны, поздраствовались, устричу; волока as a plural (12); «нихто и не згадае» (7). The stresses not seen in Hrinchenko are listed in the tale’s review.md.
- General knowledge, not looked up: the earth floor of a cottage (5), Maksimovich’s dates and rectorship (71).

## 2026-12-24 · pravda-i-krivda-a (no. 13, first telling) published
- Uncertain: whether человѣка in «Я сомустилъ человѣка убить» (23) is the man incited or the victim (the note gives both); the stress of палей.
- Kept as printed: «пока ни забьютъ» (22), «сколь не далече» (9), with notes.
- General knowledge, not looked up: the hollow under the stove (17), the church ban on cousins marrying (21), the fern flower (25), Kireevsky’s dates (37).

## 2026-12-24 · pravda-i-krivda-b (no. 13, second telling) published
- Uncertain: the sense of «ушла — куда знала» (16), taken as ‘went where she would’.
- Kept as printed: Truth, feminine throughout, is given the tsar’s daughter (30), with a note.
- General knowledge, not looked up: bogs as the home of devils (18), the end of spirits’ power at cockcrow (25), the village clerk (4).

## 2026-12-24 · pravda-i-krivda-c (no. 13, third telling) published
- Uncertain: «въ противную сторону» (28), taken as deciding for the one who was wrong; the stress of отлились and запрудитъ; «плотину» and the ending of «Волконидинымъ» (p. 59), as noted when the text was established.
- General knowledge, not looked up: dew as healing (29), the sense of the closing proverb (48), what a volost was (49), баринъ from бояринъ (46).

## 2026-12-24 · zlaya-zhena-1, -2 and doch-i-padcheritsa (nos. 14, 15) established
- Least certain signs: the stops in «потряхиваетъ.» (p. 61), «славные,» and «рысака,» (p. 63); a mark over «имъ» (p. 60), left out as a speck; the hyphen of «Объ-вечеру» (p. 66), only a dot in the print.
- Kept as printed: the closing » missing after «возъ добра.» (p. 65).

## 2026-12-24 · zlaya-zhena-1 (no. 14, part 1) published
- Uncertain: «тройчатаго» (12) as an oak of three trunks; the sense of еванто (15), from the context; малолѣтокъ (22) as acc. pl.; «на корень посажу» (34).
- General knowledge, not looked up: the lengths of an arshin and a vershok (25, 28).

## 2026-12-24 · zlaya-zhena-2 (no. 14, part 2) published
- Uncertain: «щуку обливную» (11), taken as a pike with a dressing poured over it (Dahl has обливная говядина, not the pike); «откупомъ вертитъ» (19); «бѣдами качаетъ» (30); the stress of громотня; the ending of «овиномъ» (35), as noted when the text was established.
- General knowledge, not looked up: the vodka tax-farm and its end in 1863 (16), the clay mould of the черепенникъ (27), barshchina (41), the distance of Tula (48), the shrewish wife and the devil as an old jest (40).

## 2026-12-24 · doch-i-padcheritsa (no. 15) published
- Uncertain: шафурка (18), not in Dahl: sense from the context, stress a guess; the stress of ѣжою, гада, разбай, шавчонка, позадула; «въ ночь» (15), taken as ‘in the night’; «злой дѣ̀вицѣ живой не быть!» (30), taken as a doom.
- Kept as printed: the bear’s speech is not closed (14), with a note.
- General knowledge, not looked up: striking fire with steel and flint (3), the game with the bell (10), примакъ (37), other tales with the foretelling dog (17).

## 2026-12-24 · moroka-a, -b (no. 16) established; moroka-a published
- Least certain sign: a slanting stroke between о and в of «совсѣмъ» (p. 70, telling b), taken as a speck, not as the accent of «со̀всѣмъ»; both readers agree.
- Uncertain: «напередъ сяду» (17), taken as ‘at the front’ (the note gives ‘first’ too); the stress of чорна and выбѣги, taken from чёрная and вы́бежать.
- General knowledge, not looked up: tumbling over something as a way of changing shape in the tales (19).

## 2026-12-24 · moroka-b (no. 16) published
- Uncertain: the stress of раскутишься (14); общество̀ (47), taken as a printed folk stress.
- General knowledge, not looked up: яликъ and English ‘yawl’ (34), the value of the грошъ (42).

## 2026-12-24 · shemyakin-sud (no. 19) published
- General knowledge, not looked up: the proverb and the comic tale of the judge Shemyaka (1), the usual end of the chapbook tale (40), мѣра as about 26 litres (2).
- Uncertain: the stress of всего́ in всего-на̀-всего (4); only the accent on на̀ is printed.

## 2026-12-24 · doch-pastukha (no. 29) published
- General knowledge, not looked up: the tale as a form of the Griselda story, the last tale of the Decameron (40).

## 2026-12-24 · rasskazy-o-mertvetsakh-a (no. 30 a) published
- Uncertain: лакомогузки (3), not in Dahl, sense and stress; the stress of абы, погуторить, спужались.
- идеть and отнесеть are voiced with ё, by the drafter’s choice; the print shows no ё.

## 2026-12-24 · rasskazy-o-mertvetsakh-b (no. 30 b) published
- Uncertain: the stress of уморены, искрошу, моршанскомъ.
- General knowledge, not looked up: the aspen stake as the usual remedy (28), where Morshansk lies (30).

## 2026-12-24 · rasskazy-o-mertvetsakh-c (no. 30 c) published
- Uncertain: «пора домой идти?» (8), whose question mark is kept as printed; the stress of пьютъ-гуляютъ as a pair, taken from its two verbs.

## 2026-12-24 · rasskazy-o-mertvetsakh-d (no. 30 d) published
- Uncertain: the stress of добудится (27) and of the noun in на отмашъ (46).
- General knowledge, not looked up: aspen as the wood with power over the dead (35), the староста as an elected head (63), the грошъ as half a kopeck (47).

## 2026-12-24 · rasskazy-o-mertvetsakh-e (no. 30 e) published
- Uncertain: the stress of пріймусь (49).
- General knowledge, not looked up: «много будешь знать, скоро состарѣешься» as a proverb still in use (41).

## 2026-12-24 · dobroe-slovo-a (no. 31 a) published
- «торгъ-торговать» (p. 151): the hyphen stands at a line end; no. 32 (p. 156) prints the phrase without one. Kept with the hyphen.
- «горбыль(?)» (p. 151): what creature is meant is unknown, and Afanasyev’s query is kept; rendered “humpback”.
- Not looked up: Ranenburg = Chaplygin, Yakushkin’s walks. Stress uncertain: собралися, посмотръ, раніенбургскомъ.

## 2026-12-24 · dobroe-slovo-b (no. 31 b) published
- 37: «поспорилъ» may be ‘made a bet’; “fell into an argument” kept, since the stake is settled only in unit 40.
- Not looked up: the weight of the zolotnik (about 4.27 g). Not found in a dictionary: the stress of зубцовскомъ (given after Зубцо́въ).

## 2026-12-24 · tri-kopeechki (no. 32) published
- 35: the tale does not say why Yerakhta fails; the note offers the lit kopeck as our inference.
- Uncertain: the stress of Ерахта, наймывается; of изхлещемъ, given after the simple verb (хле́щемъ). Not looked up: the remarks on candles and icons (9).

## 2026-12-24 · divo-divnoe (no. 33) published
- Uncertain: the stress of сольнувшись (35), in no dictionary consulted; of некупленое, given after ку́пленный.
- «на встрѣчу» (7) is left as two words in the voice line. Not looked up: поучить as the word for a husband’s beating (37).

## 2026-12-24 · roga, masenzhny-dzyadok-1, -2 (nos. 36, 38) established
- The ink of no. 38 is heavy. Least certain signs: the dot before «Кухцикъ» (p. 188, taken as a speck) and the comma of «грошай, кольки» (p. 190, could be a semicolon).
- «яблоко» in note 2 of no. 36 (p. 177) is a filled letter without the opening of an е; one reader read «яблоке».

## 2026-12-24 · roga (no. 36) published
- Stresses not confirmed in a dictionary: отподчивать (Dahl has по́дчивать, Ushakov отпо́тчевать), поровня́ться, самохо́ды, малоарха́нгельскій.
- Footnote 1 stands in the print at «сапоги-самоходы» on p. 177 (unit 38); its note is at unit 27, the first unit with the word, as the validator requires.

## 2026-12-24 · masenzhny-dzyadok-1 (no. 38, first half) published
- To check by someone with Nosovich’s Belarusian dictionary (1870), which was not to be had: упадзилося, падлащися, пѣсцицца, страциць, начинё, взашоу, вабрауся, and the 20 stresses marked in the glossary.
- «и прасиу, какъ яму̀ памогъ» (34): какъ may be a slip for кабъ; kept as printed, with a note.
- For the voice, when audio resumes: a Russian voice reads the Belarusian; ў is printed and read у.

## 2026-12-24 · masenzhny-dzyadok-2 (no. 38, second half) published
- Readings from the sense, not confirmed: паслаць ‘make up a bed’ (27), яблыка as a plural (36), whose death is meant in «ажъ да смерци» (44). Nosovich (1870) was not consulted; 15 stresses are marked in the glossary.
- «стражъ(у)» (31) is read стражу in the voice line.
- 2026-12-24 · kupecheskaya-doch-i-sluzhanka-1, -2 (no. 39), doubtful readings, decided meanwhile: «эавяла́» read with э and corrected (an over-inked з is possible); «ста́ла» (p. 193) and «Пла́калъ» (p. 194) kept with an acute that could be dirt; the grave over the с of «услыхала» (p. 195) left out as stray; «зельемъ,» (p. 192) with a comma.
- 2026-12-24 · kupecheskaya-doch-i-sluzhanka-1, decided meanwhile: «уходилась» is taken as ‘drowned’ (Dahl: Arkhangelsk, Tambov); «изымѣлъ … слово» was not found in Dahl or Ushakov, its sense is from the context; «островъ» is ‘island’, though a hunters’ ‘small wood’ is possible; plain «ни» for не stays «ни» in the modern line and the voice.
- 2026-12-24 · skripach-v-adu (no. 47), doubtful readings, decided meanwhile: «цѣнами» (p. 218) and «занѣли» (p. 219) read with н and corrected; a п clogged with ink is possible. No closing quotation mark after «раздать.» (p. 219), kept as printed.

- 2026-12-24 · gorshechnik (no. 44): the stress of черепье was not found in a dictionary; the modern line keeps «черепье» without ё.

- 2026-12-24 · nos. 48–52, doubtful readings, decided meanwhile: «вѣки-пропащимъ» (p. 222): a short stroke at the height of a hyphen, with space on both sides; both readers left it out, given as a hyphen. «деньгя» (p. 229): the last letter is rounded at the upper left and runs out at the lower left like я; both readers wrote деньги; read я and corrected (a damaged и is possible). «крѣнко» (p. 227) and «нріѣхали» (p. 231) read with н and corrected; a п clogged with ink is possible.

- 2026-12-24 · kupecheskaya-doch-i-sluzhanka-2, decided meanwhile: похрани, похранилъ, схранена are taken as (по/с)хоронить ‘bury’, not хранить ‘keep’; «въ-живи» as въ живыхъ; «въ по́ля» as the singular поле; «въ золоти водилъ» as dressing her in gold.

- 2026-12-24 · sosvatannye-deti (no. 49), decided meanwhile: the riddles are explained in the notes as our own reading (sea = milk, moon = loaf, stars = eggs; spring and winter = grass and hay); the print does not explain them.

- 2026-12-24 · doka-na-doku (no. 50), provisional: the English title “One Master Against Another” (дока is a master of his trade, in Dahl at times a wizard); «чѣмъ будетъ сухари грызть» is taken as impersonal, ‘what will there be to gnaw rusks with’.

- 2026-12-24 · dve-doli (no. 51), provisional: the English title “Two Lots in Life”; Счастье as a person is “Luck” in the tale, while Доля in the print’s footnote is “Lot”; «деньгя» (p. 229) is taken as a misprint for деньги, the letter being blotted.

- 2026-12-24 · durak-i-bereza (no. 52), decided meanwhile: the question mark in «и тотъ худой?» (p. 230) and the missing closing quotation mark after «посмотри!» are kept as printed; «нріѣхали» (p. 231) is taken as a misprint, though a clogged п is not excluded; несполна́ as one word was not found in the dictionaries consulted.

- 2026-12-24 · the work is DONE as far as our scan goes (Parts IV and V). Parts I–III and VI–VIII need their scans fetched; the run cannot fetch. source/raw/ holds only OCR and metadata of some of them, no page images. Per the entry of 2026-12-08, scans of Parts I–III (narodnyiarusski01afangoog, iii-1860) and VIII (narodnyiarusski00afangoog) are at the Internet Archive, and none had been found for VI–VII; this was not checked again. To go on: the scans, new entries in parts.json, and DONE deleted.

## 2026-12-25 · wave 3 (Parts I, II, III, VIII) set up
- Every page of the tales was checked to be in the scans, in order (Part I pp. 19–95, II 183–297, III 5–108, VIII 1–250).
- Part VIII pp. 1–2 (finist-yasny-sokol) have an ink blot over a few words; clean images of both pages from a second copy are in `source/alt/`.
- Parts I–II are read in their 3rd printing (1863, «дополненное»), the only one with a scan we may use; the first printings are of 1855–56.
- Several tales are tellings of ones already published from Parts IV–V, under the same title; ids ending in -v1, -v2, -v3, -v8 name the part. Give their English titles a distinguishing word if two would look the same in the library.
- Parts VI–VII: a complete free scan exists at Google Books (id s60OAAAAQAAJ, Oxford copy, 1861 and 1863, 724 pages). It is not at the Internet Archive and Google refuses the download from the cloud machine; the owner has been asked. Add it to `moreFiles` in text-sources.json before any of its tales is started.

## 2026-12-25 · finist-yasny-sokol (Part VIII no. 1)
- Split into two parts at the print's second paragraph end (about 2,080 words, no lettered variants), as with sivka-burka. Part 1 is published, part 2 established.
- Doubtful places in the print, decided on the images and named in the source files: «на̀ вечеръ» (p. 4) without a hyphen; «сахарныя,» (p. 8) with a comma; «желѣзная» (p. 6) without an accent.
- The shared glossary entry «промежъ», already published, has the stress про́меж; the reviewer says it should be проме́ж. Not changed: published entries are only broadened, and no dictionary was opened. Decide whether to correct it.
- For the voice, when audio is resumed: «начало свѣтать» in part 1 is the verb начало́, not the noun нача́ло.

## 2026-12-25 · Parts VI and VII added
- The scan (Google Books s60OAAAAQAAJ) was downloaded with the owner's approval and is in `source/raw/`; this settles the last point of the wave 3 entry. Every page of both parts is there, in order (VI pp. 5–368, VII pp. 1–338).

## 2026-12-25 · finist-yasny-sokol-2 (Part VIII no. 1, second half)
- Decided meanwhile, from knowledge and the earlier tales, no dictionary opened: «грядка» in «губы на грядкѣ» is a pole or shelf high up in the hut; «такъ тяжело мнѣ было» is a bodily heaviness; брилльянт- is брильянт- in the modern line; the stress of «въ очью» is given as в о́чью, after воо́чию (the print marks none).
- The published glossary entry «просвиры» gives its lemma as просви́ра; the standard stress is просвира́. The broadened entry now says so, the old half is unchanged. Decide whether to correct it.
- The published glossary entry «то» gives «то и дѣло» as "every now and then", too weak for "again and again"; there is no room to broaden it. The note of unit 37 has the right sense.

## 2026-12-25 · tsarevna-lyagushka-a (Part II no. 23, first telling)
- Decided meanwhile, from knowledge, no dictionary opened: the stress of лягуша is given as лягу́ша (the ending may be stressed instead), so «лягушой» keeps its о in the modern line; одиножды as одино́жды; the stress of тыё is uncertain.
- «кули-мули» is translated "hotch-potch", a guess from the context; no source for the word was found.
- «съ первыхъ-то годовъ» (p. 242) does not fit a story in which only a year or so has passed; kept as printed and translated as it stands.
- «пошла-сбросила» (p. 241): the hyphen is worn to a point; one of the two readings took it for a space.

## 2026-12-26 · tsarevna-lyagushka-b (Part II no. 23, second telling)
- Decided meanwhile, from knowledge, no dictionary opened: «пихтель» is a pestle (the note says "seems"; its stress is not certain); «крылушка» may be singular or plural.
- Afanasyev’s footnote 9 (the crayfish brings back the egg) is translated in full in the note of the unit where the egg is taken out of the duck; the note at the first «яичко» points to it.
- For the voice, when audio is resumed: «известь» is the verb извести́, not и́звесть; the stress of «спаги» (спаги́) and of «за маре» (за́ маре) may be misplaced.

## 2026-12-26 · marya-morevna (Part VIII no. 8), split in two; part 1 published
- The print has no break in the tale; it is split where Koshchei throws the barrel into the sea. Four compounds stand without their usual hyphen («Ольга царевна!», «житье бытье», «Марьей Моревною», «Иванъ царевичъ», pp. 102–103); kept as printed.
- Decided meanwhile, from knowledge, no dictionary opened: «хоботъ» of a serpent (footnote, p. 101) is its tail; «догонь» is stressed дого́нь, after вдого́нку; the stress of «мучуюсь» is left open.
- Three glossary entries, «на», «то» and «что̀», are too long to broaden for the uses here («покидаетъ на Ивана-царевича», «и то поспѣемъ», «за твою доброту, что̀ водой меня напоилъ»).
- For the voice, when audio is resumed: «милуетъ» in unit 43 is ми́лует, not милу́ет; про́шел (unit 17) and до́пьяну (unit 78) have a folk stress that `say` does not show.

## 2026-12-26 · marya-morevna-2 (Part VIII no. 8, second half)
- Decided meanwhile, from knowledge, no dictionary opened: «чубурахъ» is stressed чубура́х, after чебура́хнуть; «чудной конь» is чу́дный ‘wondrous’, not чудно́й ‘odd’; «поршивой» is given as паршивой in the modern line (a spelling only); «разсыптесь» stays рассыптесь there, the note giving the standard рассы́пьтесь.
- The glossary entry «на» is too long to broaden for the uses of time here («на закатѣ», «на утро»).
- For the voice, when audio is resumed: «чудной» in unit 61 is чу́дной, not чудно́й.

## 2026-12-26 · baba-yaga-v1-a, -b (Part I no. 3)
- «нрипасти» (p. 31), «нерейдетъ» and the second «нлемянушка» (p. 33) show a clear н and are corrected as misprints. In «по усамъ» (p. 34) the first letter is filled with ink: decided meanwhile, read as п, no correction.
- The letters in italics («топерь», «пришодчи», «убѣжи», «разстрѣлилъ») mark dialect forms, as elsewhere in the print; they are kept and are not misprints.- baba-yaga-v1-a, decided meanwhile, from knowledge, no dictionary opened: «пришодчи» is given as пришёдчи in the modern line (after ш a spelling only; the stress on that vowel is inferred); «топерь» and «тоё» stay as printed; «добренько» is read ‘something good’, from the context.
- The glossary entry «то» is too long to broaden for «то тоё …, то другую» ‘now …, now …’; the note of unit 38 explains it.
- baba-yaga-v1-b, decided meanwhile, from knowledge, no dictionary opened: «быки» is "bulls" (the word can also mean oxen; the note says so); that the teller said «вечины» is inferred only from the bracket in «ве(т)чины», and the note says "it seems"; the dialect forms «убѣжи» and «разстрѣлилъ» stay in the modern line (убежи, расстрелил), their stress not marked in the print.
- The glossary entry «ней» is too long to broaden for «въ ней» ‘in it’; the note of the unit with «Стоитъ хатка» explains it.
- For the voice, when audio is resumed: «красна» (the loom, twice) is красна́, not кра́сна.

## 2026-12-26 · five tales established (settler): lisichka-sestrichka-i-volk, poydi-tuda-ne-znayu-kuda, vasilisa-popovna, koshchey-bezsmertnoy-v2, likho-odnoglazoe
- lisichka-sestrichka-i-volk: the print heads no. 1 with ЛИСА for all its tellings; «Лисичка-сестричка» is the name in the table of contents (p. 411). Decided meanwhile: the contents’ name stays as the title, so that the tellings can be told apart. «нечего..» (p. 19) is kept with two points; the second may be a speck.
- vasilisa-popovna: «писала» (p. 56) begins with a letter that shows a bar like н; read as a blotted п, no correction.
- koshchey-bezsmertnoy-v2-1: «въ зяйцѣ» (p. 249) is corrected to «въ зайцѣ» («заяцъ» just before, «зайца» and «зайцомъ» after); a dialect form is not wholly excluded.
- likho-odnoglazoe: a closing quotation mark (p. 60) and two commas (pp. 60, 61) are supplied. The footnote that names N. I. Vtorov as the source hangs on the tale before (no. 13).
- poydi-tuda-ne-znayu-kuda: «понасть», «поготь», «Тарабаповъ», «вымолвялъ» are clear on the page and corrected; «нечего не умѣетъ» (p. 32) is corrected to «ничего»; three marks are supplied (pp. 28, 29, 38). The filled first letters of «пашпорта» (p. 34) and «подъ» (p. 39) are read п. Kept: «гдѣ она живетъ;» with a semicolon (p. 27), «это ты Бездольной!» without a comma (p. 36).
- lisa-i-zayats: like the other tellings of no. 1 it stands under the heading ЛИСА; «Лиса и заяцъ» is the name in the table of contents (p. 411). Decided meanwhile, as for lisichka-sestrichka-i-volk: the contents’ name stays as the title. The letter «c.» stands at the head of its text (as in baba-yaga-v1-b), while lisichka-sestrichka-i-volk was established without its «a.».
- zolotaya-rybka: p. 161 «пуста» is read without an accent (a stroke stands high between т and а, a second over the colon: taken for dirt); «еле, еле» has a broken mark, read as a comma. «новую-избу» (p. 162) is kept with a hyphen that may be a speck. A closing quotation mark is supplied (p. 162). «какъ можно, больнѣе» (p. 163) is kept with its comma.
- tri-tsarstva-v1: p. 46 «русскую» is read without an accent (a long thin stroke over у and с, taken for a speck). A stray closing quotation mark is removed (p. 46). «сказалъ, отцу» (p. 43) is kept with its comma.
- ilya-muromets-i-solovey-razboynik-a, -b: the small signs on the dirty pp. 74, 75 and 78 are less sure than the words. «князь Илья-Муромца почтилъ» (p. 77) is kept.
- sivko-burko-2: «ширянку» (p. 257) is a clear я, corrected to «ширинку». «Записана тамъ-же» points to the collector’s line of an earlier tale, not looked up yet. The English title is now “Sivko, Burko, Prophetic Voronko”, provisional.
- kosoruchka-1, -2: a closing quotation mark is supplied (p. 55). «поѣ̀димъ» (p. 54) is read with a grave accent; «Помолилась Богу» (p. 57) without a comma (a faint mark between the words, taken for a speck).

## 2026-12-26 · lisichka-sestrichka-i-volk, vasilisa-popovna published
- vasilisa-popovna: «шелепетье» (pp. 54, 55) is in neither Dahl nor Ushakov. Decided meanwhile: ‘girls’ frippery’, called a guess in the note and the glossary. A dictionary of the Urals or Siberian dialects might settle it.
- vasilisa-popovna: the stresses of единова, довѣдома, эвдакаго, шелепетья, крыльчикѣ, ягинишна and Тихановъ are not confirmed (marked in the glossary), nor is that of передбанокъ; to be looked at before the voice reads the tale.
- lisichka-sestrichka-i-volk: the long footnote with three other tellings (pp. 20–22) is summed up in the note of unit 38, not translated in full. The stress of повыбросала (given as повы́бросала) is not confirmed.
- koshchey-bezsmertnoy-v2-2, unit 60 (p. 251): «колдася ужь кличутъ кличъ»; Afanasyev’s footnote gives only “когда”. Translated from the context as “for ever so long”, and marked as a guess in the note and the glossary.
- English spelling: “Koshchei” in every title (parts.json changed for v2-1, v2-2, v7, v8).

## 2026-12-26 · teremok-myshki, telpushok, moroz-solntse-i-veter, muzhik-medved-i-lisa, norka-zver established
- telpushok: «ляжь па лапату» (p. 41) has a clear п; corrected to «на лапату» (‘lie down on the shovel’), as the tale has «на» for ‘on’ elsewhere. The first «ряку» (p. 40) is worn and read я from its remains; a thick stroke over «такъ» (p. 40) is taken for a speck.
- norka-zver-1: «паидя» (p. 49, no breve; «пайдя» is probably meant) and «атходтя» (p. 49) are kept as printed, being possible misprints and not certain ones. «звить» (p. 48) has a worn и that looks like п.
- norka-zver-2: «акъ на томъ свѣтѣ» (p. 52) is corrected to «якъ»; «вашовъ» (p. 52) is kept as a dialect form (‘went in’).
- moroz-solntse-i-veter: the Latin letters j and h of the print are kept as Latin letters inside the Cyrillic words.

## 2026-12-26 · svinka-zolotaya-shchetinka, sem-simeonov, ivan-durak established
- ivan-durak: «положилъ къ кучу» (p. 190) has a clear к; corrected to «въ кучу». Footnote 1 has «№ II» for no. 11 of Part V; kept, footnotes not being corrected.
- svinka-zolotaya-shchetinka-1: «ни я ли это былъ» (p. 269; «не я ли» the second time) and the comma in «стань, передо мною» (p. 270) are clear in the print and are kept, being possible misprints and not certain ones.
- Three letters on which the readers differed are read as damaged type: с in «спрашиваютъ» (svinka-2, p. 274), н in «царевну» (sem-simeonov, p. 52), о in «положилъ» (ivan-durak, p. 190).
- sem-simeonov: «далѣ» (p. 49) and «цѣпу» (p. 50, ‘chain’, Afanasyev’s footnote «По цѣпи») are kept as dialect forms.

## 2026-12-26 · poydi-tuda-ne-znayu-kuda-b-1 published
- Unit 36 (p. 34): «заклался дровами» is translated “walled himself in with firewood”, from закласть ‘to block up’ and the context; no dictionary entry for закласться was looked up. Marked in the note and the glossary.
- Unit 59 (p. 36): the proverb «на честь не гребись, съ чести не вались» was not found in Dahl; its sense in the note is given as what it seems to be.

## 2026-12-26 · burya-bogatyr-ivan-koroviy-syn, baba-yaga-v2 established
- burya-2: «а | а мнѣ Богъ коня далъ» (p. 15) has «а» twice, at a line end and the next line’s beginning. A plain slip, but the text is kept as printed, with a note, since dropping a printed word was avoided before (yorsh-shchetinnikov-c). At review the correction was tried in a scratch copy: validate_afanasyev.py counts words and refuses it. The check was left alone; the words are published as printed, with the note.
- burya-4: «позволь» (p. 23, «Просится: «позволь») has a first letter filled with ink; one reader has н, the other п. Read as п; not wholly certain. «покажъ» (p. 23) for «покажь» is kept.
- burya-3: «говорятъ» (p. 20) has a filled vowel, read as я by its outline and corrected to «говоритъ»; if it is и, there is no misprint there.
- burya: accents on «кро̀вь» (p. 17, low and flat) and «вы̀» (p. 20, grown into the letter) are kept as probable; the dot on «уйметъ» (p. 11) is taken for a speck.
- baba-yaga-v2-a: «считатъ; «это» (p. 290) has a damaged semicolon where the other countings have a colon; kept.
- tri-tsarstva-v1: the stroke at «русскую» (p. 46) stands between у and с, clear above both, thin and even; the acutes of this Part (p. 51 «гаво́ря», «прихо́дя») are short wedges that sit on their vowel. Taken for a speck, as before.
- ilya-muromets-i-solovey-razboynik-a (2026-12-26, published): «басурманскія» stands three times, once as a genitive singular (unit 20) and twice as a plural (16, 44). A tale can have only one modern form of a word, so the modern line has басурманския in all three; the note on unit 16 names the ordinary plural, басурманские.

## 2026-12-26 · tsar-devitsa-v8, koza-luplenaya, bayka-o-shchuke-zubastoy established
- tsar-devitsa-v8-1: «за̀снетъ» (p. 149): a clear grave, but standing over the left edge of the с; read as the accent of the а, not wholly certain (the usual stress is заснётъ).
- tsar-devitsa-v8-2: «серочинская шапка» (p. 152, first time) beside «сорочинская» lower on the page: clear е and clear о. Perhaps a misprint, but kept as printed, for a note.
- tsar-devitsa-v8-2: «по вѣкъ» (p. 152) has a blot between the words which could cover a hyphen; given without one.
- tsar-devitsa-v8-2: «какъ ударялись» (p. 154) is read with я, against «ударились» higher on the page; kept, no misprint.
- bayka-o-shchuke-zubastoy: the mark on «стало» (p. 30) is taken for a speck, not an accent.
- tri-tsarstva-v1 (2026-12-26, published): «русскую» (p. 46) is given without an accent, as the settler read it after enlarging it twice; at 220 dpi the stroke could pass for an acute (ру́сскую), as one of the two readers had it. The sense and the stress are the same either way.
- po-shchuchyemu-velenyu: «по̀мѣряйся» (p. 231) has a stroke over the first о much thinner than the other accents of the page; given as an accent, probable only (the usual stress is помѣ́ряйся).
- letuchiy-korabl-1: «кугь соломы» (p. 140): the letter is filled with ink; read as г, a misprint for «куль», against a reader who took it for a damaged л. The corrected text is the same either way.
- molozhavye-yabloki-i-zhivaya-voda-a: «нриставилъ» (p. 45) is read with н, a misprint for «приставилъ»; a п filled with ink cannot be quite excluded. The corrected text is the same either way.
- zhar-ptitsa-i-sery-volk-4: «Тогда-Василій-царевичъ» (p. 132) has a stray hyphen after «Тогда»; kept as printed, because the validator refuses a correction that makes two words of one. The modern line should separate them, and the unit’s note should say so.
- zhar-ptitsa-i-sery-volk-1: «онѝ» (p. 123) has a mark thinner than the other accents of the page; given as an accent, probable only.
- molozhavye-yabloki-i-zhivaya-voda-e (first entered as -c): «краса-черная» (p. 67): the second letter is damaged; read as е with a broken cross-stroke, against a reader who took it for о («чорная»).

## 2026-12-26 · molozhavye-yabloki-i-zhivaya-voda: five tellings, not three; b, c, d established
- Correction: pp. 66–69 were established earlier today as molozhavye-yabloki-i-zhivaya-voda-c, and the printed letter «е.» recorded as a misprint for c. That was wrong: pp. 45–65 had not been read. They hold three tellings, lettered b, c and d in the print, so «е.» is right. The part is now called -e; its text and sha256 are unchanged. No draft or published file used the old name.
- molozhavye-yabloki-i-zhivaya-voda-b-1: «полъ» (p. 46) has a first letter filled with ink that could pass for н; read as п by its closed top, not wholly certain. The sense is the same either way.
- molozhavye-yabloki-i-zhivaya-voda-c-3, -d: «пріѣзжаетъ» (p. 59), «опять» (p. 63), «пошелъ», «плечу», «пора» (p. 64) have the same filled letter; one reader had н in all but the last. Read as п by the closed top. «ней» (p. 59) is read as н with a lost cross-stroke, against «пей». Probable, not certain; if they were misprints, the corrected text would be the same.
- molozhavye-yabloki-i-zhivaya-voda-c-1: the mark on «во̀инъ» (p. 55) is thin and grown into the letter; given as an accent, probable only. A similar tick on «вода» (p. 54) is taken for a speck.
- molozhavye-yabloki-i-zhivaya-voda-c-1, -c-2: two closing quotation marks that nothing opened (pp. 53, 56) are taken out, as in zhar-ptitsa-i-sery-volk. The one on p. 53 ends a speech that began with a dash.
- By the same test «нриставилъ» in molozhavye-yabloki-i-zhivaya-voda-a (p. 45) may also be a filled п; left as it was established, since the corrected text is the same.

## 2026-12-26 · nesmeyana-tsarevna, tereshichka, zhar-ptitsa-i-vasilisa-tsarevna-a, -b: established
- zhar-ptitsa-i-vasilisa-tsarevna-b: «короткое» (p. 141) has a thin detached stroke high over the third о; one reader took it for an acute («коротко́е»). Given without an accent, probable only.
- zhar-ptitsa-i-vasilisa-tsarevna-a: «ступай-|попрощайся» (p. 138) is divided at the line end; the hyphen is kept, but the print may have meant nothing by it. The same word is not found within a line of the tale.
- nesmeyana-tsarevna: «кого деньгами» (p. 284) has a stroke grown into the top of the г; taken for a speck, since it does not stand over a vowel.
- tereshichka: «отпоили» (p. 122) has a п open at the top; read as a worn letter, no misprint.

## 2026-12-26 · sivko-burko and kosoruchka: what are they waiting for?
- The LOG lines of 2026-12-26 say that sivko-burko-1, -2 and kosoruchka-1, -2 (established, first in the list) "wait for a decision", but no file here says which decision or whose. Decided meanwhile: they stay `established` and are passed over. Zev: if nothing stands in the way, say so here and the next run takes them; if something does, mark them `blocked` with the reason.

## 2026-12-26 · molozhavye-yabloki-i-zhivaya-voda-a published
- Guesses, marked in the notes: сима as "wall" (the print glosses it only крѣпость), "poods" for the seven-hundred mace, "chimes" for прозвончики, the trapdoor for западня, лоушка = ловушка.
- Stresses not confirmed in a dictionary, to be looked at before the voice reads the tale: растанье, тожно, сима, прозвончикъ, навохрить, лопоть, лоушка, шелкову (marked uncertain in the glossary); отселя, негораздо, ягишна (not marked).
- The shared entry for «по» lacks ‘after, upon’ (по пріѣздѣ) and has no room for it under 260 characters.

## 2026-12-26 · vedma-i-solntseva-sestra, tsarevna-lyagushka-v7, finist-yasny-sokol-v7-1, -2: established
- vedma-i-solntseva-sestra: «старъ-человѣкъ, а съѣстъ» (p. 281) has only a point in the print; given as a worn comma, probable only. «принялся̀» (p. 281): one reader took the mark for a speck; given as an accent.
- tsarevna-lyagushka-v7: «до тогда-бъ и спрашивала» (p. 173) is corrected to «да тогда-бъ»; the о is clear. «ѣла я-кушала» (p. 169), with its hyphen after я, is kept.
- finist-yasny-sokol-v7-1: a closing quotation mark that nothing opened (p. 4) is taken out, as in zhar-ptitsa-i-sery-volk. «чуть ни прыгнула» (p. 2) is kept, though one expects «не».
- finist-yasny-sokol-v7-2: «слышалъ» (p. 6) has a stub under the ш, and one reader read «слыщалъ»; given as a damaged ш. If it is a щ, it is a misprint and the corrected text is the same. «не ѣздила» (p. 7): a thin detached stroke over the е, which one reader took for an acute, is taken for a speck.
- The English titles of finist-yasny-sokol-v7-1 and -2 are the same as those of the tale from Part VIII (finist-yasny-sokol-1, -2), as with the other tales that stand in two parts of the edition.

## 2026-12-26 · molozhavye-yabloki-i-zhivaya-voda-b-1
- «(в)змолился» (42) leaves a stray “(” before взмолился in `say` and `tr`: mtHere takes in only a closing bracket. The build and the checks were not changed. The same as shut-2, unit 28.
- дивье чарство (34, 55, 59; also b-2, 80): "the Maidens' Realm" is a guess; the notes to 34 and to b-2, 80 say so.
- «живая вода» is "the water of life" in the first telling, as in the title, and "the living water" here, as in other tales; a note to 4 joins the two.

## 2026-12-26 · volshebnoe-zerkaltso-a, -b-1, -b-2, -b-3, nochnye-plyaski: established
- volshebnoe-zerkaltso-a: «шпильку, панёсъ» (p. 10) has a thin slanting stroke over the comma, and one reader read a semicolon; given as a comma. The «1» of «ч. 1» in the note to «цякавосць» (p. 8) could also be a Roman I.
- volshebnoe-zerkaltso-b-1: «сердце. Пусть» (p. 12) has a second point high to the right of the full stop; given as a full stop, not a colon.
- volshebnoe-zerkaltso-b-2: the footnote on p. 16 begins «Въ ругомъ спискѣ», a misprint for «другомъ». emend.json serves the text of the tale only, so the source file keeps the print, and the note to the reader should give the right word and say so.
- volshebnoe-zerkaltso-b-3: «православные» (footnote, p. 21): the first letter is filled with ink and looks like н; given as п, from the sense. «Кто йдетъ?» (footnote, p. 22) is kept.
- nochnye-plyaski: thin strokes over «пора» and «будто» (p. 278) are taken for specks, not accents.
- Two footnotes of the second telling hang in the print on words that also come earlier in the same part; their headwords in the source files are neighbouring words of the same sentence («память», «спальню»).

## 2026-12-26 · tsarevna-lyagushka-v7: published
- «жены» is ‘wives’ (said жёны) in units 11, 20 and 44, and ‘of a wife’ (жены́) in 36. `mtHere` holds one modern form for a whole tale, so the modern line and `say` have «жены» everywhere; the notes to 11, 36 and 44 say which is which. To be settled before this tale is voiced.

## 2026-12-26 · po-koleno-nogi-v-zolote-a, -b-1, -b-2, -c: established
- The print's title is «ПО КОЛѢНА НОГИ …», with -а; titleRu had «колѣно» and now follows the print. The ids keep `koleno`.
- a: «придумываютъ-пригадываютъ» (p. 338) has only two specks where the hyphen should stand, and one reader left it out; given with the hyphen, probable only. A light slanting stroke over «третій» (p. 338) is taken for a speck.
- b-1: «Здорово» (p. 340) has a small light fleck over the first о, which one reader took for an acute; not written, since the real accents of the page are much heavier, but a worn acute cannot be excluded. If it is one, the voice should say здо́рово and not здоро́во.
- b-1: «Возьми меня.» (p. 342): the last letter is damaged and looks like а; given as я.
- a, b-1, c: one misprint («съ бочкѣ» for «въ бочкѣ», p. 338) and four quotation marks (one not closed on p. 342, one on p. 345, two closed on p. 346 that nothing opened) are corrected through emend.json. «посовѣтуемъ».» (p. 340), with the point outside, is kept.
- The second telling is one printed paragraph of 1,341 words; it is divided for length inside that paragraph (p. 343).

## 2026-12-26 · po-koleno-nogi-v-zolote-d-1, -d-2, -e: established
- d-2: «прикажите?» (p. 351), where pp. 350 and 352 have «прикажете», is kept as printed and is to be read as прикажете, as in the other tales that have it.
- d-2: the marker after «прикажите?»» (p. 351) is printed 1), a number already used on that page; taken for 3), the only note without a marker (the son as a dove fetches the wolf with the bath-house), and it suits the place.
- d-2: the note of p. 352 hangs in the print after «сказки сказываетъ»; its headword in the source file is «поднимается», three words earlier, because «сказываетъ» also comes before in the same part.
- d-2: «проенулась» for «проснулась» and a closing quotation mark that nothing opened (both p. 353) are corrected through emend.json. The semicolon in «такъ диво; за тридевять земель» (p. 353; a colon on pp. 350 and 352) is kept.
- e: «даровалъ» (p. 357) has a point grown onto its first о, taken for a speck.

## 2026-12-26 · tsar-morskoy-i-vasilisa-premudraya-v6-a-1, -a-2, -a-3, -b-1, -b-2: established
- a-2: «съ плечъ долей!» (p. 208) has a clear е where p. 209 has «долой»; corrected through emend.json, as are a missing full stop («съ докладомъ «Спасибо», p. 210) and a stray comma («Стучатся, въ двери», p. 211).
- a-3: «Ивана-царевича обратила» (p. 212) has only a tiny point where the hyphen should stand, and one reader left it out; given with the hyphen, probable only. «уткою, Прискакалъ» (p. 212) is corrected to a full stop.
- b-1: «стремить» (p. 214) has a broken letter that one reader took for я (стремять). Given as и: the letter has a flat foot and head on the left, the head in the sentence is one, and Afanasyev’s own note is singular («Торчитъ»).
- b-1: the loose stroke over «отдать» (p. 214) and the one over «динь» (p. 215) are taken for specks; b-2: «дитки» (p. 216) has a broken и that could be taken for е.
- The second telling is in Ukrainian and is handled as the earlier Ukrainian tales (source line: Russian voice, translation from the Ukrainian; notes give the modern Ukrainian word). Its mixed Russian and Ukrainian forms are kept; nothing is corrected.
- The English titles have “Part VI” in the brackets, because no. 23 of Part V has the same English title with first and second tellings of its own. The printed titles differ only in word order.

## 2026-12-26 · tsar-morskoy-i-vasilisa-premudraya-v6-c-1 to -c-6: established
- c-4: three marks are corrected through emend.json: «передомъ, Вошелъ» (p. 225; the mark has the tail of a comma, one reader took it for a full stop), the closing quotation mark after «хорошо будетъ!» (p. 226), which nothing opened, and the point in «за единую ночь. вырубить» (p. 227). The last is a clear round point at the line end; it could also be a comma worn to a point, but no comma belongs there either.
- c-6: «не́ пройдти» (p. 232) is given with the acute accent. The mark is well shaped and stands exactly over the letter, but it could be a speck; the second «не» («не проѣхати») has none.
- c-4: a thin stroke over «на него» in Afanasyev’s note of p. 227 is taken for a speck. c-6: «погоня» (p. 231) has a filled-in о that looks like е.
- c-5: the note of p. 229 hangs in the print on the second «жеребца»; its headword in the source file is «Объѣздишь», the word before it, because «жеребца» also stands in the sentence before.
- c-5: «Иванъ гостинный сынъ» stands three times without its hyphen (pp. 229, 230) and is kept so.

## 2026-12-26 · volshebnoe-koltso-1 to -6: established
- 5: «с̀кирду» (p. 272) has a clear grave over the с, where no accent can belong. Kept as printed, not corrected: it was probably meant for the и, but the word is also stressed on its end. The modern line needs an override (the rule would give «с́кирду»).
- 2: «три зимы̀» (p. 264) is given with the grave accent; the stroke is thin and could be a speck. 4: «проклятаго» (p. 271) is given without a mark; the blot on its second а was read as a grave by one reader.
- 1: «ѝзъ дому» (p. 264) is given as two words, as in the other tales; a tiny point at the line end could be a worn hyphen. «рублевъ, Мартынка» (p. 263) is corrected to a full stop through emend.json.
- 2: «клубочакъ» for «клубочекъ» stands in Afanasyev’s own note (p. 265), not in the tale; kept in the source file, not in emend.json.
- 2, 3, 6: «государство-въ подземельное царство» (p. 265), «не думалъ я-не гадалъ» (p. 268) and «рыба-и туда» (p. 275) have a hyphen where a dash is wanted; kept as printed.
- 1: the note of p. 263 hangs in the print on the second «домой»; its headword in the source file is «повёзъ», the word before it, because «домой» also stands earlier.

## 2026-12-27 · tsar-morskoy-i-vasilisa-premudraya-v6-c-5 (Part VI no. 48, third telling, fifth part), and kroshechka-khavroshechka: «сестры» in the modern line
- c-5: «сестры» is сестры́ (‘three sisters’, genitive singular) in unit 48 and сёстры (‘the sisters’) in unit 51. `mtHere` holds one modern form for a whole tale, so the modern line and `say` have «сестры», without ё, in both places (the shared override would give the wrong «три сёстры»); the notes to 48 and 51 say which is which. To be settled before this tale is voiced. The same case as «жены» (entered earlier).
- kroshechka-khavroshechka, already published: unit 33, «три сестры», has the same fault. It has no `mtHere` for the word, so the shared override gives «три сёстры» in the modern line and in `say`, where it should be сестры́. Not changed now; to be settled before that tale is voiced.

## 2026-12-27 · volshebnoe-koltso-1 (Part VII no. 38, first part)
- «(и)спортилъ» (18) leaves a stray “(” before испортил in `say` and `tr`: mtHere takes in only a closing bracket. The build and the checks were not changed. The same as shut-2, unit 28, and molozhavye-yabloki-i-zhivaya-voda-b-1, unit 42.

## 2026-12-27 · ptichiy-yazyk-a (Part VI no. 46, first telling)
- «ни днемъ-ни ночью» (p. 197) has a short stroke like a hyphen where a comma is expected. Decided meanwhile: kept as printed and said in the note of unit 26, not treated as a misprint.
- «что̀» in «если что̀ недоброе» means ‘anything’; its glossary entry is full (260 characters) and could not be broadened. The note of unit 36 covers it.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26).

## 2026-12-27 · ptichiy-yazyk-b (Part VI no. 46, second telling): established
- «распрашивать: откуда» (p. 201): a thin straight stroke touches the lower dot; one reader took the mark for a semicolon. Given as a colon, which the sense also wants; the semicolons on these pages have a thick curved tail.
- «выкупить» (p. 198): a thin flat stroke over the ы is taken for a speck; «вы̀купить» is possible.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26).

## 2026-12-28 · ptichiy-yazyk-c (Part VI no. 46, third telling)
- «Экой!» (p. 203) stands alone, with no noun. Decided meanwhile: “What a one you are!”, said to the father and marked in the note as our reading.
- «въ поднебесьи» (p. 202) keeps -ьи in the modern line, as in the tales published before (здоровьи, раздумьи); the note gives today’s поднебесье.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26). A notification asking Zev about them was sent on 2026-12-28; no need to send it again.

## 2026-12-28 · svinoy-chekhol-a (Part VI no. 28, first telling): established
- «покойную» (p. 146) has a small mark high over its first о; both readers took it for a speck (it stands higher than the printed accents, and the stress would be wrong).
- «взялся́» in the footnote of p. 144 has an acute, where the printer’s other accents here are graves. Kept as printed.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2026-12-28 · svinoy-chekhol-a published
- «перекрестила себѣ глаза» (13): not found as a set phrase. Decided meanwhile: “made the sign of the cross over her eyes”, taken as a blessing for the road and marked in the note as our reading.
- «соловейскимъ посвистомъ» (39): соловейскій and its stress (given as солове́йский) were not found in a dictionary; to be looked at before the voice reads the tale. The link with Nightingale the Robber is marked as our reading.
- «на» in the sense ‘like’ (похожа на мать): its glossary entry is full; the entry of «похожа» gives it.
- svinoy-chekhol-b is in Ukrainian: its `source` line must say so (conventions, no. 41).

## 2026-12-28 · svinoy-chekhol-b (Part VI no. 28, second telling, in Ukrainian): established
- «рядкомъ зъ попивною» (p. 149): the second reader and an enlargement take the thin slanted stroke after «рядкомъ» for a speck, not a comma. Given without a comma; the sense wants none.
- «Спедобалась» (p. 148): a clear е on the enlargement; corrected to «Сподобалась» through emend.json. Afanasyev’s note hangs on this word; its headword in the source file is the next one, «царенкови».
- «кожушокъ.» (p. 148) looks like a colon, but its upper point is much smaller than the lower and a capital follows; given as a full stop. «колцё, що» (p. 149) has a stray point after its comma, taken for a speck.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2026-12-28 · svinoy-chekhol-b published
- The three villages she invents carry the names of what he struck her with (кухоль, рушныкъ, гребенець). Decided meanwhile: “Jugton”, “Towelton”, “Combton” in the running English, the Ukrainian names in the literal line; the stresses of the names in the glossary are our own.
- «шпичка» (66): Hrinchenko has only a sharpened stick; taken as serving for a fork, and marked in the note as our reading.
- The binding of the couple’s hands with a towel (75) and the bell at «Достойно» (35) rest on general knowledge.
- The glossary entries of «въ» (‘had’, with the genitive), «до» (‘to go with’) and «по» (‘in the middle’) are full and lack these senses; the notes cover them.
- The tale is read by the Russian voice, as the other Ukrainian tales (see no. 41, still open).

## 2026-12-29 · buryonushka (Part VI no. 55): established
- «скакухой» (p. 276): the second к is clogged and one reader took it for н («сканухой»); an enlargement shows the kicked-out leg of a к, and Afanasyev’s note («Лягушкой») agrees.
- «Обытъ» in the footnote of p. 276 stands for «Опытъ» (the Academy’s regional dictionary); kept as printed, since footnotes are not emended.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2026-12-29 · buryonushka published
- Stresses not looked up in a dictionary: ча́паться (by analogy with ца́паться), о́хти (or охти́), безъ разбу́ду, младёный, and, with less doubt, ро́бить, пово́лить, смо́род, скаку́ха.
- «разрядилась»: elsewhere ‘dressed up’; here taken as “took off her finery”, from the course of the tale, and marked in the note as our reading.
- «и той не дали» (27): “gave her none” or “did not let her”; the note gives both.
- «(в)ставай», «(в)стаетъ» leave a stray “(” in `say` and `tr`, as in shut-2 and volshebnoe-koltso-1. The build was not changed.
- The glossary entry of «приговаривать» gives one stress and then corrects it (“correct stress: пригова́ривать”); left as it is, to be tidied.

## 2026-12-29 · baba-yaga-v7 (Part VII no. 30): established
- «что такое?» (p. 226): a thin mark stands high over the ч. Both readers took it for a scratch; a displaced accent («что̀») is possible.
- «обвить человѣка.» (p. 225) is a question printed with a full stop, and «стогъ-та» (p. 225) has -та: both clear in the print and kept.
- «морѐ» (p. 227) has its accent on the last letter; the same words stand without an accent a few lines below. Kept as printed.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2026-12-29 · baba-yaga-v7 published
- «дѣла пытаете» (48): the first «дѣла» is read as a genitive singular (an accusative plural is possible); the note says so.
- Stresses not looked up in a dictionary: оброта́ть / обро́ть, сосва́таться, смета́ть, мо́лодо-зе́лено.
- «незваные-непрошенные» and «отрубленыя» have today’s spelling in the modern line (непрошеные, отрубленные).
- lisa-i-petukh, unit 10 (published earlier): its modern line has «жен» for жён. The shared override now exists, but that tale was not rebuilt; to be done with the next correction there.

## 2026-12-29 · sol (Part VII no. 23): established
- «покажъ!» (p. 202): a clear ъ where покажь is usual; the same spelling stands in tales published before. Kept as printed.
- «Какъ вы это сдѣлали.» (p. 202) is a question printed with a full stop, and «Хотите, ребята: я вамъ» (footnote, p. 201) has a colon: both clear in the print and kept.
- «ѣствы» (p. 202, second time) has a mark like a grave high over its в: taken for a speck.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2026-12-29 · sol published
- «такъ де» (34) stands inside Ivan’s own speech. Decided meanwhile: де is the teller’s ‘says he’, marked in the note as our reading.
- «прибило его» (52): the beam or Ivan; the note gives both.
- вино (73) is rendered “vodka”, as in earlier tales; хмѣль is “the drink” in the running English and “the hop” in the literal line.
- Stresses not looked up in a dictionary: ва́чеги, пове́трие (‘fair wind’), е́ства, про́сыпу, пока́зу (or по́казу), у́даль.

## 2026-12-29 · ivan-bykovich-1 (Part VII no. 3): established and published
- «ни одно чудо-юдо живетъ» (p. 28): corrected to «не одно», as the sense needs (the reply says «они злодѣи», plural).
- «палку и бей» (p. 27): a heavy stroke over «и», higher and flatter than the printed graves; both readers took it for a speck.
- Footnote on pp. 25–26: «король, видитъ» and «въ одинъ день, въ одинъ часъ» have worn commas that look like full stops; a slanting stroke after «не утерпѣла и» is taken for a speck; the misplaced comma in «собрался, онъ опять» and the missing closing quotation mark after «срублю.» are kept.
- «забеременить» and «недалёко» keep their printed form in the modern line; the first is explained in its note.
- «государь батюшка» (42) is “Sovereign lord and father”; Sivka-Burka has “My lord father”. Left as they are.
- The glossary entry of «по» is full and lacks «по десятому году» ‘in their tenth year’; the note of unit 20 covers it.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2026-12-29 · ivan-bykovich-2 (Part VII no. 3): established and published
- «взялъ туловище — разсѣкъ» (pp. 29, 30): the print has a mark as short as a hyphen, with a space on each side, both times. Taken as a dash.
- «Чудо-юдо коня» (p. 30): only a dot is left of the hyphen; «сложилъ» (p. 30) has lost its line-end hyphen.
- «Ну, что не видалъ ли» (p. 29) and «Что, братъ не видалъ ли» (p. 30) lack a comma in the print; kept, and said in the notes.
- «ударились» (units 20, 24) is read as ‘struck each other’; ‘clashed’ is as good.
- The new shared override «поровнялись» → поравнялись also fits roga (unit 26), whose published page keeps «поровнялись» in the modern line until it is next built.
- Stresses not looked up in a dictionary: осторо́жка, чужеда́льный, хорта́ (gen. of хортъ), съ одного́ разма́ху.
- The glossary entries of «будетъ» (‘as much as’) and «за̀» (‘past’, of time) are full; the notes of units 2 and 10 cover these uses.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2026-12-29 · ivan-bykovich-3 (Part VII no. 3): established and published
- «головой ни поплатился» (p. 33) is a clear и; corrected to «не», as in ivan-bykovich-1 and soldat-izbavlyaet-tsarevnu-2. It could be a habit of spelling and not a slip; the sense is the same.
- «помочь» ‘help’ has an accent («по̀мочь») only once of three times (pp. 31, 33); kept so. For the voice, when audio is resumed: all three are по́мочь, the noun, not помо́чь.
- Stress not marked in the print and not looked up: на́ смерть.
- «змѣиной матери» (footnote, p. 32) is given as “the serpent mother”; “the serpents’ mother” is as possible.
- The glossary entry of «за̀» is still full; the note of unit 7 covers «за̀ полночь».
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2026-12-30 · ivan-bykovich-4 (Part VII no. 3): established and published
- «другой старичокъ; «здравствуй» (p. 35) has a clear semicolon where the other old men have a colon; kept as printed. «Тоже сдѣлалъ» (p. 34) is kept, and is то же in the modern spelling.
- «возмется»: the shared override gives возмётся, without the soft sign of today’s возьмётся. Corrected for this part only (`mtHere`); the shared entry, also used by volshebnoe-koltso-5, was left. It should probably be changed there too, with a rebuild of that part.
- Sons and sons-in-law: the witch calls the three monsters her sons-in-law (p. 33), her husband calls them his sons (p. 34). The note says that nothing is said to explain it; check this against part 5.
- «лихая тѐ побери» (p. 36): the noun understood (an illness, a fever) is an inference, and the note says so.
- Stress given from general knowledge, not looked up: воро́бушек.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2026-12-30 · ivan-bykovich-5 (Part VII no. 3): established and published
- «давай ее подъ бока» (p. 37): a thin flat stroke stands over the two е’s; both readers took it for a speck, not an accent.
- «на́ небо» (acute) and «на̀ небо» (grave), both p. 37: kept as printed.
- «въ ту-жъ лоханку помоча̀» (p. 38): read as an old short gerund of помочить, ‘having dipped it’; no dictionary was opened. The note and the glossary say that it is a reading.
- «не подумавши сказалъ» (p. 38): ‘you spoke’ or ‘I spoke’; the English leaves it open and the note says so.
- Sons and sons-in-law (see ivan-bykovich-4): this part has «чудо-юдову отцу», so the teller sides with the husband. Nothing explains the witch’s «зятьевъ».
- Stress not marked in the print and not looked up: старички-молодцы́.
- The glossary entries of «что̀» («не то что̀», ‘not merely’) and «за» (‘at a distance of’) are full; the notes of units 9 and 14 cover these uses.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2026-12-30 · elena-premudraya-a-1 (Part VII no. 41): established and published
- «тридевять» (p. 300): a broken upright mark stands over the second е. Both readers took it for a speck, as the line is full of them; an acute («триде́вять») is possible.
- «видимо невидимо» (p. 300) has a space and no hyphen; «ждетъ-не дождется» has a hyphen in the first gap only. Kept as printed.
- «въ догонку», «по срединѣ» are one word today; the modern line keeps two, and the notes say so.
- Stress given from general knowledge, not looked up: попра́вный, сморо́динов.
- From general knowledge, not looked up: the end of running the gauntlet in 1863, and three pounds of bread as the soldier’s daily ration (notes of units 10 and 15).
- The published glossary entry of «строй» is tied to one passage (“here the one who first weeps, sense unclear”), against the rule that entries are general. It was broadened, the old words left; to be tidied.
- The glossary entries of «какъ» (‘that, since’, of time), «то» and «свѣту» (‘about the world’) are full; the notes of units 4 and 28 cover the uses that matter.
- The division of the second telling into three parts is provisional; whoever establishes it may move the breaks.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2026-12-30 · elena-premudraya-a-2 (Part VII no. 41): established and published
- «въ садъ, изловите» (p. 302): a thin stroke stands high between the с and the а. Both readers took it for a speck, being higher and thinner than the printed accents; «са̀дъ» is possible.
- «Постой, говоритъ» (p. 304): a faint dot stands above the comma; read as a comma, though a semicolon is possible.
- «куда спрятаться.» (p. 304) ends in a full stop where a question mark is expected. Kept as printed, and the note says so.
- «назѐмь» (p. 303) is given as назе́мь in the modern line, beside «на̀земь» lower on the same page. The voice gets no stress mark and may say на́земь.
- Stress given from general knowledge, not looked up: напоследя́х, опустя́.
- The glossary entry of «куда» has no room for its use with a dative («куда имъ старухамъ!»); the note of unit 12 covers it.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2026-12-30 · elena-premudraya-b-1 (Part VII no. 41, second telling): established and published
- «сколько лѣтъ» (p. 305): a thin stroke stands high over the first о. Taken for a speck, being thinner and higher than the printed accents; «ско̀лько» is possible. A tick on the а of the first «шестиглавой» and a dot over the first «можетъ» are also taken for specks.
- «поздняго» (p. 304): the я is a blot; е is possible. Both readers read я.
- «какъ п.......» (p. 305): a coarse verb cut by the editor to its first letter. Decided: cut in the English in the same way (‘f......’), as in ivan-tsarevich-i-elena-prekrasnaya-2, and named plainly in the note.
- «золотая рота»: the tale does not say what it is; the note and the glossary give ‘picked guard’ as an inference.
- серебреной and серебренымъ are read with я (серебряной, серебряным) in this part only. tri-tsarstva-v1 and zhar-ptitsa-i-vasilisa-tsarevna-a are published with серебреной; Zev may want them brought into line.
- The glossary entries of «какъ», «то» («какъ то» ‘one day’) and «будетъ» (with a dative and an infinitive) are full; the notes of units 6 and 55 cover these uses.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2026-12-30 · khrustalnaya-gora, verlioka-1 to -3, alyosha-popovich, zolotoy-bashmachok, ivanko-medvedko: established, not drafted
- «взвѝлся» (khrustalnaya-gora, p. 209): the stroke is thin, steep and high. Decided: a grave, as both readers took it; it may be a speck.
- «нашепчу̀тся» (verlioka-2, p. 176): a stroke run into the left arm of the у, and a loose speck. Decided: a grave, as both readers took it. The usual stress is наше́пчутся, so the modern line will carry an unusual one.
- «сумки» (p. 286) and «подхватываетъ» (p. 289, second time) in alyosha-popovich: marks over и and ы on which the readers differ. Decided: flaws, not accents.
- «сможешь» (ivanko-medvedko, p. 91): a blot-like stroke over the о. Decided: not written; it could be an acute (смо́жешь).
- «частаго. частаго» and «выметываетъ. на востро» (alyosha-popovich, pp. 288, 289): the full stops are probably commas that lost their tails. Kept in the source, corrected in emend.json.
- «Чтъ» (ivanko-medvedko, p. 91): corrected to «Чортъ». «Чертёнокъ» is what the story leads one to expect, but «Чортъ» is the smaller change.

## 2026-12-30 · elena-premudraya-b-2 (Part VII no. 41, second telling): established and published
- «выруби опять» (p. 309): a thin tick stands over the б. Both readers took it for a speck, being over a consonant and thinner than the printed accents. A tick over the hyphen of «смотрѣть-любоваться» (p. 307) is also taken for a speck.
- «щука-рыба» (p. 309): the hyphen is very faint; read as a hyphen by both. The comma after «къ ящику» (p. 308) is worn almost to a full stop.
- «и тебѣ тоже готовится» (p. 308): то же, ‘the same’, or тоже, ‘too’. Decided: ‘the same is in store for you’; the note gives both. The modern line keeps «тоже» as printed.
- «кавылъ-трава» (p. 308): the modern line keeps the teller’s кавыл; the note and the glossary give the standard ковыль.
- «за третіи облака̀» (p. 308): that the clouds are reckoned in layers is an inference, and the note says “seems”.
- The glossary entries of «куда» («куда тебѣ!») and «а» (‘aha!’) are full; the note of unit 2 covers the first.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2026-12-30 · zolotoy-bashmachok (Part VI no. 29): published
- «на ей (её) глядитъ» (p. 151): the bracket is the print's own, dialect form and standard form side by side. Decided: both stay in the modern line, so the voice would say both; to be settled before voicing.
- «жито»: read as barley, after Dahl's northern meaning; plain “grain” is possible.
- «экомъ»: э́комъ or эко́мъ; the glossary gives both. «вышестать» is stressed by rule on вы́-.

## 2026-12-30 · verlioka-1, -2 (Part VII no. 18): published
- «нашепчу̀тся» (p. 176): the mark over у is blurred and may be a speck. Decided: the text keeps it and the note says so; the usual stress is наше́пчутся.
- The stress of Верліока (Верлио́ка) was not found in a dictionary; the glossary marks it as uncertain. To be settled before voicing.

## 2026-12-30 · alyosha-popovich (Part VI no. 59): published
- облатынить and навороть are not in Dahl: read as ‘bring under the Latin yoke’ and ‘collar’, by their make. «какова пора — я съ имъ побратаюсь» and «не замѣна моя, все измѣна» are also guesses. All are marked so in the notes; a dictionary of regional Russian (SRNG) could not be reached.
- Stresses still uncertain in the glossary: Паранов, Змеевич, особицу, полудновать, облатынить, проглотнуть, кадцы, крыльица. To be settled before voicing.

## 2026-12-30 · koshchey-bezsmertnoy-v7-3 (Part VII no. 6): established
- «гдѣ мнѣ Иванъ-царевича вида̀ть?» (p. 80) is kept as printed. A misprint for «Ивана-царевича» (so twice on p. 81) is possible, but the undeclined first half may be the teller’s, as in tsar-medved-1. The note should say so.

## 2026-12-30 · koshchey-bezsmertnoy-v7-1 (Part VII no. 6): published
- «(в)стрѣтилъ» (23) leaves a stray “(” before встретил in `say` and `tr`, as «(и)спортилъ» did in volshebnoe-koltso. The build and the checks were not changed.
- «тя̀ (тебя)» (43): the bracket is the print's own explanation; both words stand in the modern line, so the voice would say both. To be settled before voicing.
- Stresses not confirmed: поконецъ, недержалый, расфукаться; also срядиться in the sense ‘get ready’ was not seen in Dahl. That the horse's shoves (43) give strength is a guess, and the note says “seem”.

## 2026-12-30 · koshchey-bezsmertnoy-v7-2 (Part VII no. 6): published
- «зобенка» (45, 62, 76) as a taunt is a guess (‘bumpkin’, from Dahl's ‘basket’); its stress is not confirmed. The origin and stress of «Моголь-птица» are uncertain; the name is left as it stands.
- сбудить, скричать, сосвистать and вязучій were not found in a dictionary; read by their make. The sense ‘hurtful’ of «бѣдно» rests on Afanasyev's own footnote.

## 2026-12-30 · koshchey-bezsmertnoy-v7-3 (Part VII no. 6): published
- «(в)стрѣчай» (72) leaves a stray “(” before встречай in `say` and `tr`, as in part 1. The build and the checks were not changed.
- «потребить (истребить)» (6): the bracket is the print's own explanation; both words stand in the modern line, so the voice would say both. To be settled before voicing.
- «Иванъ-царевича вида̀ть» (16) is kept as printed, and the note says so (entry above).
- «по сихъ поръ звѣри съѣли» (17, 26, 35): ‘by now’ is a reading from the context.
- Stresses not confirmed: грязяхъ (both given), щаны, тыну, воронко, отсыпалъ, коска/костка in the oblique cases, вязучихъ, прокормъ, девятисуточной.

## 2026-12-30 · volk-i-koza-v2, kot-petukh-i-lisa-v2 (Part II nos. 4 and 3): established
- volk-i-koza-v2: «похожимъ на голосъ» (p. 187) is given without an accent. A thin stroke touches the а under a thick blot; one reader took it for «на́». «перепрыгнули:» (p. 188) could be a semicolon.
- kot-petukh-i-lisa-v2: «онъ и иё убилъ» (p. 185): the first letter of «иё» is filled with ink; «нё» is not excluded.

## 2026-12-31 · elena-premudraya-b-3 (Part VII no. 41, second telling): established and published
- «до-сталъ» (p. 309, over a line end): a small round dot stands over the о. Both readers took it for a speck, being much smaller than the printed accents; «до̀сталъ» is possible.
- «и-кругомъ» (p. 310) has a thin hyphen that may be an accident of the type. Kept as printed, and the note says so; the modern line has «и кругом».
- «откуда нѐ взялся» (p. 309) beside «откуда ни взялась» (p. 310): kept as printed, not treated as a misprint.
- Inferences, worded as such in the notes: why the mirror does not show Ivan behind it, and the clouds reckoned in layers.
- «вѣщуй»: the headword вещева́ть and the stress вещу́й are given from grammar, not looked up.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2026-12-31 · dva-ivana-dva-soldatskikh-syna-1 (Part VII no. 39): established and published
- «желѣзныхъ» (p. 278): a thick mark sits on the first е and a loose stroke stands before the ѣ. The second reader took the first for a grave; decided: both are blots, since the word is not stressed on its first syllable.
- «смотри, коли» (p. 278): a blot leaning like an acute touches the и; not taken for an accent, all others here being graves.
- «Давай ка» (p. 277) has a gap and no hyphen. Kept as printed with a note, because the validator allows no correction that joins two words.
- «ни нашьется … ни накупится» (p. 277): dialect, or the printer’s slip for «не»; kept, and the note says so.
- Readings from the context, worded so in the notes: «перебили» as ‘killed’, «чѣмъ хвастался!» of the owner (it could be ‘you’), «нѐшто» as a proposal, and why the mother weeps.
- The stresses of протолпилися, проявилися and клячей are given by analogy, not looked up.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2026-12-31 · dva-ivana-dva-soldatskikh-syna-2 (Part VII no. 39): established and published
- «на кузницу» (p. 280, the second time): a small tick stands high over the а. Both readers took it for a speck; «на̀ кузницу» is not wholly excluded.
- «пустѝться» (p. 281): the mark is fused with the и and its slant cannot be seen; read as a grave, like all the others.
- «ли-далеко̀» (p. 281) and «тотъ-же» (p. 280): the hyphen stands at the end of a line; kept as the word’s own, after «ли-коротко» and «кто-жъ».
- «ѣду — не свищу, а наѣду — не спущу»: the sense given is our reading, and the note says so; “I whistle to none” is a little free, for the rhyme.
- The stress of знатьё, знатья́ was not looked up.
- The glossary entries «по», «чтобъ» and «что̀» are too long to broaden for the uses here («по сабелькѣ», «такія …, чтобъ», «не то что̀ …, даже»); the notes explain them.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2026-12-31 · dva-ivana-dva-soldatskikh-syna-3 (Part VII no. 39): established and published
- «голо̀вы» (p. 283) has a clear grave on the second о, against the usual го́ловы; kept, and the note says so. «головы» on p. 284 has no accent.
- «на̀ море смотритъ» (p. 283): a grave-shaped stroke stands under «ре», over the р of the «море» in the next line. Both readers left it out, since it is over no vowel.
- «царев-на» (p. 282): a tick joined to the top of the р; taken for dirt.
- «втѣ̀поры» stays one word in the modern line (вте́поры), as in the nine parts already published, though «въ-тѣ-поры» is given as «в те поры».
- «посерёдъ зала»: read as the genitive of залъ. The forms всколыха́ется and при́былъ, and the stresses of the glossary, were not looked up.
- For the voice, when audio is resumed: «сбѣгала» is сбе́гала; «на̀ море» and «калена̀я» have a stress that `say` does not show.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2026-12-31 · dva-ivana-dva-soldatskikh-syna-4 (Part VII no. 39): established and published
- «прямо» (p. 286): a heavy round dot stands over the о. Both readers took it for a blot, the accents here being slanted; a damaged grave is not wholly excluded. The mark under «на Ивана» (p. 286) is taken for a speck.
- «наѣлся-напился» (p. 285): the hyphen stands at the end of a line; kept as the word’s own, as in part 3.
- «смерти напрасныя»: translated ‘a death we had not deserved’; the note gives ‘sudden’ too.
- «сними съ себя … платочикъ»: it may be a kerchief she wears; “handkerchief” is kept, and the note says so.
- The stresses до́красна / докрасна́ were not looked up.
- The glossary entries «на», «до», «красна» and «то» are too long to broaden for the uses here («на четвертые сутки», «на полъ-аршина», «до красна», «про то»); the notes explain them.
- mt-overrides.json gives «басурманскія» as басурманские; in the Ilya Muromets tale it seems to be an old genitive singular, like «напрасныя» here. Noticed only; not checked and not changed.
- For the voice, when audio is resumed: «сбѣгала» is сбе́гала; «на̀ море», «на̀ щеку», «за̀ руку» and «дѣ̀вицѣ» have a stress that `say` does not show.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2026-12-31 · dva-ivana-dva-soldatskikh-syna-5 (Part VII no. 39): established and published
- «говоритъ» (p. 288, «царевичъ всталъ и говоритъ») has a bold stroke like a grave over the г. Both readers left it out, since it is over no vowel.
- «топится» (p. 288) is clogged and looks like «тонится»; read with п, as on p. 287. «голосомъ:» in the footnote looks like a semicolon; both readers give a colon.
- The flasks: in part 2 it is Ivan Tsarevich who finds flasks in his saddle; here Ivan the Soldier’s Son has them in his. The note says only that each horse seems to have carried them.
- «меду» in the rhyme that ends the footnote is given as mead; it may also be honey.
- The last note is about 500 words long, because it holds the whole variant.
- afanasyev-glossary.json had the stress куша́ть, покуша́ть, накуша́ться (keys кушаетъ, покушаетъ, накушавшись, накушалась). Decided meanwhile: corrected in place to ку́шать, поку́шать, наку́шаться, as was done for the raven on 2026-12-23. From knowledge, not looked up.
- «сѣрыя» now has the modern form серые for every tale. Where it is an old genitive singular, that tale needs серыя in `mtHere`.
- The glossary entry «самой» is too long to broaden for «той-же самой доро̀гою».
- For the voice, when audio is resumed: «въ крови», «на лугу», «топится», «облапилъ», «доро̀гою», «мо̀лодецъ» and «дѣ̀вица» have a stress that `say` does not show.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2027-01-01 · razboyniki-1 (Part I no. 8): established and published
- The tale is cut at the paragraph «Сѣли верхами и поскакали» (p. 59). The later parts’ `order` numbers in parts.json moved up by one.
- Accents left out as specks: a tick over the last а of «Аленушка» (p. 56), which looks like an acute but would be a wrong stress, and a nib over the second «надо» (p. 57).
- «что-жъ здѣсь станемъ ее казнить?» (p. 58) has no comma after «что-жъ». Read as "Well, shall we put her to death here?"; "why put her to death here?" is possible. The note says so.
- «на дворъ — я простужусь»: the note adds, as possible only, that asking to go out to the yard was also a modest way of saying one had to relieve oneself. That is ours, not Afanasyev’s.
- «попадьею» now has the modern form попадьёю for every tale. chudesnaya-dudka, already published, has the old form попадьею and would change if it were built again; not touched.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2027-01-01 · razboyniki-2 (Part I no. 8): established and published
- «нѣтъ ничего не видать!» (p. 59) has no comma. Read as "No, there’s nothing to be seen!"; the other division ("there is nothing, one sees nothing") is in the note. The print is kept, not treated as a misprint.
- Marks taken for specks or blots: over «Посмотрѣлъ» (p. 59), which looks like a grave but would be a wrong stress; over «видитъ», «мной», «она» (p. 60); over «похватали» (p. 61).
- «жива ли-здорова» (p. 61) keeps its odd hyphen; the modern form is «ли здорова».
- «сила» in «съ нами крестная сила» could not be broadened in the glossary: the published entry already has 257 of 260 characters. The sense stands in the new entry «крестная» and in the note.
- Inferences, worded as such in the notes: the whips, the blood on the knife, the wedding clothes, the priest’s fear of an unclean spirit, and «спряталъ» as ‘had already hidden’.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2027-01-01 · zlaya-zhena-v1 (Part I no. 9): established and published
- «за ягодамъ» (p. 62): the last letter is a slanted sort of another fount, or damaged. It is not и. Read as ъ, doubtfully (northern dative plural for the instrumental); the note says so.
- «кусту-къ смородинѣ» (p. 62): a hyphen where a comma or dash is expected. Kept as printed.
- «возлился» (p. 63): a rare form, or a slip for «возозлился». The print is kept; the note says so.
- A small tick between н and о of «мною» (p. 62) is taken for a speck.
- «жона», «жоной» keep their о in the modern line: the stress is not shown, and ё would force one. «жонамъ» is жёнам.
- «такова-то» has the modern form такого-то for every tale; a feminine «такова-то» would need `mtHere`.
- The collector is «Н. Чернышевымъ» here (clear on p. 63), but «И. Чернышевымъ» in bayka-o-shchuke-zubastoy, from the same district. That page was not looked at again.
- Stresses from knowledge, not looked up: бичева́, зе́нки. Left unmarked: шишморникъ, возлился.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2027-01-01 · pravda-i-krivda-v1-1 (Part I no. 10): published; pravda-i-krivda-v1-2: established
- The tale is cut at the paragraph «Ну што дѣлать? слѣпой съѣлъ кусочикъ хлѣпца» (p. 66). The later parts’ `order` numbers in parts.json moved up by one.
- «ва гнѣвъ» (pp. 63, 64): a black spot between the words on p. 63 is taken for a risen space, not a hyphen.
- Part 2, p. 66: «пайдешъ направо» and «пайдешъ па трапинки» could be read «найдешъ»; н and п look alike on that blurred page. Read by the sense. Also doubtful there: «образа;» (p. 67, blotted), «слятались» (p. 70); «царь атъ» (p. 68) has no hyphen, and the speech that ends «счастье!» (p. 69) has no closing mark.
- «приворнуть» (unit 3): "pilfer" is a guess. «кабы» (3): purpose or wish. «за то ты правдивай» (43): read as зато ‘but then’; ‘because’ is possible. The notes say so. «папритчилась» (13): taken as impersonal.
- «шолъ» is шёл only through `mtHere` in this tale: in odnobokoy-baran the same letters are the end of «взашолъ». Part 2 has «шолъ» too and needs `"mtHere": {"шолъ": "шёл"}`.
- «мая правда!» is "the truth’s on my side!" here, not the house "I am right", to keep the play on правда.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2027-01-01 · pravda-i-krivda-v1-2 (Part I no. 10): published (extra run)
- Our own readings, worded as such in the notes: «таковище» as токовище, "gathering-ground"; «все на́ все» as "everything there was"; «изъ-за неё» as "from inside her"; «палозилъ» for полазилъ.
- «падали» (unit 38) is подали; its а implies the stress пода́ли. The line for the voice cannot show that, so the voice may read «па́дали» ("were falling"): listen to this unit when the audio is made.
- The folk beliefs in the notes of units 6, 16, 37 and 40 (the thundering spring, the gate icon and so on) are general knowledge, not taken from a source in this folder.
- «пайдешъ» (p. 66) may be «найдешъ» on the blurred page; the notes say so.
- «придешъ» is придёшь only through `mtHere`: in norka-zver-1 the same letters have a real hard ending. The new shared overrides in -шъ → -шь (увидишъ, помнишъ and others) would need `mtHere` in a later tale that has a hard ending there.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2027-01-01 · vasily-buslavich (Part I no. 11): established and published
- «не сѣкчѝ, молодой сѣктунъ» (unit 10): meaning not established. Given as "brag / braggart", a guess from the later «разхвастался»; the ѣ points rather to сѣчь ‘to cut, slash’. The note and the glossary give both. Dahl or a dictionary of the Urals dialects might settle it.
- «Старша́» beside «старшо́мъ» (units 10, 13, 19): no single declension fits both; the note says so.
- «померъ» (p. 71, the last word): the first letter is blotted and could be н by its shape; п by the sense. «вязомъ.» and «ему:» (p. 70) have a broken tail under the lower point, taken for dirt.
- Three hyphens are kept as printed: «пиръ-на бесѣду», «его-пьянаго», «народъ-силу».
- The print gives second forms in brackets. Inside a word one form is chosen for the modern line (Вамильфа, Угрюмище, граду, куда); a whole second word («старику (старишшу)») stays, so the voice reads both. «тайн. совѣтник.» is left abbreviated for the voice too.
- What the notes say of the epic songs (the crimson elm in Kirsha Danilov, the pilgrim, the skull, the stone, Volkh) is general knowledge, not looked up. The collector Ogaryov is not identified.
- Stresses not confirmed: Вами́льфа, Угрю́мище, стари́шша, повы́хватать.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2027-01-01 · marko-bogatoy-i-vasily-bezschastnoy-1 (Part I no. 13): published; marko-bogatoy-i-vasily-bezschastnoy-2: established (extra run)
- The tale is cut at the paragraph «Пожилъ Марко съ зятемъ» (p. 84). The later parts’ `order` numbers in parts.json moved up by one.
- «Безсчасной» without its т is the folk form: the modern line keeps Бессчасной, and only the bracketed «Безсчас(т)ной» has бессчастной. Part 2 has the short form too.
- «запречь» → запрячь is treated as spelling.
- Part 2, for the drafter: «ты ни за данью сюда присланъ» (p. 86) is clear in the print where не is expected; it is kept in the source file, and whether to correct it (emend.json) is still to be decided. «попался» (p. 87) is read with п though the first letter, filled with ink, looks like н. A thin tick over the second ы of «вырыгни» (p. 87) is taken for a speck.
- Not looked up: the stress of ключарёмъ and «поровнялись»; what the «скотная изба» was used for (the note words it as a guess). What the notes say of the letter that orders its bearer’s death, naming before baptism, soap vats and hanging cradles is general knowledge.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2027-01-01 · marko-bogatoy-i-vasily-bezschastnoy-2 (Part I no. 13): published (extra run)
- «ты ни за данью сюда присланъ» (p. 86): ни is clear in the print. Decided: kept, not entered in emend.json; the note says that it is read as ‘not’.
- «что́ ни есть числа» (unit 58): the sense is "past counting"; the construction is uncertain, and the note gives two readings. «что́ стои́тъ дубъ», «что́ лежитъ» (11, 20): taken as the conjunction ‘that’ in spite of the accent; ‘why’ is possible.
- «наймался»: the headword наима́ться and its stress are inferred from Afanasyev’s footnote («Набрался»); the entry says so. «Равно́» is read as "likewise".
- The village is given as Gavrilovo; «Гавриловѣ» would also fit Gavrilov. Stresses not confirmed: вы́рыгнуть, Гаври́лово, Я́шеров.
- Shared overrides: «наростетъ» is нарастёт, like выростетъ → вырастет; the older ростетъ → ростёт is the odd one out and was not touched.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2027-01-01 · fedor-tugarin-i-anastasiya-prekrasnaya-1, -2 (Part I no. 14): both parts established, part 1 published
- Marks taken for specks, which someone else might read as accents: over «а на четвертый» (p. 89), over the н of «спины» (p. 92; «спины́» would be the right stress), «выпитала» (p. 92). «што-жъ ты» (p. 93): only a dot is left of the hyphen.
- No correction in emend.json. Kept as printed and noted: «паадава́въ» with one д, «гаво́ра», «каже», «яжъ», «преставлю», «схватилъ», the comma after «Тугариномъ» (p. 91).
- Afanasyev’s footnote on «ти» hangs in the print on «ти будимъ бицца» (p. 89); it is given at the first «ти» of the tale, as the validator asks.
- Inferred, not looked up: the headwords посіда́ти (Ukrainian) for «пасѣдавши» and разгляда́ць (Belarusian) for «разглядавъ»; the stresses of воупасли, сюю and припудя (the entries say so).
- Part 2, for the drafter: «въ великой пригодѣ» as in unit 29 of part 1. «Онъ» (p. 93) beside the usual «Іонъ»; «јонъ паѣхавъ и ставъ дажидацца» (p. 94) may repeat the verb before by mistake: keep the print and say so.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2027-01-02 · fedor-tugarin-i-anastasiya-prekrasnaya-2 (Part I no. 14, part 2) published
- Stresses not confirmed, and the entries say so: снѣданье, зельё, паѣдавъ, атимешъ. Stresses and dialect headwords are mostly from knowledge; a few were checked on Wiktionary.
- «јонъ паѣхавъ и ставъ дажидацца» (p. 94): the verb may be repeated by mistake; kept as printed and noted. «Онъ» (p. 93) kept and noted.
- «счасливъ-жа» is счаслив жа in the modern line (the т not supplied, as with безсчасной). Final -шъ after a verb gives -шь (павидишъ, атимешъ); «аддашъ», «падыдешъ» of part 1 still give -ш and could be brought into line.
- The shared entry for «што» is at 257 characters: “which” and “as” did not fit and are in the notes only.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2027-01-02 · kochet-i-kuritsa (Part II no. 1) published
- «апаръ» (p. 183; footnote: ‘Опару’) has no feminine ending; its gender is left open in the note and the glossary entry.
- «папалъ», «вышибъ»: the subject may be the cockerel or the nut; the English takes the cockerel, as the hen’s answer does, and the note says so.
- «залѣсъ» gives залез in the modern line here (mtHere), but залес in pravda-i-krivda-v1-2, published earlier; the two could be brought into line.
- Stresses and dialect headwords are from knowledge; no dictionary was opened.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2027-01-02 · volk-v2 (Part II no. 2) published
- «На кустики дварецъ» (p. 184): read as probably на кустикѣ, ‘on a little bush’; дварецъ may be ‘palace’ or ‘little homestead’. The print explains neither, and the note says so.
- «вазить» (footnote: ‘бить’) taken as probably возить; not checked in a dialect dictionary, nor is the stress of «сямая».
- «бы̀ла пять» keeps its dialect form in the modern line; the voice has no stress marks and may say была́. Worth a listen.
- The English title “The Wolf” is the same as that of volk (Part IV); both translate the printed title.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2027-01-02 · kot-petukh-i-lisa-v2 (Part II no. 3) published
- «гуменьцы» (p. 185; footnote: ‘Гумно’): read as probably a singular (гуменце); a plural is possible, and the note says so.
- «сваимъ падворьемъ»: read as most probably ‘in your own homestead, with all your household’; the print does not explain it.
- «пык(о)латилъ» gives пыколатил in the modern line: the bracket restores a lost letter and the dialect vowels stay. «денешки» gives денежки, taken as spelling only.
- The stresses of Димеша, Ремеша, Чучилка, Пачучилка and гуменце were not checked in a dictionary; the names are worth a listen.
- The shared glossary stresses лиса́нька but ли́санькин; not checked, left as it is.
- The English title is the same as that of kot-petukh-i-lisa (Part IV); both translate the printed title.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2027-01-02 · volk-i-koza-v2 (Part II no. 4) published
- «тычекъ», «тычки» (p. 188; footnote: ‘Гвоздей?’): given as ‘spikes’, no more certain than Afanasyev’s own guess, and the note says so.
- «на голосъ» (p. 187): the blot over the а is taken for dirt; «на́ голосъ» is possible. The note gives both.
- The stress of «скорвада», and of «гладышъ» in this sense, was not confirmed. «окатиться», «катиться» (for окотиться, котиться), «казляточковъ» and «скорваду» are worth a listen.
- The English title is the same as that of volk-i-koza (Part IV); both translate the printed title.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2027-01-02 · mizgir (Part II no. 5) published
- «строка некошна» (p. 189): read as probably a second, abusive name for the fly, as the verbs are singular; in the piece of the same title in Part VI (no. 39) a wasp falls into the net. The note says so.
- «кочокъ» (footnote: ‘На кочку?’) and why the bedbug is a «блинникъ» stay open; the notes mark them as guesses.
- Footnote 3: the print has only a raised dot after «Опыт»; given as a full stop.
- Stresses not confirmed: соморота, некошна, сиротать, коришшо, молодца. Worth a listen: «по̀ трою», «сѣдь», «коришшо», «отсикли», «въ живѣ».
- The shared entries «то» and «по̀» have no room left for ‘then’ and ‘each’; the notes to units 5, 8 and 19 carry them.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2027-01-02 · ne-lyubo-ne-slushay-v2 (Part II no. 7) published
- «сыграй пѣсенку» (p. 194): probably ‘sing’, as in folk speech; the English “Give me a song” leaves ‘play’ open, and the note says “most likely”.
- «тю-лю-лю лю» (p. 196) has no last hyphen in the print; kept, and the note says that it was probably lost.
- «грѣшнымъ людямъ» (p. 195): sinners, or simply mortals; the note gives both.
- Stresses not confirmed: закроптался, щипитъ, тю-лю-лю, камари, комарей, поболѣе. Worth a listen: «свари́тся», «по̀ лбу», «до̀роги», «щипитъ», «ѣзжалъ», «Да-ка», «тю-лю-лю лю».
- The shared entries «то» (‘now …, now …’) and «по» (‘up’) have no room left; the notes of units 53 and 42 carry them.
- The English title carries “(second telling)”, as elsewhere, now in parts.json too; the entry for Part VI no. 2 does not have its suffix yet.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2027-01-02 · lutonyushka-v2 (Part II no. 8) published
- «съ дива дались ему» (p. 198): found in no dictionary; given as “were lost in wonder at him” (a turn of диву даться), and the note offers the other reading, that they put themselves in his hands.
- «рѣзко» (p. 197): Afanasyev’s footnote only points to the Regional Dictionary, p. 195, which was not reached; given as “so hard”, and the note says why.
- «сыночикъ» is «сыночек» in the modern line, as a matter of spelling only.
- Stresses not confirmed: Лутоня and its forms, Лутонюшка, полатки. Worth a listen: «до не́льзя» (the voice gets it without the accent), «смятана», «еслибы», «взялъ-залѣзъ».
- The shared entry «то» has no room left for «и то» ‘true enough’; the entry «и» and the notes of units 12 and 51 carry it. The shared entry «убила» has a Ukrainian infinitive as its headword; the Russian one is only added after it.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2027-01-02 · nabitoy-durak (Part II no. 9) published
- «канунъ да ладанъ» (p. 199): given as “Funeral honey and incense!”, taking канунъ as the honeyed food or drink in memory of the dead; it can also be the service said for them, and the note says so.
- «таскать — не перестать!» (p. 199), where the mother had said «не перетаскать»: clear in the print, so kept as the fool’s own slip, not corrected as a misprint.
- «хохла» (p. 199): “a Ukrainian” in `i`, ‘khokhol’ in `l`; the note says that the word is an insult today. Why the fool speaks of himself so is not known.
- «сскочили» stays «сскочили» in the modern line, as a folk form; the note gives соскочили.
- Marks on «ѣду̀» and «подерга̀ли» in the last footnote (p. 200) are read as the printer’s stress marks; the page has stray flecks of the same slant, so they could be dirt. They touch only the source file.
- The last footnote is a whole second tale, and the note to the last unit but one is long because of it.
- The shared entries «за» and «то» have no room for «за то» ‘for that’; the note of that unit carries it.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2027-01-02 · myena-v2 (Part II no. 10) published
- «исталки» (p. 201) is read as истолки ‘pound’, and «хужъ (хошь, хочь)» (p. 203) as forms of хоть ‘at least’; the print explains neither, and the notes say so.
- «у жинѣ (жены)» and «хужъ (хошь, хочь)»: the whole words in brackets are the edition’s, kept in the text, and the voice reads them too.
- Whether the golden grouse is a live bird or made of gold is left open, as in the tale.
- In eight verbs the final ь is an italic letter in the print (идёть, нисёть …); written as plain ь, and the first note mentions it.
- «намъ утку на клюшку.» (p. 203) lacks the closing mark; supplied and noted. The comma missing after «мужичокъ» (p. 202) is left missing.
- Stresses not confirmed: тетерька, йдить. Worth a listen: «титерькыю», «пажалывалъ», «кисилю», «исталки», «каня», «рага», «авцу», «утыкъ», «пыварачевыйси».
- The English title carries “(second telling)”, as elsewhere; the entry for Part VI no. 14 (myena-v6) does not have its suffix yet.
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2027-01-02 · demyan-muzhichok (Part II no. 11) published
- «Не(и)чево, нечево!» (p. 204): both words mean ничего ‘never mind’, but the modern line and the voice have “Ничего, нечего”, since one spelling serves every «нечево» of the tale («нечево дѣлать» needs нечего); the note says so.
- «да лошадь и пробилъ» (p. 204): taken in the sense Dahl gives, ‘to lose a wager or a stake’, with a play on побить; very likely, not proved.
- «ни чортъ пе(и)халъ, самъ попалъ» (p. 204): names no person; given as “you fell into it yourself”, and the note says so.
- «хорошо-само лучшо» (p. 204): read by its sense as ‘good, the very best’, though the hyphen joins the first two words.
- «сотъ полуторыхъ» (p. 204): about a hundred and fifty; that roubles are meant is inferred.
- «шшокѣ» is щеке and «лучшо» лучше in the modern line, as a matter of spelling only; «хозейнъ», «ѣсъ», «вынёсъ», «вывёлъ» stay as the teller says them.
- Stresses not confirmed: чика, ество. Worth a listen: «хозейна», «потчуётъ», «ес», «вынёсъ», «вывёлъ», «хорошо-само».
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).

## 2027-01-02 · golovikha (Part II no. 12) published
- «Не ково ишшо» (p. 205): read as никого ‘nobody’; некого ‘there is no one [to choose]’ is also possible by the spelling, and the note says so.
- «Дакъ что»: read as только что ‘no sooner than’ on the strength of Afanasyev’s footnote («Только») alone.
- «а баба прятат(ь)ся»: taken as the infinitive, as the bracket has it; without the bracket it could be the dialect present, ‘hides’.
- That Cossacks were used to press for unpaid taxes is attested for Kazan province; for Perm it is an inference, and the teller does not say why he came.
- Marks: the dot over «хлѣбомъ-то» is taken for a speck, not a stress; the worn «к» of «батюшко» is read from its gap and two flecks; «мѣшку то» has no hyphen in the print.
- Stresses not confirmed: головить, ерицой, подушно, бойка. Worth a listen: «ищо», «спрашиват», «скоряй», «ерицой», «головить».
- sivko-burko-1, -2 and kosoruchka-1, -2 are still passed over (entry of 2026-12-26; Zev was notified on 2026-12-28).
