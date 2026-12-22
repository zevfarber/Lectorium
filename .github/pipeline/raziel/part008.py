# Sefer Raziel ha-Malakh, Amsterdam 1701, fol. 6a (scan p. 11) and the first line of fol. 6b (p. 12):
# a second set of season lists: the stars of the twelve signs, the moon's course, the names of the days of the
# week, the earth, the four winds with their princes, a rite with the winds' names, and the sea.
# t = the print, letter for letter (unpointed), with editor's punctuation; corrections listed in EMEND (none).
# v is built word for word from t (same method as part 7): ordinary words from WORDS (the editor's
# vocalization), magical names by the fixed rule NAME_V (a convention, not a reconstruction).
# Each unit: (t, v, tr, l, i, n, flags).
import re as _re
from part007 import NAME_V, WORDS as _W7

EMEND = []

WORDS = dict(_W7)
WORDS.update({
    "כוכבי": ("כּוֹכְבֵי", "kokhvei"), "לכל": ("לְכָל", "le-khol"), "האלה": ("הָאֵלֶּה", "ha-ele"), "כך": ("כָּךְ", "kakh"),
    "שמותן": ("שְׁמוֹתָן", "shmotan"), "בהלוכן": ("בְּהִלּוּכָן", "be-hilukhan"), "עם": ("עִם", "im"), "החמה": ("הַחַמָּה", "ha-chama"),
    "שסשת": ("מְשַׁמֶּשֶׁת", "meshameshet"), "כל": ("כָּל", "kol"), "מזל": ("מַזָּל", "mazal"), "ומזל": ("וּמַזָּל", "u-mazal"),
    "ימים": ("יָמִים", "yamim"), "והיא": ("וְהִיא", "ve-hi"), "תגמור": ("תִּגְמֹר", "tigmor"), "עד": ("עַד", "ad"),
    "י״ב": ("שְׁנֵים־עָשָׂר", "shneim-asar"), "חדש": ("חֹדֶשׁ", "chodesh"), "התקופות": ("הַתְּקוּפוֹת", "ha-tkufot"),
    "באחד": ("בָּאֶחָד", "ba-echad"), "ושר׳ה": ("וְשָׂרָהּ", "ve-sara"), "ושרה": ("וְשָׂרָהּ", "ve-sara"), "ושם": ("וְשֵׁם", "ve-shem"),
    "ביום": ("בְּיוֹם", "be-yom"), "וברביעית": ("וּבָרְבִיעִית", "u-va-revi'it"), "וזהרא": ("וְזִיהֲרָא", "ve-zihara"),
    "זיהרא": ("זִיהֲרָא", "zihara"), "זיהר": ("זִיהֲרָא", "zihara"), "משמשא": ("מְשַׁמְּשָׁא", "meshamsha"),
    "ונומרת": ("וְגָמְרַת", "ve-gamrat"), "לשלשים": ("לִשְׁלֹשִׁים", "li-shloshim"), "יום": ("יוֹם", "yom"),
    "תרין": ("תְּרֵין", "trein"), "ופלגא": ("וּפַלְגָּא", "u-falga"), "הימים": ("הַיָּמִים", "ha-yamim"), "בשבת": ("בַּשַּׁבָּת", "ba-shabbat"),
    "בשני": ("בַּשֵּׁנִי", "ba-sheni"), "בשלישי": ("בַּשְּׁלִישִׁי", "ba-shlishi"), "בשלישי׳": ("בַּשְּׁלִישִׁי", "ba-shlishi"),
    "ברביעי": ("בָּרְבִיעִי", "ba-revi'i"), "ובשני": ("וּבַשֵּׁנִי", "u-va-sheni"), "שני": ("שֵׁנִי", "sheni"), "שלישי": ("שְׁלִישִׁי", "shlishi"),
    "רביעי": ("רְבִיעִי", "revi'i"), "החמישי": ("הַחֲמִישִׁי", "ha-chamishi"), "ששי": ("שִׁשִּׁי", "shishi"),
    "פניו": ("פָּנָיו", "panav"), "לאור": ("לָאוֹר", "la-or"), "מישור": ("מִישׁוֹר", "mishor"), "אור": ("אוֹר", "Or"),
    "הארץ": ("הָאָרֶץ", "ha-arets"), "בתקופותיהן": ("בִּתְקוּפוֹתֵיהֶן", "bi-tkufoteihen"), "בתקופת": ("בִּתְקוּפָה", "bi-tkufa"),
    "יבשה": ("יַבָּשָׁה", "Yabasha"), "בג׳": ("בַּשְּׁלִישִׁית", "ba-shlishit"), "בד׳": ("בָּרְבִיעִית", "ba-revi'it"),
    "חבל": ("תֵּבֵל", "Tevel"), "הרום": ("הֲדוֹם", "Hadom"), "רוחות": ("רוּחוֹת", "ruchot"), "הרוח": ("הָרוּחַ", "ha-ruach"),
    "רוח": ("רוּחַ", "ruach"), "יה״ו": ("יָהוּ", "Yahu"), "אין": ("אֵין", "Ein"), "אחד": ("אֶחָד", "echad"),
    "מזרח": ("מִזְרָח", "mizrach"), "מערב": ("מַעֲרָב", "ma'arav"), "צפון": ("צָפוֹן", "tsafon"), "דרום": ("דָּרוֹם", "darom"),
    "גבריאל": ("גַּבְרִיאֵל", "Gavriel"), "רפאל": ("רְפָאֵל", "Refael"), "אוריאל": ("אוּרִיאֵל", "Uriel"), "אריאל": ("אֲרִיאֵל", "Ariel"),
    "ושרהין": ("וְשָׂרֵיהֶן", "ve-sareihen"), "ושריהון": ("וְשָׂרֵיהוֹן", "ve-sareihon"), "עזריאל": ("עַזְרִיאֵל", "Azriel"),
    "זבדיאל": ("זַבְדִּיאֵל", "Zavdiel"), "שמעיאל": ("שְׁמַעְיָאֵל", "Shemayael"), "יואל": ("יוֹאֵל", "Yoel"),
    "אמונים": ("אֱמוּנִים", "Emunim"), "המלאכים": ("הַמַּלְאָכִים", "ha-mal'akhim"), "העולם": ("הָעוֹלָם", "ha-olam"),
    "בתקופתיהון": ("בִּתְקוּפָתֵיהוֹן", "bi-tkufateihon"), "ארבע": ("אַרְבַּע", "arba"), "כפור": ("כְּפוֹר", "Kfor"),
    "מאזנים": ("מֹאזְנַיִם", "Moznayim"), "תנופות": ("תְּנוּפוֹת", "Tnufot"),
    "אם": ("אִם", "im"), "ואם": ("וְאִם", "ve-im"), "בקשת": ("בִּקַּשְׁתָּ", "bikashta"), "שיטלטל": ("שֶׁיִּטַּלְטֵל", "she-yitaltel"),
    "אדם": ("אָדָם", "adam"), "ממקומו": ("מִמְּקוֹמוֹ", "mi-mekomo"), "או": ("אוֹ", "o"), "להשיב": ("לְהָשִׁיב", "lehashiv"),
    "עבד": ("עֶבֶד", "eved"), "שברח": ("שֶׁבָּרַח", "she-barach"), "להפריד": ("לְהַפְרִיד", "lehafrid"), "רעיונו": ("רַעְיוֹנוֹ", "ra'yono"),
    "של": ("שֶׁל", "shel"), "חבירך": ("חֲבֵרְךָ", "chaverkha"), "אויבך": ("אוֹיִבְךָ", "oyivkha"), "ויהיה": ("וְיִהְיֶה", "ve-yihye"),
    "לארבע": ("לְאַרְבַּע", "le-arba"), "בלא": ("בְּלֹא", "be-lo"), "רצונו": ("רְצוֹנוֹ", "retsono"), "גולה": ("גּוֹלֶה", "gole"),
    "בעולם": ("בָּעוֹלָם", "ba-olam"), "דבר": ("דַּבֵּר", "daber"), "ורוח": ("וְרוּחַ", "ve-ruach"), "במקומו": ("בִּמְקוֹמוֹ", "bi-mkomo"),
    "ותקבלנו": ("וּתְקַבְּלֶנּוּ", "u-tkablenu"), "מידך": ("מִיָּדְךָ", "mi-yadkha"), "ויעשו": ("וְיַעֲשׂוּ", "ve-ya'asu"),
    "חפצך": ("חֶפְצְךָ", "cheftsekha"), "ותצלח": ("וְתִצְלַח", "ve-titslach"), "מעשיך": ("מַעֲשֶׂיךָ", "ma'asekha"),
    "אכל": ("אֱכֹל", "ekhol"), "בטהרה": ("בְּטָהֳרָה", "be-tohora"), "הים": ("הַיָּם", "ha-yam"),
    "להשליך": ("לְהַשְׁלִיךְ", "lehashlikh"), "לתוך": ("לְתוֹךְ", "le-tokh"), "ולעשות": ("וְלַעֲשׂוֹת", "ve-la'asot"),
    "בתוך": ("בְּתוֹךְ", "be-tokh"), "כתוב": ("כְּתֹב", "ktov"), "ותן": ("וְתֵן", "ve-ten"), "בשמו": ("בִּשְׁמוֹ", "bi-shmo"),
    "והוא": ("וְהוּא", "ve-hu"), "מקבל": ("מְקַבֵּל", "mekabel"), "מתוך": ("מִתּוֹךְ", "mi-tokh"), "ידך": ("יָדְךָ", "yadkha"),
    "ואתה": ("וְאַתָּה", "ve-ata"), "תעשה": ("תַּעֲשֶׂה", "ta'ase"), "ותצליח": ("וְתַצְלִיחַ", "ve-tatsliach"),
    "ודבר": ("וְדָבָר", "ve-davar"), "ועשה": ("וַעֲשֵׂה", "va-ase"), "ובקדושה": ("וּבִקְדֻשָּׁה", "u-vi-kdusha"),
    "דבר_": ("דָּבָר", "davar"), "אריה": ("אַרְיֵה", "Arye"), "וקשת": ("וְקֶשֶׁת", "ve-Keshet"),
    "הו״ה": ("הוֹהָה", "Hoha"),
})
# "דבר" is 'speak' (imperative) in the wind rite but 'thing' elsewhere; per-unit overrides below.
NAMEY = {"גברי׳אל", "גבריאל", "רפאל", "אוריאל", "אריאל", "עזריאל", "זבדיאל", "שמעיאל", "יואל", "יה״ו", "מיכ׳אל"}


