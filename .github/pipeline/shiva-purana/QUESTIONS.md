# Open questions for Zev

- Edition: the scan is the 1955 reprint of the Venkateśvara Press 1906 setting. Same text, no new editorial matter, so it
  is treated as the 1906 edition. Flagged to Zev 2026-12-06.
- Later waves: planned 2026-12-09 (Zev asked that the run go on to the rest of the Purāṇa after wave 1). Order chosen
  meanwhile, by story interest: rest of the Rudra Saṃhitā, Śatarudra, Koṭirudra, Umā, Vidyeśvara, Kailāsa, Vāyavīya,
  then the Māhātmya. Zev can reorder at any time (it is only the order of parts.json).
- Repository size: the full Purāṇa's leaves come to about 1 GB of page images (0.86 MB a leaf). They are fetched a few
  parts ahead rather than all at once, so the repository grows with the work.
- 2026-12-09: the pilot (001) reads सर्वेंप्यस्मदीया (v. with the gaṇas) with an anusvāra; 002–009 read the same glyph as
  सर्वे (the blob is joined to the e-hook, unlike the free anusvāra dot). Decided meanwhile: सर्वे. DONE 2026-12-23:
  001 corrected.
- 2026-12-09: in 002 the print numbers the two halves of one anuṣṭubh separately (vv. 40, 41); 009 v. 24 is a lone
  half-verse. Kept the edition's numbers; each such block holds its two pādas on two lines (the pin needs two lines).
- 2026-12-09 · shiva-purana-013 · BLOCKED: the archive.org scan skips pothi page 108 verso: Satī Khaṇḍa 32 vv. 16b–38 are in no image and not in the OCR · Decided meanwhile: the part is skipped by later firings; the owner (or a session with him) resolves it and sets its status back to todo.
- 2026-12-09: shiva-purana-013 (Satī 32, Vīrabhadra's birth and Śiva's instructions) is BLOCKED. The archive.org scan
  skips pothi page 108 verso: n0261 (p. 108 recto) ends in v. 16, n0262 (p. 109) begins in v. 39. The OCR has the same
  gap, so fetching more leaves will not fill it. Zev's rule is no gappy texts, so the part is not published with a
  hole. Options: another scan of the same Veṅkaṭeśvara setting (any printing), or Zev's word to publish with the gap
  marked. Read so far (vv. 1–16a, 39–58, colophon) is not yet written to a file; leaves 261–263.
  RESOLVED 2026-12-10 (Zev: "Let's find that missing page"): the Nag Publishers, Delhi, 1986 photo-reprint of the same
  setting (archive.org rvPj_shri-shiva-maha-puranam-…-nag-sh, leaves n103–n104, fetched to source/alt-nag/) has the page.
  The exact gap is v. 19 (from वाक्यं) to v. 39a; n0261 in fact reaches v. 19's first word. Cross-check of the overlap:
  same setting, identical line breaks. 013 unblocked and established; gapSource in parts.json records it.
- 2026-12-23 · shiva-purana-014 (Satī 33): clear misprints (README rule 5b). The build requires `t` to equal the established
  text, so they are published as printed, with the correction in the unit's note: v. 7 नल्वानं → नल्वानां; v. 31 काष्ठागूढश्च
  तुष्षष्ट्या → काष्ठागूढश्चतुष्षष्ट्या (only the space); v. 35 वीरभद्र → वीरभद्रः; v. 39 अभवस्तत्र → अभवंस्तत्र;
  v. 19 समदज्जीमान् दुद्रभो → समदश्श्रीमान् दुन्दुभो (the same line is right in Yuddha 33 v. 12); v. 21 गणसप्तमः → गणसत्तमः
  (the established file had silently read सत्तमः; put back to the print and re-pinned). Likely but not
  certain, kept and marked as guesses: v. 34 चतुःषष्ट्यां (चतुःषष्ट्या), v. 37 जटाहरोमुखाः
  (पटहा गोमुखाः), v. 38 first line (तत, वितत, घन, सुषिर, the four classes of instruments). v. 6 किलतैर् is not a misprint
  (kila taiḥ, printed without the space), against the establish log.
  Also likely, not certain: v. 18 सर्वाङ्कको (सर्वान्तको), v. 33 कुलीशश्च (लकुलीशः), v. 34 सहस्रकः (सहस्रशः), from the same list in
  Sṛṣṭi 20, Pārvatī 40 and Yuddha 33. When those chapters are drafted, compare them with this one.
