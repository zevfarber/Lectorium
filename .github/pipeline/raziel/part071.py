# Sefer Raziel ha-Malakh, Amsterdam 1701: fol. 15a, from "וגם הרקיע מקיף" (line 29 of scan p. 29) to
# "יסד ארץ" (line 32 of scan p. 29). What lies outside the shells; the river of fire where the constellations
# bathe; the world a sixtieth of the Garden, the Garden of Eden, Eden of Gehinnom; Torah saves from Gehinnom.
# Raziel-072 begins at "בכ״ב אותיות התור׳" (line 32 of scan p. 29).
# t = the print, letter for letter (unpointed), with editor's punctuation; corrections listed in EMEND (none).
# v = the editor's vocalization, word for word with t. Lookalike letters read by sense; unclear words kept in t,
# read in v, noted. Numbers in v as words.
# Each unit: (t, v, tr, l, i, n, flags).

EMEND = []

U = [
# 1
("וגם הרקיע מקיף ג״ע לעניין זוהר, וחוץ לקליפו׳ רמעל׳ כסא הכבוד ולמט׳ רוח סערה, ואין דבר מקיף את הקליפו׳:",
 "וְגַם הָרָקִיעַ מַקִּיף גַּן־עֵדֶן לְעִנְיַן זֹהַר וְחוּץ לַקְּלִיפּוֹת לְמַעְלָה כִּסֵּא הַכָּבוֹד וּלְמַטָּה רוּחַ סְעָרָה וְאֵין דָּבָר מַקִּיף אֶת הַקְּלִיפּוֹת",
 "Ve-gam ha-raki'a makkif Gan-Eden le-inyan zohar, ve-chuts la-kelippot le-ma'la kisse ha-kavod u-le-matta ruach se'ara, ve-ein davar makkif et ha-kelippot.",
 "And also the firmament surrounds the Garden of Eden as regards brightness; and outside the shells, above, the Throne of Glory, and below, a storm wind; and no thing surrounds the shells.",
 "The firmament also encloses the Garden of Eden with its radiance. Outside the shells, above them, is the Throne of Glory, and below them a storm wind; and nothing at all encloses the shells.",
 "The storm wind: Ezekiel 1:4. ג״ע is the abbreviation of גן עדן. רמעל׳ is read למעלה, 'above' (printed with ר); ולמט׳ is the abbreviation of ולמטה, 'and below'; לקליפו׳ and הקליפו׳ of הקליפות, 'the shells'.",
 {"p": True}),
# 2
("כי בפנים ג״ע וגיהנ׳ וארוקין בזה העול׳, ודרך יש לנהר דינור שנכנ׳ קצת בגיהנ׳:",
 "כִּי בִּפְנִים גַּן־עֵדֶן וְגֵיהִנֹּם וַאֲדוּקִין בָּזֶה הָעוֹלָם וְדֶרֶךְ יֵשׁ לִנְהַר דִּינוּר שֶׁנִּכְנָס קְצָת בְּגֵיהִנֹּם",
 "Ki bi-fnim Gan-Eden ve-Geihinnom va-adukin ba-ze ha-olam, ve-derekh yesh li-nhar dinur she-nikhnas ketsat be-Geihinnom.",
 "For inside are the Garden of Eden and Gehinnom, and joined to this world; and there is a way for the river of fire, which enters a little into Gehinnom.",
 "For the Garden of Eden and Gehinnom are inside, joined to this world; and the river of fire has a channel by which it runs a little way into Gehinnom.",
 "The print has וארוקין; it is read ואדוקין, 'joined, attached' (ר and ד look alike). The river of fire comes down on the heads of the wicked in Gehinnom: Talmud Hagigah 13b. וגיהנ׳ and בגיהנ׳ are abbreviations of גיהנם; שנכנ׳ of שנכנס.",
 {}),
# 3
("והמזלו׳ אצל הנה׳ דינור, וכו טובלין:",
 "וְהַמַּזָּלוֹת אֵצֶל הַנָּהָר דִּינוּר וּבוֹ טוֹבְלִין",
 "Ve-ha-mazzalot etsel ha-nahar dinur, u-vo tovlin.",
 "And the constellations are beside the river Dinur, and in it they immerse.",
 "The constellations stand beside the river of fire, and they bathe in it.",
 "הנה׳ is the abbreviation of הנהר, 'the river'. וכו is read ובו, 'and in it' (כ and ב look alike). Compare Genesis Rabbah 78:1, where angels are made each day out of the river of fire.",
 {}),
# 4
("ועלה אחד מששים בגן, וגן אחד מס׳ בעדן, ועדן א׳ מס׳ בגיהנם:",
 "וְעוֹלָם אֶחָד מִשִּׁשִּׁים בַּגָּן וְגַן אֶחָד מִשִּׁשִּׁים בְּעֵדֶן וְעֵדֶן אֶחָד מִשִּׁשִּׁים בְּגֵיהִנֹּם",
 "Ve-olam echad mi-shishim ba-gan, ve-gan echad mi-shishim be-Eden, ve-Eden echad mi-shishim be-Geihinnom.",
 "And the world is one of sixty in the Garden, and the Garden one of sixty in Eden, and Eden one of sixty in Gehinnom.",
 "The world is a sixtieth of the Garden, the Garden a sixtieth of Eden, and Eden a sixtieth of Gehinnom.",
 "Talmud Pesachim 94a and Ta'anit 10a, which conclude that the whole world is like the lid on the pot of Gehinnom. The print has ועלה; it is read ועולם, 'and the world', as in the Talmud. מס׳ and א׳ are abbreviations of מששים and אחד.",
 {}),
# 5
("והעוסק תורה שהוא אחד מס׳ לחכמת מעלה ינצל ממתה ומגיהנ׳ ויבא לגן עדן, שנ׳ ה׳ בחכמה יסד ארץ:",
 "וְהָעוֹסֵק תּוֹרָה שֶׁהוּא אֶחָד מִשִּׁשִּׁים לְחָכְמַת מַעְלָה יִנָּצֵל מִמִּיתָה וּמִגֵּיהִנֹּם וְיָבֹא לְגַן עֵדֶן שֶׁנֶּאֱמַר אֲדֹנָי בְּחָכְמָה יָסַד אָרֶץ",
 "Ve-ha-osek Tora she-hu echad mi-shishim le-chokhmat ma'la yinnatsel mi-mita u-mi-Geihinnom ve-yavo le-Gan Eden, she-ne'emar Adonay be-chokhma yasad arets.",
 "And he who busies himself with Torah, which is one of sixty to the wisdom above, will be saved from death and from Gehinnom and will come to the Garden of Eden, as it is said: 'The LORD by wisdom founded the earth'.",
 "Whoever occupies himself with the Torah, which is a sixtieth of the wisdom on high, will be saved from death and from Gehinnom and will come into the Garden of Eden; as it is said, 'The LORD founded the earth by wisdom.'",
 "Proverbs 3:19. Compare Genesis Rabbah 17:5, which calls the Torah the unripe fruit of the wisdom above, in a list of things that are a sixtieth of something greater. The print has ממתה; it is read ממיתה, 'from death'. ומגיהנ׳ is the abbreviation of ומגיהנם; שנ׳ of שנאמר.",
 {}),
]
