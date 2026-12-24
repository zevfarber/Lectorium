# Draft packet — ramayana-175: Bharata looks for the hermitage (Ayodhyākāṇḍa 98; Ayodhyākāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
54 novel tokens (novel-forms.json), 89 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
निवेश्य सेनां तु विभुः पद्भ्यां पादवतां वरः
अभिगन्तुं स काकुत्स्थमियेष गुरुवर्तकम्

[śloka 2]
निविष्टमात्रे सैन्ये तु यथोद्देशं विनीतवत्
भरतो भ्रातरं वाक्यं शत्रुघ्नमिदमब्रवीत्

[śloka 3]
क्षिप्रं वनमिदं सौम्य नरसङ्घैः समंततः
लुब्धैश्च सहितैरेभिस्त्वमन्वेषितुमर्हसि

[śloka 4]
गुहो ज्ञातिसहस्रेण शरचापासिधारिणा
समन्वेषतु काकुत्स्थावस्मिन्परिवृतः स्वयम्

[śloka 5]
अमात्यैः सह पौरैश्च गुरुभिश्च द्विजातिभिः
वनं सर्वं चरिष्यामि पद्भ्यां परिवृतः स्वयम्

[śloka 6]
यावन्न रामं द्रक्ष्यामि लक्ष्मणं वा महाबलम्
वैदेहीं वा महाभागां न मे शान्तिर्भविष्यति

[śloka 7]
यावन्न चन्द्रसंकाशं द्रक्ष्यामि शुभमाननम्
भ्रातुः पद्मपलाशाक्षं न मे शान्तिर्भविष्यति

[śloka 8]
यावन्न चरणौ भ्रातुः पार्थिवव्यञ्जनान्वितौ
शिरसा धारयिष्यामि न मे शान्तिर्भविष्यति

[śloka 9]
यावन्न राज्ये राज्यार्हः पितृपैतामहे स्थितः
अभिषेकजलक्लिन्नो न मे शान्तिर्भविष्यति

[śloka 10]
सिद्धार्थः खलु सौमित्रिर्यश्चन्द्रविमलोपमम्
मुखं पश्यति रामस्य राजीवाक्षं महाद्युति

[śloka 11]
कृतकृत्या महाभागा वैदेही जनकात्मजा
भर्तारं सागरान्तायाः पृथिव्या यानुगच्छति

[śloka 12]
सुभगश्चित्रकूटोऽसौ गिरिराजोपमो गिरिः
यस्मिन्वसति काकुत्स्थः कुबेर इव नन्दने

[śloka 13]
कृतकार्यमिदं दुर्गं वनं व्यालनिषेवितम्
यदध्यास्ते महातेजा रामः शस्त्रभृतां वरः

[śloka 14]
एवमुक्त्वा महातेजा भरतः पुरुषर्षभः
पद्भ्यामेव महाबाहुः प्रविवेश महद्वनम्

[śloka 15]
स तानि द्रुमजालानि जातानि गिरिसानुषु
पुष्पिताग्राणि मध्येन जगाम वदतां वरः

[śloka 16]
स गिरेश्चित्रकूटस्य सालमासाद्य पुष्पितम्
रामाश्रमगतस्याग्नेर्ददर्श ध्वजमुच्छ्रितम्

[śloka 17]
तं दृष्ट्वा भरतः श्रीमान्मुमोह सहबान्धवः
अत्र राम इति ज्ञात्वा गतः पारमिवाम्भसः

[śloka 18]
स चित्रकूटे तु गिरौ निशम्य रामाश्रमं पुण्यजनोपपन्नम्
गुहेन सार्धं त्वरितो जगाम पुनर्निवेश्यैव चमूं महात्मा

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये अयोध्याकाण्डेऽष्टनवतितमः सर्गः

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
