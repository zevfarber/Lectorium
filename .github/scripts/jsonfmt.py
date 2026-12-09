"""Write a JSON file back in the layout it already has (indent width or compact), so a back-fill's diff shows only
what changed."""
import json, re


def layout(path):
    txt = open(path, encoding='utf-8').read()
    m = re.match(r'\{\s*\n( +)"', txt)
    return (len(m.group(1)) if m else None), txt.endswith('\n')


def save(path, data, fmt):
    indent, nl = fmt
    with open(path, 'w', encoding='utf-8') as fh:
        if indent is None:
            json.dump(data, fh, ensure_ascii=False, separators=(',', ':') if not _spaced(path) else None)
        else:
            json.dump(data, fh, ensure_ascii=False, indent=indent)
        if nl:
            fh.write('\n')


_SP = {}


def _spaced(path):
    return _SP.get(path, True)


def load(path):
    txt = open(path, encoding='utf-8').read()
    _SP[path] = bool(re.match(r'\{"[^"]*": ', txt))
    return json.loads(txt)
