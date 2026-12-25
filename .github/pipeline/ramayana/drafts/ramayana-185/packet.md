# Draft packet — ramayana-185: Jābāli’s argument (Ayodhyākāṇḍa 108; Ayodhyākāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
71 novel tokens (novel-forms.json), 93 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
आश्वासयन्तं भरतं जाबालिर्ब्राह्मणोत्तमः
उवाच रामं धर्मज्ञं धर्मापेतमिदं वचः

[śloka 2]
साधु राघव मा भूत्ते बुद्धिरेवं निरर्थिका
प्राकृतस्य नरस्येव ह्यार्यबुद्धेर्मनस्विनः

[śloka 3]
कः कस्य पुरुषो बन्धुः किमाप्यं कस्य केनचित्
यदेको जायते जन्तुरेक एव विनश्यति

[śloka 4]
तस्मान्माता पिता चेति राम सज्जेत यो नरः
उन्मत्त इव स ज्ञेयो नास्ति कश्चिद्धि कस्यचित्

[śloka 5]
यथा ग्रामान्तरं गच्छन्नरः कश्चित्क्वचिद्वसेत्
उत्सृज्य च तमावासं प्रतिष्ठेतापरेऽहनि

[śloka 6]
एवमेव मनुष्याणां पिता माता गृहं वसु
आवासमात्रं काकुत्स्थ सज्जन्ते नात्र सज्जनाः

[śloka 7]
पित्र्यं राज्यं परित्यज्य स नार्हसि नरोत्तम
आस्थातुं कापथं दुःखं विषमं बहुकण्टकम्

[śloka 8]
समृद्धायामयोध्यायामात्मानमभिषेचय
एकवेणीधरा हि त्वां नगरी संप्रतीक्षते

[śloka 9]
राजभोगाननुभवन्महार्हान्पार्थिवात्मज
विहर त्वमयोध्यायां यथा शक्रस्त्रिविष्टपे

[śloka 10]
न ते कश्चिद्दशरथस्त्वं च तस्य न कश्चन
अन्यो राजा त्वमन्यः स तस्मात्कुरु यदुच्यते

[śloka 11]
बीजमात्रं पिता जन्तोः शुक्लं रुधिरमेव च
संयुक्तमृतुमन्मात्रा पुरुषस्येह जन्म तत्

[śloka 12]
गतः स नृपतिस्तत्र गन्तव्यं यत्र तेन वै
प्रवृत्तिरेषा मर्त्यानां त्वं तु मिथ्या विहन्यसे

[śloka 13]
अर्थधर्मपरा ये ये तांस्ताञ्शोचामि नेतरान्
ते हि दुःखमिह प्राप्य विनाशं प्रेत्य भेजिरे

[śloka 14]
अष्टकापितृदैवत्यमित्ययं प्रसृतो जनः
अन्नस्योपद्रवं पश्य मृतो हि किमशिष्यति

[śloka 15]
यदि भुक्तमिहान्येन देहमन्यस्य गच्छति
दद्यात्प्रवसतः श्राद्धं न तत्पथ्यशनं भवेत्

[śloka 16]
दानसंवनना ह्येते ग्रन्था मेधाविभिः कृताः
यजस्व देहि दीक्षस्व तपस्तप्यस्व संत्यज

[śloka 17]
स नास्ति परमित्येव कुरु बुद्धिं महामते
प्रत्यक्षं यत्तदातिष्ठ परोक्षं पृष्ठतः कुरु

[śloka 18]
सतां बुद्धिं पुरस्कृत्य सर्वलोकनिदर्शिनीम्
राज्यं त्वं प्रतिगृह्णीष्व भरतेन प्रसादितः

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये अयोध्याकाण्डेऽष्टोत्तरशततमः सर्गः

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
