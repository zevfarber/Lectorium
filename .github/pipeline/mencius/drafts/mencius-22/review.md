# mencius-22 (5A.7–9) — review

Reviewer pass, two passes over all 16 units, about.txt and the mencius-22 entries of emend.json, against Zhu Xi
(source/kanripo/KR1h0015_014.txt) and Zhao Qi (source/witness/KR1h0002_009.txt, to 孟子卷第九). Collation was redone with
difflib. The only non-graphic differences are 潔/絜 (6), 穆/繆 (13, 15; the same name) and the emended 己 (5, 6). All are
noted. No modern translation was opened. 5A.7 (Yi Yin, 先知覺後知) was checked against memory of the familiar English
versions. The Han characters of `w` and `pas` are unchanged.

`python3 build_mencius.py mencius-22 --check`: every non-glossary gate passes (16 units, 3 passages, 657 tap-units).
Only glossary keys are missing.

## Emendations: both verified and kept
- **unit 5 若已推 → 己**: Zhao Qi's text has 已 too, but his comment paraphrases 如己推排內之溝壑中, and 已 gives no sense.
  The same words in 5B.1 are read 如己推 by Zhao Qi (mencius-23 unit 1). Kept.
- **unit 6 枉已 → 枉己**: Zhao Qi reads 枉己, and his comment has 枉己者尚不能以正人. The print string includes 枉 because the
  unit's final 而已矣 is right. Kept.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 15 | w, l, i | minor | a stray closing 」 / ” ended the unit. Units 14–15 are the unquoted continuation of Mencius' speech, which closed at the end of unit 13 | removed from all three |
| 4 | i | style | "If I do not wake them, who will?" matches a familiar version | "Who is to wake them, if not I?" |
| 9 | n | style | Zhao Qi's 好事毀人德行者 was given as "destroy other men's good name" | "destroy other men's name for virtue", with the Chinese |
| 10 | i | style | "he can have a ministry in Wei" (ambiguous) | "he can be made a minister of Wei" |
| 11 | n | style | drafter's doubt on the subject of 為陳侯周臣: the note gave both readings but did not say which way the evidence leans | added that Zhao Qi's paraphrase keeps the text's words and does not decide, and that both commentators make Zhenzi a grandee of Song, which favours Confucius as the subject (as l and i have it) |

Counts: major 0, minor 1, style 4 (5 changes).

## Checked and kept (findings refused or confirmed)
- **Drafter's doubts settled.** 為陳侯周臣: Confucius is the subject (see the table). 屈 **qū**: kept. 求勿反 regularly
  gives jué (a voiced initial in the entering tone, 物 rhyme). The place name is read qū in modern practice, and the note
  says what the fanqie gives (house practice, as 岌 and 恝). 囂 **áo**: kept. 五髙反 gives áo, which is the first reading
  (又戸驕反 xiāo).
- **The ○ before unit 3** (湯三使徃聘之): the archive ignores it (FIX), Zhu Xi's count of nine chapters requires that, and the
  note says so.
- **Attributions**: Xu (5, 10), Lin (7), Fan and Yin (15) are given as "quoted by Zhu Xi". Master Cheng (4) also. Zhu Xi's
  Shiji and Documents quotations are given as his. Zhao Qi on 朕 = Tang (湯曰我始與伊尹謀之於亳), 牧宮桀宫, 司城貞子宋卿, 陳懐公子,
  凡人 and 垂棘美玉所出 was checked verbatim.
- **Analects numbers**: 1.10 (夫子之求之也) and 7.22 (桓魋) agree with the house Analects (analects-01.json, analects-07.json).
- **Grammar claims**, each true of its line: 禄 as a verb; 一介不以與人 (object fronted before 以); 取諸人 = 取之於人; 何以…為哉;
  與…豈若 'rather than … how would that equal'; 之 nominalising (天之生此民也, 虞公之不可諫); 况…乎; 可與有行 (與 with its object
  understood).
- **Echo checks with no change:** 5A.7's opening, 一介 and 先知覺後知 (i differs, apart from the line changed above). 5A.8's 觀近臣
  differs.
- **about.txt**: accurate.

## Owner decisions
1. 屈 qū and 囂 áo (the first of Zhu Xi's two readings), as above.

## Glossary notes (for the glosser; glossary_seed.py not edited)
The drafter's lists match the build's missing keys (訓 is shared with mencius-21). Additions:
- 要: yāo 'to waylay' (11) besides 'to seek favour with'. Both are 平聲.
- 主: both senses, 'to take as host' (所主) and 'to act as host to' (所為主, 12).
- 屈: the entry should give qū for the place name and say that 求勿反 would give jué.
- 繫: xì as printed. Some dictionaries give jì 'to tie'. Keep xì and add a note if the entry has jì.
- 穆公: the key names Duke Mu of Zou. Broaden it to Duke Mu of Qin (13, 15), and note that Zhao Qi writes 繆.

## Pass 2 — glossary

Glosser wave 7 was reviewed for mencius-21 to mencius-24 together. The method, overall findings and settled doubts (dates for 穆公 and 衛靈公, 兄弟, 繫, 竒 / 宫之竒) are in mencius-21/review.md, "Pass 2 — glossary". Quotations are verbatim and are the man's own words, published prefixes are intact, and units.py is unchanged.

| Key | Where | What was wrong | Done |
|---|---|---|---|
| 兄弟 | 5A.8 | appended part: "'sisters', two wives of one sibling line, here" was unclear | "sisters, the word covering siblings of either sex (…)", as unit 10's note says |

`python3 build_mencius.py mencius-NN --check` passes for NN 01..24 after the fixes.
