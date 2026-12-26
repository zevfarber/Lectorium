# Draft packet — ramayana-327: Saṃpāti hears the name of Jaṭāyus (Kiṣkindhākāṇḍa 56; Kiṣkindhākāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
51 novel tokens (novel-forms.json), 95 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
उपविष्टास्तु ते सर्वे यस्मिन्प्रायं गिरिस्थले
हरयो गृध्रराजश्च तं देशमुपचक्रमे

[śloka 2]
संपातिर्नाम नाम्ना तु चिरंजीवी विहंगमः
भ्राता जटायुषः श्रीमान्प्रख्यातबलपौरुषः

[śloka 3]
कन्दरादभिनिष्क्रम्य स विन्ध्यस्य महागिरेः
उपविष्टान्हरीन्दृष्ट्वा हृष्टात्मा गिरमब्रवीत्

[śloka 4]
विधिः किल नरं लोके विधानेनानुवर्तते
यथायं विहितो भक्ष्यश्चिरान्मह्यमुपागतः

[śloka 5]
परं पराणां भक्षिष्ये वानराणां मृतं मृतम्
उवाचेदं वचः पक्षी तान्निरीक्ष्य प्लवङ्गमान्

[śloka 6]
तस्य तद्वचनं श्रुत्वा भक्ष्यलुब्धस्य पक्षिणः
अङ्गदः परमायस्तो हनुमन्तमथाब्रवीत्

[śloka 7]
पश्य सीतापदेशेन साक्षाद्वैवस्वतो यमः
इमं देशमनुप्राप्तो वानराणां विपत्तये

[śloka 8]
रामस्य न कृतं कार्यं राज्ञो न च वचः कृतम्
हरीणामियमज्ञाता विपत्तिः सहसागता

[śloka 9]
वैदेह्याः प्रियकामेन कृतं कर्म जटायुषा
गृध्रराजेन यत्तत्र श्रुतं वस्तदशेषतः

[śloka 10]
तथा सर्वाणि भूतानि तिर्यग्योनिगतान्यपि
प्रियं कुर्वन्ति रामस्य त्यक्त्वा प्राणान्यथा वयम्
अन्योन्यमुपकुर्वन्ति स्नेहकारुण्ययन्त्रिताः

[śloka 11]
तेन तस्योपकारार्थं त्यजतात्मानमात्मना
प्रियं कृतं हि रामस्य धर्मज्ञेन जटायुषा

[śloka 12]
राघवार्थे परिश्रान्ता वयं संत्यक्तजीविताः
कान्ताराणि प्रपन्नाः स्म न च पश्याम मैथिलीं

[śloka 13]
स सुखी गृध्रराजस्तु रावणेन हतो रणे
मुक्तश्च सुग्रीवभयाद्गतश्च परमां गतिम्

[śloka 14]
जटायुषो विनाशेन राज्ञो दशरथस्य च
हरणेन च वैदेह्याः संशयं हरयो गताः

[śloka 15]
रामलक्ष्मणयोर्वास अरण्ये सह सीतया
राघवस्य च बाणेन वालिनश्च तथा वधः

[śloka 16]
रामकोपादशेषाणां राक्षसानां तथा वधः
कैकेय्या वरदानेन इदं हि विकृतं कृतम्

[śloka 17]
तदसुखमनुकीर्तितं वचो भुवि पतितांश्च समीक्ष्य वानरान्
भृशचलितमतिर्महामतिः कृपणमुदाहृतवान्स गृध्रराट्

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये किष्किन्धाकाण्डे षट्पञ्चाशः सर्गः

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
