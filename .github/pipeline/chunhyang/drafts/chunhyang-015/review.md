# chunhyang-015 — review

Unit numbers are indexes in units.json (0-based, as the build's messages count them); 39 units, unchanged in number.

## Image comparison
Compared word for word, every column of 0029-L (c1 from 은하, after …밋친 사랑 ◐, to c13), 0030-R (1–13), 0030-L (1–13), 0031-R (1–13)
and 0031-L c1 (to 안이 될나요), in crops of three or four columns by half a page at 1.4–1.6×, and every listed unsure reading and
every other doubtful glyph again at 3–5×. 13 columns on every page, each column's first and last words checked against the text
and each page join (가는 ᄐᆡ도을 | 보자; 두견조도 | 될나; 구나 사 | 랑〻〻) checked: **no column skipped**. In this cut ㅠ has two legs
(쥭, as on 0030-R) and ㅜ one (죽, as on 0030-L and 0031-R); ᄋᆡ has a short triangular dot under ㅇ where 의 has a long ㅡ (경신시의,
녹수의).

Sixteen readings differ from the print, plus one word division. All corrected in source/established/chunhyang-015.json and logged
in establish-log.md (“Review corrections”); `r3.py pin` → **PINNED 114a4a524118**; `r3.py packet` rerun → **208 novel / 74 known
forms** (was 207 / 73). Units' t re-cut by script (the same replacements applied to the unit strings), then checked: joined t of each
of the 7 paragraphs equals the paragraph after hooks.ex().
- 0029-L c6 · 노슈쳥강 → **녹슈쳥강** (a ㄱ — bar and down-stroke — under the ㅗ, the build of 녹 in 녹수의 on 0030-L c3). Unit 4.
- 0029-L c7 · 둥〻실 → **둥실** (no repeat mark between 둥 and 실; compare 둥〻 on c12). Unit 4.
- 0029-L c10 · 다나라 → **당나라** (the ㅇ of 당 sits under 다, a little apart). Unit 6.
- 0030-R c11 · 던져두고 → **더져두고** (ㄷ ㅓ, no final ㄴ; 더지다 is the older 던지다). Unit 18.
- 0030-L c6 ×2, c8 · 쥭어 → **죽어** (one leg). Units 24, 25, 26.
- 0030-L c9 · 이십팔슉을 → **이십팔숙을** (one leg). Unit 26.
- 0031-R c2 ×2, c3, c9, c10 ×2 · 쥭어/쥭거 → **죽어/죽거** (one leg in all six). Units 29, 30, 36.
- 0031-R c2, c3 · 방의, 방의고가 → **방ᄋᆡ, 방ᄋᆡ고가** (short dot under ㅇ, not ㅡ) — 방애 = 방아, which confirms the reading. Unit 30.
- 0031-R c9 · word division 쥭거우로 → **죽거 우로** (죽거 = 죽어 spelled as said; 우로 = 위로). Unit 36.

The four ᄯᅥ/{때} readings (둥실 ᄯᅥ 노난, ᄯᅥ날, ᄯᅥ 놀거든, 칠 {때}마다): all four glyphs are the same cut — ㅅ, a ㄷ-shaped bracket
(two bars joined at the left), and the stem — unlike plain 셔 (셔지고, 업셔, 잇셔), whose ㅕ ticks are free. Kept as established; 때
is the regular ᄯᆡ with the dot hidden. **밋셔을** (0031-R c11) has the same bracket, so 밋ᄯᅥ을 is possible; sense unclear either way,
kept, the note now says so. **쳥{해} 비{해}** (0030-L c1) is worn: a stroke under each ᄒ may be the final ㄱ of 학 and a dash beside
the ㅂ may be ㆍ (ᄇᆡ) — 청학 백학 is likely but not readable; kept, note hedged.

Looked at and kept as established: 혼슐; 셰{내}가; 쳥 처지고; 노젹 (c3 노 plain; 젹 with its ㄱ fused as a bar); 넘노난 이 (이 clear);
격을로; 칠얼 (얼 clear); 가는; 오느라; 시 어듸; 셩젼 (final ㄴ, not ㄹ); 쳬집; 쳐{자}/여{자}; 졔이비; 진〻 쳐져; 칠연; {새}가 ×3;
{대}붕조; 원앙조라; 질마져; 안경 (안 clear); 듯기여는; 맛나; 츈향 뎅 도련임 뎅 (no repeat marks); ᄭᅮ덩; ᄶᅵᆨ귀; 밋퇴; 될난인ᄭᅵ
(ᄭ); 저미; 도기{매}; 웃ᄶᅡᆨ / 밋ᄶᅡᆨ; 더리; the six 쥭어 of 0030-R (two legs each, checked one by one).

**For the glosser / pass 2 (gloss.json):** after the re-packet these printed forms are **new novel forms**: 녹슈쳥강, 당나라, 더져두고,
죽어, 이십팔숙을, 방ᄋᆡ, 방ᄋᆡ고가, 죽거, 우로 (둥실 is now a known form). These **disappeared** (no entries for them): 노슈쳥강, 둥〻실,
다나라, 던져두고, 이십팔슉을, 방의, 방의고가, 쥭거우로. 쥭어 remains (0030-R).

## Pass 1
- 28 · say · major · ‘춘향 뎅, 도련님 뎅’이라: the closing quote splits 뎅이라 into two words under the build's WORD_RE, so assemble
  would die (“say must be exactly the mt words”) · inner quotes removed: 춘향 뎅, 도련님 뎅이라.
- names · minor · 도련님 listed as a proper name: the romanization would capitalise it mid-sentence (014 writes doryeonnim) · removed;
  당나라 added (now in the text).
- 4 · t/mt/say/n · minor · text corrections 녹슈쳥강, 둥실 · mt 둥둥실 → 둥실; say; note rewritten (no misprint 노 for 녹; 둥실; ᄯ cut
  like 셔).
- 3 · n · nit · cited “노슈 for 녹수” as the parallel for 영산홍노 · now “spelled as said, 영산홍녹 → 영산홍노”.
- 6 · t/n · nit · text correction 당나라 · note no longer calls it a misprint.
- 12 · n · nit · said 셩젼's second syllable may be 졀 · the image has a clear final ㄴ; hedge removed.
- 18 · t/n · minor · text correction 더져두고 · note: 더지다, the older form of 던지다 (mt 던져두고 kept).
- 20 · n · nit · 쳥ᄒᆡ 비ᄒᆡ: the worn print (possible final ㄱ, possible ㆍ by ㅂ) added to the hedge; mt unchanged.
- 24, 25, 26, 29 · t · nit · text corrections 죽어 (and 이십팔숙을 in 26) · note on 24 that the print has 죽어 from here on; note on 26:
  이십팔숙 = 二十八宿, 宿 read 숙 and in this word 수.
- 29 · n · nit · “the -소 ending of plain politeness” · now “the -소 of the hao-style (plain polite) speech”, as 014.
- 30 · t/n · minor · text corrections 방ᄋᆡ, 방ᄋᆡ고가 · note: 방ᄋᆡ is 방애, the southern 방아 (no longer “the print may have”); mt 방아,
  방아공이가 kept.
- 36 · t/mt/say/n · minor · 쥭거우로 was one word with mt 죽어위로 (not a modern word) · re-divided 죽거 우로; mt 죽어 · 위로; say; note:
  죽거 = 죽어 spelled as said, 우로 = 위로.
- 37 · n · nit · 밋셔을 “(or 밋셰)” · now names 밋ᄯᅥ as the possible alternative (the ᄯ-cut), 밋셰 not supported by the image.
- Checked, no change: every mt against its printed word (one per word, 39 units); say = mt + punctuation, no digits; grammatical labels
  (-의 for -에; -난 for -는; -되 setting out what follows; -ㄹ라 = -려; -거든; -려무나 coaxing command; -로구나; -ㄹ쏘냐; -ㄹ라요 of
  intention; -ㄴ께 = -니까; -겠- printed 거; -마 promise; -냐 with the written ㄴ; -소 refusing); Sino-Korean characters (銀河織女 織錦
  靑樓美女 枕衾 垂楊 露積 南倉北倉 銀欌 玉欌 裝飾 映山紅綠 黃蜂白蝶 綠水淸江 鴛鴦鳥 格 年年 七月 七夕夜 牽牛 六觀大師 性眞 八仙女 力拔山
  楚霸王 虞美人 唐明皇 楊貴妃 明沙十里 海棠花 娟娟 態度 緣分 生前 死後 期約 地 陰 妻 女 天 乾 夫 男 子 好 邊 銀河水 瀑布水 萬頃蒼海水
  淸溪水 玉溪水 一帶長江 七年大旱 津津 陰陽水 杜鵑鳥 瑤池日月 靑鳥 大鵬鳥 雙去雙來 人定 罷漏 鐘路 長安 慶州 全州 松都 三十三天
  二十八宿 應 鞍峴 烽火 南山 庚申 姜太公 造作 恒時 後生 二八靑春 紅顔美色 纖纖玉手 天圓地方); allusions (구운몽's 성진 and the eight
  fairies; 項羽 and 虞美人; 唐明皇 and 楊貴妃; the Herdboy and Weaver Girl; the 七年大旱 of King Tang; 인경 28 strokes at curfew, 33 at
  파루; 길마재 and Namsan beacons; 강태공 as maker of the mill in the 방아타령) are right; l ↔ i in sense and force across all units; no
  remembered English found in i; doubtful readings (혼슐, 쳥 처지고, 격을로, 이 after 넘노난, 팔고 시, 졔이비, 일셩 진〻 쳐져, 쳥ᄒᆡ 비ᄒᆡ,
  그린, 질마져, 간〻, ᄶᅵᆨ귀, 도기ᄆᆡ, 밋셔을, 방ᄋᆡ고가) are hedged in the notes, not invented.
- Refused: (a) unit 20 mt 청학 백학 for 쳥ᄒᆡ 비ᄒᆡ: likely, but the print does not show it; mt keeps the printed shapes, the note gives
  the expected words (after 013's 틔졀 ruling). (b) unit 8 간〻 glossed 衎衎 ‘delightful’ against 014's 간간(間間) ‘now and again’: the
  sense here is an endearment, not ‘now and again’; the note already marks the word uncertain; kept. (c) unit 30 mt 방애 for 방ᄋᆡ: the
  published parts normalise ᄋᆡ비 → 아비 and 어모 → 어미; mt 방아 kept, the note names 방애. (d) unit 23 그건도 called a misprint for
  그것도: 그건 + 도 is not grammatical, and 그것도 follows in unit 29; kept. (e) unit 35 mt 될란인께 (dialect kept): notes.md keeps the
  wording, modernises spelling only; kept. (f) unit 37 mt 들이 as a word of its own for 더리: the print's division is kept and the
  note explains the plural; kept.

Self-check (script): 39 units; the t's tile the 7 paragraphs exactly (after hooks.ex); len(mt) = number of t words in every unit; say
words (by hooks.WORD_RE) = mt words in order, no digits; units.json parses. Dry-run of hooks.assemble + hooks.validate +
r3lib.common_checks with a placeholder gloss for every novel form (nothing written): 0 errors, 0 warnings. Not built: gloss.json is
not yet written.

## Pass 2
gloss.json: 208 entries plus 8 __broaden__ (now 6), all read against the printed forms, units.json (mt, l, n) and known-forms.json.
Keys match novel-forms.json exactly (no missing, no extra); every __broaden__ key is in known-forms.json. The pass-1 forms (녹슈쳥강,
당나라, 더져두고, 죽어, 이십팔숙을, 방ᄋᆡ, 방ᄋᆡ고가, 죽거, 우로) are present and agree with the units. Each entry's modern form was also
compared by script with the unit's mt for that form.
- __broaden__ 이 · minor · added only “a stray or unexplained syllable after 넘노난 (sense unclear)” — no sense, and pinned to one line ·
  dropped (the unit's note carries the doubt).
- __broaden__ 쳥 · minor · added only “in 쳥 처지고 the sense is doubtful … sense unclear” — no new sense · dropped.
- 당명왕이 · minor · gave the modern form as 당명황 “(왕 for 황)” against the unit's mt 당명왕이 · now 당명왕 (唐明王), i.e. 당명황 (唐明皇),
  Xuanzong + -이 (subject), as the unit's note.
- 밋셔을 · minor · head form 밋셔을 against the mt 밋서를 · now “밋서를 (printed shape kept) — sense unclear …”, the hedge kept.
- 안경 · minor · glossed only as 인경 ‘the great bell’: 안경 is a real word (眼鏡 ‘spectacles’), and the entry is shared by all parts ·
  now 안경 (眼鏡) ‘spectacles’ · in the song of the bell a misprint for 인경.
- 셩진이가 · minor · “-이가 (subject; -이 + emphatic -가)” — the same mislabel 014's pass 2 fixed in 츈향이가 · now -이 (the suffix added
  to a name ending in a consonant) + -가 (subject).
- 졔도 · minor · “제 ‘time, when’? … the build is not certain” — 제 is the ordinary bound noun ‘when’ (가물 제 = 가물 때) · made firm.
- __broaden__ 가게, 가는, 가물, 줄을 · nit · each added sense was pinned to its line (“in 우로 가게 하마…”, “as in 칠년 대한 가물”) · made general
  (가다 + -게, with 하다 ‘to let go’; 가다 + -는 ‘going’; 가물 ‘drought’ (= 가뭄); 줄 bound noun + -을, …인 줄을 알다).
- __broaden__ 못 · nit · repeated the old entry (“못 — not (able to); 못 쓰다 …”) · now only the added idiom 못 쓰다 ‘will not do, is no good’.
- 이은 · nit · “-ㄴ (past modifier)” · now -은, with the ㅅ of 잇- dropped before a vowel.
- 죽어 · nit · “here printed with the modern vowel (elsewhere 쥭어)” (line history) · now general: “(also printed 쥭어)”.
- 뎅이라 · nit · ‘ding’ against 뎅 ‘the boom of the bell’ · now ‘deng’ (the boom of a bell).
- 마린야 · nit · “spelled as said” (마린야 is not how 말이냐 is said) · now names the written ㄴ before the old question ending -야, as unit 34.
- Checked, no change: every other modern form against its unit's mt; Hanja in all entries (no other error); grammar labels (-난 = -는;
  -의 for -에; -되; -ㄹ라 = -려; -거든; -려무나; -ㄹ라요; -ㄴ께; -마; -자구나; -란; -이며; copula -이-); the doubtful readings are
  marked doubtful (혼슐마다, 남창북창, 절긴, 격을로, 팔고, 셩젼, 쳬집, 졔이비, 진〻, 쳐져, 쳥ᄒᆡ, 비ᄒᆡ이며, 그린, 날인, 질마져, 셔지고,
  ᄯᅥᆯ, ᄭᅮ덩〻〻, ᄶᅵᆨ귀, 날린, 밋퇴로만, 될난인ᄭᅵ, 도기ᄆᆡ, 방ᄋᆡ고가, 밋셔을, 나린); “printed X” is given wherever the print differs beyond ㆍ.
- Refused: (a) 은장 (銀欌): 銀粧 ‘silver ornament’ is possible, but the gloss agrees with unit 2 and 옥장 (玉欌) pairs with it; kept.
  (b) 셔지고 “the -지- is unexplained”: true and honest; kept. (c) 칠 glossed only as 치다 + -ㄹ (not also 七): 칠 as a word of its own
  is the verb here; 七 appears only inside compounds with their own entries; kept. (d) the line examples in 팔고 and 쓰거소: they show
  the doubt / the idiom more clearly than a bare gloss; kept.
- units.json second pass: re-read all 39 units against gloss.json; no further change (unit 6's note already gives 당명왕 = 당명황, unit 27's
  안경 note matches, unit 36 agrees with 죽거 / 우로).

Build: `r3.py build chunhyang chunhyang-015` → BUILT, 39 units. `r3.py validate chunhyang chunhyang-015` → **PASS**, no WARNs. Self-check
script rerun: 0 errors. Not committed or published.
