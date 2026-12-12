# chunhyang-009 — review

## Image comparison (established text not edited)
Compared within the 15-minute budget: 0017-L strips 3–4 (both halves). These agree with the established text word for word
(공부공 … 원낭금침으 잘 숙 … 나열 춘츄으 버릴 열), with one doubtful glyph:
- 0017-L, col ≈ 11 (strip 3a, left column): printed glyph after 별 in 일월셩신 별 ? looks like **전** (ㅓ), established **진**.
  Reading not changed; flagged in unit 12's note. Orchestrator: check against the image.
NOT compared (time): 0017-L strips 1–2 were done by the drafter; 0018-R, 0018-L, 0019-R and 0019-L cols 1–4 were cut
(/tmp/strip-*.png) but not compared. They are still unchecked.

## Pass 1
- 9 · mt 찰영 (printed 차령) · ok · the chant reads 찰 영 (盈), and the print runs the two together; one modern word per printed word. Kept.
- 35 · mt 이리오너라 (printed 이로너라) · ok · consistent with 이리 오너라 in unit 48, run together as printed. Kept.
- 31 · mt 아니냐 (printed 이난야) · ok, doubtful · marked doubtful in the note already. Kept.
- 24 · mt 갊을 (printed 갈물) · ok · 藏 is 갈물 장 in the old chant (갊다 ‘to store’). Kept.
- 12 · n · minor · added that the second glyph looks like 전/젼 · done.
- 31 · n · minor · added the likely pun 여자 = 呂字 / 女子 ‘woman’ · done.
- Thousand-Character lines 0–32: each line's final pair is checked against its character (地玄黃宇宙洪荒日月盈昃辰宿列張
  寒來暑往秋收冬藏閏餘成歲律呂): order and readings correct, and the notes explain each one from the character.
- l word by word / l ↔ i: no mismatch found. Unclear lines (41, 50, 53, 58, 64) are honestly left with (…)/untranslated.
- Consistency with published 002–007: 사ᄯᅩ→사또, 도련임→도련님, 잇ᄯᆡ→이때, 엿자오-→여쭈오-, 안이로다→아니로다 all match.
- Not changed, for the orchestrator: names lists "기자초"; the name is 기자 (箕子), and 초 is ‘beginning’. Left so the
  printed word 기자초의 still matches; decide whether names should hold 기자. Unit 48 mt 오시라라 is not a modern word
  (printed 오시ᄅᆞ라; the note proposes 오시라 하라). Kept, as doubtful.

## Pass 2 (gloss.json, 317 entries read)
- 한ᄐᆡ · major · gloss said ᄐᆡ = 테; ᄐᆡ is 태 · fixed.
- 감작 · minor · "second syllable unclear" was invented (the print is clear); now "printed 감작 for 깜짝" · fixed.
- 고한 · minor · garbled wording; now 고하다 (高-) + -ㄴ, doubtful · fixed.
- 가게 · minor · confused guess removed; marked unclear · fixed.
- ᄋᆡ고〻〻 · minor · said 〻〻 repeat "고 twice"; they repeat ᄋᆡ고 · fixed.
- ᄲᅡᆫ이 · minor · ending given as "-ㄴ이"; now -니, printed ᄲᅡᆫ이 · fixed.
- 못하난이 · minor · "ㅏ kept as printed" unclear; now "printed 하난이 for 하나니" · fixed.
- 쇼어 · minor · invented guess (쓸어?) removed; marked doubtful · fixed.
- 드러오난ᄃᆡ · minor · "ᄃᆡ = 데" corrected to ᄃᆡ (= 대) for 데 · fixed.
- 나계옵셔 · minor · "계 (= 시)" analysis made doubtful (honorific -계옵셔, cf. 계시다) · fixed.
- Other entries: 漢字 checked (五行 八卦 三十三天 二十八宿 土之正色 宇宙 重華 玉宇 崢嶸 歷代國都 興盛衰亡 禹治洪水 箕子 洪範 九疇
  三王五帝 亂臣賊子 啓明 日輪紅 億兆蒼生 擊壤歌 康衢煙月 旣望 河圖洛書 日月星辰 可憐今夜 宿娼家 鴛鴦衾枕 絶代佳人 風流 羅列
  萬端情懷 今日寒風 雪寒風 陰風 不寒不熱 葉落梧桐 鬢髮 少年風度 落木寒風 寤寐不忘 閨中深處 芙蓉 昨夜 細雨 光潤有態 平生 百年佳約
  盟誓 萬頃蒼波 不知歲月 糟糠之妻 不下堂 薄待 大典通編 君子好逑 食困症 平牀 就寢 冊房 生鍼 通引 嚴問 耳聾症 例事 大驚 論語 周公
  大文 興趣 郎廳 彼此 故友 同門受業 兒時 父子間 對答 無數 不撤晝夜 高峯墜石 千里陣雲 筆法 風浪雷電 老松倒掛絶壁): no error found.
  Guesses are already marked with ? or "doubtful".

Quick test: 65 units ok.

## Image check (completed)
Every column of 0018-R (13), 0018-L (13), 0019-R (13) and 0019-L cols 1–4 compared with the established text
(strip.py quarters, top/bottom halves, plus 3–4x crops at doubtful spots). No skipped words or columns.
- 0019-L col 4 · established · major · printed 일를 (closed ㅇ with base, as in 창/등 of the same column), was 실를 ·
  corrected in source/established (logged in establish-log.md); unit 64 t re-cut by script, mt 실을→일을, say updated,
  n now says the print has 일를 and the sense (일 ‘work’? misprint for 실?) is doubtful; l unchanged ((…)). gloss 실를
  dropped, 일를 added. Pin and packet rerun.
- Looked at and kept: 리롱졍도 (0018-L col 9; glyph between 정/징/졍, one tick), 차회라 외도의 (0018-L col 12, clear),
  교파 (0019-R col 7, ㄱ over ㅛ), 글의기 가치 (col 8, crowded), ᄃᆡ답하것다, 필지 젼등 (col 13, final is ㄴ not ㄹ),
  진되 (0019-L col 4, ㅈ).
