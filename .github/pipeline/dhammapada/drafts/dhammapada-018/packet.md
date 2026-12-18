# Draft packet — dhammapada-018: Stains (Malavagga, vv. 235–255; Fausbøll 1855 pp. 42–45)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
130 novel forms (novel-forms.json), 61 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[v. 235]
Paṇḍupalāso va dāni ’sī,
yamapurisāpi ca taṃ upaṭṭhitā,
uyyogamukhe ca tiṭṭhasi,
pātheyyam pi ca te na vijjati.

[v. 236]
So karohi dīpam attano,
khippaṃ vāyama, paṇḍito bhava;
niddhantamalo, anaṅgaṇo
dibbaṃ ariyabhūmim ehisi.

[v. 237]
Upanītavayo va dāni ’sī,
sampayāto ’si yamassa santike,
vāso pi ca te n’ atthi antarā,
pātheyyam pi ca te na vijjati.

[v. 238]
So karohi dīpam attano,
khippaṃ vāyama, paṇḍito bhava;
niddhantamalo, anaṅgaṇo
na puna jātijaraṃ upehisi.

[v. 239]
Anupubbena medhāvī thokathokaṃ khaṇe khaṇe,
kammāro rajatasseva, niddhame malam attano.

[v. 240]
Ayasā va malaṃ samuṭṭhitaṃ
taduṭṭhāya tam eva khādati,
evaṃ atidhonacārinaṃ
sāni kammāni nayanti duggatiṃ.

[v. 241]
Asajjhāyamalā mantā, anuṭṭhānamalā gharā,
malaṃ vaṇṇassa kosajjaṃ, pamādo rakkhato malaṃ.

[v. 242]
Mal’ itthiyā duccaritaṃ, maccheraṃ dadato malaṃ,
malā ve pāpakā dhammā asmiṃ loke paramhi ca.

[v. 243]
Tato malā malataraṃ: avijjā paramaṃ malaṃ,
etaṃ malaṃ pahatvāna nimmalā hotha, bhikkhavo.

[v. 244]
Sujīvaṃ ahirikena, kākasūrena, dhaṃsinā,
pakkhandinā, pagabbhena; saṃkiliṭṭhena jīvitaṃ.

[v. 245]
Hirīmatā ca dujjīvaṃ, niccaṃ sucigavesinā,
alīnen’, appagabbhena, suddhājīvena, passatā.

[v. 246]
Yo pāṇam atimāpeti musāvādañ ca bhāsati,
loke adinnaṃ ādiyati paradārañ ca gacchati;

[v. 247]
surāmerayapānañ ca yo naro anuyuñjati,
idh’ evam eso lokasmiṃ mūlaṃ khaṇati attano.

[v. 248]
Evam bho purisa jānāhi: pāpadhammā asaññatā;
mā naṃ lobho adhammo ca ciraṃ dukkhāya randhayuṃ.

[v. 249]
Dadanti ve yathāsaddhaṃ, yathāpāsādanaṃ jano,
tattha yo maṃku hoti paresaṃ pānabhojane,
na so divā vā rattiṃ vā samādhiṃ adhigacchati.

[v. 250]
Yassa c’ etaṃ samucchinnaṃ, mūlaghaccaṃ samūhataṃ,
sa ve divā vā rattiṃ vā samādhiṃ adhigacchati.

[v. 251]
N’ atthi rāgasamo aggi, n’ atthi dosasamo gaho,
n’ atthi mohasamaṃ jālaṃ, n’ atthi taṇhāsamā nadī.

[v. 252]
Sudassaṃ vajjaṃ aññesaṃ, attano pana duddasaṃ;
paresaṃ hi so vajjāni opunāti yathābbhusaṃ,
attano pana chādeti, kaliṃ va kitavā saṭho.

[v. 253]
Paravajjānupassissa, niccaṃ ujjhānasaññino,
āsavā tassa vaḍḍhanti, ārā so āsavakkhayā.

[v. 254]
Ākāse padaṃ n’ atthi, samaṇo n’ atthi bāhiro,
papañcābhiratā pajā, nippapañcā tathāgatā.

[v. 255]
Ākāse padaṃ n’ atthi, samaṇo n’ atthi bāhiro,
saṃkhārā sassatā n’ atthi, n’ atthi buddhānaṃ iñjitaṃ.

[colophon]
Malavaggo aṭṭhārasamo.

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
