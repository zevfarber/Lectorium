# Draft packet — ramayana-124: The people wake and go home (Ayodhyākāṇḍa 47; Ayodhyākāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
75 novel tokens (novel-forms.json), 94 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
प्रभातायां तु शर्वर्यां पौरास्ते राघवं विना
शोकोपहतनिश्चेष्टा बभूवुर्हतचेतसः

[śloka 2]
शोकजाश्रुपरिद्यूना वीक्षमाणास्ततस्ततः
आलोकमपि रामस्य न पश्यन्ति स्म दुःखिताः

[śloka 3]
ते विषादार्तवदना रहितास्तेन धीमता
कृपणाः करुणा वाचो वदन्ति स्म मनस्विनः

[śloka 4]
धिगस्तु खलु निद्रां तां ययापहृतचेतसः
नाद्य पश्यामहे रामं पृथूरस्कं महाभुजम्

[śloka 5]
कथं नाम महाबाहुः स तथा ऽवितथक्रियः
भक्तं जनं परित्यज्य प्रवासं राघवो गतः

[śloka 6]
यो नः सदा पालयति पिता पुत्रानिवौरसान्
कथं रघूणां स श्रेष्ठस्त्यक्त्वा नो विपिनं गतः

[śloka 7]
इहैव निधनं यामो महाप्रस्थानमेव वा
रामेण रहितानां हि किमर्थं जीवितं हि नः

[śloka 8]
सन्ति शुष्काणि काष्ठानि प्रभूतानि महान्ति च
तैः प्रज्वाल्य चितां सर्वे प्रविशामोथ पावकं

[śloka 9]
किं वक्ष्यामो महाबाहुरनसूयः प्रियंवदः
नीतः स राघवोऽस्माभिरिति वक्तुं कथं क्षमम्

[śloka 10]
सा नूनं नगरी दीना दृष्ट्वास्मान्राघवं विना
भविष्यति निरानन्दा सस्त्रीबालवयोधिका

[śloka 11]
निर्यातास्तेन वीरेण सह नित्यं जितात्मना
विहीनास्तेन च पुनः कथं पश्याम तां पुरीम्

[śloka 12]
इतीव बहुधा वाचो बाहुमुद्यम्य ते जनाः
विलपन्ति स्म दुःखार्ता विवत्सा इव धेनवः

[śloka 13]
ततो मार्गानुसारेण गत्वा किंचित्क्षणं पुनः
मार्गनाशाद्विषादेन महता समभिप्लुताः

[śloka 14]
रथस्य मार्गनाशेन न्यवर्तन्त मनस्विनः
किमिदं किं करिष्यामो दैवेनोपहता इति

[śloka 15]
ततो यथागतेनैव मार्गेण क्लान्तचेतसः
अयोध्यामगमन्सर्वे पुरीं व्यथितसज्जनाम्

[śloka 16]
आलोक्य नगरीं तां च क्षयव्याकुलमानसाः
अवर्तयन्त तेऽश्रूणि नयनैः शोकपीडितैः

[śloka 17]
एषा रामेण नगरी रहिता नातिशोभते
आपगा गरुडेनेव ह्रदादुद्धृतपन्नगा

[śloka 18]
चन्द्रहीनमिवाकाशं तोयहीनमिवार्णवम्
अपश्यन्निहतानन्दं नगरं ते विचेतसः

[śloka 19]
ते तानि वेश्मानि महाधनानि दुःखेन दुःखोपहता विशन्तः
नैव प्रजज्ञुः स्वजनं जनं वा निरीक्षमाणाः प्रविनष्टहर्षाः

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये अयोध्याकाण्डे सप्तचत्वारिंशः सर्गः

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
