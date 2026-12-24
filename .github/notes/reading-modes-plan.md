# Reading modes: design draft (Dec 7, 2026)

Update Dec 8, 2026: Zev found the per-text "Read this through" button too subtle and asked for two explicit app-wide modes, named by him: **Library mode** (no tracking on screen) and **Learning mode** (choose the texts you work on; tracked; pace; later the optional language/content reviews). Built and live: a Library | Learning switch in the top bar, both modes explained on Home, "Your texts" on Home in Learning mode. The per-text choice now lives inside Learning mode ("Work on <text>"). Note: "Learning" is Zev's own name and departs from the house rule against "learn"; easy to rename.

Earlier status: Zev approved step 1 on Dec 7, 2026 (Browse default + "Read this through"); built and live. Steps 2–4 not started. It replaces the Dec 6 plan
(reading-progress-and-goals-plan.md), whose Phase 1 is live.

## The idea
People come to Lectorium in different spirits, and the app should match the spirit instead of
pushing one on everyone. Four ways of using it:

| Zev's working name | Proposed name | What it is |
|---|---|---|
| Library mode | **Browse** | Look around, dip into anything. Nothing tracked on screen, nothing asked. |
| Learning mode | **Read through** | "I'm reading the Iliad." A chosen text, with your place, progress and a pace. |
| Enrichment mode | **Go deeper** | Optional extras on a text you're reading through: language, comprehension, or both. |
| Chavruta | **Read together** | Two (or a few) people reading the same text, linked. Later: a board to find a partner. |

Other names considered: Browse / Wander / Leaf through; Read through / Undertake / Make it yours;
Go deeper / Deepen / Dwell; Read together / Chavruta / Reading partner. "Chavruta" is a lovely word
and could stay as the name on Jewish texts, with "Read together" everywhere else. All avoid
"learn", "study", "lesson", "drill".

## Modes are per text, not app-wide
A reader browses the whole library and at the same time reads one or two texts through. So the
default for every text is Browse, and "Read this through" is something you switch on for one text.
Go deeper and Read together are options on a text you are reading through, not separate modes.

- Browse (default): the reader still quietly reopens where you were (that's invisible courtesy,
  not tracking you see). No progress bar, no goal card, no counts.
- Read through: one tap on a text ("Read this through") turns on the progress bar, the goal
  (finish by a date, so many lines a day, a book a day or week), "Where you left off" on Home,
  and later the "Previously…" recap.
- Go deeper (opt-in per text): choose language, comprehension or both. Language: a short look back
  right after a sitting at the words you tapped and sentences you peeked at; words you've met vs.
  words you now read without tapping. Comprehension: "Previously…" before you resume. Level from
  a starting guess plus a short sample reading the tutor judges for meaning, refined by what you
  tap. "Gamified, not silly": quiet milestones (a book finished, 500 Greek words you now read
  unaided, a month on pace), never streak-shaming, points or leaderboards.
- Read together: see below.

## How this changes what's live
- The goal card that pops up on any long text goes away. In its place: a small "Read this through"
  button under the title, and on Home a once-only welcome choice, "Browse the library" or
  "Choose a text to read through". That keeps goals prominent (Zev wants them nudged) without
  pestering browsers.
- The progress bar and ✓/% marks show only on texts you're reading through.
- Texts that already have a goal are treated as "reading through" automatically. Nothing is lost:
  the record of what was read stays and is used the moment you switch a text on.
- Sync across devices stays as is.

## Read together (chavruta)
1. **Pairs first** (recommended first build of this part). On a text you're reading through:
   "Read together", then "Invite someone". That gives you a link to send. Your partner signs in
   (free account is enough) and joins. Both see: a shared pace (one goal for the pair), where each
   of you is ("Dana is at Book 3, line 140"), and a shared margin note on any sentence, visible
   only to the pair. No chat inside the app: pairs already talk by phone or in person.
2. **Partner board later**: "I'd like to read X, at about this pace, in this language level."
   Others can answer. This needs display names, a way to block and report, and contact only
   through the app, so it waits until pairs work and there are enough readers.

## Suggested order
1. Make Browse the default and add "Read this through" (small; fixes the pushiness now).
2. Read together for pairs.
3. Go deeper (recap, look-back, level).
4. Partner board.

## Fit with project rules
"Read", not "learn"; quiet library; nothing on the critical path. Everything beyond Browse is
chosen per text and can be switched off.

---

# Learning mode reviews: design draft (Dec 12, 2026)

Status: proposal for Zev. Design only, nothing built.

Two supports, both only in Learning mode, both optional, both skippable in one tap, never
blocking the text:

- **Before** the next sitting: a content review, "Previously".
- **Right after** a sitting: a language review, "Words from today".

Each reader picks per text: Language, Content, Both or Neither (the choice Zev called tracks).

## Worked example: Iliad 1.1–100, "The Wrath and the Plague"

Say the reader read lines 1–52 yesterday and stopped. Today they open the Iliad.

### Before reading: "Previously" (content)

A card above the text, in the Learning-mode desk panel:

> **Previously, Iliad 1.1–52**
> The poet asks the goddess to sing Achilles' wrath. Agamemnon has insulted Chryses, a priest of
> Apollo, who came with ransom for his captive daughter. Chryses prays to Apollo, and the god
> comes down from Olympus and shoots plague into the Greek camp.
>
> *One question to settle in (optional):* Why is Apollo angry with the Greeks?
> [ Show answer ]  ·  [ Start reading ]

- Three or four sentences: who, what happened, where we stopped.
- At most one question, about the story, not the language. Tapping "Show answer" just shows it;
  nothing is scored. "Start reading" is always there.