def _tok(x):
    return WORDS[x] if x in WORDS else NAME_V(x)


def build(t, ov=None):
    ov = ov or {}
    ms = list(_re.finditer(r"[א-ת׳״]+", t))
    toks = [m.group() for m in ms]
    vt = [ov.get(j, _tok(x)) for j, x in enumerate(toks)]
    out = []
    for j, m in enumerate(ms):
        end = ms[j + 1].start() if j + 1 < len(ms) else len(t)
        p = _re.sub(r"[^,.;:]", "", t[m.end():end])[:1]
        out.append(vt[j][1] + p)
    tr = " ".join(out)
    names = [x for x in toks if x not in WORDS] + [x for x in toks if x in NAMEY]
    return " ".join(x[0] for x in vt), tr[0].upper() + tr[1:], sorted(set(names))


THERE = ("שָׁם", "sham")
THING = WORDS["דבר_"]
OV = {}  # unit number -> {token index: (v, tr)}

CAP = " as printed (Amsterdam 1701): the names are read from worn type, so check them here"
FIG = {
    1: [{"f": "p11a.png", "w": 1200, "h": 127, "cap": "The stars of the signs" + CAP}],
    4: [{"f": "p11b.png", "w": 1200, "h": 87, "cap": "These lines" + CAP}],
    5: [{"f": "p11c.png", "w": 1200, "h": 235, "cap": "The signs in each season" + CAP}],
    9: [{"f": "p11d.png", "w": 1200, "h": 183, "cap": "The days of the week" + CAP}],
    15: [{"f": "p11e.png", "w": 1200, "h": 85, "cap": "The earth and the winds" + CAP}],
    17: [{"f": "p11f.png", "w": 1200, "h": 171, "cap": "The four winds" + CAP}],
    21: [{"f": "p11g.png", "w": 1200, "h": 148, "cap": "The four winds again" + CAP}],
    25: [{"f": "p11h.png", "w": 1200, "h": 93, "cap": "The rite of the winds" + CAP}],
    27: [{"f": "p11i.png", "w": 1200, "h": 138, "cap": "The sea" + CAP}],
    29: [{"f": "p12a.png", "w": 1200, "h": 29, "cap": "The first line of fol. 6b" + CAP}],
}

