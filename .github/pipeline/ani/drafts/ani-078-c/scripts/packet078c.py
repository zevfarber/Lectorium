"""Parse drafts/ani-078-c/packet.md into the established word list: [{'signs': [...], 'q': str|None, 'line': int}].
Codes and q are taken from the packet lines '- wN · CODE=char ... · q ... · ...'; nothing is retyped."""
import re

PACKET = '/home/user/Lectorium/.github/pipeline/ani/drafts/ani-078-c/packet.md'


def load():
    words, line = [], None
    for raw in open(PACKET, encoding='utf-8'):
        m = re.match(r'## Plate XXVI, line (\d+)', raw)
        if m:
            line = int(m.group(1))
            continue
        m = re.match(r'- w(\d+) · (.*)', raw.rstrip('\n'))
        if not m:
            continue
        idx = int(m.group(1))
        assert idx == len(words), (idx, len(words))
        fields = m.group(2).split(' · ')
        signs = [t.split('=')[0] for t in fields[0].split()]
        assert fields[1].startswith('q '), fields[1]
        q = fields[1][2:].strip()
        words.append({'signs': signs, 'q': None if q == '—' else q, 'line': line})
    return words


if __name__ == '__main__':
    W = load()
    print(len(W), sum(len(w['signs']) for w in W))
