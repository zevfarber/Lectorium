# Draft packet — ramayana-204: Leave-taking from Sutīkṣṇa (Araṇyakāṇḍa 8; Araṇyakāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
69 novel tokens (novel-forms.json), 80 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
रामस्तु सहसौमित्रिः सुतीक्ष्णेनाभिपूजितः
परिणाम्य निशां तत्र प्रभाते प्रत्यबुद्ध्यत

[śloka 2]
उत्थाय तु यथाकालं राघवः सह सीतया
उपास्पृशत्सुशीतेन जलेनोत्पलगन्धिना

[śloka 3]
अथ तेऽग्निं सुरांश्चैव वैदेही रामलक्ष्मणौ
काल्यं विधिवदभ्यर्च्य तपस्विशरणे वने

[śloka 4]
उदयन्तं दिनकरं दृष्ट्वा विगतकल्मषाः
सुतीक्ष्णमभिगम्येदं श्लक्ष्णं वचनमब्रुवन्

[śloka 5]
सुखोषिताः स्म भगवंस्त्वया पूज्येन पूजिताः
आपृच्छामः प्रयास्यामो मुनयस्त्वरयन्ति नः

[śloka 6]
त्वरामहे वयं द्रष्टुं कृत्स्नमाश्रममण्डलम्
ऋषीणां पुण्यशीलानां दण्डकारण्यवासिनाम्

[śloka 7]
अभ्यनुज्ञातुमिच्छामः सहैभिर्मुनिपुङ्गवैः
धर्मनित्यैस्तपोदान्तैर्विशिखैरिव पावकैः

[śloka 8]
अविषह्यातपो यावत्सूर्यो नाति विराजते
अमार्गेणागतां लक्ष्मीं प्राप्येवान्वयवर्जितः

[śloka 9]
तावदिच्छामहे गन्तुमित्युक्त्वा चरणौ मुनेः
ववन्दे सह सौमित्रिः सीतया सह राघवः

[śloka 10]
तौ संस्पृशन्तौ चरणावुत्थाप्य मुनिपुङ्गवः
गाढमालिङ्ग्य सस्नेहमिदं वचनमब्रवीत्

[śloka 11]
अरिष्टं गच्छ पन्थानं राम सौमित्रिणा सह
सीतया चानया सार्धं छाययेवानुवृत्तया

[śloka 12]
पश्याश्रमपदं रम्यं दण्डकारण्यवासिनाम्
एषां तपस्विनां वीर तपसा भावितात्मनाम्

[śloka 13]
सुप्राज्यफलमूलानि पुष्पितानि वनानि च
प्रशस्तमृगयूथानि शान्तपक्षिगणानि च

[śloka 14]
फुल्लपङ्कजषण्डानि प्रसन्नसलिलानि च
कारण्डवविकीर्णानि तटाकानि सरांसि च

[śloka 15]
द्रक्ष्यसे दृष्टिरम्याणि गिरिप्रस्रवणानि च
रमणीयान्यरण्यानि मयूराभिरुतानि च

[śloka 16]
गम्यतां वत्स सौमित्रे भवानपि च गच्छतु
आगन्तव्यं त्वया तात पुनरेवाश्रमं मम

[śloka 17]
एवमुक्तस्तथेत्युक्त्वा काकुत्स्थः सहलक्ष्मणः
प्रदक्षिणं मुनिं कृत्वा प्रस्थातुमुपचक्रमे

[śloka 18]
ततः शुभतरे तूणी धनुषी चायतेक्षणा
ददौ सीता तयोर्भ्रात्रोः खड्गौ च विमलौ ततः

[śloka 19]
आबध्य च शुभे तूणी चापौ चादाय सस्वनौ
निष्क्रान्तावाश्रमाद्गन्तुमुभौ तौ रामलक्ष्मणौ

[śloka 20]
श्रीमन्तौ रूपसंपन्नौ दीप्यमानौ स्वतेजसा
प्रस्थितौ धृतचापौ तौ सीतया सह राघवौ

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये आरण्यकाण्डेऽष्टमः सर्गः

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
