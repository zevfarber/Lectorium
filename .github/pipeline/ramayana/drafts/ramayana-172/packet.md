# Draft packet — ramayana-172: The river Mandākinī (Ayodhyākāṇḍa 95; Ayodhyākāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
70 novel tokens (novel-forms.json), 73 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
अथ शैलाद्विनिष्क्रम्य मैथिलीं कोसलेश्वरः
अदर्शयच्छुभजलां रम्यां मन्दाकिनीं नदीम्

[śloka 2]
अब्रवीच्च वरारोहां चारुचन्द्रनिभाननाम्
विदेहराजस्य सुतां रामो राजीवलोचनः

[śloka 3]
विचित्रपुलिनां रम्यां हंससारससेविताम्
कमलैरुपसंपन्नां पश्य मन्दाकिनीं नदीम्

[śloka 4]
नानाविधैस्तीररुहैर्वृतां पुष्पफलद्रुमैः
राजन्तीं राजराजस्य नलिनीमिव सर्वतः

[śloka 5]
मृगयूथनिपीतानि कलुषाम्भांसि सांप्रतम्
तीर्थानि रमणीयानि रतिं संजनयन्ति मे

[śloka 6]
जटाजिनधराः काले वल्कलोत्तरवाससः
ऋषयस्त्ववगाहन्ते नदीं मन्दाकिनीं प्रिये

[śloka 7]
आदित्यमुपतिष्ठन्ते नियमादूर्ध्वबाहवः
एते परे विशालाक्षि मुनयः संशितव्रताः

[śloka 8]
मारुतोद्धूतशिखरैः प्रनृत्त इव पर्वतः
पादपैः पत्रपुष्पाणि सृजद्भिरभितो नदीम्

[śloka 9]
क्वचिन्मणिनिकाशोदां क्वचित्पुलिनशालिनीम्
क्वचित्सिद्धजनाकीर्णां पश्य मन्दाकिनीं नदीं

[śloka 10]
निर्धूतान्वायुना पश्य विततान्पुष्पसंचयान्
पोप्लूयमानानपरान्पश्य त्वं जलमध्यगान्

[śloka 11]
तांश्चातिवल्गुवचसो रथाङ्गाह्वयना द्विजाः
अधिरोहन्ति कल्याणि विकूजन्तः शुभा गिरः

[śloka 12]
दर्शनं चित्रकूटस्य मन्दाकिन्याश्च शोभने
अधिकं पुरवासाच्च मन्ये च तव दर्शनात्

[śloka 13]
विधूतकलुषैः सिद्धैस्तपोदमशमान्वितैः
नित्यविक्षोभितजलां विगाहस्व मया सह

[śloka 14]
सखीवच्च विगाहस्व सीते मन्दाकिनीं नदीम्
कमलान्यवमज्जन्ती पुष्कराणि च भामिनि

[śloka 15]
त्वं पौरजनवद्व्यालानयोध्यामिव पर्वतम्
मन्यस्व वनिते नित्यं सरयूवदिमां नदीम्

[śloka 16]
लक्ष्मणश्चापि धर्मात्मा मन्निदेशे व्यवस्थितः
त्वं चानुकूलं वैदेहि प्रीतिं जनयथो मम

[śloka 17]
उपस्पृशंस्त्रिषवणं मधुमूलफलाशनः
नायोध्यायै न राज्याय स्पृहयेऽद्य त्वया सह

[śloka 18]
इमां हि रम्यां मृगयूथशालिनीं निपीततोयां गजसिंहवानरैः
सुपुष्पितैः पुष्पधरैरलङ्कृतां न सोऽस्ति यः स्यादगतक्लमः सुखी

[śloka 19]
इतीव रामो बहुसंगतं वचः प्रियासहायः सरितं प्रति ब्रुवन्
चचार रम्यं नयनाञ्जनप्रभं स चित्रकूटं रघुवंशवर्धनः

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये अयोध्याकाण्डे पञ्चनवतितमः सर्गः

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
