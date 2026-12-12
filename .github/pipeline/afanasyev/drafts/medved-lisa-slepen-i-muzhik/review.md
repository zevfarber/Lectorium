# Review: medved-lisa-slepen-i-muzhik (2026-12-09, adversarial reviewer, two passes)

Checked: the Russian against `l` word by word; `l` against `i`; every note's claims; the footnotes and the absence of emendations; `mt-add.json`; the house renderings; bowdlerizing; the closing dots. `t` was not touched; the units still tile the source exactly (checked by script). The edits were made by script (/tmp/rv-mp/edit1.py).

## Changes

### Major (false claims in the notes)
- **u51**: the note said "the bear has spoken last". The fox has (u50 is her answer to the bear). Now it says only "The print does not say who speaks.", which is neutral.
- **u35**: «эдакой ноши» was called the folk -ой ending. It is the ordinary feminine genitive, agreeing with ноши. Corrected. The same note said "the suffix -ивать on a negated verb means ‘not even once’". Now it says таскивалъ is the old iterative of таскать, ‘used to drag (now and then)’, and with не it means ‘never once dragged’.
- **u7**: the -ой note listed эдакой among the folk -ой forms (wrong, see u35). It also said the print uses -ой "where the ending is unstressed", which is not true throughout: the tale has «Бѣдный слѣпень». Reworded: "the folk ending -ой for the standard unstressed -ый (цѣлый) … (старой, самой below)".

### Moderate
- **u23**: «по жнивѣ»: жнивѣ was called a locative. After по ‘over’ it is a dative. Corrected.
- **u7**: «пожалуста» was called "a spelling of пожалуйста as it is said". By the "Modern spelling" convention that would require an mt override. It is a colloquial form, so the note now says that and that the form is kept in the modern spelling. No override.
- **u42**: «родня» was rendered ‘kinsman’ in `l` and `i`, which is the house rendering of кумъ. That would blur it with the fox's «куманёкъ» ‘dear kinsman’ in u50. Changed to `l` ‘kin!’ and `i` ‘My own kin!’. The note claimed "The bear takes the gadfly for one of his own kind", which the text does not say. It now reads: a collective noun used as a friendly hail.
- **u50**: «не видала» was called "the folk form of не видѣла". It comes from a different (colloquial) verb, видать. Reworded.

### Minor (`l`)
- **u6**: «Да еще какой мастакъ!»: `l` had left out еще. Now ‘And what-a master at-that!’.
- **u8**: «какъ стану пѣжить»: стану is a perfective future, so `l` now reads ‘when I-will-begin’ (was ‘when I-start’).
- **u14**: «Нарубилъ … дровъ»: `l` now shows the genitive, ‘of-firewood’, as the note explains.
- **u31**: "(unit above)" replaced with the words it points to: «ужь будетъ меня помнить».

## mt-add.json: checked, no change
- вызжены→выжжены: **accepted as spelling only**. з before ж is assimilated and the word is said the same, the same case as возжи→вожжи (already a precedent, возжами→вожжами). The source comment calls it a spelling of the time.
- до̀-красна→до́красна: **accepted**. This is modern word-joining (convention: съ-дуру→сдуру), and the printed grave becomes an acute as the rules require. The modern norm is докрасна́, and до́красна is an admitted variant, so the printer's stress is kept.
- чтожъ→что ж: **accepted**. `afa_lib.tokens("Ну чтожъ!")` gives one token, «чтожъ». The precedent is что-жъ→что ж.
- развелъ, стараго, котораго, чорта, веревками, веревки, пойдемте, возжи: right. None of them is already in mt-overrides.json.
- A scan of every token's modern form found no other missing ё (еще, ее, подошелъ, чортъ and ужь are already global overrides; запрёгъ, идётъ, её, всё, трёхъ, заревётъ and куманёкъ are printed with ё).

## Findings refused
- **мужи́комъ** (u3): the mt line will show мужи́ком with the displaced acute. Not overridden: dropping or moving a printed accent is not a spelling change, and the question is open in QUESTIONS.md. The note says it is a displaced accent.
- **на встрѣчу, къ низу, отъ чего, не кому** (today навстрѣчу, книзу, отчего, некому): these cannot be joined in mt, because each is two printed tokens and mt is token for token. The notes give the modern one-word spelling. Left as they are.
- **не́ взялся**: the modern idiom is ни. Not changed in mt, because the print stresses не́, so this is not a spelling-only matter. The note explains it.
- **u1 "folk past запрёгъ (standard запрягъ)"**: the 19th-century standard is arguably mixed, but the claim holds against the modern norm. Kept.
- **u53, the closing dots**: the note is neutral and accurate (eight dots, kept as printed, Afanasyev gives no ending, the next tale follows). Kept.
- House renderings: лиса is ‘the fox’ (she) throughout; куманёкъ is ‘dear kinsman’; Жилъ-былъ is ‘Once there lived’. Nothing is bowdlerized («въ задъ» ‘up the backside’; the burning is translated plainly). No `i` sentence was judged to echo a published version (none was consulted).
- Footnotes: fn 1 (пѣжилъ) is in u3 and fn 2 (заверещало) in u15, the first units holding the words, both attributed to Afanasyev. There are no emendations for this tale.

## Second pass
I re-read every unit after the edits, Russian → `l` → `i` → `n`, and found nothing further. The edited notes were re-checked against the forms (эдакой ноши: fem. gen. sg.; жнивѣ: dat. sg. of жнива). `t` and the tiling were re-checked by script after the edits. There is no gloss.json yet, so the glosser's parses are still to be checked when it exists.

## Pass 2 — glossary
Checked every entry against all its uses in the four tales and every published entry used here (script
/tmp/gc6/s/edit.py; merge 1→4 simulated clean). топоръ, на̀, внизъ, кости, заревѣлъ, постой, сталъ now cover the
uses here through the lekarka/placheya/bukhtan entries.
- жнивѣ: lemma was «жни́вье» (wrong stress, and not the form's own word); now жнивьё, with the form explained as
  dat. sg. of the regional жнива after по (matches the u23 note).
- рыси: accepted (trot, not lynx). эдакой: dropped «folk -ой» (ordinary fem. gen., as the u35 fix says).
- заревётъ: lemma stress зареве́ть. накладать: наклада́ть.
- Passage-bound wording removed: отпусти («the fox says it to the jug too»), пошутилъ («said to the jug»),
  плутовка («the tale’s nickname») and родня («here»).
- какъ broaden re-chained on bukhtan's (lekarka now carries ‘when’); kept + perf. fut. ‘and suddenly’.
- New broadens: все (neut. nom. sg., все брюхо), медвѣдя (acc. animate, опуталъ медвѣдя).
