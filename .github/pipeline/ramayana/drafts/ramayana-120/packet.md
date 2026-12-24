# Draft packet — ramayana-120: Kausalyā’s lament (Ayodhyākāṇḍa 43; Ayodhyākāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
84 novel tokens (novel-forms.json), 104 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
ततः समीक्ष्य शयने सन्नं शोकेन पार्थिवम्
कौसल्या पुत्रशोकार्ता तमुवाच महीपतिम्

[śloka 2]
राघवे नरशार्दूले विषमुप्त्वा विजिह्मताम्
विचरिष्यति कैकेयी निर्मुक्तेव हि पन्नगी

[śloka 3]
विवास्य रामं सुभगा लब्धकामा समाहिता
त्रासयिष्यति मां भूयो दुष्टाहिरिव वेश्मनि

[śloka 4]
अथ स्म नगरे रामश्चरन्भैक्षं गृहे वसेत्
कामकारो वरं दातुमपि दासं ममात्मजम्

[śloka 5]
पातयित्वा तु कैकेय्या रामं स्थानाद्यथेष्टतः
प्रदिष्टो रक्षसां भागः पर्वणीवाहिताग्निना

[śloka 6]
गजराजगतिर्वीरो महाबाहुर्धनुर्धरः
वनमाविशते नूनं सभार्यः सहलक्ष्मणः

[śloka 7]
वने त्वदृष्टदुःखानां कैकेय्यानुमते त्वया
त्यक्तानां वनवासाय का न्ववस्था भविष्यति

[śloka 8]
ते रत्नहीनास्तरुणाः फलकाले विवासिताः
कथं वत्स्यन्ति कृपणाः फलमूलैः कृताशनाः

[śloka 9]
अपीदानीं स कालः स्यान्मम शोकक्षयः शिवः
सभार्यं यत्सह भ्रात्रा पश्येयमिह राघवम्

[śloka 10]
सुप्त्वैवोपस्थितौ वीरौ कदायोध्यां गमिष्यतः
यशस्विनी हृष्टजना सूच्छ्रितध्वजमालिनी

[śloka 11]
कदा प्रेक्ष्य नरव्याघ्रावरण्यात्पुनरागतौ
नन्दिष्यति पुरी हृष्टा समुद्र इव पर्वणि

[śloka 12]
कदायोध्यां महाबाहुः पुरीं वीरः प्रवेक्ष्यति
पुरस्कृत्य रथे सीतां वृषभो गोवधूमिव

[śloka 13]
कदा प्राणिसहस्राणि राजमार्गे ममात्मजौ
लाजैरवकिरिष्यन्ति प्रविशन्तावरिंदमौ

[śloka 14]
प्रविशन्तौ कादायोध्यां द्रक्ष्यामि शुभकुण्डलौ
उदग्रायुधनिस्त्रिंशौ सशृङ्गाविव पर्वतौ

[śloka 15]
कदा सुमनसः कन्या द्विजातीनां फलानि च
प्रदिशन्त्यः पुरीं हृष्टाः करिष्यन्ति प्रदक्षिणम्

[śloka 16]
कदा परिणतो बुद्ध्या वयसा चामरप्रभः
अभ्युपैष्यति धर्मज्ञस्त्रिवर्ष इव लालयन्

[śloka 17]
निःसंशयं मया मन्ये पुरा वीर कदर्यया
पातुकामेषु वत्सेषु मातृणां शातिताः स्तनाः

[śloka 18]
साहं गौरिव सिंहेन विवत्सा वत्सला कृता
कैकेय्या पुरुषव्याघ्र बालवत्सेव गौर्बलात्

[śloka 19]
न हि तावद्गुणैर्जुष्टं सर्वशास्त्रविशारदम्
एकपुत्रा विना पुत्रमहं जीवितुमुत्सहे

[śloka 20]
न हि मे जीविते किंचित्सामर्थ्यमिह कल्प्यते
अपश्यन्त्याः प्रियं पुत्रं महाबाहुं महाबलम्

[śloka 21]
अयं हि मां दीपयते समुत्थितस्तनूजशोकप्रभवो हुताशनः
महीमिमां रश्मिभिरुद्धतप्रभो यथा निदाघे भगवान्दिवाकरः

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये अयोध्याकाण्डे त्रिचत्वारिंशः सर्गः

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
