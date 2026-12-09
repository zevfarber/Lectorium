# Draft packet — ramayana-005: Ayodhyā described (Bālakāṇḍa 5; Bālakāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
146 novel tokens (novel-forms.json), 10 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
सर्वा पूर्वमियं येषामासीत्कृत्स्ना वसुंधरा
प्रजापतिमुपादाय नृपाणां जयशालिनाम्

[śloka 2]
येषां स सगरो नाम सागरो येन खानितः
षष्टिः पुत्रसहस्राणि यं यान्तं पर्यवारयन्

[śloka 3]
इक्ष्वाकूणामिदं तेषां राज्ञां वंशे महात्मनाम्
महदुत्पन्नमाख्यानं रामायणमिति श्रुतम्

[śloka 4]
तदिदं वर्तयिष्यामि सर्वं निखिलमादितः
धर्मकामार्थसहितं श्रोतव्यमनसूयया

[śloka 5]
कोसलो नाम मुदितः स्फीतो जनपदो महान्
निविष्टः सरयूतीरे प्रभूतधनधान्यवान्

[śloka 6]
अयोध्या नाम नगरी तत्रासील्लोकविश्रुता
मनुना मानवेन्द्रेण या पुरी निर्मिता स्वयम्

[śloka 7]
आयता दश च द्वे च योजनानि महापुरी
श्रीमती त्रीणि विस्तीर्णा सुविभक्तमहापथा

[śloka 8]
राजमार्गेण महता सुविभक्तेन शोभिता
मुक्तपुष्पावकीर्णेन जलसिक्तेन नित्यशः

[śloka 9]
तां तु राजा दशरथो महाराष्ट्रविवर्धनः
पुरीमावासयामास दिवं देवपतिर्यथा

[śloka 10]
कवाटतोरणवतीं सुविभक्तान्तरापणाम्
सर्वयन्त्रायुधवतीमुपेतां सर्वशिल्पिभिः

[śloka 11]
सूतमागधसंबाधां श्रीमतीमतुलप्रभाम्
उच्चाट्टालध्वजवतीं शतघ्नीशतसंकुलाम्

[śloka 12]
वधूनाटकसंघैश्च संयुक्तां सर्वतः पुरीम्
उद्यानाम्रवणोपेतां महतीं सालमेखलाम्

[śloka 13]
दुर्गगम्भीरपरिघां दुर्गामन्यैर्दुरासदाम्
वाजिवारणसंपूर्णां गोभिरुष्ट्रैः खरैस्तथा

[śloka 14]
सामन्तराजसङ्घैश्च बलिकर्मभिरावृताम्
नानादेशनिवासैश्च वणिग्भिरुपशोभिताम्

[śloka 15]
प्रासादै रत्नविकृतैः पर्वतैरुपशोभिताम्
कूटागारैश्च संपूर्णामिन्द्रस्येवामरावतीम्

[śloka 16]
चित्रामष्टापदाकारां वरनारीगणैर्युताम्
सर्वरत्नसमाकीर्णां विमानगृहशोभिताम्

[śloka 17]
गृहगाढामविच्छिद्रां समभूमौ निवेशिताम्
शालितण्डुलसंपूर्णामिक्षुकाण्डरसोदकाम्

[śloka 18]
दुन्दुभीभिर्मृदङ्गैश्च वीणाभिः पणवैस्तथा
नादितां भृशमत्यर्थं पृथिव्यां तामनुत्तमाम्

[śloka 19]
विमानमिव सिद्धानां तपसाधिगतं दिवि
सुनिवेशितवेश्मान्तां नरोत्तमसमावृताम्

[śloka 20]
ये च बाणैर्न विध्यन्ति विविक्तमपरापरम्
शब्दवेध्यं च विततं लघुहस्ता विशारदाः

[śloka 21]
सिंहव्याघ्रवराहाणां मत्तानां नर्दतां वने
हन्तारो निशितैः शस्त्रैर्बलाद्बाहुबलैरपि

[śloka 22]
तादृशानां सहस्रैस्तामभिपूर्णां महारथैः
पुरीमावासयामास राजा दशरथस्तदा

[śloka 23]
तामग्निमद्भिर्गुणवद्भिरावृतां द्विजोत्तमैर्वेदषडङ्गपारगैः
सहस्रदैः सत्यरतैर्महात्मभिर्महर्षिकल्पैर्ऋषिभिश्च केवलैः

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये बालकाण्डे पञ्चमः सर्गः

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
