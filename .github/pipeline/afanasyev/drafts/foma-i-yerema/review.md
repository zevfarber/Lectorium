# Review: foma-i-yerema (adversarial, two passes, 2026-12-09)

Edits made by script (`/tmp/rv-vf/edit.py`, `edit2.py`); `t` untouched (checked against the draft copy).

## Open question for the owner (QUESTIONS-style; mt-overrides.json not edited)
- **Major (mt, cannot fix per tale).** Unit 2 «со высокія горы»: высокія is the old **genitive singular** feminine (‘from the high hill’), but the global override «высокія» → «высокие» (right for kot-petukh-i-lisa «за высокія горы», acc. pl.) makes the modern-spelling line read «со высокие горы», a plural that is wrong here; the `tr` line follows it. The spelling-only modern form is «высокия» (the rules alone give it: і→и), as modern editions of byliny print it. There is no per-tale override in the build. Decided meanwhile: left as is, the note (correct) explains the genitive. Fix options: per-tale overrides in `afa_lib.modern`, or drop the global key and give kot-petukh-i-lisa a different form.

## Pass 1

### Changed
- **Moderate (uncertain gloss).** Unit 6 `n`: "ботня̀ … is a northern dialect word for a small boat" stated more than is known. Now hedged: "a rare dialect word, apparently for a small boat (compare ботъ, ботникъ …); ‘skiff’ is a guess from the context". `l`/`i` "skiff" kept.
- **Minor.** Unit 5 `n` on «п(л)ывутъ»: now says the л is a letter supplied in brackets, probably to the word as taken down (пывутъ), read плывутъ; modern line and voice read плывут.
- **Minor.** Unit 4 `n`: побѣго́шковъ is a genitive plural; the singular (побѣгошекъ) is a reconstruction, now marked "probably".
- **Minor.** Unit 8 `n`: Kharitonov also signs the last variant of Теремъ мухи (no. 31); added.

### Checked, no change
- Verse: every unit keeps its line count in `l` and `i` (3, 5, 4, 2, 2, 6, 6, 7 lines); the 27-dot line kept in all three.
- Russian → `l` word by word: instrumental of respect (волосомъ, умомъ), за- inceptives (запѣлъ, заговорилъ), до-/пере- (не докинулъ / перекинулъ), imperfective try vs perfective result (тонули / потонуть, давили / задавить), genitive after три (чорта), short song adjective красну. `l` ↔ `i` agree.
- Footnotes: fn 1 (on the title) in unit 0 with the «Пыпена» misprint given in brackets; fn 2 (набоевъ) in unit 6; both named as Afanasyev's.
- mt additions: желтому→жёлтому, бѣлешенька→белёшенька, чорта→чёрта, п(л)ывутъ→плывут: spelling only and right. «п(л)ывутъ» is one token (WORD_RE joins across brackets); dropping the brackets in the modern line follows the house precedent (очуд(т)ился→очутился, пре(я)сть→прясть) and gives the word the bracket asks to be read.
- Song checked for echoes of a published English version: the renderings stay close to the Russian line by line ("beards just like beards", "threw short … threw over", "kept drowning, and could not drown"); no distinctive known phrasing found. No published version opened or recalled.
- Nothing bowdlerized (the devils, the priests, the beaten gelding kept).

### Refused
- Unit 3 `i` "and both came back together" for «оба вмѣстѣ соходились»: "back" is implied by their running to two different woods; kept.
- Unit 6 `i` "a fine red salmon" adds "fine" for красну; the note explains ‘red fish’ as the noble fish, and "red salmon" alone reads as a species; kept.
- titleEn keeps the print's order (Foma first) and Yeryoma (Ерёма of the song); right.

## Pass 2
Re-read all nine units and every changed field; one follow-up (unit 5 note hedged "probably"). No further findings.

## Pass 2 — glossary
Checked all 70 new entries and 5 broadens against every occurrence in the four tales of this batch; merge simulated 1→4 (volk, volk-duren, gorshenya, foma-i-yerema) onto the published glossary (no redefinition, broadens chain, every token covered, all ≤260). Edited by script (backup /tmp/gc7/foma-i-yerema.gloss.json):
- горы broaden dropped: volk-duren builds first and broadens горы with the gen. sg.; this tale’s «со высокія горы» is the same gen. sg., so it is covered and a second broaden would not chain. высокія gen. sg. broaden kept (right).
- Lemmas/stress: однаки → одна́кий (dialect = одина́ковый; short pl. одна́ки); равны → short pl. равны́; ельникъ → е́льник; косарь → коса́рь; бѣлешенька → белёшенький (lemma and the said ё now agree); сёможку → lemma сёможка (fond form of сёмга); зайковъ → за́яц, with за́йко as the fond folk form (gen. pl. за́йков: за́йка would give за́ек); песку: "dat. in -у" was misleading (every dat. is -у), now dat. sg. песку́; валитъ adds modern ва́лит.
- набоевъ (набо́й, board nailed along a boat’s side, per Afanasyev’s footnote), ботня̀/ботню̀ (hedged), че́резъ, поло̀жили, безо, побѣго́шковъ: right, kept.
- Published по, себѣ: the uses here (по крутому бережку, себѣ рыбу промышлять) are covered.