- It appears only if the last sitting was more than about 8 hours ago (Zev: is that right?).
- Where the recap comes from: written once per part in the text pipeline, alongside the
  translations. It costs nothing per reader, is checked once, and stays spoiler-free (it covers
  only what the reader has read).

### After reading: "Words from today" (language)

When the reader finishes a sitting (taps "Done for today", closes the text, or reaches the day's
pace), a short card:

> **Words from today: 6 words you looked up**
> μῆνιν — tap to recall → *μῆνις, wrath (esp. a god's)*
> ἑλώρια — tap to recall → *ἑλώριον, prey, spoil*
> ἠτίμασεν — tap to recall → *ἀτιμάζω, dishonour; aor. 3 sg.*
> ἄποινα · οὐλομένην · ἐρίσαντε …
>
> **One line to try (optional):** ἐξ οὗ δὴ τὰ πρῶτα διαστήτην ἐρίσαντε (1.6)
> [ ✍ Try it ]  ·  [ Done ]

- The words are the ones this reader actually tapped today, so the review is about their gaps,
  not a list someone else chose. Each shows the word in its line; a tap shows the meaning. That
  is "recall", not a quiz: nothing is marked right or wrong.
- "One line to try": a sentence where they opened the English. It uses the existing ✍ Try and
  ✓ Check (the tutor judges meaning, not wording). Optional.
- Words come back in later sittings when they appear again in the text. A word the reader meets
  three times without tapping counts as **read unaided**.

### Quiet milestones (the "not silly" gamified part)

Shown on Home under the text, no points, badges, streaks or leaderboards:

> Iliad Book 1 finished · 214 Greek words read unaided · 3 weeks on pace

## Level: a starting guess, then refined by what you do

- When Learning mode is first switched on for a language: "Which fits you best?" New to it /
  read some with help / read it, a little rusty / read it comfortably.
- Optional short sample: three lines from the text; the reader writes what they mean; the tutor
  judges meaning only. That adjusts the starting guess.
- After that the level follows the reader's own taps: fewer glossary taps and English peeks per
  line → higher. It sets defaults only (e.g. English open by default for new readers, the
  "Words from today" list longer or shorter); everything stays changeable.

## Cost

- Recaps: written once per part in the pipeline. No per-reader cost.
- Words from today: built from the reader's own taps and the existing glossary. No cost.
- "Try it" and the sample reading: the tutor (Haiku), a fraction of a cent each, so these sit
  with the tutor in the paid tier.

## Open choices for Zev

1. Names: "Previously" and "Words from today"? (avoids "review", "quiz", "test")
2. Per-text choice of Language / Content / Both / Neither: yes?
3. Recap written ahead in the pipeline (recommended, free, checked), or by the tutor live?
4. Is one optional question before reading too much? Or none at all?
5. Milestones on Home: yes, or keep it to progress only?
6. Level check: offer the 3-line sample, or rely on taps only?

## Order to build (after Zev's choices)

1. Words from today (no new content needed; uses taps already available).
2. Previously, starting with one work (the Iliad) to prove the recap pipeline.
3. Level and milestones.

## Zev's answers (Dec 13, 2026)
1. Names "Previously" and "Words from today": fine for now.
2. Reviews are off by default (no separate "Neither" choice); each text can switch on either or both.
3. Recaps written ahead of time in the pipeline.
4. One optional question before reading.
5. Milestones: yes, in Learning mode only.
6. No sample reading ("learn as you go"): everyone starts at the same level; the app adjusts from taps.

Built Dec 13: the two switches in the Learning-mode desk panel, "Words from today" (from the
reader's own taps that day, with "One line to try" from an English peek; opens on "Done for today"
or when a part is finished), and milestones on Home ("✓ Book 1 finished"). "Previously" waits on
the recaps; next step is writing them for one work (the Iliad) in the pipeline.


## 2026-12-24: Learning redesigned (supersedes the Learning parts above)

Zev: Learning "does not work"; it should work like an app that stores what you study, opens at the
exact place, and reviews and quizzes. He approved a clickable model and chose "Build it for the whole
library". Library is unchanged apart from one quiet line under the title.

- Code: `learn.js` and `learn.css` (header comment in `learn.js` documents the stored records).
- Pages: Today (one text, exact sentence, Continue), My texts (parts and place), Words (review).
- A sitting: due words, the story so far, about a page of reading, a short quiz.
- What counts as one text: a whole work; but each tale of Grimm, Aesop, Perrault, Struwwelpeter and
  Afanasyev is its own text, and so is each group of the Poetic Edda and the Upanishads. (Treating all
  of Grimm as one text is why Zev lost his place in The Frog King.)
- The Learning place and the Library place are separate; neither moves the other.
- No pictures per text (Zev: too much work). The text's own title in its script is shown instead.
- Word and sentence quizzes come from the glossary and translations, so every text has them. Story
  questions need a recap file: `recaps/index.json` maps the work to a file. Optional fields: `name`
  (scene name; scenes then set where sittings stop) and `o` (wrong answers, which make the question
  multiple choice). Done: the Iliad (no `o` yet) and The Frog King.

Later the same day (Zev): going to Learning must not take over the passage open in the Library.
Learning opens on the reader's own queue. If the Library's text is not in it, Learning asks "Do you
want to add X to your reading queue?", then where to start: the beginning (first choice), a certain
part (that part alone, e.g. for a class, or from there on), or the Library's place. "Not now" is
remembered for the day on that device. An added text waits behind the one being studied. Texts carried
over from the old Learning mode never open by themselves.
