# Draft packet — ramayana-332: Saṃpāti's flight to the sun (Kiṣkindhākāṇḍa 61; Kiṣkindhākāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
67 novel tokens (novel-forms.json), 79 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
ततस्तद्दारुणं कर्म दुष्करं साहसात्कृतम्
आचचक्षे मुनेः सर्वं सूर्यानुगमनं तदा

[śloka 2]
भगवन्व्रणयुक्तत्वाल्लज्जया व्याकुलेन्द्रियः
परिश्रान्तो न शक्नोमि वचनं प्रतिभाषितुम्

[śloka 3]
अहं चैव जटायुश्च संघर्षाद्दर्पमोहितौ
आकाशं पतितौ वीरौ जिज्ञासन्तौ पराक्रमम्

[śloka 4]
कैलासशिखरे बद्ध्वा मुनीनामग्रतः पणम्
रविः स्यादनुयातव्यो यावदस्तं महागिरिम्

[śloka 5]
अथावां युगपत्प्राप्तावपश्याव महीतले
रथचक्रप्रमाणानि नगराणि पृथक्पृथक्

[śloka 6]
क्वचिद्वादित्रघोषांश्च ब्रह्मघोषांश्च शुश्रुवः
गायन्तीश्चाङ्गना बह्वीः पश्यावो रक्तवाससः

[śloka 7]
तूर्णमुत्पत्य चाकाशमादित्यपथमाश्रितौ
आवामालोकयावस्तद्वनं शाद्वलसंनिभम्

[śloka 8]
उपलैरिव संछन्ना दृश्यते भूः शिलोच्चयैः
आपगाभिश्च संवीता सूत्रैरिव वसुन्धरा

[śloka 9]
हिमवांश्चैव विन्ध्यश्च मेरुश्च सुमहान्नगः
भूतले संप्रकाशन्ते नागा इव जलाशये

[śloka 10]
तीव्रः स्वेदश्च खेदश्च भयं चासीत्तदाऽऽवयोः
समाविशति मोहश्च तमो मूर्छा च दारुणा

[śloka 11]
न दिग्विज्ञायते याम्या नाग्नेया न च वारुणी
युगान्ते नियतो लोको हतो दग्ध इवाग्निना

[śloka 12]
मनश्च मे हतं भूयः संनिवर्त्य तु संश्रयम्
यत्नेन महता ह्यस्मिन्पुनः संधाय चक्षुषि
यत्नेन महता भूयो रविः समवलोकितः

[śloka 13]
तुल्यः पृथ्वीप्रमाणेन भास्करः प्रतिभाति नौ

[śloka 14]
जटायुर्मामनापृच्छ्य निपपात महीं ततः
तं दृष्ट्वा तूर्णमाकाशादात्मानं मुक्तवानहम्

[śloka 15]
पक्षाभ्यां च मया गुप्तो जटायुर्न प्रदह्यते
प्रमादात्तत्र निर्दग्धः पतन्वायुपथादहम्

[śloka 16]
आशङ्के तं निपतितं जनस्थाने जटायुषम्
अहं तु पतितो विन्ध्ये दग्धपक्षो जडीकृतः

[śloka 17]
राज्येन हीनो भ्रात्रा च पक्षाभ्यां विक्रमेण च
सर्वथा मर्तुमेवेच्छन्पतिष्ये शिखराद्गिरेः

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये किष्किन्धाकाण्ड एकषष्टितमः सर्गः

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
