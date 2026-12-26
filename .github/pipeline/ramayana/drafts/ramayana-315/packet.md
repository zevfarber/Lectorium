# Draft packet — ramayana-315: Rāma gives Hanumān the ring (Kiṣkindhākāṇḍa 44; Kiṣkindhākāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
60 novel tokens (novel-forms.json), 87 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
विशेषेण तु सुग्रीवो हनुमत्यर्थमुक्तवान्
स हि तस्मिन्हरिश्रेष्ठे निश्चितार्थोऽर्थसाधने

[śloka 2]
अब्रवीच्च हनूमन्तं विक्रान्तमनिलात्मजम्
सुग्रीवः परमप्रीतः प्रभुः सर्ववनौकसाम्

[śloka 3]
न भूमौ नान्तरिक्षे वा नाम्बरे नामरालये
नाप्सु वा गतिसङ्गं ते पश्यामि हरिपुङ्गव

[śloka 4]
सासुराः सहगन्धर्वाः सनागनरदेवताः
विदिताः सर्वलोकास्ते ससागरधराधराः

[śloka 5]
गतिर्वेगश्च तेजश्च लाघवं च महाकपे
पितुस्ते सदृशं वीर मारुतस्य महौजसः

[śloka 6]
तेजसा वापि ते भूतं समं भुवि न विद्यते
तद्यथा लभ्यते सीता तत्त्वमेवोपपादय

[śloka 7]
त्वय्येव हनुमन्नस्ति बलं बुद्धिः पराक्रमः
देशकालानुवृत्तिश्च नयश्च नयपण्डित

[śloka 8]
ततः कार्यसमासङ्गमवगम्य हनूमति
विदित्वा हनुमन्तं च चिन्तयामास राघवः

[śloka 9]
सर्वथा निश्चितार्थोऽयं हनूमति हरीश्वरः
निश्चितार्थकरश्चापि हनुमान्कार्यसाधने

[śloka 10]
तदेवं प्रस्थितस्यास्य परिज्ञातस्य कर्मभिः
भर्त्रा परिगृहीतस्य ध्रुवः कार्यफलोदयः

[śloka 11]
तं समीक्ष्य महातेजा व्यवसायोत्तरं हरिम्
कृतार्थ इव संवृत्तः प्रहृष्टेन्द्रियमानसः

[śloka 12]
ददौ तस्य ततः प्रीतः स्वनामाङ्कोपशोभितम्
अङ्गुलीयमभिज्ञानं राजपुत्र्याः परंतपः

[śloka 13]
अनेन त्वां हरिश्रेष्ठ चिह्नेन जनकात्मजा
मत्सकाशादनुप्राप्तमनुद्विग्नानुपश्यति

[śloka 14]
व्यवसायश्च ते वीर सत्त्वयुक्तश्च विक्रमः
सुग्रीवस्य च संदेशः सिद्धिं कथयतीव मे

[śloka 15]
स तं गृह्य हरिश्रेष्ठः स्थाप्य मूर्ध्नि कृताञ्जलिः
वन्दित्वा चरणौ चैव प्रस्थितः प्लवगोत्तमः

[śloka 16]
स तत्प्रकर्षन्हरिणां बलं महद्बभूव वीरः पवनात्मजः कपिः
गताम्बुदे व्योम्नि विशुद्धमण्डलः शशीव नक्षत्रगणोपशोभितः

[śloka 17]
अतिबल बलमाश्रितस्तवाहं हरिवरविक्रम विक्रमैरनल्पैः
पवनसुत यथाभिगम्यते सा जनकसुता हनुमंस्तथा कुरुष्व

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये किष्किन्धाकाण्डे चतुश्चत्वारिंशः सर्गः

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
