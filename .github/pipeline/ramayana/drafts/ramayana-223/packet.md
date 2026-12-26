# Draft packet — ramayana-223: Triśiras killed (Araṇyakāṇḍa 27; Araṇyakāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
76 novel tokens (novel-forms.json), 90 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
खरं तु रामाभिमुखं प्रयान्तं वाहिनीपतिः
राक्षसस्त्रिशिरा नाम सन्निपत्येदमब्रवीत्

[śloka 2]
मां नियोजय विक्रान्त सन्निवर्तस्व साहसात्
पश्य रामं महाबाहुं संयुगे विनिपातितम्

[śloka 3]
प्रतिजानामि ते सत्यमायुधं चाहमालभे
यथा रामं वधिष्यामि वधार्हं सर्वरक्षसाम्

[śloka 4]
अहं वास्य रणे मृत्युरेष वा समरे मम
विनिवृत्य रणोत्साहान्मुहूर्तं प्राश्निको भव

[śloka 5]
प्रहृष्टो वा हते रामे जनस्थानं प्रयास्यसि
मयि वा निहते रामं संयुगायोपयास्यसि

[śloka 6]
खरस्त्रिशिरसा तेन मृत्युलोभात्प्रसादितः
गच्छ युध्येत्यनुज्ञातो राघवाभिमुखो ययौ

[śloka 7]
त्रिशिराश्च रथेनैव वाजियुक्तेन भास्वता
अभ्यद्रवद्रणे रामं त्रिशृङ्ग इव पर्वतः

[śloka 8]
शरधारासमूहान्स महामेघ इवोत्सृजन्
व्यसृजत्सदृशं नादं जलार्द्रस्य तु दुन्दुभेः

[śloka 9]
आगच्छन्तं त्रिशिरसं राक्षसं प्रेक्ष्य राघवः
धनुषा प्रतिजग्राह विधून्वन्सायकाञ्शितान्

[śloka 10]
स संप्रहारस्तुमुलो रामत्रिशिरसोर्महान्
बभूवातीव बलिनोः सिंहकुञ्जरयोरिव

[śloka 11]
ततस्त्रिशिरसा बाणैर्ललाटे ताडितस्त्रिभिः
अमर्षी कुपितो रामः संरब्धमिदमब्रवीत्

[śloka 12]
अहो विक्रमशूरस्य राक्षसस्येदृशं बलम्
पुष्पैरिव शरैर्यस्य ललाटेऽस्मि परिक्षतः

[śloka 13]
ममापि प्रतिगृह्णीष्व शरांश्चापगुणच्युतान्
एवमुक्त्वा तु संरब्धः शरानाशीविषोपमान्
त्रिशिरोवक्षसि क्रुद्धो निजघान चतुर्दश

[śloka 14]
चतुर्भिस्तुरगानस्य शरैः संनतपर्वभिः
न्यपातयत तेजस्वी चतुरस्तस्य वाजिनः

[śloka 15]
अष्टभिः सायकैः सूतं रथोपस्थान्न्यपातयत्
रामश्चिच्छेद बाणेन ध्वजं चास्य समुच्छ्रितम्

[śloka 16]
ततो हतरथात्तस्मादुत्पतन्तं निशाचरम्
बिभेद रामस्तं बाणैर्हृदये सोऽभवज्जडः

[śloka 17]
सायकैश्चाप्रमेयात्मा सामर्षस्तस्य रक्षसः
शिरांस्यपातयद्रामो वेगवद्भिस्त्रिभिः शितैः

[śloka 18]
स भूमौ रुधिरोद्गारी रामबाणाभिपीडितः
न्यपतत्पतितैः पूर्वं स्वशिरोभिर्निशाचरः

[śloka 19]
हतशेषास्ततो भग्ना राक्षसाः खरसंश्रयाः
द्रवन्ति स्म न तिष्ठन्ति व्याघ्रत्रस्ता मृगा इव

[śloka 20]
तान्खरो द्रवतो दृष्ट्वा निवर्त्य रुषितः स्वयम्
राममेवाभिदुद्राव राहुश्चन्द्रमसं यथा

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये आरण्यकाण्डे सप्तविंशः सर्गः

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
