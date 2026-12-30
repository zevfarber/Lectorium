# Review: koshchey-bezsmertnoy-v7-1 (Part VII no. 6, first of three parts), in scratch
30 Dec 2026, 22:12 to 22:17 UTC, by one helper who did not draft it. Not claimed, not committed, not published.

## TO DO WHEN PUBLISHING: the source file, footnote 1
In `source/koshchey-bezsmertnoy-v7-1.txt` the line `@footnote 1 БЕЗСМЕРТНОЙ | …` must read exactly:

    @footnote 1 КОЩЕЙ БЕЗСМЕРТНОЙ | См. вып. II, № 24 и вып. VIII, № 5.

Why it is right, and not only convenient: on p. 72 the mark ¹) stands after the whole title «КОЩЕЙ БЕЗСМЕРТНОЙ ¹).», and koshchey-bezsmertnoy-v8-1 and poydi-tuda-ne-znayu-kuda-a-1 have the whole title as headword of such a note. (koshchey-bezsmertnoy-v2-1 has «Безсмертной» alone, not the whole title.) conventions.md only says "word as in the text"; this title does not occur in the text of part 1. The headword is our pointer; the note's own words stay as printed, and no letter of the tale changes.
**sha256 in parts.json: NOT to be renewed.** It covers the tale's text blocks only. Computed before and after the change: a99e753b897d2bde32a55c75897d4dc7faf6f46c9d4a1a4269aada432b69f045 both times, the value in parts.json.
With the old line the validator says FAIL footnote 1 (seen); with the new line PASS. The change was made in a scratch copy only.

## What was done
- Pages 72-76 (PDF 454-458) looked at as half-pages at 300 dpi beside the source text, by eye, with the three footnotes: no difference found. No enlargements were made; the settler's specks (over «понесъ», p. 74, and «бѣлѐнько», p. 75) are taken as specks here too.
- Own translation from the Russian before the draft's units were opened (partly in shortened form, repeated formulas once). kb-names.txt had been read before it, so the names and set phrases were known.
- Two passes, each over all 87 units, every note, all 49 new glosses, the 3 broadenings and the overrides: the first against the Russian and the draft, the second over everything as corrected.
- The entries already in the glossary for the words of this part were read once, long ones only in their first part (about 170 to 330 characters).
- `t` is unchanged in all 87 units (checked by script).

## Corrections: 32 lines in units.json (14 literal, 15 idiomatic, 3 notes), 3 glosses, 1 override
- Meaning: the literal had lost the negation in 3, 9, 14 (не могутъ) and 27 (не сказалъ). 30: both halves of the answer («сколько волею, а вдвое неволею»). 40: добромъ словѣ is "kind word", not "counsel". 69, 87: отвѣтчики are "answerers", as in the names file; "answer for her" would mean something else. 75: "worthy of", not "worth". 85: "I don’t know that myself".
- Literal: батюшка "dear-father" (18, 31, 37, 53, 66, 83), as in part 3 and in v2 and v8; kb-names.txt gave no literal for it and now does. 39: the futures shown as futures. 35, 56, 71: word order and -ка.
- Style: 3 (same words as 9), 34, 37, 47, 59, 73, and "decade" in 55, 67, 86.
- Notes: 32 (учливый stands under учить in Dahl, opposed to the untaught lout; the old wording drew учтиво in too), 39, 76.
- Gloss поконецъ: Dahl writes «по конец века» apart. Glosses шелково̀й-недержалой and срядился (broadening): a working remark and an unconfirmed "(Dahl)" taken out. Override added: далекимъ-далеко → далёким-далеко.
- Looked up in Dahl (gufo.me): тожно (the note's four regions are right), учливый, ненаглядный, сулить, коротать, настигать, конец, век.

## Build
Scratch tree of origin/main 1e2a8681d8, footnote line changed as above, this part alone: `PASS koshchey-bezsmertnoy-v7-1: 87 units, 974 words`, no WARN; 49 new glossary entries, 3 broadened, 5 overrides. This is the run on the final files. Run post.py <worktree> again on the main of the hour. Do NOT run mk.py (data.py does agree with units.json).

## For QUESTIONS.md
- «(в)стрѣтилъ» (23) leaves a stray "(" in `say` and `tr`, as «(и)спортилъ» did; «тя̀ (тебя)» (43) puts both words into `say`, so a voice would say both. Build and checks not changed.
- Not confirmed: the stress of поконецъ, недержалый, расфукаться, and срядиться ‘get ready’ in Dahl (the articles opened did not show it). The purpose of the horse’s shoves (43) is a guess, and the note says "seem".

## Publishing (a third helper, neither drafter nor reviewer)
30 Dec 2026, 22:20-22:22 UTC. The statements above ("not claimed, not published", "to do when publishing") describe the state at the end of the scratch review.
- Done as asked above: the headword of @footnote 1 in the source file is now «КОЩЕЙ БЕЗСМЕРТНОЙ». The note's own words and the tale's text are unchanged; source_sha computed afterwards is a99e753b…, the value in parts.json, which was not changed.
- The glossary additions were made again on the main of the hour (49 new keys, 3 broadened, 5 overrides).
- The idiomatic English and the notes of all 87 units were read through once beside the Russian, for plain errors: none found, nothing changed. This was not a third review pass: the page images were not opened, the literal line was looked at in units 1-65 only, and the glosses were not read again.
- Build done; validator: "PASS koshchey-bezsmertnoy-v7-1: 87 units, 974 words", no WARN.
