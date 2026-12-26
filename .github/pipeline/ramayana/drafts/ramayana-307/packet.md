# Draft packet — ramayana-307: Sugrīva and Lakṣmaṇa are reconciled (Kiṣkindhākāṇḍa 36; Kiṣkindhākāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
50 novel tokens (novel-forms.json), 124 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
इत्युक्तस्तारया वाक्यं प्रश्रितं धर्मसंहितम्
मृदुस्वभावः सौमित्रिः प्रतिजग्राह तद्वचः

[śloka 2]
तस्मिन्प्रतिगृहीते तु वाक्ये हरिगणेश्वरः
लक्ष्मणात्सुमहत्त्रासं वस्त्रं क्लिन्नमिवात्यजत्

[śloka 3]
ततः कण्ठगतं माल्यं चित्रं बहुगुणं महत्
चिच्छेद विमदश्चासीत्सुग्रीवो वानरेश्वरः

[śloka 4]
स लक्ष्मणं भीमबलं सर्ववानरसत्तमः
अब्रवीत्प्रश्रितं वाक्यं सुग्रीवः संप्रहर्षयन्

[śloka 5]
प्रणष्टा श्रीश्च कीर्तिश्च कपिराज्यं च शाश्वतम्
रामप्रसादात्सौमित्रे पुनः प्राप्तमिदं मया

[śloka 6]
कः शक्तस्तस्य देवस्य ख्यातस्य स्वेन कर्मणा
तादृशं विक्रमं वीर प्रतिकर्तुमरिन्दम

[śloka 7]
सीतां प्राप्स्यति धर्मात्मा वधिष्यति च रावणम्
सहायमात्रेण मया राघवः स्वेन तेजसा

[śloka 8]
सहायकृत्यं किं तस्य येन सप्त महाद्रुमाः
शैलश्च वसुधा चैव बाणेनैकेन दारिताः

[śloka 9]
धनुर्विस्फारयाणस्य यस्य शब्देन लक्ष्मण
सशैला कम्पिता भूमिः सहायैस्तस्य किंनु वै

[śloka 10]
अनुयात्रां नरेन्द्रस्य करिष्येऽहं नरर्षभ
गच्छतो रावणं हन्तुं वैरिणं सपुरःसरम्

[śloka 11]
यदि किंचिदतिक्रान्तं विश्वासात्प्रणयेन वा
प्रेष्यस्य क्षमितव्यं मे न कश्चिन्नापराध्यति

[śloka 12]
इति तस्य ब्रुवाणस्य सुग्रीवस्य महात्मनः
अभवल्लक्ष्मणः प्रीतः प्रेम्णा चैवमुवाच ह

[śloka 13]
सर्वथा हि मम भ्राता सनाथो वानरेश्वर
त्वया नाथेन सुग्रीव प्रश्रितेन विशेषतः

[śloka 14]
यस्ते प्रभावः सुग्रीव यच्च ते शौचमार्जवम्
अर्हस्त्वं कपिराज्यस्य श्रियं भोक्तुमनुत्तमाम्

[śloka 15]
सहायेन च सुग्रीव त्वया रामः प्रतापवान्
वधिष्यति रणे शत्रूनचिरान्नात्र संशयः

[śloka 16]
धर्मज्ञस्य कृतज्ञस्य संग्रामेष्वनिवर्तिनः
उपपन्नं च युक्तं च सुग्रीव तव भाषितम्

[śloka 17]
दोषज्ञः सति सामर्थ्ये कोऽन्यो भाषितुमर्हति
वर्जयित्वा मम ज्येष्ठं त्वां च वानरसत्तम

[śloka 18]
सदृशश्चासि रामस्य विक्रमेण बलेन च
सहायो दैवतैर्दत्तश्चिराय हरिपुङ्गव

[śloka 19]
किं तु शीघ्रमितो वीर निष्क्राम त्वं मया सह
सान्त्वयस्व वयस्यं त्वं भार्याहरणकर्शितम्

[śloka 20]
यच्च शोकाभिभूतस्य श्रुत्वा रामस्य भाषितम्
मया त्वं परुषाण्युक्तस्तच्च त्वं क्षन्तुमर्हसि

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये किष्किन्धाकाण्डे षट्त्रिंशः सर्गः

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