S = [
# (t, l, i, n, p)
("ואלה שמות כוכבי המזלות לכל תקופה ותקופה: בתקופה אחת שם טלה שעט׳ן, שור דבח׳ן, תאומים שנר׳סי:",
 "And these [are] the names of the stars of the signs for every season and season: in the first season the name of the Ram [is] Shaatan, the Bull Davachan, the Twins Shanarasi.",
 "These are the names of the stars of the signs, season by season. In the first season the Ram is called Shaatan, the Bull Davachan, and the Twins Shanarasi.",
 "A second set of lists, like those of fol. 5a–5b, now for the stars of the twelve signs, three signs to a season, in the order of the year from Aries (spring). As before, the names are read from worn type and their vowels follow a fixed rule (a vowel letter read as o or i, a elsewhere): they are not a reconstruction. The colon is the print's.", True),
("בתקופה שנית סרטן קהדר, אריה שהגום, בתולה יהידיה; בתקופה שלישית מאזנים תשגב״ון, עקרב ביתר׳ון, קשת אכט׳ן; בתקופה רביעית גדי שגרלוי, דלי אכתר׳אל, דגים קהמ׳רא.",
 "In the second season the Crab Kahadar, the Lion Shahagom, the Virgin Yahidia; in the third season the Scales Tashagavon, the Scorpion Bitaron, the Bow Akhatan; in the fourth season the Kid Shagaraloy, the Bucket Akhatarael, the Fish Kahamara.",
 "In the second season Cancer is Kahadar, Leo Shahagom, Virgo Yahidia; in the third, Libra is Tashagavon, Scorpio Bitaron, Sagittarius Akhatan; in the fourth, Capricorn is Shagaraloy, Aquarius Akhatarael, Pisces Kahamara.",
 "The signs have their Hebrew names: the Crab (Cancer), the Lion, the Virgin, the Scales (Libra), the Scorpion, the Bow (Sagittarius), the Kid (Capricorn), the Bucket (Aquarius), the Fish. The word בתקופה stands in the margin as the paragraph's first word. קהד׳ר for Cancer is also its name in fol. 5a.", True),
("המזלות האלה כך שמותן בהלוכן עם החמה, שם שסשת עם כל המזלות, לכל מזל ומזל שלשה ימים, והיא תגמור כל המזלות עד י״ב חדש:",
 "These signs, so [are] their names in their going with the sun; there it serves with all the signs, for each sign and sign three days, and it completes all the signs by twelve months.",
 "These are the names of the signs as they move with the sun. It serves with every sign in turn, three days to each, and completes them all in twelve months.",
 "שסשת is printed so and read as משמשת, 'serves' (mem and samekh look alike in this type). 'Three days' to each sign does not fit a year of twelve months, where the sun stays about thirty days in each; the next paragraph gives the moon thirty days for all twelve signs, so שלשה, 'three', may be a slip for שלשים, 'thirty'. The text is kept as printed. י״ב is the letter-numeral 12, read 'twelve'.", False),
("ואלה שמות התקופות הילתתא באחד: שעט״ן תרז׳ין שגר׳מי, ושר׳ה גברי׳אל, ושם לבנה לברנית׳; בשנייה ישיש׳ה אברדה׳ון ושהק׳נך, ושרה כא׳ל מנ׳אל, ושם זיהר סלת׳לב ביום ב׳ית רות״ף; בשלישית פלאים כתרני׳אל, ושרה יש גרון רנני׳אל שרון דני״אל שחריף:",
 "And these [are] the names of the seasons, the three(?), in the first: Shaatan Tarazin Shagarami, and its prince Gabriel, and the name of the moon Lavaranit; in the second Yashisha, Avaradahon and Shahakanakh, and its prince Kael Manael, and the name of the moon Salatalav on the day Bit Rotaf; in the third Palaim Kataraniel, and its prince Yash Garon Rananiel Sharon Daniel Shachrif.",
 "These are the names of the seasons. In the first: Shaatan, Tarazin, Shagarami; its prince is Gabriel, and the moon is called Lavaranit. In the second: Yashisha, Avaradahon and Shahakanakh; its prince is Kael Manael, and the moon is called Salatalav, on the day Bit Rotaf. In the third: Palaim, Kataraniel; its prince is Yash Garon Rananiel Sharon Daniel Shachrif.",
 "A short and confused paragraph. הילתתא is unclear: perhaps a garbled Aramaic תלתא, 'three', since only three seasons follow and the fourth is missing. Where one name ends and the next begins is often a guess, and 'on the day Bit Rotaf' may be a name too. זיהר (Aramaic זיהרא) is the moon, as in fol. 5a. The colon is the print's.", True),
("ואלה שמות כוכבי המזלות לכל תקופה: טלה זרם, שור דב׳רון, תאומים שגרון, סרטן מסרח׳ים, אריה לצונכר, בתולה ענ׳ן קנ׳ך, מאזנים צדקי׳אל, עקרב חרפ׳ית, קשת צוק׳ר, גדי משגרים, דל׳י מז״נ״ים, דגים שעפנן;",
 "And these [are] the names of the stars of the signs for every season: the Ram Zaram, the Bull Davaron, the Twins Shagaron, the Crab Masarachim, the Lion Latsonakhar, the Virgin Anan Kanakh, the Scales Tsadkiel, the Scorpion Charafit, the Bow Tsokar, the Kid Mashagarim, the Bucket Mazanim, the Fish Shaafanan;",
 "These are the names of the stars of the signs in each season. In the first: Aries Zaram, Taurus Davaron, Gemini Shagaron, Cancer Masarachim, Leo Latsonakhar, Virgo Anan Kanakh, Libra Tsadkiel, Scorpio Charafit, Sagittarius Tsokar, Capricorn Mashagarim, Aquarius Mazanim, Pisces Shaafanan;",
 "A third list, now with a name for every sign in every season (here the first). The Scales' name is Tsadkiel, 'God is my righteousness', fitting the sign of the balance.", True),
("בשנייה טלה בהמי, שור סזכרין, תאומים ביהדר׳ון, סרט׳ן קהד׳ר, אריה שג׳הר, בתולה יה ריח, מאזנים שקת׳ין, עקרב נדבר, קשת רבר׳ון, גדי ישיש״ה, דל׳י אכרד׳ון, דגים אניס׳ן;",
 "in the second, the Ram Bahami, the Bull Sazakharin, the Twins Bihadaron, the Crab Kahadar, the Lion Shagahar, the Virgin Ya Rich, the Scales Shakatin, the Scorpion Nadavar, the Bow Ravaron, the Kid Yashisha, the Bucket Akharadon, the Fish Anisan;",
 "in the second: Aries Bahami, Taurus Sazakharin, Gemini Bihadaron, Cancer Kahadar, Leo Shagahar, Virgo Ya Rich, Libra Shakatin, Scorpio Nadavar, Sagittarius Ravaron, Capricorn Yashisha, Aquarius Akharadon, Pisces Anisan;",
 "בהמי for the Ram recalls בהמות, Behemoth, its name in fol. 5b. Some names come back from the lists above (קהד׳ר, ישיש״ה).", False),
("בשלישית טלה בלונה, שור תדרנ׳אל, תאומים ילב׳ך, סרטן כרסיון, אריה עוקר, בתולה סנרתי, מאזנים תשגבון, עקרב כותכן, קשת אבנור, גדי שביבין, דלי מספר, דגים סחרר;",
 "in the third, the Ram Balona, the Bull Tadaranael, the Twins Yalavakh, the Crab Karasiyon, the Lion Okar, the Virgin Sanarati, the Scales Tashagavon, the Scorpion Kotakhan, the Bow Avanor, the Kid Shavivin, the Bucket Masafar, the Fish Sacharar;",
 "in the third: Aries Balona, Taurus Tadaranael, Gemini Yalavakh, Cancer Karasiyon, Leo Okar, Virgo Sanarati, Libra Tashagavon, Scorpio Kotakhan, Sagittarius Avanor, Capricorn Shavivin, Aquarius Masafar, Pisces Sacharar;",
 "Some names look like Hebrew words (עוקר 'uprooter', מספר 'number', שביבין 'sparks'), but read as names they get the rule's vowels like the rest.", False),
("וברביעית טלה שור קנוש אמינא, תאומים אשגרין, סרטן מהיכטן, אריה איתכין, בתולה שגחון, מאזנים שמקן, עקרב בחור בשר, וקשת שיפנא, גדי שגרלוי, דלי ענתר׳א, דגים קהמהנגו; וזהרא משמשא עם כל מזל ומזל, ונומרת כל המזלות לשלשים יום, זיהרא תרין ופלגא:",
 "and in the fourth, the Ram... the Bull Kanosh Amina, the Twins Ashagarin, the Crab Mahikhatan, the Lion Itakhin, the Virgin Shagachon, the Scales Shamakan, the Scorpion Bachor Bashar, and the Bow Shifana, the Kid Shagaraloy, the Bucket Anatara, the Fish Kahamhanago. And the moon serves with each sign and sign, and completes all the signs in thirty days; the moon, two and a half.",
 "In the fourth: Aries (no name given), Taurus Kanosh Amina, Gemini Ashagarin, Cancer Mahikhatan, Leo Itakhin, Virgo Shagachon, Libra Shamakan, Scorpio Bachor Bashar, Sagittarius Shifana, Capricorn Shagaraloy, Aquarius Anatara, Pisces Kahamhanago. And the moon serves with each sign in turn and completes them all in thirty days, two and a half days to a sign.",
 "The Ram's name in the fourth season is missing; שור may follow straight after טלה by a slip. The last clause is Aramaic: זיהרא is the moon (as in fol. 5a), and ונומרת is read וגמרת, 'and completes' (nun for gimel). The figures are right: the moon passes through all twelve signs in about a month, some two and a half days in each. The colon is the print's.", False),
("ואלה שמות הימים: בתקופה ראשונה שם אחד בשבת פיגנותן, בשני סכ״ין, בשלישי כופחנין, ברביעית מאכל חד;",
 "And these [are] the names of the days: in the first season the name of the first [day] in the week [is] Piganotan; in the second, Sakhin; in the third, Kofachanin; in the fourth, Maakhal Chad;",
 "These are the names of the days of the week. Sunday is called Piganotan in the first season, Sakhin in the second, Kofachanin in the third, and Maakhal Chad in the fourth;",
 "אחד בשבת, 'one in the week', is the Hebrew name of Sunday; the days are counted from the Sabbath. Six days are given, Sunday to Friday; the Sabbath has no list. מאכל חד may be one name printed as two words.", True),
("בתקופה אחת שם שני בשבת חעשר, בשני מנחתור, בשלישי קלנהרן, ברביעית שנר״ין;",
 "in the first season the name of the second [day] in the week [is] Chaashar; in the second, Manachator; in the third, Kalanaharan; in the fourth, Shanarin;",
 "Monday is called Chaashar in the first season, Manachator in the second, Kalanaharan in the third, and Shanarin in the fourth;",
 "In fol. 5a Monday of the fourth season is called שגר״ין; here שנר״ין, with nun for gimel.", False),
("בתקופה אחת שם שלישי בשבת שריאחץ, בשני קהברתד׳ן, בשלישי פור״ן, ברביעית רגלומות:",
 "in the first season the name of the third [day] in the week [is] Shariachats; in the second, Kahavaratadan; in the third, Poran; in the fourth, Ragalomot.",
 "Tuesday is called Shariachats in the first season, Kahavaratadan in the second, Poran in the third, and Ragalomot in the fourth.",
 None, False),
("בתקופה אחת שם רביעי בשבת פניו לאור, בשני מישור, בשלישי דגים, ברביעי בתקרא;",
 "In the first season the name of the fourth [day] in the week [is] 'His Face to the Light'; in the second, 'Plain'; in the third, 'Fish'; in the fourth, Batakara;",
 "Wednesday is called 'His Face to the Light' in the first season, 'Level Ground' in the second, 'Fish' in the third, and Batakara in the fourth;",
 "Three of Wednesday's names are ordinary Hebrew words, so they are read and translated as words. Wednesday is the day the lights were made (Gen 1:14–19). The margin word בתקופה is the paragraph's first word.", True),
("בתקופה אחת שם יום החמישי בשבת כרמנור, בשני אורברין, בג׳ קופתם, ברביעי באריב׳רתו;",
 "in the first season the name of the fifth day in the week [is] Karamanor; in the second, Oravarin; in the 3rd, Kofatam; in the fourth, Baarivarato;",
 "Thursday is called Karamanor in the first season, Oravarin in the second, Kofatam in the third, and Baarivarato in the fourth;",
 "בג׳ is 'in the 3rd', with the letter-numeral ג׳; it is read 'in the third'.", False),
("בתקופה אחת שם יום ששי בשבת קלעזראן, בשנית דרמתוך, בג׳ אכתנור, ברביעית אריה:",
 "in the first season the name of the sixth day in the week [is] Kalaazaraan; in the second, Daramatokh; in the 3rd, Akhatanor; in the fourth, Arye.",
 "Friday is called Kalaazaraan in the first season, Daramatokh in the second, Akhatanor in the third, and Arye ('Lion') in the fourth.",
 None, False),
("ואלה שמות הארץ בתקופותיהן: בתקופה אחת שם הארץ מסג״ין, בשנית יבשה, בג׳ חבל, בד׳ הו״ה הרום:",
 "And these [are] the names of the earth in their seasons: in the first season the name of the earth [is] Masgin; in the second, Dry Land; in the 3rd, World; in the 4th, Hoha Footstool.",
 "These are the names of the earth in the seasons: Masgin in the first, Dry Land in the second, World in the third, and Hoha Footstool in the fourth.",
 "The same list as in fol. 5a, where the first name is ממ״מן. As there, חבל is read as תבל, 'world', and הרום as הדום, 'footstool' (Isa 66:1). הו״ה before it is unclear (fol. 5a has ה״ד there). בג׳ and בד׳ are 'in the 3rd' and 'in the 4th', with letter-numerals.", True),
("ואלה שמות רוחות הארץ בתקופותיהן: בתקופה אחת שם הרוח מחמ״ד ל״ו, ושרה יה״ו יה״ו אין; בשנית כל אחד, ושרה יהמלי״ה מאות; ברביעית אור בדך יבאובאות:",
 "And these [are] the names of the winds of the earth in their seasons: in the first season the name of the wind [is] Machamad Lo, and its prince Yahu Yahu Ein; in the second, Kol Echad, and its prince Yahamalia Maot; in the fourth, Or Badakh Yavaovaot.",
 "These are the names of the winds of the earth in the seasons. In the first the wind is called Machamad Lo, and its prince is Yahu Yahu Ein; in the second, Kol Echad, with the prince Yahamalia Maot; in the fourth, Or Badakh Yavaovaot.",
 "A confused paragraph: the third season is missing, and the words אין, כל אחד ('there is not', 'every one') and מאות ('hundreds') look like ordinary words but stand where names should be, so they are taken as names. יה״ו, Yahu, is a short form of the divine name, found in names like Yirmeyahu.", True),
("ואלה שמות רוחות הארץ: בתקופה אחת שם רוח מזרח אסבר״ון, ושרה אכבר״ון גבריאל רפאל אוריאל; בשלישית אריאל, ושרה גבריאל; ברביעית כידה׳ון, ושרה גבריאל רפאל אוריאל;",
 "And these [are] the names of the winds of the earth: in the first season the name of the east wind [is] Asavaron, and its prince Akhavaron, Gabriel, Raphael, Uriel; in the third, Ariel, and its prince Gabriel; in the fourth, Kidahon, and its prince Gabriel, Raphael, Uriel;",
 "These are the names of the winds of the earth. In the first season the east wind is called Asavaron, and its princes are Akhavaron, Gabriel, Raphael and Uriel; in the third it is Ariel, with Gabriel as prince; in the fourth Kidahon, with Gabriel, Raphael and Uriel;",
 "Gabriel, Raphael and Uriel are three of the four archangels who stand around God's throne (with Michael). The second season is missing.", True),
("בתקופה ראשונה שם רוח מערב קהלור׳ך, בשני סימ׳פו, בשלישי׳ סחמו׳ר, ברביעית ספניה, ושרהין דריאל יואל כמ״ל:",
 "in the first season the name of the west wind [is] Kahalorakh; in the second, Simafo; in the third, Sachamor; in the fourth, Safania; and their princes Dariel, Yoel, Kamal.",
 "The west wind is called Kahalorakh in the first season, Simafo in the second, Sachamor in the third, and Safania in the fourth; its princes are Dariel, Yoel and Kamal.",
 "The colon is the print's.", False),
("בתקופה ראשונה שם רוח צפון אמונים, בשני דסלני, בשלישי ארה׳יה, ברביעית ספניאל, ושריהון עזריאל זבדיאל שמעיאל;",
 "In the first season the name of the north wind [is] Emunim; in the second, Dasalani; in the third, Arahiya; in the fourth, Safaniel; and their princes Azriel, Zavdiel, Shemayael;",
 "The north wind is called Emunim in the first season, Dasalani in the second, Arahiya in the third, and Safaniel in the fourth; its princes are Azriel, Zavdiel and Shemayael;",
 "אמונים, 'faithfulness', is a Hebrew word used here as a name. ושריהון, 'and their princes', is Aramaic. The margin word בתקופה is the paragraph's first word.", True),
("בתקופה ראשונה שם רוח דרום מפני ששר, בשנית באלתין, בשלישית אפוס״ין, ברביעית יהלרר׳ך, ושריהון כוכבי״אל שרי״אל מיכ׳אל:",
 "in the first season the name of the south wind [is] Mafani Shashar; in the second, Baalatin; in the third, Afosin; in the fourth, Yahalararakh; and their princes Kokhaviel, Shariel, Michael.",
 "The south wind is called Mafani Shashar in the first season, Baalatin in the second, Afosin in the third, and Yahalararakh in the fourth; its princes are Kokhaviel, Shariel and Michael.",
 "The same three princes of the south wind (כוכבי״אל שרי״אל מיכ״אל) are named in fol. 5a, in the rite for the fourth season.", False),
("ואלה שמות המלאכים לכל תקופה ותקופה, אלה שמות ארבע רוחות העולם בתקופתיהון: בתקופה ראשונה שם רוח מזרח אכברון, בשנית קהרו״ך, בשלישית אכר״ית, ברביעית בריכות:",
 "And these [are] the names of the angels for every season and season; these [are] the names of the four winds of the world in their seasons: in the first season the name of the east wind [is] Akhavaron; in the second, Kaharokh; in the third, Akharit; in the fourth, Barikhot.",
 "These are the names of the angels for each season, the names of the four winds of the world in their seasons. The east wind is called Akhavaron in the first season, Kaharokh in the second, Akharit in the third, and Barikhot in the fourth.",
 "A third list of the winds, one wind to a paragraph. בתקופתיהון is Aramaic, 'in their seasons'.", True),
("ואלה שמות רוח צפון: בתקופה אחת שם רוח צפון אסותה, בשנית אכרי״ך, בשלישית גוהו פר׳, בד׳ כפור:",
 "And these [are] the names of the north wind: in the first season the name of the north wind [is] Asota; in the second, Akharikh; in the third, Goho Par; in the 4th, Frost.",
 "These are the names of the north wind: Asota in the first season, Akharikh in the second, Goho Par in the third, and Frost in the fourth.",
 "כפור, 'frost', is a fitting name for the north wind in winter.", True),
("ואלה שמות רוח מערב: בתקופה אחת שם רוח מערב מאזנים, בשנית סיג״ור, בשלישית זרז״ור, ברביעית אור:",
 "And these [are] the names of the west wind: in the first season the name of the west wind [is] Scales; in the second, Sigor; in the third, Zarazor; in the fourth, Light.",
 "These are the names of the west wind: Scales in the first season, Sigor in the second, Zarazor in the third, and Light in the fourth.",
 "מאזנים, 'scales', the sign Libra, here stands as a wind's name.", True),
("ואלה שמות רוח דרום: בתקופה ראשונה שם רוח דרום כנש״ור, בשני פנכור, בשלישי תנופות, ברביעי תככ״ור:",
 "And these [are] the names of the south wind: in the first season the name of the south wind [is] Kanashor; in the second, Panakhor; in the third, Wavings; in the fourth, Takhakhor.",
 "These are the names of the south wind: Kanashor in the first season, Panakhor in the second, Wavings in the third, and Takhakhor in the fourth.",
 "תנופות, 'wavings', is the word for the waving of offerings in the Temple (Exod 29:24). The colon is the print's.", True),
("אם בקשת שיטלטל אדם ממקומו, או להשיב עבד שברח, או להפריד רעיונו של חבירך או של אויבך, ויהיה כוכב לארבע רוחות העולם בלא רצונו, ויהיה גולה בעולם בלא רצונו,",
 "If you have sought that a man be moved from his place, or to bring back a slave who fled, or to scatter the thoughts of your fellow or of your enemy, and he will be a star to the four winds of the world without his will, and he will be an exile in the world without his will,",
 "If you want to drive a man from his place, or bring back a runaway slave, or scatter the mind of your friend or your enemy, so that he wanders like a star to the four winds of the world against his will, an exile in the world against his will,",
 "A rite that uses the winds' names, and it is a harmful one: to drive a man from home or confuse his mind. The book is a manual of practical magic and gives such rites alongside protective ones. 'A star' may mean a wandering star, a planet, which moves among the fixed stars; the Hebrew says only כוכב.", True),
("דבר שמות של כל רוח ורוח במקומו, ותקבלנו מידך, ויעשו חפצך, ותצלח בכל מעשיך; בכל דבר אכל בטהרה:",
 "speak the names of each wind and wind in its place, and it will receive him from your hand, and they will do your desire, and you will prosper in all your deeds; in every thing eat in purity.",
 "say the names of each wind in its place, and it will take him from your hand; they will do what you want, and you will succeed in all you do. In everything, eat in purity.",
 "ותקבלנו, 'and it will receive him', most likely means the wind takes the man away; the sense is not certain. 'Eat in purity' means keeping the rules of ritual purity while doing the rite, as the book asks throughout.", False),
("ואלה שמות הים בארבע תקופות השנה: בתקופה ראשונה שם הים בלי״ד, בשנייה תהו״ם, בג׳ מרריא, בד׳ שב׳יל גד׳ר:",
 "And these [are] the names of the sea in the four seasons of the year: in the first season the name of the sea [is] Balid; in the second, Deep; in the 3rd, Marari; in the 4th, Shavil Gadar.",
 "These are the names of the sea in the four seasons of the year: Balid in the first, the Deep in the second, Marari in the third, and Shavil Gadar in the fourth.",
 "תהום, 'the deep', is the primeval ocean of Gen 1:2; here it is printed with the name mark, תהו״ם. בג׳ and בד׳ are 'in the 3rd' and 'in the 4th'.", True),
("ואלה שמות הים: בתקופה אחת ארג״ז, ושרה בתמי״אל; ובשני בהנפ״ל, ושרה פליפ״אל; בשלישי׳ פיכרפ״נון, ושרה תתדרלי״אל; ברביעית אפארט״ן, ושרה תרנגולי׳אל:",
 "And these [are] the names of the sea: in the first season Aragaz, and its prince Batamiel; and in the second, Bahanafal, and its prince Palifael; in the third, Pikharafanon, and its prince Tatadaraliel; in the fourth, Afaaratan, and its prince Taranagoliel.",
 "These are the names of the sea: Aragaz in the first season, with its prince Batamiel; Bahanafal in the second, with Palifael; Pikharafanon in the third, with Tatadaraliel; and Afaaratan in the fourth, with Taranagoliel.",
 "In fol. 5a the prince of the sea in the fourth season is תרדגולי״אל; here תרנגולי׳אל, with nun for dalet. The colon is the print's.", True),
("ואם בקשת להשליך דבר לתוך הים ולעשות דבר בתוך הים, כתוב שם הים בכל תקופה ותקופה, ותן לתוך הים בשמו, והוא מקבל מתוך ידך, ואתה תעשה ותצליח לכל דבר ודבר, ועשה בטהרה ובקדושה:",
 "And if you have sought to throw a thing into the sea and to do a thing in the sea, write the name of the sea in each season and season, and put [it] into the sea in its name, and it receives [it] from your hand, and you will do and prosper in every thing and thing; and do [it] in purity and in holiness.",
 "If you want to throw something into the sea or do something in the sea, write the sea's name for the season and put it into the sea in its name, and the sea will take it from your hand. You will do it and succeed in everything. Do it in purity and holiness.",
 "The paragraph runs onto the first line of fol. 6b (scan p. 12): its last words, from בשמו, are on the next page. The colon is the print's.", True),
]

