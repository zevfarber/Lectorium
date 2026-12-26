# Draft packet — ramayana-237: Mārīca foretells Rāvaṇa's ruin (Araṇyakāṇḍa 41; Araṇyakāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
68 novel tokens (novel-forms.json), 98 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
आज्ञप्तोऽराजवद्वाक्यं प्रतिकूलं निशाचरः
अब्रवीत्परुषं वाक्यं मारीचो राक्षसाधिपम्

[śloka 2]
केनायमुपदिष्टस्ते विनाशः पापकर्मणा
सपुत्रस्य सराष्ट्रस्य सामात्यस्य निशाचर

[śloka 3]
कस्त्वया सुखिना राजन्नाभिनन्दति पापकृत्
केनेदमुपदिष्टं ते मृत्युद्वारमुपायतः

[śloka 4]
शत्रवस्तव सुव्यक्तं हीनवीर्या निशाचराः
इच्छन्ति त्वां विनश्यन्तमुपरुद्धं बलीयसा

[śloka 5]
केनेदमुपदिष्टं ते क्षुद्रेणाहितवादिना
यस्त्वामिच्छति नश्यन्तं स्वकृतेन निशाचर

[śloka 6]
वध्याः खलु न हन्यन्ते सचिवास्तव रावण
ये त्वामुत्पथमारूढं न निगृह्णन्ति सर्वशः

[śloka 7]
अमात्यैः कामवृत्तो हि राजा कापथमाश्रितः
निग्राह्यः सर्वथा सद्भिर्न निग्राह्यो निगृह्यसे

[śloka 8]
धर्ममर्थं च कामं च यशश्च जयतां वर
स्वामिप्रसादात्सचिवाः प्राप्नुवन्ति निशाचर

[śloka 9]
विपर्यये तु तत्सर्वं व्यर्थं भवति रावण
व्यसनं स्वामिवैगुण्यात्प्राप्नुवन्तीतरे जनाः

[śloka 10]
राजमूलो हि धर्मश्च जयश्च जयतां वर
तस्मात्सर्वास्ववस्थासु रक्षितव्या नराधिपाः

[śloka 11]
राज्यं पालयितुं शक्यं न तीक्ष्णेन निशाचर
न चापि प्रतिकूलेन नाविनीतेन राक्षस

[śloka 12]
ये तीक्ष्णमन्त्राः सचिवा भज्यन्ते सह तेन वै
विषमे तुरगाः शीघ्रा मन्दसारथयो यथा

[śloka 13]
बहवः साधवो लोके युक्ता धर्ममनुष्ठिताः
परेषामपराधेन विनष्टाः सपरिच्छदाः

[śloka 14]
स्वामिना प्रतिकूलेन प्रजास्तीक्ष्णेन रावण
रक्ष्यमाणा न वर्धन्ते मेषा गोमायुना यथा

[śloka 15]
अवश्यं विनशिष्यन्ति सर्वे रावण राक्षसाः
येषां त्वं कर्कशो राजा दुर्बुद्धिरजितेन्द्रियः

[śloka 16]
तदिदं काकतालीयं घोरमासादितं मया
अत्रैव शोचनीयस्त्वं ससैन्यो विनशिष्यसि

[śloka 17]
मां निहत्य तु रामश्च न चिरात्त्वां वधिष्यति
अनेन कृतकृत्योऽस्मि म्रिये यदरिणा हतः

[śloka 18]
दर्शनादेव रामस्य हतं मामुपधारय
आत्मानं च हतं विद्धि हृत्वा सीतां सबान्धवम्

[śloka 19]
आनयिष्यसि चेत्सीतामाश्रमात्सहितो मया
नैव त्वमसि नाहं च नैव लङ्का न राक्षसाः

[śloka 20]
निवार्यमाणस्तु मया हितैषिणा न मृष्यसे वाक्यमिदं निशाचर
परेतकल्पा हि गतायुषो नरा हितं न गृह्णन्ति सुहृद्भिरीरितम्

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये आरण्यकाण्ड एकचत्वारिंशः सर्गः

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
