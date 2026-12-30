# Review of the pre-draft of koshchey-bezsmertnoy-v7-2 (VII no. 6, second part), in scratch

30 Dec 2026, 22:12-22:16 UTC. The pre-draft was made by one helper in one pass, without the page images. This review was made by a second helper, in two passes, in scratch. Not claimed, not published.

**Print.** pp. 76-80 (PDF 458-462) read on half-pages at 300 dpi, from «На другой день» to «въ свое государство.», with footnote 1, and compared with source/koshchey-bezsmertnoy-v7-2.txt: no difference found. No enlargements at higher resolution were made; the doubtful specks named in the head of the source file were left as settled there. The `t` of all 89 units is unchanged; the tale's cut was rechecked by mk.py.

**Own translation first** (own-reviewer.txt), before the draft's English was opened. The names file kb-names.txt, which holds some phrases of the draft, had been read before it.

**First pass**, every unit, note, new gloss, broadening and override. Changed:
- `l`: 12 («запоздала» was put as a present), 29, 80 (a doubled "they").
- `i`: 1 (house wording of the whistle), 19 ("filled a vat", not "poured out a vat"), 38 and 69 ("with whatever comes to hand").
- Notes: 11 (Afanasyev's Могуль-птица added), 19 (на- stands four times, not three, and does not always mean ‘a great quantity’), 20 (a forecast of the last part taken out), 27 (the singular икра́ is also ‘calf’, so the contrast is with икры́), 42 and 74 (rank and marriage were stated as fact; softened), 73.
- Glosses: ѝкры (same mistake as note 27), щ(ч)анъ; «бѣдно» "regional" for "northern", which was not confirmed.
- Override added: щ(ч)анъ → чан, by the rule for bracketed letters in conventions.md; the modern line had "щ(ч)ан". post.py now checks overrides against the printed token, so that a bracketed one is accepted.

**Second pass**, all units, notes and the glosses new here, read again: `l` 31 (давеча), `i` 16, note 73 (it had said she "took no notice", which the tale does not say), gloss пальчика ("small finger").
The glossary entries already in the shared file were read once, against their use here; none needed a further broadening.

**Refused:** "to stretch his legs" (29), "through them" (49, 63, 78) and "so thick that" (3) kept: the English needs them.

**Looked up in Dahl by the reviewer:** зобня/зобенька, рундукъ, сороковка, чанъ, спихивать (confirm the notes); бедный (the sense ‘hurtful’ was not found in the passages looked at; it rests on Afanasyev's footnote). Могуль-птица in Afanasyev's notes (Part VIII) was read in the OCR text only, not on the page image.

**Still guesses, and marked so:** зобенка as a taunt; the origin and the stress of Моголь-птица; the stress of зобенка. Not found in a dictionary by the drafter: сбудить, скричать, сосвистать, вязучій.

батюшка does not occur in this part.

**Build and validator** in a scratch copy of origin/main 1e2a8681d8, with the glossary and overrides of -1 as they lay at 22:15 (the unreviewed pre-draft) under it: PASS, 89 units, 998 words, no warnings; 62 new forms, 7 broadenings, 3 overrides. post.py must be run again after -1 is published.

## Publishing (a third helper, neither drafter nor reviewer)
30 Dec 2026, 22:20-22:25 UTC. The statements above ("not claimed, not published") describe the state at the end of the scratch review.
- The glossary additions were made again on main with -1 published: 62 new keys, 7 broadened, 3 overrides, the same figures as in the scratch run.
- The idiomatic English and the notes of all 89 units were read through once beside the Russian, for plain errors: none found, nothing changed. This was not a third review pass: the page images were not opened, and the literal line and the new glosses were not read again; the 7 broadened entries were looked at.
- Build done; validator: "PASS koshchey-bezsmertnoy-v7-2: 89 units, 998 words", no WARN.
