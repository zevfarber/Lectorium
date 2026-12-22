# Sefer Raziel ha-Malakh, Amsterdam 1701, foot of fol. 4b and fol. 5a (scan pp. 8-9): the last season list
# (the sea), an obscure rite with names, rules for day and night, the angels who serve each season by day and
# by night, the names of the sun, the heavens, the earth and the four winds in each season, and the seven planets.
# t = the print, letter for letter (unpointed), with editor's punctuation; corrections listed in EMEND.
# v = the editor's vocalization, word for word with t. Letter-numerals are spelled out in v.
# The vocalization of the magical names is a guess: the print gives only consonants.
# Each unit: (t, v, tr, l, i, n, flags). Names are marked automatically below.
import re as _re

EMEND = [
    (26, "כד", "ב״ד"),
    (20, "שמהרתא", "שמהתא"),
]


def _f(f, h, what="These lines"):
    return [{"f": f, "w": 1200, "h": h, "cap": what + " as printed (Amsterdam 1701): the names are read from worn type, so check them here"}]


FIG = {
    1: _f("sea.png", 107, "The paragraph (foot of fol. 4b)"),
    2: _f("sea2.png", 26, "Its last line (top of fol. 5a)"),
    3: _f("p9a.png", 160, "The paragraph"),
    6: _f("p9b.png", 59, "The paragraph"),
    7: _f("p9c.png", 116, "These four paragraphs"),
    11: _f("p9d.png", 212, "These five paragraphs"),
    16: _f("p9e.png", 253, "These four paragraphs"),
    20: _f("p9f.png", 199, "These paragraphs"),
    23: _f("p9g.png", 183, "These seven paragraphs"),
    30: _f("p9h.png", 90, "The list"),
}

