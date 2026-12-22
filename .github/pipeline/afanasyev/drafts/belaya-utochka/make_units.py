#!/usr/bin/env python3
"""Writes units.json for belaya-utochka. Rerunnable: `t` is always cut from afa_lib.emended(), never typed.
Each entry = (start, l, i, n). `start` is only a marker: the first words of the unit, looked for in the block
from the previous cut on; None = the whole block (verse, or a block of one unit). A changed source that breaks
a marker stops the script. Usage: python3 make_units.py"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
import afa_lib as A

TID = "belaya-utochka"
src, fixes = A.emended(TID)
NOTE = {e["read"]: e["note"] for e in fixes}

LAMENT_L = "Krya, krya, my little-children!\nKrya, krya, little-dovelings!\n"
LAMENT_I = "Quack, quack, children mine!\nQuack, quack, dovelings mine!\n"
RUNT_L = (": “we sleep–not sleep, a thought we-think, that they-want us all to-cut-up; fires they-lay of-guelder-rose, "
          "cauldrons they-raise-high boiling, knives they-whet of-damask-steel!”")
RUNT_I = (": “We sleep and we don’t sleep, we’re thinking a thought: they mean to put us all to the knife; the fires they lay "
          "are of guelder-rose, the cauldrons they hang are boiling, the knives they whet are steel!”")

BLOCKS = [
 # 0
 [
  ("Одинъ князь",
   "One prince married on a most-beautiful princess, and had-not had-time yet at her to-look-his-fill, had-not had-time with her to-talk-his-fill, had-not had-time to-her to-listen-his-fill, and already it-was-necessary for-them to-part, it-was-necessary for-him to-ride on a far journey, to-leave the wife in strangers’ hands.",
   "A prince married a most beautiful princess, and he had not yet had time to look his fill at her, nor time to talk his fill with her, nor time to listen his fill to her, when they had to part: he had to set out on a far journey and leave his wife in the hands of strangers.",
   "Three verbs on one pattern carry the sentence: на- … -ся means doing a thing until you have had enough of it: наглядѣться ‘look one’s fill’, наговориться ‘talk one’s fill’, наслушаться ‘listen one’s fill’. «женился на … княжнѣ»: a man marries ‘on’ (на + prepositional) his wife. княжна is a prince’s unmarried daughter; once married she is княгиня, a prince’s wife, as the tale calls her from here on; English has only ‘princess’ for both. «надо было имъ разставаться»: the people who must do something stand in the dative (имъ, ему). Old letters, in every line: ъ after a final consonant (Одинъ, успѣлъ) is silent; ѣ (ѣхать, успѣлъ) is read е; і, written before a vowel or й (дальній), is read и. ужь is modern уж ‘already’."),
  ("Что дѣлать!",
   "What to-do! they-say, a lifetime having-embraced not to-sit-through.",
   "What can you do! As they say, you can’t sit out your whole life in each other’s arms.",
   "A proverb, introduced by говорятъ ‘they say’, a verb with no subject, meaning people in general. «вѣкъ» is ‘a lifetime’ (today also ‘a century’). «обнявшись» is the past gerund of обняться ‘to embrace each other’: ‘having embraced’, so ‘in an embrace’. «не просидѣть»: не with a bare perfective infinitive says that a thing cannot be done; про- means ‘right through to the end’."),
  ("Много плакала",
   "Much wept the princess, much the prince her tried-to-persuade, charged-her not to-leave the high tower, not to-go to the gathering, with bad people not to-band-together, to-bad speeches not to-listen.",
   "Long the princess wept, and long the prince coaxed her and charged her not to leave the high tower, not to go to the evening gatherings, not to fall in with wicked people, not to listen to wicked talk.",
   "«высока терема»: теремъ is the upper part of a rich old Russian house, where the women lived apart. «высока» is a short-form adjective (genitive, after не) used in front of its noun, where prose would have высокаго: a mark of songs and tales. «бесѣда» today means ‘conversation’; in the villages it was also a gathering, above all the evening party where the young women sat with their work, talked and sang. «ватажиться» ‘to keep company, run with’ comes from ватага ‘a band, a gang’. худой here is the old, popular ‘bad’ (today chiefly ‘thin’); «худыхъ рѣчей» is genitive, the case слушаться takes. «уговаривалъ», «заповѣдывалъ» are imperfective: he said it again and again."),
  ("Княгиня обѣщала",
   "The princess promised all to-fulfil.",
   "The princess promised to do all he asked.",
   "«все» is modern всё ‘everything’: this print mostly leaves out the two dots of ё, and the ‘ѣ’ button restores them. The plural ‘all, everybody’ was a different word on the page, всѣ."),
  ("Князь уѣхалъ;",
   "The prince rode-away; she locked-herself in her chamber and does-not go-out.",
   "The prince rode away; she shut herself up in her chamber and never comes out.",
   "покой is ‘a chamber, a room’ (the same word as покой ‘peace, rest’). The tense slips from past (уѣхалъ, заперлась) to present (не выходитъ): the teller’s lively present, which you will meet constantly."),
  ("Долго ли,",
   "Long whether, short whether, came to her a little-woman, it-seemed — so simple, warm-hearted!",
   "Whether it was a long time or a short, there came to her a little woman, and such a plain, warm-hearted soul she seemed!",
   "«Долго ли, коротко ли» ‘was it long, was it short’ is a stock formula for time that passes without being counted: the particle ли marks each half as a question. «женщинка» is a diminutive of женщина ‘woman’, here faintly belittling: nobody of note. «казалось» ‘it seemed’ is the teller’s only warning."),
  ("«Что, говоритъ, ты",
   "“Why, she-says, art-thou moping? if-only at God’s light thou-wouldst-look, if-only about the garden thou-wouldst-stroll, the grief wouldst-shake-off, the head wouldst-cool.”",
   "“Why do you sit moping?” she says. “If you’d only take a look at God’s fair world, if you’d only take a turn in the garden, you’d shake off your sorrow and freshen your head.”",
   "Afanasyev’s own footnote: «простудила» here means «Освѣжила чистымъ воздухомъ», ‘refreshed with clean air’. The verb is простудить ‘to cool’; today it means ‘to give someone a chill’, hence his gloss. «хоть бы» + past tense = ‘if only you would …’. «божій свѣтъ» ‘God’s light’ is a set phrase for the wide world (свѣтъ is both ‘light’ and ‘world’). «тоску размыкала»: размыкать is to scatter, to shake a grief off by moving about. Remember this verb: it comes back at the end of the tale, about the witch."),
  ("Долго княгиня",
   "Long the princess made-excuses, did-not want-to, at-last thought: about the garden to-stroll is-not a harm, and went.",
   "For a long time the princess made excuses and would not; at last she thought: there’s no harm in a turn round the garden; and she went.",
   NOTE["не хотѣла"] + " «не бѣда» ‘no misfortune’ is the everyday ‘no harm in it’. «походить» here is ‘to walk about for a while’: по- sets a small limit to the action, and that is just how the princess talks herself into it."),
  ("Въ саду",
   "In the garden was-spreading spring crystal water.",
   "In the garden spring water welled and spread, clear as crystal.",
   "«ключевая» is the adjective of ключъ in the sense ‘a spring’ (the word also means ‘key’). «въ саду»: some short masculine nouns have a special stressed ending -у́ for ‘in’ and ‘on’."),
  ("«Что, говоритъ женщинка,",
   "“What, says the little-woman, the day is such a hot-one, the sun scorches, and the little-water is ice-cold — just so and splashes, not to-bathe-a-little perhaps for-us here?”",
   "“Well now,” says the little woman, “it’s such a hot day, the sun is scorching, and the water is so cold, just hear it plash! Shan’t we have a dip here?”",
   "«студёная» ‘icy cold’ belongs to the same root as простудить above. «жаркой» is the masculine nominative (today жаркій, жаркий), written as it was said. «такъ и плещетъ»: такъ и before a verb shows something going on vividly, without a stop. «не скупаться ли намъ»: не + infinitive + ли with the dative намъ makes a coaxing proposal, ‘what if we …?’. «скупаться» (modern искупаться) is ‘to have a bathe’."),
  ("— Нѣтъ, нѣтъ",
   "— No, no, I-do-not want-to! — and there she-thought: after-all to-bathe-a-little is-not a harm! threw-off the little-sarafan and jumped into the water.",
   "“No, no, I don’t want to!” But then she thought: after all, there’s no harm in a dip! She slipped off her sarafan and jumped into the water.",
   "«а тамъ» = ‘and then, and after that’: тамъ ‘there’ is used of time. «вѣдь» ‘after all, you know’. She yields in the very words she used about the garden, «не бѣда». сарафанъ is the long sleeveless dress worn over a shift; сарафанчикъ is its diminutive."),
  ("Только окунулась,",
   "Only she-dipped, the little-woman struck her on the back: “swim thou, she-says, as-a-white little-duck!” and swam-off the princess as-a-white little-duck.",
   "No sooner was she under than the little woman struck her on the back. “Swim away,” she says, “as a little white duck!” And away swam the princess as a little white duck.",
   "«Только» + a perfective past = ‘no sooner … than’. «бѣлою уточкой» is instrumental: the case of the shape one takes, ‘as a white duck, in the form of one’; the two endings -ою and -ой are the same ending, fuller and shorter. уточка is a diminutive of утка ‘duck’: it is said out of fondness, not because she is a young bird, for she will soon have a brood of her own. The words become fact at once, in the same words: the spell is the sentence."),
  ("Вѣдьма тотчасъ",
   "The witch at-once dressed-up in her dress, decked-herself-out, painted-herself and sat-down to-await the prince.",
   "The witch dressed herself at once in the princess’s clothes, decked herself out, painted her face, and sat down to wait for the prince.",
   "Only now is the kind little woman called by her name: «вѣдьма» ‘witch’, from the old root вѣд- ‘to know’, ‘she who knows’. «намалеваться» is a scornful word for making up one’s face, from малевать ‘to daub’."),
  ("Только щенокъ",
   "Only the pup yapped, the little-bell tinkled, she already is-running to meet-him, threw-herself to the prince, kisses, caresses.",
   "The moment the pup yapped and the little bell tinkled, there she was, running to meet him; she flung herself on the prince, kisses him, fondles him.",
   "«вякнулъ … звякнулъ» rhyme, and both have -ну-, the mark of a single short sound: one yap, one tinkle, and he is home. «на встрѣчу» (today one word, навстречу) ‘towards, to meet’. «цѣлуетъ, милуетъ» is a rhyming pair from songs; миловать, whose present is stressed on the у (милу́етъ), is ‘to caress’, from милый ‘dear’."),
  ("Онъ обрадовался,",
   "He rejoiced, himself the arms stretched-out and did-not recognise her.",
   "He was overjoyed, held out his own arms to her, and never saw who she was.",
   "«не распозналъ»: распознать is to tell a thing apart from what it resembles, to see through it. He did not see that this was not his wife."),
 ],
 # 1
 [
  ("А бѣлая уточка",
   "And the white little-duck laid little-eggs, hatched little-children, two good-ones, and the third a little-runt, and the little-children hers came-out — little-lads;",
   "And the little white duck laid eggs and hatched out her young, two fine ones and the third a runt; and her young ones came out as little children;",
   "The duck’s brood are «дѣточки» ‘little children’, a word that fits any mother’s young; then the dash springs the surprise: they come out «ребяточки», human children. «заморушекъ» (genitive-accusative «заморушка») is a starveling, the weakly last of a brood; the root is that of заморить ‘to starve, wear out’. The youngest and feeblest who proves the wisest is an old favourite of these tales. «третьяго» (modern третьего) has the old genitive ending -яго, -аго, in which г is read v. «ея» is the old spelling of её ‘her’ when it means ‘belonging to her’."),
  ("она ихъ выростила,",
   "she them brought-up, began they along the little-river to-walk, golden little-fish to-catch, little-scraps to-gather, little-caftans to-stitch, and to-jump-out onto the little-bank, and to-glance onto the little-meadow.",
   "she brought them up, and they began to go about the stream, to catch the golden fish, to gather scraps and stitch little coats, and to hop out on the bank, and to peep at the meadow.",
   "The teller falls into rhythm and rhyme: ходить – ловить, сбирать – сшивать, на бережокъ – на лужокъ, with a diminutive at every step (рѣченька, рыбка, лоскутики, кафтаники). «злату» is a short-form adjective (feminine accusative) in the Church Slavonic shape злат- that songs are fond of; plain Russian has золотую. кафтанъ is a long coat; лоскутъ, a scrap of cloth. «стали … ходить»: стать + imperfective infinitive = ‘began to, took to’."),
  ("«Охъ, не",
   "“Okh, do-not go there, children!” said the mother.",
   "“Oh, don’t go there, children!” their mother would say.",
   "«не ходите»: a prohibition takes the imperfective imperative. «говорила» is imperfective too: she said it more than once."),
  ("Дѣти не",
   "The children did-not listen; today they-will-play on the little-grass, tomorrow they-will-run on the little-sward, further-further and they-got-in to the princely courtyard.",
   "The children did not listen; one day they’d play on the grass, the next they’d run on the green, further and further, till they had found their way into the prince’s courtyard.",
   "«нынче поиграютъ …, завтра побѣгаютъ»: ‘today they will play a while, tomorrow they will run a while’, perfective futures used for what happens time after time. «нынче» is the homely ‘today, now’. «мурава», here in the diminutive «муравка», is the song word for soft young grass. «и забрались»: и here is ‘and so, in the end’; забраться is to get in somewhere one has no business to be. «княжій» ‘the prince’s’."),
  ("Вѣдьма чутьемъ",
   "The witch by-scent them recognised, with-the-teeth began-to-gnash;",
   "The witch knew them by scent, and gnashed her teeth;",
   "«чутьемъ» (modern чутьём) is the instrumental of чутьё ‘scent, flair’, the word for a hound’s nose. «заскрипѣла»: за- marks the start of the action, ‘began to grind’."),
  ("вотъ она",
   "now she called the little-children, fed, gave-to-drink and to-sleep laid, and there ordered to-lay some-fire, to-hang the cauldrons, to-sharpen the knives.",
   "so she called the little children in, gave them food, gave them drink and put them to bed, and then ordered a fire to be laid, the cauldrons hung, the knives whetted.",
   "«накормила, напоила и спать уложила» is the fixed formula of tale hospitality: feed, give drink, put to bed. Here it is a trap. «огня» is a partitive genitive, ‘some fire’. «велѣла» + infinitive: she gave orders that it be done; who is to do it is left unsaid."),
  ("Легли два",
   "Lay-down the two little-brothers and fell-asleep, — and the little-runt, in-order not to-chill, ordered (them?) the mother in the little-bosom to-carry — the little-runt and does-not sleep, all hears, all sees.",
   "The two brothers lay down and fell asleep; but the runt, whom their mother had told (them?) to carry inside their coats so that he shouldn’t catch cold, the runt does not sleep: he hears everything, sees everything.",
   "«(имъ?)» is printed so: it is Afanasyev’s own query in the text. приказать ‘to order’ needs a dative for the person ordered; it seems the record he printed from had none, and he suggests имъ ‘them’, the two brothers. The runt, «заморушка», is the object, set first. «въ пазушкѣ»: пазуха is the space between the breast and the front of one’s clothes, where peasants carried what must be kept safe or warm. «застудить» ‘to let get chilled’, from the same root as простудить and студёная. In «заморушекъ-то» the particle -то singles him out: ‘he, though, …’. «все» = всё ‘everything’, twice."),
  ("Ночью пришла",
   "At-night came the witch under the door and asks: “sleep you, little-children, or not?”",
   "In the night the witch came to the door and asks: “Are you sleeping, little ones, or no?”",
   "«подъ дверь» ‘up to the door, close outside it’: подъ + accusative, because she moves there. «иль» is a short form of или ‘or’."),
  ("Заморушекъ отвѣчаетъ:",
   "The little-runt answers" + RUNT_L,
   "The runt answers" + RUNT_I,
   "«думу думать» ‘to think a thought’ pairs verb and noun of one root, a favourite turn of the songs. «порѣзати» is the infinitive порѣзать with the old ending -ти: по- here means ‘one after another, the whole lot’. «хотятъ», «кладутъ», «точатъ» are ‘they’ with nobody named. Then three matched phrases, each with its adjective last: «огни калиновые», fires of калина, the guelder-rose or viburnum, a word that belongs to the songs rather than to the woodpile (some hear in it the heat of the fire as well; the exact sense is uncertain); «котлы кипучіе», seething cauldrons, which they «высятъ» ‘raise up high’; «ножи булатные», knives of булатъ, the damask steel of the epic songs."),
  ("— «Не спятъ!»",
   "— “They-are-not sleeping!”",
   "“They’re not asleep!”",
   "The witch, to herself. This print uses both signs for speech, the dash and «», here together."),
  ("Вѣдьма ушла,",
   "The witch went-away, walked-a-while, walked-a-while, again under the door: “sleep, little-children, or not?”",
   "The witch went off, walked about, walked about some more, and back to the door: “Sleeping, little ones, or no?”",
   "A repeated verb, «походила, походила», makes the time pass. The movement back to the door has no verb at all: «опять подъ дверь». Her question is a word shorter than before, without вы ‘you’."),
  ("Заморушекъ опять",
   "The little-runt again says the-same" + RUNT_L,
   "The runt says the same again" + RUNT_I,
   "«тоже» is то же ‘the same thing’, which this print writes as one word; modern spelling keeps тоже for ‘also’. The answer comes back word for word."),
  ("Что-же это",
   "What then is-this always one voice? thought the witch, opened very-quietly the door, sees: both brothers sleep with-a-sound sleep, at-once passed-round them with-a-dead hand — and they died.",
   "Why is it always the one voice? thought the witch. She opened the door ever so softly and sees both brothers fast asleep; at once she passed a dead man’s hand round them, and they died.",
   "Afanasyev’s own footnote: «Есть повѣрье, что воры запасаются рукою мертвеца, и приходя на промыселъ, обводятъ ею спящихъ хозяевъ, чтобы навести на нихъ непробудной сонъ», ‘There is a belief that thieves provide themselves with a dead man’s hand and, when they come to their work, pass it round the sleeping householders, to bring on them a sleep without waking.’ So «мертвой рукой» is a real hand cut from a corpse, not the witch’s own. For the thieves it brings only deep sleep; here it kills. «всё одинъ голосъ»: всё here is ‘all the time, still’, and this time the print does set the dots. Of the runt himself nothing is said; the tale leaves it there."),
 ],
 # 2
 [
  ("Поутру бѣлая",
   "In-the-morning the white little-duck calls the little-children; the little-children do-not come.",
   "In the morning the little white duck calls her children; the children do not come.",
   "«дѣтокъ … дѣтки»: the same word ends one clause and opens the next. «не йдутъ»: йдутъ is идутъ ‘they come’, shortened after the vowel of не."),
  ("Зачуяло ея",
   "Sensed her heart, started-up she and flew to the princely courtyard.",
   "Her heart felt it; she started up and flew to the prince’s courtyard.",
   "«Зачуяло … сердце»: the heart sensed it before she knew. чуять is the verb of the witch’s чутьё, the scent by which she knew the children. The verb stands first in each clause, the order of a teller in haste."),
  ("На княжьемъ",
   "In the princely courtyard, white like little-kerchiefs, cold like little-layers, lay the little-brothers side-by-side.",
   "In the prince’s courtyard, white as kerchiefs, cold as slabs, lay the little brothers side by side.",
   "«бѣлы», «холодны» are short-form adjectives, plural, telling in what state the brothers lay. «пласточки» is a rare word: it looks like a diminutive from пластъ ‘a layer, a flat slab’ (compare лежать пластомъ ‘to lie flat, without moving’), and so it is taken here; what exactly the teller saw is uncertain. «братцы» are ‘little brothers’, «рядушкомъ» a tender form of рядомъ ‘side by side’."),
  ("Кинулась она",
   "Rushed she to them, threw-herself, the little-wings spread, the little-children clasped and with-a-motherly voice began-to-wail:",
   "She rushed to them, flung herself down, spread her wings, gathered her children in, and in a mother’s voice she began to wail:",
   "«обхватила» ‘clasped round’, as arms do. «материнскимъ голосомъ»: the body is a duck’s, the voice a woman’s. «завопила»: вопить was the village word for lamenting aloud over the dead, in half-sung verse; за- is ‘began to’."),
 ],
 # 3
 [
  (None,
   LAMENT_L + "I by-want you nursed-up,\nI by-the-tear you gave-to-drink,\nThe dark night did-not sleep-out,\nThe sweet morsel did-not eat-up!",
   LAMENT_I + "In want I reared you,\nOn tears I nursed you,\nDark night I never slept through,\nSweet morsel I never finished!",
   "«Кря» is the Russian duck’s ‘quack’. «голубяточки» is a doubled diminutive of голубята ‘young doves’, an endearment. The verse has no rhyme scheme but matched endings: выхаживала ‘nursed, brought through’, выпаивала ‘reared by giving to drink’, with вы- ‘through to the end’. «нуждой», «слезой» are instrumentals, ‘with want’, ‘with a tear’. «Темну», «Сладокъ» are short-form adjectives before their nouns, for тёмную, сладкій: the language of songs. «не досыпала», «не доѣдала»: до- is ‘to the finish’; the two together are still said of a parent who goes without. The print marks the stress on ѣ, доѣ́дала (today доеда́ла), which gives the line the falling close of folk verse."),
 ],
 # 4
 [
  ("«Жена,",
   "“Wife, dost-thou-hear a thing-that-never-was? the duck is-lamenting-in-words.”",
   "“Wife, do you hear this unheard-of thing? The duck is speaking a lament.”",
   "The prince, to the witch. «небывалое» is ‘what has never been’, a neuter adjective used as a noun. «приговаривать» is to say words over something while doing it, in tales often in a set or sung form."),
  ("— Это тебѣ",
   "— This to-thee so seems! order the duck from the courtyard to-drive-away!",
   "“You’re only imagining it! Have that duck driven out of the yard!”",
   "«тебѣ чудится»: the thing ‘appears’ to a person in the dative; the verb belongs with чудо ‘a wonder’. The witch says ‘thou’ to her husband, but «велите» is plural: the order is probably meant for the servants (‘tell them to drive the duck off’)."),
  ("— Её прогонятъ",
   "— Her they-will-drive-away, she will-fly-round and again to the little-children:",
   "They drive her away, she flies round and is back with her children:",
   "The dash here does not open a speech; it brings back the teller. «прогонятъ … облетитъ» are perfective futures for a thing that happens again and again: ‘as often as they drive her off, she circles round’. «Её» is one of the few words this print gives with ё."),
 ],
 # 5
 [
  (None,
   LAMENT_L + "Destroyed you the witch old,\nThe witch old, the snake fierce,\nThe snake fierce, under-the-log;\nTook-away from you the father own,\nThe father own — my husband,\nDrowned us in the swift little-river,\nTurned us into white little-ducks,\nAnd herself lives — gives-herself-airs!",
   LAMENT_I + "The old witch has been your ruin,\nThe old witch, the cruel snake,\nThe cruel snake from under the log;\nShe took your own father from you,\nYour own father, my husband,\nShe drowned us in the swift stream,\nShe turned us into white ducks,\nAnd she herself lives on in state!",
   "The lament moves by links: the end of one line opens the next (вѣдьма старая → Вѣдьма старая, змѣя лютая → Змѣя лютая). The adjective stands after its noun throughout, as songs like it. «подколодная» ‘from under the колода’, a fallen log, is the snake’s fixed epithet, still said of a treacherous person: змея подколодная. «отца роднаго» (modern родного) is ‘your own, by blood’; with отнять ‘take away’ the loser stands after у: «у васъ» ‘from you’. «Погубила» is ‘brought to ruin, was the death of’. «величается» from величать ‘to honour, to extol’: she lets herself be called great. The duck now names the witch, the husband and the crime, within the prince’s hearing."),
 ],
 # 6
 [
  ("«Эге!»",
   "“Ege!” thought the prince and shouted: “catch for-me the white little-duck!”",
   "“Oho!” thought the prince, and he shouted, “Catch me that little white duck!”",
   "«Эге!» is the sound of a man to whom something has just become clear. «мнѣ» ‘for me’, dative."),
  ("Бросились всѣ,",
   "Rushed all, and the white little-duck flies and to-nobody gives-herself; ran-out the prince himself, she to him onto the arms fell.",
   "They all rushed after her, but the little white duck flies about and lets no one take her; the prince himself ran out, and she dropped into his arms.",
   "«дается» (modern даётся): ‘gives herself’, that is ‘lets herself be caught’. «къ нему на руки» ‘to him, onto his arms’; рука is both hand and arm. «пала» is the bare, elevated ‘fell’, where ordinary speech has упала."),
  ("Взялъ онъ",
   "Took he her by the little-wing and says: “stand, white birch, at me behind, and fair maiden in-front!”",
   "He took her by the wing and says: “White birch, stand behind me, and fair maiden, before me!”",
   "A disenchanting formula. стань (from стать) is both ‘stand’ and ‘become’; here it is ‘take your stand’. The enchanted shape, it seems, is parted from the woman and left behind him as a birch, while she herself comes forward; the tale does not explain it. «красная дѣвица»: красный here has its older sense ‘beautiful’, not ‘red’; the pair white birch, ‘red’ maiden is all fixed epithets. She is a wife and mother, but the formula says дѣвица ‘maiden’. «за крылушко»: за + accusative names the part one takes hold of."),
  ("Бѣлая береза",
   "The white birch stretched-up at him behind, and the fair maiden stood in-front, and in the fair maiden the prince recognised his young princess.",
   "A white birch shot up behind him, and a fair maiden stood before him, and in the fair maiden the prince knew his own young princess.",
   "береза is modern берёза. The words come true in the order they were spoken, as the witch’s did when she made the princess a duck. «узналъ» answers «не распозналъ» at his homecoming: now he knows her."),
  ("Тотчасъ поймали",
   "At-once they-caught a magpie, tied-on to-her two little-vials, ordered into one to-gather water life-giving, into the other speaking.",
   "At once they caught a magpie, tied two little vials to her, and told her to fill one with life-giving water and the other with speaking water.",
   "Tales more often pair ‘dead’ water, which heals the body, with ‘living’ water, which wakes it. Here there is «живящая», ‘that gives life’, and «говорящая», literally ‘speaking’, the water that gives back speech; the chattering magpie is a fitting messenger. Both are present active participles, here in the genitive with «воды» ‘some water’. пузырёкъ is a small bottle (literally ‘little bubble’)."),
  ("Сорока слетала,",
   "The magpie flew-there-and-back, brought some-water.",
   "The magpie flew there and back, and brought the water.",
   "«слетала» is perfective: with verbs of motion, съ- on this stem makes a single round trip, ‘went and came back’. «воды» is a partitive genitive, ‘some water’."),
  ("Сбрызнули дѣтокъ",
   "They-sprinkled the little-children with-life-giving water — they started-up, sprinkled with-speaking — they began-to-speak.",
   "They sprinkled the children with the life-giving water, and they stirred; they sprinkled them with the speaking water, and they spoke.",
   "The tale gives each step in the same few words. «встрепенулись» ‘gave a start, shook themselves’ is a verb for birds, and the very one used of their mother when her heart warned her. «заговорили»: за- once more is ‘began to’."),
  ("И стала",
   "And became at the prince a whole family, and began all to-live-and-live-on, good to-gain, bad to-forget.",
   "And so the prince had his family whole, and they all lived and prospered, gathering the good and forgetting the bad.",
   "«стала у князя …»: Russian says ‘there came to be at the prince’ for ‘the prince now had’. «цѣлая» is ‘whole’, complete and unharmed. «жить-поживать, добро наживать» is the standard happy ending: two verbs of living, then добро ‘good’, which is also ‘goods, property’. This teller adds a third member, «худо забывать» ‘to forget the bad’, and so draws out the other sense of добро."),
  ("А вѣдьму",
   "And the witch they-tied to a horse’s tail, scattered-in-pieces over the field: where was-torn-off a leg — there became an oven-poker, where an arm — there a rake, where the head — there a bush and a log;",
   "And the witch they tied to a horse’s tail and had her dragged to pieces over the open field: where a leg came off, there was a poker; where an arm, there a rake; where the head, there a bush and a log;",
   NOTE["А вѣдьму"] + " «размыкали» is the verb of the witch’s first speech, тоску размыкать ‘to scatter one’s grief’: now it is she who is scattered. To be torn apart behind a horse is a common end for a villain in these tales. Each part leaves a thing that it suggests: кочерга is the bent iron for raking out the stove, грабли the hay-rake (a noun with no singular), and колода the log of the lament’s «подколодная». «нога» is leg and foot, «рука» arm and hand."),
  ("налетѣли птицы",
   "flew-down the birds — the flesh pecked-up, rose the winds — the bones flung-about, and not remained from her of-a-trace, nor of-memory!",
   "the birds came flying and pecked up the flesh, the winds rose and flung the bones about, and there was left of her neither trace nor memory!",
   "Two matched halves, verb, subject, dash, object, verb: the prose is nearly verse again. «поднялися» has the full -ся after a vowel, where prose has поднялись. «не осталось … слѣда»: after a negated ‘remain’ what is missing goes into the genitive, and «памяти» is genitive too. «отъ ней» is an older variant of отъ нея ‘from her’."),
 ],
 # 7
 [
  (None,
   "(Written-down in Kursk province.)",
   "(Taken down in Kursk province.)",
   "The collector’s line, kept from Afanasyev’s print. «Записана» ‘written down’ is feminine because it agrees with an unspoken сказка ‘tale’. Kursk lies in the south of European Russia. The line does not say who took the tale down."),
 ],
]

sents = []
assert len(BLOCKS) == len(src["blocks"]), "blocks: %d in script, %d in source" % (len(BLOCKS), len(src["blocks"]))
for bi, (b, ents) in enumerate(zip(src["blocks"], BLOCKS)):
    text, pos = b["text"], [0]
    if ents[0][0] is not None:
        assert text.startswith(ents[0][0]), (bi, ents[0][0])
        for e in ents[1:]:
            k = text.find(" " + e[0], pos[-1] + 1)
            assert k > 0, "marker not found in block %d: %r" % (bi, e[0])
            pos.append(k + 1)
    else:
        assert len(ents) == 1
    cut = [text[p:q].rstrip(" ") if q else text[p:] for p, q in zip(pos, pos[1:] + [None])]
    assert " ".join(cut) == text, "block %d does not tile" % bi
    for t, (_, l, i, n) in zip(cut, ents):
        assert l and i and n and len(A.tokens(t)) < 60, t
        if b["kind"] == "verse":
            assert t.count("\n") == l.count("\n") == i.count("\n"), t
        sents.append({"t": t, "l": l, "i": i, "n": n})
for e in fixes:
    u = [s for s in sents if e["read"] in s["t"]]
    assert len(u) == 1 and u[0]["n"].startswith(e["note"]), e
notes = {f["word"]: [s for s in sents if f["word"] in A.tokens(s["t"])] for f in src["footnotes"]}
for f in src["footnotes"]:
    assert any("Afanasyev’s own footnote:" in s["n"] and f["text"].rstrip(".") in s["n"] for s in notes[f["word"]]), f

units = {
 "title": "Бѣлая уточка",
 "titleEn": "The White Duckling",
 "about": "Tale 46 of the fourth part of Afanasyev’s collection, under its printed title Бѣлая уточка, taken down in Kursk province. While her husband is away a young princess is coaxed into the water by a witch, turned into a white duck and robbed of her place; when the witch kills her children, she laments over them in the prince’s own courtyard, in verse and in a human voice. The 1860 spelling is kept exactly (ѣ, і, the final ъ); the ѣ→е button shows each word as Russian has been spelled since 1918.",
 "sayNames": [],
 "sentences": sents,
}
json.dump(units, open(os.path.join(HERE, "units.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(sents), "units")
