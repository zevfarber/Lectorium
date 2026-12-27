# Draft packet — ramayana-333: Niśākara's prophecy (Kiṣkindhākāṇḍa 62; Kiṣkindhākāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
44 novel tokens (novel-forms.json), 98 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
एवमुक्त्वा मुनिश्रेष्ठमरुदं दुःखितो भृशम्
अथ ध्यात्वा मुहूर्तं तु भगवानिदमब्रवीत्

[śloka 2]
पक्षौ च ते प्रपक्षौ च पुनरन्यौ भविष्यतः
प्राणाश्च चक्षुषी चैव विक्रमश्च बलं च ते

[śloka 3]
पुराणे सुमहत्कार्यं भविष्यति मया श्रुतम्
दृष्टं मे तपसा चैव श्रुत्वा च विदितं मम

[śloka 4]
राजा दशरथो नाम कश्चिदिक्ष्वाकुनन्दनः
तस्य पुत्रो महातेजा रामो नाम भविष्यति

[śloka 5]
अरण्यं च सह भ्रात्रा लक्ष्मणेन गमिष्यति
अस्मिन्नर्थे नियुक्तः सन्पित्रा सत्यपराक्रमः

[śloka 6]
नैर्ऋतो रावणो नाम तस्य भार्यां हरिष्यति
राक्षसेन्द्रो जनस्थानादवध्यः सुरदानवैः

[śloka 7]
सा च कामैः प्रलोभ्यन्ती भक्ष्यैर्भोज्यैश्च मैथिली
न भोक्ष्यति महाभागा दुःखे मग्ना यशस्विनी

[śloka 8]
परमान्नं तु वैदेह्या ज्ञात्वा दास्यति वासवः
यदन्नममृतप्रख्यं सुराणामपि दुर्लभम्

[śloka 9]
तदन्नं मैथिली प्राप्य विज्ञायेन्द्रादिदं त्विति
अग्रमुद्धृत्य रामाय भूतले निर्वपिष्यति

[śloka 10]
यदि जीवति मे भर्ता लक्ष्मणेन सह प्रभुः
देव त्वं गच्छतोर्वापि तयोरन्नमिदं त्विति

[śloka 11]
एष्यन्त्यन्वेषकास्तस्या रामदूताः प्लवंगमाः
आख्येया राममहिषी त्वया तेभ्यो विहंगम

[śloka 12]
सर्वथा हि न गन्तव्यमीदृशः क्व गमिष्यसि
देशकालौ प्रतीक्षस्व पक्षौ त्वं प्रतिपत्स्यसे

[śloka 13]
नोत्सहेयमहं कर्तुमद्यैव त्वां सपक्षकम्
इहस्थस्त्वं तु लोकानां हितं कार्यं करिष्यसि

[śloka 14]
त्वयापि खलु तत्कार्यं तयोश्च नृपपुत्रयोः
ब्राह्मणानां सुराणां च मुनीनां वासवस्य च

[śloka 15]
इच्छाम्यहमपि द्रष्टुं भ्रातरौ रामलक्ष्मणौ
नेच्छे चिरं धारयितुं प्राणांस्त्यक्ष्ये कलेवरम्
महर्षिस्त्वब्रवीदेवं दृष्टतत्त्वार्थदर्शनः

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये किष्किन्धाकाण्डे द्विषष्टितमः सर्गः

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
