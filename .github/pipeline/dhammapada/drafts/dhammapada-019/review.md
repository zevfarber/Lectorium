# Review — dhammapada-019

## Pass 1

Checks run by script, after the edits: units.json loads; 18 units (17 verses + colophon); every `t` equals the matching
block of packet.md (18/18; no `t` touched); `l` and `i` line counts equal `t`'s (18/18); line-end punctuation of `l`
compared with `t` (all mismatches fixed, see below; mid-line and `i` punctuation not mirrored, as in 018). Edits by
script (json load/modify/dump, ensure_ascii=False, indent=1, file ending kept as found). 1855/1900 readings cited in the
notes checked against establish-log.md (naye, nayatī, saññamo, abbuto / abbato, bhikkhū hoti / bhikkhu bhavati, yo dha /
Yo ’dha, brahmacariyavā, munī / muni, vissāsam āpādi / vissāsa mâpādi): all match. Aids: Childers, PTS, Fausbøll's notes
only. Every `i` read for remembered English. gloss.json not opened or edited.

### Changes

- v. 272 · l · major · "monk, trust you-have-come-to" translated the 1855 word division vissāsam āpādi as a bare
  statement, which leaves the line a reproach with nothing to mark it so and breaks the pair (the about field and the
  note itself already call it a warning and "the easier sense"). The letters vissāsamāpādi are the same under either
  cut; reading vissāsa(ṃ) mā āpādi changes no letter, only the spacing, and the house has read against the 1855
  division before with a note (nagar-ūpamaṃ, v. 40). Now "monk, trust do-not [mā] come-to, not-having-reached
  the-end-of-the-taints." (t keeps the 1855 spacing).
- v. 272 · i · major · "monk, you have come to rest in trust without reaching the ending of the taints." Rebuilt from
  mā + aorist (prohibitive) and vissāsa (house "trust"): "monk, do not settle into trust while you have not reached the
  ending of the taints." (The log's "do not rest content" avoided as a familiar English shape.)
- v. 272 · n · major · The note said "the printed line is hard: the na of v. 271 has to be carried to phusāmi" (that is
  the natural construal, not a difficulty) and translated the statement. Rewritten: the 1855 division and its sense, the
  same letters cut with mā (1900 vissāsa mâpādi, with footnote), why the l/i follow that cut, [mā] explained, the v. 40
  precedent; the āsava explanation kept.
- v. 256 · l · minor · "but who both the-case and the-not-case, both," had "both" twice: there is one ca (after
  anatthaṃ; the ca after yo is "but"), and ubho is the only "both". Now "but who the-case and the-not-case, both,".
- v. 256 · i · minor · "carries a case by force": "carries" in English means wins (a case, a motion), not neti "leads,
  conducts". Now "drives a case through by force".
- v. 256 · n · minor · "niccheyya … shortened from nicchineyya" stated a derivation as fact; now "a short form beside the
  regular nicchineyya; the dictionaries set it under that verb". "atthaṃ neti, 'to carry, to lead a case'" was given as
  an idiom without support; now the judicial sense of attha is tied to atthakaraṇa "court of judgment" (Childers/PTS)
  and the phrase glossed from the verse's own atthaṃ naye.
- v. 257 · n · minor · "gutta is the past participle of gopeti": gutta is the pp of the root gup; gopeti is the
  causative. Corrected.
- v. 258 · n · minor · khemī "and so making others secure": an interpretation (commentary-like) not in the word. Cut to
  "secure, at peace".
- v. 259 · l · minor · "who the-teaching not neglects": the house rendering of pamāda is "heedlessness" and the note and
  i say "heedless". Now "who of-the-teaching not is-heedless."
- v. 259 · i · style · "No one bears the teaching" / "he truly bears the teaching": "bears" reads as "tolerates". Now
  "is a bearer of the teaching" in both lines (dhamma-dhara).
- v. 260 · i · minor · "his years are ripe, but he is called 'old in vain'" follows a familiar published shape. Rebuilt
  from mogha "empty, for nothing" + jiṇṇa: "though his age is ripe, he is called 'grown old for nothing';" (vaya "age").
