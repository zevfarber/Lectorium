# koshchey-bezsmertnoy-v7-3: review in scratch, 30 Dec 2026, 22:12–22:16Z
One helper (the reviewer), other than the drafter. Not claimed, not published.

Done
- Own translation of the whole part first (own.txt), before the draft's English was opened. kb-names.txt (names and set phrases) had been read before it.
- Page images: pp. 80–84 (PDF 462–466) read once at 220 dpi beside source/; «вида̀ть», «Иванъ-царевича», «начала̀», «о́земь» looked at again at 600 dpi. No difference from the established text found.
- Pass 1: Russian against l, l against i, every note, the overrides, the new glosses and broadenings.
- Pass 2, after the corrections: l against i in all 80 units again, the modern text, and the existing glossary entry of every word of three letters or more against its use here (one- and two-letter words not looked through).
- post.py on origin/main 1e2a8681d8 with the pre-drafts of -1 and -2 laid under as they lay at 22:15–22:16Z: build done, validator PASS, 80 units, 950 words, no WARN; 61 new forms, 7 broadenings, 4 overrides.

Corrected
- Serious (1): the override for «(в)стрѣчай» was keyed "(в)стрѣчай", which no token matches, so the modern line had «(в)стречай»; now "в)стрѣчай" → встречай.
- Middling (2): unit 47 косолапой is "club-foot" (house word), was "bandy-legged"; glossary «пазухи» broadened with the gen. sg. used in unit 64.
- Small (8 units): 15 l doubled "he"; 18 note (only the nominative was meant); 24 i "It's from you that the smell comes"; 27 note now marked as a guess; 37 l singular; 41 note, clumsy last clause; 65 l comma that the print lacks; 67 i "more and more often" for чаще.
- Two empty broadening entries (мишка, тынъ) taken out of data.py.

Kept
- l "dear-father" for батюшка (units 69, 72, 76). -1 has the same now (looked at after 22:16Z).
- «Иванъ-царевича вида̀ть» (16) as printed, with its note.
- The voice line of unit 72 keeps a stray "(" («(встречай»), as in other tales with an opening bracket; the builder is not changed. To be named in QUESTIONS.md.

Looked up
- Dahl (gufo.me): костка, кокора, воронко (name for a black horse), щан, чан, отсыпать, сбывать, сырком, нять, прокорм. Stress shown there or in the Academy dictionary: гова́ривать, о́земь, отсе́ль, коко́ра.
Not confirmed
- The stress of грязяхъ (both given), щаны, тыну, воронко, отсыпалъ, ко́ска/ко́стка in the oblique, вязучихъ, прокормъ, девятисуточной and the other new glosses: from general knowledge (the dictionary pages came without usable marks, or were missing).
- «по сихъ поръ» = "by now" is a reading from the context.

Before publishing: run post.py <tree> again after -1 and -2 (they were still being changed); do NOT run mk.py. units.json and data.py agree.

## Publishing (a third helper, neither drafter nor reviewer)
30 Dec 2026, 22:20-22:22 UTC. The statements above ("not claimed, not published", "before publishing") describe the state at the end of the scratch review.
- The glossary additions were made again on main with -1 and -2 published: 61 new keys, 7 broadened, 4 overrides, the same figures as in the scratch run. Two words (начала̀, девятисуточной) were already in the glossary with the same sense and stay as they were.
- The idiomatic English and the notes of all 80 units were read through once beside the Russian, for plain errors: none found, nothing changed. This was not a third review pass: the page images were not opened, and the literal line and the new glosses were not read again; the 7 broadened entries were looked at.
- Build done; validator: "PASS koshchey-bezsmertnoy-v7-3: 80 units, 950 words", no WARN.
