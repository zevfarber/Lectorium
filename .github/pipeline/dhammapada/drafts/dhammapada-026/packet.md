# Draft packet — dhammapada-026: The Brahmin (I) (Brāhmaṇavagga, vv. 383–403; Fausbøll 1855 pp. 69–72)

Model of shape and register: dhammapada-001.json (the pilot). Conventions: conventions.md.
108 novel forms (novel-forms.json), 66 known (known-forms.json — reuse their glosses).

## The established text (cut your units from it by script; never retype)

[v. 383]
Chinda sotaṃ parakkamma, kāme panuda, brāhmaṇa;
saṃkhārānaṃ khayaṃ ñatvā akataññū ’si, brāhmaṇa.

[v. 384]
Yadā dvayesu dhammesu pāragū hoti brāhmaṇo,
ath’ assa sabbe saṃyogā atthaṃ gacchanti jānato.

[v. 385]
Yassa pāraṃ apāraṃ vā, pārāpāraṃ na vijjati,
vītaddaraṃ, visaññuttaṃ, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 386]
Jhāyiṃ, virajam, āsīnaṃ, katakiccaṃ, anāsavaṃ,
uttamatthaṃ anuppattaṃ, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 387]
Divā tapati ādicco, rattiṃ ābhāti candimā,
sannaddho khattiyo tapati, jhāyī tapati brāhmaṇo,
atha sabbam ahorattiṃ buddho tapati tejasā.

[v. 388]
“Bāhitapāpo” ti brāhmaṇo,
samacariyā “samaṇo” ti vuccati,
pabbājay’ attano malaṃ
tasmā “pabbajito” ti vuccati.

[v. 389]
Na brāhmaṇassa pahāreyya, nāssa muñcetha brāhmaṇo,
dhī brāhmaṇassa hantāraṃ, tato dhi y’ assa muñcati.

[v. 390]
Na brāhmaṇass’ etad akiñci seyyo,
yadā nisedho manaso piyehi;
yato yato hiṃsamaṇo nivattati,
tato tato sammati meva dukkhaṃ.

[v. 391]
Yassa kāyena, vācāya, manasā n’ atthi dukkataṃ,
saṃvutaṃ tīhi ṭhānehi, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 392]
Yamhā dhammaṃ vijāneyya sammāsambuddhadesitaṃ,
sakkaccaṃ naṃ namasseyya, aggihuttaṃ va brāhmaṇo.

[v. 393]
Na jaṭāhi, na gottehi, na jacco hoti brāhmaṇo;
yamhi saccañ ca dhammo ca, so sukhī, so ca brāhmaṇo.

[v. 394]
Kin te jaṭāhi, dummedha? kin te ajinasāṭiyā?
abbhantaran te gahanaṃ, bāhiraṃ parimajjasi.

[v. 395]
Paṃsukūladharaṃ jantuṃ, kisan, dhamanisanthataṃ,
ekaṃ vanasmiṃ jhāyantaṃ, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 396]
Na vāhaṃ brāhmaṇaṃ brūmi yonijaṃ, mattisambhavaṃ,
bhovādi nāma so hoti, sa ve hoti sakiñcano;
akiñcanaṃ, anādānaṃ, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 397]
Sabbasaṃyojanaṃ chetvā yo ve na paritassati,
saṃgātigaṃ, visaṃyuttaṃ, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 398]
Chetvā nandhiṃ varattañ ca, sandānaṃ sahanukkamaṃ,
ukkhittapalighaṃ, buddhaṃ, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 399]
Akkosaṃ vadhabandhañ ca aduṭṭho yo titikkhati,
khantibalaṃ, balānīkaṃ, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 400]
Akkodhanaṃ, vatavantaṃ, sīlavantaṃ, anussutaṃ,
dantaṃ, antimasārīraṃ, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 401]
Vāri pokkharapatte va, āragger iva sāsapo,
yo na lippati kāmesu, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 402]
Yo dukkhassa pajānāti idh’ eva khayam attano,
pannabhāraṃ, visaññuttaṃ, tam ahaṃ brūmi brāhmaṇaṃ.

[v. 403]
Gambhīrapaññaṃ, medhāviṃ, maggāmaggassa kovidaṃ,
uttamatthaṃ anuppattaṃ, tam ahaṃ brūmi brāhmaṇaṃ.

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
