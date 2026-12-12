# mencius-24 (5B.4–9) — review

Reviewer pass, two passes over all 34 units, about.txt and the mencius-24 entry of emend.json, against Zhu Xi
(source/kanripo/KR1h0015_014.txt, to line 500) and Zhao Qi (source/witness/KR1h0002_010.txt). Collation was redone with
difflib. The non-graphic differences are the drafter's four (0, 3, 22, 33), each noted, plus 底/厎 (25, noted). No modern
translation was opened. 5B.4, 5B.7, 5B.8 (尚友, 知人論世) and 5B.9 were checked against memory of the familiar English
versions. The Han characters of `w` and `pas` are unchanged. Only punctuation and line breaks in `w` changed, as listed.

`python3 build_mencius.py mencius-24 --check`: every non-glossary gate passes (34 units, 6 passages, 1328 tap-units).
Only glossary keys are missing.

## Emendation: verified and kept
- **unit 16 使已僕僕 → 己, by sense**: Zhao Qi's print and paraphrase (鼎肉使已數拜) also have 已. But his print writes 己 as 已
  in 5B.4 (其接待已有禮者, checked), and 已 'already' gives no sense after 使. The received reading is 使己. Kept. The note
  wrongly put 接待已 in "this chapter's unit 2" (see the table).

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 3 | w | minor | the closing 』 of the Announcement to Kang sat in the token's gloss slot (`譈。=duì/hate (him)』`), so `t` opened 『 and never closed it, against `l`/`i` | moved into the punctuation: `譈。』=duì/…` |
| 7, 11 | w, l, i | minor | Mencius' speech opened 「 in unit 7 and closed 」 in unit 11, against the header rule (marks balance within every unit; continuations unquoted) | closed at the end of 7 (」 / ”), and the close at the end of 11 removed |
| 20 | w, l, i | minor | Mencius' answer opened and was never closed (21–22 are its unquoted continuation) | 」 / ” added at the end of 20 |
| 23 | w, l, i | minor | the same: the answer opened and was never closed (24–25 continue it) | 」 / ” added at the end of 23 |
| 16, 17 | i | minor | `i` closed Mencius' speech at the end of 17, but `t` and `l` close it at the end of 16 | ” moved to the end of 16 |
| 27 | i | minor | `i` opened Mencius' words and never closed them (`t` and `l` close at the end of 27) | ” added |
| 4 | n | minor | "Zhao Qi, quoted by Zhu Xi" included "a custom of the time, thought lucky", which is in Zhao Qi's own comment (時俗所尚以爲吉祥) but not in Zhu Xi's quotation | the quotation trimmed to what Zhu Xi gives, and the rest given as Zhao Qi's own comment, with the Chinese |
| 9 | n | minor | "Zhao Qi: or the bar of a gate": Zhao Qi's first reading of 柝 is the gate bar (柝門關之木也), and he gives the watchman's clapper as another view (或曰) | "Zhao Qi takes 柝 first as the wooden bar of a gate, and gives the night watchman's clapper as another view, 或曰" |
| 15 | l, n | minor | 出諸大門之外 rendered "out of it, outside the great gate": in 諸 = 之於, 之 is the envoy | l "waved the envoy out, beyond the great gate"; n "'(sent) him out beyond the great gate': 諸 = 之於 'him to', the 之 being the envoy" |
| 16 | n | minor | Zhao Qi's 接待已 was located in "this chapter's unit 2". It is in 5B.4, and unit 16 is in 5B.6 | "his comment on 5B.4, unit 2 of this part" |
| about | — | minor | "though the lords of the day take from their people little better than robbers" states Wan Zhang's charge as fact. Mencius denies that it is real robbery (充類至義之盡) | "though Wan Zhang likens the way the lords of the day take from their people to robbery" |
| 5 | w | style | the line broke after the opening 「 of Wan Zhang's question (line 2 ended 「), and `t` had 9 lines to `l`'s 8 | break removed: 曰：「事道也。」「事道，奚獵較也？」 on one line |
| 14 | l | style | "(men) take (him) as disrespectful" fixed a subject that the note (Zhao Qi: the gentleman himself counts it disrespect) does not | "(it) is taken as disrespectful" |
| 15, 25 | l | style | the lines of `l` did not match `t` (7/8, 5/6) | re-broken at the `t` breaks |

Counts: major 0, minor 11, style 3 (14 rows; 15 edits).

