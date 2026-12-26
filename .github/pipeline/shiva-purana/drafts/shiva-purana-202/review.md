# Review — shiva-purana-202 (Śatarudra Saṃhitā 5, the nineteen later descents)

## Who did what (26 December 2026, times in UTC)
- Drafted ahead of time in a scratch folder by one helper on the strongest model (files of 23:25, notes of 23:27).
- Glossed there by a second helper, the line's glosser, a role that runs on Sonnet (by 23:32).
- Reviewed there by a third helper, in the two passes told below (record finished 23:41).
- Brought into the repository by a fourth helper, the publisher, on the strongest model: claim, fresh packet, the reviewer's corrections applied with the reviewer's script, build (no KEPT line) and validation on the current main (PASS, 23:44). The fresh packet lists the same 219 missing forms; the two further entries in gloss.json, लम्बोदरश्च and गर्गश्च, are the shared entries that the reviewer replaced whole, and in the shared glossary they now show the new senses under the names. The publisher read the finished English and its notes through once and changed nothing; the publisher did not compare the text with the leaves, nor the glosses with the verses, and made no review pass.
- Published after 206 to 209, which come later, and without 187 and 198, which wait for decisions in QUESTIONS.md. The note to the colophon counts the five forms of chapter 1, which is 198 and not published. No `about`: it belongs to 198.

## The review (the reviewer's own record, made in the scratch folder)
The review was made by one helper, on the strongest model, who had not drafted or glossed the part; two passes. Own translation of all 59 verses (own-translation.md) written from the established text before the draft's English, NOTES.md and the glosses were opened. Seen before it: the lines on 202 in LESSONS.md, the task's list of verses and glosses, and the establish-log.

**Text.** The chapter was looked through once on the leaves n0653 – n0656, on half-page strips at reading speed and not letter by letter, with the established text known: no difference. Closer crop of v. 11 only: the first cluster of श्नविष्कटः has the knob that the श्र of श्रवणो beside it has not; it stays NOT CERTAIN, as the note says. The printer's line इति द्विचत्वारिंशावताराः ॥ ४२ ॥ is there after the colophon.
**Forms.** A packet in a fresh scratch copy of main (1f94cb497b, where 206 to 209 are published) lists 219 missing forms, exactly the glosser's. 187, 198 and 203-205 are left out.
**Looked up.** Liṅga Purāṇa 1.24.44-150 (Sanskrit Wikisource, a typed text), to confirm only, after pass 1; it bears out the readings quoted from it in the notes. Part 201 for chapter 4. No dictionary, no translation.

## Pass 1 (English and notes against the own translation; every new gloss with its grammar label, the broadenings and the known forms against the verses)
Grave: none.
Medium
- v. 7 note: said that 'great sage' does not suit Brahmā. But Śiva calls him 'good sage' in 201 v. 37. Now taken as probably said to Brahmā.
- v. 47 note and gloss: the nasal mark was said to be set one letter too late. It stands over the joined letter lla, whose first l it belongs to; not a misprint. Reworded.
- v. 58: the English made Brahman the mark of the masses of the Veda; it is the mark of the ordering. [?] stays.
- लम्बोदरश्च, गर्गश्च: see the next heading but one.
- माहेश्वरं (v. 50, with yogam) was known only as neuter: broadened, acc. sg. m.
Light
- v. 2: [?] added to 'as many as the Vedas'. v. 16 note: 'four' is said to be taken so, because four names follow.
- Notes: v. 6 (the coat as a coat), v. 25 (vyāsa for vyāso), v. 46 ('makes it live' struck out: not in the text), v. 51 (suvratāḥ as an address), v. 53 (new: the lost ḥ), v. 57 (which Kṛṣṇa: 'probably'), colophon (the count stands on the colophon's own line, not on a line of its own; iti is 'thus').
- 'yogi' for 'yogin' in the smooth English, as in 201.
- Glosses: एकादशे, अष्टाविंशे (neuter, with dvāpare), शिवक्षेत्रं (nom. or acc.), मुण्डीश्वरः (reading muṇḍi-), द्वापरेद्वापरे (case label), हेमकंचुकमासाद्य ('golden coat', not certain), श्रुतिसंमिताः (both senses).
- Broadenings reworded: सर्वज्ञः ('a son's name', not a pupil's), व्यास (lost before ṛ- is regular in v. 20; only v. 25 is odd).
All other grammar labels of the glosser were found right; वंश is rightly the locative vaṃśe, -e → -a before ā-.
## Pass 2 (after a build in the scratch copy: each verse's readings beside its literal line, English and note)
- v. 13 note: the Liṅga Purāṇa calls the weapon 'the highest Lord's', which bears out the supplied 'my'. v. 7 note: 'probably' put in. No other change.
Built again with all corrections in a FRESH scratch copy, then a second time over itself: 61 units, no KEPT line, PASS (warnings only for units without a note). After the build before that, 140, 159, 201 and 209 still validated: PASS.
## Two `__correct__`
A broadening hangs on the LAST member of an entry. For लम्बोदरश्च and गर्गश्च that is ca, so the glosser's 'also Lambodara …' would have stood under 'and', as 201's 'also Garga, a pupil of Ṛṣabha' does on main now. review-fix.py replaces both entries whole, puts these senses under the name, adds 'a son of Śiva's descent' and 'a pupil of Lakulin', and keeps every old sense word for word between ' · ' marks: top-level "__correct__": {"लम्बोदरश्च": [], "गर्गश्च": []}. It takes the old entries from forms.json as they stand then.
## Kept as judgements
- Guesses marked [?]: vv. 2, 6 (two), 8, 19, 58. v. 24 'as many as the oceans' for the printed 'joined with the oceans', v. 43 'will be' for the printed 'I shall be', v. 46 'cast away' for the printed 'having cast off': translated by the word meant, each told in its note; the literal line keeps the printed word.
- व्यास keeps the shared reading 'vyāsa'; the gloss gives vyāsaḥ.
## Not checked
- From general knowledge: the places (vv. 3, 16, 30, 41), the Bālakhilyas, the founders in vv. 36 and 42, the Pāśupata teachers (vv. 47, 49), the stars (v. 11), the vedāṅgas (v. 55).
- The count of forty-two in the colophon note (5 + 8 + 1 + 9 + 19) is the drafter's; the sum is right and the nineteen and the nine were seen, but chapters 1 to 3 were not opened again for it. Chapter 1 (198) is not published.
