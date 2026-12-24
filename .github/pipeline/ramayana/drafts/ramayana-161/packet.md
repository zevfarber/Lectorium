# Draft packet — ramayana-161: Guha’s alarm (Ayodhyākāṇḍa 84; Ayodhyākāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
72 novel tokens (novel-forms.json), 88 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
ततो निविष्टां ध्वजिनीं गङ्गामन्वाश्रितां नदीम्
निषादराजो दृष्ट्वैव ज्ञातीन्संत्वरितोऽब्रवीत्

[śloka 2]
महतीयमितः सेना सागराभा प्रदृश्यते
नास्यान्तमधिगच्छामि मनसापि विचिन्तयन्

[śloka 3]
यथा तु खलु दुर्बुद्धिर्भरतः स्वयमागतः
स एष हि महाकायः कोविदारध्वजो रथे

[śloka 4]
बन्धयिष्यति वा दाशानथवास्मान्वधिष्यति
अथ दाशरथिं रामं पित्रा राज्याद्विवासितम्

[śloka 5]
संपन्नां श्रियमन्विच्छंस्तस्य राज्ञः सुदुर्लभाम्
भरतः कैकयीपुत्रो हन्तुं समधिगच्छति

[śloka 6]
भर्ता चैव सखा चैव रामो दाशरथिर्मम
तस्यार्थकामाः सन्नद्धा गङ्गानूपे प्रतिष्ठत

[śloka 7]
तिष्ठन्तु सर्वे दाशाश्च गङ्गामन्वाश्रिता नदीम्
बलयुक्ता नदीरक्षा मांसमूलफलाशनाः

[śloka 8]
नावां शतानां पञ्चानां कैवर्तानां शतं शतम्
सन्नद्धानां यथा यूनां तिष्ठन्त्वित्यभ्यचोदयत्

[śloka 9]
यदा तुष्टस्तु भरतो रामस्येह भविष्यति
सेयं स्वस्तिमती सेना गङ्गामद्य तरिष्यति

[śloka 10]
इत्युक्त्वोपायनं गृह्य मत्स्यमांसमधूनि च
अभिचक्राम भरतं निषादाधिपतिर्गुहः

[śloka 11]
तमायान्तं तु संप्रेक्ष्य सूतपुत्रः प्रतापवान्
भरतायाचचक्षेऽथ विनयज्ञो विनीतवत्

[śloka 12]
एष ज्ञातिसहस्रेण स्थपतिः परिवारितः
कुशलो दण्डकारण्ये वृद्धो भ्रातुश्च ते सखा

[śloka 13]
तस्मात्पश्यतु काकुत्स्थ त्वां निषादाधिपो गुहः
असंशयं विजानीते यत्र तौ रामलक्ष्मणौ

[śloka 14]
एतत्तु वचनं श्रुत्वा सुमन्त्राद्भरतः शुभम्
उवाच वचनं शीघ्रं गुहः पश्यतु मामिति

[śloka 15]
लब्ध्वाभ्यनुज्ञां संहृष्टो ज्ञातिभिः परिवारितः
आगम्य भरतं प्रह्वो गुहो वचनमब्रवीत्

[śloka 16]
निष्कुटश्चैव देशोऽयं वञ्चिताश्चापि ते वयम्
निवेदयामस्ते सर्वे स्वके दासकुले वस

[śloka 17]
अस्ति मूलं फलं चैव निषादैः समुपाहृतम्
चार्द्रं च मांसं शुष्कं च वन्यं चोच्चावचं महत्

[śloka 18]
आशंसे स्वाशिता सेना वत्स्यतीमां विभावरीम्
अर्चितो विविधैः कामैः श्वः ससैन्यो गमिष्यसि

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये अयोध्याकाण्डे चतुरशीतितमः सर्गः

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
