"""One-time cut of the Videvdad (December 2026): Geldner's page headers -> parts.json. Kept as the record of the cut."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
P = """3 1:1-4|4 1:4-10|5 1:11-15|6 1:15-20|7 2:1-6|8 2:6-11|9 2:11-19|10 2:19-22|11 2:23-27|12 2:27-31|13 2:31-36|14 2:37-42|15 2:42-43 3:1-5
16 3:5-12|17 3:12-16|18 3:17-21|19 3:21-26|20 3:26-31|21 3:31-34|22 3:34-40|23 3:40-42 4:1-1|24 4:1-7|25 4:7-17|26 4:17-22|27 4:22-28
28 4:29-40|29 4:40-47|30 4:47-52|31 4:53-55 5:1-2|32 5:3-8|33 5:8-14|34 5:14-20|35 5:20-26|36 5:26-30|37 5:30-37|38 5:37-44|39 5:44-51
40 5:52-58|41 5:58-61|42 5:61-62 6:1-6|43 6:7-18|44 6:18-27|45 6:27-35|46 6:36-43|47 6:44-51|48 7:1-10|49 7:11-24|50 7:24-30|51 7:30-37
52 7:37-42|53 7:43-50|54 7:50-54|55 7:55-71|56 7:71-75|57 7:76-79 8:1-3|58 8:3-10|59 8:11-17|60 8:17-22|61 8:22-31|62 8:31-37|63 8:37-42
64 8:43-50|65 8:51-58|66 8:59-68|67 8:68-75|68 8:75-81|69 8:82-94|70 8:95-101|71 8:101-107 9:1-1|72 9:1-10|73 9:11-15|74 9:16-22|75 9:22-27
76 9:27-33|77 9:33-39|78 9:39-45|79 9:45-50|80 9:50-56|81 9:57-57 10:1-5|82 10:5-14|83 10:15-20 11:1-1|84 11:1-6|85 11:7-12|86 11:12-17 12:1-3
87 12:3-18|88 12:19-24 13:1-4|89 13:4-10|90 13:10-17|91 13:17-23|92 13:23-30|93 13:31-38|94 13:39-44|95 13:44-49|96 13:49-55|97 13:56-56 14:1-5
98 14:5-9|99 14:9-14|100 14:14-18 15:1-1|101 15:2-7|102 15:8-13|103 15:13-20|104 15:21-36|105 15:36-45|106 15:46-51 16:1-2|107 16:2-8|108 16:8-14
109 16:14-18|110 17:1-5|111 17:6-11|112 18:1-7|113 18:7-14|114 18:14-20|115 18:20-26|116 18:26-30|117 18:31-38|118 18:39-49|119 18:49-55|120 18:55-63
121 18:64-70|122 18:71-76|123 19:1-5|124 19:5-11|125 19:11-16|126 19:16-22|127 19:22-27|128 19:27-30|129 19:31-37|130 19:37-41|131 19:41-46
132 19:47-47 20:1-4|133 20:4-9|134 20:9-99 21:1-3|135 21:3-7|136 21:7-14|137 21:14-99 22:1-3|138 22:3-9|139 22:9-26"""
G = {1: 'The good lands and their plagues', 2: 'Yima', 3: 'The earth', 4: 'Contracts and assaults', 5: 'Death and purity', 6: 'Ground, water and the dead',
     7: 'Purity and healing', 8: 'Funerals', 9: 'The great purification', 10: 'The words that drive out the demons', 11: 'Prayers of purification',
     12: 'Mourning for relatives', 13: 'The dog', 14: 'The otter', 15: 'Grave sins; mother and child', 16: 'The days apart', 17: 'Hair and nails',
     18: 'The priest and the cock', 19: 'The temptation of Zarathushtra', 20: 'The first healer', 21: 'Waters and lights', 22: 'The healing prayer'}
if os.path.exists(os.path.join(H, 'parts.json')):
    raise SystemExit('parts.json exists: running this again would wipe its statuses')
ch = {}
for line in P.replace('\n', '|').split('|'):
    pg, *rs = line.split()
    for r in rs:
        c, s = r.split(':'); a, b = s.split('-')
        ch.setdefault(int(c), []).append((int(pg), int(a), int(b)))
parts = []
for c in sorted(ch):
    ps = ch[c]
    # half pages at the ends of a chapter count half
    k = 1 if c == 17 else max(1, round(len(ps) / 3))
    cuts = [round(i * len(ps) / k) for i in range(k + 1)]
    start = 1
    for j in range(k):
        seg = ps[cuts[j]:cuts[j + 1]]
        last = seg[-1][2]
        end_page = seg[-1][0]
        if j < k - 1 and ps[cuts[j + 1]][1] == last:      # the last section runs over the page
            end_page = ps[cuts[j + 1]][0]
        first_page = next(p for p, a, b in ps if a <= start <= b)
        pid = f'videvdad-{c:02d}' + (f'-{j + 1}' if k > 1 else '')
        final = j == k - 1
        rng = f'{start}–{"end" if last == 99 else last}'
        parts.append({'id': pid, 'seq': len(parts) + 1, 'chapter': c, 'group': f'Chapter {c} · {G[c]}',
                      'sections': rng, 'pages': f'{first_page}–{end_page}', 'cite': f'Vd. {c}.{rng}',
                      'file': pid + '.json', 'establish': True, 'status': 'published' if c == 17 else 'todo',
                      'starts': f'§ {start}' + (', the first line under the chapter heading' if start == 1 else ''),
                      'ends': 'the last line of the chapter' if final else f'the end of § {last}'})
        if c == 17:
            parts[-1].update(name='Hair and nails', establish=False)
        start = last + 1
doc = {'work': 'Vīdaēuuadāta', 'edition': 'K. F. Geldner, Avesta, the Sacred Books of the Parsis, III: Vendîdâd (Stuttgart: Kohlhammer, 1896); '
       '"pages" are its printed pages = source/pages/gNNN. Chapter 17 is the December 2026 pilot, read from Spiegel 1853 (build.py).', 'parts': parts}
json.dump(doc, open(os.path.join(H, 'parts.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for p in parts: print(p['id'], p['sections'], p['pages'])
print(len(parts))
