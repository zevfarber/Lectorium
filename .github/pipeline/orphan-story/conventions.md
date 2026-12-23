# The Story of an Orphan (Nancy Woodman, Navajo, 1949) — conventions

Set up 2026-12-22 at the owner's request (scoping: /mnt/project-files/claude/hitchiti-navajo-scoping.md in the project's
files; thread "Scope Hitchiti and Navajo texts"). The owner allowed this 1949 text as an exception to the pre-1930 rule.
These rules hold for every part until a published part or the owner changes them.

## The text
- **Edition:** Ádahooníłígíí, vol. 4 no. 6, 1 April 1949, pp. 2–3, "Łaʼ tʼáá bitaʼígóó njighą́ą́ ńtʼéeʼgo hahaneʼ",
  by Nancy Woodman, Lukachukai, Arizona. An editor's note (p. 4) says she was in her early sixties. The paper's English
  version is on pp. 3–4.
- **Faithful to the print:** spelling, marks, punctuation, capitals, paragraphs. The paper's 1949 spelling differs in
  places from today's; do not modernize. Clear misprints follow the house rule (pipeline README rule 5b). Variant
  spellings of one word are not misprints.
- **Subheadings:** each part is one of the author's sections and opens with its printed subheading, a unit of its own.

## The letters
- a e i o, with **acute** = high tone (á), **hook** (ogonek) = nasal (ą), or both (ą́); double vowels are long, and each
  letter carries its own marks (áa, aá, áá differ). ń = high-tone n. Look at every vowel for both marks: they carry meaning.
- **ł** and l are different letters. zh sh gh ch dz ts dl tł kw hw are pairs of letters.
- **ʼ** (U+02BC) wherever the paper prints an apostrophe: the glottal stop, also at the start of words (ʼádin), and in
  tʼ kʼ tsʼ chʼ tłʼ. Never type ' or ’: the gate refuses them.
- Precomposed NFC; a combining acute (U+0301) only where no precomposed letter exists (ą́ ę́ į́ ǫ́).
- Quotation marks “ ”. Line-end hyphens are joined.

## Establishing a part
Two independent readers on the strongest model, from the page images only; every disagreement settled on the image and
logged; UNSURE readings logged and mentioned in the notes. `hooks.py` refuses a part without both readings and the log.

## Units and translation
- **Unit:** a sentence. Paragraphs follow the print (`p`, set by the build).
- **`l` (literal):** follows the Navajo order where English bears it (Navajo puts the verb last), and shows what is packed
  into the verb, hyphenated where it helps ("after-them I-go-about"). Coherence wins ties. Keep the small words
  consistent: tʼáá, ndi, shį́į́, jiní, ńtʼééʼ, łeh, lá, dóó, ʼáko, ʼaadóó.
- **`i` (idiomatic):** on every unit. Plain spoken English, the voice of a woman of sixty telling her life; no
  prettifying and no softening of the cruelty she describes.
- **`n` (notes):** what the reader needs: how a verb is built (subject and object prefixes, the classifier, the stem),
  the possessive prefixes (shi- my, bi- his/her/their), postpositions, particles; "you'll see this constantly" the first
  few times, then a nudge; background (clans and kin, herding, the trading post, rugs, the 1930s cutting of the herds,
  schools, Girl Scouts, councilmen) only where certain. Navajo verbs are easy to analyse wrongly: where a claim cannot
  be checked against the form and the paper's English, say it is uncertain or leave it out.
- **Sole source:** the Navajo on the page. The paper's English (public domain, free, with omissions) is a meaning check,
  never wording: build `l` from the Navajo and `i` from `l`. Lexical aids must be public domain (Franciscan Fathers,
  Ethnologic Dictionary, 1910; Vocabulary, 1912). Modern dictionaries, the 1954 reprint and annotated corpora are not opened.
- **Names** stay in Navajo in `t`; places get their usual English name in `i` (Lókʼaiʼjígai = Lukachukai).
- **Glossary** (`orphan-story-glossary.json`, flat `{form: entry}`): every form, lowercased; entry = "root or stem (if
  identifiable) — meaning of the whole form (person, tense)". Say "uncertain" where it is. 100% coverage is gated.

## Honesty note (part 01, in `about`)
Two or three sentences: this is Nancy Woodman's own account, printed in Navajo in 1949; the English and the word notes
are ours, made without a Navajo speaker, and some are uncertain; corrections from Navajo readers are welcome.

## Respect
- A personal story its author chose to publish. Credit her by name and home (the build does this). Her family may be living:
  no speculation about people she mentions, nothing added about her beyond what the paper says.
- She touches on the land of the dead, bears and medicine men in passing. Translate what is there; notes stay short and
  add no ceremonial detail. No `fig` images.

## Audio
None yet. Phoneme check 2026-12-22 on the opening paragraph: German carrier voice (`navajo_g2p.py`) 79%, Gemini 73%. But
the check does not score tone, nasal vowels or ejectives, and the carrier has none of them, nor ł or the glottal stop: in
Navajo these tell words apart. So the text ships without a voice until the owner decides (a Navajo reader's recording is
the better answer). The run never builds audio.

## House renderings
(added by publishing runs)

- 01: shiyaa hazlį́į́ʼ / hooʼaʼ = I grew up (l: beneath-me it-came-to-be / space-came-to-be) · ʼádin = there-is-none (of a person: gone, dead) · jiní = they-say · lágo, lá = so-it-was · ńtʼééʼ = it-used-to-be (after a noun: who-was) · tʼah ńtʼééʼ = then-suddenly · shį́į́, daatsʼí = perhaps · tʼáá = just · tsʼídá = really · bikʼee tiʼhooshníih = suffer because-of-it · chʼį́įdiitah = among-the-ghosts (i: the place / land of the dead) · chʼééh = in-vain.
- 02: yóóʼ = away · wónáásdóó = finally (i: in the end) · hodeeshzhiizh / hoolzhiizh = time-began-to-go-on / time-went-on · shee hazlį́į́ʼ = with-me came-to-be (I came to have) · náás = onward · -kai / -kah = go in a group · łeh = usually · ʼádaatʼéii = things-of-that-kind · ʼachʼįʼ nahwiiʼná = hardships · tsin bee kin = log house · Lókʼaiʼjígai = Lukachukai · haa, ha- = of one, one's (i: you, your).
- 03: dah ʼiistłʼǫ́ = weaving · naalyéhé bá hooghan = goods for-them house (i: trading post) · baa níyá / niséyá = at-it I-went / I-have-gone-about (i: went about it) · bikʼé = in-exchange-for-it · -nííł in ʼahishnííł = hand away · bąąh shíniʼ = over-it my-mind (i: sorry) · łitso = nickel · laanaa = would-that (i: I wish, if only) · nabikʼí yátiʼ = talk about-it.
- 04: naʼnitin = teaching · ʼatah = among-the-others · ʼakon = you-see · shíyoołkááł = the-days-pass-over-me (i: the days go by for me) · -kʼidi…tįįh = come-to-understand · ʼáłah ʼaleeh = a-gathering comes-about (i: meeting) · bíká = after-it · hahastóí = one's-elders · hastóí = the-men.
- 05: ʼíhooʼaah = learning · ʼóltaʼ wolyéii = school what-is-called (i: what they call school) · baa ʼahééh nisin = about-it thankful I-think · bee nihikʼi dayínółdzííł = with-it for-us exert-yourselves (i: work for us with …) · chooʼį́… = for-help (uncertain) · yitʼih = it-stretches-on · hodiyin- = the holy-way · béésh bąąh dah siʼání = councilman.
