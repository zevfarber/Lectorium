# Draft packet — ramayana-115: Daśaratha speaks for Sītā, and Rāma for his mother (Ayodhyākāṇḍa 38; Ayodhyākāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
84 novel tokens (novel-forms.json), 94 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
तस्यां चीरं वसानायां नाथवत्यामनाथवत्
प्रचुक्रोश जनः सर्वो धिक् त्वां दशरथं त्विति

[śloka 2]
तेन तत्र प्रणादेन दुःखितः स महीपतिः
चिच्छेद जीविते श्रद्धां धर्मे यशसि चात्मनः

[śloka 3]
स निःश्वस्योष्णमैक्ष्वाकस्तां भार्यामिदमब्रवीत्
कैकेयि कुशचीरेण न सीता गन्तुमर्हति

[śloka 4]
सुकुमारी च बाला च सततं च सुखोचिता
नेयं वनस्य योग्येति सत्यमाह गुरुर्मम

[śloka 5]
इयं हि कस्यापकरोति किंचित्तपस्विनी राजवरस्य कन्या
या चीरमासाद्य जनस्य मध्ये स्थिता विसंज्ञा श्रमणीव काचित्

[śloka 6]
चीराण्यपास्याज्जनकस्य कन्या नेयं प्रतिज्ञा मम दत्तपूर्वा
यथासुखं गच्छतु राजपुत्री वनं समग्रा सह सर्वरत्नैः

[śloka 7]
अजीवनार्हेण मया नृशंसा कृता प्रतिज्ञा नियमेन तावत्
त्वया हि बाल्यात्प्रतिपन्नमेतत्तन्मां दहेद्वेणुमिवात्मपुष्पम्

[śloka 8]
रामेण यदि ते पापे किंचित्कृतमशोभनम्
अपकारः क इह ते वैदेह्या दर्शितोऽथ मे

[śloka 9]
मृगीवोत्फुल्लनयना मृदुशीला तपस्विनी
अपकारं कमिह ते करोति जनकात्मजा

[śloka 10]
ननु पर्याप्तमेतत्ते पापे रामविवासनम्
किमेभिः कृपणैर्भूयः पातकैरपि ते कृतैः

[śloka 11]
प्रतिज्ञातं मया तावत्त्वयोक्तं देवि शृण्वता
रामं यदभिषेकाय त्वमिहागतमब्रवीः

[śloka 12]
तत्त्वेतत्समतिक्रम्य निरयं गन्तुमिच्छसि
मैथिलीमपि या हि त्वमीक्षसे चीरवासिनीम्

[śloka 13]
इतीव राजा विलपन्महात्मा शोकस्य नान्तं स ददर्श किंचित्
भृशातुरत्वाच्च पपात भूमौ तेनैव पुत्रव्यसने निमग्नः

[śloka 14]
एवं ब्रुवन्तं पितरं रामः संप्रस्थितो वनम्
अवाक्शिरसमासीनमिदं वचनमब्रवीत्

[śloka 15]
इयं धार्मिक कौसल्या मम माता यशस्विनी
वृद्धा चाक्षुद्रशीला च न च त्वां देव गर्हते

[śloka 16]
मया विहीनां वरद प्रपन्नां शोकसागरम्
अदृष्टपूर्वव्यसनां भूयः संमन्तुमर्हसि

[śloka 17]
पुत्रशोकं यथा नर्च्छेत्त्वया पूज्येन पूजिता
मां हि संचिन्तयन्ती सा त्वयि जीवेत्तपस्विनी

[śloka 18]
इमां महेन्द्रोपम जातगर्धिनीं तथा विधातुं जननीं ममार्हसि
यथा वनस्थे मयि शोककर्शिता न जीवितं न्यस्य यमक्षयं व्रजेत्

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये अयोध्याकाण्डेऽष्टत्रिंशः सर्गः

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
