# Draft packet — ramayana-069: Daśaratha comes to Mithilā (Bālakāṇḍa 69; Bālakāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
71 novel tokens (novel-forms.json), 90 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
ततो रात्र्यां व्यतीतायां सोपाध्यायः सबान्धवः
राजा दशरथो हृष्टः सुमन्त्रमिदमब्रवीत्

[śloka 2]
अद्य सर्वे धनाध्यक्षा धनमादाय पुष्कलम्
व्रजन्त्वग्रे सुविहिता नानारत्नसमन्विताः

[śloka 3]
चतुरङ्गं बलं चापि शीघ्रं निर्यातु सर्वशः
ममाज्ञासमकालं च यानयुग्यमनुत्तमम्

[śloka 4]
वसिष्ठो वामदेवश्च जाबालिरथ काश्यपः
मार्कण्डेयः सुदीर्घायुर्ऋषिः कात्यायनस्तथा

[śloka 5]
एते द्विजाः प्रयान्त्वग्रे स्यन्दनं योजयस्व मे
यथा कालात्ययो न स्याद्दूता हि त्वरयन्ति माम्

[śloka 6]
वचनात्तु नरेन्द्रस्य सा सेना चतुरङ्गिणी
राजानमृषिभिः सार्धं व्रजन्तं पृष्ठतोऽन्वगात्

[śloka 7]
गत्वा चतुरहं मार्गं विदेहानभ्युपेयिवान्
राजा तु जनकः श्रीमाञ्छ्रुत्वा पूजामकल्पयत्

[śloka 8]
ततो राजानमासाद्य वृद्धं दशरथं नृपम्
जनको मुदितो राजा हर्षं च परमं ययौ
उवाच च नरश्रेष्ठो नरश्रेष्ठं मुदान्वितः

[śloka 9]
स्वागतं ते महाराज दिष्ट्या प्राप्तोऽसि राघव
पुत्रयोरुभयोः प्रीतिं लप्स्यसे वीर्यनिर्जिताम्

[śloka 10]
दिष्ट्या प्राप्तो महातेजा वसिष्ठो भगवानृषिः
सह सर्वैर्द्विजश्रेष्ठैर्देवैरिव शतक्रतुः

[śloka 11]
दिष्ट्या मे निर्जिता विघ्ना दिष्ट्या मे पूजितं कुलम्
राघवैः सह संबन्धाद्वीर्यश्रेष्ठैर्महात्मभिः

[śloka 12]
श्वः प्रभाते नरेन्द्रेन्द्र निर्वर्तयितुमर्हसि
यज्ञस्यान्ते नरश्रेष्ठ विवाहमृषिसंमतम्

[śloka 13]
तस्य तद्वचनं श्रुत्वा ऋषिमध्ये नराधिपः
वाक्यं वाक्यविदां श्रेष्ठः प्रत्युवाच महीपतिम्

[śloka 14]
प्रतिग्रहो दातृवशः श्रुतमेतन्मया पुरा
यथा वक्ष्यसि धर्मज्ञ तत्करिष्यामहे वयम्

[śloka 15]
धर्मिष्ठं च यशस्यं च वचनं सत्यवादिनः
श्रुत्वा विदेहाधिपतिः परं विस्मयमागतः

[śloka 16]
ततः सर्वे मुनिगणाः परस्परसमागमे
हर्षेण महता युक्तास्तां निशामवसन्सुखम्

[śloka 17]
राजा च राघवौ पुत्रौ निशाम्य परिहर्षितः
उवास परमप्रीतो जनकेनाभिपूजितः

[śloka 18]
जनकोऽपि महातेजाः क्रियां धर्मेण तत्त्ववित्
यज्ञस्य च सुताभ्यां च कृत्वा रात्रिमुवास ह

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये बालकाण्ड एकोनसप्ततितमः सर्गः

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
