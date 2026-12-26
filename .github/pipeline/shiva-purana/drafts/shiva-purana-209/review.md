# Review — shiva-purana-209 (Śatarudra Saṃhitā 12, the descent of the Śarabha, second part)

## Who did what (26 December 2026, times in UTC)
- Drafted ahead of time in a scratch folder by one helper on the strongest model (files of 22:34 to 22:42).
- Glossed there by a second helper, the line's glosser, a role that runs on Sonnet (by 22:54).
- Reviewed there by a third helper, in the two passes told below (record finished 23:14).
- Brought into the repository by a fourth helper, the publisher, on the strongest model, who had just reviewed and published 206: claim, fresh packet, the reviewer's corrections applied with the reviewer's script, build (no KEPT line) and validation on the current main (PASS, 23:24). The fresh packet, taken after 206 was reviewed and published and 207 and 208 published, lists the same 164 missing forms; यान्तं is not among them, as the reviewer foresaw, and its shared entry now reads 'yāntam (also āyāntam)' with both senses. The publisher read the finished English and its notes through once and changed nothing; the publisher did not compare the text with the leaves, nor the glosses with the verses, and made no review pass.
- Published before 202 to 205, which come later, and without 187 and 198, which wait for decisions in QUESTIONS.md. No `about`: it belongs to 198.

## The review (the reviewer's own record, made in the scratch folder)
The review was made by one helper, on the strongest model, who had not drafted or glossed the part; two passes. Own translation of all 47 verses (own-translation.md) written from the established text before the draft's English, NOTES.md and the glosses were opened. Seen before it: the lines on 209 in LESSONS.md, the task's list of verses and glosses, and the establish-log.

**Text.** The chapter was looked through once on the leaves n0674 – n0676, on half-page strips at reading speed and not letter by letter, with the established text known: no difference. No closer crops. निनदन्ननु, विवेशानन्त, सुरादानैर् are plain on the strips.
**Forms.** A packet in a fresh scratch copy of main (d34b65a6ac, where 201 is the last published) after 206, as it lay drafted and glossed but UNREVIEWED, and 207 and 208 as reviewed (208's files of 23:12:11 UTC), lists 164 missing forms, exactly the glosser's. 187, 198 and 202-205 are left out.
**Looked up.** Liṅga Purāṇa 1.96.60-128 (Sanskrit Wikisource, a typed text), to confirm only, after the own translation. Parts 206 and 208 (our established text) for यान्तं and for Śiva's command (208 v. 14). No dictionary, no translation.

## Pass 1 (English and notes against the own translation; every new gloss with its grammar label, the broadenings and the known forms against the verses)
Grave: none.
Medium
- v. 6: the first line is now taken as the last of the denials of vv. 4-5 ('Nor was that great splendour the sky'), and 'within it' is 'within'; the note says what is taken how. [?] stays.
- v. 16 note: said that in the Liṅga Purāṇa Hara carries Hari off, and no more. There 'the bull' is Śiva and the line runs on into the next (the gods follow him); only in our print must it be Hari. [?] stays.
- v. 23 note: said that Nandīśvara is named again without need before v. 34 too. False: Śiva has spoken in vv. 31-33. Struck out.
- v. 27 सुरादानैर्: taken as 'O god, with gifts', but ādāna is 'taking'. Now surān dānaiḥ, 'us gods, with gifts', is translated and offered in the note as probable; the text stays as printed, [?] stays. The typed Liṅga Purāṇa has the same letters. Gloss made new.
- v. 38: 'or hears it' for ca eva: now 'and whoever hears it'.
Light
- New notes: v. 5 (maheśvaram for māheśvaram), v. 20 (ajñā iyaṃ), v. 33 (siddhikārin; literal line 'workers', not 'seekers'), v. 45 (no main clause). v. 4 note: saumya is also 'of the moon'. v. 22 note: 'took' and 'made it his own' are supplied; it seems to answer the command of 208 v. 14.
- v. 15 English smoother; v. 43 literal tu is 'but'.
- Glosses reworded: महेश्वरम् (v. 5; 'the great Lord's', nom. sg. n.), व्यक्तान्तश्च (not certain), खद्योतविभ्रमम् (neuter, with dhāma), सर्वस्वविग्रहम्, सिद्धिकारिभिः.
- Broadened: नन्दीश्वर (vocative, v. 1), दुर्धर्षं (nom. n., v. 3). Six of the glosser's seven kept; the seventh is यान्तं, next heading.
All other grammar labels of the glosser were found right.
## Pass 2 (after a build in the scratch copy: each verse's readings beside its literal line, English and note)
No further change to text or glosses. (The listing left out v. 10, which has only two printed words; it was read in the draft and the glosses in pass 1.)
Built again with all corrections in a FRESH scratch copy after 206, 207, 208, then a second time over itself: 55 units, no KEPT line, PASS (warnings only for units without a note).
## One `__correct__`
यान्तं (v. 17, 'going'): the entry that 206 makes reads āyāntam, 'coming', because 206 v. 6 prints the ā with the word before. A broadening keeps the READING, so v. 17 would have shown āyāntam. review-fix.py replaces the whole entry (reading 'yāntam (also āyāntam)') and keeps the old sense word for word, with top-level "__correct__": {"यान्तं": []}. In the first try the old sense had 'also ' put before it, and the build refused ('would lose'): a sense must stand between ' · ' marks exactly as it was. The script takes the old entry from forms.json as it stands then, and has cases for an absent entry and for one that reads yāntam; those two were not tried.
## Kept as judgements
- v. 2 निनदन्ननु as ninadan anu ('then'); ninadan nanu ('indeed') gives the same letters, and the gloss names both. v. 4 as printed, golden and gentle, though na tad for tad vai would fit better (note). v. 15 abhayāt. v. 19 aṣṭaśata as 108. v. 22 as a guess, [?]. v. 44 nṛsiṃha as 'men and lions'. v. 46 'as a vow'.
- तद्वक्त्रं and हर: the shared entries name another form first; the sense wanted here is among their senses.
## Not checked
- From general knowledge: the Śarabha as a fabled beast (v. 8), the poison and Śiva's throat (v. 9), the Kṛtyā (v. 10), the eight forms (v. 27), Virāj and sat, cit, ānanda (v. 29), Kaṭha Upaniṣad 4.15 (v. 31). The nine kinds of devotion (v. 42, Satī 23): the reviewer saw only that part 103 v. 15 names them as nine.
