# Draft packet — ramayana-178: Bharata tells of the king’s death (Ayodhyākāṇḍa 101; Ayodhyākāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
32 novel tokens (novel-forms.json), 61 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
रामस्य वचनं श्रुत्वा भरतः प्रत्युवाच ह
किं मे धर्माद्विहीनस्य राजधर्मः करिष्यति

[śloka 2]
शाश्वतोऽयं सदा धर्मः स्थितोऽस्मासु नरर्षभ
ज्येष्ठपुत्रे स्थिते राजन्न कनीयान्नृपो भवेत्

[śloka 3]
स समृद्धां मया सार्धमयोध्यां गच्छ राघव
अभिषेचय चात्मानं कुलस्यास्य भवाय नः

[śloka 4]
राजानं मानुषं प्राहुर्देवत्वे संमतो मम
यस्य धर्मार्थसहितं वृत्तमाहुरमानुषम्

[śloka 5]
केकयस्थे च मयि तु त्वयि चारण्यमाश्रिते
दिवमार्यो गतो राजा यायजूकः सतां मतः

[śloka 6]
निष्क्रान्तमात्रे भवति सहसीते सलक्ष्मणे
दुःखशोकाभिभूतस्तु राजा त्रिदिवमभ्यगात्

[śloka 7]
उत्तिष्ठ पुरुषव्याघ्र क्रियतामुदकं पितुः
अहं चायं च शत्रुघ्नः पूर्वमेव कृतोदकौ

[śloka 8]
प्रियेण खलु दत्तं हि पितृलोकेषु राघव
अक्षय्यं भवतीत्याहुर्भवांश्चैव पितुः प्रियः

[śloka 9]
त्वामेव शोचंस्तव दर्शनेप्सुस्त्वय्येव सक्तामनिवर्त्य बुद्धिम्
त्वया विहीनस्तव शोकरुग्णस्त्वां संस्मरन्नस्तमितः पिता ते

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये अयोध्याकाण्ड एकोत्तरशततमः सर्गः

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
