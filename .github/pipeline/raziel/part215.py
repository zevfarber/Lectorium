# raziel-215: scan p. 44 lines 5-11 (fol. 22b). The princes over the months and the number of angels with each; Tevet and Shevat are not in the print. The prince of Adar is named for blessing, with angels named for good; Adar was Mordecai's month of blessing.
EMEND = []
NOTE_N = "The prince's name is a magical name read from the print; its vowels are our guess."
def m(name, nv, ntr, month, mv, mtr, men, num, numv, numtr, numen, ang, angv, angtr, prep="על", extra=""):
    pv = {"על": ("עַל", "al", "over")}.get(prep, (prep, prep, prep))
    if prep == "על":
        t = f"{name} נשיא על {month} ועמו {num} {ang};"
        v = f"{nv} נָשִׂיא עַל {mv} וְעִמּוֹ {numv} {angv}"
        tr = f"{ntr} nasi al {mtr} ve-immo {numtr} {angtr};"
    else:
        t = f"{name} נשיא {month} ועמו {num} {ang};"
        v = f"{nv} נָשִׂיא {mv} וְעִמּוֹ {numv} {angv}"
        tr = f"{ntr} nasi {mtr} ve-immo {numtr} {angtr};"
    ntr_en = ntr.replace("-", " ") if False else ntr
    l = f"{ntr_en}, prince over {men}, and with him {numen} angels;"
    i = f"{ntr_en} is prince over {men}, with {numen} angels under him;"
    n = NOTE_N + (" " + extra if extra else "")
    return (t, v, tr, l, i, n, {"nmw": name.split()})

