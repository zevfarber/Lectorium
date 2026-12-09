# Draft packet — ramayana-009: Sumantra tells of Ṛśyaśṛṅga (Bālakāṇḍa 9; Bālakāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
134 novel tokens (novel-forms.json), 24 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
एतच्छ्रुत्वा रहः सूतो राजानमिदमब्रवीत्
ऋत्विग्भिरुपदिष्टोऽयं पुरावृत्तो मया श्रुतः

[śloka 2]
सनत्कुमारो भगवान्पूर्वं कथितवान्कथाम्
ऋषीणां संनिधौ राजंस्तव पुत्रागमं प्रति

[śloka 3]
कश्यपस्य तु पुत्रोऽस्ति विभण्डक इति श्रुतः
ऋश्यशृङ्ग इति ख्यातस्तस्य पुत्रो भविष्यति

[śloka 4]
स वने नित्यसंवृद्धो मुनिर्वनचरैः सह
नान्यं जानाति विप्रेन्द्रो नित्यं पित्रनुवर्तनात्

[śloka 5]
द्वैविध्यं ब्रह्मचर्यस्य भविष्यति महात्मनः
लोकेषु प्रथितं राजन् विप्रैश्च कथितं सदा

[śloka 6]
तस्यैवं वर्तमानस्य कालः समभिवर्तत
अग्निं शुश्रूषमाणस्य पितरं च यशस्विनम्

[śloka 7]
एतस्मिन्नेव काले तु रोमपादः प्रतापवान्
अङ्गेषु प्रथितो राजा भविष्यति महाबलः

[śloka 8]
तस्य व्यतिक्रमाद्राज्ञो भविष्यति सुदारुणा
अनावृष्टिः सुघोरा वै सर्वभूतभयावहा

[śloka 9]
अनावृष्ट्यां तु वृत्तायां राजा दुःखसमन्वितः
ब्राह्मणाञ्छ्रुतवृद्धांश्च समानीय प्रवक्ष्यति

[śloka 10]
भवन्तः श्रुतधर्माणो लोकचारित्रवेदिनः
समादिशन्तु नियमं प्रायश्चित्तं यथा भवेत्

[śloka 11]
वक्ष्यन्ति ते महीपालं ब्राह्मणा वेदपारगाः
विभण्डकसुतं राजन्सर्वोपायैरिहानय

[śloka 12]
आनाय्य च महीपाल ऋश्यशृङ्गं सुसत्कृतम्
प्रयच्छ कन्यां शान्तां वै विधिना सुसमाहितः

[śloka 13]
तेषां तु वचनं श्रुत्वा राजा चिन्तां प्रपत्स्यते
केनोपायेन वै शक्य इहानेतुं स वीर्यवान्

[śloka 14]
ततो राजा विनिश्चित्य सह मन्त्रिभिरात्मवान्
पुरोहितममात्यांश्च ततः प्रेष्यति सत्कृतान्

[śloka 15]
ते तु राज्ञो वचः श्रुत्वा व्यथिता विनताननाः
न गच्छेम ऋषेर्भीता अनुनेष्यन्ति तं नृपम्

[śloka 16]
वक्ष्यन्ति चिन्तयित्वा ते तस्योपायांश्च तत्क्षमान्
आनेष्यामो वयं विप्रं न च दोषो भविष्यति

[śloka 17]
एवमङ्गाधिपेनैव गणिकाभिर्ऋषेः सुतः
आनीतोऽवर्षयद्देवः शान्ता चास्मै प्रदीयते

[śloka 18]
ऋश्यशृङ्गस्तु जामाता पुत्रांस्तव विधास्यति
सनत्कुमारकथितमेतावद्व्याहृतं मया

[śloka 19]
अथ हृष्टो दशरथः सुमन्त्रं प्रत्यभाषत
यथर्श्यशृङ्गस्त्वानीतो विस्तरेण त्वयोच्यताम्

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये बालकाण्डे नवमः सर्गः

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