- v. 260 · l · style · line 1 ended ";" where t has ",". Fixed.
- v. 261 · l · style · "truth and the-teaching and," mirrored ca … ca in an unreadable order. Now "both truth and
  the-teaching,".
- v. 262 · n · minor · pokkharatā "from pokkhara, 'lotus', so 'lotus-like loveliness'" stated an unvouched derivation as
  fact. Now "'loveliness'; … perhaps 'lotus-like fairness', though the derivation is not certain".
- v. 262 · n · minor · The note claimed a play on rūpa as "the 'form' of a man's character". -rūpa at the end of a
  compound is "of the nature of, of the kind of" (Childers/PTS; cf. mūḷharūpo, v. 268). Now says so; the plain sense
  "appearance" is left as something that "may be heard" after the talk of looks.
- v. 262 · l · style · line 1 ended "," where t has no punctuation. Fixed.
- v. 264 · n · minor · abbuto "the b doubled at the join (as in abbhuta)": abbhuta (Skt adbhuta) is no example of v → bb.
  Now "the v of vata becoming bb at the join (as in sīlabbata, v. 271); the u of abbuto … is not explained". "the
  commentary is reported to read abbata" now sourced: Fausbøll's 1900 footnote (per the establish log).
- v. 264 · l · style · line 1 ended ";" where t has ",". Fixed.
- v. 265 · l · minor · "from-having-stilled indeed evils" lost the genitive pāpānaṃ and misrepresented the abstract
  samita-tta. Now "from-the-stilledness indeed of-evils," (matches the note).
- v. 266 · l · minor · "the-whole [?] teaching": on the viśva reading the note itself takes dhamma as the outward rule,
  not the Buddha's teaching. Now "the-whole [?] dhamma" (house allows "dhamma").
- v. 266 · l · style · line 1 ended ";" where t has ",". Fixed.
- v. 266 · i · minor · "taking up the teaching whole" said that the Buddha's whole teaching does not make a monk, which
  is not what the note's reading means. Now "nor is he a monk by so much as taking on the whole rule;".
- v. 266 · n · minor · The vesma "house" link "has also been proposed": unvouched. Now "is also reported (unchecked
  here)"; the note now says dhamma is a rule of life on the viśva reading.
- v. 267 · n · minor · "one who has gone beyond both merit and evil no longer makes the kamma that binds to rebirth"
  stated doctrine as the verse's sense; now "on the usual understanding". The garbled "Here, after vuccati, the title
  comes with the plain verb" now "Here the title comes with the plain verb vuccati (as in vv. 260 and 263)".
- v. 267 · l · style · line 1 ended "," where t has no punctuation. Fixed.
- v. 268 · n · style · "mona … the state of the muni, from which the word is made" was ambiguous (it could say muni is
  made from mona). Now "the state of a muni, a word made from muni".
- v. 268 · l · style · line 1 ended ";" where t has ",". Fixed.
- v. 269 · n · minor · munāti "a verb made for the pun … the dictionaries list the verb chiefly from this line": two
  unchecked claims. Now "a verb that seems made for the pun … The sense 'weighs' rests on that image and on the
  commentary's explanation as reported; the verb is rare and not certain."
- v. 270 · n · minor · ariya "whose class might live by the sword": speculation not in the verse or the aids. Cut.
- v. 270 · l · style · line 1 ended ";" where t has ",". Fixed.
- v. 271 · l · style · both lines ended "," where t has no punctuation. Fixed (i keeps its English commas).

### Considered and refused

- v. 256 attha / anattha "the case / the not-case" (l), "the true case and the false" (i), breaking the house
  "profit / profitless" (008). Kept: the verse is set in a court (naye, niccheyya "decide", sahasā "arbitrarily",
  samena "evenly", pare the parties); the dictionaries give attha "lawsuit, case" (atthakaraṇa "court"); "profit" would
  make nonsense of "sift both profit and profitless" as the work of a judge. Add to conventions as a context sense.
