# Draft packet — ramayana-316: The monkeys set out (Kiṣkindhākāṇḍa 45; Kiṣkindhākāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
47 novel tokens (novel-forms.json), 89 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
सर्वांश्चाहूय सुग्रीवः प्लवगान्प्लवगर्षभः
समस्तानब्रवीद्भूयो रामकार्यार्थसिद्धये
एवमेतद्विचेतव्यं यन्मया परिकीर्तितम्

[śloka 2]
तदुग्रशासनं भर्तुर्विज्ञाय हरिपुङ्गवाः
शलभा इव संछाद्य मेदिनीं संप्रतस्थिरे

[śloka 3]
रामः प्रस्रवणे तस्मिन्न्यवसत्सहलक्ष्मणः
प्रतीक्षमाणस्तं मासं यः सीताधिगमे कृतः

[śloka 4]
उत्तरां तु दिशं रम्यां गिरिराजसमावृताम्
प्रतस्थे सहसा वीरो हरिः शतवलिस्तदा

[śloka 5]
पूर्वां दिशं प्रति ययौ विनतो हरियूथपः
ताराङ्गदादिसहितः प्लवगो मारुतात्मजः

[śloka 6]
अगस्त्यचरितामाशां दक्षिणां हरियूथपः
पश्चिमां तु भृशं घोरां सुषेणः प्लवगेश्वरः
प्रतस्थे हरिशार्दूलो दिशं वरुणपालिताम्

[śloka 7]
ततः सर्वा दिशो राजा चोदयित्वा यथातथम्
कपिसेनापतीन्मुख्यान्मुमोद सुखितःसुखम्

[śloka 8]
एवं संबोधिताः सर्वे राज्ञा वानरयूथपाः
स्वां स्वां दिशमभिप्रेत्य त्वरिताः संप्रतस्थिरे

[śloka 9]
आनयिष्यामहे सीतां हनिष्यामश्च रावणम्
नदन्तश्चोन्नदन्तश्च गर्जन्तश्च प्लवङ्गमाः
क्ष्वेलन्तो धावमानाश्च विनदन्तो महाबलाः

[śloka 10]
अहमेको हनिष्यामि प्राप्तं रावणमाहवे
ततश्चोन्मथ्य सहसा हरिष्ये जनकात्मजाम्

[śloka 11]
वेपमानां श्रमेणाद्य भवद्भिः स्थीयतामिति
एक एवाहरिष्यामि पातालादपि जानकीम्

[śloka 12]
विमथिष्याम्यहं वृक्षान्पातयिष्याम्यहं गिरीन्
धरणीं धारयिष्यामि क्षोभयिष्यामि सागरान्

[śloka 13]
अहं योजनसंख्यायाः प्लविता नात्र संशयः
शतं योजनसंख्यायाः शतं समधिकं ह्यहम्

[śloka 14]
भूतले सागरे वापि शैलेषु च वनेषु च
पातालस्यापि वा मध्ये न ममाच्छिद्यते गतिः

[śloka 15]
इत्येकैकं तदा तत्र वानरा बलदर्पिताः
ऊचुश्च वचनं तत्र हरिराजस्य सन्निधौ

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये किष्किन्धाकाण्डे पञ्चचत्वारिंशः सर्गः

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