U = [
# 1
("ואם בתקופה רביעית בימא נפשך למיעבד וכל רבא, אמור שם יום שני בשבת׳ שגר״ין, ושם הים אפיארנ״ין, ושרה תרדגולי״אל, ושם רוח דרום יח״ל דר״ך, ושרה כוכבי״אל שרי״אל מיכ״אל,",
 "וְאִם בִּתְקוּפָה רְבִיעִית בְּיַמָּא נַפְשָׁךְ לְמֶעְבַּד וְכָל רַבָּא אֱמוֹר שֵׁם יוֹם שֵׁנִי בְּשַׁבָּת שַׁגְרִין וְשֵׁם הַיָּם אַפְיַרְנִין וְשָׂרָהּ תַּרְדְּגוּלִיאֵל וְשֵׁם רוּחַ דָּרוֹם יַחַל דַּרְךְ וְשָׂרָהּ כּוֹכָבִיאֵל שָׂרִיאֵל מִיכָאֵל",
 "Ve-im bi-tkufa revi'it be-yama nafshakh leme'bad ve-khol raba, emor shem yom sheni be-shabat Shagrin, ve-shem ha-yam Afyarnin, ve-sarah Tardguliel, ve-shem ruach darom Yachal Darkh, ve-sarah Kokhaviel Sariel Mikhael,",
 "And if in the fourth season your soul [is] to work on the sea and everything great, say the name of the second day in the week: Shagrin; and the name of the sea: Afyarnin; and its prince: Tardguliel; and the name of the south wind: Yachal Darkh; and its prince: Kokhaviel, Sariel, Michael;",
 "If in the fourth season you wish to work on the sea and all that is great, say the name of Monday, Shagrin; the name of the sea is Afyarnin, and its prince Tardguliel; the name of the south wind is Yachal Darkh, and its princes are Kokhaviel, Sariel and Michael;",
 "The last of the season lists of the previous part. ימא, 'the sea'; וכל רבא, 'and everything great', may stand for ימא רבא, 'the Great Sea' (the Mediterranean). בשבת׳ has an abbreviation mark in the print. The names are read from worn type in which several letters look alike; the printed lines are shown, and the vowels are guesses.",
 {"p": True}),
# 2
("ושם תקופה רביעית אגדי״אל גדודי״אל ברכי״אל, ושרה רבי״ו דרפס, ושם יהו״ה אבלח״ר, אשכ״ור בחד״ון שהד״ון קלהון, ומזל דגים בחמרא, ואלין שמות יה״ו י״ה קתותיאל והאין, ושבעה השמות וגומר:",
 "וְשֵׁם תְּקוּפָה רְבִיעִית אַגְדִּיאֵל גְּדוּדִיאֵל בִּרְכִיאֵל וְשָׂרָהּ רַבְיוֹ דַּרְפַּס וְשֵׁם אֲדֹנָי אַבְלְחַר אַשְׁכּוֹר בַּחְדוֹן שַׁהְדוֹן קַלְהוֹן וּמַזַּל דָּגִים בַּחַמְרָא וְאִלֵּין שֵׁמוֹת יָהוּ יָהּ קְתוּתִיאֵל וְהָאִין וְשִׁבְעָה הַשֵּׁמוֹת וְגוֹמֵר",
 "ve-shem tkufa revi'it Agdiel Gdudiel Birkhiel, ve-sarah Ravyo Darpas, ve-shem Adonay Avlchar, Ashkor Bachdon Shahdon Kalhon, u-mazal Dagim Bachamra, ve-ilein shemot Yahu Yah Ktutiel ve-Ha'in, ve-shiv'a ha-shemot ve-gomer.",
 "and the name of the fourth season: Agdiel, Gdudiel, Birkhiel; and its prince: Ravyo Darpas; and the name of YHWH: Avlchar; Ashkor, Bachdon, Shahdon, Kalhon; and the sign Pisces: Bachamra; and these [are] names: Yahu, Yah, Ktutiel and Ha'in; and the seven names, et cetera.",
 "the names of the fourth season are Agdiel, Gdudiel and Birkhiel; its prince is Ravyo Darpas; the name of the Lord is Avlchar; [the names of the sun] are Ashkor, Bachdon, Shahdon and Kalhon; the name of Pisces is Bachamra; and the rulers are Yahu, Yah, Ktutiel and Ha'in: seven names, and so on.",
 "Again nearly the fourth season of part 4. דגים, 'fish', is Pisces, the third sign of the fourth season. וגומר, 'and he finishes', is the usual Hebrew 'et cetera': the scribe or printer cut the list short. This last line stands at the top of the new leaf, fol. 5a. The colon is the print's.",
 {"fig": [{"f": "sea2.png", "w": 1200, "h": 26, "cap": "Its last line (top of fol. 5a) as printed (Amsterdam 1701): the names are read from worn type, so check them here"}], "nmw": ["אבלח״ר", "אגדי״אל", "אשכ״ור", "בחמרא", "בחד״ון", "ברכי״אל", "גדודי״אל", "דרפס", "והאין", "יהו״ה", "יה״ו", "י״ה", "קלהון", "קתותיאל", "רבי״ו", "שהד״ון"]}),
# 3
("ואם יומא למיתחמי ירכר שבעא יומין לבר מן קמיית, ואמר שם יום ראשון בשבת ערב״ון, ורוח מזרח קונרך, ושרה גברי״אל רפ״אל אוריאל,",
 "וְאִם יוֹמָא לְמִתְחֲמֵי יִדְכַּר שַׁבְעָא יוֹמִין לְבַר מִן קַמָּיֵית וֶאֱמַר שֵׁם יוֹם רִאשׁוֹן בְּשַׁבָּת עַרְבּוֹן וְרוּחַ מִזְרָח קִינְרָךְ וְשָׂרָהּ גַּבְרִיאֵל רְפָאֵל אוּרִיאֵל",
 "Ve-im yoma lemitchamei yidkar shav'a yomin le-var min kamayeit, ve-emar shem yom rishon be-shabat Arbon, ve-ruach mizrach Kinrakh, ve-sarah Gavriel Refael Uri'el,",
 "And if a day to be seen (?), let him remember seven days outside the first (?), and say the name of the first day in the week: Arbon; and the east wind: Kinrakh; and its prince: Gabriel, Raphael, Uriel;",
 "If [you wish] a day to be seen (?), count seven days apart from the first, and say the name of Sunday, Arbon; the east wind is Kinrakh, and its princes are Gabriel, Raphael and Uriel;",
 "This paragraph is the most obscure on the page. יומא למיתחמי, 'a day to be seen', may mean a vision by day; ירכר is read as ידכר, 'let him remember' (or 'count'); לבר מן קמיית, 'apart from the first'. The translation is a guess.",
 {"p": True, "fig": [{"f": "p9a.png", "w": 1200, "h": 160, "cap": "The paragraph as printed (Amsterdam 1701): the names are read from worn type, so check them here"}], "nmw": ["אוריאל", "גברי״אל", "ערב״ון", "רפ״אל"]}),
# 4
("ושם תקופה שנית נאני״אל צדקי״אל, ושרה אב״יר אביר״ים, ושם יה״וה אנב״ון, ומזל סרט״ן קהד״ר, ובעי מיניה,",
 "וְשֵׁם תְּקוּפָה שֵׁנִית נַאֲנִיאֵל צַדְקִיאֵל וְשָׂרָהּ אֲבִיר אַבִּירִים וְשֵׁם אֲדֹנָי אַנְבּוֹן וּמַזַּל סַרְטָן קַהְדַר וּבְעֵי מִנֵּיהּ",
 "ve-shem tkufa shenit Na'aniel Tsadkiel, ve-sarah Avir Abirim, ve-shem Adonay Anbon, u-mazal Sartan Kahdar, u-v'ei mineh,",
 "and the name of the second season: Na'aniel, Tsadkiel; and its prince: Avir Abirim; and the name of YHWH: Anbon; and the sign Cancer: Kahdar; and ask of him,",
 "the names of the second season are Na'aniel and Tsadkiel; its prince is Avir Abirim; the name of the Lord is Anbon; the name of Cancer is Kahdar; then make your request of him",
 "The second season's names repeat those of part 5. יה״וה, the four-letter name with the gershayim in an odd place, is read Adonay.",
 {"nmw": ["אביר״ים", "אב״יר", "אנב״ון", "יה״וה", "נאני״אל", "צדקי״אל", "קהד״ר"]}),
# 5
("ואמור: ה״ה יה״יה ידי״ד אדוכרת יד״יד יהוצור״יא יאיר אברס״כם י״ה י״ה ו״ה י״ה אהי״ה אשר אהי״ה, זקוקי יהו״ה, ויתמו עיני ישועות אלהים, ואשכח קדישא דיא מזכיר לעמא בנה ורא׳ וז׳ שמות:",
 "וֶאֱמוֹר הֵה יָהְיָה יְדִיד אֲדוּכֶרֶת יְדִיד יְהוֹצוּרְיָא יָאִיר אַבְרַסְכַּם יָהּ יָהּ וָהּ יָהּ אֶהְיֶה אֲשֶׁר אֶהְיֶה זִקּוּקֵי אֲדֹנָי וְיִתַּמּוּ עֵינֵי יְשׁוּעוֹת אֱלֹהִים וְאַשְׁכַּח קַדִּישָׁא דְּיָא מַזְכִּיר לְעַמָּא בְּנֵהּ וְרָא וְשִׁבְעָה שֵׁמוֹת",
 "ve-emor: He Yahya Yedid Adukheret Yedid Yehotsurya Ya'ir Avraskam Yah Yah Vah Yah Ehye Asher Ehye, zikukei Adonay, ve-yitamu einei yeshu'ot Elohim, ve-ashkach kadisha Dya mazkir le-ama beneh ve-ra ve-shiv'a shemot.",
 "and say: He, Yahya, Yedid, Adukheret, Yedid, Yehotsurya, Ya'ir, Avraskam, Yah, Yah, Vah, Yah, Ehyeh Asher Ehyeh; sparks of YHWH; and the eyes of the salvations of God will be complete (?); and the Holy One found, Dya, who recalls to the people its son (?) … and seven names.",
 "and say: He, Yahya, Yedid, Adukheret, Yedid, Yehotsurya, Ya'ir, Avraskam, Yah, Yah, Vah, Yah, Ehyeh Asher Ehyeh, sparks of the Lord … and seven names.",
 "A chain of divine names built from the letters of the Tetragrammaton (י״ה, ו״ה, ה״ה) and from Exod 3:14, אֶהְיֶה אֲשֶׁר אֶהְיֶה, 'I am who I am', the name God gives Moses at the bush. ידיד, 'beloved'; יאיר, 'he will shine'. זקוקי, 'sparks', as at the end of part 4. The rest, from ויתמו to the end, cannot be construed with confidence: ישועות אלהים recalls Ps 50:23 and 98:3, ורא׳ is an unknown abbreviation, and וז׳ is the letter-numeral 7 (said שבעה). The idiomatic version leaves it untranslated.",
 {"nmw": ["אברס״כם", "אהי״ה", "אלהים", "אדוכרת", "דיא", "ה״ה", "ו״ה", "יאיר", "ידי״ד", "יד״יד", "יהוצור״יא", "יהו״ה", "יה״יה", "י״ה"]}),
# 6
("ואם ביככא נפשך למיעבד, אמור שם יומא בתקופתא, ואם בליליא בתקופת ליליא: ואם בארעא שם יהו״ה בתקופת יומא, ואם בלילא אמור שם זהירא בתקופת לילא:",
 "וְאִם בְּכוֹכְבָא נַפְשָׁךְ לְמֶעְבַּד אֱמוֹר שֵׁם יוֹמָא בִּתְקוּפְתָא וְאִם בְּלֵילְיָא בִּתְקוּפַת לֵילְיָא וְאִם בְּאַרְעָא שֵׁם אֲדֹנָי בִּתְקוּפַת יוֹמָא וְאִם בְּלֵילְיָא אֱמוֹר שֵׁם זְהִירָא בִּתְקוּפַת לֵילְיָא",
 "Ve-im be-khokhva nafshakh leme'bad, emor shem yoma bi-tkufta, ve-im be-leilya bi-tkufat leilya. Ve-im be-ar'a shem Adonay bi-tkufat yoma, ve-im be-leilya emor shem zehira bi-tkufat leilya.",
 "And if with a star your soul [is] to work, say the name of the day in the season, and if at night, in the season of the night. And if on the earth, the name of YHWH in the season of the day, and if at night, say the name of the shining one in the season of the night.",
 "If you wish to work with a star, say the name of the day for the season, or at night the name for the season of the night. If on the earth, say the name of the Lord for the season by day, and at night the name of the shining one for the season of the night.",
 "From here to the end of the next paragraph the book gives short rules: by day say the name that belongs to the day in that season, by night the name of the night. ביככא is printed so; it is read as בכוכבא, 'with a star'. זהירא, 'the shining one', is probably the moon. The colons are the print's.",
 {"p": True}),
# 7
("ואם חיוא אסור, אמור שם יומא, ואם בלילא אמור שמא דחיותא בתקופת לילא:",
 "וְאִם חֵיוָא אֱסוֹר אֱמוֹר שֵׁם יוֹמָא וְאִם בְּלֵילְיָא אֱמוֹר שְׁמָא דְּחֵיוְתָא בִּתְקוּפַת לֵילְיָא",
 "Ve-im cheiva esor, emor shem yoma, ve-im be-leilya emor shema de-cheivta bi-tkufat leilya.",
 "And if a beast — bind: say the name of the day, and if at night, say the name of the beast in the season of the night.",
 "To bind a wild beast, say the name of the day, or at night the name of the white one for the season of the night.",
 "חיוא, 'beast'. חיורא, 'the white one', again probably the moon. The colon is the print's.",
 {"p": True, "fig": [{"f": "p9c.png", "w": 1200, "h": 116, "cap": "These four paragraphs as printed (Amsterdam 1701): the names are read from worn type, so check them here"}], "nmw": ["דחיותא"]}),
# 8
("ואם ריחשא אסור, אמור שמיה בתקופת יומא, ואם בליליא אמור שמיה בתקופת לילא:",
 "וְאִם רִחְשָׁא אֱסוֹר אֱמוֹר שְׁמֵיהּ בִּתְקוּפַת יוֹמָא וְאִם בְּלֵילְיָא אֱמוֹר שְׁמֵיהּ בִּתְקוּפַת לֵילְיָא",
 "Ve-im richsha esor, emor shmeh bi-tkufat yoma, ve-im be-leilya emor shmeh bi-tkufat leilya.",
 "And if creeping things — bind: say its name in the season of the day, and if at night, say its name in the season of the night.",
 "To bind creeping things, say its name for the season of the day, or at night for the season of the night.",
 "שמיה, 'its name', the name that belongs to the time. The colon is the print's.",
 {"p": True}),
# 9
("ואם אנוש אסור, אמור שמיה בתקופת יומא, ואם בליליא אמור שמיה בתקופת לילה:",
 "וְאִם אֱנָשׁ אֱסוֹר אֱמוֹר שְׁמֵיהּ בִּתְקוּפַת יוֹמָא וְאִם בְּלֵילְיָא אֱמוֹר שְׁמֵיהּ בִּתְקוּפַת לֵילָה",
 "Ve-im enash esor, emor shmeh bi-tkufat yoma, ve-im be-leilya emor shmeh bi-tkufat laila.",
 "And if a man — bind: say its name in the season of the day, and if at night, say its name in the season of the night.",
 "To bind a person, say the name for the season of the day, or at night for the season of the night.",
 "אנוש, 'a man, a person' (Aramaic אנש). The print has a comma after אנוש. The colon is the print's.",
 {"p": True}),
# 10
("ואם אנוש מסור, אמור שמיה בתקופת יומא, ואם בליליא אמור שמיה בתקופת לילא, והוי אמור שמיה דזיהרא בתקופת לילא, ואם שמשא בתקופת יומא:",
 "וְאִם אֱנָשׁ מְסוֹר אֱמוֹר שְׁמֵיהּ בִּתְקוּפַת יוֹמָא וְאִם בְּלֵילְיָא אֱמוֹר שְׁמֵיהּ בִּתְקוּפַת לֵילְיָא וַהֲוֵי אֱמוֹר שְׁמֵיהּ דְּזִיהֲרָא בִּתְקוּפַת לֵילְיָא וְאִם שִׁמְשָׁא בִּתְקוּפַת יוֹמָא",
 "Ve-im enash mesor, emor shmeh bi-tkufat yoma, ve-im be-leilya emor shmeh bi-tkufat leilya, va-havei emor shmeh de-zihara bi-tkufat leilya, ve-im shimsha bi-tkufat yoma.",
 "And if a man — hand over: say its name in the season of the day, and if at night, say its name in the season of the night; and be [sure to] say the name of the brightness in the season of the night, and if the sun, in the season of the day.",
 "To hand a person over, say the name for the season of the day, or at night for the season of the night; and be sure to say the name of the bright one [the moon] at night, and of the sun by day.",
 "מסור, 'hand over, deliver', against אסור, 'bind', in the paragraph before. זיהרא, 'brightness', the moon; שמשא, 'the sun'. The colon is the print's.",
 {"p": True}),
# 11
("ואלין אינון מלאכיא דמשמשין בתקופה קמייתא סמ״אל וענ״אל וגנשור״אש, ושום שריהון דממנין עליהון או כססר:",
 "וְאִלֵּין אִנּוּן מַלְאֲכַיָּא דִּמְשַׁמְּשִׁין בִּתְקוּפָה קַמַּיְתָא סַמָּאֵל וַעֲנָאֵל וְגַנְשׁוּרָאשׁ וְשׁוּם שָׂרֵיהוֹן דִּמְמַנִּין עֲלֵיהוֹן אוֹ כַּסְסַר",
 "Ve-ilein inun malakhaya di-mshamshin bi-tkufa kamaita Samael va-Anael ve-Ganshurash, ve-shum sareihon di-mmanin aleihon O Kassar.",
 "And these are the angels who serve in the first season: Samael and Anael and Ganshurash; and the name of their princes who are appointed over them: O Kassar.",
 "These are the angels who serve in the first season: Samael, Anael and Ganshurash; and the prince set over them is O Kassar.",
 "Now the book lists the angels who serve each season by day and by night, beginning, like part 4, with Samael, Anael and Ganshurash. ממנין, 'appointed'. או כססר may be one name (the print has a space); it is not found elsewhere. The colon is the print's.",
 {"p": True}),
# 12
("ואלין אינון דמשמשין בד׳ תקופתא, בר מן אלין לא תעביד, בר מן אלין לא תצלח:",
 "וְאִלֵּין אִנּוּן דִּמְשַׁמְּשִׁין בְּאַרְבַּע תְּקוּפָתָא בַּר מִן אִלֵּין לָא תַעְבֵּיד בַּר מִן אִלֵּין לָא תַצְלַח",
 "Ve-ilein inun di-mshamshin be-arba tkufata, bar min ilein la ta'beid, bar min ilein la tatslach.",
 "And these are those who serve in the four seasons: apart from these you shall not work; apart from these you shall not succeed.",
 "These are the ones who serve in the four seasons: do nothing without them, for without them you will not succeed.",
 "בד׳ תקופתא, 'in the four seasons'; ד׳ is the letter-numeral 4, said ארבע. בר מן, 'apart from, without'. The colon is the print's.",
 {"p": True}),
# 13
("ואלין דמשמשין בתקופה שנייה סימו״אל צדקי״אל וענאל, ושם שרהון אבי״ר אבירים, בר מן אלין לא תעביד בתקופת ב׳, ואם תעביד לא תצלח:",
 "וְאִלֵּין דִּמְשַׁמְּשִׁין בִּתְקוּפָה שְׁנִיָּה סִימוּאֵל צַדְקִיאֵל וְעַנָּאֵל וְשֵׁם שָׂרְהוֹן אֲבִיר אַבִּירִים בַּר מִן אִלֵּין לָא תַעְבֵּיד בִּתְקוּפַת שְׁתַּיִם וְאִם תַּעְבֵּיד לָא תַצְלַח",
 "Ve-ilein di-mshamshin bi-tkufa shniya Simuel Tsadkiel ve-Ana'el, ve-shem sarhon Avir Abirim, bar min ilein la ta'beid bi-tkufat shtayim, ve-im ta'beid la tatslach.",
 "And these who serve in the second season: Simuel, Tsadkiel and Anael; and the name of their prince: Avir Abirim; apart from these you shall not work in season two, and if you work, you shall not succeed.",
 "The ones who serve in the second season are Simuel, Tsadkiel and Anael, and their prince is Avir Abirim. Do nothing in the second season without them; if you do, you will not succeed.",
 "ב׳ is the letter-numeral 2. Simuel is probably the Gamliel or Nemuel of the earlier lists, and Anael their Aniel. The colon is the print's.",
 {"p": True, "nmw": ["אבירים", "אבי״ר", "וענאל", "סימו״אל", "צדקי״אל"]}),
# 14
("ואלין אינון מלאכייא דמשמשין בתקופה שלישית ברקי״אל אורמדי״אל וגברי״אל, ושריהון א״ל בר״א או״ר, בר מן אלין לא תעביד, כי לא תצלח:",
 "וְאִלֵּין אִנּוּן מַלְאֲכַיָּא דִּמְשַׁמְּשִׁין בִּתְקוּפָה שְׁלִישִׁית בַּרְקִיאֵל אוּרְמְדִיאֵל וְגַבְרִיאֵל וְשָׂרֵיהוֹן אֵל בָּרָא אוֹר בַּר מִן אִלֵּין לָא תַעְבֵּיד כִּי לָא תַצְלַח",
 "Ve-ilein inun malakhaya di-mshamshin bi-tkufa shlishit Barkiel Urmediel ve-Gavriel, ve-sareihon El Bara Or, bar min ilein la ta'beid, ki la tatslach.",
 "And these are the angels who serve in the third season: Barkiel, Urmediel and Gabriel; and their prince: El Bara Or; apart from these you shall not work, for you shall not succeed.",
 "The angels who serve in the third season are Barkiel, Urmediel and Gabriel, and their prince is El Bara Or. Do nothing without them, for you will not succeed.",
 "Barkiel, from ברק, 'lightning'. El Bara Or, 'God created light', as in part 5. The colon is the print's.",
 {"p": True}),
# 15
("ואלין אינון מלאכיא דמשמשין בתקופה ד׳ אורי״אל ברי״אל כרבי״אל, ושרהון דברה״מא, בר מן אלין לא תעביד, ואם תעביד לא תצלח:",
 "וְאִלֵּין אִנּוּן מַלְאֲכַיָּא דִּמְשַׁמְּשִׁין בִּתְקוּפָה אַרְבַּע אוּרִיאֵל בָּרִיאֵל כְּרוּבִיאֵל וְשָׂרְהוֹן דְּבַרְהַמָּא בַּר מִן אִלֵּין לָא תַעְבֵּיד וְאִם תַּעְבֵּיד לָא תַצְלַח",
 "Ve-ilein inun malakhaya di-mshamshin bi-tkufa arba Uriel Bariel Keruviel, ve-sarhon Devarhama, bar min ilein la ta'beid, ve-im ta'beid la tatslach.",
 "And these are the angels who serve in season four: Uriel, Bariel, Keruviel; and their prince: Devarhama; apart from these you shall not work, and if you work, you shall not succeed.",
 "The angels who serve in the fourth season are Uriel, Bariel and Keruviel, and their prince is Devarhama. Do nothing without them; if you do, you will not succeed.",
 "ד׳ is the letter-numeral 4. Keruviel, from כרוב, 'cherub'. The colon is the print's.",
 {"p": True}),
# 16
("ואלין אינון מלאכייא דמשמשין בלילות בתקופה ראשונה שעגין תרוץ שרג״מן שכר״מן, ושם שריהו״ן עש״אל, ושם סיהרא לבר״נית, באלין מלאכין עבוד בלילי התקופה ראשונה:",
 "וְאִלֵּין אִנּוּן מַלְאֲכַיָּא דִּמְשַׁמְּשִׁין בְּלֵילוֹת בִּתְקוּפָה רִאשׁוֹנָה שַׁעְגִּין תַרוֹץ שַׁרְגְּמָן שַׁכַּרְמָן וְשֵׁם שָׂרֵיהוֹן עַשְׂאֵל וְשֵׁם סִיהֲרָא לְבַרְנִית בְּאִלֵּין מַלְאָכִין עֲבֵיד בְּלֵילֵי הַתְּקוּפָה רִאשׁוֹנָה",
 "Ve-ilein inun malakhaya di-mshamshin be-leilot bi-tkufa rishona Sha'gin Tarots Shargman Shakarman, ve-shem sareihon Asael, ve-shem sihara Levarnit, be-ilein malakhin aveid be-leilei ha-tkufa rishona.",
 "And these are the angels who serve in the nights in the first season: Sha'gin, Tarots, Shargman, Shakarman; and the name of their prince: Asael; and the name of the moon: Levarnit; with these angels work in the nights of the first season.",
 "The angels who serve on the nights of the first season are Sha'gin, Tarots, Shargman and Shakarman; their prince is Asael, and the name of the moon is Levarnit. Work with these angels on the nights of the first season.",
 "Now the angels of the nights. סיהרא, 'the moon' (Aramaic). שריהו״ן is printed with gershayim. The colon is the print's.",
 {"p": True, "fig": [{"f": "p9e.png", "w": 1200, "h": 253, "cap": "These four paragraphs as printed (Amsterdam 1701): the names are read from worn type, so check them here"}], "nmw": ["לבר״נית", "עש״אל", "שכר״מן", "שעגין", "שרג״מן", "שריהו״ן", "תרוץ"]}),
# 17
("ואלין אינון דממנן על לילות השנית אשוש״אל אטרר״מן שחק״נך, ושרי״הון לברמ״ק, ושם סיהרא אולי״אר:",
 "וְאִלֵּין אִנּוּן דִּמְמַנָּן עַל לֵילוֹת הַשֵּׁנִית אֲשׁוּשְׁאֵל אַטְרַרְמָן שַׁחַקְנָךְ וְשָׂרֵיהוֹן לְבַרְמַק וְשֵׁם סִיהֲרָא אוּלְיָאר",
 "Ve-ilein inun di-mmanan al leilot ha-shenit Ashushel Atrarman Shachaknakh, ve-sareihon Levarmak, ve-shem sihara Ulyar.",
 "And these are those appointed over the nights of the second: Ashushel, Atrarman, Shachaknakh; and their prince: Levarmak; and the name of the moon: Ulyar.",
 "Those set over the nights of the second season are Ashushel, Atrarman and Shachaknakh; their prince is Levarmak, and the name of the moon is Ulyar.",
 "The colon is the print's.",
 {"p": True, "nmw": ["אולי״אר", "אטרר״מן", "אשוש״אל", "ושרי״הון", "לברמ״ק", "שחק״נך"]}),
# 18
("ואלין אינון מלאכין דממנן על לילות השלישי׳ פלאים ותרור״גל שתנשר״ון, ושריהו״ן פני״אל, ושם סיהרא יר״ח:",
 "וְאִלֵּין אִנּוּן מַלְאָכִין דִּמְמַנָּן עַל לֵילוֹת הַשְּׁלִישִׁית פְּלָאִים וְתַרְוְרְגַל שְׁתַנְשְׁרוֹן וְשָׂרֵיהוֹן פְּנִיאֵל וְשֵׁם סִיהֲרָא יָרֵחַ",
 "Ve-ilein inun malakhin di-mmanan al leilot ha-shlishit Pla'im ve-Tarvergal Shetanshron, ve-sareihon Peniel, ve-shem sihara Yare'ach.",
 "And these are the angels appointed over the nights of the third: Pla'im and Tarvergal, Shetanshron; and their prince: Peniel; and the name of the moon: Yare'ach.",
 "The angels set over the nights of the third season are Pla'im, Tarvergal and Shetanshron; their prince is Peniel, and the name of the moon is Yare'ach.",
 "השלישי׳ is abbreviated in the print. Peniel, 'face of God', is the place where Jacob wrestled (Gen 32:31). ירח is the ordinary Hebrew word for the moon, here given as its name for the season. The colon is the print's.",
 {"p": True, "nmw": ["ושריהו״ן", "ותרור״גל", "יר״ח", "פלאים", "פני״אל", "שתנשר״ון"]}),
# 19
("ואלין אינון מלאכין דממנן על לילות הרביעית אשגר״ון רדופי״אל שד״ר לי״רי, ושם שרהון גדיאל שהרין:",
 "וְאִלֵּין אִנּוּן מַלְאָכִין דִּמְמַנָּן עַל לֵילוֹת הָרְבִיעִית אַשְׁגְּרוֹן רְדוּפִיאֵל שְׁדַר לִירִי וְשֵׁם שָׂרְהוֹן גְּדִיאֵל שַׁהֲרִין",
 "Ve-ilein inun malakhin di-mmanan al leilot ha-revi'it Ashgron Redufiel Shedar Liri, ve-shem sarhon Gedi'el Shaharin.",
 "And these are the angels appointed over the nights of the fourth: Ashgron, Redufiel, Shedar, Liri; and the name of their prince: Gediel; Shaharin.",
 "The angels set over the nights of the fourth season are Ashgron, Redufiel, Shedar and Liri; their prince is Gediel, [and the moon is] Shaharin.",
 "The words 'and the name of the moon' seem to have dropped out before שהרין, which looks like סיהרא, 'moon'. The colon is the print's.",
 {"p": True, "nmw": ["אשגר״ון", "גדיאל", "לי״רי", "רדופי״אל", "שהרין", "שד״ר"]}),
# 20
("אלין שמהתא המשמשין בארבע תקופות: תקופה קמייתא בטל״ה בש״ור בתאומ״ים, מתקרי שמיה דשמשא או״ר במפטר״יה; תקופה שנית בסרטן באריה בבתולה, מתקרי שמיה דשמשא אכתמים;",
 "אִלֵּין שְׁמָהָתָא הַמְשַׁמְּשִׁין בְּאַרְבַּע תְּקוּפוֹת תְּקוּפָה קַמַּיְתָא בְּטָלֶה בְּשׁוֹר בִּתְאוֹמִים מִתְקְרֵי שְׁמֵיהּ דְּשִׁמְשָׁא אוֹר בְּמַפְטַרְיָה תְּקוּפָה שֵׁנִית בְּסַרְטָן בְּאַרְיֵה בִּבְתוּלָה מִתְקְרֵי שְׁמֵיהּ דְּשִׁמְשָׁא אַכְתְּמִים",
 "Ilein shmahata ha-meshamshin be-arba tkufot: tkufa kamaita be-Tale be-Shor bi-Te'omim, mitkrei shmeh de-shimsha Or Be-maftarya; tkufa shenit be-Sartan be-Arye bi-Vtula, mitkrei shmeh de-shimsha Akhtemim;",
 "These [are] the names that serve in the four seasons: the first season, in Aries, in Taurus, in Gemini: the name of the sun is called Or Be-maftarya; the second season, in Cancer, in Leo, in Virgo: the name of the sun is called Akhtemim;",
 "These are the names that serve in the four seasons. In the first season, Aries, Taurus and Gemini, the sun is called Or Be-maftarya; in the second, Cancer, Leo and Virgo, it is called Akhtemim;",
 "A table of the sun's names by season, with the signs of each season (as in part 3, but here complete). שמהתא, 'names' (Aramaic); מתקרי, 'is called'. The signs are printed with gershayim in the first season only. The print has שמהרתא for שמהתא.",
 {"p": True}),
# 21
("תקופה שלישית במאזנים בעקרב בקשת, מתקרא שמיה דשמשא אבריאור; תקופה רביעית בגדי דלי דגים, ומתקרי שמיה דשמשא עסקר״ון:",
 "תְּקוּפָה שְׁלִישִׁית בְּמֹאזְנַיִם בְּעַקְרָב בְּקֶשֶׁת מִתְקְרֵא שְׁמֵיהּ דְּשִׁמְשָׁא אַבְרִיאוֹר תְּקוּפָה רְבִיעִית בִּגְדִי דְּלִי דָּגִים וּמִתְקְרֵי שְׁמֵיהּ דְּשִׁמְשָׁא עַסְקְרוֹן",
 "tkufa shlishit be-Moznayim be-Akrav be-Keshet, mitkre shmeh de-shimsha Avri'or; tkufa revi'it bi-Gdi Dli Dagim, u-mitkrei shmeh de-shimsha Askron.",
 "the third season, in Libra, in Scorpio, in Sagittarius: the name of the sun is called Avri'or; the fourth season, in Capricorn, Aquarius, Pisces: and the name of the sun is called Askron.",
 "in the third, Libra, Scorpio and Sagittarius, it is called Avri'or; and in the fourth, Capricorn, Aquarius and Pisces, it is called Askron.",
 "עקרב, 'scorpion', Scorpio; קשת, 'bow', Sagittarius; דלי, 'bucket', Aquarius. Avri'or contains אור, 'light'. דגים is printed with a letter like resh and read so. The colon is the print's.",
 {"nmw": ["אבריאור", "עסקר״ון"]}),
# 22
("ואלין שמות ארבעת לשמים בכל תקופה ותקופה: בתקופה ראשונה אס״ון או״ר, בשנייה רום רקיע, בשלישית מפי״ין נוג״ה, ברביעית שח״ק מע״ון:",
 "וְאִלֵּין שֵׁמוֹת אַרְבַּעַת לַשָּׁמַיִם בְּכָל תְּקוּפָה וּתְקוּפָה בִּתְקוּפָה רִאשׁוֹנָה אַסְוֹן אוֹר בַּשְּׁנִיָּה רוּם רָקִיעַ בַּשְּׁלִישִׁית מַפְיִין נֹגַהּ בָּרְבִיעִית שַׁחַק מָעוֹן",
 "Ve-ilein shemot arba'at la-shamayim be-khol tkufa u-tkufa: bi-tkufa rishona Asvon Or, ba-shniya Rum Raki'a, ba-shlishit Mafyin Noga, ba-revi'it Shachak Ma'on.",
 "And these [are] four names for the heavens in each and every season: in the first season Asvon Or, in the second Rum Raki'a, in the third Mafyin Noga, in the fourth Shachak Ma'on.",
 "These are the four names of the heavens, one for each season: in the first Asvon Or, in the second Rum Raki'a, in the third Mafyin Noga, in the fourth Shachak Ma'on.",
 "Several of these are names of the heavens in rabbinic tradition: רקיע, 'firmament', שחקים, 'skies', and מעון, 'dwelling', are three of the seven heavens of the Talmud (Hagigah 12b); רום, 'height'; נוגה, 'brightness'. The colon is the print's.",
 {"p": True}),
# 23
("אלה הם שמות השמים בתקופתיהם, אם לעשות דבר, דבר שם השמים בתחלת כל תקופה ותקופה:",
 "אֵלֶּה הֵם שְׁמוֹת הַשָּׁמַיִם בִּתְקוּפוֹתֵיהֶם אִם לַעֲשׂוֹת דָּבָר דַּבֵּר שֵׁם הַשָּׁמַיִם בִּתְחִלַּת כָּל תְּקוּפָה וּתְקוּפָה",
 "Ele hem shemot ha-shamayim bi-tkufoteihem, im la'asot davar, daber shem ha-shamayim bi-tchilat kol tkufa u-tkufa.",
 "These are the names of the heavens in their seasons: if [you wish] to do a thing, speak the name of the heavens at the beginning of each and every season.",
 "These are the names of the heavens for their seasons. If you want to do something, say the name of the heavens at the start of each season.",
 "Back to Hebrew. The heading-words אלה הם, 'these are', stand large in the margin of the print, as do ואלין and ושם רוח in the paragraphs around. The colon is the print's.",
 {"p": True}),
# 24
("אלה הם שמות הארץ בארבע תקופו׳ השנה: בתקופה ראשונ׳ ממ״מן, בב׳ יבשה, בג חבל, ב״ד ה״ד הרום:",
 "אֵלֶּה הֵם שְׁמוֹת הָאָרֶץ בְּאַרְבַּע תְּקוּפוֹת הַשָּׁנָה בִּתְקוּפָה רִאשׁוֹנָה מַמְמָן בַּשְּׁנִיָּה יַבָּשָׁה בַּשְּׁלִישִׁית תֵּבֵל בָּרְבִיעִית הַד הַדּוֹם",
 "Ele hem shemot ha-arets be-arba tkufot ha-shana: bi-tkufa rishona Mamman, ba-shniya Yabasha, ba-shlishit Tevel, ba-revi'it Had Hadom.",
 "These are the names of the earth in the four seasons of the year: in the first season Mamman, in the second Yabasha, in the third Tevel, in the fourth Had Hadom.",
 "These are the names of the earth in the four seasons of the year: in the first Mamman, in the second Yabasha (dry land), in the third Tevel (world), in the fourth Had Hadom.",
 "The names of the earth promised in part 3. יבשה, 'dry land' (Gen 1:9), and תבל, 'world', are biblical names for the earth; חבל is printed so and read as תבל (het for tav). הרום is read as הדום, 'footstool', from Isa 66:1, 'the earth is my footstool' (וְהָאָרֶץ הֲדֹם רַגְלָי). The numbers are letter-numerals: בב׳ 'in the 2nd', בג (printed without its mark) 'in the 3rd', ב״ד 'in the 4th', said as ordinals. The colon is the print's.",
 {"p": True}),
# 25
("אלה הם שמות ארבע רוחות העול׳ בתקופתיה׳: בתקופה ראשונ׳ אבכ״רן, ב׳ קהרבך, ג׳ גבריאל, ד׳ ארטריאל:",
 "אֵלֶּה הֵם שְׁמוֹת אַרְבַּע רוּחוֹת הָעוֹלָם בִּתְקוּפוֹתֵיהֶם בִּתְקוּפָה רִאשׁוֹנָה אַבְכַּרְן שְׁנִיָּה קַהַרְבָּך שְׁלִישִׁית גַּבְרִיאֵל רְבִיעִית אַרְטְרִיאֵל",
 "Ele hem shemot arba ruchot ha-olam bi-tkufoteihem: bi-tkufa rishona Avkarn, shniya Kaharbakh, shlishit Gavriel, revi'it Artriel.",
 "These are the names of the four winds of the world in their seasons: in the first season Avkarn, second Kaharbakh, third Gabriel, fourth Artriel.",
 "These are the names of the four winds of the world for their seasons: in the first Avkarn, in the second Kaharbakh, in the third Gabriel, in the fourth Artriel.",
 "העול׳ and בתקופתיה׳ are abbreviated in the print. ב׳, ג׳, ד׳ are letter-numerals (2nd, 3rd, 4th), said as ordinals. Gabriel and Artriel are printed with the אל ligature. The colon is the print's.",
 {"p": True, "nmw": ["אבכ״רן", "ארטריאל", "גבריאל", "קהרבך"]}),
# 26
("ושם רוח צפון בתקופותיהם: בתקופה ראשונה אמו״נה, בתקופה ב׳ אבר״ין, בג׳ גולגדוד, ב״ד דספור:",
 "וְשֵׁם רוּחַ צָפוֹן בִּתְקוּפוֹתֵיהֶם בִּתְקוּפָה רִאשׁוֹנָה אֱמוּנָה בִּתְקוּפָה שְׁנִיָּה אַבְרִין בַּשְּׁלִישִׁית גוֹלְגְּדוֹד בָּרְבִיעִית דַּסְפּוֹר",
 "Ve-shem ruach tsafon bi-tkufoteihem: bi-tkufa rishona Emuna, bi-tkufa shniya Avrin, ba-shlishit Golgdod, ba-revi'it Daspor.",
 "And the name of the north wind in their seasons: in the first season Emuna, in season two Avrin, in the third Golgdod, in the fourth Daspor.",
 "The names of the north wind by season: in the first Emuna, in the second Avrin, in the third Golgdod, in the fourth Daspor.",
 "Emuna is the Hebrew word for 'faith'. ב׳, בג׳, ב״ד are letter-numerals (2nd, 3rd, 4th). The colon is the print's. The print has כד for ב״ד.",
 {"p": True, "nmw": ["אבר״ין", "אמו״נה", "ב״ד", "דספור", "גולגדוד"]}),
# 27
("ושם רוח מזרח בתקופה ראשונה אכבר״ון, בשנייה קרב״ך, בשלישי׳ אבר״ות, ברביעית בגיר״תו:",
 "וְשֵׁם רוּחַ מִזְרָח בִּתְקוּפָה רִאשׁוֹנָה אַכְבְּרוֹן בַּשְּׁנִיָּה קַרְבָּךְ בַּשְּׁלִישִׁית אַבְרוֹת בָּרְבִיעִית בַּגִּירְתּוֹ",
 "Ve-shem ruach mizrach bi-tkufa rishona Akhbron, ba-shniya Karbakh, ba-shlishit Avrot, ba-revi'it Bagirto.",
 "And the name of the east wind: in the first season Akhbron, in the second Karbakh, in the third Avrot, in the fourth Bagirto.",
 "The east wind: in the first season Akhbron, in the second Karbakh, in the third Avrot, in the fourth Bagirto.",
 "בשלישי׳ is abbreviated in the print. The colon is the print's.",
 {"p": True}),
# 28
("ושם רוח מערב בתקופה ראשונה מחנ״ים, בשנייה סנו״ר, בשלישית זרז״ור, ברביעית דרי״אור:",
 "וְשֵׁם רוּחַ מַעֲרָב בִּתְקוּפָה רִאשׁוֹנָה מַחֲנַיִם בַּשְּׁנִיָּה סִנּוֹר בַּשְּׁלִישִׁית זַרְזוֹר בָּרְבִיעִית דְּרִיאוֹר",
 "Ve-shem ruach ma'arav bi-tkufa rishona Machanayim, ba-shniya Sinor, ba-shlishit Zarzor, ba-revi'it Deri'or.",
 "And the name of the west wind: in the first season Machanayim, in the second Sinor, in the third Zarzor, in the fourth Deri'or.",
 "The west wind: in the first season Machanayim, in the second Sinor, in the third Zarzor, in the fourth Deri'or.",
 "Some are ordinary words: מחנים, 'two camps' (the place Jacob named after meeting angels, Gen 32:3); כנור, 'lyre'; זרזור, 'starling'. The colon is the print's.",
 {"p": True, "nmw": ["דרי״אור", "זרז״ור", "סנו״ר", "מחנ״ים"]}),
# 29
("ושם רוח דרום בתקופה ראשונה מנש״ור, בשנייה אלפר״ון, בשלישית מתני״אל, ברביעית תמה״ור:",
 "וְשֵׁם רוּחַ דָּרוֹם בִּתְקוּפָה רִאשׁוֹנָה מַנְשׁוֹר בַּשְּׁנִיָּה אַלְפְּרוֹן בַּשְּׁלִישִׁית מַתְנִיאֵל בָּרְבִיעִית תַּמְהוֹר",
 "Ve-shem ruach darom bi-tkufa rishona Manshor, ba-shniya Alpron, ba-shlishit Matniel, ba-revi'it Tamhor.",
 "And the name of the south wind: in the first season Manshor, in the second Alpron, in the third Matniel, in the fourth Tamhor.",
 "The south wind: in the first season Manshor, in the second Alpron, in the third Matniel, in the fourth Tamhor.",
 "The colon is the print's.",
 {"p": True}),
# 30
("ואלה שמות שרי הכוכבים המשרתים בכל המעונים ומשרתים בשבעה מעוני רום: שבתי, צדק, מאדים, חמה, נוגה, ככב, לבנה:",
 "וְאֵלֶּה שְׁמוֹת שָׂרֵי הַכּוֹכָבִים הַמְשָׁרְתִים בְּכָל הַמְּעוֹנִים וּמְשָׁרְתִים בְּשִׁבְעָה מְעוֹנֵי רוּם שַׁבְּתַאי צֶדֶק מַאְדִּים חַמָּה נֹגַהּ כּוֹכָב לְבָנָה",
 "Ve-ele shemot sarei ha-kokhavim ha-meshartim be-khol ha-me'onim u-meshartim be-shiv'a me'onei rum: Shabtai, Tsedek, Ma'adim, Chama, Noga, Kokhav, Levana.",
 "And these are the names of the princes of the stars that serve in all the dwellings and serve in the seven dwellings of the height: Saturn, Jupiter, Mars, Sun, Venus, Mercury, Moon.",
 "These are the names of the rulers of the stars who serve in all the heavens, in the seven dwellings on high: Saturn, Jupiter, Mars, the Sun, Venus, Mercury and the Moon.",
 "The seven planets of ancient astronomy, in their Hebrew names and their traditional order from the outermost in: שבתי Saturn, צדק Jupiter, מאדים Mars, חמה the Sun, נוגה Venus, כוכב Mercury, לבנה the Moon. The print sets them in large type across the page. The next paragraph, the seventh heaven and its planet and angel, runs onto the next leaf and begins part 7.",
 {"p": True}),
]

NOT_NAMES = {"סרט״ן", "בטל״ה", "בש״ור", "בתאומ״ים"}
EXTRA = {"דרפס", "בחמרא", "קתותיאל", "והאין", "ארוכרת", "יאיר", "אהי״ה", "אלהים", "דיא",
         "או", "כססר", "אבירים", "שעגין", "תרוין", "פלאים", "שהרין", "אכתמים", "אבריאור", "רום", "רקיע",
         "יבשה", "חבל", "הרום", "קהרבן", "גבריאל", "ארטריאל", "נולגדור", "דספור", "זהירא", "דחיורא", "דזיהרא"}
for _k, _u in enumerate(U):
    _w = [x for x in _re.findall(r"[א-ת׳״]+", _u[0])
          if (("״" in x and x not in NOT_NAMES) or x in EXTRA) and not (_k + 1 == 30 and x == "רום")]
    _fl = dict(_u[6])
    if _k + 1 in FIG:
        _fl["fig"] = FIG[_k + 1]
    if _w:
        _fl["nmw"] = sorted(set(_w))
    U[_k] = _u[:6] + (_fl,)