- v. 256–257 dhammaṭṭha i "just" against the house "standing in the teaching" (v. 217). Kept: l keeps the house
  rendering, the note explains the legal sense of dhamma here, and the chapter title "The Just" follows. Record in
  conventions as a context sense for vv. 256–257 only.
- v. 257 l dhammena "by-right" beside dhammassa "by-the-teaching" in the same verse. Kept: the two uses differ (manner
  of judging vs. what guards him), and the note says so; the alternative "guardian of the teaching" is already hedged
  ("the commentary is said to take it so").
- v. 266 vissaṃ as Skt viśva. Kept as the translation's reading: it is the plain lexical sense, the l marks it [?], and
  the note gives the reported commentary sense ("foul", Skt visra) and the vesma suggestion, and says none is certain.
  (The i was adjusted so as not to read "the whole teaching"; see Changes.)
- v. 272 na of v. 271 carried to phusāmi ("Not by … do I touch"). Kept: it is the natural construal of the na + instr.
  frame across the two verses, and the note gives the quoted-thought alternative. (The drafter's other step, the
  affirmative vissāsam āpādi, was changed; see Changes.)
- v. 263 vantadoso "hatred" (house dosa) with doṣa "fault" left open in the note. Kept: the note is fair and the house
  rendering holds.
- v. 270 ahiṃsā as an instrumental by verse licence. Kept: hedged as "best taken", alternative given.
- v. 264 abbuto kept as printed and explained as a-vata. Kept (log: 1855 stands).
- v. 261 saññamo "self-control", kept apart from saṃvara "restraint"; dhammo "the teaching". Kept (house).
- v. 262 i "fine speech" for vāk-karaṇa-matta ("mere speech-making"): a little free, but "alone" carries matta and the
  note gives the literal sense. Kept.
- v. 259 i "sees the teaching with his body", v. 268 i "Not by keeping silence does a dull and ignorant man become a
  sage", v. 270 i "No one is noble because he harms living things", v. 271 i (four "nor by" phrases): near familiar
  shapes, but each is dictated by the Pali word for word and has no plainer English. Kept.
- v. 265 note on the samaṇa pun (śram- vs. sam-): the etymology is Childers'/PTS'; the pun is in the verse. Kept.
- v. 269 sa munī / so muni length difference "the metre's": the log confirms the print. Kept.
- about · two sentences, accurate, and now consistent with v. 272 ("the last pair warns the monk"). Kept.
- Colophon l/i follow 018's pattern ("Here ends the nineteenth chapter, The Just."). Kept.
- For the glosser (gloss.json not touched): known form "pare" is glossed "others (nom. pl. masc.)"; here (vv. 257, 266)
  it is acc. pl. and needs a __broaden__. "vissāsam āpādi" should be glossed so that mā is visible as the reading
  followed (vissāsa(ṃ) + mā + āpādi), or the gloss will contradict l.
- Grammar labels checked and found right: naye, niccheyya opt. 3 sg.; nayatī, bhikkhate (middle), sameti, munāti,
  parivajjeti, hiṃsati 3 sg. pres.; vuccati / pavuccati pres. passive; bhavissati fut.; āpādi aor.; phusāmi 1 sg. pres.;
  sutvāna absol. -tvāna; bāhetvā absol. -tvā; samādāya, ādāya, paggayha, saṃkhāya, vivicca absol. -ya; yamhi loc. -mhi;
  loke loc. -e; assa gen. of ayaṃ; tassa, yassa gen.; pāpānaṃ, sabbapāṇānaṃ gen. pl.; pāpāni, pāṇāni, aṇuṃthūlāni
  nt. pl.; samitattā abl. of samita-tta; asāhasena, dhammena, samena, muṇḍakena, monena, -mattena, bāhusaccena,
  -lābhena, -sayanena instr.; vaṇṇapokkharatāya instr. fem. -āya; khemī, averī, medhāvī, issukī, maccharī nom. -in;
  brahmacariyavā nom. -vant; bhaṇaṃ nom. pres. part.; bhikkhu voc.; phalita, gutta, jiṇṇa, vanta, samucchinna, samūhata,
  mūḷha, samāpanna, samita, sevita, patta pp.; ekūnavīsatimo ordinal -ma. Sandhi: yen’ (256, 260), c’ etaṃ, yo dha
  (= idha), saccañ / anatthañ / puññañ / pāpañ ca (ṃ → ñ), appam pi, varam ādāya, vissāsam (ṃ → m before vowel),
  na-ppamajjati, appatto, sīlabbata, abbuto, āsavakkhayaṃ (doubling at joins).

