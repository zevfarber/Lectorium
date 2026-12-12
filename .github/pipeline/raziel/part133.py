# Sefer Raziel ha-Malakh, Amsterdam 1701: fol. 18a, from the side-heading "צדק" (line 31 of scan p. 35) to
# "טובי׳ לדגים" (line 35 of scan p. 35). Which planets are friends and which enemies, and which planets are good
# for each sign of the zodiac. The print is confused here (Gemini appears twice, Libra and Scorpio are missing).
# Raziel-134 begins at the side-heading "יו״ד" (line 36 of scan p. 35).
# t = the print, letter for letter (unpointed), with editor's punctuation; corrections listed in EMEND (none).
# v = the editor's vocalization, word for word with t.
# Each unit: (t, v, tr, l, i, n, flags).

EMEND = []

U = [
# 1
("צדק ולבנה וכוכב ונוגה כאחד טובים, שונאי׳ רעים כולם זה לזה, ואין אוהבי׳ זה את זה.",
 "צֶדֶק וּלְבָנָה וְכוֹכָב וְנֹגַהּ כְּאֶחָד טוֹבִים שׂוֹנְאִים רָעִים כֻּלָּם זֶה לָזֶה וְאֵין אוֹהֲבִים זֶה אֶת זֶה",
 "Tsedek u-Levana ve-Khokhav ve-Nogah ke-echad tovim; son'im ra'im kullam ze la-ze, ve-ein ohavim ze et ze.",
 "Jupiter and the Moon and Mercury and Venus together (are) good; the bad ones all hate one another, and do not love one another.",
 "Jupiter, the Moon, Mercury and Venus are good together. The harmful ones all hate each other and have no love for one another.",
 "צדק is set in large type in the margin and also begins the sentence. We cannot read this sentence with full confidence; it is given word for word.",
 {"p": True, "nmw": ["צדק", "ולבנה", "וכוכב", "ונוגה"]}),
# 2
("לבנה וכוכב ונוגה כאחד טובים, שהם ריעים ואוהבי׳ זה את זה, ורצון אחד להם.",
 "לְבָנָה וְכוֹכָב וְנֹגַהּ כְּאֶחָד טוֹבִים שֶׁהֵם רֵעִים וְאוֹהֲבִים זֶה אֶת זֶה וְרָצוֹן אֶחָד לָהֶם",
 "Levana ve-Khokhav ve-Nogah ke-echad tovim, she-hem re'im ve-ohavim ze et ze, ve-ratson echad lahem.",
 "The Moon and Mercury and Venus together (are) good, for they are friends and love one another, and they have one will.",
 "The Moon, Mercury and Venus are good together, for they are friends who love one another and share one will.",
 "ריעים is spelled with an extra yod for רעים, 'friends'.",
 {"nmw": ["לבנה", "וכוכב", "ונוגה"]}),
# 3
("לא יצליח כוכב עם חמה, ולא לבנה עם נוגה, והטל״ה עם צדק, ומארי׳ עם שבת״י.",
 "לֹא יַצְלִיחַ כּוֹכָב עִם חַמָּה וְלֹא לְבָנָה עִם נֹגַהּ וְהַטָּלֶה עִם צֶדֶק וּמַאְדִּים עִם שַׁבְּתַאי",
 "Lo yatsli'ach Kokhav im Chamma, ve-lo Levana im Nogah, ve-ha-tale im Tsedek, u-Ma'dim im Shabbetai.",
 "Mercury will not prosper with the Sun, nor the Moon with Venus; and Aries with Jupiter, and Mars with Saturn.",
 "Mercury does not prosper together with the Sun, nor the Moon with Venus; [nor] Aries with Jupiter, nor Mars with Saturn.",
 "טלה, 'the lamb', is the sign Aries; it is odd in a list of planets, and the sentence is given as printed. ומארי׳ is read ומאדים, 'and Mars'.",
 {"nmw": ["כוכב", "חמה", "לבנה", "נוגה", "והטל״ה", "צדק", "ומארי׳", "שבת״י"]}),
# 4
("חמה ונוגה ושבתי טובים לתאומים. נוגה והטלה עם צדק, מארי׳ עם שבת״י.",
 "חַמָּה וְנֹגַהּ וְשַׁבְּתַאי טוֹבִים לִתְאוֹמִים נֹגַהּ וְהַטָּלֶה עִם צֶדֶק מַאְדִּים עִם שַׁבְּתַאי",
 "Chamma ve-Nogah ve-Shabbetai tovim li-te'omim. Nogah ve-ha-tale im Tsedek, Ma'dim im Shabbetai.",
 "The Sun and Venus and Saturn (are) good for Gemini. Venus and Aries with Jupiter; Mars with Saturn.",
 "The Sun, Venus and Saturn are good for Gemini. Venus and Aries with Jupiter; Mars with Saturn.",
 "From here the list gives the planets that are good for each sign. This line seems to repeat words from the line before and the line after (the print gives Gemini twice); it is kept as printed.",
 {"p": True, "nmw": ["חמה", "ונוגה", "ושבתי", "נוגה", "והטלה", "צדק", "מארי׳", "שבת״י"]}),
# 5
("חמ״ה ונוג״ה ושב״תי טובים לתאומי׳. צד״ק ושבת״י ככב טובי״ם לסרט״ן. חמה וצדק ככב טובי״ם לארי׳. חמה ונוגה ולבנה טובי׳ לבתולה.",
 "חַמָּה וְנֹגַהּ וְשַׁבְּתַאי טוֹבִים לִתְאוֹמִים צֶדֶק וְשַׁבְּתַאי כּוֹכָב טוֹבִים לְסַרְטָן חַמָּה וְצֶדֶק כּוֹכָב טוֹבִים לְאַרְיֵה חַמָּה וְנֹגַהּ וּלְבָנָה טוֹבִים לִבְתוּלָה",
 "Chamma ve-Nogah ve-Shabbetai tovim li-te'omim. Tsedek ve-Shabbetai Kokhav tovim le-sartan. Chamma ve-Tsedek Kokhav tovim le-arye. Chamma ve-Nogah u-Levana tovim li-vtula.",
 "The Sun and Venus and Saturn (are) good for Gemini. Jupiter and Saturn, Mercury (are) good for Cancer. The Sun and Jupiter, Mercury (are) good for Leo. The Sun and Venus and the Moon (are) good for Virgo.",
 "The Sun, Venus and Saturn are good for Gemini; Jupiter, Saturn and Mercury for Cancer; the Sun, Jupiter and Mercury for Leo; the Sun, Venus and the Moon for Virgo.",
 "ככב is shortened for כוכב, Mercury. The signs: תאומים Gemini (the twins), סרטן Cancer (the crab), אריה Leo (the lion), בתולה Virgo (the maiden).",
 {"nmw": ["חמ״ה", "ונוג״ה", "ושב״תי", "צד״ק", "ושבת״י", "ככב", "חמה", "וצדק", "ונוגה", "ולבנה"]}),
# 6
("חמה וככב טובי׳ לקשת. צדק שבתי ונוגה טובי׳ לגדי. חמה וצדק לבנה טובי׳ לרלי. חמה ונוגה ולבנה טובי׳ לדגים:",
 "חַמָּה וְכוֹכָב טוֹבִים לְקֶשֶׁת צֶדֶק שַׁבְּתַאי וְנֹגַהּ טוֹבִים לִגְדִי חַמָּה וְצֶדֶק לְבָנָה טוֹבִים לִדְלִי חַמָּה וְנֹגַהּ וּלְבָנָה טוֹבִים לְדָגִים",
 "Chamma ve-Khokhav tovim le-keshet. Tsedek Shabbetai ve-Nogah tovim li-gdi. Chamma ve-Tsedek Levana tovim li-dli. Chamma ve-Nogah u-Levana tovim le-dagim.",
 "The Sun and Mercury (are) good for Sagittarius. Jupiter, Saturn and Venus (are) good for Capricorn. The Sun and Jupiter, the Moon (are) good for Aquarius. The Sun and Venus and the Moon (are) good for Pisces.",
 "The Sun and Mercury are good for Sagittarius; Jupiter, Saturn and Venus for Capricorn; the Sun, Jupiter and the Moon for Aquarius; the Sun, Venus and the Moon for Pisces.",
 "Libra and Scorpio are missing between Virgo and Sagittarius. The signs: קשת Sagittarius (the bow), גדי Capricorn (the kid), דלי Aquarius (the bucket), דגים Pisces (the fish). לרלי is read לדלי (ר and ד look alike in this type).",
 {"nmw": ["חמה", "וככב", "צדק", "שבתי", "ונוגה", "וצדק", "לבנה", "ולבנה"]}),
]
