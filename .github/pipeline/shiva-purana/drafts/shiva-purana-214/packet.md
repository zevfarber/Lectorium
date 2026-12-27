# Draft packet — shiva-purana-214: The ten descents and their śaktis (Śatarudra Saṃhitā 17; story: Śatarudra Saṃhitā · The forms of Śiva)

Model of shape and register: shiva-purana-001.json (the pilot). Conventions: conventions.md.
84 novel tokens (novel-forms.json), 54 known (known-forms.json — reuse their readings and glosses).

## The established text (cut your units from it by script; never retype)

[śloka 1]
शृण्वथो गिरिशस्याद्यावतारान् दशसंख्यकान्
महाकलमुखान् भक्त्योपासनाकाण्डसेवितान्

[śloka 2]
तत्राद्यो हि महाकालो भुक्तिमुक्तिप्रदस्सताम्
शक्तिस्तत्रमहाकाली भक्तेप्सितफलप्रदा

[śloka 3]
तारनामा द्वितीयश्च तारा शक्तिस्तथैव सा
भुक्तिमुक्तिप्रदौ चोभौ स्वसेवकसुखप्रदौ

[śloka 4]
भुवनेशो हि बालाह्वस्तृतीयः परिकीर्तितः
भुवनेशी शिवा तत्र बालाह्वा सुखदा सताम्

[śloka 5]
श्रीविद्येशः षोडशाह्वः श्रीर्विद्या षोडशी शिवा
चतुर्थो भक्तसुखदो भुक्तिमुक्तिफलप्रदः

[śloka 6]
पञ्चमो भैरवः ख्यातः सर्वदा भक्तकामदः
भैरवी गिरिजा तत्र सदुपासककामदा

[śloka 7]
छिन्नमस्तकनामासौ शिवः षष्ठः प्रकीर्तितः
भक्तकामप्रदा चैव गिरिजा छिन्नमस्तका

[śloka 8]
धूमवान् सप्तमः शम्भुस्सर्वकामफलप्रदः
धूमावती शिवा तत्र सदुपासककामदा

[śloka 9]
शिवावतारः सुखदो ह्यष्टमो बगलामुखः
शक्तिस्तत्र महानन्दा विख्याता बगलामुखी

[śloka 10]
शिवावतारो मातङ्गो नवमः परिकीर्तितः
मातंगी तत्र शर्वाणी सर्वकामफलप्रदा

[śloka 11]
दशमः कमलः शम्भुर्भुक्तिमुक्तिफलप्रदः
कमला गिरिजा तत्र स्वभक्तपरिपालिनी

[śloka 12]
एते दशमिताः शैवा अवतारास्सुखप्रदाः
भुक्तिमुक्तिप्रदाश्चैव भक्तानां सर्वदास्सताम्

[śloka 13]
एते दशावतारा हि शंकरस्य महात्मनः
नानासुखप्रदा नित्यं सेवतां निर्विकारतः

[śloka 14]
एतद्दशावताराणां माहात्म्यं वर्णितं मुने
सर्वकामप्रदं ज्ञेयं तंत्रशास्त्रादिगर्भितम्

[śloka 15]
एतासामादिशक्तीनामद्भुतो महिमा मुने
सर्वकामप्रदो ज्ञेयस्तंत्रशास्त्रादिगर्भितः

[śloka 16]
शत्रुमारणकार्य्यादौ तत्तच्छक्तिःपरा मता
खलदण्डकरी नित्यम्ब्रह्मतेजोविवर्द्धिनी

[śloka 17]
इत्युक्तास्ते मया ब्रह्मन्नवतारा महेशितुः
सशक्तिका दशमिता महाकालमुखाश्शुभाः

[śloka 18]
शैवपर्वसु सर्वेषु योऽधीते भक्तितत्परः
एतदाख्यानममलं सोतिशम्भुप्रियो भवेत्

[śloka 19]
ब्रह्मणो ब्रह्मवर्चस्वी क्षत्रियो विजयी भवेत्
धनाधिपो हि वैश्यःस्याच्छूद्रः सुखमवाप्नुयात्

[śloka 20]
शांकरा निजधर्मस्थाः शृण्वन्तश्चरितन्त्विदम्
सुखिनः स्युर्विशेषेण शिवभक्ताभवन्तु च

[colophon]
इति श्रीशिवमहापुराणे तृतीयायां शतरुद्रसंहितायां शिवदशावतारवर्णनं नाम सप्तदशोऽध्यायः

## units.json

{"about": "<only in the first chapter of a story group: two or three sentences that set the story>",
 "sentences": [{"t": "<one whole block, exactly as above>",
                "l": "<literal; one line of l per line of t>", "i": "<idiomatic>", "n": "<note>"}]}
One unit per block, in order (speaker lines and the colophon are units too; a speaker unit has l only).

## gloss.json (glosser, Sonnet)

{"<printed token, exactly as in novel-forms.json>": {"reading": "<IAST, sandhi undone, compound members hyphenated>",
     "morph": [{"lemma": "<dictionary stem; verbs by root with prefixes>", "gloss": "<meaning (form; sandhi on first occurrences)>"}, …]},
 "__broaden__": {"<known token>": "<added sense, appended to its last morph entry after ' · '>"}}
A known form is not repeated: its shared entry stands and an entry for it here is not used. To put a wrong shared entry right, give
the whole new entry and name every sense it drops: "__correct__": {"<known token>": ["<old sense, word for word>", …]}.
One morph entry per word or compound member inside the token, in order (गणास्ते → gaṇāḥ te: gaṇa, tad).
