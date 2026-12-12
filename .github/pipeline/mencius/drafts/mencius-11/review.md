# mencius-11 (3A.1–3) — review

Reviewer pass, two passes over all 30 units, about.txt and the mencius-11 entry of emend.json, against
Zhu Xi (source/kanripo/KR1h0015_012.txt, lines 15–147) and Zhao Qi (source/witness/KR1h0002_005.txt,
lines 11–151). Collation redone with difflib (Han characters only, commentary stripped): the only
non-graphic differences are 予何人也 / Zhao 子何人也 (noted, unit 3) and 貢者枝 / Zhao 貢者校 (emended,
unit 16); everything else is in the header's graphic list (為/爲, 世/丗, 已/巳, 恒產/恒産, 均/鈞, 維/惟 …).
No modern translation opened; 3A.2 (wind and grass) and 3A.3 (恒產恒心, the three taxes, the schools, the
well-field) checked against memory of the familiar English versions.

`python3 build_mencius.py mencius-11 --check`: **PASS** (30 units, 3 passages, 968 tap-units; the glosser's
107 new entries were in place by the end of the review). The `w` text is unchanged (checked by diff).

## Emendation — verified, kept
- unit 16 貢者枝數歲之中 → 校: Zhao Qi's text reads 貢者校數歲之中以爲常, and his comment opens
  貢者校數歲以爲常 — verified. 枝 'branch' gives no sense; 木+支 / 木+交 differ in one component. The note
  opens exactly "The print has 枝, a misprint for 校, corrected here." and names the witness; `count: 1` is
  right. emend.json not changed.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 16 | n (+ header) | major | "insists on the reading xì (五禮反)": 五禮反 is a ng- initial, 薺 rhyme; it cannot give xì (its regular outcome would be yǐ). xì is the dictionaries' reading (from a 匣 initial), not Zhu Xi's | note now says what 五禮反 is, that he rejects 普莧反 pàn (the reading of 盼; his 從目從兮), and that we print the dictionary reading xì; header line likewise |
| 4 | n | minor | "a li … roughly a third of a mile": mencius-01/02 and the 里 glossary entry say a Zhou li was about a quarter of a mile | "by Zhou reckoning roughly a quarter of a mile" |
| 4 | n | minor | "only bitter medicine cures" sat inside "Zhu Xi on the point:" — Zhu Xi does not say it | "— hence the quotation: only a medicine strong enough to stagger the patient cures" |
| 11 | i | minor | "by night twist it into cord" sits on a familiar "at night twist it into ropes" | "By day off for thatch, by night the cord to twist; up on the roofs, and quickly, …" |
| 12 | i | minor | 放辟邪侈 sentence differed from mencius-02's 1A.7 i for the same words ("perversity … will stop at") | matched to mencius-02: "no excess, no depravity, no crookedness or licence they will not fall into" (spelling: see owner q. 2) |
| 13 | i | minor | "That is why a worthy ruler is always respectful and …" follows a familiar version's opening | "A worthy ruler, then, must be respectful and sparing in his own ways; … keeps to a measure in what he takes" |
| 16 | i | minor | "there is no better system than aid, and none worse than tribute" — a familiar version's sentence | "For managing land, aid is the best of all systems and tribute the worst." |
| 17 | n | minor | "Zhao Qi reads 固 as 'surely'": his comment only repeats 固 (滕固知行是矣) and adds the care for the toilers' sons | "Zhao Qi takes the sentence as praise — Teng does know to practise this (滕固知行是矣) — and adds …" |
| 20 | i | minor | "Should a true king arise, he will be sure to come and learn from your example" is close to a famous version | "If ever a true king arises, he is bound to come to you for his model, and so you will be a teacher to a true king." |
| 21 | n | minor | 子 "the title of a lord in the year after his father's death": Zhu Xi's 未踰年 is *before* the year turns | "a lord whose father has died within the year, before the turn of the year from which his own reign is counted (諸侯未踰年之稱)" |
| 24 | n | minor | Zhao Qi made to say "where the levy should be one in ten": he says the rulers of the day were exacting a tenth (時行重賦責之什一), and the proper levy was one in twenty | rewritten; his 而 = 如 added |
| 27 | i | minor | "No one, whether burying the dead or moving house, goes outside …" follows a famous "Neither in burying the dead nor in changing his abode …" | "A family buries its dead and changes its home without ever leaving the district." |
| 28 | i | minor | "this marks out what the country people are" is not what 所以别野人也 says (Zhu Xi: 别君子野人之分) | "this is what marks off the country people's place from the gentlemen's" |
| about | — | minor | "chapters 1 to 3": 3A has five (Zhu Xi: 凡五章); model abouts give "of its N" | "chapters 1 to 3 of its five"; "here Duke Wen of Teng" after "opening words", as the models |
| about | — | minor | authorship sentence ("probably put together by his disciples") departs from conventions | the convention's wording, as mencius-08/10 |
| about | — | minor | the emendation was not mentioned | "A slip in the transcription of the edition is corrected in one place, noted where it falls." |
| about | — | trivial | "hears for the first time the teaching": the text does not say so (it is the first time the book names it) | "hears the teaching" |
| about | — | trivial | "from his youth to his reign": he is already heir | "from his time as heir to the start of his reign" |
| 2 | n | trivial | Zhu Xi's 蓋恐別有卑近易行之說 given as "hoping there was" | "suspecting there might be" |
| 8 | n | trivial | "(14.43 has 'the hundred officers took orders …')" put in quotation marks a wording analects-14 does not use ("the hundred offices") | "(14.43 has the hundred offices taking orders from the Chief Steward, for three years)" |
| header | — | trivial | 盻 line (see unit 16) | corrected |

