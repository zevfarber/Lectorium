# mencius-26 (6A.7–9) — review

Reviewer pass. Two passes were made over all 15 units and about.txt, checked against Zhu Xi (KR1h0015_015.txt, lines 79–176) and
Zhao Qi (KR1h0002_011.txt, lines 117–186). The difflib collation was redone. The only non-graphic difference is 至於心 / 於心 (7),
and it is noted. No modern translation was opened. Ox Mountain (6A.8), 6A.7 (理義之悦我心) and 6A.9 (one day's sun, ten days'
cold; Yi Qiu) were checked against memory of the familiar English versions. The Han characters of `w` and `pas` are unchanged.

`python3 build_mencius.py mencius-26 --check`: every non-glossary gate passes (15 units, 3 passages, 668 tap-units). Only
glossary keys are missing. There are no emendations in this part.

## Changes (unit · field · severity · what · done)
| unit | field | sev | what | done |
|---|---|---|---|---|
| 8 | n | minor | "Zhu Xi: a mountain south-east of the Qi capital" and "outside the capital of a great state": Zhu Xi says 齊之東南山也 and 今為大國之郊, with no capital. | "a mountain in the south-east of Qi (齊之東南山也), near the capital" and "it now lies on the outskirts of a great state … (今為大國之郊伐之者衆)" |
| 9 | n | minor | Zhao Qi's reading of 幾希, which goes against Zhu Xi's, was not given: 幾豈也豈希言不逺也 'how is it slight? — it is not far'. | Added after Zhu Xi's 不多也. |
| 10 | i | minor | "with the right nourishment there is nothing that will not grow, and without it there is nothing that will not waste away" echoes the familiar English closely. | "give a thing what feeds it, and there is nothing that will not grow; take that from it, and …" |
| 14 (and header) | n | minor | 射食亦反 "gives yì". The initial of 食 is sh-, not y-, so the fanqie gives an entering-tone shí. | "an entering-tone reading that would give shí; the modern reading is printed" |
| 8 | i | style | "But is that the nature of a mountain?" is the familiar closing question. | "Is bareness, then, what a mountain is by nature?" |
| 2 | n | style | "Zhao Qi: 故舉相似也" quoted Zhao's restatement of the text, not his comment. | Zhao's own words 蓋體類與人同故舉相似也, translated. |

Counts: major 0, minor 4, style 2.

## Checked and kept
- **Readings**: 種 zhǒng (播種; stated), 暴 pù (步卜反), 見 xiàn (見音現, 13), 易 yì (易去聲), 姣 jiǎo (古卯反), 蘖 niè (五割反 → è;
  modern printed, noted), 繳 zhuó (音灼), 為 wèi in 為是 (Zhu Xi's mark), 與 yú in 弗若與 and 惟心之謂與, 鄉 xiāng (11; Zhao Qi
  鄉猶里, 'home').
- **Grammar claims**, each true of its line: 口之於味 (topic + 於); 所同然 (然 = 可, Zhu Xi); 惟心之謂與 and 惟弈秋之為聽 (object
  fronted with 之); 如…何; 豈無…哉; 或 = 惑.
- **Attributions**: Master Cheng (7 ×2, 11, 14), Fan (14), Zhu Xi's teacher (11, 愚聞之師曰). Every Zhao Qi item was checked: 賴善暴惡也,
  凡人之子弟, 飢寒之阨, 人事雨澤有不足, 古賢者也 (Longzi), 皆以易牙爲知味, 不見子都, 心所同耆者義理也, 無草木之貌, 存在也,
  梏亂之使亡失, 鄉猶里以喻居也, 或怪也 and the King of Qi, 佞諂順意者, 弈博也或曰圍棊, 故齊王之不智亦若是.
- **Quotation**: Mencius' speeches run unquoted past Zhu Xi's comments. The words quoted inside them (Longzi, the saying,
  Confucius, 曰非然也) take 『』 / ‘ ’. Marks balance, and the line counts of `t` and `l` agree in every unit.
- **Echo checks with no change:** "The sage and I are of one kind" (forced by 聖人與我同類者), "Grasp it and you keep it…" (11),
  "Even the easiest thing in the world to grow…" (13), "Is that because he is less clever?" (14).
- **about.txt**: accurate ("near the capital of Qi" is true of the place and is not given as Zhu Xi's).

## Glossary notes (for the glosser)
The drafter's lists stand. Additions:
- 幾希: Zhao Qi's reverse reading 幾豈也, 'how is it slight — it is not far' (6A.8), beside Zhu Xi's 不多也.
- 梏: Zhao Qi 梏亂之 'to throw into disorder', beside Zhu Xi's 梏械也.
- 射: wherever the glossary cites Zhu Xi's 食亦反, do not say it gives yì.
- 舉 'all' (6A.7; Zhao Qi 故舉相似也).

## Pass 2 — glossary

Glosser wave 8 was reviewed for mencius-25 to mencius-28 together. The method and overall findings are in mencius-25/review.md, "Pass 2 — glossary". The published prefixes are intact, and the fixes touch only appended or unpublished text. The notes asked for here (幾希 幾豈也, 梏 梏亂, 射 not yì, 舉 'all') are all in the entries. units.py is unchanged.

| Key | Where | What was wrong | Done |
|---|---|---|---|
| 若 | 6A.9 / 6A.12 | appended part: Zhao Qi's 故齊王之不智亦若是 (6A.9, 'is like this') was cited beside 6A.12 for 'to equal' | dropped; the senses and citations stand |
| 牙 | 6A.9 | Zhao Qi's 萬物何由得有萌牙生也 read as if it came from 6A.7 | "Zhao Qi at 6A.9: …" |
| 萌 | 6A.8 | Zhu Xi's 萌芽也 (6A.8) was placed after the 6A.9 example | moved after the 6A.8 example |
| 豢 | 6A.7 / 4B.3 | "(豢養 'to rear', 4B.3)" looked like Mencius' text, but the phrase is Kong's (孔氏) words in Zhu Xi's comment, with no label | "(豢養之恩 'the kindness of rearing'; Kong (孔氏), quoted by Zhu Xi at 4B.3: 然猶有豢養之恩焉)" |

`python3 build_mencius.py mencius-NN --check` passes for NN 01..28 after the fixes.