Pass 1: 3 major, 17 minor, 11 style.

New renderings this part (for conventions.md): dhammaṭṭha (vv. 256–257, legal context) "just" (i), l keeps "standing
in the teaching"; attha / anattha (v. 256, legal) "the case / the not-case" (l) / "the true case and the false" (i);
sahasā "by force"; dhammadhara "teaching-bearer" (l) / "bearer of the teaching" (i); thera "elder"; moghajiṇṇa
"grown-old-in-vain" (l) / "grown old for nothing" (i); saññama "self-control"; dama "taming"; vantamala "with stains
spewed out" (l) / "who has cast out his stains" (i); sādhurūpa "good-in-form" (l) / "admirable" (i); issukin "envious";
maccharin "stingy" (l) / "mean" (i); abbuta (a-vata) "vowless"; muṇḍaka "shaven head"; vissaṃ dhammaṃ (v. 266) "the
whole rule" (viśva; uncertain, noted); mona "silence"; munāti "weigh"; mūḷharūpa "foolish-in-form" (l) / "dull" (i);
aviddasu "unknowing" / "ignorant"; sīlabbata "virtue and vows"; bāhusacca "much learning"; nekkhammasukha "the
happiness of renunciation"; vissāsaṃ mā āpādi (v. 272) read with mā against the 1855 division "do not settle into
trust" (i), noted.

## Pass 2 (gloss + text)

Checks run by script, after the edits: gloss.json and units.json load; gloss.json keys equal novel-forms.json's, in
order, plus `__broaden__` (84/84); every `__broaden__` key is in known-forms.json; 18 units, every `t` equals the
matching block of packet.md (18/18; no `t` touched); `l` / `i` line counts equal `t`'s (18/18). Edits by script (json
load/modify/dump, ensure_ascii=False, indent=1, file ending kept as found). Every gloss entry read for lemma, Skt cognate,
grammar label, member order and agreement with the pass-1 notes; every known-forms.json gloss read against this part's
uses. units.json re-read whole. Aids: Childers, PTS, own grammar. `r3.py build` then `validate`: BUILT, PASS (two
advisory WARNs, see refused).

### Changes

- gloss · vissāsam āpādi · major · two entries translated the 1855 spacing ("came to", 3rd sg.) and gave the mā reading
  only as "the other reading": against the l/i/n, which follow vissāsa(ṃ) mā āpādi. Now three entries, in order:
  vissāsa (acc. sg., printed vissāsam; ṃ dropped in the verse on the mā reading), mā (Skt mā) "do not (prohibitive, with
  the aorist): not divided out in the 1855 print … as later editors read (1900 vissāsa mâpādi)", āpajjati "aorist āpādi,
  2nd or 3rd sg.; with mā, a prohibition: 'do not come to'; on the 1855 spacing, 'you have come to'".
- gloss · phalitaṃ · major · lemma "phalita, pp. of phalati (Skt phalita)" with "grey … split, burst" mixed two words:
  phalita "grey (of hair)" is Skt palita (PTS); phalita "split" is the pp. of phalati. Now "phalita (Skt palita)", "grey,
  white (of hair) … · a different word from phalita, pp. of phalati, 'split, burst'"; label widened to nom./acc. sg. neut.
