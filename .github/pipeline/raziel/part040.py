# Sefer Raziel ha-Malakh, Amsterdam 1701: fol. 13a, from "ניסן ראשון לחדשי השנה" (line 19 of scan p. 25) to
# "לקנות טלאים שיהיו מבוקרים" (line 27 of scan p. 25). The twelve months, their signs and the four elements in turn
# (fire, earth, air, water); the mnemonic of the signs; Nisan and the lamb.
# Raziel-041 begins at "וכשקרא האור אמר לו לשר של חושך" (line 27 of scan p. 25).
# t = the print, letter for letter (unpointed), with editor's punctuation; corrections listed in EMEND (none).
# v = the editor's vocalization, word for word with t. Sign names printed with abbreviation marks are read in full;
# initial-letter groups are read as the sign names, joined with maqaf.
# Each unit: (t, v, tr, l, i, n, flags).

EMEND = []

U = [
# 1
("ניסן ראשון לחדשי השנה, אש, ואש ראש לכל דבר, שהרי אור ראשון לכולם:",
 "נִיסָן רִאשׁוֹן לְחָדְשֵׁי הַשָּׁנָה אֵשׁ וְאֵשׁ רֹאשׁ לְכָל דָּבָר שֶׁהֲרֵי אוֹר רִאשׁוֹן לְכֻלָּם",
 "Nisan rishon le-chodshei ha-shana, esh, ve-esh rosh le-khol davar, she-harei or rishon le-khullam.",
 "Nisan is first of the months of the year, fire; and fire is head of everything, for light is first of them all.",
 "Nisan is the first month of the year, and it is fire; fire comes before everything, for light was the first of all things.",
 None, {"p": True}),
# 2
("ניסן ראש לחמימות השנה, וטלה אש, והוא מזלו של ניסן, כי טא״ק:",
 "נִיסָן רֹאשׁ לַחֲמִימוּת הַשָּׁנָה וְטָלֶה אֵשׁ וְהוּא מַזָּלוֹ שֶׁל נִיסָן כִּי טָלֶה־אַרְיֵה־קֶשֶׁת",
 "Nisan rosh la-chamimut ha-shana, ve-tale esh, ve-hu mazalo shel Nisan, ki tale-arye-keshet.",
 "Nisan is the head, for the warmth of the year, and the Lamb is fire, and it is the sign of Nisan; for Lamb-Lion-Bow (are fire).",
 "Nisan comes first, for the warmth of the year. The Lamb (Aries), the sign of Nisan, is fire, for the fire signs are the Lamb, the Lion and the Bow.",
 "טא״ק = טלה, אריה, קשת: Aries, Leo and Sagittarius, the fire signs.",
 {}),
# 3
("ואחר האש עפ״ר, שו״ר מזלו של אייר שהוא עפר, שב״ג עפר;",
 "וְאַחַר הָאֵשׁ עָפָר שׁוֹר מַזָּלוֹ שֶׁל אִיָּר שֶׁהוּא עָפָר שׁוֹר־בְּתוּלָה־גְּדִי עָפָר",
 "Ve-achar ha-esh afar, shor mazalo shel Iyyar she-hu afar, shor-betula-gedi afar.",
 "And after the fire, earth: the Ox, the sign of Iyyar, which is earth; Ox-Maiden-Kid are earth.",
 "After fire comes earth: the Ox (Taurus), the sign of Iyyar, is earth, and the earth signs are the Ox, the Maiden and the Kid.",
 "שב״ג = שור, בתולה, גדי: Taurus, Virgo and Capricorn.",
 {}),
# 4
("ואח״כ רוח, תאומים מזלו של סיון שהוא רוח;",
 "וְאַחַר־כָּךְ רוּחַ תְּאוֹמִים מַזָּלוֹ שֶׁל סִיוָן שֶׁהוּא רוּחַ",
 "Ve-achar-kakh ruach, te'omim mazalo shel Sivan she-hu ruach.",
 "And afterward air: the Twins, the sign of Sivan, which is air.",
 "Then comes air: the Twins (Gemini), the sign of Sivan, are air.",
 None, {}),
# 5
("ואח״כ מים, כנגד סרט״ן שהוא מזלו של תמו״ז שהוא מים, ספ״ד מים;",
 "וְאַחַר־כָּךְ מַיִם כְּנֶגֶד סַרְטָן שֶׁהוּא מַזָּלוֹ שֶׁל תַּמּוּז שֶׁהוּא מַיִם סַרְטָן־עַקְרָב־דָּגִים מַיִם",
 "Ve-achar-kakh mayim, ke-neged sartan she-hu mazalo shel Tammuz she-hu mayim, sartan-akrav-dagim mayim.",
 "And afterward water, matching the Crab, which is the sign of Tammuz, which is water; Crab-Scorpion-Fish are water.",
 "Then comes water, matching the Crab (Cancer), the sign of Tammuz, which is water; the water signs are the Crab, the Scorpion and the Fish.",
 "ספ״ד is printed so, for סע״ד = סרטן, עקרב, דגים: Cancer, Scorpio and Pisces.",
 {}),
# 6
("וחוזרים חלילה: ארי״ה מזל אב אש, בתול״ה מזל אלו״ל עפר, מאזנ״ים מזל תשרי רוח, עקר״ב מזל מרחשון מים;",
 "וְחוֹזְרִים חֲלִילָה אַרְיֵה מַזַּל אָב אֵשׁ בְּתוּלָה מַזַּל אֱלוּל עָפָר מֹאזְנַיִם מַזַּל תִּשְׁרֵי רוּחַ עַקְרָב מַזַּל מַרְחֶשְׁוָן מַיִם",
 "Ve-chozrim chalila: arye mazal Av esh, betula mazal Elul afar, moznayim mazal Tishrei ruach, akrav mazal Marcheshvan mayim.",
 "And they go round again: the Lion, sign of Av, fire; the Maiden, sign of Elul, earth; the Scales, sign of Tishrei, air; the Scorpion, sign of Marcheshvan, water.",
 "Then the round begins again: the Lion, sign of Av, is fire; the Maiden, sign of Elul, earth; the Scales, sign of Tishrei, air; the Scorpion, sign of Marcheshvan, water.",
 None, {}),
# 7
("קש״ת מזל כסליו אש, גד״י מזל טבת עפר, דל״י מזל שבט רוח, דג״ים מזל אדר מים;",
 "קֶשֶׁת מַזַּל כִּסְלֵו אֵשׁ גְּדִי מַזַּל טֵבֵת עָפָר דְּלִי מַזַּל שְׁבָט רוּחַ דָּגִים מַזַּל אֲדָר מַיִם",
 "Keshet mazal Kislev esh, gedi mazal Tevet afar, deli mazal Shevat ruach, dagim mazal Adar mayim.",
 "The Bow, sign of Kislev, fire; the Kid, sign of Tevet, earth; the Bucket, sign of Shevat, air; the Fish, sign of Adar, water.",
 "The Bow, sign of Kislev, is fire; the Kid, sign of Tevet, earth; the Bucket, sign of Shevat, air; the Fish, sign of Adar, water.",
 None, {}),
# 8
("וסימנך שש״ת סאב מא״ק גד״ר:",
 "וְסִימָנְךָ טָלֶה־שׁוֹר־תְּאוֹמִים סַרְטָן־אַרְיֵה־בְּתוּלָה מֹאזְנַיִם־עַקְרָב־קֶשֶׁת גְּדִי־דְּלִי־דָּגִים",
 "Ve-simankha tale-shor-te'omim sartan-arye-betula moznayim-akrav-keshet gedi-deli-dagim.",
 "And your mnemonic: Lamb-Ox-Twins, Crab-Lion-Maiden, Scales-Scorpion-Bow, Kid-Bucket-Fish.",
 "To remember them: Lamb, Ox, Twins; Crab, Lion, Maiden; Scales, Scorpion, Bow; Kid, Bucket, Fish.",
 "The mnemonic is printed שש״ת סאב מא״ק גד״ר; worn and lookalike letters stand for טש״ת סא״ב מע״ק גד״ד, the initials of the twelve signs in order, and it is read that way.",
 {}),
# 9
("לכן בפסוק סדר שמים ארץ עפר רוח אלהים מרחפת על פני המים:",
 "לָכֵן בַּפָּסוּק סֵדֶר שָׁמַיִם אֶרֶץ עָפָר רוּחַ אֱלֹהִים מְרַחֶפֶת עַל פְּנֵי הַמָּיִם",
 "Lakhen ba-pasuk seder shamayim erets afar ruach Elohim merachefet al pnei ha-mayim.",
 "Therefore in the verse the order is: heavens, earth, dust, 'the spirit of God hovering over the face of the waters'.",
 "That is why the verse keeps the same order: heaven, earth (that is, dust), then 'the wind of God hovering over the face of the waters'.",
 "Genesis 1:1-2: heaven (fire), earth, wind (air), water, the order of the elements in the signs.",
 {}),
# 10
("וכמו שהיה האור ראשון כך טלה אש ונקרא ראשון, ובניסן תורמין הלשכה לצורך תמידין לקנות טלאים שיהיו מבוקרים:",
 "וּכְמוֹ שֶׁהָיָה הָאוֹר רִאשׁוֹן כָּךְ טָלֶה אֵשׁ וְנִקְרָא רִאשׁוֹן וּבְנִיסָן תּוֹרְמִין הַלִּשְׁכָּה לְצֹרֶךְ תְּמִידִין לִקְנוֹת טְלָאִים שֶׁיִּהְיוּ מְבֻקָּרִים",
 "U-khmo she-haya ha-or rishon kakh tale esh ve-nikra rishon, u-ve-Nisan tormin ha-lishka le-tsorekh tmidin liknot tela'im she-yihyu mevukkarim.",
 "And as the light was first, so the Lamb is fire and is called first; and in Nisan they take up the chamber's offering for the needs of the daily sacrifices, to buy lambs that will be inspected.",
 "As light came first, so the Lamb is fire and is called first. And in Nisan the Temple treasury was drawn on for the daily offerings, to buy lambs that had been inspected for blemishes.",
 "The chamber's funds (terumat ha-lishka) were drawn on from Nisan to buy the lambs of the daily offering (Mishnah Shekalim). The lambs were inspected for blemishes before use.",
 {}),
]
