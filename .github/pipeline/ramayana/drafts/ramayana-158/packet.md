# Draft packet — ramayana-158: Vasiṣṭha calls the assembly (Ayodhyākāṇḍa 81; Ayodhyākāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
56 novel tokens (novel-forms.json), 71 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
ततो नान्दीमुखीं रात्रिं भरतं सूतमागधाः
तुष्टुवुर्वाग्विशेषज्ञाः स्तवैर्मङ्गलसंहितैः

[śloka 2]
सुवर्णकोणाभिहतः प्राणदद्यामदुन्दुभिः
दध्मुः शङ्खांश्च शतशो नादांश्चोच्चावचस्वरान्

[śloka 3]
स तूर्यघोषः सुमहान्दिवमापूरयन्निव
भरतं शोकसंतप्तं भूयः शोकैररन्ध्रयत्

[śloka 4]
ततः प्रबुद्धो भरतस्तं घोषं संनिवर्त्य च
नाहं राजेति चाप्युक्त्वा शत्रुघ्नमिदमब्रवीत्

[śloka 5]
पश्य शत्रुघ्न कैकेय्या लोकस्यापकृतं महत्
विसृज्य मयि दुःखानि राजा दशरथो गतः

[śloka 6]
तस्यैषा धर्मराजस्य धर्ममूला महात्मनः
परिभ्रमति राजश्रीर्नौरिवाकर्णिका जले

[śloka 7]
यो हि नः सुमहान्नाथः सोऽपि प्रव्राजितो वनम्
अनया धर्ममुत्सृज्य मात्रा मे राघवः स्वयं

[śloka 8]
इत्येवं भरतं प्रेक्ष्य विलपन्तं विचेतनम्
कृपणं रुरुदुः सर्वाः सस्वरं योषितस्तदा

[śloka 9]
तथा तस्मिन्विलपति वसिष्ठो राजधर्मवित्
सभामिक्ष्वाकुनाथस्य प्रविवेश महायशाः

[śloka 10]
शातकुम्भमयीं रम्यां मणिरत्नसमाकुलाम्
सुधर्मामिव धर्मात्मा सगणः प्रत्यपद्यत

[śloka 11]
स काञ्चनमयं पीठं सुखास्तरणसंवृतम्
अध्यास्त सर्ववेदज्ञो दूताननुशशास च

[śloka 12]
ब्राह्मणान्क्षत्रियान्वैश्यानमात्यान्गणवल्लभान्
क्षिप्रमानयताव्यग्राः कृत्यमात्ययिकं हि नः

[śloka 13]
सराजभृत्यं शत्रुघ्नं भरतं च यशस्विनम्
युधाजितं सुमन्त्रं च ये च तत्र हिता जनाः

[śloka 14]
ततो हलहलाशब्दः सुमहान्समपद्यत
रथैरश्वैर्गजैश्चापि जनानामुपगच्छताम्

[śloka 15]
ततो भरतमायान्तं शतक्रतुमिवामराः
प्रत्यनन्दन्प्रकृतयो यथा दशरथं तथा

[śloka 16]
ह्रद इव तिमिनागसंवृतः स्तिमितजलो मणिशङ्खशर्करः
दशरथसुतशोभिता सभा सदशरथेव बभौ यथा पुरा

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये अयोध्याकाण्ड एकाशीतितमः सर्गः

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
