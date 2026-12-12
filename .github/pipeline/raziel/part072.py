# Sefer Raziel ha-Malakh, Amsterdam 1701: fol. 15a, from "בכ״ב אותיות התור׳" (line 32 of scan p. 29) to
# "קיימי עלמא" (line 36 of scan p. 29). A running total of the letters' number values, alef to the final
# tsadi, reaching six thousand; the same six thousand hidden in the first words of Genesis.
# Raziel-073 begins at "ובזכות ג׳ אבות" (line 36 of scan p. 29).
# t = the print, letter for letter (unpointed), with editor's punctuation; corrections listed in EMEND (none).
# v = the editor's vocalization, word for word with t. Letters are read by name, numbers as number words.
# Lookalike letters read by sense; unclear words kept in t, read in v, noted.
# Each unit: (t, v, tr, l, i, n, flags).

EMEND = []

U = [
# 1
("בכ״ב אותיות התור׳: א׳ אחד, ב׳ שנים הרי ג׳, ג׳ שלש׳ הרי ו׳, ד׳ ארבעה הרי עשרה, ה׳ חמשה הרי ט״ו, ו׳ ששה הרי כ״א, ז׳ שבעה הרי כ״ח, ח׳ שמונה הרי ל״ו, ט׳ תשעה הרי מ״ה:",
 "בְּעֶשְׂרִים־וּשְׁתַּיִם אוֹתִיּוֹת הַתּוֹרָה אָלֶף אֶחָד בֵּית שְׁנַיִם הֲרֵי שְׁלֹשָׁה גִּימֶל שְׁלֹשָׁה הֲרֵי שִׁשָּׁה דָּלֶת אַרְבָּעָה הֲרֵי עֲשָׂרָה הֵא חֲמִשָּׁה הֲרֵי חֲמִשָּׁה־עָשָׂר וָו שִׁשָּׁה הֲרֵי עֶשְׂרִים־וְאֶחָד זַיִן שִׁבְעָה הֲרֵי עֶשְׂרִים־וּשְׁמוֹנָה חֵית שְׁמוֹנָה הֲרֵי שְׁלֹשִׁים־וְשִׁשָּׁה טֵית תִּשְׁעָה הֲרֵי אַרְבָּעִים־וַחֲמִשָּׁה",
 "Be-esrim-u-shtayim otiyyot ha-Tora: alef echad, bet shnayim harei shlosha, gimel shlosha harei shisha, dalet arba'a harei asara, he chamisha harei chamisha-asar, vav shisha harei esrim-ve-echad, zayin shiv'a harei esrim-u-shmona, chet shmona harei shloshim-ve-shisha, tet tish'a harei arba'im-va-chamisha.",
 "In the twenty-two letters of the Torah: alef, one; bet, two, makes three; gimel, three, makes six; dalet, four, makes ten; he, five, makes fifteen; vav, six, makes twenty-one; zayin, seven, makes twenty-eight; chet, eight, makes thirty-six; tet, nine, makes forty-five.",
 "Count up the twenty-two letters of the Torah: alef is one; bet, two, brings it to three; gimel, three, to six; dalet, four, to ten; he, five, to fifteen; vav, six, to twenty-one; zayin, seven, to twenty-eight; chet, eight, to thirty-six; tet, nine, to forty-five.",
 "A running total of the letters' number values; every sum checks. התור׳ and שלש׳ are abbreviations of התורה and שלשה. Here ה׳ is the letter he, not the divine Name.",
 {"p": True}),
# 2
("י״צ הרי ק׳, כ״פ ק׳, ל״ע ק׳, מ״ס ק׳, הרי תצ״ה; חמשי חומשי תורה הרי ת״ק:",
 "יוֹד־צָדִי הֲרֵי מֵאָה כָּף־פֵּא מֵאָה לָמֶד־עַיִן מֵאָה מֵם־סָמֶךְ מֵאָה הֲרֵי אַרְבַּע־מֵאוֹת־תִּשְׁעִים־וַחֲמִשָּׁה חֲמִשֵּׁי חֻמְשֵׁי תוֹרָה הֲרֵי חֲמֵשׁ־מֵאוֹת",
 "Yod-tsadi harei me'a, kaf-pe me'a, lamed-ayin me'a, mem-samekh me'a, harei arba-me'ot-tish'im-va-chamisha; chamishei chumshei Tora harei chamesh-me'ot.",
 "Yod-tsadi makes a hundred, kaf-pe a hundred, lamed-ayin a hundred, mem-samekh a hundred: that makes four hundred and ninety-five; the five of the five books of the Torah make five hundred.",
 "Yod and tsadi make a hundred, kaf and pe a hundred, lamed and ayin a hundred, mem and samekh a hundred, which brings the total to four hundred and ninety-five; add five for the five books of the Torah, and it is five hundred.",
 "The four pairs give 400; with the 45 already counted that is 445, so the 495 also takes in nun (50), which the text leaves unsaid. The total checks: the letters alef to tsadi add up to 495.",
 {}),
# 3
("קר״שת אלף, הרי ט״ו מאות; ך׳ היא ת״ק, ס׳ ת״ר, ן׳ ת״ש, ף׳ ת״ת, ץ׳ תת״ק, א׳ אלף, הרי ששת אלפים:",
 "קוֹף־רֵישׁ־שִׁין־תָּו אֶלֶף הֲרֵי חֲמֵשׁ־עֶשְׂרֵה מֵאוֹת כָּף־סוֹפִית הִיא חֲמֵשׁ־מֵאוֹת מֵם־סוֹפִית שֵׁשׁ־מֵאוֹת נוּן־סוֹפִית שְׁבַע־מֵאוֹת פֵּא־סוֹפִית שְׁמוֹנֶה־מֵאוֹת צָדִי־סוֹפִית תְּשַׁע־מֵאוֹת אָלֶף אֶלֶף הֲרֵי שֵׁשֶׁת אֲלָפִים",
 "Kof-resh-shin-tav elef, harei chamesh-esre me'ot; khaf-sofit hi chamesh-me'ot, mem-sofit shesh-me'ot, nun-sofit shva-me'ot, pe-sofit shmone-me'ot, tsadi-sofit tsha-me'ot, alef elef, harei sheshet alafim.",
 "Kof-resh-shin-tav, a thousand: that makes fifteen hundred; final khaf, it is five hundred; final mem, six hundred; final nun, seven hundred; final pe, eight hundred; final tsadi, nine hundred; alef, a thousand: that makes six thousand.",
 "Kof, resh, shin and tav make a thousand, bringing it to fifteen hundred. Then the final letters: final khaf is five hundred, final mem six hundred, final nun seven hundred, final pe eight hundred, final tsadi nine hundred; and alef, counted again as a thousand. That makes six thousand.",
 "The sums check: 100 + 200 + 300 + 400 = 1000, so 1500; the five final letters add 3500, making 5000; alef read as elef, 'a thousand', makes 6000. ס׳ in the print is read ם׳, final mem (the two look alike in this type).",
 {}),
# 4
("וזהו בראשית ברא אלהים, ר״ת בכא, ובבא בא״ת ב״ש ששה: יש כמה רמוזים, ששת אלפים קיימי עלמא:",
 "וְזֶהוּ בְּרֵאשִׁית בָּרָא אֱלֹהִים רָאשֵׁי־תֵבוֹת בֵּית־בֵּית־אָלֶף וּבֵית־בֵּית־אָלֶף בְּאַת בַּשׁ שֵׁשֶׁת יֵשׁ כַּמָּה רְמוּזִים שֵׁשֶׁת אֲלָפִים קַיְמֵי עָלְמָא",
 "Ve-zehu Bereshit bara Elohim, rashei-tevot bet-bet-alef, u-vet-bet-alef be-at bash sheshet: yesh kamma remuzim, sheshet alafim kaymei alma.",
 "And this is 'In the beginning God created': the initials bet-bet-alef, and bet-bet-alef in at-bash is sheshet, 'six': there are several hints, six thousand the world stands.",
 "This is hinted in 'In the beginning God created': its initials are bet, bet, alef, and in the at-bash cipher bet, bet, alef become shin, shin, tav, sheshet, 'six'. There are several such hints that the world stands for six thousand years.",
 "Genesis 1:1. In at-bash the alphabet is folded on itself (alef = tav, bet = shin), so בבא becomes ששת. 'The world lasts six thousand years': Talmud Sanhedrin 97a. קיימי עלמא is Aramaic, 'the world stands'. The print has בכא and ששה; they are read בבא and ששת (ב/כ and ה/ת look alike). ר״ת is the abbreviation of ראשי תבות, 'initials'.",
 {}),
]