Counts: major 1, minor 15, trivial 5 (21 changes).

## Checked and kept (refused or confirmed findings)
- House renderings: 恒產 / 恒心 "a steady livelihood / a steady heart", bound, and 放辟邪侈 "unbridled,
  perverse, crooked, wanton" — l identical with mencius-02 (1A.7); 仁政 "humane government"; 王者 "a true
  king"; 君子 "the gentleman", 小人 "the small man"; 孝 "filial" in l, "being a good son" in i, as analects-02.
- Analects quotations: unit 6 生事之以禮… l and i identical with analects-02 (2.5); unit 8 君子之德風也… l and
  i identical with analects-12 (12.19) — the i "Lay wind across grass, and it is bound to lie down" is the
  house wording, kept though it was checked for echo. Unit 6's 17.21 and Fan Chi references true.
- Polyphones checked against Zhu Xi's marks: 復 fù 扶又反; 夫 fú 音扶 (units 2, 17, 22, 23, 29); 覸 jiàn 古莧反;
  瞑眩 miàn xuàn 莫甸反 / 音縣; 齊 zī 音資; 疏 shū 所居反; 飦 zhān 諸延反; 好 hào, 為 wèi 好為皆去聲; 歠 chuò 川恱反;
  亟 jí 紀力反; 乘 chéng 乘升也; 綯 táo 音陶; 藉 jiè 子夜反; 樂 lè 音洛; 惡 wū 平聲; 雨 yù 于付反; 别 bié 彼列反;
  校 jiào (compare) / xiào (school); 數 shù; 喪 sāng. All right. 養 printed yǎng against Zhu Xi's 去聲 at 16, 23,
  28 — the house practice, stated once in unit 16; kept.
- 徹 carries no stated reading: Zhu Xi's 勅力反 gives chè, the only modern reading. Kept.
- Unit 24 token 國/(in) the capital's | 中/surroundings against l "within the capital" and i "the districts
  round the capital": all three fit Zhu Xi's 郊門之内鄉遂之地; the `w` was not to be touched. Kept.
