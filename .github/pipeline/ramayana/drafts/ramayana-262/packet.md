# Draft packet — ramayana-262: Lakṣmaṇa reminds Rāma of his own teaching (Araṇyakāṇḍa 66; Araṇyakāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
73 novel tokens (novel-forms.json), 101 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
तं तथा शोकसंतप्तं विलपन्तमनाथवत्
मोहेन महताविष्टं परिद्यूनमचेतनम्

[śloka 2]
ततः सौमित्रिराश्वास्य मुहूर्तादिव लक्ष्मणः
रामं संबोधयामास चरणौ चाभिपीडयन्

[śloka 3]
महता तपसा राम महता चापि कर्मणा
राज्ञा दशरथेनासि लब्धोऽमृतमिवामरैः

[śloka 4]
तव चैव गुणैर्बद्धस्त्वद्वियोगान्महीपतिः
राजा देवत्वमापन्नो भरतस्य यथा श्रुतम्

[śloka 5]
यदि दुःखमिदं प्राप्तं काकुत्स्थ न सहिष्यसे
प्राकृतश्चाल्पसत्त्वश्च इतरः कः सहिष्यति

[śloka 6]
दुःखितो हि भवाँल्लोकांस्तेजसा यदि धक्ष्यते
आर्ताः प्रजा नरव्याघ्र क्वनु यास्यन्ति निर्वृतिम्

[śloka 7]
लोकस्वभाव एवैष ययातिर्नहुषात्मजः
गतः शक्रेण सालोक्यमनयस्तं तमः स्पृशत्

[śloka 8]
महर्षिर्यो वसिष्ठस्तु यः पितुर्नः पुरोहितः
अह्ना पुत्रशतं जज्ञे तथैवास्य पुनर्हतम्

[śloka 9]
या चेयं जगतां माता देवी लोकनमस्कृता
अस्याश्च चलनं भूमेर्दृश्यते सत्यसंश्रव

[śloka 10]
यौ धर्मौ जगतां नेत्रौ यत्र सर्वं प्रतिष्ठितम्
आदित्यचन्द्रौ ग्रहणमभ्युपेतौ महाबलौ

[śloka 11]
सुमहान्त्यपि भूतानि देवाश्च पुरुषर्षभ
न दैवस्य प्रमुञ्चन्ति सर्वभूतादिदेहिनः

[śloka 12]
शक्रादिष्वपि देवेषु वर्तमानौ नयानयौ
श्रूयेते नरशार्दूल न त्वं शोचितुर्हसि

[śloka 13]
नष्टायामपि वैदेह्यां हृतायामपि चानघ
शोचितुं नार्हसे वीर यथान्यः प्राकृतस्तथा

[śloka 14]
त्वद्विधा नहि शोचन्ति सततं सत्यदर्शिनः
सुमहत्स्वपि कृच्छ्रेषु रामानिर्विण्णदर्शनाः

[śloka 15]
तत्त्वतो हि नरश्रेष्ठ बुद्ध्या समनुचिन्तय
बुद्ध्या युक्ता महाप्राज्ञा विजानन्ति शुभाशुभे

[śloka 16]
अदृष्टगुणदोषाणामधृतानां च कर्मणाम्
नान्तरेण क्रियां तेषां फलमिष्टं प्रवर्तते

[śloka 17]
त्वमेव हि पुरा राम मामेवं बहुशोऽन्वशाः
अनुशिष्याद्धि कोनु त्वामपि साक्षाद्बृहस्पतिः

[śloka 18]
बुद्धिश्च ते महाप्राज्ञ देवैरपि दुरन्वया
शोकेनाभिप्रसुप्तं ते ज्ञानं संबोधयाम्यहम्

[śloka 19]
दिव्यं च मानुषं च त्वमात्मनश्च पराक्रमम्
इक्ष्वाकुवृषभावेक्ष्य यतस्व द्विषतां वधे

[śloka 20]
किं ते सर्वविनाशेन कृतेन पुरुषर्षभ
तमेव त्वं रिपुं पापं विज्ञायोद्धर्तुमर्हसि

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये आरण्यकाण्डे षट्षष्टितमः सर्गः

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
