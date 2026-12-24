# Draft packet — ramayana-146: Bharata’s dream (Ayodhyākāṇḍa 69; Ayodhyākāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
101 novel tokens (novel-forms.json), 85 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
यामेव रात्रिं ते दूताः प्रविशन्ति स्म तां पुरीम्
भरतेनापि तां रात्रिं स्वप्नो दृष्टोऽयमप्रियः

[śloka 2]
व्युष्टामेव तु तां रात्रिं दृष्ट्वा तं स्वप्नमप्रियम्
पुत्रो राजाधिराजस्य सुभृशं पर्यतप्यत

[śloka 3]
तप्यमानं समाज्ञाय वयस्याः प्रियवादिनः
आयासं हि विनेष्यन्तः सभायां चक्रिरे कथाः

[śloka 4]
वादयन्ति तथा शान्तिं लासयन्त्यपि चापरे
नाटकान्यपरे प्राहुर्हास्यानि विविधानि च

[śloka 5]
स तैर्महात्मा भरतः सखिभिः प्रियवादिभिः
गोष्ठीहास्यानि कुर्वद्भिर्न प्राहृष्यत राघवः

[śloka 6]
तमब्रवीत्प्रियसखो भरतं सखिभिर्वृतम्
सुहृद्भिः पर्युपासीनः किं सखे नानुमोदसे

[śloka 7]
एवं ब्रुवाणं सुहृदं भरतः प्रत्युवाच ह
शृणु त्वं यन्निमित्तं मे दैन्यमेतदुपागतम्

[śloka 8]
स्वप्ने पितरमद्राक्षं मलिनं मुक्तमूर्धजम्
पतन्तमद्रिशिखरात्कलुषे गोमयह्रदे

[śloka 9]
प्लवमानश्च मे दृष्टः स तस्मिन्गोमयह्रदे
पिबन्नञ्जलिना तैलं हसन्नपि मुहुर्मुहुः

[śloka 10]
ततस्तिलोदनं भुक्त्वा पुनः पुनरधःशिराः
तैलेनाभ्यक्तसर्वाङ्गस्तैलमेवावगाहत

[śloka 11]
स्वप्नेऽपि सागरं शुष्कं चन्द्रं च पतितं भुवि
उपरुद्धां च जगतीं तमसेव समावृताम्

[śloka 12]
औपवाह्यस्य नागस्य विषाणं शकलीकृतम्
सहसा चापि संशान्तं ज्वलितं जातवेदसम्

[śloka 13]
अवतीर्णां च पृथिवीं शुष्कांश्च विविधान्द्रुमान्
अहं पश्यामि विध्वस्तान्सधूमांश्चापि पर्वतान्

[śloka 14]
पीठे कार्ष्णायसे चैनं निषण्णं कृष्णवाससम्
प्रहसन्ति स्म राजानं प्रमदाः कृष्णपिङ्गलाः

[śloka 15]
त्वरमाणश्च धर्मात्मा रक्तमाल्यानुलेपनः
रथेन खरयुक्तेन प्रयातो दक्षिणामुखः

[śloka 16]
प्रहसन्तीव राजानं प्रमदा रक्तवासिनी
प्रकर्षन्ती मया दृष्टा राक्षसी विकृतानना

[śloka 17]
एवमेतन्मया दृष्टमिमां रात्रिं भयावहाम्
अहं रामोऽथ वा राजा लक्ष्मणो वा मरिष्यति

[śloka 18]
नरो यानेन यः स्वप्ने खरयुक्तेन याति हि
अचिरात्तस्य धूमाग्रं चितायां संप्रदृश्यते

[śloka 19]
एतन्निमित्तं दीनोऽहं तन्न वः प्रतिपूजये
शुष्यतीव च मे कण्ठो न स्वस्थमिव मे मनः

[śloka 20]
न पश्यामि भयस्थानं भयं चैवोपधारये
भ्रष्टश्च स्वरयोगो मे च्छाया चोपहता मम

[śloka 21]
जुगुप्सन्निव चात्मानं न च पश्यामि कारणम्

[śloka 22]
इमां हि दुःस्वप्नगतिं निशाम्यतामनेकरूपामवितर्कितां पुरा
भयं महत्तद्धृदयान्न याति मे विचिन्त्य राजानमचिन्त्यदर्शनम्

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये अयोध्याकाण्ड एकोनसप्ततितमः सर्गः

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
