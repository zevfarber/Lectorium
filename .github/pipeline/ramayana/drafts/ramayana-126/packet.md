# Draft packet — ramayana-126: Rāma crosses the land of Kosala (Ayodhyākāṇḍa 49; Ayodhyākāṇḍa)

Model of shape and register: ramayana-002.json (the pilot). Conventions: conventions.md.
70 novel tokens (novel-forms.json), 77 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
रामोऽपि रात्रिशेषेण तेनैव महदन्तरम्
जगाम पुरुषव्याघ्रः पितुराज्ञामनुस्मरन्

[śloka 2]
तथैव गच्छतस्तस्य व्यपायाद्रजनी शिवा
उपास्य स शिवां संध्यां विषयान्तं व्यगाहत

[śloka 3]
ग्रामान्विकृष्टसीमान्तान्पुष्पितानि वनानि च
पश्यन्नतिययौ शीघ्रं शनैरिव हयोत्तमैः
शृण्वन्वाचो मनुष्याणां ग्रामसंवासवासिनाम्

[śloka 4]
राजानं धिग्दशरथं कामस्य वशमास्थितम्
हा नृशंसाद्य कैकेयी पापा पापानुबन्धिनी

[śloka 5]
तीक्ष्णा संभिन्नमर्यादा तीक्ष्णकर्मणि वर्तते

[śloka 6]
या पुत्रमीदृशं राज्ञः प्रवासयति धार्मिकम्
वनवासे महाप्राज्ञं सानुक्रोशं जितेन्द्रियम्

[śloka 7]
कथं नाम महाभागा सीता जनकनन्दिनी
सदा सुखेष्वभिरता दुःखान्यनुभविष्यति

[śloka 8]
अहो दशरथो राजा निःस्नेहः स्वसुतं प्रियम्
प्रजानामनघं रामं परित्यक्तुमिहेच्छति

[śloka 9]
एता वाचो मनुष्याणां ग्रामसंवासवासिनाम्
शृण्वन्नतिययौ वीरः कोसलान्कोसलेश्वरः

[śloka 10]
ततो वेदश्रुतिं नाम शिववारिवहां नदीम्
उत्तीर्याभिमुखः प्रायादगस्त्याध्युषितां दिशम्

[śloka 11]
गत्वा तु सुचिरं कालं ततः शिवजलां नदीम्
गोमतीं गोयुतानूपामतरत्सागरंगमाम्

[śloka 12]
गोमतीं चाप्यतिक्रम्य राघवः शीघ्रगैर्हयैः
मयूरहंसाभिरुतां ततार स्यन्दिकां नदीम्

[śloka 13]
स महीं मनुना राज्ञा दत्तामिक्ष्वाकवे पुरा
स्फीतां राष्ट्रावृतां रामो वैदेहीमन्वदर्शयत्

[śloka 14]
सूत इत्येवं चाभाष्य सारथिं तमभीक्ष्णशः
हंसमत्तस्वरः श्रीमानुवाच पुरुषर्षभः

[śloka 15]
कदाहं पुनरागम्य सरय्वाः पुष्पिते वने
मृगयां पर्यटिष्यामि मात्रा पित्रा च संगतः

[śloka 16]
राजर्षीणां हि लोकेऽस्मिन्रत्यर्थं मृगया वने
काले वृतां तां मनुजैंर्धन्विनामभिकाङ्क्षिताम्

[śloka 17]
नात्यर्थमभिकाङ्क्षामि मृगयां सरयूवने
रतिर्ह्येषातुला लोके राजर्षिगणसंमता

[śloka 18]
स तमध्वानमैक्ष्वाकः सूतं मधुरया गिरा
तं तमर्थमभिप्रेत्य ययौ वाक्यमुदीरयन्

[colophon]
इत्यार्षे श्रीमद्रामायणे वाल्मीकीय आदिकाव्ये अयोध्याकाण्ड एकोनपञ्चाशः सर्गः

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
