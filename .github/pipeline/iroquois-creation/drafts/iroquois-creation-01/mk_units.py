#!/usr/bin/env python3
"""Cut the units of iroquois-creation-01 from the pinned text and write units.json; then check it.
Each entry below: (word count, literal, idiomatic, note), grouped by paragraph. The Mohawk is never typed for `t`."""
import json, os, re, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '../../source/established/iroquois-creation-01.txt')

ABOUT = ("This part: in the world above, where nobody has ever wept or died, a brother and sister are kept apart from "
         "everyone else in rooms on opposite sides of one house. Each morning, when the others have gone out, she crosses over to do "
         "his hair. She is found to be expecting a child and will not say who the father is; her brother falls ill, "
         "foretells his own death, the first there has ever been, and tells his mother how he is to be mourned and laid to rest. His sister's "
         "daughter, meanwhile, grows fast. This is one telling, Seth Newhouse's, taken down in 1896–97 by J. N. B. Hewitt "
         "in his own phonetic alphabet, before Mohawk had a standard spelling. Some forms and marks are uncertain, and "
         "the account of some words is a best guess. Haudenosaunee (Iroquois) tellings of the creation differ from community to community.")

U = [
# ¶1
[
(12, "They-dwelt the above, those-who not they-know-it that one-would-weep and also the one-would-die.",
 "Up above there lived people who knew nothing of weeping or of dying.",
 "A Mohawk verb is a whole clause in one word: Ratinakˊereʼ is rati- “they” (men, or a mixed company) + -nakˊere- “dwell”. The small word neˊ, roughly “the”, stands before nouns, names and whole clauses; you'll see it constantly, and English often has to drop it. “Not” comes in two pieces: iaˊʻ (today spelled iah) in front, and a prefix on the verb, here deʻ-. The two verbs that begin āi- are “would” forms: one would weep, one would die. Hewitt's raised marks are part of the spelling: ʻ is a breath, ʼ a catch in the throat, ˊ the stress, and ⁿ makes the vowel before it nasal."),
(15, "The also the where their-houses-stood the one-family-each, it-house-large, now and-besides usually it-house-long the where they-dwelt,",
 "Their houses stood one to each family, and they were big houses, and long ones too, the houses they lived in,",
 "Look for the piece -noⁿʻs- “house” inside three different words: rotinoⁿʻsoˊtoⁿʼ “their houses stand here and there”, kanoⁿʻsowaˊnĕⁿʻ “it is a big house”, kanoⁿʻseˊs “it is a long house”. This building of a noun into a verb is the engine of Mohawk. The last of the three is the longhouse, the bark-covered dwelling shared by many hearths, from which the Haudenosaunee, “People of the Longhouse”, take their name. In skaʻhwădjiratˊshoⁿʼ the piece -ʻhwădjir- is “family” (today kahwá:tsire): in its older sense, Hewitt says, the whole line of kin traced through the mothers, not parents and children alone."),
(6, "because one's-families-are-large, all usually in-one-house they-dwelt.",
 "for the families were large, and all of a family would live in one house.",
 "The opening s- of skanoⁿʻsăʻˊneʻ means “one”: one house, with an ending for “in”. Compare skaʻhwădjiratˊshoⁿʼ just before, “one family each”. The ie- of ieˊteroⁿʼ is the prefix for “someone, people in general”; the same prefix also serves for “she”, and only the story tells you which. ĕⁿˊs, here printed eⁿˊs, marks what was usually so and will come back often."),
],
# ¶2
[
(10, "The so-then the where so-large-the-village one-house had-persons, a-man and a-woman,",
 "Now, in all the village there was one house that had in it a man and a woman,",
 "kaˊtĭʼ “so then” (here printed kāˊtĭʼ) is the storyteller's favourite link; today it is spelled kati. The two words roñˊkweʻ “man” and iakoñˊkweʻ “woman” share one stem, -oñkwe- “person, human being”, with “he” (r-) or “she” (iak-) in front. These are people of the world above, before there is any earth, but the Mohawk uses its everyday words for man and woman, and so does this translation."),
(6, "now and-besides two-siblings, now and-besides the-two-were-kept-apart.",
 "and these two were brother and sister, and the two of them were kept apart from the rest.",
 "teʻhninōˊtătoⁿʼ is an old technical word. The -hni- in it says “the two of them” (two men, or a man and a woman). The rest names a custom Hewitt describes: a child marked at birth as having uncommon power was hidden from everyone but one guardian until grown. The down of cat-tail spikes was strewn round the place, so that any visitor would disturb it. He renders the word “down-fended”, that is, guarded by down; how it is built is uncertain, so we translate the custom, “kept apart”. nĕñˊ “now” and täʻhnoⁿʼˊ “and besides” often travel together, simply to add the next thing."),
],
# ¶3
[
(11, "The so-then usually the now in-the-morning they-food-finished, at-that-time now usually people-went-out-one-by-one.",
 "In the morning, when they had finished eating, everyone would go out, one after another.",
 "wăʻhatikhwĕñˊtăʼneʼ packs in a noun: -hati- “they” + -khw- “food” + a verb Hewitt glosses “ceased from”. The opening wăʻ- or wăʼ- marks one completed event, the tense that carries the story forward. In wăʼeiakĕñˊseroñʼ the tail end spreads the action over many people, one after another. eʼthoˊneʼ “at that time, then” often answers an earlier nĕñˊ “now, when”."),
],
# ¶4
[
(14, "The these they-dwelt the where their-houses-stood, all, where the-sun-comes-out and the where it-sets, so-their-houses-faced.",
 "The houses of all the people who lived there faced the sunrise and the sunset.",
 "tkaraʻkwiˊnekĕⁿʼs “the sun comes out there” is the Mohawk for the east: -raʻkw- is the sun, t- is “there”, and the final -s makes it habitual. Its partner iăʼtewatchotˊhoʻs is the west; Hewitt explains it as the sun dipping under. The houses, then, run east and west, which leaves the long north and south sides for the rooms we are about to visit."),
],
# ¶5
[
(8, "The so-then these the-two-kept-apart the where the-place the-two-dwelt.",
 "Now, this is where the two who were kept apart had their home:",
 "The sentence only sets the scene; the next two fill it in. djiˊ “where, how, that” turns whatever follows into “the place where…” or “the way that…”, and djiˊ noñˊweʻ is “the place where”. In teʻhniˊteroⁿʼ you can pick out -hni- “the two of them” again, now with -iteroⁿ- “stay, be at home”."),
(8, "There-a-room-was-attached at-the-south, on-that-side-of-the-house, there the-place where-she-dwelt the woman,",
 "a room was built on at the south side of the house, and that was where the woman lived;",
 "Ieionoⁿʻˊsoñteʼ has “house” (-noⁿʻs-) once more, with a verb that Hewitt glosses “possesses” here and “has a room attached” later on: the house has a further room joined to it. ĕⁿtiēʻˊkeʻ “at the south” is, as Hewitt notes, literally “at midday”, the side where the sun stands at noon."),
(14, "and the man at-the-north side, the where there-a-room-was-attached, there the side he-dwelt the man.",
 "and the man lived at the north, in the room built on at that side; that was his side of the house.",
 "othoreˊkeʻ “at the north” is “at the cold”, matching the midday south. Now the pronouns split the pair: niieˊteroⁿʼ “where she stayed” in the last line, rĕñˊteroⁿʼ “he stayed” here. noˊkʻ is “and” or “but” as the sense asks (today nok). The house itself lies between brother and sister."),
],
# ¶6
[
(16, "The so-then usually the now all had-gone-out-one-by-one the in-the-morning, at-that-time usually the woman the now thence-she-crossed-the-threshold,",
 "So every morning, once they had all gone out, the woman would come out through her door,",
 "toñtakanhoʻhiˊiăʼkeʼ carries its own scenery: a prefix for “from there”, ka- for “she”, a piece meaning the doorway, and a verb of crossing. Notice that ka-. Mohawk has two ways to say “she”: the kind that begins ie- or iak-, as in iakoñˊkweʻ, and this ka-, which also serves for animals and things. Both are used of women, and the story slips from one to the other."),
(10, "into-the-big-house there the side usually thither-she-entered where the-place there-he-dwelt the man.",
 "pass into the big room, and from there go in at the side where the man lived.",
 "kanoⁿʻsowanĕñˊneʻ is the “big house” of the opening with an ending for “in, into”: here the large main room between the two side rooms. The first piece of iăʻhoñtaˊweiăʼteʼ points away from the speaker, “to over there”; the t- of thĕñˊteroⁿʼ says “there”, where he stays."),
(7, "There thither-she-did-his-hair the where so-far usually she-finished-it,",
 "There she would do his hair until she had finished,",
 "The ho- in iăʻhokerothiˊieʼ covers both people at once, “she … him”: a Mohawk verb marks the doer and the one it is done to in a single prefix. Hewitt glosses the verb as handling the hair. Dressing someone's hair is a close, caring act, and it is done while everyone else is out. djiˊ niioˊreʼ, literally “where so far it is”, is the usual way to say “until”."),
(11, "at-that-time now thence-she-will-come-out and-besides there again-she-will-go-in where the side the herself there-her-bed-is.",
 "and then she would come out and go back in on the side where her own bed was.",
 "The ĕⁿ inside the first verb (ĕñ in the second) is the mark of the future, used here for what she would do each time. The second verb adds -s-, “again, back”. tiioˊnăkteʼ is built on -năkt-, a bed or sleeping mat, and so a person's own place in the house. The printing is poor here, and two readings are uncertain: täʻhnoⁿˊ, elsewhere täʻhnoⁿʼˊ, and the ĭ of noñkaˊtĭʻ, restored from the same word on other pages."),
(9, "Thus so-then so-it-was the every-day the she-looked-after-him the she-does-his-hair.",
 "That was how it went, day after day: she looked after him and did his hair.",
 "niiaʼteweʻniʻseraˊkeʻ “every day” holds -eʻniʻser- “day” in the middle, counted as “so many days as there are”. teʻhoˊsnieʻ “she looks after him” has the same ho- “she … him”, and rokerothiˊiăʻs repeats the hair verb with -s, the ending for things done regularly."),
],
# ¶7
[
(15, "And after-a-while so-then now the her-own-person noticed the not that-is-it indeed well she-lives the her-child.",
 "But after a while the woman whose child she was noticed that her daughter was truly not well.",
 "akaoñkweˊtăʼ is -oñkwe- “person” with “her” in front, literally “her person”. Hewitt glosses it “her parent”, and akoiĕñʼˊăʻ “her child” at the end bears that out. skĕñˊnoⁿʼ (today skén:nen) means “well” here; the same word is also used for “peace”. The exact force of the little words neʼˊ-kĕⁿʻ ăʼnioʻˊ is uncertain; Hewitt has “that is it, indeed”."),
(2, "One-would-think she-will-get-a-child.",
 "Anyone would have thought she was going to have a child.",
 "Two words make the whole sentence. The second is ĕⁿ- (future) + -iako- “she” + -ksăʼt- “child” + a verb of getting or coming to have. The child piece, -ksăʼt- or -ksa-, runs through everything that follows."),
(15, "And after-a-while so-then now she-asked-her who the where so-large-the-village, the they-dwell, the they-stay-severally, the they-are-to-have-a-child.",
 "So after a while she asked her daughter who it was, of all those living in the village, that she was going to have a child with.",
 "wăʼkoñwariʻhwanoñˊtoⁿʼseʼ has the pronoun -koñwa-, “she … her”, then -riʻhw- “matter, affair”: she asked her about the matter. The prefix can also be “they … her”, and Hewitt's free translation takes it so; we follow his word-for-word gloss, “she”. “They are to have a child” is in the plural with roti-, the prefix for men or a mixed group, so the question seems to take in the unknown father. In ratinakˊereʼ the stress mark cannot be seen in the scan; it is supplied, somewhat uncertainly, from the same word elsewhere."),
(6, "And not one-word would-she-answer the child.",
 "But not one word would the girl give in answer.",
 "skawĕñˊnăʻ is “one word”, with the same s- “one” as in “one house”. eksaʼaʻˊ is “child, girl”; its e- is the “she” prefix. It is used here of the expectant mother herself, perhaps because to her elders she is still the child of the house."),
(5, "Thus so-then so-it-was, other-times again-she-kept-asking-her.",
 "So it went; she asked her again and again.",
 "skoñwariʻhwanoñtoñˊnĭʻ is the asking verb of a moment ago with a longer ending for doing a thing over and over; the s- at the front is probably “again”. oiăʼ is “other, another”; its place in the sentence is loose, and Hewitt takes it as “at other times”."),
(3, "Not anything would-she-say.",
 "She would say nothing.",
 "iăʻˊ is the “not” of the first sentence (printed there iaˊʻ). Before a “would” verb the th- in front, as in thakĕñˊroⁿʼ here and thaoñtaioñtaˊtĭʼ above, goes with the “not”: she wouldn't, whatever they tried."),
],
# ¶8
[
(11, "And after-a-while now her-day-arrived-for-her, now she-got-a-child, and-besides a-woman the child (child).",
 "In time her day came, and she had her child, a little girl.",
 "iăʼakoteʻniserĭˊʻheʻseʼ, “her day arrived for her”, has the “day” piece of “every day” built in. “Girl” is said as iakoñˊkweʻ, the word for “woman”, used here of a newborn: it tells us only that the child is female. The bracketed eksāˊ is, by Hewitt's footnote, a shortened form of the word before it, and very much used."),
(8, "Just now where so-it-was, not would-she-tell who he-is-father-to-her.",
 "And still, as before, she would not tell who the father was.",
 "Kinship words are built like verbs: Hewitt glosses roʼniˊʻhăʻ “he is father to” the child. Exactly whom the ro- marks here is uncertain. oⁿʻˊkăʼ is “who” and, in other settings, “someone”. The story does not answer the question either; it goes straight on to the brother."),
],
# ¶9
[
(23, "And before the where so-far the now when-she-was-born the child, this man heard usually the his-people the they-told-it, the where she-is-to-have-a-child the two-siblings.",
 "But before the little girl was born, this man used to hear his people saying that his sister was going to have a child.",
 "We step back in time: oʻhĕñˊtoⁿ is “before, in front”. raoñkwēˊtăʼ “his people” matches the akaoñkweˊtăʼ, “her person”, we met earlier, now with rao- “his”. For “his sister” the Mohawk repeats the word of the opening, iatĕⁿnoʼsĕⁿˊʻhăʻ, “the two are brother and sister”: a tie is named from both ends at once."),
(3, "Now that he-kept-thinking-about.",
 "And he turned it over and over in his mind.",
 "rĕñnoⁿʻtoñˊnioⁿʻ is r- “he” + a stem for thinking + an ending that keeps the thought going round. The story does not say what he thought; it leaves the listener to wonder."),
(5, "After-a-while now it-began, now it-made-him-ill.",
 "After a time it began: he fell ill.",
 "Illness is something that happens to a person. In wăʻhonoⁿʻhwăkˊtĕⁿʼ the prefix is -ho-, “him”, not “he”: it made him sick. Watch for the same verb, -noⁿʻhwăkˊt-, twice more in the next lines."),
(15, "The also the when-it-came-to the he-will-die, the his-mother beside-his-bed there she-stayed, she-watched-it the where it-makes-him-ill.",
 "And when the time came for him to die, his mother kept by his bed, watching how sick he was.",
 "roʼnĭstĕⁿˊʻhăʻ is “she is mother to him”, a verb like the word for “father” above. raonakˊtăktăʼ holds three things: rao- “his”, -nakt- “bed” and -ăktăʼ “beside”. Hewitt glosses ciiăʼkaˊʻheweʼ “there it brought it”, meaning that the time had come; the ci- in front (his c is the sound “sh”) seems to be “when”, like the shăʼ- of shăʼĕñnakˊerateʼ “when she was born” just above. Hewitt's marks wander: “there”, elsewhere eʻˊ, is printed eˊʻ here."),
(8, "Not she-knows-it; not also ever has-she-looked-at-it the it-would-make-one-ill,",
 "She did not know this thing; nor had she ever looked on a person taken ill,",
 "teieiĕñteˊrĭ is the “know” of the very first sentence, there “they do not know”, now “she does not”. The te- on both verbs goes with iăʻˊ, and iăʻˊ … noñwĕñˊtoⁿ together make “never”. The mother is watching something that has no name yet."),
(9, "because not indeed ever anyone has-died the where they-dwell.",
 "for nobody, after all, had ever yet died where they lived.",
 "The first sentence of the story returns, with the same verbs of dying and dwelling. Here oⁿʻˊkăʼ is “anyone”, where earlier it was “who”. The small seʼˊ means something like “indeed, after all”: it reminds the listener of a thing already known."),
(14, "The so-then the now soon thither-his-breath-will-stay, now he-addressed-her the his-mother, he-said: “Now soon I-shall-die.”",
 "So when his breath was very soon to leave him, he spoke to his mother. “Very soon now,” he said, “I shall die.”",
 "The long word iăʼtĕⁿʻhatoñriʻseratkoñˊtĕⁿʼ has at its heart -atoñriʻser- “breath”. The iăʼ- in front points away and ĕⁿ is the future: his breath will go off yonder and stay there. The dying man's own words are far plainer: ĕⁿkiˊʻheiăʼ, ĕⁿ- “will” + -k- “I” + “die”. wăʻhĕñˊroⁿʼ “he said” introduces each of his speeches."),
(12, "The also the his-mother she-said: “What the kind-of-thing the where kind-of-thing you-are-saying?",
 "“What is this thing that you are saying?” said his mother.",
 "wăʼiˊroⁿʼ “she said” partners wăʻhĕñˊroⁿʼ “he said”: same verb, different person. In sāˊtoⁿʼ the s- is “you”, one person. Oʻˊ is “what?”, and năʻhoˊtĕⁿʼ “the kind of thing” comes twice, as if she were feeling for a word she does not have."),
(3, "What that so-will-it-happen?”",
 "“What is it that will happen?”",
 "nĕⁿiāˊwĕñneʼ is n- “so, in such a way” + ĕⁿ (future) + a verb of happening. She hears a prophecy without knowing the thing it foretells, and his answer has to describe death from the outside, sign by sign."),
(9, "The also the back-he-spoke, he-said: “It-will-leave-off the where I-breathe,",
 "And he answered her: “My breathing will stop,",
 "Ĕⁿwăʻˊtkăʼweʼ is “it will let go, leave off”: the breath does the letting go. katoñrieʼˊseʼ is k- “I” + -atoñrie- “breathe”, the same stem as in the long “breath” word above. toñtăʻhataˊtĭʼ holds the verb “speak” with a front piece meaning “from there, back”: he answered."),
(10, "and-besides it-will-grow-cold the on-my-body, now and-besides it-will-harden the where I-am-jointed-severally.",
 "and my body will grow cold, and then my joints will stiffen, every one.",
 "kieroñˊkeʻ is k- “my” + -ieroñ- “body, flesh” + -keʻ “on, at”. The tail of tewăksthoñtereñˊnioⁿʼ marks many places at once: all my joints. The signs come in their true order: breath, warmth, movement."),
(11, "The also the now it-will-leave-off the where I-breathe, you-will-close-my-eyes, with-your-hands you-will-use-them.",
 "And when my breathing stops, you must close my eyes; do it with your hands.",
 "The -sk- in tĕⁿskeroñˊwekeʼ is one short piece for “you … me”: you will close my eyes. In seʻsnoñˊkeʻ the opening se- is “your” and -ʻsnoñ- “hand”. The future prefix ĕⁿ does double duty here, foretelling and giving instructions, so we use “must”. “Breathe” is spelled katoñˊrieʼseʼ, with its marks placed differently from katoñrieʼˊseʼ a moment ago; such variation is common in Hewitt's text and is kept here."),
(5, "At-that-time now you-will-weep, just of-itself-it-will-come.",
 "Then you will weep; it will simply come of itself.",
 "No one has ever wept, so he has to tell her that nobody need teach her. In tĕⁿsăʻshĕⁿˊthoʼ the ĕⁿ is “will” and the s after it “you”; the weeping verb is the āioⁿʻshĕñtˊhoʼ of the opening sentence. oˊkʻ is “just, only”. The last mark of Eʼthoˊneʼ is hard to read on the page, and we follow the word's usual form."),
(12, "And also the others-each the inside-the-house they-will-be-staying, the they-will-be-watching the now I-shall-die,",
 "And the others too, all who are in the house and looking on when I die,",
 "ĕⁿieʼteroñˊtăkeʼ and tĕⁿiekanˊerakeʼ are “stay” and “watch”, met before at the bedside, now with a longer ending: they will be staying, they will be watching. The end of kanoⁿʻˊsăkoⁿʻ means “inside”. In otiăʼkeʻˊshoⁿʼ “the various others” the stress mark is uncertain: only a gap shows in the scan, and the mark is supplied from the same word on the next page."),
(5, "all likewise-will-it-happen, you-all-will-weep and-besides your-minds-will-be-bad.”",
 "it will be the same with all of them: you will all weep, and your minds will be sorrowful.”",
 "Grief is said with the mind: ĕⁿsewăʼnikoⁿʻrăˊksĕⁿʻ is ĕⁿ- “will” + -sewa- “you all” + -ʼnikoⁿʻr- “mind” + -ăksĕⁿ “be bad”. Easing the minds of mourners has long been at the heart of Haudenosaunee custom; here the story shows the first minds that will need it. The -sewă- in tĕⁿsewăʻshĕñtˊhoʼ “you all will weep” is the same “you all”."),
(11, "And not, it-seems, anything the his-mother had-she-mind-grasped the where kind-of-thing he-said.",
 "But his mother, it seems, understood nothing of what he said.",
 "To understand is “for the mind to come to have”: thiieiakoʼnikoⁿʻrāiĕñtăʼˊoⁿ joins -ʼnikoⁿʻr- “mind”, just met in “your minds will be sorrowful”, to the same verb of getting that is used for getting a child. kiʼˊ is a softening word; Hewitt glosses it “I think”."),
(8, "Now and-besides more yonder the-place where kind-of-thing he-told-her.",
 "And then he went on to tell her of things beyond that.",
 "The -shako- in wăʻshakoʻhroˊrĭʼ is “he … her”. sĕⁿˊʻhăʼ iˊsĭʼ noñˊweʻ is literally “more, the place yonder”: distance in space used for going further in speech."),
(9, "He-said: “The now I-shall-have-died, you-all-will-make-a-coffin, the you-all-will-do-it-with-care the you-all-will-dress-my-body,",
 "“When I am dead,” he said, “you are all to make a coffin, and take care to dress my body well,",
 "He now speaks to the whole household: -sewa- is “you all”, and -skwā- in ĕⁿʻskwāiăʼtăʻseroñˊnĭʼ is “you all … me”, followed by -iăʼt- “body”. The same piece will be in the verb for laying him in. The start of ĕⁿsewaroñtoʼtseroñˊnĭʼ is smudged in the scan; the small ⁿ is uncertain, read from the matching verbs around it. The end of that word, -oñˊnĭʼ, is “make”."),
(8, "at-that-time now inside-the-coffin you-all-will-put-my-body-in, and also at-that-time you-all-will-cover-it,",
 "and then you will lay my body in the coffin, and then cover it over,",
 "oroñtoʼtseraˊkoⁿʻ is the coffin word with the ending “inside”, as in “inside the house”. The first piece resembles the Mohawk for a log or tree, which would suit a coffin, but that link is a guess. Each eʼthoˊneʼ, “at that time, then”, opens a new step: he is laying down a rite nobody has yet performed."),
(13, "and-besides the where the-sun-comes-out side, the where there-a-room-is-attached, inside-the-house side you-all-will-make-it-ready, above you-all-will-place-it.”",
 "and in the room built on toward the sunrise, on the inner side of the house, you will make a place ready, and there you will set it up high.”",
 "The east is once more “where the sun comes out”. How this eastern room fits the two side rooms, south and north, is not explained. He is to be set ēˊnekĕⁿʻ, “above”, the word used at the very start for the world above, so he is to be raised up and not put in the ground. “Side” comes twice, and both times the scan is poor: the vowel marks of noñkāˊtĭʻ are uncertain, and so is the stress mark of noñkaˊtĭʻ, which cannot be seen and is supplied from the word elsewhere."),
],
# ¶10
[
(11, "Truly so-then the now where thither-his-breath-stayed, the his-mother she-closed-his-eyes, with-her-hands she-used-them.",
 "And truly, when his breath had gone from him, his mother closed his eyes; she did it with her hands.",
 "What was foretold now happens, and the grammar shows it. His “you will” verbs come back with the past wăʼ- in place of the future: tĕⁿskeroñˊwekeʼ “you will close my eyes” becomes wăʼthoñwaroñˊwekeʼ “she closed his eyes”, where -hoñwa- is “she … him”. “Your hands” likewise becomes iesnoⁿʼˊkeʻ “her hands”. Toˊkĕⁿskeʼ is “truly, sure enough”."),
(18, "The so-then there along-with-it she-wept, and also the others-each the where so-many the they-watched, just likewise-it-happened; all they-wept;",
 "And with that she wept; and the others too, as many as were looking on, were taken the same way; they all wept,",
 "wăʼtioⁿʻshĕñtˊhoʼ stands twice, once for the mother alone and once for everyone: its prefix, the “someone, people” one, can be “she” or “they”. So one word joins her weeping to theirs. The scan is worn here, and four small things are uncertain: the ĭ of kāˊtĭʼ, the stress mark in shăʼtiaˊwĕñneʼ, and the two semicolons."),
(18, "those-who not ever they-know-it the before where so-far the at-that-time the anyone just would-die the or that one-would-weep.",
 "these people who, up to that day, had not known that a person could die, or weep.",
 "The opening sentence is closed like a ring: teʻhatiiĕñteˊri “they do not know it”, āiāiˊʻheieʼ “one would die”, āioⁿʻshĕñtˊhoʼ “one would weep”. There weeping came first and dying second; now the order is turned round, as it has just happened. tĕⁿʼˊs is “or”."),
],
# ¶11
[
(10, "Now so-then truly they-made-him-a-coffin, now also they-did-it-with-care the where they-dressed-his-body.",
 "So then, sure enough, they made him a coffin, and they took care over the dressing of his body.",
 "The household carries out his orders almost word for word. The -hoñwa- that was “she … him” when his mother closed his eyes is here “they … him”: wăʻhoñwaroñtoʼtseroñˊnioⁿʼ “they made a coffin for him”, wăʻhoñwāiăʼtăʻseroñˊniʼ “they dressed his body”. Set these beside his own words, ĕⁿsewaroñtoʼtseroñˊnĭʼ and ĕⁿʻskwāiăʼtăʻseroñˊnĭʼ, and the differences lie mostly at the beginning, where the persons and tenses are marked."),
(4, "At-that-time now inside-the-coffin they-put-his-body-in.",
 "Then they laid his body in the coffin.",
 "Again an instruction becomes a deed: ĕⁿʻskwāiăʼtiˊtăʼ “you all will put my body in” is now wăʻhoñwāiăʼtiˊtăʼ “they put his body in”. Between the pronoun and the verb you can see -iăʼt-, “body”."),
(9, "At-that-time now the where there-a-room-is-attached, inside-the-house side, above they-placed-it.",
 "Then, in the room that was built on, on the inner side of the house, they set it up high.",
 "wăʻhatiʻˊrĕⁿʼ, with -hati- “they”, answers his ĕⁿsewăˊrĕⁿʼ “you all will place it”. The word for the side room is slightly longer here, ieiotenoⁿʻˊsoñteʼ against ieionoⁿʻˊsoñteʼ before; Hewitt glosses both much the same. The coffin stays in the house, high up, and that will matter in the next part."),
],
# ¶12
[
(12, "And the child very just well, now and-besides it-is-quick the where she-goes-on-growing.",
 "But the little girl was perfectly well, and she was growing fast.",
 "“The child” is now the baby, the daughter of the dead man's sister. Her skĕñˊnoⁿʼ “well, at peace” is the very word used when her mother was thought unwell. The ending of iakoteʻhiăʻroñˊtieʼ shows an action moving steadily along: she keeps on growing. Children who grow wonderfully fast are common in old stories from many parts of the world."),
(13, "And the now there when-she-had-reached the now everywhere she-runs-about, she-goes-about-making-herself-games, now also she-talks.",
 "And by the time she had got so far that she was running about everywhere, making up games for herself, she could talk as well.",
 "iakotkăʻriʼtseroñniʻhăˊtieʼseʼ is one word for a whole scene: iako- “she”, a noun Hewitt glosses “amusements”, -oñni- “make” (as in making the coffin), and an ending for going about doing it. teietăkˊheʼs “she runs about” ends in a similar way. The first word of the group, citiakoˊiĕⁿʻ, Hewitt glosses “thence she arrived”; it seems to open with the ci- “when” we met at the sickbed, and how the rest is put together is uncertain. The part closes on ioñtăˊtĭʻ, “she talks”."),
],
]