- Unit 9 l "could be said to call (him) one who knew" is awkward, but the note says why (Zhu Xi: 疑有闕誤)
  and the i follows both commentators. Kept.
- Unit 21 l "Zhou, though an old state — its mandate is new" is close to a familiar verse rendering, but
  it is the word-for-word line; the i is distinct. Kept.
- Unit 22 i, unit 23 i, unit 29 i, the Ode in unit 18 and Yang Hu in unit 14 checked for echo: distinct enough.
- Every Zhu Xi and Zhao Qi attribution checked against the sources, including Zhao Qi on the Teng
  genealogies (考公/元公, 似), 使於楚, 勇果者, 尊貴者, 書逸篇, 孟子歸在鄒, 一說吾有所受之, 委政冢宰,
  三耦四矢, 經亦界也, 穀所以爲禄, 汙吏貪吏, 爲 = 有, 二畝半; Zhu Xi on 說命, 告子之篇, 宗國, 志記也, 倚廬,
  林氏, 以禮聘, 豳風七月, 音義並見前篇, 天理人欲, the three tax systems and the 廬舍 arithmetic, 狠戾 in his
  comment, 小雅大田, 鄉學/國學, 五倫, 王者師, 大雅文王, 井地即井田, 圭潔也, 程子 on 餘夫, 防冦盜, 省文,
  去其籍, 吕氏 on Zhang Zai, 喪禮經界兩章. True after the fixes above.
- Grammar claims checked: 之 fronted in negatives (未之學, 莫之行, 不我足); 之 topicalising (民之為道也);
  object fronted with 之 before 謂 (文王之謂也); 乎 = 於; 莫不善於 'nothing worse than'; 也 after time words.
  True of these lines.
- l line count = "^" breaks in every unit (the build checks it); Chinese → l → i agree.

## Owner decisions
1. 盻 printed xì (the dictionaries' reading for 'to glare') against Zhu Xi's 五禮反, which would give yǐ.
   Kept as drafted, now stated plainly in the note (same kind of decision as 袒 tǎn / 音但 in mencius-08).
2. mencius-02 (1A.7) i spells the noun "license"; mencius-11 has "licence", the British noun the house
   English otherwise uses. Consider correcting mencius-02 (published) to "licence".
3. Where Longzi's words end (unit 16) is not marked; run to the end of the speech, with a note that
   Mencius may be quoting only the first sentence. Kept.

## Glossary notes
(For the glosser; I did not edit glossary_seed.py. Broaden only.)
- 盻盻: add "Zhu Xi marks 五禮反 and rejects the reading 普莧反 (pàn, which belongs to 盼); xì is the
  dictionaries' reading for 盻 'to glare'".
- 庠, 序: "殷曰序周曰庠" is the text of 3A.3, not Zhao Qi — cite it as "3A.3", and add Zhu Xi's senses
  (庠以養老為義 'named from nurturing the old'; 序以習射為義 'from practising archery'; 皆鄉學也 'village schools').
- 校: add to the xiào sense "the Xia name for the village school; named from teaching (Zhu Xi: 校以教民為義)".
- 助: add "used under the Zhou too (雖周亦助也, 3A.3); Zhu Xi: 藉借也 — the farmers' strength is borrowed for the
  public field".
- 藉: add Zhu Xi's sound mark 子夜反.
- 綯: add "(Zhu Xi: 音陶, 絞也)".
- 經界: add "Zhu Xi: laying out the land, the lines of ditches, paths, mounds and trees; Zhao Qi: 經亦界也".
- 餘夫: "Cheng Yi" — Zhu Xi writes only 程子; "Master Cheng (程子), cited by Zhu Xi" is safer.
- 徹: the 3A.3 sense is fine; add Zhu Xi's mark there, 勅力反.
- 惡: add the 3A.3 citation for wū (惡在其為民父母也; Zhu Xi: 惡平聲).
