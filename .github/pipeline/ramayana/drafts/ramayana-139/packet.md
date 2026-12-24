# Draft packet — ramayana-139: Daśaratha asks Kausalyā’s pardon (Ayodhyākāṇḍa 62; Ayodhyākāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
70 novel tokens (novel-forms.json), 110 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
एवं तु क्रुद्धया राजा राममात्रा सशोकया
श्रावितः परुषं वाक्यं चिन्तयामास दुःखितः

[śloka 2]
चिन्तयित्वा स च नृपो मुमोह व्याकुलेन्द्रियः
अथ दीर्घेण कालेन संज्ञामाप परंतपः

[śloka 3]
स संज्ञामुपलभ्यैव दीर्घमुष्णं च निःश्वसन्
कौसल्यां पार्श्वतो दृष्ट्वा पुनश्चिन्तामुपागमत्

[śloka 4]
तस्य चिन्तयमानस्य प्रत्यभात्कर्म दुष्कृतम्
यदनेन कृतं पूर्वमज्ञानाच्छब्दवेधिना

[śloka 5]
अमनास्तेन शोकेन रामशोकेन च प्रभुः
द्वाभ्यामपि महाराजः शोकाभ्यामन्वतप्यत

[śloka 6]
दह्यमानः स शोकाभ्यां कौसल्यामाह भूपतिः
वेपमानोऽञ्जलिं कृत्वा प्रसादार्थमवाङ्मुखः

[śloka 7]
प्रसादये त्वां कौसल्ये रचितोऽयं मयाञ्जलिः
वत्सला चानृशंसा च त्वं हि नित्यं परेष्वपि

[śloka 8]
भर्ता तु खलु नारीणां गुणवान्निर्गुणोऽपि वा
धर्मं विमृशमानानां प्रत्यक्षं देवि दैवतम्

[śloka 9]
सा त्वं धर्मपरा नित्यं दृष्टलोकपरावरा
नार्हसे विप्रियं वक्तुं दुःखितापि सुदुःखितम्

[śloka 10]
तद्वाक्यं करुणं राज्ञः श्रुत्वा दीनस्य भाषितम्
कौसल्या व्यसृजद्बाष्पं प्रणालीव नवोदकम्

[śloka 11]
सा मूर्ध्नि बध्वा रुदती राज्ञः पद्ममिवाञ्जलिम्
संभ्रमादब्रवीत्त्रस्ता त्वरमाणाक्षरं वचः

[śloka 12]
प्रसीद शिरसा याचे भूमौ निपतितास्मि ते
याचितास्मि हता देव हन्तव्याहं न हि त्वया

[śloka 13]
नैषा हि सा स्त्री भवति श्लाघनीयेन धीमता
उभयोर्लोकयोर्वीर पत्या या संप्रसाद्यते

[śloka 14]
जानामि धर्मं धर्मज्ञ त्वां जाने सत्यवादिनम्
पुत्रशोकार्तया तत्तु मया किमपि भाषितम्

[śloka 15]
शोको नाशयते धैर्यं शोको नाशयते श्रुतम्
शोको नाशयते सर्वं नास्ति शोकसमो रिपुः

[śloka 16]
शक्य आपतितः सोढुं प्रहारो रिपुहस्ततः
सोढुमापतितः शोकः सुसूक्ष्मोऽपि न शक्यते

[śloka 17]
वनवासाय रामस्य पञ्चरात्रोऽद्य गण्यते
यः शोकहतहर्षायाः पञ्चवर्षोपमो मम

[śloka 18]
तं हि चिन्तयमानायाः शोकोऽयं हृदि वर्धते
नदीनामिव वेगेन समुद्रसलिलं महत्

[śloka 19]
एवं हि कथयन्त्यास्तु कौसल्यायाः शुभं वचः
मन्दरश्मिरभूत्सूर्यो रजनी चाभ्यवर्तत

[śloka 20]
तथा प्रसादितो वाक्यैर्देव्या कौसल्यया नृपः
शोकेन च समाक्रान्तो निद्राया वशमेयिवान्

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये अयोध्याकाण्डे द्विषष्टितमः सर्गः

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
