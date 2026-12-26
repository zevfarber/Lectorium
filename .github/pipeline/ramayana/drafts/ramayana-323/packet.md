# Draft packet — ramayana-323: Hanumān tells Svayaṃprabhā their story (Kiṣkindhākāṇḍa 52; Kiṣkindhākāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
48 novel tokens (novel-forms.json), 108 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
अथ तानब्रवीत्सर्वान्विक्रान्तान्हरिपुङ्गवान्
इदं वचनमेकाग्रा तापसी धर्मचारिणी

[śloka 2]
वानरा यदि वः खेदः प्रणष्टः फलभक्षणात्
यदि चैतन्मया श्राव्यं श्रोतुमिच्छामि कथ्यताम्

[śloka 3]
तस्यास्तद्वचनं श्रुत्वा हनुमान्मारुतात्मजः
आर्जवेन यथातत्त्वमाख्यातुमुपचक्रमे

[śloka 4]
राजा सर्वस्य लोकस्य महेन्द्रवरुणोपमः
रामो दाशरथिः श्रीमान्प्रविष्टो दण्डकावनम्

[śloka 5]
लक्ष्मणेन सह भ्रात्रा वैदेह्या चापि भार्यया
तस्य भार्या जनस्थानाद्रावणेन हृता बलात्

[śloka 6]
वीरस्तस्य सखा राज्ञः सुग्रीवो नाम वानरः
राजा वानरमुख्यानां येन प्रस्थापिता वयम्

[śloka 7]
अगस्त्यचरितामाशां दक्षिणां यमरक्षिताम्
सहैभिर्वानरैर्घोरैरङ्गदप्रमुखैर्वयम्

[śloka 8]
रावणं सहिताः सर्वे राक्षसं कामरूपिणम्
सीतया सह वैदेह्या मार्गध्वमिति चोदिताः

[śloka 9]
विचित्य तु वयं सर्वे समग्रां दक्षिणां दिशम्
बुभुक्षिताः परिश्रान्ता वृक्षमूलमुपाश्रिताः

[śloka 10]
विवर्णवदनाः सर्वे सर्वे ध्यानपरायणाः
नाधिगच्छामहे पारं मग्नाश्चिन्तामहार्णवे

[śloka 11]
चारयन्तस्ततश्चक्षुर्दृष्टवन्तो वयं बिलम्
लतापादपसंछन्नं तिमिरेण समावृतम्

[śloka 12]
अस्माद्धंसा जलक्लिन्नाः पक्षैः सलिलविस्रवैः
कुरराः सारसाश्चैव निष्पतन्ति पतत्रिणः
साध्वत्र प्रविशामेति मया तूक्ताः प्लवङ्गमाः

[śloka 13]
तेषामपि हि सर्वेषामनुमानमुपागतम्
गच्छाम प्रविशामेति भर्तृकार्यत्वरान्विताः

[śloka 14]
ततो गाढं निपतिता गृह्य हस्तौ परस्परम्
इदं प्रविष्टाः सहसा बिलं तिमिरसंवृतम्

[śloka 15]
एतन्नः कार्यमेतेन कृत्येन वयमागताः
त्वां चैवोपगताः सर्वे परिद्यूना बुभुक्षिताः

[śloka 16]
आतिथ्यधर्मदत्तानि मूलानि च फलानि च
अस्माभिरुपभुक्तानि बुभुक्षापरिपीडितैः

[śloka 17]
यत्त्वया रक्षिताः सर्वे म्रियमाणा बुभुक्षया
ब्रूहि प्रत्युपकारार्थं किं ते कुर्वन्तु वानराः

[śloka 18]
एवमुक्त्वा तु सर्वज्ञा वानरैस्तैः स्वयंप्रभा
प्रत्युवाच ततः सर्वानिदं वानरयूथपान्

[śloka 19]
सर्वेषां परितुष्टास्मि वानराणां तरस्विनाम्
चरन्त्या मम धर्मेण न कार्यमिह केनचित्

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये किष्किन्धाकाण्डे द्विपञ्चाशः सर्गः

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