- 2026-12-23 · shiva-purana-015 (Satī 34): clear misprints (README rule 5b), published as printed with the correction in the unit's
  note, because the build requires `t` to equal the established text: v. 3 समजायंत → समजायत; v. 21 एतस्मिंन्नतरे → एतस्मिन्नंतरे.
  Likely but not certain, print kept; the translation follows the guess with "[?]" and the note says so: v. 10 रीतैश्च (नीतश्च),
  v. 8 नेत्रकस् (नेकशस्, i.e. 'nekaśas), v. 23 हाहापि नोत्र (हा पापिनोत्र). The established file differed
  from the print in six places (vv. 3, 8, 10, 16, 21, 23); corrected and re-pinned, see the part's establish-log.md.
- 2026-12-23 · shiva-purana-016 (Satī 35): clear misprints (README rule 5b), published as printed with the correction in the unit's
  note, because the build requires `t` to equal the established text: v. 26 तकिं → तत्किं; v. 32 जन्मनि जन्मानि → जन्मनि जन्मनि;
  v. 35 भविष्य ति → भविष्यति and v. 37 शक्ति र्मम → शक्तिर्मम (only the space). Probable, print kept and noted: v. 48 उद्युक्तं (उद्युक्तः).
  The established file differed from the print in two places (v. 7 अजानतां, v. 41 असंहृत्यैव); corrected to अजानता and असंहत्यैव and
  re-pinned, see the part's establish-log.md.
  Sense uncertain, marked "[?]" and explained in the notes: v. 25 किं तत्तस्य व्यतिक्रमः, v. 27 second line, v. 29 first line, v. 41 परम्.
- 2026-12-23 · shiva-purana-017 (Satī 36): clear misprints (README rule 5b), published as printed with the correction in the unit's
  note, because the build requires `t` to equal the established text: v. 3 मकारारूढो → मकरारूढो; v. 25 नाभिचारा लौकिकाः → नाभिचारा न लौकिकाः; v. 46 वराणम् → वारणम्; v. 65 परीक्षाथंमित्युक्तं →
  परीक्षार्थमित्युक्तं; spacing only: v. 43 योद्धु कामो, v. 49 त्वमसिको वा ते रक्ष कोस्ति, v. 52 दक्षयज्ञेस्मि न्नवदानार्थम्. Likely but not certain, print
  kept; the translation follows the guess and the note says so: v. 25 अमंत्रौषधयः (न मंत्रौषधयः), v. 30 सदाद्य (सहाद्य), v. 50 यज्ञपातात्त्वं
  (यज्ञपाता त्वं), v. 24 स्वकर्त्तुः (अकर्तुः, as in Bhāgavata Purāṇa 10.24.14). Print kept and translated: v. 24 यक्षेश्वरः, v. 27 स्वज्ञेयो (सुज्ञेयो?),
  v. 56 नेष्यामि पुनरावृत्तिं (नेष्याम्यपुनरावृत्तिं?). The established file differed from
  the print in eight places (vv. 3, 25, 30, 37 twice, 46, 52, 65); corrected and re-pinned, see the part's establish-log.md.
  Sense uncertain, marked "[?]": vv. 24, 25, 50, 56 (पुनरावृत्तिं), 67 second line.
- 2026-12-23 · shiva-purana-018 (Satī 37): clear misprints (README rule 5b), published as printed with the correction in the unit's
  note, because the build requires `t` to equal the established text: v. 47 बहुपत्र- → बहुपुत्र- (the same list in this
  edition's Vāyavīya Saṃhitā has बहुपुत्रं); v. 58 वीरभद्रेः → वीरभद्रः; v. 63 दीताग्निश् → दीप्ताग्निश्; colophon द्वितियायां → द्वितीयायां; spacing only: v. 5
  वीरभद्र गणैस्, v. 12 महालोकोगणाग्रणीः, v. 43 पुत्र शोकेन. v. 47 अरिष्टनेमिनं: ष्ट failed to print, restored. Likely but not certain, print kept and
  noted: vv. 29, 37 भाषता (भासता or भास्वता; the translation follows the guess), v. 27 सुघोर (सुघोरं), v. 33 यज्ञोद्भुतं (यज्ञोद्भूतं), v. 55 स दक्षोक्ष्णा
  (सदस्थोक्ष्णा, after the nearly identical Bhāgavata Purāṇa 4.5.20, checked in review) and असूसुचत (असूसुचत्; a syllable too many), v. 22
  सक्रुद्ध (संक्रुद्ध). The established file differed from the print in six places (vv. 4, 5, 34, 38, 64, 67);
  corrected and re-pinned, see the part's establish-log.md. The press's own "(?)" after v. 62 is left out of the text and told in the note.
  Sense uncertain, marked "[?]": v. 38 second line, v. 51 मंडितः, v. 55 दक्षो, v. 62 second line.
- 2026-12-23 · shiva-purana-019 (Satī 38): clear misprints (README rule 5b), published as printed with the correction in the unit's
  note, because the build requires `t` to equal the established text: v. 2 हेतुन केना → हेतुना केन; v. 13 श्रुति → श्रुतिः; spacing only: v. 57
  मृत्युंजयाप्त सुवरो. Likely but not certain, print kept; the translation follows the guess and the note says so: v. 7 कोपाकारः (कोपकारः, i.e. ko
  'pakāraḥ), v. 22 त्रैलोक्यं पितरं (त्रैलोक्यपितरं), v. 24 महादेवः (महादेवं), v. 25 सूरः (सूक्ष्मः), v. 28 प्रजायते (यजामहे), v. 29 सत्येनान्येन (सत्येनानेन),
  v. 43 वज्रा स्थित्वाद् (वज्रास्थित्वम्), v. 57 हरिः (हरे), v. 60 करोति (करोमि), v. 62 सर्वयज्ञो न भूयते (सर्वयत्नेन भूपते). Noted only: v. 24 त्रिगुणेषु कृतौ
  (त्रिगुणे प्रकृतौ?), v. 27 इन्द्रियस्य (इन्द्रस्य?), v. 29 सूक्ष्माग्रान् (मुक्षीयान्?), v. 53 second quarter two syllables short (स्तुत्वा lost before स्तुतं?).
  Sense uncertain, marked "[?]": v. 5 कुर्वतः, v. 18 क्षुवकृद्.
  The established file differed from the print in three places (vv. 17, 57, 63); corrected and re-pinned, see the part's establish-log.md.
  To confirm some day: the reviewer remembers (not checked, so not in the notes) that the Liṅga Purāṇa, Pūrvabhāga 35–36, tells the same story in much the
  same words, and that its text agrees with most of these guesses (vv. 22, 24, 25, 28, 29, 53, 60, 62).
- 2026-12-23 · shiva-purana-018 v. 14 and shiva-purana-011 v. 27: settled. Seen at 5x on n0272 and n0259, both have the half form of the क्त ligature
  (no right leg; compare the full one in भक्त on n0276, and भक्त्या on n0278), so the print reads शक्त्या and महाशक्त्या: no misprint. Both parts corrected,
  re-pinned, rebuilt; their misprint remarks are gone.
- 2026-12-23 · gerunds misread in published parts (found while establishing 020). DONE 2026-12-23: all corrected, see the end of this entry. The print has a ligature of its own for क्त्वा (small ring
  at the left); conventions.md had taken it for क्ता. Every क्ता in the established texts that could be a gerund was looked at on the leaves. These have the ring, so
  the text should read -क्त्वा, not -क्ता; correct, re-pin, check notes, glosses and glossary, rebuild:
  001 vv. 14, 27, 33, 37, 39 (इत्युक्त्वा) · 003 v. 72 (इत्युक्त्वा) · 004 v. 37 (इत्युक्त्वाऽन्तर्हितस्तत्र) · 005 v. 40 (इत्युक्त्वा) ·
  006 vv. 13, 25 (इत्युक्त्वा), 32 (एवमुक्त्वा), 62 (तथेत्युक्त्वा) · 010 vv. 16 (इत्युक्त्वा), 42 (इत्थमुक्त्वा), 44 (भुक्त्वा), 64 (दक्षमुक्त्वाध्वरे) ·
  012 v. 36 (इत्युक्त्वाध्वरशालायाम्) · 016 v. 53 (एतदुक्त्वा) · 017 vv. 38 (एवमुक्त्वा), 70 (इत्युक्त्वा).
  Rightly -क्ता, leave: 001 v. 24, 003 v. 1, 005 v. 44, 009 vv. 18, 31, 38. In 006 v. 25 also check से, which looks like स with a speck.
  Corrected the same day: each place looked at again on its leaf at 4x, and all 20 have the ring. Texts re-pinned, notes, glosses and glossary corrected, parts rebuilt. 006 v. 25
  से is स with a loose stroke above it; now स. Two published parts outside the list repeated the old mistake and were put right too: the note at 002 v. 43 and
  the gloss of एवमुक्ता in 009.
- 2026-12-23 · shiva-purana-001 v. 14: the print has इत्युक्त्वा, but the speakers are the two friends (सखीभ्यां), so the sense would be plainer with इत्युक्ता. Kept as
  printed, because a loose gerund with its doer in the instrumental is possible; the note says so.
- 2026-12-23 · shiva-purana-010 v. 16 (विष्ण्वादीन्, पृथक्पृथग्) and vv. 28, 43 (विष्ण्वा-): DONE. Corrected, and the whole part compared with its leaves; the other
  places are in its establish-log.md. Clear misprint (README rule 5b), published as printed with the correction in the unit's note: v. 63 हरादध्रुवम् → हराद्ध्रुवम्.
  Likely, print kept, the translation follows the guess: v. 54 तद्विचार्य (तद्विचार्यं), v. 55 कर्मर्च्छंति (कर्मर्च्छति).
- 2026-12-23 · shiva-purana-011: the misprints earlier noted in vv. 3, 5, 6, 7 (stray dots) and 9 (two syllables too many) are not in the print; corrected, notes gone.
- 2026-12-23 · shiva-purana-013: compared with the leaves; nine places corrected (establish-log.md). Clear misprints (README rule 5b), published as printed with the
  correction in the unit's note: v. 7 दक्षेन → दक्षेण, v. 18 वृतं → वृत्तं. The misprints earlier noted in vv. 17, 35, 55 and 56 (ज्वांलया) are not in the print; notes gone.
  Sense uncertain, marked "[?]": v. 12 दयमानभवाद्भयात्. Doubtful letter, kept: v. 56 विश्वाद्या, whose last ा is not clear at the line end in either printing.
- 2026-12-23 · shiva-purana-020 (Satī 39): clear misprints (README rule 5b), published as printed with the correction in the unit's
  note, because the build requires `t` to equal the established text: v. 31 विस्मयाथाय → विस्मयार्थाय; v. 34 जगत्स्तुवमजं → जगत्स्तुतमजं; v. 39 योद्ध्रुम् → योद्धुम्;
  v. 44 दिनतरो → दीनतरो; v. 50 स्फुट → स्फुटं; spacing only: v. 16 तत्रविप्रे, v. 19 सर्वास्त्राणिक्रमाद्धरिः, v. 30 दधीचश्शैव सत्तमः.
  The Liṅga Purāṇa, Pūrvabhāga 36, has the same passage; compared in review on old prints (Calcutta 1885, pp. 158–161, page images; Veṅkaṭeśvara Press 1924, OCR only).
  Print kept, translation follows the emendation and the note says so. With the Liṅga Purāṇa's support: v. 12 राजेन्द्र क्षुवात् प्रतिसहस्य च (विप्रेन्द्र क्षुवं प्रति सदस्यथ),
  v. 23 वज्रास्थि (वज्रास्थिः), v. 39 सत्कामायामिमां (त्यक्त्वा मायामिमां), v. 42 अवारयंतं … पद्मयोनिं (अवारयत्तं … पद्मयोनिर्). Guesses: v. 38 ददाह (जगाद; the Liṅga Purāṇa has another
  verb of speaking), v. 45 दुर्लक्ष्ये (दुर्लक्ष्यो), v. 46 सुरणगस्य (सुरगणस्य, so the Nag reprint).
  Print kept and translated, the likely reading only in the note: v. 20 निर्वीर्य्यमानुषम् (निर्वीर्य्यमायुधम्), v. 26 नारायणेन्दु- (नारायणेन्द्र-), v. 43 ब्राह्मणो न (ब्राह्मणेन).
  v. 19, first line: out of place, nearly the same as v. 20, second line. Sense uncertain, marked "[?]": v. 53 second line (the Liṅga Purāṇa differs there and does not help).
- 2026-12-23 · shiva-purana-001: clear misprints (README rule 5b), published as printed with the correction in the unit's note: v. 31 मुनिर्शादूल → मुनिशार्दूल,
  v. 34 शिंवोहमिति → शिवोहमिति. Likely: v. 38 क्रियंते (क्रियते).
- 2026-12-23 · shiva-purana-004, 005, 006 (compared with the leaves): clear misprints (README rule 5b), published as printed with the correction in the unit's note:
  004 colophon चतुर्थ → चतुर्थे; 005 v. 51 भवताद्भवशेषितम् → भवता ह्यवशेषितम्; 006 v. 19 नारादाद्यान् → नारदाद्यान्, v. 45 स्थिातम् → स्थिताम्, v. 49 व्रतसर्म्पूर्त्ति- → व्रतसम्पूर्त्ति-.
  Misprints earlier noted in 004 v. 36, 005 vv. 10, 30, 39, 40 and 006 vv. 1, 77, 79 are not in the print; notes gone.
- 2026-12-23 · shiva-purana-021 (Satī 40): clear misprints (README rule 5b), published as printed with the correction in the unit's note, because the build
  requires `t` to equal the established text: v. 4 विषेशेण → विशेषेण, कार्त्स्येन → कार्त्स्न्येन; v. 13 सुरा सर्वे → सुराः सर्वे; v. 28 गगया → गंगया; v. 30 तस्समीपे → तत्समीपे; spacing only:
  v. 32 सरिता वतिपावने, v. 35 पादोन विटपाय तम्, v. 40 वात्सल्याद्वि श्वसुहृदं, v. 45 विष्ण्वादि भिश्शिवः.
  Probable, the translation follows the likely reading or leaves the word out, and the note says so: v. 6 सुरः (left out; perhaps पुनः), v. 33 अवगूह्य (अवरुह्य).
  Probable, print kept and translated, the likely reading only in the note: v. 28 स्थान- (स्नान-), v. 31 तन्नाद- (तन्नाम-), vv. 45, 46 विष्णुं (विष्णुः; in v. 46 chapter 41 opens with the gods'
  speech, not Śiva's). Guesses only, in the note: v. 14 अपरप्रसादं (परप्रसादं), v. 22 स्वधिष्ण्यनिलयं (स्वधिष्ण्यान्निलयं), v. 42 बाहु- (बाहुं).
  Sense uncertain, marked "[?]": vv. 12, 14, 19 (परं मूढं विरोधिनम्), 28, 31, 42, 46. v. 26 रमणैर्विहरंतीनां is a restoration of broken type, and the note says so.
  The Bhāgavata Purāṇa 4.6 tells the same scene and would probably settle most of these. It is not among the aids named in conventions.md, so it was not opened;
  if Zev allows it (a public-domain Sanskrit print, no translation), compare vv. 6, 12, 14, 19, 22, 28, 31, 33, 42, 45, 46.
- 2026-12-23 · shiva-purana-022 (Satī 41): clear misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established
  text: v. 19 इर्शाय → ईशाय; v. 51 नाम्यथा → नान्यथा; v. 50 भवतानुग्रहीतानां (-अनुगृहीतानां); spacing only: v. 1 कृपयातव, v. 17 रसायांबुमयायते, v. 22 सर्व भूतानां, v. 31 देवा ग्रेवधाय,
  v. 36 देवाद्यवन कारिणे, v. 43 त्व त्तस्संप्रसूता, v. 45 वातो यं.
  Probable, the translation follows the likely reading and the note says so: v. 20 प्रवृत्ताय (अमृताय, so Liṅga Purāṇa, Pūrvabhāga 41.32, in the OCR of the Calcutta 1885 and Veṅkaṭeśvara 1924 prints;
  vv. 17–21a are nearly the same hymn there). Guesses followed, marked "[?]": v. 8 यशस् (यज्ञास्), v. 10 त्वच्च (त्वन्न).
  Print kept and translated: v. 41 शोकाय (perhaps अशोकाय), "[?]". Sense uncertain, marked "[?]": v. 7 (स्वपरं तु मुखे, हितं मिश्रं).
  Bhāgavata Purāṇa 4.6 would probably settle vv. 7, 8 and 10 (see the entry on part 021: not opened, waiting for Zev's leave).
- 2026-12-23 · shiva-purana-023 (Satī 42), speaker line before v. 42: the print has ब्रह्मोबाच (ब for व, a clear misprint). The pin check accepts only speaker lines ending in वाच / ऊचुः and refused it; the check was
  left as it is, and the established text has ब्रह्मोवाच. This is the one place where the established text departs from the leaf.
- 2026-12-23 · shiva-purana-023 (Satī 42): clear misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text:
  v. 8 दद्भियर्ज्ञ- → दद्भिर्यज्ञ-; v. 11 संम्राट् → सम्राट्; v. 13 ससामंत्र्य → समामंत्र्य; v. 31 प्रणतोः → प्रणतो; v. 33 शंकरमानतोमि → शंकरमानतोस्मि; v. 38 द्विजा → द्विजान्; v. 42 लोकशकरम् → लोकशंकरम्;
  v. 43 वाश्प- → बाष्प-; speaker before v. 44 विष्णुवाच → विष्णुरुवाच; v. 47 त्वंद्गणेन → त्वद्गणेन, कृत → कृतं; spacing only: v. 12 संप्रोचुःपरितुष्टाः, v. 26 सवनी यपशोः, v. 29 हर महाद्वेष-, शिवावलोक नात्,
  चन्द्रइव, v. 35 तत्त्वंमया. The speaker line before v. 42 is the one set right in the text (entry above); its note gives the print's ब्रह्मोबाच.
  Probable, the translation follows the likely reading and the note says so: v. 45 प्रभोः (प्रभो). Guesses followed, marked "[?]": v. 4 वर्णमेवानुचिंतये (वर्णये नानुचिंतये; तनौ तु left out), v. 6 क्लेदनं (क्लेशनं),
  v. 9 उच्छेदनं (उच्छेषणं), v. 45 कृताश्चासुकृता (कृताश्च सुकृता). Print kept, the likely reading only in the note: v. 7 यज्ञशीर्ष्णो (दग्धशीर्ष्णो), v. 10 अश्विनौ (अश्विनोः), v. 51 सबोधः (संबोधः), त्वमेवं (त्वमेव).
  Sense uncertain, marked "[?]": v. 40 (nothing governs अमरान्). Bhāgavata Purāṇa 4.7 would probably settle vv. 1, 4, 7, 9 and 10 (see the entry on part 021: not opened, waiting for Zev's leave).
- 2026-12-23 · shiva-purana-024 (Satī 43): clear misprint (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 33 लौकीकीं → लौकिकीं;
  spacing only: v. 2 शंभुःकृपादृष्ट्या, v. 4 उत्तरोत्तरतःश्रेष्ठास्, v. 14 ब्रह्मचेश्वरम्, v. 21 शैवोभवेद्यदि, v. 31 सुप्रीतस्सगणोनिजम्, v. 32 शंभुस्सस्मारस्वप्रियां, v. 33 कालंनिनाय.
  Print kept and translated, the likely reading only in the note: v. 7 आत्मज्ञो (आत्मज्ञैर्), v. 38 सर्वलोकसुधीर् (सर्वो लोकः सुधीर्), v. 43 सर्वकर्मा (perhaps सर्वकामान्).
  Out of place: v. 13 मुने in Śiva's speech to Dakṣa. Sense uncertain, marked "[?]": v. 14 (ब्रह्म for the god), v. 21 (the first line is cut short; 'revile him' supplied), v. 35 (तद्भेदं 'his secret'), v. 38, v. 43.
  The Bhāgavata Purāṇa was not opened (see the entry on part 021).
- 2026-12-23 · shiva-purana-025 (Sṛṣṭi 7), vv. 42–43: the print puts the speaker line ब्रह्मोवाच inside v. 43, after its first half-line (अहं त्वां सर्वदुःखेभ्यो रक्षिष्यामि न संशयः), which is still Viṣṇu's. A block needs two lines and a number may stand only once, so that half-line
  is set as the third line of v. 42; no word is moved, only the number's place differs from the print, and the note to v. 42 says so. Decided meanwhile; Zev may prefer another arrangement.
- 2026-12-23 · shiva-purana-025 (Sṛṣṭi 7): clear misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 6 चतुमुर्खो → चतुर्मुखो;
  v. 14 क्षणमात्र → क्षणमात्रं; v. 21 महाबाहु → महाबाहुं; v. 25 सस्थितं → संस्थितं; v. 39 चतुवर्क्त्र → चतुर्वक्त्र; v. 41 पंकजं → पंचकं (so the Liṅga Purāṇa; the translation follows it); v. 58 तदधौ → तदधो;
  spacing only: vv. 5, 7, 32, 36, 37, 39, 40, 42, 48, 49, 51, 52, 58, 67, 68.
  Print kept and translated, the likely reading only in the note: v. 29 विष्णुसंभवम् (विश्वसंभवम्), "[?]"; v. 38 अद्य (यद्यद्); v. 40 प्रभावात् … अंगानि (प्रसादात् … अण्डानि), "[?]"; v. 61 अरिसूदन (अरिसूदनः); v. 63 चांतं (श्रांतः);
  v. 69 मदम् (perhaps दमम्, a guess). The Liṅga Purāṇa, Pūrvabhāga 17, was read on the page images of the Calcutta print of 1885.
- 2026-12-23 · क्त्र and क्र: the press's क्त्र has three strokes to the left of the stem, its क्र two; earlier readings mixed them up. Part 025 vv. 36, 39 is corrected (चतुर्वक्त्र is what the leaf has). Part 014 (Satī 33), v. 31 is also
  चतुर्वक्त्रो on leaf n0264: established text, note, translation (Caturvaktra) and glossary entry corrected and rebuilt the same day. DONE for parts 001–024: every word with वक्र or वक्त्र was looked at on its leaf. Part 015, v. 6 -द्वक्रा has two strokes and is right; part 005, v. 57 गजवक्त्र has three and is right (its note had left it open; the doubt is taken out).
- 2026-12-23 · shiva-purana-026 (Sṛṣṭi 8): clear misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 6 सूयेमंडल → सूर्यमंडल; v. 9 स बाह्यभ्यंतरे → सबाह्याभ्यंतरं;
  v. 26 ब्रह्म न्नित्याहुः → ब्रह्मन्नित्याहुः; v. 33 ऊकारों → ऊकारो; v. 34 मूकारो → मॄकारो (Ū for Ṝ); v. 35 ओकरश् → ओकारश्; v. 46 लेहितम् → लोहितम्; spacing only: vv. 10, 11, 33, 41, 47, 52.
  Probable, print kept, the likely reading only in the note: v. 24 ककाराख्यश् (त्वकाराख्यश्); v. 43 सहितं (हरितं); v. 44 चतुष्कालम् (चतुष्कलम्), पंचसितं (अथर्वमसितं); v. 45 प्रायस्त्रिंशच् (त्रयस्त्रिंशच्), पञ्चविंशच् (पञ्चत्रिंशच्); v. 47 एकाधिकाः (षडधिकाः); v. 50 पुरुषाख्यं (पुरुषास्यं); v. 51 सर्वगुह्यं, वामपादं (वामगुह्यं, सद्यःपादं).
  All from the Liṅga Purāṇa, Pūrvabhāga 17, page images of the Calcutta print of 1885. v. 27 मंत्रं is translated as a plural after it. v. 11 repeats Sṛṣṭi 7.51 and is out of place; translated as printed. Sense uncertain, marked "[?]": vv. 4, 9, 12, 21, 27, 43, 44, 46, 51.
- 2026-12-23 · shiva-purana-027 (Sṛṣṭi 9): clear misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 3 नीलगल → नीलगलः; v. 21 प्रभुग्ताभ्यां → प्रभुस्ताभ्यां; v. 45 तथांऽशो → तथांशो;
  spacing only: vv. 1, 9, 12, 14, 26, 28, 42, 46, 51, 53.
  Print kept in the text, the translation follows the likely reading and the note says so: v. 10 शिवः (शिव; the visarga is damaged), v. 26 कृतांजलिपुटः (-पुटं, so the Liṅga Purāṇa 19.10), "[?]".
  Irregular grammar, noted: v. 12 विमुंचताम्, v. 19 अवाप्स्यथ, v. 21 शुभाम्, v. 25 विवादम् (neuter), v. 59 अंतस्तमो. Print kept and translated, the likely reading only in the note: v. 31 योहं सोहं, v. 41 यातौ (जातौ), v. 56 मनो मम (मतो मम), "[?]".
  Sense uncertain, marked "[?]": v. 38 वस्तुवत्. The printed footnote to v. 16 (सव्यसव्याभ्यां) lies in the fold and can be read only in part.
  The Liṅga Purāṇa, Pūrvabhāga 19, was read on the page images of the Calcutta print of 1885 (pp. 76–77).
- 2026-12-23 · shiva-purana-028 (Pārvatī 17): spacing misprints only (README rule 5b), published as printed with the right division in the unit's note, because the build requires `t` to equal the established text: v. 3 महोन्नतमना स्तात → महोन्नतमनास्तात; v. 35 मित्र वर्य्याति → मित्रवर्य्याति (mitra-varya ati); v. 24 पञ्चबलोदेवा, v. 43 परमंतपः.
  v. 27 कांतासुखावहम्: a small dot over ता is taken for a speck.
  Print kept and translated, the likely reading only in the note: v. 24 देवा (देव or देवो), v. 38 देवाथ (देवार्थम्).
  Sense uncertain, marked "[?]": v. 13 विनये (the translation follows a genitive, विनयस्य), v. 17 उपकृत्कृत्रिमं (taken as two neuters said of a friend, the helper and the sham). Open choices, told in the notes: v. 4 तत्त्वं (tattvam or tat tvam), v. 12 स्त्रीणां कुलस्य, v. 21 मित्र (vocative or locative).
- 2026-12-23 · shiva-purana-029 (Pārvatī 18): clear misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 36 सुलावण्यानिधि- → सुलावण्यनिधि-; spacing only: vv. 2, 6, 15, 16, 19, 23, 41, colophon.
  v. 19 महादेवस् (nominative; perhaps महादेवात्): the literal line follows the print, the idiomatic line gives the fear to Smara, "[?]".
  Sense uncertain, marked "[?]": v. 9 कालदीपिका, v. 37 अध्यासात्, v. 45 पर्य्यंकासादनं. Open choices, told in the notes: v. 14 वशीशो, v. 29 विवृण्वती, v. 38 whose garment.
  v. 25 (note): the names of the five arrows (Satī 3.12) were read in the OCR only; check them on the leaf when part 083 is established.
- 2026-12-23 · shiva-purana-030 (Pārvatī 19): clear misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 12 शक्रादीभन्यविह्वलः → शक्रादीन्भयविह्वलः; v. 16 मेदनीं → मेदिनीं; v. 35 रत्याशोकापनोदनम् → रत्याश्शोकापनोदनम्; v. 50 सुप्रस्सन्ना → सुप्रसन्ना; spacing only: v. 2 मुदा वहाम्, v. 3 अतिततः परम्, v. 4 कृतमत्रकुकर्मिणा, v. 18 रुरुदु र्विह्वला.
  Irregular, kept and told in the note: v. 24 विलपती (विलपंती), v. 42 नगरं with स्थेयं.
  Sense uncertain, marked "[?]": v. 48 चांतरे ('meanwhile' or 'within'). Open choice, told in the note: v. 43 स्वकामिनीम् has no verb beside it; taken with मिलित्वा, it could go with नीत्वा in v. 44.
- 2026-12-23 · shiva-purana-031 (Pārvatī 20): clear misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 7 वाडवांतकमार्षं → वाडवां तमकार्षं (क and म transposed; or वाडवं तमकार्षं), our guess from the sense and vv. 8 and 16, marked "[?]"; v. 10 संतूय → संस्तूय; spacing only: v. 2 सर्वतोविफलस्, v. 10 यथा विधि.
  Probable, the translation follows the likely reading and the note says so: v. 17 क्रोधी (क्रोधो, as in vv. 14 and 18).
  Sense uncertain, marked "[?]": v. 19 नोपैति चांतरम् ('finds no way out'). Open choice, told in the note: v. 15 whether शंकरेच्छया goes with पीडितैः or with what Brahmā did.
- 2026-12-23 · shiva-purana-032 (Pārvatī 21): clear misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 13 अथात्ब्रवीत् → अथाब्रवीत्, वुबोध → बुबोध; v. 23 अगमंस्त्वरा → अगमस्त्वरा, त्व → त्वं; v. 28 करष्यति → करिष्यति; spacing only: v. 30 इत्याकर्ण्यवचस्ते, v. 32 श्रुतिरेषासनातनी.
  Irregular, kept and told in the note: v. 8 शैलेशो सुतां, v. 9 मा … अरोदीः, v. 20 तदाविष्टो, v. 23 त्वरा for त्वरया, v. 41 अनूत्तमम्.
  Sense uncertain, marked "[?]": v. 26 यदध्वंसीत् (what he destroyed is not said; perhaps her pride). Open choices, told in the notes: v. 7 ततः, v. 12 धरात्मजा, v. 18 अदीनसत्त्वा, v. 29 हठात्.
  The `about` tells of chapters 26 to 28 from the OCR only; check it when parts 037 to 039 are established.
- 2026-12-23 · shiva-purana-033 · BLOCKED: the established-text check refuses the printed speaker line सख्यावूचतुः (the two friends, twice); it needs the owner's decision (below) · Decided meanwhile: the part is skipped by later firings; the owner (or a session with him) resolves it and sets its status back to todo.
  **Decision for the owner (033, Pārvatī 22).** The print twice has the speaker line सख्यावूचतुः, "the two friends said": sakhyau and the dual verb ūcatuḥ, joined by sandhi into one word. The check on established texts (`SPEAKER` in `hooks.py`) wants a speaker line to end in उवाच, ऊचुः or ऊचतुः; it allows this dual, but only with the separate letter ऊ, not with the joined sign ू. So `pin` stops with "a speaker block is one line ending in उवाच / ऊचुः". It is the first joined one in the work.
  Question: may the pattern also accept the joined forms ूचतुः and ूचुः? Recommended, since the line is right as printed. The alternative is to split the word (सख्यौ ऊचतुः), which would depart from the print.
  Meanwhile: no check was changed and the line was not respelled; the part is marked `blocked`, so scheduled runs pass over it and go on with 034. After the decision, set its status in `parts.json` back to `todo`; the next run then takes it up. Everything else in the chapter passed (two readings compared, 71 ślokas, n0338–n0342).
  **CLOSED 2026-12-23, decided by the project's coordinator during Zev's push, NOT by Zev himself.** Both lines were looked at again on the leaf (n0339, before v. 4 and before v. 12): the print has सख्यावूचतुः, quite clear. Widened: the pattern `SPEAKER` in `hooks.py` now also accepts a speaker line ending in ूचतुः, the dual joined by sandhi. Nothing else: the joined plural ूचुः (also in the question above) is still refused, and no other check was touched. Tried before and after: the 42 pinned parts pass and give the same sha256; none of their 4,472 verse lines would pass as a speaker line; misspellings (सख्यावूचुतः, सख्यावुचतुः, सख्यावूचतु) are refused.
  To reverse it, Zev: take `|ूचतुः` out of `SPEAKER` again. Part 033 would then fail the check and need another way of setting its two speaker lines (blocks 4 and 16); no other part uses it.
- 2026-12-23 · shiva-purana-034 (Pārvatī 23): clear misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 6 हराः → हरः; v. 11 speaker line प्रार्वत्युवाच → पार्वत्युवाच; v. 22 मिलिंत्वा → मिलित्वा; v. 28 गंत्वा → गत्वा; v. 32 मदादेवं → महादेवं; v. 33 चेष्यति → चैष्यति (probable). Spacing only: v. 22 तप्तसर्वांगाविधिं, v. 26 तपः फलम्, v. 30 इत्याकर्ण्यवचस्तेषाम….
  Irregular, kept and told in the note: v. 11 शृणुध्वं, v. 17 गिरिजा for गिरिजां, v. 41 first quarter, v. 48 निनाय (3rd person of Nārada).
  Sense uncertain, marked "[?]": v. 33 (will come / as he wishes). Open choices, told in the notes: v. 8 सती, v. 16 मैनाकबंधुं, v. 17 हेमनगेश्वर (Meru or Himālaya), v. 22 आमंत्र्य, v. 25 नः with देवान् ("us, the gods" or "for us"), v. 32 प्रापण, v. 40 शरणं, v. 44 व्यापृत, colophon शिवदेवदर्शन.
- 2026-12-23 · shiva-purana-035 (Pārvatī 24): clear misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 38 शृंणुध्वं → शृणुध्वं; v. 42 मत्त्वा → मत्वा; v. 60 महानिगडंसंज्ञो → महानिगडसंज्ञो; v. 65 सितालितेंद्र- → सितालिप्तेंद्र-; v. 75 गिरिजा → गिरिजां; v. 77 ययुर्मुंने → ययुर्मुने. Spacing only: vv. 26, 36, 61, 67, 71, 73, 74, 76, 77, colophon.
  Probable, marked "[?]", the translation follows the likely reading: v. 37 हर्षादिभिः (हर्यादिभिः, 'Hari and the rest'); v. 69 गौतमक्लेशकर्ता (-हर्ता, 'who took away Gautama's distress').
  Irregular, told in the note: v. 2 त्रिविष्टपतये (one प for two, as the metre needs), v. 5 विज्ञप्तुं and आरभत्, v. 8 उपरमत्, v. 23 करिष्यध्वं, v. 24 यूयं … भवंतु, v. 58 वेदमर्याद- (the edition's own footnote).
  Sense uncertain, marked "[?]": v. 6 विशेषयंति ('are especially eager'). Open choices, told in the notes: v. 12 मदीरितम्, v. 20 which word of Brahmā, v. 21 देवेंद्र, v. 34 हरिं, v. 71 असहं ('I endured', or 'unbearable').
- 2026-12-23 · shiva-purana-036 (Pārvatī 25): clear misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 4 निर्माय → निर्मायं; v. 12 नीनां → मुनीनां; v. 38 विश्रुत्ता → विश्रुता; v. 46 नग्नौ → नग्नो, शूलभृत → शूलभृत्; v. 50 -मरमत्मुखी → -मरमत्सुखी; v. 65 धार्यये → धार्यते; v. 66 मायार्लिप्तानां → मायालिप्तानां. Spacing only: vv. 8, 30, 45, 51, 55, 67.
  Irregular, told in the note: v. 2 समागतः, v. 19 दृष्ट्वा शिवा (शिवां, or दृष्टा), v. 31 सद्बुध्या, v. 33 पश्चिमादिशि, v. 37 word order, v. 40 हिरण्यकशिपोः, v. 41 यच्छ्राविता, v. 50 अरमत् (the edition's own footnote), v. 55 इत्येदं, v. 61 वसेत्.
  Sense uncertain, marked "[?]": v. 48 गिरिजात्मजे. Open choices, told in the notes: v. 1 प्रीत्या, v. 7 अपि, v. 8 विधिं, v. 16 प्रेमचेतसः, v. 39 अयं.
- 2026-12-23 · shiva-purana-037 (Pārvatī 26), established text · v. 38 वृक्षानारोपत्यपुरा makes no sense as printed (probably आरोपयत्पुरा, य and त transposed) · Decided meanwhile: kept as printed; the drafter translates the likely reading and says so in the note. v. 31 प्रैरयत is read from a line squeezed in the fold (the other reading was प्रेरयत).
  The `about` of the group (part 032) agrees with chapter 26 as established: Śiva comes himself, in matted-haired form. Chapters 27 and 28, checked with parts 038 and 039, agree with it too.
- 2026-12-23 · shiva-purana-037 (Pārvatī 26): clear misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 38 आरोपत्यपुरा → आरोपयत्पुरा (probable). Spacing only: vv. 4, 26, 27, 35, colophon.
  Irregular, told in the note: v. 27 तदसौ, v. 37 प्राप्नुम्.
  Sense uncertain, marked "[?]": v. 34 मेनका (nominative without a verb; 'and Menakā is her mother' supplied). Open choices, told in the notes: v. 10 प्रपदैः, v. 13 विधा, v. 22 तत्प्रभावतः, v. 24 न बुद्धं, v. 28 first half.
- 2026-12-23 · shiva-purana-038 (Pārvatī 27): clear misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 38 निर्वर्तय → निवर्तय. Spacing only: vv. 2, 3, 15, 16, 29, 35.
  Irregular, told in the note: v. 5 कांक्षती, v. 8 तस्य (translated as तस्यै), v. 12 -कृत्तिना, v. 18 भागप्रदानाय, colophon वर्णनं.
  Sense uncertain, marked "[?]": v. 11 गुरुधर्म्मतः ('as teachers hand it down'); v. 28 चरा ('who come and go'; perhaps वरा). Open choice, told in the note: v. 7 second half.
- 2026-12-23 · shiva-purana-039 (Pārvatī 28): clear misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 18 मंगालानि → मंगलानि; v. 27 प्रायश्चितं → प्रायश्चित्तं; v. 36 प्रयत्नेसख्ययं → प्रयत्नेन सख्ययं; v. 41 स्वंयम् → स्वयम्; v. 43 वर → वरं; v. 48 पर्वत्तोत्तमम् → पर्वतोत्तमम्. Wrongly divided: v. 41 चो मया (चोमया), v. 44 युगाय ते (युगायते). Spacing only: vv. 4, 30, 31, 33, 35, 37.
  Irregular, told in the note: v. 17 तोषितुम्, v. 18 सेवते, v. 41 आलंबे प्रियया.
  Sense uncertain, marked "[?]": v. 16 लोको (perhaps लोके); v. 30 सदैवतम् (sadaiva tam, or sa-daivatam; '[?]' in the literal line only). Open choices, told in the notes: v. 10 the three powers, v. 13 तत्परस्य, v. 15 last words, v. 17 तद्धितं, v. 28 निश्चयेन, v. 47 स्वकामः.
- 2026-12-23 · shiva-purana-040 (Kumāra 1): clear misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 21 वुवुधुः → बुबुधुः; v. 45 बभुवुः → बभूवुः; v. 47 प्रभोः → प्रभो. Probable: v. 54 गुणाः → गणाः (literal marked "[?]"); v. 36 चारयामास → वारयामास (translated as printed, "drove off"); v. 52 न, taken with दृष्ट्वा ("not seeing Śiva"), or a slip for ससुरैर्.
  Wrongly divided: v. 1 -मति प्रेमप्रियं, v. 43 स्वान्तः पुरं, v. 58 तेषांस विष्णुः. Spacing only: vv. 22, 36, 44, colophon.
  Irregular, told in the note: v. 19 निर्विकारो, v. 20 जानामो, v. 23 सर्वदेवा चित्रे, v. 57 बहवस्समाः.
  Sense uncertain, marked "[?]" in the note: v. 32 शुभपाणिकाम् (description or name), v. 39 स (Śiva, or the niṣeka itself).
- 2026-12-23 · shiva-purana-041 (Kumāra 2): misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 23 शिं → शिवं (a letter fallen out; literal marked "[?]"). v. 44: its second half does not fit Agni's speech and nearly repeats v. 45; translated as the storyteller's words.
  v. 13 is one half-verse in the print; its division into two lines is ours, and the note says so.
  Wrongly divided or run together: vv. 34, 46 (speaker), 49, 58, 64, 73.
  Irregular, told in the note: vv. 11, 21 अभक्षत्, अभक्षः; v. 15 चक्रुर् for a 2nd person; v. 25 पावकादितम्; v. 33 स्म for स्मः; vv. 38, 55, 72 a single avagraha for ā + ā.
  Sense uncertain, told in the notes: v. 23 परं, v. 42 सुखी नात्मा, v. 53 विदाहकः, v. 61 अग्निना, v. 70 तत्र.
  Two dots read as specks, told in the notes: vv. 38 वमनं, 56 षट्.
- 2026-12-23 · shiva-purana-042 (Kumāra 3): misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 15 दिव्यज्ञांनम् → दिव्यज्ञानम्. Almost certain: v. 27 गृहात् → गुहात् (translated so; literal as printed, marked "[?]"). Perhaps: v. 34 पुत्रक → पुत्रकः.
  v. 18 श्वेतनामा: as printed "one named White", who by v. 19 is Agni; a mountain named Śveta seems to be meant (v. 20 "its peak"). Translated as printed, told in the note.
  Irregular, told in the note: v. 9 विश्वामित्रेति, v. 28 तस्थाऽऽवानंद-, v. 30 सर्वास्ता कृत्तिकाः, v. 40 single avagraha for a + ā. Run together: vv. 11, 26.
  Sense uncertain: महोति- (vv. 5, 11, 15, 38), taken as mahā-ūti, "great play" (Monier-Williams has this sense from one place, Bhāgavata Purāṇa 8.5.44; "great help" is possible); v. 26 तच्छरणं, "their" or "his" refuge.
- 2026-12-23 · shiva-purana-043 (Kumāra 4): misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 22 तद्वह्नो → तद्वह्नौ. Probable or possible, all told in the notes and translated as printed unless said: the speaker before v. 21, ब्रह्मोवाच, where Dharma must be meant (vv. 17, 49); v. 21 रते तु तिष्ठतो → रतेरुत्तिष्ठतो; v. 37 कराक्रमम् (kept as a name) → पराक्रमम्; v. 56 कलाछन्नो → करच्छन्नो; v. 59 यथात्मानं → यथात्मा च (translated so). The emendations are ours, from the sense.
  Wrongly divided or run together: vv. 8, 12, 15.
  Irregular, told in the note: v. 30 पोष्य, v. 60 पंकजान्.
  Sense uncertain, marked "[?]": v. 10 first line, v. 12 गुरुदारिकाः (not in Monier-Williams), v. 14 तत्तपं कर्म संततिम्, v. 30 वनं, v. 56, v. 64 मदंशा, v. 65 मद्भंगो. v. 51 the second सो is taken of the mountain, the last throw of the Gaṅgā.
- 2026-12-23 · shiva-purana-033 (Pārvatī 22): clear misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 19 तपंस्तप्तुं → तपस्तप्तुं; v. 44 स्वारोपिताच्छुभान् → स्वारोपिताञ्छुभान्; v. 45 धर्म्मस् → घर्म्मस् (heat; translated so); v. 51 मुनीम् → मुनीन् (or मुनिम्; translated as a plural); v. 53 चितयामास → चिंतयामास; v. 71 तंदा → तदा; spacing only: vv. 39, 44, 47, 49, 58.
  Irregular, told in the note: v. 11 बध्वा, v. 23 गमनं प्रति, v. 24 विनाराध्य, v. 52 तपस्यन्त्या before c, v. 60 चिंतयती.
  Sense uncertain, marked "[?]": v. 19 पुरा यदि (the infinitive has no verb); v. 39 समुपस्थानिके (taken as 'at the place close by'); v. 54 येन … तेन नानुयाता (taken as 'since … not visited by him'). Open choices, told in the notes: v. 6 सादरम्, v. 37 तपसः, v. 39 मनसा … सह, v. 56 -अनुभावनः, v. 58 नारदतंत्र, v. 59 शिवस्य, v. 62 सम्मताः. The colophon's पार्वतीतपोव॰ is filled out as -वर्णनम्, a guess.
- 2026-12-23 · shiva-purana-044 (Kumāra 5): misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 23 जहुर्षुर् → जहृषुर्; v. 37 मदस्मितेन → मंदस्मितेन (the metre asks for it; translated so); v. 65 ब्राह्मांड- → ब्रह्मांड-. Perhaps: v. 43 वस्तुं (→ वस्त्रं?); v. 67 -स्यासि (as printed "you are", taken as an acclamation) → -स्यापि.
  v. 17 is one half-verse in the print; its division into two lines is ours, and the note says so.
  Wrongly divided or run together: vv. 18, 26, 32, 33, 36, 43, 52, 56. Irregular, told in the note: v. 2 मनोयायि with a masculine; v. 61 विरेचे (a perfect of vi-rac like pece).
  Sense uncertain, marked "[?]": v. 36 लीलयाकृतिम्, v. 43 वस्तुं, v. 64 वासयामास संग्रहम्, v. 67. v. 34 ऐकपद्येन taken as "together". v. 47: a second gift of a club, with no giver of its own.
- 2026-12-23 · shiva-purana-045 (Kumāra 6): misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 2 वै वै → वै; v. 7 काम → कामं; v. 15 विवुध- → विबुध-; v. 16 गणपस्याऽऽग- → गणयस्याऽऽग- (probable, from the sense; translated so); v. 19 साधुनां → साधूनां, यज्ञ → यज्ञं; v. 33 स्वामी वचनं → स्वामिवचनं. Perhaps: v. 29 श्रम → अश्रम (the opposite sense: the goat not tired). The emendations are ours; no other text was opened.
  Irregular, told in the note: v. 11 दीनानाथ, -विदब्रह्मा-; v. 12 -नाथो प्रभुः; v. 18 the genitive विघ्नकारिणाम्.
  Wrongly divided or run together: vv. 8, 14 (not in the note), 23.
  Sense uncertain, marked "[?]": v. 1 सूतिकाम् (taken as su-ūtikā, "fine play", with महोति- of 042; so too महासूतिकरो, v. 28), v. 14 सदक्षमानः (or sa dakṣamāṇaḥ), v. 15 वरार्च्यः, v. 20 निवेशसकलाऽवनः, v. 29.
- 2026-12-23 · shiva-purana-046 (Kumāra 7): misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 1 बभूबुर् → बभूवुर्; v. 2 कुर्वतो → कुर्वंतो; v. 10 -अंवुद- → -अंबुद-; v. 11 वल्गुन- → वल्गन-; v. 16 महाग्रभैः → महाप्रभैः (most likely; translated so); v. 29 असृङ्वहाः → असृग्वहाः. Perhaps: v. 9 सुरैर् of Tāraka's men; v. 21 वनोपमे → घनोपमे (translated as printed). The emendations are ours; no other text was opened.
  Irregular, told in the note: v. 4 समायांतं with a neuter; v. 5 the double avagraha; v. 8 जातसाध्वसाः against v. 7; v. 28 नृत्यमान-, शतशो उद्यत-; v. 30 बुभुजुः (the print's own footnote: परस्मैपदमार्षम्); v. 33 यं for यद्.
  Run together: vv. 11, 18, 30, 33.
  Sense uncertain, marked "[?]": v. 16, v. 21, v. 30 वटा- (a sort of bird in Monier-Williams).
- 2026-12-23 · shiva-purana-047 (Kumāra 8): misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 44 जघांनासुरम् → जघानासुरम्; v. 49 तश्च → तं च (most likely; translated so); v. 51 महावीरा → महावीरो. The emendations are ours; no other text was opened.
  Irregular, told in the note: v. 2 no word for "struck"; v. 35 सुमहत्कोपं and v. 48 सिंहनादं महत्कृत्वा; v. 37 the accusative रणम् (or taṃ raṇam, "that battle"); v. 39 ह्वासीत्; v. 52 बलवानुभौ.
  Wrongly divided or run together: vv. 10, 17, 18, 28.
  Sense uncertain, marked "[?]" in the note: v. 24 न वाच्यस्ते, v. 26 स्वामिवर्जिताम्, v. 39 ह्वासीत्.
- 2026-12-23 · shiva-purana-048 (Kumāra 9): misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 23 रसाख्यके → रमाख्यके, "called Rāma" (most likely; the idiomatic line follows it, the literal has "Rasa"); v. 26 एव → एवं (most likely; translated so); v. 43 उद्यस्य → उद्यम्य (most likely; translated so). The emendations are ours; no other text was opened.
  Irregular, told in the note: v. 7 महावीरो before t; v. 51 सगणश् for a plural; v. 54 yāvat twice.
  Run together or wrongly divided: vv. 10, 14, 26, 29, 32, 36, 42, 43, 44, 46, 50, 52 (not all told in the notes).
  Sense uncertain: v. 33 second line, marked "[?]" (the print's footnote supplies पापीयान्); v. 13 question or statement; v. 32 the reach of न.
- 2026-12-23 · shiva-purana-049 (Kumāra 10): misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 1 पदाम्वुजौ → पदाम्बुजौ; v. 36 कुंमारस्य → कुमारस्य; v. 39 मुंनीश्वर → मुनीश्वर; v. 52 जगामाथं → जगामाथ; colophon चतुर्थ → चतुर्थे. The emendations are ours; no other text was opened.
  Irregular, told in the note: v. 10 चिच्छिदुः for a dual; v. 13 सांत्वयन् with a feminine; v. 38 जिजीषवः; v. 41 an accusative with no verb ("having seen" supplied in brackets); v. 45 तुषितां.
  Run together: vv. 10 (not in the note), 15, 16, 21. Dots read as specks: vv. 15 (the least certain), 33, 36, 42.
  Sense uncertain, marked "[?]": v. 7 वैतालिकं, खेचरकं, पापं तं (taken as names of magic arts); v. 8 अन्योन्यं साधकौ.
- 2026-12-23 · shiva-purana-050 (Kumāra 11): misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 1 क्रौंच्चनामाचलो → क्रौंचनामाचलो; v. 8 शिवो → शिवं (most likely; translated so); v. 15 स्तंभेश्वराभिध लिंग → स्तंभेश्वराभिधं लिंगं; v. 27 अक्लिष्टवारिणी → अक्लिष्टकारिणी (most likely; the idiomatic line and the literal follow it). The emendations are ours; no other text was opened.
  Irregular, told in the note: v. 2 कोट्यायुत (the print's footnote calls the long vowel ārṣa); v. 12 गिरिराड् तदा; v. 29 no avagraha; v. 30 विजयं, वधं as neuters.
  Wrongly divided or run together: vv. 5, 6, 10, 22. Dots read as specks: vv. 4 (the one over द the least certain), 7, 10, 23.
  Sense uncertain: v. 12 तदारातिं (tadā arātim or tad-arāti), marked "[?]"; v. 32 सुयशो as a second object or in a compound.
- 2026-12-23 · shiva-purana-051 (Kumāra 12): misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: heading before v. 2 उचुः → ऊचुः (told in the note to v. 2); v. 3 शंकरंतात → शंकरतात; v. 53 इत्याज्ञप्तस् → इत्याज्ञप्तास्. The emendations are ours; no other text was opened.
  Irregular, told in the note: v. 27 नानाविधिः; v. 34 शाश्वते for a dative; v. 45 आप्याय for the causative; v. 46 स्म for स्मः; v. 52 भजंतु with यूयं; vv. 20 and 47 no finite verb.
  Run together: vv. 6 (told), 55 (told). Dots read as specks: vv. 3, 11, 12.
  Sense uncertain, marked "[?]": v. 25 कृत्वा मूर्ध्नि (perhaps घ्रात्वा); v. 41 संयमप्रणताय. Also v. 31 सनातनम् taken with āvāhanam.
- 2026-12-23 · shiva-purana-052 (Yuddha 1): misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 5 सनत्कुमारं → सनत्कुमारः (sense); v. 15 बुभूवुर् → बभूवुर्; v. 27 प्रसंन्नो → प्रसन्नो; v. 34 पचभिर् → पंचभिर्; v. 48 पुष्प संस्थिते → most likely पुष्यसंस्थिते; v. 54 एवमस्तीति → perhaps एवमस्त्विति; v. 55 कुत्र → most likely कुरु; v. 56 नारकपुत्राणां → तारकपुत्राणां; v. 60 पुत्रत्रयं → most likely पुरत्रयं; v. 66 फलाद्यैः → perhaps फलाढ्यैः. The emendations are ours; no other text was opened. The translation follows the corrected word in vv. 5, 15, 34, 48, 55, 56, 60; it follows the print in vv. 54, 66.
  Irregular, told in the note: v. 19 कर्षयामासुः with ṣ for ś; v. 27 मुने in Brahmā's speech; v. 32 समृत्यवः for an accusative; v. 39 स with तपः; v. 59 तेभ्यो सुरेभ्यश्च read as तेभ्योऽसुरेभ्यश्च.
  Wrongly divided: vv. 44, 48, 54, 65; run together: vv. 15, 23, 45, 58, 72, 75 (all told).
  Sense uncertain, marked "[?]": v. 17 आसाद्य देहं क्षौमेण (perhaps आच्छाद्य); v. 31 पांतु नः परिपंथिनः; v. 39 तद्गतं read as two words; v. 41 second line; v. 49 लीलाभ्रसंस्थिते; v. 51 मे कुहेलया; v. 68 समयादिशिकैः.
  `about` speaks of the chariot (chapter 8) and the burning (chapter 10) from the OCR only: read again when those chapters are established.
- 2026-12-23 · shiva-purana-053 (Yuddha 2): misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 43 व्यप्तिमतां → व्याप्तिमतां; v. 49 त्व → त्वं; v. 42 पुराणानां मकारो → perhaps पुराणानामकारो (akāra, as in the Gītā 10.33; the translation follows the print). The speaker line before v. 58 is set right in the text (print ऊचु; the pin check refuses it, the check was not changed; as in 023); told in the note to v. 58. The emendations are ours; no other text was opened.
  v. 55 is a half-verse, set in two lines (told). Wrongly divided or run together: vv. 9, 14, 27, 56 (all told). Dots read as specks: vv. 25 (under न), 43, 60 (the least certain).
  Irregular, told in the note: v. 4 परिक्षिप्ताखिलाः; v. 20 गुणवर्जिते for a dative; v. 46 युगः masculine; v. 58 सहितेन singular beside a plural; v. 60 गृह्णाति दारुणः singular, निवारितः without a noun.
  Read by sense: v. 22 विषादिने as viṣa-ādin, 'eater of poison'; v. 24 नारायणतनूद्भव as 'arisen from Nārāyaṇa's body'; v. 49 साधकानां of practices; v. 61 तदिच्छया as 'by their will'.
- 2026-12-23 · shiva-purana-054 (Yuddha 3): misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 25 सद → सदा; v. 33 भङ्त्वा → भङ्क्त्वा; v. 53 शिरसाधायश्वासितास् → शिरसाधायाश्वासितास्. Perhaps v. 24 सनातनम् (सनातनान् or सनातनः; translated as printed, "an eternal word", marked "[?]"). The emendations are ours; no other text was opened.
  Irregular, told in the note: v. 15 स्थास्यामहे (the print's footnote calls the middle voice ārṣa); v. 19 चिंतयेत् for a past; v. 32 गच्छन्तु beside शृणुत; v. 46 सुरारिणाम् with short i. Run together: vv. 10, 41, 53 (all told).
  Read by sense: v. 17 देवसंहतिः as 'destruction of the gods' (as if संहृतिः), marked "[?]"; v. 3 समयास् as sa-mayāḥ, 'with Maya'; v. 41 असुरपुंगवाः, though सुरपुंगवाः, an address, is possible; v. 12 दत्तं as gifts given in Tripura, not the boon; v. 40 ईशः as Śiva, though Viṣṇu himself is possible (told).
- 2026-12-23 · shiva-purana-055 (Yuddha 4): misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 4 तत्पुरस्संस्थिोऽथ → तत्पुरस्संस्थितोऽथ; v. 14 सफलश्च → सफलं च; v. 45 गच्छं → गच्छ; v. 50 धर्मे → धर्मं; v. 61 प्राप्स्यमि → प्राप्स्यसि. Perhaps v. 3 क्षीयमाणं (क्षिप्यमाणं; translated so, marked "[?]"), v. 34 तथा कीर्य (तथाचार्य; left as a name, "Kīrya [?]") and v. 50 दृष्ट्वा च (दृष्टाश्च). The emendations are ours; no other text was opened.
  Wrongly divided: v. 10 वर्णाश्रम विवर्जितम्; v. 19 मुण्डिं स्त्रिपुर°; v. 20 कलिर्या वत्स माव्रजेत् = कलिर्यावत्समाव्रजेत्, "until the Kali comes" (so there is no vatsa, 'child', in the line); the colophon. Run together: vv. 24, 32, 34, 35, 36, 38, 39.
  Irregular, told in the note: v. 8 भविष्यति with त्वं; v. 41 विदूयता (the print's footnote calls it ārṣa); v. 57 करणी for करणीया.
  Read by sense: v. 2 गुंफिपात्र, "woven bowl [?]"; v. 5 अच्युतं पूज्यं taken with "he spoke to" in v. 4; v. 23 हृदा with the order [?]; v. 33 आदिरूपं as "first of the names" [?].
- 2026-12-23 · shiva-purana-056 (Yuddha 5): misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 2 °दिभि → °दिभिः; v. 5 °पयन्तं → °पर्यन्तं; v. 11 ह्यैकेवेह → ह्येकैवेह; v. 12 संत्वेनेके → संत्वनेके; v. 42 कोऽधर्मः → कोऽधमः. Perhaps v. 9 निराहार° (निजाहार°, marked "[?]") and v. 13 निद्राभिर्भूत° (निद्राभिभूत°, marked "[?]"; translated as printed). The emendations are ours; no other text was opened. v. 1 मायी rests on a broken ī-sign.
  Wrongly divided: v. 5 आत्मैवै केश्वरस्, v. 41 श्ववाय सकृमीणां (both told). Run together: vv. 6, 36.
  Read by sense: v. 32 अग्निष्टोमीय (the quoted rule has अग्नीषोमीय); v. 35 वेदपरान् as "other than the Veda", marked "[?]"; v. 60 देवेश्वरादरात् as one compound, the lord being Brahmā.
- 2026-12-24 · shiva-purana-057 (Yuddha 6): misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 14 वच्यो → वाच्यो; v. 28 °धर्मांश्च → °धर्माश्च; v. 36 र्स्युर् → स्युर्; v. 39 °पुरश् → °पुटश्; v. 51 धनुर्बाप्पादिकं → धनुर्बाणादिकं; v. 53 प्रोचुंर् → प्रोचुर्. Perhaps v. 53 अद्य (अथ; translated as printed). The emendations are ours; no other text was opened.
  Irregular, told in the note: v. 20 व्यापिन् a vocative among accusatives; v. 32 नंदिशात् with short i; v. 52 योज्य for योजयित्वा; v. 54 रथादिका before तव. v. 9 is a half-verse without a verb, set in two lines. Run together: v. 43 कंटकाद्वैविशोधयेत्.
  Read by sense: v. 1 पौरे as "the townsmen" [?]; v. 4 भूरि as an adverb [?]; v. 32 नन्दीदत्तकरः as "his hand resting on Nandin" [?]; v. 34 सुरेश्वर said to Viṣṇu [?]; v. 36 as a question [?]; v. 45 मुनीन्द्रेशाः [?]; v. 47 हरिस्तेज as haris te 'ja, "unborn one", not a misprint; v. 50 तत्प्रकारः as an outfit of that kind [?].
- 2026-12-24 · shiva-purana-058 (Yuddha 7): misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 2 देवान्वितों → देवान्वितो; v. 12 वादिनम् → वादिनाम्; v. 19 हरि → हरिं; v. 32 जयेनानेन → जपेनानेन (translated as corrected); v. 37 रथ → रथं. The emendations are ours; no other text was opened.
  Read by sense: v. 3 गतसंभ्रमाः [?]; v. 8 the Daityas "who have come" [?]; v. 23 महदाराधनं as "worship of the great"; v. 24 सहसा [?]; v. 29 सविधिः as "with Vidhi".
- 2026-12-24 · shiva-purana-059 (Yuddha 8): misprints, as above: v. 1 परिमेशितुः → परमेशितुः; v. 10 अस्ताद्रिदद्रयाद्रिस्तु → अस्ताद्रिरुदयाद्रिस्तु; v. 13 युगान्तकोटितौ → युगान्तकोटी तौ; v. 14 वृद्धिस् → बुद्धिस्; v. 16 षडगान्य° → षडंगान्य°; v. 17 घटाः → घंटाः; v. 20 सरित → सरितः. Perhaps v. 13 भ्रमकाम° → धर्मकाम°; v. 22 मानसादिस् → मानसाद्रिस्. The emendations are ours; no other text was opened.
  Read by sense: v. 9 पुष्करं [?]; v. 12 घोणाः [?]; v. 14 नड्वलः [?] and तथा व्यक्तं as tathā 'vyaktam; v. 16–17 the division and बलाशया, वर्णपादास्तदाश्रमाः [?]; v. 19 पुष्कराद्याः as clouds [?]; v. 22 विषमः [?]; v. 27 अवशिष्टानि [?]; v. 28 अनीकं, वाजकाः [?].
- 2026-12-24 · shiva-purana-060 (Yuddha 9): misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 6 तस्मिन्नारोऽहतिरथं → तस्मिन्नारोहति रथं; v. 15 धींमतः → धीमतः; v. 18 यौ → यो; v. 21 परमिद → परमिदं; v. 24 °द्वध्वा → perhaps °द्बद्ध्वा [?]; v. 32 पुत्रत्रयं → पुरत्रयं (translated as corrected); v. 41 शरेणं → शरेण; v. 42 °द्भुतोनिः → °द्भुतोतिः [?]; v. 44 कारंण → कारणं, ह्येतदुष्टानां → ह्येतद्दुष्टानां. The emendations are ours; no other text was opened.
  Read by sense: v. 3 रथप्राकार° [?]; v. 8 धरणीधरः as Viṣṇu [?]; v. 25 देवेशो as Indra; v. 29 शालैः [?]; v. 32 विप्रेन्द्रा; v. 33 योगांस् as योगात् [?]; v. 37 सतीजहुश् [?].
- 2026-12-24 · shiva-purana-061 (Yuddha 10): misprints, as above: v. 3 दृष्टौं → दृष्टौ; v. 5 मुजकेशो → मुंजकेशो; v. 19 पुंराणि → पुराणि, विमुंचश्च → विमुंच च or विमुंचस्व; v. 38 विवुद्धाश् → विबुद्धाश्; v. 40 अविरुद्रं → अविरुद्धं. Perhaps v. 10 देवेश → देवेशे; v. 25 अभिला° → अभिजिद्° [?]. The emendations are ours; no other text was opened.
  Read by sense: v. 2 शीर्षं स्थानकम् [?]; v. 9 केचिदित्थं; vv. 22–23 given to the gods; v. 22 मीनातु [?]; v. 24 °विधिभिः as Brahmā [?]; v. 27 विमलापहः [?]; v. 32 [?]; v. 41 [?]; v. 43 [?].
- 2026-12-24 · shiva-purana-062 (Yuddha 11): misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 2 दग्धो → perhaps दग्धाः [?]; v. 7 महामयंकरं → महाभयंकरं; v. 18 तदाप्यपुरुषाय → the name Tatpuruṣa is wanted (translated so) [?]. The emendations are ours; no other text was opened.
  Read by sense: v. 14 ॐकाराय … आकारपरतारक [?]; v. 15 वरणप्रिय [?]; vv. 39–40 Śiva's words, not marked in the print.
- 2026-12-24 · shiva-purana-063 (Yuddha 12): misprints, as above: v. 5 ज्योतीरूपो → ज्योतीरूप; v. 28 शिववासा → perhaps शिवदासा [?]; v. 30 मतमेतं → मतमेतद्; v. 32 संग्रहीष्यति → संग्रहीष्यंति; v. 38 निवृतिं → निर्वृतिं. The emendations are ours; no other text was opened.
  Read by sense: v. 24 नो as naḥ, 'our' [?]; v. 31 °भावान्ममाज्ञया as °bhāvāt mama; v. 36 प्राकारो [?].
- 2026-12-24 · shiva-purana-064 (Sṛṣṭi 1): the print opens the Rudra Saṃhitā with श्रीगणेशाय नमः ॥ श्रीगौरीशंकराभ्यां नमः ॥ अथ द्वितीया रुद्रसंहिता प्रारभ्यते, before v. 1. Left out of the text, as the same salutations were at the head of the Yuddha Khaṇḍa (052); conventions.md does not speak of openings. The invocation verses 1–3 are in. For the reviewer: say if the note to v. 1 should quote them.
- 2026-12-24 · shiva-purana-064 (Sṛṣṭi 1), draft: the printer's salutations before v. 1 are told in English in the note to v. 1 and are not set in the text. v. 9 सर्वज्ञो stands before प्राप्तो where सर्वज्ञः is regular: published as printed, told in the note.
  Read by sense: v. 2 प्रकृतेरनादिम् as 'without beginning, before Nature' [?]; v. 3 विचष्टे without a relative; v. 15 परेभ्यः as 'to others'; v. 23 the three kinds of people; v. 24 औषधो as a masculine.
- 2026-12-24 · shiva-purana-065 (Sṛṣṭi 2), vv. 53–55, and shiva-purana-067 (Sṛṣṭi 4), vv. 26–27: the print puts a speaker line inside a verse (065 v. 54, 067 v. 27), and 065 v. 55 is a single half-line. The printed numbers are kept. The half before the speaker line stands as the third line of the verse before (as in 025), and the half-verses 065 vv. 54, 55 and 067 v. 27 are set on two lines each (as in 028 v. 24). No word is moved, and the notes say so.
- 2026-12-24 · shiva-purana-065 (Sṛṣṭi 2): misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 18 दग्धस्ते नाशु → दग्धस्तेनाशु; v. 31 तच्छत्वाशंकरः → तच्छ्रुत्वा शंकरः; v. 46 स्मृत्त्वा → स्मृत्वा. The emendations are ours; no other text was opened.
  Read by sense: v. 8 समधीर्महिषीसुतः [?]; v. 9 प्रपश्य as a gerund; v. 14 समधु प्रियः [?]; v. 30 स्वप्रभुं [?]; v. 46 स मदं [?]; v. 51 भक्तित्रिकं [?].
- 2026-12-24 · shiva-purana-066 (Sṛṣṭi 3): misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 23 स्ववृत्तांन्तम् → स्ववृत्तान्तम्; v. 27 स्वयंवरंचकरासौ → स्वयंवरं चकारासौ; v. 32 हरे → हरेः. The emendations are ours; no other text was opened.
  Read by sense: v. 21 स्ववशा as 'in my power'; v. 35 °सभापरा as sabhā aparā, or parā; v. 41 नारद रूपं as a compound; v. 47 प्रीतमानसा, perhaps अप्रीतमानसा [?].
- 2026-12-24 · shiva-purana-067 (Sṛṣṭi 4): misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 23 दुरक्तयः → दुरुक्तयः; v. 25 दाऽसोहं → दासोऽहं; v. 40 अहार्षित् → अहार्षीत्; v. 58 नास्येतिन्य मतिर् → नान्यस्येति मतिर् [?]; v. 75 शिब° → शिव°. v. 9 विष्णोविशेषतः is read as it stands (vocative). The emendations are ours; no other text was opened.
  Read by sense: v. 5 व्यङ्गं [?]; v. 10 °कारकः of Viṣṇu [?]; v. 11 स्वोक्तवेदप्रमाणकृत् [?]; v. 24 तेनाथ as te nātha; v. 55 तद्विधानां as the devoted [?].
- 2026-12-24 · shiva-purana-068 (Sṛṣṭi 5): misprints (README rule 5b), published as printed with the correction in the unit's note, because the build requires `t` to equal the established text: v. 12 क्षमेथा मघमद्य → क्षमेथामघमद्य; v. 16 ध्यायच्छिवम् → ध्यायञ्छिवम्; v. 18 कृताऽर्थो° → कृतार्थो°; v. 23 श्रुतवाहनम् → श्रुतवानहम् [?]. The emendations are ours; no other text was opened.
  Read by sense: v. 13 आदिशम् as an aside, 'as I ordained' [?]; v. 14 शिवापरतनोः as Rāma; v. 19 स मुदः सेव्यतां as समुदः सेव्य तां [?]; v. 29 'does not look on at the toil' [?].
- 2026-12-24 · shiva-purana-069 (Sṛṣṭi 6), established text: v. 25 ईश्वरस्स has a full-size dot high over the स (°स्सं if meant). Taken as stray ink, since the same kind of dot stands over v. 57 ज्ञानकर्ममयानि [?]. Misprints for the drafter are in drafts/shiva-purana-069/establish-log.md.
- 2026-12-24 · shiva-purana-055 (Yuddha 4), a later check of the published text; nothing was changed: the scheduled run of 23:05 UTC (23 December), whose claim had been taken over, finished its own two readings of the chapter after the part was published. They agree with the published text except in four verses (zooms of 4.5x):
  v. 14 published सफलश्च, read सफलञ्च (good sense: saphalaṃ ca). The ligature has a flat top stroke and is the one in पञ्चमे (n0497, ch. 3 colophon); the श्च of हरेश्च (v. 13), शिष्यैश्च (v. 21) and हरिश्चापि (v. 26) has the round loop of श. The note to v. 14, which calls it a misprint, would then go.
  v. 10 published तत्षोडश, read तत्पोडश (a misprint): no cross-stroke in the bowl, on the flattened last line of n0497.
  v. 50 published धर्मे, read धर्मं: the mark over र्म is shorter than the one in तद्धर्मे (v. 51, same line), but the line is flattened. Less certain.
  v. 61 published प्राप्स्यमि, read प्राप्स्यसि with a worn स. Less certain; the letter does look like म.
  Suggested: look at vv. 14 and 10 once more on the leaf, correct the established text and the two notes, and rebuild. Left for a decision, because the part is published and was not this firing's to rebuild.
- 2026-12-24 · shiva-purana-071 (Sṛṣṭi 11), vv. 24 and 63, and shiva-purana-072 (Sṛṣṭi 12), v. 9: single half-lines with their own numbers in the print. The printed numbers are kept and each half-verse is set on two lines (as in 028 v. 24). No word is moved. 072 v. 8 repeats a half-line of v. 7; it is kept.
- 2026-12-24 · shiva-purana-072 (Sṛṣṭi 12), v. 82: तिष्ठे° is read, not तिष्टे°; the two readers differed and the letter is worn, so it is not quite certain. Look at it again when the part is drafted.
- 2026-12-24 · shiva-purana-071 and 072: leaves n0146–n0152 were read from page images fetched from archive.org, because the repository's own copies had not arrived. Compare when they do.
- 2026-12-24 · shiva-purana-069 (Sṛṣṭi 6): misprints (README rule 5b), published as printed with the correction in the unit's note: v. 7 यच्छ्रुवा → यच्छ्रुत्या [?]; v. 17 परिकल्येति → परिकल्प्येति; v. 18 अमूर्ते → अमूर्तं [?]; v. 29 रमाणाभ्यां → रममाणाभ्यां (a syllable too many for the line); v. 33 यस्मिन्यस्य → यस्मिन्न्यस्य; v. 34 संवृणोत्वं ते → संवृणोत्वंते (the gap misplaced); v. 41 ततस्सपुरु श्शंभुं → ततस्स पुरुषश्शंभुं; v. 50 प्रबुद्धोः → प्रबुद्धो, यत्तव महा इति → यत्तन्मह इति [?]; v. 55 एतस्मिंन्नन्तरे → एतस्मिन्नन्तरे. The emendations are ours; no other text was opened.
  Read by sense: v. 6 अदृष्टत्वादि° [?]; v. 14 संज्ञासंज्ञोक्तितः [?]; v. 36 the second line [?]; v. 37 दशमेंऽगे [?]; v. 40 सुवर्णकृति° [?].
- 2026-12-24 · shiva-purana-070 (Sṛṣṭi 10): misprints (README rule 5b), published as printed with the correction in the unit's note: v. 8 तंस्य → तस्य; v. 14 जनाति → जानाति; v. 23 षड्भिच्छ्वास° → षड्भिरुच्छ्वास°; v. 36 दृष्टया → दृष्ट्या; v. 40 काय → कार्यं; v. 24 °च्छ्वासितानां → °च्छ्वसितानां. The emendations are ours; no other text was opened.
  Read by sense: v. 19 नररूपेण [?]; v. 20 the subject [?]; v. 24 of Sadāśiva [?].
- 2026-12-24 · shiva-purana-073 (Sṛṣṭi 13), vv. 82–83a: read partly from another copy. The last line of leaf n0155 runs into the fold of the 1955 scan and only the upper part of its letters shows. The words were read from the Nag Publishers reprint (leaf n68) and from a second, unidentified printing (jangamwadi-math collection, leaf n35), which agree; what shows on our leaf fits them. Neither copy is letter for letter our print, so spelling and spacing of this one line are not confirmed. A flat scan of the 1955 leaf would settle it.
- 2026-12-24 · shiva-purana-073, v. 74: printed in quotation marks and repeating v. 73 in another order. The verse is kept with its number, the marks are left out of the text and told in the note.
- 2026-12-24 · shiva-purana-073 to 076: leaves n0152–n0166 were read from page images fetched from archive.org, because the repository's own copies had not arrived. Compare when they do. For the drafter of 073: the notes on vv. 82 and 83 must tell the reader that this line was read partly from two other copies.