- gloss · niccheyya · minor · "shortened from nicchineyya" stated the derivation pass 1 removed from the note. Now "a short
  form beside the regular nicchineyya".
- gloss · gutto · minor · "pp. of gopeti / gopayati": gutta is the pp. of the root gup, gopeti its causative (as the
  revised note). Fixed; the note's alternative "a guardian of" (with a genitive) added.
- gloss · yāvatā, tāvatā · minor · "instr. of yāvata" (no such stem); both are instrumentals of yāvant / tāvant (PTS).
  Fixed; Skt now "cf. yāvat / tāvat".
- gloss · yen’ assa · assa · minor · lemma "ayaṃ / assa (Skt ayam, asya)" gave the form as lemma; the optative given as
  an equal sense against the note ("not the optative"). Now "ima / ayaṃ (Skt idam; gen. asya)", "his, of him; to him
  (gen./dat. sg. …) · the same letters are also the optative of atthi"; yena label "masc./neut." (was neut. only).
- gloss · vayo · minor · "vaya (Skt vayas) … nom. sg. masc./neut.": the word is the -as neuter vayo; vaya "decay" (Skt
  vyaya) is another word. Now "vaya / vayo (Skt vayas)", "age, time of life (nom. sg.) · a different word from vaya,
  'decay, loss' (Skt vyaya)".
- gloss · ahiṃsā · minor · nom. only, while the v. 270 note reads the same form as standing for the instr. ahiṃsāya.
  Added "in verse also standing for the instr. ahiṃsāya, 'by not harming'".
- gloss · vaṇṇapokkharatāya · pokkharatā · minor · "(from pokkhara, lotus)", "lotus-like loveliness" stated the
  derivation pass 1 hedged in the note. Now "perhaps from pokkhara", "loveliness, beauty ('lotus-like fairness' if the
  derivation holds …)".
- gloss · sādhurūpo, mūḷharūpo · rūpa · minor · "good in form" / "foolish in form" only: the note (pass 1) gives -rūpa
  at the end of a compound "of the nature of, of the kind of". Both entries now give that sense.
- gloss · vissaṃ · minor · the "foul" sense was not marked as the commentary's (note: "reported"), and vesma "proposed"
  (note: "reported, unchecked"). Brought into line.
- gloss · munāti · minor · "sense uncertain, rests on this line": pinned to one line and the claim pass 1 cut from the
  note. Now "a rare verb, used as if it were the root of muni; the sense is uncertain".
- gloss · viviccasayanena · vivicca · minor · Skt "viviktvā" is not the Skt absolutive (vivicya), and "stem form in
  compound" mislabels an absolutive. Now "cf. Skt vivikta", "(absolutive)", "as first member, apart, secluded".
- gloss · asāhasena · minor · Skt "asāhasa" not vouched for; now "cf. Skt sāhasa"; gloss "absence of force; instr.:
  without force".
- gloss · averī · minor · Skt "avairin" not vouched for; now "cf. Skt vairin"; "free from hatred" dropped (hatred is the
  house word for dosa), now "bearing no hostility".
- gloss · brahmacariyavā · minor · Skt "brahmacaryavant" not vouched for; now "cf. Skt brahmacarya".
- gloss · __broaden__ atthaṃ · minor · "atthaṃ neti, 'to carry a case'" was the unsupported idiom pass 1 removed from the
  note (and "carry" was dropped from i). Now "a case, a matter at law (atthaṃ neti, to bring a case to a decision)".
- gloss · __broaden__ loke · minor · "(loke for loke/lokā)" garbled. Now "also acc. pl. masc.: worlds".
- gloss · __broaden__ kiṃ · minor · known gloss "what? why?" does not cover the note's "how?" (v. 264 kiṃ … bhavissati).
  Added "also adverbial: how?".
- gloss · bhikkhū · style · "also nom. pl. or voc." (voc. sg. is short bhikkhu). Now "also nom./acc. pl.".
- gloss · naye · style · "as nayetha/naye" (nayetha is the middle) removed.
- gloss · dhammaṭṭho · ṭṭha · style · lemma brought into line with known dhammaṭṭhaṃ: "-ṭṭha (from tiṭṭhati; cf. Skt
  -stha)", "final member of a compound".
