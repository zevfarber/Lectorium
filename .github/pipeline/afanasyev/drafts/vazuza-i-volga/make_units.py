#!/usr/bin/env python3
"""Writes units.json and novel-forms.json for vazuza-i-volga. Rerunnable: `t` is always cut from
afa_lib.emended(), never typed. Each entry = (start, l, i, n). `start` is only a marker: how the unit begins,
looked for from the previous cut on.
Usage: python3 make_units.py"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
import afa_lib as A

TID = "vazuza-i-volga"
ENTS = [
 ("Волга съ",
  "The Volga with the Vazuza long argued, who of them [was] cleverer, stronger and worthier of-greater honour.",
  "The Volga and the Vazuza quarrelled for a long while over which of them was the cleverer, the stronger, and the more deserving of greater honour.",
  "Two rivers, both of them ‘she’ in Russian. The Vazuza is a tributary of the upper Volga. «Волга съ Вазузой» ‘the Volga with the Vazuza’ is an ordinary way to say ‘the Volga and the Vazuza’, and the verb is plural. «кто изъ нихъ» ‘who of them’. умнѣе, сильнѣе, достойнѣе are comparatives in -ѣе, which never change their ending; достойный ‘worthy’ takes the genitive: «бо́льшаго почета» (modern бо́льшего почёта). The printer marks the stress to show бо́льшій ‘greater’, not большо́й ‘great’. Old spelling: the final ъ is silent, ѣ is read е; the ‘ѣ’ button shows the modern spelling."),
 ("Спорили-спорили",
  "Argued-argued, each other not out-argued, and resolved here on what matter.",
  "They argued and argued, and neither could out-argue the other, and so they settled on this.",
  "A doubled verb, спорили-спорили, is an action that goes on and on; you will meet it constantly. пере- in переспорить is ‘to get the better of someone’ by arguing. «другъ друга» ‘each other’: only the second word changes its case, here the accusative. «рѣшиться на» + accusative = ‘to make up one’s mind to’. «вотъ на какое дѣло» ‘on this, on what follows’: вотъ points ahead to the plan."),
 ("«Давай вмѣстѣ",
  "“Let’s together lie-down to-sleep, and who earlier will-get-up and sooner will-come to the Khvalynsk sea, that-one of us [is] both cleverer, and stronger, and of-honour worthier.”",
  "“Let’s lie down to sleep together, and whichever of us gets up first and comes sooner to the Khvalynsk Sea, she is the cleverer, and the stronger, and the more deserving of honour.”",
  "«Давай» ‘give!’ before a first person plural (ляжемъ) = ‘let’s’. The tale does not say which river speaks. «кто …, та …» ‘whoever …, that one’: кто takes a masculine verb in the past, but the answering та is feminine, for both rivers are ‘she’. Хвалынское море is the old Russian name of the Caspian, into which the Volga flows. встанетъ and придётъ are perfective futures, where English says ‘gets up’, ‘comes’. «и …, и …, и …» ‘both … and … and’. «почету» is again a genitive after достойнѣе, now with the ending -у, where the first sentence had почета."),
 ("Легла Волга",
  "Lay-down the Volga to-sleep, lay-down also the Vazuza.",
  "The Volga lay down to sleep, and the Vazuza lay down too.",
  "The verb comes first, twice, as often in told tales. The second и is ‘also’. легла is the past of лечь ‘to lie down’, the perfective whose future, ляжемъ, stood in the line before."),
 ("Да ночью",
  "But at-night got-up the Vazuza on-the-quiet, ran-away from the Volga, chose for-herself a road both straighter and nearer, and flowed-off.",
  "But in the night the Vazuza got up on the quiet, ran away from the Volga, chose herself a road that was straighter and shorter, and off she flowed.",
  "Да here is ‘but’. потихоньку ‘quietly, stealthily’ is a diminutive adverb from тихо. себѣ ‘for herself’. «прямѣе» and «ближе» are comparatives standing after their noun: ‘a road (that was) straighter and nearer’; a nearer road is a shorter one. потечь ‘to start flowing’: with по- the verb means setting off, as in пошла below. Elsewhere the two rivers run and walk like people; here the verb is a river’s own."),
 ("Проснувшись,",
  "Having-woken, the Volga went neither slowly, nor quickly, but as is-proper;",
  "When the Volga woke, she set out neither slowly nor fast, but just as one should;",
  "Проснувшись is a perfective adverbial participle, ‘having woken up’: the person who wakes is the subject of the main verb. тихо is usually ‘quietly’, but of movement ‘slowly’. «какъ слѣдуетъ» ‘as is fitting, properly’ is a set phrase."),
 ("въ Зубцовѣ",
  "in Zubtsov she-caught-up-with the Vazuza and so threateningly, that the Vazuza took-fright, called-herself the younger sister and asked the Volga to-take her to herself into [her] arms and to-carry-[her]-down into the Khvalynsk sea.",
  "at Zubtsov she caught up with the Vazuza, and so fearsomely that the Vazuza took fright, called herself the younger sister, and begged the Volga to take her into her arms and carry her to the Khvalynsk Sea.",
  "Zubtsov is a town of Tver province, at the place where the Vazuza flows into the Volga: the tale explains the map. «назвалась меньшою сестрою» ‘named herself (as) the younger sister’: the instrumental says what she called herself; меньшой is a folk word for ‘younger’, and -ою is the older full ending (now -ой). By this she gives up her claim to be the first. «на руки» ‘onto the arms’, accusative, as one picks up a child. снести ‘to carry down, carry off to a place’."),
 ("А все-таки",
  "But all-the-same the Vazuza in-spring earlier wakes-up and rouses the Volga from winter sleep.",
  "And yet in springtime it is the Vazuza who wakes earlier, and who rouses the Volga from her winter sleep.",
  "The verbs are now imperfective presents: this happens every year. просыпаться is ‘to wake up’ oneself, будить is ‘to wake’ someone else. The tale does not say what the winter sleep is; most likely it is the ice, and the Vazuza’s breaks up earlier in spring than the Volga’s. все-таки is modern всё-таки ‘all the same’. «весною», instrumental of весна, = ‘in spring’. «зимняго» is modern зимнего; сна is the genitive of сонъ ‘sleep’, whose о drops out."),
 ("(Записана въ",
  "(Written-down in Tver province.)",
  "(Recorded in Tver province.)",
  "The collector’s line. «Записана» ‘recorded, written down’ is a short passive participle, feminine because it agrees with сказка ‘tale’, understood. Tver province lay on the upper Volga, north-west of Moscow, and is the country of these two rivers. No collector is named. In губерніи the letter і is read и."),
]
ABOUT = ("Tale 40 of the fourth part of Afanasyev’s collection, recorded in Tver province on the upper Volga. "
 "Two rivers, the Volga and her tributary the Vazuza, dispute which is the greater, and agree on a race to the Caspian Sea. "
 "The 1860 spelling is kept exactly (ѣ, і, the final ъ); the ѣ→е button shows each word as Russian has been spelled since 1918.")

src, fixes = A.emended(TID)
units, e = [], 0
for b in src["blocks"]:
    t, starts = b["text"], []
    pos = 0
    while e < len(ENTS) and t.find(ENTS[e][0], pos) >= 0:
        at = t.find(ENTS[e][0], pos)
        starts.append((at, ENTS[e])); pos = at + 1; e += 1
    assert starts and starts[0][0] == 0, t[:60]
    ends = [s[0] for s in starts[1:]] + [len(t)]
    for (a, x), z in zip(starts, ends):
        u = {"t": t[a:z].strip(), "l": x[1], "i": x[2]}
        if x[3]:
            u["n"] = x[3]
        units.append(u)
assert e == len(ENTS)
json.dump({"title": "Вазуза и Волга", "titleEn": "The Vazuza and the Volga", "about": ABOUT,
           "sayNames": ["Вазуза", "Вазузу", "Вазузой", "Зубцове", "Хвалынскому", "Хвалынское"], "sentences": units},
          open(os.path.join(HERE, "units.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
g = json.load(open(os.path.join(A.ROOT, "afanasyev-glossary.json"), encoding="utf-8"))["glossary"]
new = {}
for n, u in enumerate(units, 1):
    for x in A.tokens(u["t"]):
        k = A.word_key(x)
        if k not in g and n not in new.setdefault(k, []):
            new[k].append(n)
json.dump(new, open(os.path.join(HERE, "novel-forms.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(units), "units,", len(new), "new forms")
