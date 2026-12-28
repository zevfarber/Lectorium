# Draft packet — shiva-purana-218: Śiva and Pārvatī on earth as Maheśa and Śāradā (Śatarudra Saṃhitā 21; story: Śatarudra Saṃhitā · The forms of Śiva)

Model of shape and register: shiva-purana-001.json (the pilot). Conventions: conventions.md.
42 novel tokens (novel-forms.json), 85 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[speaker]
नन्दीश्वर उवाच

[śloka 1]
अथ प्रीत्या शृणु मुनेऽवतारं परमं प्रभोः
शंकरस्यात्मभूपुत्र शृण्वतां सर्वकामदम्

[śloka 2]
एकदा मुनिशार्दूल गिरिजाशंकरावुभौ
विहर्तुकामौ संजातौ स्वेच्छया परमेश्वरौ

[śloka 3]
भैरवं द्वारपालं च कृत्वाभ्यन्तरमागतौ
नानासखिगणैः प्रीत्या सेवितौ नरशीलितौ

[śloka 4]
चिरं विहृत्य तत्र द्वौ स्वतन्त्रौ परमेश्वरौ
बभूवतुः प्रसन्नौ तौ नानालीलाकरौ मुने

[śloka 5]
अथोन्मत्ताकृतिर्देवी स्वतन्त्रा लीलया शिवा
आगता द्वारि तद्रूपा प्रभोराज्ञामवाप सा

[śloka 6]
तां देवीं भैरवस्सोथ नारीदृष्ट्या विलोक्य च
निषिषेध बहिर्गन्तुं तद्रूपेण विमोहितः

[śloka 7]
नारीदृष्ट्या सुदृष्टा सा भैरवेण यदा मुने
क्रुद्धाऽभवच्छिवा देवी तं शशाप तदांबिका

[speaker]
शिवोवाच

[śloka 8]
नारीदृष्ट्या पश्यसि त्वं यतो मां पुरुषाधम
अतो भव धरायां हि मानुषस्त्वं च भैरव

[speaker]
नन्दीश्वर उवाच

[śloka 9]
इत्थं यदाऽभवच्छप्तो भैरवश्शिवया मुने
हाहाकारो महानासीद्दुःखमाप स लीलया

[śloka 10]
ततश्च शंकरः शीघ्रं तमागत्य मुनीश्वर
आश्वासयद्भैरवं हि नानाऽनुनयकोविदः

[śloka 11]
तच्छापाद्भैरवस्सोथ क्षिताववतरन्मुने
मनुष्ययोन्यां वैतालसंज्ञकश्शंकरेच्छया

[śloka 12]
तत्स्नेहतः शिवः सोपि क्षिताववतर द्विभुः
शिवया सह सल्लीलो लौकिकीङ्गतिमाश्रितः

[śloka 13]
महेशाह्वः शिवश्चासीच्छारदा गिरिजा मुने
सुलीलां चक्रतुः प्रीत्या नाना लीलाविशारदौ

[śloka 14]
इति ते कथितं तात महेशचरितं वरम्
धन्यं यशस्यमायुष्यं सर्वकामफलप्रदम्

[śloka 15]
य इदं शृणुयाद्भक्त्या श्रावयेद्वा समाहितः
स भुक्त्वेहाखिलान्भोगानन्तेमोक्षमवाप्नुयात्

[colophon]
इति श्रीशिव महापुराणे तृतीयायां शतरुद्रसंहितायां महेशावतारवर्णनं नामैकविंशोध्यायः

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
