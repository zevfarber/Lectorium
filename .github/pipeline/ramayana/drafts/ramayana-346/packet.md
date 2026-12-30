# Draft packet — ramayana-346: The Puṣpaka described (Sundarakāṇḍa 8; Sundarakāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
43 novel tokens (novel-forms.json), 33 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
स तस्य मध्ये भवनस्य संस्थितं महद्विमानं मणिवज्रचित्रितम्
प्रतप्तजाम्बूनदजालकृत्रिमं ददर्श वीरः पवनात्मजः कपिः

[śloka 2]
तदप्रमेयाऽप्रतिकारकृत्रिमं कृतं स्वयं साध्विति विश्वकर्मणा
दिवं गतं वायुपथप्रतिष्ठितं व्यराजतादित्यपथस्य लक्ष्मवत्

[śloka 3]
न तत्र किंचिन्न कृतं प्रयत्नतो न तत्र किंचिन्न महार्हरत्नवत्
न ते विशेषा नियताः सुरेष्वपि न तत्र किंचिन्न महाविशेषवत्

[śloka 4]
तपःसमाधानपराक्रमार्जितं मनःसमाधानविचारचारिणम्
अनेकसंस्थानविशेषनिर्मितं ततस्ततस्तुल्यविशेषदर्शनम्

[śloka 5]
मनः समाधाय तु शीघ्रगामिनं दुरावरं मारुततुल्यगामिनम्
महात्मनां पुण्यकृतां महर्द्धिनां यशस्विनामग्र्यमुदामिवालयम्

[śloka 6]
विशेषमालम्ब्य विशेषसंस्थितं विचित्रकूटं बहुकूटमण्डितम्
मनोभिरामं शरदिन्दुनिर्मलं विचित्रकूटं शिखरं गिरेर्यथा

[śloka 7]
वहन्ति यं कुण्डलशोभितानना महाशना व्योमचरा निशाचराः
विवृत्तविध्वस्तविशाललोचना महाजवा भूतगणाः सहस्रशः

[śloka 8]
वसन्तपुष्पोत्करचारुदर्शनं वसन्तमासादपि कान्तदर्शनम्
स पुष्पकं तत्र विमानमुत्तमं ददर्श तद्वानरवीरसत्तमः

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये सुन्दरकाण्डेऽष्टमः सर्गः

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