## Checked and kept (findings refused or confirmed)
- **Drafter's doubts settled.** 獵較 **liè jué**: kept. Zhu Xi's 較音角 points to jué (較 = 角 'to contend', as in 角逐). That is
  a distinct word from jiào 'to compare', the everyday reading, and the note says 獵較 is unclear (未詳). 使者 **shǐ**: kept
  as the modern reading. Zhu Xi's 使去聲 (shì 'envoy') is given in the note, as the house does with 養. **The ○ before unit
  23**: the archive ignores it (FIX), Zhu Xi's count of nine chapters requires that, and the note says so. 委 wěi (烏偽反 →
  wèi), 茁 zhuó (阻刮反 → zhuā) and 底 dǐ (之履反 → zhǐ): modern readings printed, each noted.
- **Attributions**: Xu (5, 26), Yin (6, 11), Li (3, 9), Zhang (4), Zhao Qi (4) are given as "quoted by Zhu Xi". The fixes
  above settle the rest. Every Zhao Qi reading cited was checked verbatim: 際接也, 譈殺也, 烈明法, 君子謂孟子, 以漸正之, 周/賜,
  親執釜竈, 將者行也, 上位尊帝位, 下刺繆公, 都邑, 莽亦草也, 三皇/五帝/三王, 內外親族, 有德命爲三卿, 愠怒而驚懼, 三而待放.
- **Cross-references**: 3B.7 (Yang Huo's pig), 3B.10 (Chen Zhongzi), 2B.11 (Duke Mu of Lu), 3B.1 (the gamekeeper; the
  house renderings in mencius-13 are reused exactly), 2B.2 (Jing Chou), Analects 10.13 and 18.4 (house numbering checked).
- **Grammar claims**, each true of its line: 惡乎 (question word before 乎); 何以 (何 before 以); 何卿之問 (object fronted with
  之); 所 + verb; 諸 = 之於 / 之乎; 以…之招招… (noun then verb); 其…乎 'or would he'; 况乎…乎.
- **Echo checks with no change:** 5B.8 ("befriending upward", "looks into the times they lived in"), 5B.9 ("they put another
  in his place"), 5B.7 義路也禮門也 — all differ from the familiar wording.
- **Never bowdlerized**: "keeps me as he keeps his dogs and horses" is kept.

## Owner decisions
1. 獵較 liè jué (Zhu Xi's 音角), not jiào.
2. 使者 shǐ printed against Zhu Xi's 使去聲, noted.

## Glossary notes (for the glosser; glossary_seed.py not edited)
The drafter's lists match the build's missing keys, except for one omission:
- **誥** gào 'an announcement' (in 康誥, 3) is missing from the drafter's new-character list. The build requires it.
Additions:
- 柝: Zhao Qi's first reading 'the bar of a gate' (柝門關之木也) beside Zhu Xi's watchman's clapper.
- 譈: Zhao Qi's 'to kill' (譈殺也) beside Zhu Xi's 'to hate' (譈怨也).
- 使: shì 'envoy' (使去聲) as Zhu Xi's mark, printed shǐ.
- 較: jué (音角). Note that jiào is the everyday reading of 較 'to compare' elsewhere.
- 于 'for (the sake of)' in 殺越人于貨 (3; Zhao Qi 越于皆於也), if the entry lacks it.

## Pass 2 — glossary

Glosser wave 7 was reviewed for mencius-21 to mencius-24 together. The method and overall findings are in mencius-21/review.md, "Pass 2 — glossary". Quotations are verbatim and are the man's own words, and published prefixes are intact; the three fixes below touch only appended text. The 使 entry (shì, Zhu Xi's 使去聲, with shǐ printed) agrees with unit 15. units.py is unchanged.

| Key | Where | What was wrong | Done |
|---|---|---|---|
| 本 | 5B.5 | appended part: 本朝 "the court of one's own ruler", which goes against 立乎人之本朝 'a man's root court' in unit 11 | "'the root court', a lord's own court, where great affairs are decided (立乎人之本朝 …; Zhu Xi: 朝音潮)" |
| 矢 | 5B.7 | appended part: 矢 glossed "straight as an arrow", but unit 25 reads 矢 'an arrow' (the simile is 其直如矢) | "an arrow as the image of straightness (其直如矢 'its straightness is like an arrow's', …)" |
| 比 | 5B.4 | appended part: "(比去聲, 5B.4; …)" put Zhu Xi's mark outside his citation, and 'in unison' does not match unit 4's 'all together' | "bì 'all together, lined up' (將比今之諸侯而誅之 …, 5B.4; Zhu Xi: 比去聲, 比連也)" |

`python3 build_mencius.py mencius-NN --check` passes for NN 01..24 after the fixes.