- gloss · abbuto · style · the note's "the v becoming bb at the join; the u unexplained" added.
- gloss · muṇḍakena · style · label "instr. sg. masc." widened to "instr. sg."; "the shaven state" (the note's
  "shaven-headedness") added.
- gloss · pāṇāni · style · "here neut. pl." (line reference) now "nom./acc. pl. neut.; the word is usually masc.".
- gloss · sabbapāṇānaṃ · pāṇa · style · "gen. pl. masc." now "gen. pl." (the word appears as neut. too).
- gloss · ekūnavīsatimo · style · brought into the shape of known aṭṭhārasamo: "ekūnavīsatima (ekūnavīsati, Skt
  ekonaviṃśati, + ordinal -ma)"; the Skt "ekonaviṃśa" dropped.
- gloss · __broaden__ ubho · style · "also acc. pl. masc." → "also acc. pl. (all genders)".
- v. 256 · l · minor · "one-would-carry": pass 1 dropped "carries" from i as English for "wins"; the note gives atthaṃ
  naye "would lead the case" (neti "lead"). Now "one-would-lead".
- v. 256 · n · style · dhammaṭṭho "dhamma + ṭha": added "ṭṭ at the join".
- v. 263 · n · minor · "The three participles": mūlaghacca is not a participle. Now samucchinna and samūhata are
  "past participles; between them mūla-ghaccaṃ … a noun of destruction (ghacca, from han) used as an adjective".
- v. 271 · n · minor · "The same compound, in the list of fetters, is the 'clinging to rules and rituals'": the fetter is
  sīlabbataparāmāsa, not sīlabbata, and the English is a familiar modern rendering. Now "stands in the name of one of
  the fetters, sīlabbataparāmāsa, the grasping (parāmāsa) at virtue and vows".
- v. 272 · n · minor · the āsavas "(sense-desire, becoming, views, ignorance) whose destruction is arahantship": the
  four-fold list given as the list; "arahantship" off the house "the Worthy One". Now "usually listed as sense-desire,
  becoming and ignorance, with views added in some lists), and their ending marks the Worthy One (arahant)".

### Considered and refused

- gloss · aputhujjanasevitaṃ · a- as its own entry (018 put the negative inside the lemma for appagabbha). Kept: here the
  a- negates the whole compound puthujjana-sevita, so a separate first member shows the structure; 018's case was a
  two-member word.
- gloss · sameti · the homograph sam + eti "comes together" kept: true of the form, and general glosses carry homographs.
- gloss · samādāya, saṃkhāya, paggayha, ādāya: Skt cognates given as Skt absolutives (samādāya, saṃkhyāya, pragṛhya,
  ādāya); all real Skt forms. Kept.
- gloss · khemī (Skt kṣemin), dhammaṭṭhavaggo (Skt dharmastha), aviddasu (Skt avidvas), bāhusaccena (Skt bāhuśrutya):
  checked, kept.
- gloss · known forms tena, sa, va, dhammaṃ, dhammassa, na-ppamajjati, puna, munī, pare (broadened), bhikkhu (broadened):
  read against every use here; cover them. No further __broaden__.
- validate WARN · units 0 and 16 notes over 1600 chars (1968, 2165). Kept: unit 0 carries the frame for the whole chapter
  and the court sense of dhamma/attha; unit 16 must give the 1855 division and the mā reading the l/i follow. The WARN is
  advisory (length); both stood after pass 1.
- v. 261 i "self-taming" for damo (l "taming"): a little free, but dama is taming of oneself; kept.
- v. 265 i "small and great" for aṇuṃthūlāni (l "small-and-gross"): idiomatic English for the pair; kept.

Pass 2: 2 major, 21 minor, 10 style (gloss 2 major + 17 minor + 9 style; units 4 minor + 1 style).

No house rendering changed.
