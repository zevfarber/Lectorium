# Draft packet — ramayana-064: Rambhā turned to stone (Bālakāṇḍa 64; Bālakāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
83 novel tokens (novel-forms.json), 88 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
सुरकार्यमिदं रम्भे कर्तव्यं सुमहत्त्वया
लोभनं कौशिकस्येह काममोहसमन्वितम्

[śloka 2]
तथोक्ता साप्सरा राम सहस्राक्षेण धीमता
ब्रीडिता प्राञ्जलिर्भूत्वा प्रत्युवाच सुरेश्वरम्

[śloka 3]
अयं सुरपते घोरो विश्वामित्रो महामुनिः
क्रोधमुत्सृजते घोरं मयि देव न संशयः

[śloka 4]
ततो हि मे भयं देव प्रसादं कर्तुमर्हसि
एवमुक्तस्तया राम रम्भया भीतया तदा
तामुवाच सहस्राक्षो वेपमानां कृताञ्जलिम्

[śloka 5]
मा भैषि रम्भे भद्रं ते कुरुष्व मम शासनम्

[śloka 6]
कोकिलो हृदयग्राही माधवे रुचिरद्रुमे
अहं कन्दर्पसहितः स्थास्यामि तव पार्श्वतः

[śloka 7]
त्वं हि रूपं बहुगुणं कृत्वा परमभास्वरम्
तमृषिं कौशिकं रम्भे भेदयस्व तपस्विनम्

[śloka 8]
सा श्रुत्वा वचनं तस्य कृत्वा रूपमनुत्तमम्
लोभयामास ललिता विश्वामित्रं शुचिस्मिता

[śloka 9]
कोकिलस्य तु शुश्राव वल्गु व्याहरतः स्वनम्
संप्रहृष्टेन मनसा तत एनामुदैक्षत

[śloka 10]
अथ तस्य च शब्देन गीतेनाप्रतिमेन च
दर्शनेन च रम्भाया मुनिः संदेहमागतः

[śloka 11]
सहस्राक्षस्य तत्कर्म विज्ञाय मुनिपुङ्गवः
रम्भां क्रोधसमाविष्टः शशाप कुशिकात्मजः

[śloka 12]
यन्मां लोभयसे रम्भे कामक्रोधजयैषिणम्
दशवर्षसहस्राणि शैली स्थास्यसि दुर्भगे

[śloka 13]
ब्राह्मणः सुमहातेजास्तपोबलसमन्वितः
उद्धरिष्यति रम्भे त्वां मत्क्रोधकलुषीकृताम्

[śloka 14]
एवमुक्त्वा महातेजा विश्वामित्रो महामुनिः
अशक्नुवन्धारयितुं क्रोधं संतापमागतः

[śloka 15]
तस्य शापेन महता रम्भा शैली तदाभवत्

[śloka 16]
वचः श्रुत्वा च कन्दर्पो महर्षेः स च निर्गतः

[śloka 17]
कोपेन सुमहातेजास्तपोपहरणे कृते
इन्द्रियैरजितै राम न लेभे शान्तिमात्मनः

[śloka 18]
बभूवास्य मनश्चिन्ता तपोपहरणे कृते

[śloka 19]
नैव क्रोधं गमिष्यामि न च वक्ष्ये कथंचन
अथवा नोच्छ्वसिष्यामि संवत्सरशतान्यपि

[śloka 20]
अहं विशोषयिष्यामि ह्यात्मानं विजितेन्द्रियः
तावद्यावद्धि मे प्राप्तं ब्राह्मण्यं तपसार्जितम्
अनुच्छ्वसन्नभुञ्जानस्तिष्ठेयं शाश्वतीः समाः

[śloka 21]
न हि मे तप्यमानस्य क्षयं यास्यन्ति मूर्तयः

[śloka 22]
एवं वर्षसहस्रस्य दीक्षां स मुनिपुङ्गवः
चकाराप्रतिमां लोके प्रतिज्ञां रघुनन्दन

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये बालकाण्डे चतुःषष्टितमः सर्गः

## units.json

{"about": "<only in the first sarga of a kāṇḍa or story group: two or three sentences that set the story>",
 "sentences": [{"t": "<one whole block, exactly as above>",
                "l": "<literal; one line of l per line of t>", "i": "<idiomatic>", "n": "<note>"}]}
One unit per block, in order (speaker lines and the colophon are units too; a speaker unit has l only).

## gloss.json (glosser, Sonnet)

{"<printed token, exactly as in novel-forms.json>": {"reading": "<IAST, sandhi undone, compound members hyphenated>",
     "morph": [{"lemma": "<dictionary stem; verbs by root with prefixes>", "gloss": "<meaning (form; sandhi on first occurrences)>"}, …]},
 "__broaden__": {"<known token>": "<added sense, appended to its last morph entry after ' · '>"}}
One morph entry per word or compound member inside the token, in order (गणास्ते → gaṇāḥ te: gaṇa, tad).
