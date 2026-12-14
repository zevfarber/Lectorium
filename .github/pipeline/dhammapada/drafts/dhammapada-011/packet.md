# Draft packet — dhammapada-011: Old Age (Jarāvagga, vv. 146–156; Fausbøll 1855 pp. 27–28)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
84 novel forms (novel-forms.json), 32 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[v. 146]
Ko nu hāso, kiṃ ānando? niccaṃ pajjalite sati;
andhakārena onaddhā padīpaṃ na gavessatha?

[v. 147]
Passa cittakataṃ bimbaṃ, arukāyaṃ samussitaṃ,
āturaṃ, bahusaṃkappaṃ, yassa n’ atthi dhuvaṇ, ṭhiti.

[v. 148]
Parijiṇṇam idaṃ rūpaṃ, roganiḍḍhaṃ, pabhaṃguṇaṃ;
bhijjati pūtisandeho, maraṇaṃ tamhi jīvitaṃ.

[v. 149]
Yān’ imāni, apatthāni alāpūn’ eva sārade,
kāpotakāni aṭṭhīni, tāni disvāna kā rati?

[v. 150]
Aṭṭhīnaṃ naṅgaraṃ katvā maṃsalohitalepanaṃ,
yattha jarā ca maccu ca, māno makkho ca ohito.

[v. 151]
Jīranti ve rājarathā sucittā,
atho sarīram pi jaraṃ upeti,
satañ ca dhammo na jaraṃ upeti,
santo have sabbhi pavedayanti.

[v. 152]
Appassutāyaṃ puriso balivaddo va jīrati,
maṃsāni tassa vaḍḍhanti, paññā tassa na vaḍḍhati.

[v. 153]
Anekajātisaṃsāraṃ sandhāvissaṃ anibbisaṃ
gahakārakaṃ gavesanto, dukkhā jāti punappunaṃ.

[v. 154]
Gahakārakadiṭṭho ’si, puna gehaṃ na kāhasi;
sabbā te phāsukā bhaggā, gahakuṭaṃ visaṃkhitaṃ,
visaṃkhāragataṃ cittaṃ taṇhānaṃ khayam ajjhagā.

[v. 155]
Acaritvā brahmacariyaṃ, aladdhā yobbane dhanaṃ
jiṇṇakoñcā va jhāyanti khīṇamacche va pallale.

[v. 156]
Acaritvā brahmacariyaṃ, aladdhā yobbane dhanaṃ
senti cāpātikhīṇā va purāṇāni anutthunaṃ.

[colophon]
Jarāvaggo ekādasamo.

## units.json

{"about": "<only in the first part of a vagga: two or three sentences on the vagga>",
 "sentences": [{"t": "<one whole block, exactly as above; verse keeps its \n>",
                "l": "<literal; one line of l per line of t>", "i": "<idiomatic, when it differs>",
                "n": "<note>"}]}
One unit per block, in order: every verse is its own unit, and so is the closing line.

## gloss.json (glosser, Sonnet)

{"<form, lowercased, as in novel-forms.json>": [{"lemma": "<Pali dictionary form (Skt …)>", "gloss": "<meaning (grammar)>"}, …],
 "__broaden__": {"<known form>": "<added sense, appended to its last entry after ' · '>"}}
A compound or a joined group (dukkham anveti, sārañ ca) gets one entry per member, in order.
