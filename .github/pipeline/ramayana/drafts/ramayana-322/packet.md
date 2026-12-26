# Draft packet — ramayana-322: Svayaṃprabhā tells of Maya and Hemā (Kiṣkindhākāṇḍa 51; Kiṣkindhākāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
51 novel tokens (novel-forms.json), 108 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
इत्युक्त्वा हनुमांस्तत्र पुनः कृष्णाजिनाम्बराम्
अब्रवीत्तां महाभागां तापसीं धर्मचारिणीम्

[śloka 2]
इदं प्रविष्टाः सहसा बिलं तिमिरसंवृतम्
क्षुत्पिपासापरिश्रान्ताः परिखिन्नाश्च सर्वशः

[śloka 3]
महद्धरण्या विवरं प्रविष्टाः स्म पिपासिताः
इमांस्त्वेवंविधान्भावान्विविधानद्भुतोपमान्

[śloka 4]
दृष्ट्वा वयं प्रव्यथिताः संभ्रान्ता नष्टचेतसः
कस्यैते काञ्चना वृक्षास्तरुणादित्यसंनिभाः

[śloka 5]
शुचीन्यभ्यवहार्याणि मूलानि च फलानि च
काञ्चनानि विमानानि राजतानि गृहाणि च

[śloka 6]
तपनीयगवाक्षाणि मणिजालावृतानि च
पुष्पिताः फलवन्तश्च पुण्याः सुरभिगन्धिनः

[śloka 7]
इमे जाम्बूनदमयाः पादपाः कस्य तेजसा
काञ्चनानि च पद्मानि जातानि विमले जले

[śloka 8]
कथं मत्स्याश्च सौवर्णाश्चरन्ति सह कच्छपैः
आत्मानमनुभावं च कस्य चैतत्तपोबलम्

[śloka 9]
अजानतां नः सर्वेषां सर्वमाख्यातुमर्हसि
एवमुक्ता हनुमता तापसी धर्मचारिणी
प्रत्युवाच हनूमन्तं सर्वभूतहिते रता

[śloka 10]
मयो नाम महातेजा मायावी दानवर्षभः
तेनेदं निर्मितं सर्वं मायया काञ्चनं वनम्

[śloka 11]
पुरा दानवमुख्यानां विश्वकर्मा बभूव ह
येनेदं काञ्चनं दिव्यं निर्मितं भवनोत्तमम्

[śloka 12]
स तु वर्षसहस्राणि तपस्तप्त्वा महावने
पितामहाद्वरं लेभे सर्वमौशनसं धनम्

[śloka 13]
वनं विधाय बलवान्सर्वकामेश्वरस्तदा
उवास सुखितः कालं कंचिदस्मिन्महावने

[śloka 14]
तमप्सरसि हेमायां सक्तं दानवपुङ्गवम्
विक्रम्यैवाशनिं गृह्य जघानेशः पुरन्दरः

[śloka 15]
इदं च ब्रह्मणा दत्तं हेमायै वनमुत्तमम्
शाश्वताः कामभोगाश्च गृहं चेदं हिरण्मयम्

[śloka 16]
दुहिता मेरुसावर्णेरहं तस्याः स्वयंप्रभा
इदं रक्षामि भवनं हेमाया वानरोत्तम

[śloka 17]
मम प्रियसखी हेमा नृत्तगीतविशारदा
तया दत्तवरा चास्मि रक्षामि भवनोत्तमम्

[śloka 18]
किं कार्यं कस्य वा हेतोः कान्ताराणि प्रपश्यथ
कथं चेदं वनं दुर्गं युष्माभिरुपलक्षितम्

[śloka 19]
इमान्यभ्यवहार्याणि मूलानि च फलानि च
भुक्त्वा पीत्वा च पानीयं सर्वं मे वक्तुमर्हथ

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये किष्किन्धाकाण्ड एकपञ्चाशः सर्गः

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
