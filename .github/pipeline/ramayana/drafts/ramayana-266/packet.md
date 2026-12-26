# Draft packet — ramayana-266: Rāma and Lakṣmaṇa cut off Kabandha's arms (Araṇyakāṇḍa 70; Araṇyakāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
58 novel tokens (novel-forms.json), 105 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
तौ तु तत्र स्थितौ दृष्ट्वा भ्रातरौ रामलक्ष्मणौ
बाहुपाशपरिक्षिप्तौ कबन्धो वाक्यमब्रवीत्

[śloka 2]
तिष्ठतः किंनु मां दृष्ट्वा क्षुधार्तं क्षत्रियर्षभौ
आहारार्थं तु संदिष्टौ दैवेन गतचेतसौ

[śloka 3]
तच्छ्रुत्वा लक्ष्मणो वाक्यं प्राप्तकालं हितं तदा
उवाचार्तिं समापन्नो विक्रमे कृतलक्षणः

[śloka 4]
त्वां च मां च पुरा तूर्णमादत्ते राक्षसाधमः
तस्मादसिभ्यामस्याशु बाहू छिन्दावहै गुरू

[śloka 5]
भीषणोऽयं महाकायो राक्षसो भुजविक्रमः
लोकं ह्यतिजितं कृत्वा ह्यावां हन्तुमिहेच्छति

[śloka 6]
निश्चेष्टानां वधो राजन्कुत्सितो जगतीपतेः
क्रतुमध्योपनीतानां पशूनामिव राघव

[śloka 7]
एतत्संजल्पितं श्रुत्वा तयोः क्रुद्धस्तु राक्षसः
विदार्यास्यं तदा रौद्रस्तौ भक्षयितुमारभत्

[śloka 8]
ततस्तौ देशकालज्ञौ खड्गाभ्यामेव राघवौ
अच्छिन्दतां सुसंहृष्टौ बाहू तस्यांसदेशतः

[śloka 9]
दक्षिणो दक्षिणं बाहुमसक्तमसिना ततः
चिच्छेद रामो वेगेन सव्यं वीरस्तु लक्ष्मणः

[śloka 10]
स पपात महाबाहुश्छिन्नबाहुर्महास्वनः
खं च गां च दिशश्चैव नादयञ्जलदो यथा

[śloka 11]
स निकृत्तौ भुजौ दृष्ट्वा शोणितौघपरिप्लुतः
दीनः पप्रच्छ तौ वीरौ कौ युवामिति दानवः

[śloka 12]
इति तस्य ब्रुवाणस्य लक्ष्मणः शुभलक्षणः
शशंस राघवं तस्य कबन्धस्य महात्मनः

[śloka 13]
अयमिक्ष्वाकुदायादो रामो नाम जनैः श्रुतः
अस्यैवावरजं विद्धि भ्रातरं मां च लक्ष्मणं

[śloka 14]
अस्य देवप्रभावस्य वसतो विजने वने
रक्षसापहृता पत्नी यामिच्छन्ताविहागतौ

[śloka 15]
त्वं तु को वा किमर्थं वा कबन्धसदृशो वने
आस्येनोरसि दीप्तेन भग्नजङ्घो विवेष्टसे

[śloka 16]
एवमुक्तः कबन्धस्तु लक्ष्मणेनोत्तरं वचः
उवाच परमप्रीतस्तदिन्द्रवचनं स्मरन्

[śloka 17]
स्वागतं वां नरव्याघ्रौ दिष्ट्या पश्यामि चाप्यहम्
दिष्ट्या चेमौ निकृत्तौ मे युवाभ्यां बाहुबन्धनौ

[śloka 18]
विरूपं यच्च मे रूपं प्राप्तं ह्यविनयाद्यथा
तन्मे शृणु नरव्याघ्र तत्त्वतः शंसतस्तव

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये आरण्यकाण्डे सप्ततितमः सर्गः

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