# per-unit overrides: (unit, token index) for words whose sense differs from WORDS
def _idx(t, word, nth=0):
    toks = _re.findall(r"[א-ת׳״]+", t)
    return [j for j, x in enumerate(toks) if x == word][nth]


OV[3] = {_idx(S[2][0], "שם"): THERE}
OV[26] = {_idx(S[25][0], "דבר", 1): THING}
for _u in (29,):
    _t = S[_u - 1][0]
    _toks = _re.findall(r"[א-ת׳״]+", _t)
    OV[_u] = {j: THING for j, x in enumerate(_toks) if x == "דבר"}

U = []
for _k, (_t, _l, _i, _n, _p) in enumerate(S, 1):
    _v, _tr, _nm = build(_t, OV.get(_k))
    _fl = {}
    if _p:
        _fl["p"] = True
    if _k in FIG:
        _fl["fig"] = FIG[_k]
    if _nm:
        _fl["nmw"] = _nm
    U.append((_t, _v, _tr, _l, _i, _n or "", _fl))
# readings corrected from the clearer Penn copy: (unit index, field, text)
for _i, _f, _s in [
    (0, 0, "ואלה שמות כוכבי המזלות לכל תקופה ותקופה: בתקופה אחת שם טלה שעט׳ן, שור דבח׳ן, תאומים שגר״סי:"),
    (0, 1, "וְאֵלֶּה שְׁמוֹת כּוֹכְבֵי הַמַּזָּלוֹת לְכָל תְּקוּפָה וּתְקוּפָה בִּתְקוּפָה אַחַת שֵׁם טָלֶה שַׁעַטַן שׁוֹר דַבַחַן תְּאוֹמִים שַׁגַרַסִי"),
    (0, 2, "Ve-ele shemot kokhvei ha-mazalot le-khol tkufa u-tkufa: bi-tkufa achat shem Tale Shaatan, Shor Davachan, Te'omim Shagarasi:"),
    (0, 3, "And these [are] the names of the stars of the signs for every season and season: in the first season the name of the Ram [is] Shaatan, the Bull Davachan, the Twins Shagarasi."),
    (0, 4, "These are the names of the stars of the signs, season by season. In the first season the Ram is called Shaatan, the Bull Davachan, and the Twins Shagarasi."),
    (0, 6, {'p': True, 'fig': [{'f': 'p11a.png', 'w': 1200, 'h': 127, 'cap': 'The stars of the signs as printed (Amsterdam 1701): the names are read from worn type, so check them here'}], 'nmw': ['דבח׳ן', 'שגר״סי', 'שעט׳ן']}),
    (1, 0, "בתקופה שנית סרטן קהדר, אריה שהגום, בתולה יהיריה; בתקופה שלישית מאזנים תשגב״ון, עקרב ביתר׳ון, קשת אכט׳ן; בתקופה רביעית גדי שגרלוי, דלי אכתר׳אל, דגים קהמ׳רא."),
    (1, 1, "בִּתְקוּפָה שֵׁנִית סַרְטָן קַהַדַר אַרְיֵה שַׁהַגוֹם בְּתוּלָה יַהִירִיָה בִּתְקוּפָה שְׁלִישִׁית מֹאזְנַיִם תַשַׁגַבוֹן עַקְרָב בִּיתַרוֹן קֶשֶׁת אַכַטַן בִּתְקוּפָה רְבִיעִית גְּדִי שַׁגַרַלוֹי דְּלִי אַכַתַרַאֵל דָּגִים קַהַמַרַא"),
    (1, 2, "Bi-tkufa shenit Sartan Kahadar, Arye Shahagom, Betula Yahiriya; bi-tkufa shlishit Moznayim Tashagavon, Akrav Bitaron, Keshet Akhatan; bi-tkufa revi'it Gdi Shagaraloy, Dli Akhatarael, Dagim Kahamara."),
    (1, 3, "In the second season the Crab Kahadar, the Lion Shahagom, the Virgin Yahiriya; in the third season the Scales Tashagavon, the Scorpion Bitaron, the Bow Akhatan; in the fourth season the Kid Shagaraloy, the Bucket Akhatarael, the Fish Kahamara."),
    (1, 4, "In the second season Cancer is Kahadar, Leo Shahagom, Virgo Yahiriya; in the third, Libra is Tashagavon, Scorpio Bitaron, Sagittarius Akhatan; in the fourth, Capricorn is Shagaraloy, Aquarius Akhatarael, Pisces Kahamara."),
    (1, 6, {'p': True, 'nmw': ['אכט׳ן', 'אכתר׳אל', 'ביתר׳ון', 'יהיריה', 'קהדר', 'קהמ׳רא', 'שגרלוי', 'שהגום', 'תשגב״ון']}),
    (2, 0, "המזלות האלה כך שמותן בהילוכן עם החמה, שם משמשת עם כל המזלות, לכל מזל ומזל שלשה ימים, והיא תגמור כל המזלות עד י״ב חדש:"),
    (2, 5, "'Three days' to each sign does not fit a year of twelve months, where the sun stays about thirty days in each; the next paragraph gives the moon thirty days for all twelve signs, so שלשה, 'three', may be a slip for שלשים, 'thirty'. The text is kept as printed. י״ב is the letter-numeral 12, read 'twelve'."),
    (3, 0, "ואלה שמות התקופות הילונתא באחד: שעט״ן תרז׳ין שגר׳מי, ושר׳ה גברי׳אל, ושם לבנה לברנית׳; בשנייה ישיש׳ה אבררה״ון ושהק׳נך, ושרה כא׳ל מנ׳אל, ושם זיהר סלת׳לב ביום ב׳ית רות״ף; בשלישית פלאים כתרני׳אל, ושרה יש גרון רבני״אל שררן דני״אל שחריף:"),
    (3, 1, "וְאֵלֶּה שְׁמוֹת הַתְּקוּפוֹת הִילוֹנַתַא בָּאֶחָד שַׁעַטַן תַרַזִין שַׁגַרַמִי וְשָׂרָהּ גַּבְרִיאֵל וְשֵׁם לְבָנָה לַבַרַנִית בַּשְּׁנִיָּה יַשִׁישָׁה אַבַרַרַהוֹן וַשַׁהַקַנַךְ וְשָׂרָהּ כַּאֵל מַנַאֵל וְשֵׁם זִיהֲרָא סַלַתַלַב בְּיוֹם בִּית רוֹתַף בַּשְּׁלִישִׁית פַּלַאִים כַּתַרַנִיאֵל וְשָׂרָהּ יַשׁ גַרוֹן רַבַנִיאֵל שַׁרַרַן דַנִיאֵל שַׁחַרִיף"),
    (3, 2, "Ve-ele shemot ha-tkufot Hilonata ba-echad: Shaatan Tarazin Shagarami, ve-sara Gavriel, ve-shem Levana Lavaranit; ba-shniya Yashisha Avararahon Vashahakanakh, ve-sara Kael Manael, ve-shem zihara Salatalav be-yom Bit Rotaf; ba-shlishit Palaim Kataraniel, ve-sara Yash Garon Ravani'el Shararan Daniel Shacharif:"),
    (3, 3, "And these [are] the names of the seasons, the three(?), in the first: Shaatan Tarazin Shagarami, and its prince Gabriel, and the name of the moon Lavaranit; in the second Yashisha, Avararahon and Shahakanakh, and its prince Kael Manael, and the name of the moon Salatalav on the day Bit Rotaf; in the third Palaim Kataraniel, and its prince Yash Garon Ravaniel Shararan Daniel Shachrif."),
    (3, 4, "These are the names of the seasons. In the first: Shaatan, Tarazin, Shagarami; its prince is Gabriel, and the moon is called Lavaranit. In the second: Yashisha, Avararahon and Shahakanakh; its prince is Kael Manael, and the moon is called Salatalav, on the day Bit Rotaf. In the third: Palaim, Kataraniel; its prince is Yash Garon Ravaniel Shararan Daniel Shachrif."),
    (3, 5, "A short and confused paragraph. הילונתא is unclear: perhaps a garbled Aramaic תלתא, 'three', since only three seasons follow and the fourth is missing. Where one name ends and the next begins is often a guess, and 'on the day Bit Rotaf' may be a name too. זיהר (Aramaic זיהרא) is the moon, as in fol. 5a. The colon is the print's."),
    (3, 6, {'p': True, 'fig': [{'f': 'p11b.png', 'w': 1200, 'h': 87, 'cap': 'These lines as printed (Amsterdam 1701): the names are read from worn type, so check them here'}], 'nmw': ['אבררה״ון', 'ב׳ית', 'גברי׳אל', 'גרון', 'דני״אל', 'הילונתא', 'ושהק׳נך', 'יש', 'ישיש׳ה', 'כא׳ל', 'כתרני׳אל', 'לברנית׳', 'מנ׳אל', 'סלת׳לב', 'פלאים', 'רות״ף', 'רבני״אל', 'שגר׳מי', 'שחריף', 'שעט״ן', 'שררן', 'תרז׳ין']}),
    (4, 0, "ואלה שמות כוכבי המזלות לכל תקופה: טלה זרם, שור דכ״רון, תאומים שגרון, סרטן מסרח׳ים, אריה לצונכר, בתולה ענ׳ן קנ׳ך, מאזנים צדקי׳אל, עקרב חרפ׳ית, קשת צוק׳ר, גדי משגרים, דל׳י מעשנים, דגים שעפנן;"),
    (4, 1, "וְאֵלֶּה שְׁמוֹת כּוֹכְבֵי הַמַּזָּלוֹת לְכָל תְּקוּפָה טָלֶה זַרַם שׁוֹר דַכַרוֹן תְּאוֹמִים שַׁגַרוֹן סַרְטָן מַסַרַחִים אַרְיֵה לַצוֹנַכַר בְּתוּלָה עַנַן קַנַךְ מֹאזְנַיִם צַדְקִיאֵל עַקְרָב חַרַפִית קֶשֶׁת צוֹקַר גְּדִי מַשַׁגַרִים דְּלִי מַעַשַׁנִים דָּגִים שַׁעַפַנַן"),
    (4, 2, "Ve-ele shemot kokhvei ha-mazalot le-khol tkufa: Tale Zaram, Shor Dakharon, Te'omim Shagaron, Sartan Masarachim, Arye Latsonakhar, Betula Anan Kanakh, Moznayim Tsadkiel, Akrav Charafit, Keshet Tsokar, Gdi Mashagarim, Dli Ma'ashanim, Dagim Shaafanan;"),
    (4, 3, "And these [are] the names of the stars of the signs for every season: the Ram Zaram, the Bull Dakharon, the Twins Shagaron, the Crab Masarachim, the Lion Latsonakhar, the Virgin Anan Kanakh, the Scales Tsadkiel, the Scorpion Charafit, the Bow Tsokar, the Kid Mashagarim, the Bucket Ma'ashanim, the Fish Shaafanan;"),
    (4, 4, "These are the names of the stars of the signs in each season. In the first: Aries Zaram, Taurus Dakharon, Gemini Shagaron, Cancer Masarachim, Leo Latsonakhar, Virgo Anan Kanakh, Libra Tsadkiel, Scorpio Charafit, Sagittarius Tsokar, Capricorn Mashagarim, Aquarius Ma'ashanim, Pisces Shaafanan;"),
    (4, 6, {'p': True, 'fig': [{'f': 'p11c.png', 'w': 1200, 'h': 235, 'cap': 'The signs in each season as printed (Amsterdam 1701): the names are read from worn type, so check them here'}], 'nmw': ['דכ״רון', 'זרם', 'חרפ׳ית', 'לצונכר', 'מעשנים', 'מסרח׳ים', 'משגרים', 'ענ׳ן', 'צוק׳ר', 'קנ׳ך', 'שגרון', 'שעפנן']}),
    (5, 0, "בשנייה טלה בהמי, שור מזכרין, תאומים ביהדר׳ון, סרט׳ן קהד׳ר, אריה שג׳הר, בתולה יה ריח, מאזנים שקת״יך, עקרב מנדבר, קשת רבר׳ון, גדי ישיש״ה, דל׳י אברד״ון, דגים אניסין;"),
    (5, 1, "בַּשְּׁנִיָּה טָלֶה בַּהַמִי שׁוֹר מַזַכַרִין תְּאוֹמִים בִּיהַדַרוֹן סַרְטָן קַהַדַר אַרְיֵה שַׁגַהַר בְּתוּלָה יָה רִיח מֹאזְנַיִם שַׁקַתִיך עַקְרָב מַנַדַבַר קֶשֶׁת רַבַרוֹן גְּדִי יַשִׁישָׁה דְּלִי אַבַרַדוֹן דָּגִים אַנִיסִין"),
    (5, 2, "Ba-shniya Tale Bahami, Shor Mazakharin, Te'omim Bihadaron, Sartan Kahadar, Arye Shagahar, Betula Ya Rich, Moznayim Shakatikh, Akrav Manadavar, Keshet Ravaron, Gdi Yashisha, Dli Avaradon, Dagim Anisin;"),
    (5, 3, "in the second, the Ram Bahami, the Bull Mazakharin, the Twins Bihadaron, the Crab Kahadar, the Lion Shagahar, the Virgin Ya Rich, the Scales Shakatikh, the Scorpion Manadavar, the Bow Ravaron, the Kid Yashisha, the Bucket Avaradon, the Fish Anisin;"),
    (5, 4, "in the second: Aries Bahami, Taurus Mazakharin, Gemini Bihadaron, Cancer Kahadar, Leo Shagahar, Virgo Ya Rich, Libra Shakatikh, Scorpio Manadavar, Sagittarius Ravaron, Capricorn Yashisha, Aquarius Avaradon, Pisces Anisin;"),
    (5, 6, {'nmw': ['אברד״ון', 'אניסין', 'בהמי', 'ביהדר׳ון', 'יה', 'ישיש״ה', 'מנדבר', 'מזכרין', 'קהד׳ר', 'רבר׳ון', 'ריח', 'שג׳הר', 'שקת״יך']}),
    (6, 0, "בשלישית טלה בלונה, שור תדרנ׳אל, תאומים ילב׳ך, סרטן כרסיון, אריה עוקר, בתולה סנרתי, מאזנים תשגבון, עקרב כותכן, קשת אבנור, גדי שביביך, דלי מספר, דגים סחרר;"),
    (6, 1, "בַּשְּׁלִישִׁית טָלֶה בַּלוֹנָה שׁוֹר תַדַרַנַאֵל תְּאוֹמִים יַלַבַךְ סַרְטָן כַּרַסִיוֹן אַרְיֵה עוֹקַר בְּתוּלָה סַנַרַתִי מֹאזְנַיִם תַשַׁגַבוֹן עַקְרָב כּוֹתַכַן קֶשֶׁת אַבַנוֹר גְּדִי שַׁבִיבִיך דְּלִי מַסַפַר דָּגִים סַחַרַר"),
    (6, 2, "Ba-shlishit Tale Balona, Shor Tadaranael, Te'omim Yalavakh, Sartan Karasiyon, Arye Okar, Betula Sanarati, Moznayim Tashagavon, Akrav Kotakhan, Keshet Avanor, Gdi Shavivikh, Dli Masafar, Dagim Sacharar;"),
    (6, 3, "in the third, the Ram Balona, the Bull Tadaranael, the Twins Yalavakh, the Crab Karasiyon, the Lion Okar, the Virgin Sanarati, the Scales Tashagavon, the Scorpion Kotakhan, the Bow Avanor, the Kid Shavivikh, the Bucket Masafar, the Fish Sacharar;"),
    (6, 4, "in the third: Aries Balona, Taurus Tadaranael, Gemini Yalavakh, Cancer Karasiyon, Leo Okar, Virgo Sanarati, Libra Tashagavon, Scorpio Kotakhan, Sagittarius Avanor, Capricorn Shavivikh, Aquarius Masafar, Pisces Sacharar;"),
    (6, 5, "Some names look like Hebrew words (עוקר 'uprooter', מספר 'number', שביביך 'sparks'), but read as names they get the rule's vowels like the rest."),
    (6, 6, {'nmw': ['אבנור', 'בלונה', 'ילב׳ך', 'כותכן', 'כרסיון', 'מספר', 'סחרר', 'סנרתי', 'עוקר', 'שביביך', 'תדרנ׳אל', 'תשגבון']}),
    (7, 0, "וברביעית טלה שור קנוש אמינא, תאומים אשגרין, סרטן מהימטן, אריה איתבין, בתולה שגתון, מאזנים שחקן, עקרב בדור בשר, וקשת סניפנא, גדי שגרלוי, דלי ענתר׳א, דגים קהמהנגו; וזהרא משמשא עם כל מזל ומזל, וגומרת כל המזלות לשלשים יום, זיהרא תרין ופלגא:"),
    (7, 1, "וּבָרְבִיעִית טָלֶה שׁוֹר קַנוֹשׁ אַמִינַא תְּאוֹמִים אַשַׁגַרִין סַרְטָן מַהִימַטַן אַרְיֵה אִיתַבִין בְּתוּלָה שַׁגַתוֹן מֹאזְנַיִם שַׁחַקַן עַקְרָב בַּדוֹר בַּשַׁר וְקֶשֶׁת סַנִיפַנַא גְּדִי שַׁגַרַלוֹי דְּלִי עַנַתַרַא דָּגִים קַהַמַהַנַגוֹ וְזִיהֲרָא מְשַׁמְּשָׁא עִם כָּל מַזָּל וּמַזָּל וְגוֹמֶרֶת כָּל הַמַּזָּלוֹת לִשְׁלֹשִׁים יוֹם זִיהֲרָא תְּרֵין וּפַלְגָּא"),
    (7, 2, "U-va-revi'it Tale Shor Kanosh Amina, Te'omim Ashagarin, Sartan Mahimatan, Arye Itavin, Betula Shagaton, Moznayim Shachakan, Akrav Bador Bashar, ve-Keshet Sanifana, Gdi Shagaraloy, Dli Anatara, Dagim Kahamahanago; ve-zihara meshamsha im kol mazal u-mazal, ve-gomeret kol ha-mazalot li-shloshim yom, zihara trein u-falga:"),
    (7, 3, "and in the fourth, the Ram... the Bull Kanosh Amina, the Twins Ashagarin, the Crab Mahimatan, the Lion Itavin, the Virgin Shagaton, the Scales Shachakan, the Scorpion Bador Bashar, and the Bow Sanifana, the Kid Shagaraloy, the Bucket Anatara, the Fish Kahamhanago. And the moon serves with each sign and sign, and completes all the signs in thirty days; the moon, two and a half."),
    (7, 4, "In the fourth: Aries (no name given), Taurus Kanosh Amina, Gemini Ashagarin, Cancer Mahimatan, Leo Itavin, Virgo Shagaton, Libra Shachakan, Scorpio Bador Bashar, Sagittarius Sanifana, Capricorn Shagaraloy, Aquarius Anatara, Pisces Kahamhanago. And the moon serves with each sign in turn and completes them all in thirty days, two and a half days to a sign."),
    (7, 5, "The Ram's name in the fourth season is missing; שור may follow straight after טלה by a slip. The last clause is Aramaic: זיהרא is the moon (as in fol. 5a), and וגומרת is 'completes'. The figures are right: the moon passes through all twelve signs in about a month, some two and a half days in each. The colon is the print's."),
    (7, 6, {'nmw': ['איתבין', 'אמינא', 'אשגרין', 'בדור', 'בשר', 'מהימטן', 'ענתר׳א', 'קהמהנגו', 'קנוש', 'שגתון', 'שגרלוי', 'סניפנא', 'שחקן']}),
    (8, 0, "ואלה שמות הימים: בתקופה ראשונה שם אחד בשבת פיגנותן, בשני טנכ״ין, בשלישי כופחנין, ברביעית מאכל חד;"),
    (8, 1, "וְאֵלֶּה שְׁמוֹת הַיָּמִים בִּתְקוּפָה רִאשׁוֹנָה שֵׁם אֶחָד בַּשַּׁבָּת פִּיגַנוֹתַן בַּשֵּׁנִי טַנַכִין בַּשְּׁלִישִׁי כּוֹפַחַנִין בָּרְבִיעִית מַאַכַל חַד"),
    (8, 2, "Ve-ele shemot ha-yamim: bi-tkufa rishona shem echad ba-shabbat Piganotan, ba-sheni Tanakhin, ba-shlishi Kofachanin, ba-revi'it Maakhal Chad;"),
    (8, 3, "And these [are] the names of the days: in the first season the name of the first [day] in the week [is] Piganotan; in the second, Tanakhin; in the third, Kofachanin; in the fourth, Maakhal Chad;"),
    (8, 4, "These are the names of the days of the week. Sunday is called Piganotan in the first season, Tanakhin in the second, Kofachanin in the third, and Maakhal Chad in the fourth;"),
    (8, 6, {'p': True, 'fig': [{'f': 'p11d.png', 'w': 1200, 'h': 183, 'cap': 'The days of the week as printed (Amsterdam 1701): the names are read from worn type, so check them here'}], 'nmw': ['חד', 'כופחנין', 'מאכל', 'טנכ״ין', 'פיגנותן']}),
    (9, 0, "בתקופה אחת שם שני בשבת תעשר, בשני מנחתור, בשלישי קלנהרן, ברביעית שגרון;"),
    (9, 1, "בִּתְקוּפָה אַחַת שֵׁם שֵׁנִי בַּשַּׁבָּת תַעַשַׁר בַּשֵּׁנִי מַנַחַתוֹר בַּשְּׁלִישִׁי קַלַנַהַרַן בָּרְבִיעִית שַׁגַרוֹן"),
    (9, 2, "Bi-tkufa achat shem sheni ba-shabbat Ta'ashar, ba-sheni Manachator, ba-shlishi Kalanaharan, ba-revi'it Shagaron;"),
    (9, 3, "in the first season the name of the second [day] in the week [is] Ta'ashar; in the second, Manachator; in the third, Kalanaharan; in the fourth, Shagaron;"),
    (9, 4, "Monday is called Ta'ashar in the first season, Manachator in the second, Kalanaharan in the third, and Shagaron in the fourth;"),
    (9, 6, {'nmw': ['תעשר', 'מנחתור', 'קלנהרן', 'שגרון']}),
    (10, 0, "בתקופה אחת שם שלישי בשבת שריאחץ, בשני קהברנד״ן, בשלישי פזר״ן, ברביעית הגלומות:"),
    (10, 1, "בִּתְקוּפָה אַחַת שֵׁם שְׁלִישִׁי בַּשַּׁבָּת שַׁרִיאַחַץ בַּשֵּׁנִי קַהַבַרַנַדַן בַּשְּׁלִישִׁי פַּזַרַן בָּרְבִיעִית הַגַלוֹמוֹת"),
    (10, 2, "Bi-tkufa achat shem shlishi ba-shabbat Shariachats, ba-sheni Kahavaranadan, ba-shlishi Pazaran, ba-revi'it Hagalomot:"),
    (10, 3, "in the first season the name of the third [day] in the week [is] Shariachats; in the second, Kahavaranadan; in the third, Pazaran; in the fourth, Hagalomot."),
    (10, 4, "Tuesday is called Shariachats in the first season, Kahavaranadan in the second, Pazaran in the third, and Hagalomot in the fourth."),
    (10, 6, {'nmw': ['פזר״ן', 'קהברנד״ן', 'הגלומות', 'שריאחץ']}),
    (12, 0, "בתקופה אחת שם יום החמישי בשבת כדמנור, בשני אודברין, בג׳ קופתם, ברביעי באריב״ררו;"),
    (12, 1, "בִּתְקוּפָה אַחַת שֵׁם יוֹם הַחֲמִישִׁי בַּשַּׁבָּת כַּדַמַנוֹר בַּשֵּׁנִי אוֹדַבַרִין בַּשְּׁלִישִׁית קוֹפַתַם בָּרְבִיעִי בַּאַרִיבַרַרוֹ"),
    (12, 2, "Bi-tkufa achat shem yom ha-chamishi ba-shabbat Kadamanor, ba-sheni Odavarin, ba-shlishit Kofatam, ba-revi'i Ba'arivararo;"),
    (12, 3, "in the first season the name of the fifth day in the week [is] Kadamanor; in the second, Odavarin; in the 3rd, Kofatam; in the fourth, Ba'arivararo;"),
    (12, 4, "Thursday is called Kadamanor in the first season, Odavarin in the second, Kofatam in the third, and Ba'arivararo in the fourth;"),
    (12, 6, {'nmw': ['אודברין', 'באריב״ררו', 'כדמנור', 'קופתם']}),
    (17, 0, "בתקופה ראשונה שם רוח מערב קהלור׳ך, בשני סימ׳פו, בשלישי׳ סחמו׳ר, ברביעית מפניה, ושרהון דדיאל יואל כמ״ל:"),
    (17, 1, "בִּתְקוּפָה רִאשׁוֹנָה שֵׁם רוּחַ מַעֲרָב קַהַלוֹרַךְ בַּשֵּׁנִי סִימַפוֹ בַּשְּׁלִישִׁי סַחַמוֹר בָּרְבִיעִית מַפַנִיָה וְשָׂרֵיהוֹן דַדִיאֵל יוֹאֵל כַּמַל"),
    (17, 2, "Bi-tkufa rishona shem ruach ma'arav Kahalorakh, ba-sheni Simafo, ba-shlishi Sachamor, ba-revi'it Mafaniya, ve-sareihon Dadi'el Yoel Kamal:"),
    (17, 3, "in the first season the name of the west wind [is] Kahalorakh; in the second, Simafo; in the third, Sachamor; in the fourth, Mafaniya; and their princes Dadiel, Yoel, Kamal."),
    (17, 4, "The west wind is called Kahalorakh in the first season, Simafo in the second, Sachamor in the third, and Mafaniya in the fourth; its princes are Dadiel, Yoel and Kamal."),
    (17, 6, {'nmw': ['דדיאל', 'יואל', 'כמ״ל', 'סחמו׳ר', 'סימ׳פו', 'מפניה', 'קהלור׳ך']}),
    (18, 0, "בתקופה ראשונה שם רוח צפון אמונים, בשני דסלני, בשלישי ארה׳יה, ברביעית מפניאל, ושריהון עזריאל זבדיאל שמעיאל;"),
    (18, 1, "בִּתְקוּפָה רִאשׁוֹנָה שֵׁם רוּחַ צָפוֹן אֱמוּנִים בַּשֵּׁנִי דַסַלַנִי בַּשְּׁלִישִׁי אַרַהִיָה בָּרְבִיעִית מַפַנִיאֵל וְשָׂרֵיהוֹן עַזְרִיאֵל זַבְדִּיאֵל שְׁמַעְיָאֵל"),
    (18, 2, "Bi-tkufa rishona shem ruach tsafon Emunim, ba-sheni Dasalani, ba-shlishi Arahia, ba-revi'it Mafani'el, ve-sareihon Azriel Zavdiel Shemayael;"),
    (18, 3, "In the first season the name of the north wind [is] Emunim; in the second, Dasalani; in the third, Arahiya; in the fourth, Mafaniel; and their princes Azriel, Zavdiel, Shemayael;"),
    (18, 4, "The north wind is called Emunim in the first season, Dasalani in the second, Arahiya in the third, and Mafaniel in the fourth; its princes are Azriel, Zavdiel and Shemayael;"),
    (18, 6, {'p': True, 'nmw': ['ארה׳יה', 'דסלני', 'זבדיאל', 'מפניאל', 'עזריאל', 'שמעיאל']}),
    (19, 0, "בתקופה ראשונה שם רוח דרום מפני ששר, בשנית באלדנין, בשלישית אפוס״ין, ברביעית יהלדר״ך, ושריהון כוכבי״אל שרי״אל מיכ׳אל:"),
    (19, 1, "בִּתְקוּפָה רִאשׁוֹנָה שֵׁם רוּחַ דָּרוֹם מַפַנִי שַׁשַׁר בַּשֵּׁנִית בַּאַלַדַנִין בַּשְּׁלִישִׁית אַפוֹסִין בָּרְבִיעִית יַהַלַדַרַךְ וְשָׂרֵיהוֹן כּוֹכַבִיאֵל שַׁרִיאֵל מִיכַאֵל"),
    (19, 2, "Bi-tkufa rishona shem ruach darom Mafani Shashar, ba-shenit Ba'aladanin, ba-shlishit Afosin, ba-revi'it Yahaladarakh, ve-sareihon Kokhaviel Shariel Mikhael:"),
    (19, 3, "in the first season the name of the south wind [is] Mafani Shashar; in the second, Ba'aladanin; in the third, Afosin; in the fourth, Yahaladarakh; and their princes Kokhaviel, Shariel, Michael."),
    (19, 4, "The south wind is called Mafani Shashar in the first season, Ba'aladanin in the second, Afosin in the third, and Yahaladarakh in the fourth; its princes are Kokhaviel, Shariel and Michael."),
    (19, 6, {'nmw': ['אפוס״ין', 'באלדנין', 'יהלדר״ך', 'כוכבי״אל', 'מיכ׳אל', 'מפני', 'שרי״אל', 'ששר']}),
    (20, 0, "ואלה שמות המלאכים לכל תקופה ותקופה, אלה שמות ארבע רוחות העולם בתקיפתיהון: בתקופה ראשונה שם רוח מזרח אכברון, בשנית קהרו״ך, בשלישית אבר״ית, ברביעית בריכות:"),
    (20, 1, "וְאֵלֶּה שְׁמוֹת הַמַּלְאָכִים לְכָל תְּקוּפָה וּתְקוּפָה אֵלֶּה שְׁמוֹת אַרְבַּע רוּחוֹת הָעוֹלָם בִּתְקוּפָתֵיהוֹן בִּתְקוּפָה רִאשׁוֹנָה שֵׁם רוּחַ מִזְרָח אַכַבַרוֹן בַּשֵּׁנִית קַהַרוֹךְ בַּשְּׁלִישִׁית אַבַרִית בָּרְבִיעִית בַּרִיכוֹת"),
    (20, 2, "Ve-ele shemot ha-mal'akhim le-khol tkufa u-tkufa, ele shemot arba ruchot ha-olam bi-tkufateihon: bi-tkufa rishona shem ruach mizrach Akhavaron, ba-shenit Kaharokh, ba-shlishit Avarit, ba-revi'it Barikhot:"),
    (20, 3, "And these [are] the names of the angels for every season and season; these [are] the names of the four winds of the world in their seasons: in the first season the name of the east wind [is] Akhavaron; in the second, Kaharokh; in the third, Avarit; in the fourth, Barikhot."),
    (20, 4, "These are the names of the angels for each season, the names of the four winds of the world in their seasons. The east wind is called Akhavaron in the first season, Kaharokh in the second, Avarit in the third, and Barikhot in the fourth."),
    (20, 5, "A third list of the winds, one wind to a paragraph."),
    (20, 6, {'p': True, 'fig': [{'f': 'p11g.png', 'w': 1200, 'h': 148, 'cap': 'The four winds again as printed (Amsterdam 1701): the names are read from worn type, so check them here'}], 'nmw': ['אכברון', 'אבר״ית', 'בריכות', 'קהרו״ך']}),
    (21, 0, "ואלה שמות רוח צפון: בתקופה אחת שם רוח צפון אמדנה, בשנית אברי״ך, בשלישית גזרו פד, בד׳ כפור:"),
    (21, 1, "וְאֵלֶּה שְׁמוֹת רוּחַ צָפוֹן בִּתְקוּפָה אַחַת שֵׁם רוּחַ צָפוֹן אַמַדַנַה בַּשֵּׁנִית אַבַרִיךְ בַּשְּׁלִישִׁית גַזַרוֹ פַּד בָּרְבִיעִית כְּפוֹר"),
    (21, 2, "Ve-ele shemot ruach tsafon: bi-tkufa achat shem ruach tsafon Amadana, ba-shenit Avarikh, ba-shlishit Gazaro Pad, ba-revi'it Kfor:"),
    (21, 3, "And these [are] the names of the north wind: in the first season the name of the north wind [is] Amadana; in the second, Avarikh; in the third, Gazaro Pad; in the 4th, Frost."),
    (21, 4, "These are the names of the north wind: Amadana in the first season, Avarikh in the second, Gazaro Pad in the third, and Frost in the fourth."),
    (21, 6, {'p': True, 'nmw': ['אברי״ך', 'אמדנה', 'גזרו', 'פד']}),
    (23, 0, "ואלה שמות רוח דרום: בתקופה ראשונה שם רוח דרום מנש״ור, בשני פנימור, בשלישי תנופות, ברביעי תמכ״ור:"),
    (23, 1, "וְאֵלֶּה שְׁמוֹת רוּחַ דָּרוֹם בִּתְקוּפָה רִאשׁוֹנָה שֵׁם רוּחַ דָּרוֹם מַנַשׁוֹר בַּשֵּׁנִי פַּנִימוֹר בַּשְּׁלִישִׁי תְּנוּפוֹת בָּרְבִיעִי תַמַכוֹר"),
    (23, 2, "Ve-ele shemot ruach darom: bi-tkufa rishona shem ruach darom Manashor, ba-sheni Panimor, ba-shlishi Tnufot, ba-revi'i Tamakhor:"),
    (23, 3, "And these [are] the names of the south wind: in the first season the name of the south wind [is] Manashor; in the second, Panimor; in the third, Wavings; in the fourth, Tamakhor."),
    (23, 4, "These are the names of the south wind: Manashor in the first season, Panimor in the second, Wavings in the third, and Tamakhor in the fourth."),
    (23, 6, {'p': True, 'nmw': ['מנש״ור', 'פנימור', 'תמכ״ור']}),
    (24, 0, "אם בקשת שיטלטל אדם ממקומו, או להשיב עבד שברח, או להפריד רעיונו של חבירך או של אויביך, ויהיה סובב לארבע רוחות העולם בלא רצונו, ויהיה גולה בעולם בלא רצונו,"),
    (24, 1, "אִם בִּקַּשְׁתָּ שֶׁיִּטַּלְטֵל אָדָם מִמְּקוֹמוֹ אוֹ לְהָשִׁיב עֶבֶד שֶׁבָּרַח אוֹ לְהַפְרִיד רַעְיוֹנוֹ שֶׁל חֲבֵרְךָ אוֹ שֶׁל אוֹיִבְךָ וְיִהְיֶה סוֹבֵב לְאַרְבַּע רוּחוֹת הָעוֹלָם בְּלֹא רְצוֹנוֹ וְיִהְיֶה גּוֹלֶה בָּעוֹלָם בְּלֹא רְצוֹנוֹ"),
    (24, 2, "Im bikashta she-yitaltel adam mi-mekomo, o lehashiv eved she-barach, o lehafrid ra'yono shel chaverkha o shel oyivkha, ve-yihye Sovev le-arba ruchot ha-olam be-lo retsono, ve-yihye gole ba-olam be-lo retsono,"),
    (24, 3, "If you have sought that a man be moved from his place, or to bring back a slave who fled, or to scatter the thoughts of your fellow or of your enemy, and he will be going round to the four winds of the world without his will, and he will be an exile in the world without his will,"),
    (24, 4, "If you want to drive a man from his place, or bring back a runaway slave, or scatter the mind of your friend or your enemy, so that he wanders to the four winds of the world against his will, an exile in the world against his will,"),
    (24, 5, "A rite that uses the winds' names, and it is a harmful one: to drive a man from home or confuse his mind. The book is a manual of practical magic and gives such rites alongside protective ones. 'A star' may mean a wandering star, a planet, which moves among the fixed stars."),
    (26, 0, "ואלה שמות הים בארבע תקופות השנה: בתקופה ראשונה שם הים בלי״ד, בשנייה תהו״ם, בג׳ מרריאל, בד׳ שב׳יל גד׳ר:"),
    (26, 1, "וְאֵלֶּה שְׁמוֹת הַיָּם בְּאַרְבַּע תְּקוּפוֹת הַשָּׁנָה בִּתְקוּפָה רִאשׁוֹנָה שֵׁם הַיָּם בַּלִיד בַּשְּׁנִיָּה תַהוֹם בַּשְּׁלִישִׁית מַרַרִיאֵל בָּרְבִיעִית שַׁבִיל גַדַר"),
    (26, 2, "Ve-ele shemot ha-yam be-arba tkufot ha-shana: bi-tkufa rishona shem ha-yam Balid, ba-shniya Tahom, ba-shlishit Marari'el, ba-revi'it Shavil Gadar:"),
    (26, 3, "And these [are] the names of the sea in the four seasons of the year: in the first season the name of the sea [is] Balid; in the second, Deep; in the 3rd, Marariel; in the 4th, Shavil Gadar."),
    (26, 4, "These are the names of the sea in the four seasons of the year: Balid in the first, the Deep in the second, Marariel in the third, and Shavil Gadar in the fourth."),
    (26, 6, {'p': True, 'fig': [{'f': 'p11i.png', 'w': 1200, 'h': 138, 'cap': 'The sea as printed (Amsterdam 1701): the names are read from worn type, so check them here'}], 'nmw': ['בלי״ד', 'גד׳ר', 'מרריאל', 'שב׳יל', 'תהו״ם']}),
    (27, 0, "ואלה שמות הים: בתקופה אחת ארג״ז, ושרה בתמי״אל; ובשני בהנפ״ל, ושרה פליפ״אל; בשלישי׳ פיכרפ״נון, ושרה תתדרלי״אל; ברביעית אפארט״ן, ושרה תרבגולי״אל:"),
    (27, 1, "וְאֵלֶּה שְׁמוֹת הַיָּם בִּתְקוּפָה אַחַת אַרַגַז וְשָׂרָהּ בַּתַמִיאֵל וּבַשֵּׁנִי בַּהַנַפַל וְשָׂרָהּ פַּלִיפַאֵל בַּשְּׁלִישִׁי פִּיכַרַפַנוֹן וְשָׂרָהּ תַתַדַרַלִיאֵל בָּרְבִיעִית אַפַאַרַטַן וְשָׂרָהּ תַרַבַגוֹלִיאֵל"),
    (27, 2, "Ve-ele shemot ha-yam: bi-tkufa achat Aragaz, ve-sara Batamiel; u-va-sheni Bahanafal, ve-sara Palifael; ba-shlishi Pikharafanon, ve-sara Tatadaraliel; ba-revi'it Afaaratan, ve-sara Taravagoli'el:"),
    (27, 3, "And these [are] the names of the sea: in the first season Aragaz, and its prince Batamiel; and in the second, Bahanafal, and its prince Palifael; in the third, Pikharafanon, and its prince Tatadaraliel; in the fourth, Afaaratan, and its prince Taravagoliel."),
    (27, 4, "These are the names of the sea: Aragaz in the first season, with its prince Batamiel; Bahanafal in the second, with Palifael; Pikharafanon in the third, with Tatadaraliel; and Afaaratan in the fourth, with Taravagoliel."),
    (27, 5, "In fol. 5a the prince of the sea in the fourth season is תרדגולי״אל; here תרבגולי״אל, with nun for dalet. The colon is the print's."),
    (27, 6, {'p': True, 'nmw': ['אפארט״ן', 'ארג״ז', 'בהנפ״ל', 'בתמי״אל', 'פיכרפ״נון', 'פליפ״אל', 'תרבגולי״אל', 'תתדרלי״אל']}),
]:
    U[_i] = U[_i][:_f] + (_s,) + U[_i][_f + 1:]
