# Draft packet — ramayana-025: Tāṭakā's story; Viśvāmitra bids Rāma kill her (Bālakāṇḍa 25; Bālakāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
123 novel tokens (novel-forms.json), 58 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
अथ तस्याप्रमेयस्य मुनेर्वचनमुत्तमम्
श्रुत्वा पुरुषशार्दूलः प्रत्युवाच शुभां गिरम्

[śloka 2]
अल्पवीर्या यदा यक्षाः श्रूयन्ते मुनिपुङ्गव
कथं नागसहस्रस्य धारयत्यबला बलम्

[śloka 3]
इत्युक्तवचनं श्रुत्वा राघवस्यामितौजसः
विश्वामित्रोऽब्रवीद्वाक्यं शृणु येन बलोत्तरा
वरदानकृतं वीर्यं धारयत्यबला बलम्

[śloka 4]
पूर्वमासीन्महायक्षः सुकेतुर्नाम वीर्यवान्
अनपत्यः शुभाचारः स च तेपे महत्तपः

[śloka 5]
पितामहस्तु सुप्रीतस्तस्य यक्षपतेस्तदा
कन्यारत्नं ददौ राम ताटकां नाम नामतः

[śloka 6]
ददौ नागसहस्रस्य बलं चास्याः पितामहः
न त्वेव पुत्रं यक्षाय ददौ ब्रह्मा महायशाः

[śloka 7]
तां तु जातां विवर्धन्तीं रूपयौवनशालिनीम्
जम्भपुत्राय सुन्दाय ददौ भार्यां यशस्विनीम्

[śloka 8]
कस्यचित्त्वथ कालस्य यक्षी पुत्रमजायत
मारीचं नाम दुर्धर्षं यः शापाद्राक्षसोऽभवत्

[śloka 9]
सुन्दे तु निहते राम सागस्त्यं मुनिपुङ्गवम्
ताटका सह पुत्रेण प्रधर्षयितुमिच्छति

[śloka 10]
भक्षार्थं जातसंरम्भा गर्जन्ती साभ्यधावत

[śloka 11]
आपतन्तीं तु तां दृष्ट्वा अगस्त्यो भगवानृषिः
राक्षसत्वं भजस्वेति मारीचं व्याजहार सः

[śloka 12]
अगस्त्यः परमक्रुद्धस्ताटकामपि शप्तवान्

[śloka 13]
पुरुषादी महायक्षी विरूपा विकृतानना
इदं रूपं विहायाथ दारुणं रूपमस्तु ते

[śloka 14]
सैषा शापकृतामर्षा ताटका क्रोधमूर्च्छिता
देशमुत्सादयत्येनमगस्त्यचरितं शुभम्

[śloka 15]
एनां राघव दुर्वृत्तां यक्षीं परमदारुणाम्
गोब्राह्मणहितार्थाय जहि दुष्टपराक्रमाम्

[śloka 16]
न ह्येनां शापसंस्पृष्टां कश्चिदुत्सहते पुमान्
निहन्तुं त्रिषु लोकेषु त्वामृते रघुनन्दन

[śloka 17]
न हि ते स्त्रीवधकृते घृणा कार्या नरोत्तम
चातुर्वर्ण्यहितार्थाय कर्तव्यं राजसूनुना

[śloka 18]
नृशंसमनृशंसं वा प्रजारक्षणकारणात्
पातकं वा सदोषं वा कर्तव्यं रक्षता सता

[śloka 19]
राज्यभारनियुक्तानामेष धर्मः सनातनः
अधर्म्यां जहि काकुत्स्थ धर्मो ह्यस्या न विद्यते

[śloka 20]
श्रूयते हि पुरा शक्रो विरोचनसुतां नृप
पृथिवीं हन्तुमिच्छन्तीं मन्थरामभ्यसूदयत्

[śloka 21]
विष्णुना च पुरा राम भृगुपत्नी दृढव्रता
अनिन्द्रं लोकमिच्छन्ती काव्यमाता निषूदिता

[śloka 22]
एतैश्चान्यैश्च बहुभी राजपुत्र महात्मभिः
अधर्मसहिता नार्यो हताः पुरुषसत्तमैः
तस्मादेनां घृणां त्यक्त्वा जहि मच्छासनान्नृप

[colophon]
इत्यर्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये बालकाण्डे पञ्चविंशः सर्गः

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
