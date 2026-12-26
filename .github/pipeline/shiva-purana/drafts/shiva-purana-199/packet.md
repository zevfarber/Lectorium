# Draft packet — shiva-purana-199: The eight forms of Śiva (Śatarudra Saṃhitā 2; story: Śatarudra Saṃhitā · The forms of Śiva)

Model of shape and register: shiva-purana-001.json (the pilot). Conventions: conventions.md.
75 novel tokens (novel-forms.json), 58 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[speaker]
नन्दीश्वर उवाच

[śloka 1]
शृणु तात महेशस्यावतारान्परमान्प्रभो
सर्वकार्यकराँल्लोके सर्वस्य सुखदान्मुने

[śloka 2]
तस्य शंभोः परेशस्य मूर्त्यष्टकमयं जगत्
तस्मिन्व्याप्य स्थितं विश्वं सूत्रे मणिगणा इव

[śloka 3]
शर्वो भवस्तथा रुद्र उग्रो भीमः पशोः पतिः
ईशानश्च महादेवो मूर्तयश्चाष्ट विश्रुताः

[śloka 4]
भूम्यंभोग्निमरुद्व्योमक्षेत्रज्ञार्कनिशाकराः
अधिष्ठिताश्च शर्वाद्यैरष्टरूपैः शिवस्य हि

[śloka 5]
धत्ते चराचरं विश्वं रूपं विश्वंभरात्मकम्
शंकरस्य महेशस्य शास्त्रस्यैवेति निश्चयः

[śloka 6]
संजीवनं समस्तस्य जगतः सलिलात्मकम्
भव इत्युच्यते रूपं भवस्य परमात्मनः

[śloka 7]
बहिरंतर्जगद्विश्वं बिभर्ति स्पन्दतेस्वयम्
उग्र इत्युच्यते सद्भी रूपमुग्रस्य सत्प्रभो

[śloka 8]
सर्वावकाशदं सर्वव्यापकं गगनात्मकम्
रूपं भीमस्य भीमाख्यं भूपवृन्दस्य भेदकम्

[śloka 9]
सर्वात्मनामधिष्ठानं सर्वक्षेत्रनिवासकम्
रूपं पशुपतेर्ज्ञेयं पशुपाशनिकृन्तनम्

[śloka 10]
सन्दीपयज्जगत्सर्वं दिवाकरसमाह्वयम्
ईशानाख्यं महेशस्य रूपं दिवि विसर्पति

[śloka 11]
आप्याययति यो विश्वममृतांशुर्निशाकरः
महादेवस्य तद्रूपं महादेवस्य चाह्वयम्

[śloka 12]
आत्मा तस्याष्टमं रूपं शिवस्य परमात्मनः
व्यापिकेतरमूर्तीनां विश्वं तस्माच्छिवात्मकम्

[śloka 13]
शाखाः पुष्प्यन्ति वृक्षस्य वृक्षमूलस्य सेचनात्
तद्वदस्य वपुर्विश्वं पुष्प्यते च शिवार्चनात्

[śloka 14]
यथेह पुत्रपौत्रादेः प्रीत्या प्रीतो भवेत्पिता
तथा विश्वस्य सम्प्रीत्या प्रीतो भवति शंकरः

[śloka 15]
क्रियते यस्य कस्यापि देहिनो यदि निग्रहः
अष्टमूर्त्तेरनिष्टं तत्कृतमेव न संशयः

[śloka 16]
अष्टमूर्त्यात्मना विश्वमधिष्ठायास्थितंशिवम्
भजस्व सर्वभावेन रुद्रं परमकारणम्

[śloka 17]
इति प्रोक्ताः स्वरूपास्ते विधिपुत्राष्टविश्रुताः
सर्वोपकारनिरताः सेव्याः श्रेयोर्थिभिर्नरैः

[colophon]
इति श्रीशिवमहापुराणे तृतीयायां शतरुद्रसंहितायां शिवाष्टमूर्त्तिवर्णनं नाम द्वितीयोऽध्यायः

## units.json

{"about": "<only in the first chapter of a story group: two or three sentences that set the story>",
 "sentences": [{"t": "<one whole block, exactly as above>",
                "l": "<literal; one line of l per line of t>", "i": "<idiomatic>", "n": "<note>"}]}
One unit per block, in order (speaker lines and the colophon are units too; a speaker unit has l only).

## gloss.json (glosser, Sonnet)

{"<printed token, exactly as in novel-forms.json>": {"reading": "<IAST, sandhi undone, compound members hyphenated>",
     "morph": [{"lemma": "<dictionary stem; verbs by root with prefixes>", "gloss": "<meaning (form; sandhi on first occurrences)>"}, …]},
 "__broaden__": {"<known token>": "<added sense, appended to its last morph entry after ' · '>"}}
A known form is not repeated: its shared entry stands and an entry for it here is not used. To put a wrong shared entry right, give
the whole new entry and name every sense it drops: "__correct__": {"<known token>": ["<old sense, word for word>", …]}.
One morph entry per word or compound member inside the token, in order (गणास्ते → gaṇāḥ te: gaṇa, tad).
