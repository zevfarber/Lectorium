# Draft packet — ramayana-261: Lakṣmaṇa calms Rāma's anger (Araṇyakāṇḍa 65; Araṇyakāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
54 novel tokens (novel-forms.json), 99 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
तप्यमानं तथा रामं सीताहरणकर्शितम्
लोकानामभवे युक्तं संवर्तकमिवानलम्

[śloka 2]
वीक्षमाणं धनुः सज्यं निःश्वसन्तं पुनः पुनः
दग्धुकामं जगत्सर्वं युगान्ते तु यथा हरम्

[śloka 3]
अदृष्टपूर्वं संक्रुद्धं दृष्ट्वा रामं तु लक्ष्मणः
अब्रवीत्प्राञ्जलिर्वाक्यं मुखेन परिशुष्यता

[śloka 4]
पुरा भूत्वा मृदुर्दान्तः सर्वभूतहिते रतः
न क्रोधवशमापन्नः प्रकृतिं हातुमर्हसि

[śloka 5]
चन्द्रे लक्ष्मीः प्रभा सूर्ये गतिर्वायौ भुवि क्षमा
एतच्च नियतं सर्वं त्वयि चानुत्तमं यशः

[śloka 6]
एकस्य नापराधेन लोकान्हन्तुं त्वमर्हसि
न तु जानामि कस्यायं भग्नः सांग्रामिको रथः
केन वा कस्य वा हेतोः सायुधः सपरिच्छदः

[śloka 7]
खुरनेमिक्षतश्चायं सिक्तो रुधिरबिन्दुभिः
देशो निर्वृत्तसंग्रामः सुघोरः पार्थिवात्मज

[śloka 8]
एकस्य तु विमर्दोऽयं न द्वयोर्वदतां वर
न हि वृत्तं हि पश्यामि बलस्य महतः पदम्

[śloka 9]
नैकस्य तु कृते लोकान्विनाशयितुमर्हसि
युक्तदण्डा हि मृदवः प्रशान्ता वसुधाधिपाः

[śloka 10]
सदा त्वं सर्वभूतानां शरण्यः परमा गतिः
कोनु दारप्रणाशं ते साधु मन्येत राघव

[śloka 11]
सरितः सागराः शैला देवगन्धर्वदानवाः
नालं ते विप्रियं कर्तुं दीक्षितस्येव साधवः

[śloka 12]
येन राजन्हृता सीता तमन्वेषितुमर्हसि
मद्द्वितीयो धनुष्पाणिः सहायैः परमर्षिभिः

[śloka 13]
समुद्रं च विचेष्यामः पर्वतांश्च वनानि च
गुहाश्च विविधा घोरा नदीः पद्मवनानि च

[śloka 14]
देवगन्धर्वलोकांश्च विचेष्यामः समाहिताः
यावन्नाधिगमिष्यामस्तव भार्यापहारिणम्

[śloka 15]
न चेत्साम्ना प्रदास्यन्ति पत्नीं ते त्रिदशेश्वराः
कोसलेन्द्र ततः पश्चात्प्राप्तकालं करिष्यसि

[śloka 16]
शीलेन साम्ना विनयेन सीतां नयेन न प्राप्स्यसि चेन्नरेन्द्र
ततः समुत्पादय हेमपुङ्खैर्महेन्द्रवज्रप्रतिमैः शरौघैः

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये आरण्यकाण्डे पञ्चषष्टितमः सर्गः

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
