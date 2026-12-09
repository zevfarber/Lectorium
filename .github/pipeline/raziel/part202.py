# raziel-202: scan p. 42 lines 27-31 (fol. 21b). A table of the planets that serve the hours of each night and day, by their initials.
EMEND = []
PV = {"ש": ("שַׁבְּתַאי", "Shabbetai"), "צ": ("צֶדֶק", "Tsedek"), "ץ": ("צֶדֶק", "Tsedek"), "ם": ("מַאְדִּים", "Ma'adim"), "מ": ("מַאְדִּים", "Ma'adim"),
      "ח": ("חַמָּה", "Chamma"), "נ": ("נֹגַהּ", "Noga"), "ק": ("נֹגַהּ", "Noga"), "כ": ("כּוֹכָב", "Kokhav"), "ב": ("כּוֹכָב", "Kokhav"), "ל": ("לְבָנָה", "Levana")}
ORD = {"א׳": ("רִאשׁוֹן", "rishon"), "ב׳": ("שֵׁנִי", "sheni"), "ג׳": ("שְׁלִישִׁי", "shelishi"), "ד׳": ("רְבִיעִי", "revi'i"), "ה׳": ("חֲמִישִׁי", "chamishi"), "ו׳": ("שִׁשִּׁי", "shishi"), "ז׳": ("שְׁבִיעִי", "shevi'i")}
EN = {"ש": "Saturn", "צ": "Jupiter", "ץ": "Jupiter", "ם": "Mars", "מ": "Mars", "ח": "Sun", "נ": "Venus", "ק": "Venus", "כ": "Mercury", "ב": "Mercury", "ל": "Moon"}
def grp(g):
    ls = [c for c in g if c in PV]
    return "־".join(PV[c][0] for c in ls), "-".join(PV[c][1] for c in ls), ", ".join(EN[c] for c in ls)
def row(t):
    # t like "ליל א׳: כל״ש צמחק ..."
    toks = t.rstrip(".").replace(":", "").split()
    v, tr, en = [], [], []
    kind = {"ליל": ("לֵיל", "Leil", "Night"), "יום": ("יוֹם", "Yom", "Day")}[toks[0]]
    v += [kind[0], ORD[toks[1]][0]]; tr += [kind[1], ORD[toks[1]][1] + ":"]
    for g in toks[2:]:
        a, b, c = grp(g); v.append(a); tr.append(b); en.append(c)
    num = ["first", "second", "third", "fourth", "fifth", "sixth", "seventh"][list(ORD).index(toks[1])]
    return v, tr, f"{kind[2]} of the {num} day: " + "; ".join(en) + "."
ROWS = ["ליל א׳: כל״ש צמחק כל״ש צ״מ.", "יום א׳: חנ״כל שצמ״ח כנ״ל חנ״כל.", "ליל ג׳: נכ״ל שצ״ם חנ״כל שצמ״ח.", "יום ב׳: לשצ״מח חנ״כל שצמ״ח.",
        "ליל ד׳: שצמ״ח חנ״כל.", "ליל ה׳: חנ״בל שצ״ם חנ״כל.", "יום ה׳: צ״מ חנכ״ל שצ״ם חנ״ב.", "ליל ו׳: לשצ״ם חנ״כל שצמ״ח.",
        "יום ו׳: נכ״ל שצ״ם חנ״כל ש״ץ.", "ליל ז׳: מחנ״כל שצ״ם חנ״כל.", "יום ז׳: שצ״ם חנ״כל שצ״ם ח״נ."]
NOTES = {0: "Each group of letters is a run of planet initials: ש Saturn, צ Jupiter, מ Mars, ח the Sun, נ Venus, כ Mercury, ל the Moon. The night opens with Mercury, as the summary at the end says, and its twelve letters run in the fixed order Saturn, Jupiter, Mars, Sun, Venus, Mercury, Moon; the count checks. The print has צמחק, with ק where the order needs נ, Venus; we read it so.",
         1: "The day opens with the Sun, the Sunday planet. As printed this row has fifteen letters, not twelve; כנ״ל may instead be the common abbreviation 'as above'. We give it as printed.",
         2: "The print jumps from the first night to the third: there is no second night. The third night opens with Venus, which fits the summary below.",
         3: "The second day opens with the Moon, the Monday planet; the count of letters in this row is not twelve.",
         4: "The fourth night opens with Saturn, as in the summary below. There is no third or fourth day in the print.",
         5: "The fifth night opens with the Sun. The print has חנ״בל, with ב for כ (Mercury); we read it so.",
         6: "The fifth day opens with Jupiter, the Thursday planet. The print has חנ״ב, with ב for כ.",
         7: "The sixth night opens with the Moon.",
         8: "The sixth day opens with Venus, the Friday planet. ש״ץ is Saturn and Jupiter, with the final form of tsadi.",
         9: "The seventh night opens with Mars.",
         10: "The seventh day opens with Saturn, the Sabbath planet."}
U = [("סדור הלוך המזלות המשמשים בתחלה",
      "סִדּוּר הִלּוּךְ הַמַּזָּלוֹת הַמְשַׁמְּשִׁים בַּתְּחִלָּה",
      "Siddur hillukh ha-mazzalot ha-meshammeshim ba-techilla",
      "The order of the course of the planets that serve first",
      "The order in which the planets take their turns, hour by hour",
      "A heading. 'Mazzalot' here means the seven planets. Each hour of the day and of the night is served by one planet in turn, and the planet of the first hour gives its name to that day or night.",
      {"p": True, "fig": [{"f": "table.png", "w": 1000, "h": 120, "cap": "The table of planetary hours on fol. 21b (Amsterdam 1701), shown as printed"}]})]
for k, t in enumerate(ROWS):
    v, tr, en = row(t)
    U.append((t, " ".join(v), " ".join(tr), en, None, NOTES.get(k, ""), {}))
U.append(("ונמצא סדר הלילות: כצנ״ש חל״ם.",
          "וְנִמְצָא סֵדֶר הַלֵּילוֹת כּוֹכָב־צֶדֶק־נֹגַהּ־שַׁבְּתַאי חַמָּה־לְבָנָה־מַאְדִּים",
          "Ve-nimtsa seder ha-leilot: Kokhav-Tsedek-Noga-Shabbetai Chamma-Levana-Ma'adim.",
          "And the order of the nights is found: Mercury, Jupiter, Venus, Saturn; Sun, Moon, Mars.",
          "So the nights open in this order: Mercury, Jupiter, Venus, Saturn, the Sun, the Moon, Mars.",
          "This is the planet of the first hour of each night, from the first night (Saturday night) to the seventh. It is the standard order of the planetary hours, and it checks.",
          {}))
