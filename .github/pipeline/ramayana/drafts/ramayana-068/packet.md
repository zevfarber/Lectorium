# Draft packet — ramayana-068: Janaka's envoys at Ayodhyā (Bālakāṇḍa 68; Bālakāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
79 novel tokens (novel-forms.json), 75 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
जनकेन समादिष्टा दूतास्ते क्लान्तवाहनाः
त्रिरात्रमुषिता मार्गे तेऽयोध्यां प्राविशन्पुरीम्

[śloka 2]
ते राजवचनाद्दूता राजवेश्म प्रवेशिताः
ददृशुर्देवसङ्काशं वृद्धं दशरथं नृपम्

[śloka 3]
बद्धाञ्जलिपुटाः सर्वे दूता विगतसाध्वसाः
राजानं प्रयता वाक्यमब्रुवन्मधुराक्षरम्

[śloka 4]
मैथिलो जनको राजा साग्निहोत्रपुरस्कृतम्
कुशलं चाव्ययं चैव सोपाध्यायपुरोहितम्

[śloka 5]
मुहुर्मुहुर्मधुरया स्नेहसंयुक्तया गिरा
जनकस्त्वां महाराजा पृच्छते सपुरःसरम्

[śloka 6]
पृष्ट्वा कुशलमव्यग्रं वैदेहो मिथिलाधिपः
कौशिकानुमते वाक्यं भवन्तमिदमब्रवीत्

[śloka 7]
पूर्वं प्रतिज्ञा विदिता वीर्यशुल्का ममात्मजा
राजानश्च कृतामर्षा निर्वीर्या विमुखीकृताः

[śloka 8]
सेयं मम सुता राजन्विश्वामित्रपुरःसरैः
यदृच्छयाऽऽगतैर्वीरैर्निर्जिता तव पुत्रकैः

[śloka 9]
तच्च राजन्धनुर्दिव्यं मध्ये भग्नं महात्मना
रामेण हि महाराज महत्यां जनसंसदि

[śloka 10]
अस्मै देया मया सीता वीर्यशुल्का महात्मने
प्रतिज्ञां तर्तुमिच्छामि तदनुज्ञातुमर्हसि

[śloka 11]
सोपाध्यायो महाराज पुरोहितपुरःसरः
शीघ्रमागच्छ भद्रं ते द्रष्टुमर्हसि राघवौ

[śloka 12]
प्रीतिं च मम राजेन्द्र निर्वर्तयितुमर्हसि
पुत्रयोरुभयोरेव प्रीतिं त्वमपि लप्स्यसे

[śloka 13]
एवं विदेहाधिपतिर्मधुरं वाक्यमब्रवीत्
विश्वामित्राभ्यनुज्ञातः शतानन्दमते स्थितः

[śloka 14]
दूतवाक्यं तु तच्छ्रुत्वा राजा परमहर्षितः
वसिष्ठं वामदेवं च मन्त्रिणोऽन्यांश्च सोब्रवीत्

[śloka 15]
गुप्तः कुशिकपुत्रेण कौसल्यानन्दवर्धनः
लक्ष्मणेन सह भ्रात्रा विदेहेषु वसत्यसौ

[śloka 16]
दृष्टवीर्यस्तु काकुत्स्थो जनकेन महात्मना
संप्रदानं सुतायास्तु राघवे कर्तुमिच्छति

[śloka 17]
यदि वो रोचते वृत्तं जनकस्य महात्मनः
पुरीं गच्छामहे शीघ्रं माभूत्कालस्य पर्ययः

[śloka 18]
मन्त्रिणों बाढमित्याहुः सह सर्वैर्महर्षिभिः
सुप्रीतश्चाब्रवीद्राजा श्वो यात्रेति स मन्त्रिणः

[śloka 19]
मन्त्रिणस्तां नरेन्द्रस्य रात्रिं परमसत्कृताः
ऊषुस्ते मुदिताः सर्वे गुणैः सर्वैः समन्विताः

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये बालकाण्डेऽष्टषष्टितमः सर्गः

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
