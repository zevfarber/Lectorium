# Sefer Raziel ha-Malakh, Amsterdam 1701: fol. 17b, from "שבת״י משמש עם כל מזל ומזל" (scan p. 34) to
# "נמצא משמש עם כלם שלשים יום" (end of the paragraph, four lines on). How long each planet stays in each
# sign of the zodiac, and how long it takes to pass through all twelve.
# Raziel-124 begins at the heading "סדר שבעה הככבים" (scan p. 34, lower part).
# t = the print, letter for letter (unpointed), with editor's punctuation; corrections listed in EMEND (none).
# v = the editor's vocalization, word for word with t. Numbers in v as number words.
# Each unit: (t, v, tr, l, i, n, flags).

EMEND = []

U = [
# 1
("שבת״י משמש עם כל מזל ומזל שני שנים ומחצה, נמצא גומר ומשמש עם כל המזלות כולן בל׳ שנה.",
 "שַׁבְּתַאי מְשַׁמֵּשׁ עִם כָּל מַזָּל וּמַזָּל שְׁתֵּי שָׁנִים וּמֶחֱצָה נִמְצָא גּוֹמֵר וּמְשַׁמֵּשׁ עִם כָּל הַמַּזָּלוֹת כֻּלָּן בִּשְׁלֹשִׁים שָׁנָה",
 "Shabbetai meshammesh im kol mazzal u-mazzal shetei shanim u-mechetsa, nimtsa gomer u-meshammesh im kol ha-mazzalot kullan bi-shloshim shana.",
 "Saturn serves with each and every sign two years and a half; it is found (that) it finishes and serves with all the signs, all of them, in thirty years.",
 "Saturn spends two and a half years in each sign, so it completes its round of all the signs in thirty years.",
 "'Serves with' a sign means stays in it. ל׳ = 30, and the sum checks: twelve signs times two and a half years.",
 {"p": True, "nmw": ["שבת״י"]}),
# 2
("צדק משמש עם כל מזל ומזל י״ב חודש, נמצא גומר עם כולן לי״ב שנים.",
 "צֶדֶק מְשַׁמֵּשׁ עִם כָּל מַזָּל וּמַזָּל שְׁנֵים־עָשָׂר חֹדֶשׁ נִמְצָא גּוֹמֵר עִם כֻּלָּן לִשְׁתֵּים־עֶשְׂרֵה שָׁנִים",
 "Tsedek meshammesh im kol mazzal u-mazzal shenem-asar chodesh, nimtsa gomer im kullan li-shtem-esre shanim.",
 "Jupiter serves with each and every sign twelve months; it is found (that) it finishes with all of them in twelve years.",
 "Jupiter spends twelve months in each sign, and so finishes them all in twelve years.",
 "י״ב = 12. The sum checks.",
 {"nmw": ["צדק"]}),
# 3
("מאר״ים משמש עם כל מזל ומזל שלשים יום, נמצא משמש עם כולן י״ב חודש.",
 "מַאְדִּים מְשַׁמֵּשׁ עִם כָּל מַזָּל וּמַזָּל שְׁלֹשִׁים יוֹם נִמְצָא מְשַׁמֵּשׁ עִם כֻּלָּן שְׁנֵים־עָשָׂר חֹדֶשׁ",
 "Ma'dim meshammesh im kol mazzal u-mazzal shloshim yom, nimtsa meshammesh im kullan shenem-asar chodesh.",
 "Mars serves with each and every sign thirty days; it is found (that) it serves with all of them twelve months.",
 "Mars spends thirty days in each sign, and so passes through them all in twelve months.",
 "מאר״ים is read מאדים, Mars (ר and ד look alike in this type). The real figure for Mars is nearer two years; the book's figures are kept as printed.",
 {"nmw": ["מאר״ים"]}),
# 4
("נוג״ה משמש עם כל מזל ומזל כ״ח שנים, נמצא משמש עם כלן של״ו שנה.",
 "נֹגַהּ מְשַׁמֵּשׁ עִם כָּל מַזָּל וּמַזָּל עֶשְׂרִים־וּשְׁמוֹנֶה שָׁנִים נִמְצָא מְשַׁמֵּשׁ עִם כֻּלָּן שְׁלֹשׁ־מֵאוֹת־שְׁלֹשִׁים־וָשֵׁשׁ שָׁנָה",
 "Nogah meshammesh im kol mazzal u-mazzal esrim-u-shmone shanim, nimtsa meshammesh im kullan shelosh-me'ot-shloshim-va-shesh shana.",
 "Venus serves with each and every sign twenty-eight years; it is found (that) it serves with all of them three hundred and thirty-six years.",
 "Venus spends twenty-eight [days] in each sign, and so passes through them all in three hundred and thirty-six [days].",
 "כ״ח = 28 and של״ו = 336; the sum checks (12 × 28). The print says 'years', but the sense needs days, as in the lines around it.",
 {"nmw": ["נוג״ה"]}),
# 5
("כוכ״ב וחמ״ה משרת עם כל מזל ומזל כ״ה ימים, נמצא משמשים עם כולן ש׳ יום.",
 "כּוֹכָב וְחַמָּה מְשָׁרֵת עִם כָּל מַזָּל וּמַזָּל עֶשְׂרִים־וַחֲמִשָּׁה יָמִים נִמְצָא מְשַׁמְּשִׁים עִם כֻּלָּן שְׁלֹשׁ־מֵאוֹת יוֹם",
 "Kokhav ve-Chamma mesharet im kol mazzal u-mazzal esrim-va-chamisha yamim, nimtsa meshammeshim im kullan shelosh-me'ot yom.",
 "Mercury and the Sun serves with each and every sign twenty-five days; it is found (that) they serve with all of them three hundred days.",
 "Mercury and the Sun spend twenty-five days in each sign, and so pass through them all in three hundred days.",
 "כ״ה = 25 and ש׳ = 300; the sum checks (12 × 25). The verb משרת is singular though two planets are named.",
 {"nmw": ["כוכ״ב", "וחמ״ה"]}),
# 6
("לבנה משמש עם כל מזל ומזל כ״ה ימים ומחצה, נמצא משמש עם כלם שלשים יום:",
 "לְבָנָה מְשַׁמֵּשׁ עִם כָּל מַזָּל וּמַזָּל עֶשְׂרִים־וַחֲמִשָּׁה יָמִים וּמֶחֱצָה נִמְצָא מְשַׁמֵּשׁ עִם כֻּלָּם שְׁלֹשִׁים יוֹם",
 "Levana meshammesh im kol mazzal u-mazzal esrim-va-chamisha yamim u-mechetsa, nimtsa meshammesh im kullam shloshim yom.",
 "The Moon serves with each and every sign twenty-five days and a half; it is found (that) it serves with all of them thirty days.",
 "The Moon spends [two] and a half days in each sign, and so passes through them all in thirty days.",
 "Here the sum does not check: thirty days need two and a half days in each sign, so כ״ה, 25, is probably a misprint for ב׳, 2. The print is kept.",
 {"nmw": ["לבנה"]}),
]
