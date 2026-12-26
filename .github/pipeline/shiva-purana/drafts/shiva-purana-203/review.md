# Review — shiva-purana-203 (Śatarudra Saṃhitā 6, the birth of Nandin)

## Who did what (26 December 2026, times in UTC)
- Drafted ahead of time in a scratch folder by one helper on the strongest model (files of 23:25, notes of 23:27).
- Glossed there by a second helper, the line's glosser, a role that runs on Sonnet (by 23:33).
- Reviewed there by a third helper, in the two passes told below (record finished 23:39).
- Brought into the repository by a fourth helper, the publisher, on the strongest model, who had just published 202: claim, fresh packet, the reviewer's corrections applied with the reviewer's script, build (no KEPT line) and validation on the current main (PASS, 23:46). The fresh packet, taken after 202 was published with its reviewer's corrections, lists the same 227 missing forms; the one further entry in gloss.json, मुनी, is the shared entry that the reviewer replaced whole. The publisher read the finished English and its notes through once and changed nothing; the publisher did not compare the text with the leaves, nor the glosses with the verses, and made no review pass.
- Published after 202 and after 206 to 209, which come later, and without 187 and 198, which wait for decisions in QUESTIONS.md. No `about`: it belongs to 198.

## The review (the reviewer's own record, made in the scratch folder)
The review was made by one helper, on the strongest model, who had not drafted or glossed the part; two passes. Own translation of all 62 verses (own-translation.md) written from the established text before the draft's English, NOTES.md and the glosses were opened. Seen before it: the lines on 203 in LESSONS.md (they name the Liṅga Purāṇa parallel, the misprint in v. 20 and the glosses in doubt), the task's list of verses and glosses, and the establish-log.

**Text.** The chapter was looked through once on the leaves n0656 – n0659, on half-page strips at reading speed and not letter by letter, with the established text known: no difference. No closer crops. लक्षकोट° (v. 20), मुनिकैर् (v. 4), पञ्चवर्षे (v. 50), ऋध्येयुर् (v. 58) and the heading अथ नन्दीश्वरावतारमाह are plain on the strips.
**Forms.** A packet in a fresh scratch copy of main (cdf152d3aa, where 206 to 209 are published) after 202, as it lay drafted and glossed but UNREVIEWED (gloss.json of 23:32 UTC; somebody else was reviewing it at the same time), lists 227 missing forms, exactly the glosser's. 187, 198, 204 and 205 are left out.
**Looked up.** Liṅga Purāṇa 1.37, the end of 1.41, 1.42 and 1.43 (Sanskrit Wikisource, a typed text), to confirm only, after the own translation. No dictionary, no translation.

## Pass 1 (English and notes against the own translation; every new gloss with its grammar label, the broadenings and the known forms against the verses)
Grave: none.
Medium
- v. 4: 'he used to go to Śiva's world' for agamat: now 'he went', with 'used to go' as the other choice in the note. The note now says that munika is not the usual word, and that the parallel has no such verse. [?] stays.
- v. 14: the literal line had an 'if' that the print has not; taken out. The note now gives the verse as printed, and the parallel (1.41.61-62: 'if the Lord is gracious, your son is not hard to gain'), which the drafter had not found; the smooth line takes its 'if' from there.
- v. 24: 'who gives himself up to devotion even more' was not clear: now 'who is ruled by devotion even more than he', and the note says that 'than he' is supplied.
- v. 53: [?] put at the second line, which the smooth line only gives by its plain sense; the note now names nandīs as well.
- Gloss क्षणमिवाद्भुतम् (v. 19): kṣaṇam was called nom. sg. m.; it is acc. sg. m., of duration.
- Gloss तमगच्छं (v. 62): tam was called 'that', as if with vanam (neuter); it is 'him', the father, with pradakṣiṇīkṛtya.
- मुनी (v. 51): see below.
Light
- v. 1 note: the parallel is 1.37 and 1.41 to 1.43. v. 23 'had been doing'. v. 38 'in a moment' for 'at that moment'. v. 49 'performed' for 'had done'. v. 50 'when I was five years old', with 'in the fifth year' in the note. v. 58 note: yudhyeyuḥ, 'should fight', offered as the reviewer's guess, unconfirmed.
- Glosses reworded: मुनिकैर् (as taken, not certain), कोट (as printed 'fort' or 'crookedness'; kīṭa seems meant), पञ्चवर्षे, ऋध्येयुर्, तुदः (literal sense first), शिवावप्यखिलेश्वरौ (case added), प्रणिपत्यास्थितं (lemma pra-ni-pat).
- Broadened: सर्वाण्यपि (acc. pl. n., v. 49).
- तदुद्धर्तुमना was found right. So were the heading in the note to v. 1 (quoted and translated as the leaf has it) and the other labels of the glosser.
## Pass 2 (after a build in the scratch copy: each verse's readings beside its literal line and English; of the notes only those to vv. 4, 14, 24, 38, 49, 50, 53 and 58 were read again)
- Broadened: मुनिशार्दूल (v. 25, nominative before u-; the shared entry had only the vocative). No other change.
Built again with all corrections in a FRESH scratch copy after 202, then a second time over itself: 80 units, no KEPT line, PASS (warnings only for units without a note).
## One `__correct__`
मुनी (v. 51, 'two sages'): the shared entry reads muni, because an earlier part prints munīśvara apart. The glosser's broadening would have shown the short reading at v. 51. review-fix.py replaces the whole entry (reading 'munī (also muni)') and keeps the old sense word for word, with "__correct__": {"मुनी": []} at the TOP level of gloss.json. The script takes the old entry from forms.json as it stands then. It has cases for an absent entry and for one that reads munī; those two were not tried.
## Kept as judgements
- v. 20 kīṭa translated for the printed koṭa, [?]. v. 26 and v. 35 soma as 'with Umā'. v. 35 āsthitam with the sage. v. 38 'before the sacrifice began' as a guess, [?]. v. 41 the liṅga, as printed. v. 58 'have power over me', [?]. vv. 25, 40, 59 by the word meant, as the notes say.
## Not checked
- From general knowledge: the Fathers and their offerings (v. 3), Indra's hundred sacrifices (v. 6), a year of the gods as 360 (v. 19), the ploughed altar ground (v. 37), Sītā (v. 38), the clouds and Kinnaras (v. 39), the birth rite (v. 49), the limbs of the Veda (v. 50), Mitra and Varuṇa (v. 51); the senses of koṭa (v. 20).
