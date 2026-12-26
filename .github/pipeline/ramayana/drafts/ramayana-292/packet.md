# Draft packet — ramayana-292: Hanumān tries to console Tārā (Kiṣkindhākāṇḍa 21; Kiṣkindhākāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
64 novel tokens (novel-forms.json), 71 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
ततो निपतितां तारां च्युतां तारामिवाम्बरात्
शनैराश्वासयामास हनुमान्हरियूथपः

[śloka 2]
गुणदोषकृतं जन्तुः स्वकर्मफलहेतुकम्
अव्यग्रस्तदवाप्नोति सर्वं प्रेत्य शुभाशुभम्

[śloka 3]
शोच्या शोचसि कं शोच्यं दीनं दीनानुकम्पसे
कस्य को वा नु शोच्योस्ति देहेस्मिन्बुद्बुदोपमे

[śloka 4]
अङ्गदस्तु कुमारोऽयं द्रष्टव्यो जीवपुत्रया
आयत्यां च विधेयानि समर्थान्यस्य चिन्तय

[śloka 5]
जानास्यानियतामेवं भूतानामागतिं गतिम्
तस्माच्छुभं हि कर्तव्यं पण्डितेनैहलौकिकम्

[śloka 6]
यस्मिन्हरिसहस्राणि प्रयुतान्यर्बुदानि च
वर्तयन्ति कृतांशानि सोऽयं दिष्टान्तमागतः

[śloka 7]
यदयं न्यायदृष्टार्थः सामदानक्षमापरः
गतो धर्मजितां भूमिं नैनं शोचितुमर्हसि

[śloka 8]
सर्वे हि हरिशार्दूलाः पुत्रश्चायं तवाङ्गदः
इदं हर्यृक्षराज्यं च त्वत्सनाथमनिन्दिते

[śloka 9]
ताविमौ शोकसंतापौ शनैः प्रेरय भामिनि
त्वया परिगृहीतोऽयमङ्गदः शास्तु मेदिनीम्

[śloka 10]
संततिश्च यथा दृष्टा कृत्यं यच्चापि सांप्रतम्
राज्ञस्तत्क्रियतां तावदेष कालस्य निश्चयः

[śloka 11]
संस्कार्यो हरिराजश्च अङ्गदश्चाभिषिच्यताम्
सिंहासनगतं पुत्रं पश्यन्ती शान्तिमेष्यसि

[śloka 12]
सा तस्य वचनं श्रुत्वा भर्तृव्यसनपीडिता
अब्रवीदुत्तरं तारा हनुमन्तमवस्थितम्

[śloka 13]
अङ्गदप्रतिरूपाणां पुत्राणामेकतः शतम्
हतस्याप्यस्य वीरस्य गात्रसंश्लेषणं वरम्

[śloka 14]
न चाहं हरिराजस्य प्रभवाम्यङ्गदस्य वा
पितृव्यस्तस्य सुग्रीवः सर्वकार्येष्वनन्तरः

[śloka 15]
न ह्येषा बुद्धिरास्थेया हनुमन्नङ्गदं प्रति
पिता हि बन्धुः पुत्रस्य न माता हरिसत्तम

[śloka 16]
न हि मम हरिराजसंश्रयात्क्षमतरमस्ति परत्र चेह वा
अभिमुखहतवीरसेवितं शयनमिदं मम सेवितुं क्षमम्

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये किष्किन्धाकाण्ड एकविंशः सर्गः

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
