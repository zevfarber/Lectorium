# Review — chunhyang-008 (reviewer, 2026-12-09; 15-minute budget, NOT completed)

## Column check against the image (strip.py --rows 2)
Checked: 0015-L strips 1–4 (all columns), 0016-R strips 1–4 (all columns), 0016-L strips 1–2 (cols 1–8).
NOT checked (budget ran out): 0016-L strips 3–4, 0017-R strips 1–4, 0017-L col 1.

Established text differs from the print (text not edited; orchestrator to decide):
- 0015-L col 5: printed 도련임이 (무어시라 ᄒᆞ시던야), established 도련님이. High confidence.
- 0015-L col 8: printed 잇ᄯᆡ 도련임이 (츈향을), established 도련님이. High confidence.
- 0015-L col 12: printed 도련임 ᄃᆡ로하야, established 도련님. High confidence.
- 0016-R col 8: printed 군자호귀로다, established 군자호구로다. High confidence (ㅟ clear; 호구 in t/mt/gloss then = emendation of 好逑).
- 0016-R col 4: printed 려 할 제 (plain 하+ㄹ), established ᄒᆞᆯ 제. Moderate.
- 0016-L col 6: printed 말을 금시초문이요 (ㄹ under 으, contrast 말은 in col 5), established 말은. High confidence — open point confirmed.
- 0015-L col 6: 이러ᄂᆞᆫ이 — second syllable may be 라 (이라ᄂᆞᆫ이). Low confidence.
- 0015-L col 11: 기달일 ᄉᆡ — the syllable looks like 서 (ㅓ, no ㆍ). Low–moderate.
All other columns in the checked strips match the established text word for word.

## Pass 1
Not completed in the budget. Spot checks only: units 23 (關雎), 33 (史略 以木德王 / 쑥덕), 36, 38, 39 (목덕/목떡 pun):
mt, say and notes consistent with each other and with the pun handling (목덕 printed, 목떡 in mt where the cake is meant).
If the text is re-established per the list above, the units with 도련님 (0015-L), 호구로다 (unit 23 t/mt/n) and
말은→말을 (unit 36 t/mt/say) must be re-cut. No edits made to units.json.

## Pass 2
Not done (budget). Spot checks of gloss entries 관〻져구, 군자호구로다 (will need "printed 호귀" if the text changes),
쑥덕으로, 목덕으로, 목덕을, 목떡을, 삼ᄶᅡᆨ, 쥬싯번, 쎄: acceptable, doubtful ones are marked. No edits made to gloss.json.

## Pass 1 (completed) — second reviewer, 2026-12-09
Established text corrected first (see establish-log.md "Corrected after review"): 0015-L 도련임 ×3, 0016-R 할 제, 군자호귀로다,
0016-L 말을 금시초문, and from the unchecked strips 0017-R col 6 하로 밤 (plain ㅏ) and col 9 속은 **아**옵니다 (아 skipped).
0016-L strips 3–4, rest of 0017-R, 0017-L col 1: otherwise match. Re-pinned; packet rebuilt; tiling exact.
Unit edits (all by script):
- 4, 9, 15 · t (re-cut, 도련임) · n + note on -임 for -님 · major · done.
- 19 · t (할 제) · minor · done.
- 23 · t (군자호귀로다) · n: "printed 호귀", mt keeps 호구 (好逑) · major · done.
- 36 · t/mt/say 말을 · n: printed 말을 against 말은 in the first clause · major · done.
- 52 · t 하로 · n "하로 is 하루" · minor · done.
- 55 · t/mt/say 아옵니다 · n rewritten (humble -옵-), old "looks ㅗ" doubt dropped · major · done.
- 29 · n: 滕王閣序 opening given "in the form 南昌故郡 (many texts have 豫章)"; bride pun softened to "seems to be why" · minor · done.
- 34 · l typo Shewti → Sheti; n 攝提 = short for 攝提格 · minor · done.
Checked without change: 大學 (25: 大學之道 在明明德 在新民 在止於至善), 周易 (27: 元亨利貞), 孟子 (31–32: 孟子見梁惠王 / 叟不遠千里而來),
史略 (33–34), 赤壁賦 (46–47: 壬戌之秋 七月旣望 … 清風徐來 水波不興; 1082 right); l ↔ i consistent in these units.
Still unsure in the text (left): 0015-L col 6 이러ᄂᆞᆫ이 (이라-?), col 11 ᄉᆡ (서?), 0017-R 쥬싯번 (변?), 가믈 (감믈?), 0016-L/0017-L
{하} in {생}각{하}사 and {생}쳔{하}니 may be plain 하.

## Pass 2 — 2026-12-09
gloss.json resynced to novel-forms.json (268 entries): added 군자호귀로다 (printed 호귀 for 호구), 하로 (= 하루), 아옵니다 (알다 + humble -옵-);
dropped 도련님, ᄒᆞᆯ, 군자호구로다, ᄒᆞ로, 옵니다 (no longer in the text). Entries for the changed and the pun/doubtful forms
(관〻져구, 쑥덕으로, 목덕으로, 목떡을, 삼ᄶᅡᆨ, 쥬싯번, 쎄) re-read: acceptable, doubts marked. Not every one of the 268 entries was
re-read word by word in the budget. Quick test: "66 units ok".

## Pass 2 (gloss, completed) — 2026-12-09
All 268 gloss.json entries read against units.json (mt and n of each occurrence). Edits by script:
- 목덕을 · gloss · major · modern form was 목덕을, units mt is 목떡을 (38, 39): now 목떡을 ‘wooden rice cake’, pun on 木德, printed 목덕을 · done.
- 단〻ᄒᆞ여 · gloss · major · invented characters "(單單/堅堅?)" removed (단단하다 is native) · done.
- 아옵니다 · gloss · minor · head form 압니다 → 아옵니다 (as mt), modern 압니다 given in brackets · done.
- 쥬싯번 · gloss · minor · modern form 주싯번 (as mt) added; "not translated, doubtful" as in note 52 · done.
- 보시려 · gloss · minor · "printed 보시려" and "taken so" added (mt 보시러) · done.
- 셰기셥졔ᄒᆞ니 · gloss · minor · 섭제 ‘Shetige’ → 攝提 ‘Sheti’, short for 攝提格 (agrees with unit 34 n/l) · done.
- 누루 · gloss · minor · head was 누를, mt is 누루: now 누루, standing for 누를 (누를 황 黃) · done.
- 가믈 · gloss · minor · invented "가물다 ‘dark’" removed (가물다 is ‘to be droughty’); now 가물 as the native word of 가물 현 玄 · done.
- 불타, 졋다 · gloss · minor · brought into line with note 61 (‘burnt up’ together), doubtful kept · done.
- 하로 · gloss · minor · "printed 하로" added · done.
- ᄃᆡ · gloss · minor · "ᄃᆡ = 데" → "printed ᄃᆡ" with 둘 데 없어 · done.
Checked without change: the rest (doubtful marks on 온냐, 무어살, 이러ᄂᆞᆫ이, 글헤, 의연이, 미망이, 졍〻, 아구, 가란다, 형코, 되코,
슈불원쳘니이ᄂᆡ, 셔러ᄒᆞ고, ᄆᆞᆯ산〻〻한, 삼ᄶᅡᆨ, 떠, 쎄, 송쌀, 일리만, 하지야, 홰〻친〻 agree with the notes).
For the orchestrator: unit 61 mt 누루 while n reads 누를 황; consider mt 누를 (with "printed 누루") — not changed here (gloss pass).