U = [
("ובו מלאכי׳ על החדשים:",
 "וּבוֹ מַלְאָכִים עַל הֶחֳדָשִׁים",
 "U-vo mal'akhim al he-chodashim:",
 "And in it, angels over the months:",
 "The book also names the angels set over the months:",
 "Each month has a prince with a band of angels. The list runs from Nisan, the first month of the Bible's reckoning, but Tevet and Shevat are missing from the print.",
 {}),
m("שפיע״אל", "שְׁפִיעִאֵל", "Shefi'el", "חדש ניסן", "חֹדֶשׁ נִיסָן", "chodesh Nisan", "the month of Nisan", "ל״ו", "שְׁלֹשִׁים-וְשִׁשָּׁה", "sheloshim-ve-shisha", "thirty-six", "מלכים", "מַלְאָכִים", "mal'akhim",
  extra="The print has מלכים, 'kings', here; we read מלאכים, 'angels', as in every other line."),
m("רגהי״אל", "רַגְהִיאֵל", "Raghi'el", "אייר", "אִיָּר", "Iyyar", "Iyyar", "מ״ג", "אַרְבָּעִים-וּשְׁלֹשָׁה", "arba'im-u-shelosha", "forty-three", "מלאכים", "מַלְאָכִים", "mal'akhim"),
m("ארינא״ור", "אֲרִינָאוֹר", "Arinaor", "סיון", "סִיוָן", "Sivan", "Sivan", "ס״ח", "שִׁשִּׁים-וּשְׁמוֹנָה", "shishim-u-shemona", "sixty-eight", "מלאכים", "מַלְאָכִים", "mal'akhim"),
m("תע״ץ בו״ן", "תַּעַץ בּוֹן", "Ta'ats Bon", "תמוז", "תַּמּוּז", "Tammuz", "Tammuz", "כ״ח", "עֶשְׂרִים-וּשְׁמוֹנָה", "esrim-u-shemona", "twenty-eight", "מלאכי׳", "מַלְאָכִים", "mal'akhim"),
m("תח״ר גא״ר", "תַּחַר גָּאַר", "Tachar Ga'ar", "אב", "אָב", "Av", "Av", "כ״ט", "עֶשְׂרִים-וְתִשְׁעָה", "esrim-ve-tish'a", "twenty-nine", "מלאכים", "מַלְאָכִים", "mal'akhim"),
m("מור״אל", "מוֹרְאֵל", "Mor'el", "אלול", "אֱלוּל", "Elul", "Elul", "כ״ט", "עֶשְׂרִים-וְתִשְׁעָה", "esrim-ve-tish'a", "twenty-nine", "מלאכי׳", "מַלְאָכִים", "mal'akhim"),
m("פחדר״ון", "פַּחְדְּרוֹן", "Pachderon", "תשרי", "תִּשְׁרֵי", "Tishrei", "Tishrei", "כ״ט", "עֶשְׂרִים-וְתִשְׁעָה", "esrim-ve-tish'a", "twenty-nine", "מלאכים", "מַלְאָכִים", "mal'akhim"),
m("לרב״ג", "לַרְבָּג", "Larbag", "מרחשוון", "מַרְחֶשְׁוָן", "Marcheshvan", "Marheshvan", "כ״ז", "עֶשְׂרִים-וְשִׁבְעָה", "esrim-ve-shiv'a", "twenty-seven", "מלאכים", "מַלְאָכִים", "mal'akhim"),
m("ארבגד״ור", "אַרְבַּגְדּוֹר", "Arbagdor", "לכסליו", "לְכִסְלֵו", "le-Khislev", "Kislev", "כ״ט", "עֶשְׂרִים-וְתִשְׁעָה", "esrim-ve-tish'a", "twenty-nine", "מלאכים", "מַלְאָכִים", "mal'akhim", prep=""),
m("אדררי״אל", "אַדְרְרִיאֵל", "Adreri'el", "אדר", "אֲדָר", "Adar", "Adar", "כ״ח", "עֶשְׂרִים-וּשְׁמוֹנָה", "esrim-u-shemona", "twenty-eight", "מלאכי׳", "מַלְאָכִים", "mal'akhim",
  extra="The next sentence calls the prince of Adar Abrakhiel; the name printed here may be a corruption of it."),
("לפי שהנשיא נקרא אברכי״אל, לשון ברכה, תחתיו מלאכי׳ הנקראים בטוב, כגון רומי״אל חרשי״אל טפרי״אל שלמי״אל מלכי״אל וכל כיוצא בהם.",
 "לְפִי שֶׁהַנָּשִׂיא נִקְרָא אַבְרְכִיאֵל לְשׁוֹן בְּרָכָה תַּחְתָּיו מַלְאָכִים הַנִּקְרָאִים בְּטוֹב כְּגוֹן רוּמִיאֵל חַרְשִׁיאֵל טַפְרִיאֵל שְׁלֻמִיאֵל מַלְכִּיאֵל וְכָל כַּיּוֹצֵא בָּהֶם",
 "Lefi she-ha-nasi nikra Avrekhi'el, leshon berakha, tachtav mal'akhim ha-nikra'im be-tov, kegon Rumi'el Charshi'el Tafri'el Shelumi'el Malki'el ve-khol ka-yotse bahem.",
 "Because the prince is called Abrakhiel, a term for blessing, under him are angels called by good, such as Rumiel, Harshiel, Tafriel, Shelumiel, Malkiel and all like them.",
 "Because the prince is called Abrakhiel, from berakha, 'blessing', the angels under him have names of good omen: Rumiel, Harshiel, Tafriel, Shelumiel, Malkiel and the like.",
 "Several of these names carry a meaning: Rumiel 'exalted', Shelumiel 'peace', Malkiel 'king'. Harshiel and Tafriel are not clear to us; their vowels are a guess.",
 {"nmw": ["אברכי״אל", "רומי״אל", "חרשי״אל", "טפרי״אל", "שלמי״אל", "מלכי״אל"]}),
("הרים הקב״ה והוריד מרדכי בחדש אדר, ואסתר חן וחסד, וספר הזכרונות, ובא לשלום למרדכי, והיה משנה למלך, ונתן ברכות למלך הכבוד.",
 "הֵרִים הַקָּדוֹשׁ-בָּרוּךְ-הוּא וְהוֹרִיד מָרְדֳּכַי בְּחֹדֶשׁ אֲדָר וְאֶסְתֵּר חֵן וָחֶסֶד וְסֵפֶר הַזִּכְרוֹנוֹת וּבָא לְשָׁלוֹם לְמָרְדֳּכַי וְהָיָה מִשְׁנֶה לַמֶּלֶךְ וְנָתַן בְּרָכוֹת לְמֶלֶךְ הַכָּבוֹד",
 "Herim ha-kadosh-barukh-hu ve-horid Mordekhai be-chodesh Adar, ve-Ester chen va-chesed, ve-sefer ha-zikhronot, u-va le-shalom le-Mordekhai, ve-haya mishne la-melekh, ve-natan berakhot le-melekh ha-kavod.",
 "The Holy One, blessed be He, raised and brought down; Mordecai in the month of Adar, and Esther grace and kindness, and the book of records, and it came to peace for Mordecai, and he was second to the king, and he gave blessings to the King of Glory.",
 "In Adar the Holy One raised up and cast down: Mordecai rose, Esther found grace and favour, the book of records was read, all ended in peace for Mordecai, who became second to the king and gave blessings to the King of Glory.",
 "The month's blessing is shown from the book of Esther: Esther won 'grace and kindness' (Esther 2:17), the king's 'book of records' was read (6:1), Mordecai 'spoke peace' and was 'second to the king' (10:3). The sentence is a string of catchwords; the idiomatic line fills in what they point to.",
 {}),
]
# readings corrected from the clearer Penn copy: (unit index, field, text)
for _i, _f, _s in [
    (3, 0, "ארינא״ור נשיא על סיון ועמו ס״ה מלאכים;"),
    (3, 1, "אֲרִינָאוֹר נָשִׂיא עַל סִיוָן וְעִמּוֹ שִׁשִּׁים-וַחֲמִשָּׁה מַלְאָכִים"),
    (3, 2, "Arinaor nasi al Sivan ve-immo shishim-va-chamisha mal'akhim;"),
    (3, 3, "Arinaor, prince over Sivan, and with him sixty-five angels;"),
    (3, 4, "Arinaor is prince over Sivan, with sixty-five angels under him;"),
    (10, 0, "אברכי״אל נשיא על אדר ועמו כ״ח מלאכי׳;"),
    (10, 1, "אַבְרְכִיאֵל נָשִׂיא עַל אֲדָר וְעִמּוֹ עֶשְׂרִים-וּשְׁמוֹנָה מַלְאָכִים"),
    (10, 2, "Avrkhi'el nasi al Adar ve-immo esrim-u-shemona mal'akhim;"),
    (10, 3, "Avrkhiel, prince over Adar, and with him twenty-eight angels;"),
    (10, 4, "Avrkhiel is prince over Adar, with twenty-eight angels under him;"),
    (10, 6, {'nmw': ['אברכי״אל']}),
]:
    U[_i] = U[_i][:_f] + (_s,) + U[_i][_f + 1:]
