# Draft packet — ramayana-334: Saṃpāti's wings grow again (Kiṣkindhākāṇḍa 63; Kiṣkindhākāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
53 novel tokens (novel-forms.json), 77 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
एतैरन्यैश्च बहुभिर्वाक्यैर्वाक्यविदां वरः
मां प्रशस्याभ्यनुज्ञाप्य प्रविष्टः स स्वमाश्रमम्

[śloka 2]
कन्दरात्तु विसर्पित्वा पर्वतस्य शनैः शनैः
अहं विन्ध्यं समारुह्य भवतः प्रतिपालये

[śloka 3]
अद्य त्वेतस्य कालस्य साग्रं वर्षशतं गतम्
देशकालप्रतीक्षोऽस्मि हृदि कृत्वा मुनेर्वचः

[śloka 4]
महाप्रस्थानमासाद्य स्वर्गते तु निशाकरे
मां निर्दहति संतापो वितर्कैर्बहुभिर्वृतम्

[śloka 5]
उत्थितां मरणे बुद्धिं मुनिवाक्यैर्निवर्तये
बुद्धिर्या तेन मे दत्ता प्राणानां रक्षणाय तु
सा मेऽपनयते दुःखं दीप्तेवाग्निशिखा तमः

[śloka 6]
बुद्ध्यता च मया वीर्यं रावणस्य दुरात्मनः
पुत्रः संतर्जितो वाग्भिर्न त्राता मैथिली कथम्

[śloka 7]
तस्या विलपितं श्रुत्वा तौ च सीताविनाकृतौ
न मे दशरथस्नेहात्पुत्रेणोत्पादितं प्रियम्

[śloka 8]
तस्य त्वेवं ब्रुवाणस्य संपातेर्वानरैः सह
उत्पेततुस्तदा पक्षौ समक्षं वनचारिणाम्

[śloka 9]
स दृष्ट्वा स्वां तनुं पक्षैरुद्गतैररुणच्छदैः
प्रहर्षमतुलं लेभे वानरांश्चेदमब्रवीत्

[śloka 10]
ऋषेर्निशाकरस्यैव प्रभावादमितात्मनः
आदित्यरश्मिनिर्दग्धौ पक्षौ मे पुनरुत्थितौ

[śloka 11]
यौवने वर्तमानस्य ममासीद्यः पराक्रमः
तमेवाद्यानुगच्छामि बलं पौरुषमेव च

[śloka 12]
सर्वथा क्रियतां यत्नः सीतामधिगमिष्यथ
पक्षलाभो ममायं वः सिद्धिप्रत्ययकारकः

[śloka 13]
इत्युक्त्वा स हरीन्सर्वान्संपातिः पतगोत्तमः
उत्पपात गिरेः शृङ्गाज्जिज्ञासुः खगमां गतिं

[śloka 14]
तस्य तद्वचनं श्रुत्वा प्रीतिसंहृष्टमानसाः
बभूवुर्हरिशार्दूला विक्रमाभ्युदयोन्मुखाः

[śloka 15]
अथ पवनसमानविक्रमाः प्लवगवराः प्रतिलब्धपौरुषाः
अभिजिदभिमुखा दिशं ययुर्जनकसुतापरिमार्गणोन्मुखाः

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये किष्किन्धाकाण्डे त्रिषष्टितमः सर्गः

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
