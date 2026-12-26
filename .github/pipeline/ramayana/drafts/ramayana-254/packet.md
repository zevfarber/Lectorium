# Draft packet — ramayana-254: Rāma questions Lakṣmaṇa (Araṇyakāṇḍa 58; Araṇyakāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
61 novel tokens (novel-forms.json), 107 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
स दृष्ट्वा लक्ष्मणं दीनं शून्ये दशरथात्मजः
पर्यपृच्छत धर्मात्मा वैदेहीमागतं विना

[śloka 2]
प्रस्थितं दण्डकारण्यं या मामनुजगाम ह
क्व सा लक्ष्मण वैदेही यां हित्वा त्वमिहागतः

[śloka 3]
राज्यभ्रष्टस्य दीनस्य दण्डकान्परिधावतः
क्व सा दुःखसहाया मे वैदेही तनुमध्यमा

[śloka 4]
यां विना नोत्सहे वीर मुहूर्तमपि जीवितुम्
क्व सा प्राणसहाया मे सीता सुरसुतोपमा

[śloka 5]
पतित्वममराणां वा पृथिव्याश्चापि लक्ष्मण
तां विना तपनीयाभां नेच्छेयं जनकात्मजाम्

[śloka 6]
कच्चिज्जीवति वैदेही प्राणैः प्रियतरा मम
कच्चित्प्रव्राजनं सौम्य न मे मिथ्या भविष्यति

[śloka 7]
सीतानिमित्तं सौमित्रे मृते मयि गते त्वयि
कच्चित्सकामा सुखिता कैकेयी सा भविष्यति

[śloka 8]
सपुत्रराज्यां सिद्धार्थां मृतपुत्रा तपस्विनी
उपस्थास्यति कौसल्या कच्चित्सौम्य न कैकयीम्

[śloka 9]
यदि जीवति वैदेही गमिष्याम्याश्रमं पुनः
सुवृत्ता यदि वृत्ता सा प्राणांस्त्यक्ष्यामि लक्ष्मण

[śloka 10]
यदि मामाश्रमगतं वैदेही नाभिभाषते
पुनः प्रहसिता सीता विनशिष्यामि लक्ष्मण

[śloka 11]
ब्रूहि लक्ष्मण वैदेही यदि जीवति वा न वा
त्वयि प्रमत्ते रक्षोभिर्भक्षिता वा तपस्विनी

[śloka 12]
सुकुमारी च बाला च नित्यं चादुःखदर्शिनी
मद्वियोगेन वैदेही व्यक्तं शोचति दुर्मनाः

[śloka 13]
सर्वथा रक्षसा तेन जिह्मेन सुदुरात्मना
वदता लक्ष्मणेत्युच्चैस्तवापि जनितं भयम्

[śloka 14]
श्रुतस्तु शङ्के वैदेह्या स स्वरः सदृशो मम
त्रस्तया प्रेषितस्त्वं च द्रष्टुं मां शीघ्रमागतः

[śloka 15]
सर्वथा तु कृतं कष्टं सीतामुत्सृजता वने
प्रतिकर्तुं नृशंसानां रक्षसां दत्तमन्तरम्

[śloka 16]
दुःखिताः खरघातेन राक्षसाः पिशिताशनाः
तैः सीता निहता घोरैर्भविष्यति न संशयः

[śloka 17]
अहोऽस्मिन्व्यसने मग्नः सर्वथा शत्रुसूदन
किंन्विदानीं करिष्यामि शङ्के प्राप्तव्यमीदृशम्

[śloka 18]
इति सीतां वरारोहां चिन्तयन्नेव राघवः
आजगाम जनस्थानं त्वरया सहलक्ष्मणः

[śloka 19]
विगर्हमाणोऽनुजमार्तरूपं क्षुधा श्रमाच्चैव पिपासया च
विनिःश्वसञ्शुष्कमुखो विवर्णः प्रतिश्रयं प्राप्य समीक्ष्य शून्यम्

[śloka 20]
स्वमाश्रमं संप्रविगाह्य वीरो विहारदेशाननुसृत्य कांश्चित्
एतत्तदित्येव निवासभूमौ प्रहृष्टरोमा व्यथितो बभूव

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये आरण्यकाण्डेऽष्टपञ्चाशः सर्गः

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