def paragraphs():
    return [x.split() for x in re.split(r'\n\s*\n', open(SRC, encoding='utf-8').read().strip())]

def build():
    out = []
    for words, units in zip(paragraphs(), U, strict=True):
        pos = 0
        for c, l, i, n in units:
            out.append({'t': ' '.join(words[pos:pos + c]), 'l': l, 'i': i, 'n': n}); pos += c
        assert pos == len(words), (pos, len(words), words[:3])
    return {'about': ABOUT, 'sentences': out}

def check(d):
    S = d['sentences']; bad = 0
    want = [' '.join(w) for w in paragraphs()]
    assert ' '.join(want) == ' '.join(s['t'] for s in S), 'tiling'
    assert unicodedata.is_normalized('NFC', json.dumps(d, ensure_ascii=False)), 'NFC'
    text = ' '.join(want).lower()
    toks = {w.strip('.,;:?“”()') for w in text.split()}
    flat = re.sub('[ˊ]', '', text)
    for k, s in enumerate(S, 1):
        for f in 'tlin': assert s[f].strip(), (k, f)
        if len(s['n']) >= 1200: print('note long', k, len(s['n'])); bad += 1
        if len(s['t'].split()) > 25: print('unit long', k); bad += 1
        for f in 'lin':
            for w in re.findall(r"[^\s“”(),;:.?!…/]+", s[f]):
                x = w.lower()
                if not re.search('[^\x00-\x7f–]', x): continue
                if x in toks: 
                    if x not in s['t'].lower(): print('  elsewhere', k, w)
                    continue
                stem = re.sub('ˊ', '', x).strip('-')
                if (x.startswith('-') or x.endswith('-')) and stem in flat:
                    print('  stem', k, w, '' if stem in re.sub('ˊ', '', s['t'].lower()) else '(not in this unit)'); continue
                print('  ?', k, w)
    print(len(S), 'units; longest', max(len(s['t'].split()) for s in S), 'words; longest note', max(len(s['n']) for s in S), 'chars; problems', bad)

if __name__ == '__main__':
    d = build()
    with open(os.path.join(HERE, 'units.json'), 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1); f.write('\n')
    check(d)
