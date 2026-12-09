# Sefer Raziel ha-Malakh, Amsterdam 1701: fol. 17b, from "באלו ד׳ מעונות" (scan p. 34, the line after the small
# type under the list of planets) to "ובלבד שיהין המזל בביתו" (three lines on). How astrologers reckon the years
# of a man's life from the planet whose house is rising at his birth.
# Raziel-118 begins at "שבת״י ממונה על הריוח" (the next line).
# t = the print, letter for letter (unpointed), with editor's punctuation; corrections listed in EMEND (none).
# v = the editor's vocalization, word for word with t. Numbers in v as number words.
# Each unit: (t, v, tr, l, i, n, flags).

EMEND = []

U = [
# 1
("באלו ד׳ מעונות יודעים החוזים שני חיי האדם אשר יולד במזל כוכב.",
 "בְּאֵלּוּ אַרְבַּע מְעוֹנוֹת יוֹדְעִים הַחוֹזִים שְׁנֵי חַיֵּי הָאָדָם אֲשֶׁר יִוָּלֵד בְּמַזַּל כּוֹכָב",
 "Be-ellu arba me'onot yod'im ha-chozim shenei chayyei ha-adam asher yivvaled be-mazzal kokhav.",
 "By these four dwellings the seers know the years of the life of the man who will be born under the sign of a star.",
 "By these four dwellings the astrologers know how many years a person born under a given planet will live.",
 "ד׳ = 4. Which 'four dwellings' are meant is unclear, since five planets follow. החוזים, 'the seers', are the astrologers.",
 {"p": True}),
# 2
("כיצד איך יודעים החוזים חיי האדם? בשעה שהולד יוצא לעולם, המזל הצומח העולה מן המזרח הוא בית חייו.",
 "כֵּיצַד אֵיךְ יוֹדְעִים הַחוֹזִים חַיֵּי הָאָדָם בְּשָׁעָה שֶׁהַוָּלָד יוֹצֵא לָעוֹלָם הַמַּזָּל הַצּוֹמֵחַ הָעוֹלֶה מִן הַמִּזְרָח הוּא בֵּית חַיָּיו",
 "Keitsad? Eikh yod'im ha-chozim chayyei ha-adam? Be-sha'a she-ha-vvalad yotse la-olam, ha-mazzal ha-tsome'ach ha-ole min ha-mizrach hu beit chayyav.",
 "How? How do the seers know the life of the man? At the hour that the child comes out into the world, the sign sprouting, rising from the east, is the house of his life.",
 "How do the astrologers know a person's lifespan? At the moment the child comes into the world, the sign rising in the east is the house of his life.",
 "The 'sprouting' sign is the ascendant, the sign of the zodiac on the eastern horizon at the moment of birth.",
 {}),
# 3
("ואם היה בית שב״תי מזל הצומח, שניו יהיו נ״ז א׳; אם צדק, שניו יהיו ע״ט ב׳; אם מארי״ם, יהיו ס״ו ג׳;",
 "וְאִם הָיָה בֵּית שַׁבְּתַאי מַזַּל הַצּוֹמֵחַ שָׁנָיו יִהְיוּ חֲמִשִּׁים־וָשֶׁבַע אַחַת אִם צֶדֶק שָׁנָיו יִהְיוּ שִׁבְעִים־וָתֵשַׁע שְׁתַּיִם אִם מַאְדִּים יִהְיוּ שִׁשִּׁים־וָשֵׁשׁ שָׁלֹשׁ",
 "Ve-im haya beit Shabbetai mazzal ha-tsome'ach, shanav yihyu chamishim-va-sheva, achat; im Tsedek, shanav yihyu shiv'im-va-tesha, shetayim; im Ma'dim, yihyu shishim-va-shesh, shalosh;",
 "And if the house of Saturn was the sprouting sign, his years will be fifty-seven (1); if Jupiter, his years will be seventy-nine (2); if Mars, they will be sixty-six (3);",
 "If the rising sign is a house of Saturn, he will live fifty-seven years; if of Jupiter, seventy-nine; if of Mars, sixty-six;",
 "נ״ז = 57, ע״ט = 79, ס״ו = 66: these are the 'greatest years' of the planets in ancient astrology. After each figure a small raised letter is printed (א׳, ב׳, ג׳, then ד׳ and ח׳); their meaning is unclear, perhaps a running count; they are read here by their number values. מארי״ם is read מאדים, Mars (ר and ד look alike in this type).",
 {"nmw": ["שב״תי", "צדק", "מארי״ם"]}),
# 4
("אם כוכ״ב נוג״ה, שניו יהיו כ״ב ד׳; ואם כוכ״ב חמ״ת, יהיו שניו ע״ז ח׳; ובלבד שיהין המזל בביתו:",
 "אִם כּוֹכַב נֹגַהּ שָׁנָיו יִהְיוּ עֶשְׂרִים־וּשְׁתַּיִם אַרְבַּע וְאִם כּוֹכַב חַמָּה יִהְיוּ שָׁנָיו שִׁבְעִים־וָשֶׁבַע שְׁמוֹנֶה וּבִלְבַד שֶׁיִּהְיֶה הַמַּזָּל בְּבֵיתוֹ",
 "im Kokhav Nogah, shanav yihyu esrim-u-shtayim, arba; ve-im Kokhav Chamma, yihyu shanav shiv'im-va-sheva, shemone; u-vilvad she-yihye ha-mazzal be-veito.",
 "if the star Venus, his years will be twenty-two (4); and if the star of the Sun, his years will be seventy-seven (8); provided only that the sign is in its house.",
 "if of Venus, twenty-two; and if of Mercury, seventy-seven; provided only that the planet is in its own house.",
 "כ״ב = 22 and ע״ז = 77. The usual 'greatest years' are 82 for Venus and 76 for Mercury; the print's figures are kept. כוכב חמה, 'the star of the sun', is a Hebrew name for Mercury, which stays close to the sun; חמ״ת is read חמה (ת and ה look alike in this type). שיהין is printed so; read שיהיה, 'that it be'.",
 {"nmw": ["כוכ״ב", "נוג״ה", "חמ״ת"]}),
]
