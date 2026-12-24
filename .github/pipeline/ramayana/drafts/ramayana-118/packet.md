# Draft packet — ramayana-118: The city grieves (Ayodhyākāṇḍa 41; Ayodhyākāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
82 novel tokens (novel-forms.json), 101 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
तस्मिंस्तु पुरुषव्याघ्रे विनिर्याते कृताञ्जलौ
आर्तशब्दोऽथ संजज्ञे स्त्रीणामन्तःपुरे महान्

[śloka 2]
अनाथस्य जनस्यास्य दुर्बलस्य तपस्विनः
यो गतिः शरणं चासीत्स नाथः क्व नु गच्छति

[śloka 3]
न क्रुद्ध्यत्यभिशप्तोऽपि क्रोधनीयानि वर्जयन्
क्रुद्धान्प्रसादयन्सर्वान्समदुःखः क्वचिद्गतः

[śloka 4]
कौसल्यायां महातेजा यथा मातरि वर्तते
तथा यो वर्ततेऽस्मासु महात्मा क्व नु गच्छति

[śloka 5]
कैकेय्या क्लिश्यमानेन राज्ञा संचोदितो वनम्
परित्राता जनस्यास्य जगतः क्व नु गच्छति

[śloka 6]
अहो निश्चेतनो राजा जीवलोकस्य संप्रियम्
धर्म्यं सत्यव्रतं रामं वनवासे प्रवत्स्यति

[śloka 7]
इति सर्वा महिष्यस्ता विवत्सा इव धेनवः
रुरुदुश्चैव दुःखार्ताः सस्वरं च विचुक्रुशुः

[śloka 8]
स तमन्तःपुरे घोरमार्तशब्दं महीपतिः
पुत्रशोकाभिसंतप्तः श्रुत्वा चासीत्सुदुःखितः

[śloka 9]
नाग्निहोत्राण्यहूयन्त नापचन्गृहमेधिनः
अकुर्वन्न प्रजाः कार्यं सूर्यश्चान्तरधीयत

[śloka 10]
व्यसृजन्कवलान्नागा गावो वत्सान्न पाययन्
पुत्रं प्रथमजं लब्ध्वा जननी नाभ्यनन्दत

[śloka 11]
त्रिशङ्कुर्लोहिताङ्गश्च बृहस्पतिबुधावपि
दारुणाः सोममभ्येत्य ग्रहाः सर्वे व्यवस्थिताः

[śloka 12]
नक्षत्राणि गतार्चींषि ग्रहाश्च गततेजसः
विशाखास्तु सधूमाश्च नभसि प्रचकाशिरे

[śloka 13]
कालिकानिलवेगेन महोदधिरिवोत्थितः
रामे वनं प्रव्रजिते नगरं प्रचचाल तत्

[śloka 14]
दिशः पर्याकुलाः सर्वास्तिमिरेणेव संवृताः
न ग्रहो नापि नक्षत्रं प्रचकाशे न किंचन

[śloka 15]
अकस्मान्नागरः सर्वो जनो दैन्यमुपागमत्
आहारे वा विहारे वा न कश्चिदकरोन्मनः

[śloka 16]
शोकपर्यायसंतप्तः सततं दीर्घमुच्छ्वसन्
अयोध्यायां जनः सर्वः शुशोच जगतीपतिम्

[śloka 17]
बाष्पपर्याकुलमुखो राजमार्गगतो जनः
न हृष्टो लक्ष्यते कश्चित्सर्वः शोकपरायणः

[śloka 18]
न वाति पवनः शीतो न शशी सौम्यदर्शनः
न सूर्यस्तपते लोकं सर्वं पर्याकुलं जगत्

[śloka 19]
अनर्थिनः सुताः स्त्रीणां भर्तारो भ्रातरस्तथा
सर्वे सर्वं परित्यज्य राममेवान्वचिन्तयन्

[śloka 20]
ये तु रामस्य सुहृदः सर्वे ते मूढचेतसः
शोकभारेण चाक्रान्ताः शयनं न जहुस्तदा

[śloka 21]
ततस्त्वयोध्या रहिता महात्मना पुरन्दरेणेव मही सपर्वता
चचाल घोरं भयशोकपीडिता सनागयोधाश्वगणा ननाद च

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये अयोध्याकाण्ड एकचत्वारिंशः सर्गः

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
