# Draft packet — ramayana-258: Rāma laments and will not go home without Sītā (Araṇyakāṇḍa 62; Araṇyakāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
70 novel tokens (novel-forms.json), 114 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
सीतामपश्यन्धर्मात्मा कामोपहतचेतनः
विललाप महाबाहू रामः कमललोचनः

[śloka 2]
पश्यन्निव स तां सीतामपश्यन्मदनार्दितः
उवाच राघवो वाक्यं विलापाश्रयदुर्वचम्

[śloka 3]
त्वमशोकस्य शाखाभिः पुष्पप्रियतया प्रिये
आवृणोषि शरीरं ते मम शोकविवर्धनी

[śloka 4]
कदलीकाण्डसदृशौ कदल्या संवृतावुभौ
ऊरू पश्यामि ते देवि नासि शक्ता निगूहितुम्

[śloka 5]
कर्णिकारवनं भद्रे हसन्ती देवि सेवसे
अलं ते परिहासेन मम बाधावहेन वै

[śloka 6]
परिहासेन किं सीते परिश्रान्तस्य मे प्रिये
अयं स परिहासोऽपि साधु देवि न रोचते

[śloka 7]
विशेषेणाश्रमस्थाने हासोऽयं न प्रशस्यते
अवगच्छामि ते शीलं परिहासप्रियं प्रिये
आगच्छ त्वं विशालाक्षि शून्योऽयमुटजस्तव

[śloka 8]
सुव्यक्तं राक्षसैः सीता भक्षिता वा हृतापि वा
नहि सा विलपन्तं मामुपसंप्रैति लक्ष्मण

[śloka 9]
एतानि मृगयूथानि साश्रुनेत्राणि लक्ष्मण
शंसन्तीव हि वैदेहीं भक्षितां रजनीचरैः

[śloka 10]
हा ममार्ये क्व यातासि हा साध्वि वरवर्णिनि
हा सकामा त्वया देवी कैकेयी सा भविष्यति

[śloka 11]
सीतया सह निर्यातो विना सीतामुपागतः
कथं नाम प्रवेक्ष्यामि शून्यमन्तःपुरं पुनः

[śloka 12]
निर्वीर्य इति लोको मां निर्दयश्चेति वक्ष्यति
कातरत्वं प्रकाशं हि सीतापनयनेन मे

[śloka 13]
निवृत्तवनवासश्च जनकं मिथिलाधिपम्
कुशलं परिपृच्छन्तं कथं शक्ष्ये निरीक्षितुम्

[śloka 14]
विदेहराजो नूनं मां दृष्ट्वा विरहितं तया
सुतास्नेहेन संतप्तो मोहस्य वशमेष्यति

[śloka 15]
अथ वा न गमिष्यामि पुरीं भरतपालिताम्
स्वर्गोपि सीतया हीनः शून्य एव मतो मम

[śloka 16]
मामिहोत्सृज्य हि वने गच्छायोध्यां पुरीं शुभाम्
न त्वहं तां विना सीतां जीवेयं हि कथंचन

[śloka 17]
गाढमाश्लिष्य भरतो वाच्यो मद्वचनात्त्वया
अनुज्ञातोऽसि रामेण पालयेति वसुंधराम्

[śloka 18]
अम्बा च मम कैकेयी सुमित्रा च त्वया विभो
कौसल्या च यथान्यायमभिवाद्या ममाज्ञया

[śloka 19]
रक्षणीया प्रयत्नेन भवता सूक्तकारिणा

[śloka 20]
सीतायाश्च विनाशोऽयं मम चामित्रकर्शन
विस्तरेण जनन्या मे विनिवेद्यस्त्वया भवेत्

[śloka 21]
इति विलपति राघवे सुदीने वनमुपगम्य तया विना सुकेश्या
भयविकलमुखस्तु लक्ष्मणोपि व्यथितमना भृशमातुरो बभूव

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये आरण्यकाण्डे द्विषष्टितमः सर्गः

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
