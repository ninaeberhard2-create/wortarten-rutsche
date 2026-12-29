"""Sperrliste für eigene Wörter: Schimpfwörter, obszöne und abwertende Wörter.
Im Spiel stehen nur Prüfsummen (FNV-1a), nicht die Wörter selbst."""
import json, base64
_d = lambda b: base64.b64decode(b).decode()  # Wörter stehen kodiert hier, damit sie nicht im Klartext im Repo liegen
REMOVE = set(_d('YmVzY2hpc3NlbiBzY2hlacOfZW4gdmVyZGFtbXQgZXJvdGlzY2ggc2V4eSBiZXNvZmZlbiBCb3JkZWxsIEZyZXNzZSBLb3R6ZSBLb25kb20gTmlwcGVsIEhvZGVuIEJ1c2VuIFBlbm5lciBQcm9zdGl0dWllcnRlIFByb3N0aXR1dGlvbiBPcmdhc211cyBMdWRlciBWZXJnZXdhbHRpZ3VuZyB2ZXJnZXdhbHRpZ2VuIE5lb25hemk=').split())
LEMMAS = _d('Zmlja2VuIGJ1bXNlbiBwb3BwZW4gd2ljaHNlbiBzY2hlacOfZW4ga2Fja2VuIHBpc3NlbiBrb3R6ZW4gZnVyemVuIHB1cHNlbiBnZWlsIHNleHkgZXJvdGlzY2ggYmVzY2hpc3NlbiB2ZXJkYW1tdCBiZXNvZmZlbiBBcnNjaCBBcnNjaGxvY2ggRm90emUgSHVyZSBOdXR0ZSBTY2hsYW1wZSBXaWNoc2VyIFNjaHd1Y2h0ZWwgTmVnZXIgS2FuYWtlIFNwYXN0IFNwYXN0aSBTcGFja28gTW9uZ28gTWlzc2dlYnVydCBUaXR0ZSBQaW1tZWwgTXVzY2hpIEJhc3RhcmQgRmljayBGaWNrZXIgS2Fja2UgUGlzc2UgUG9ybm8gU2V4IFppZ2V1bmVyIEtyw7xwcGVsIElkaW90IERlcHAgVHJvdHRlbCBWb2xsaWRpb3QgUGVuaXMgVmFnaW5hIEhvZGVuIE5pcHBlbCBCdXNlbiBLb25kb20gQm9yZGVsbCBQcm9zdGl0dWllcnRlIE9yZ2FzbXVzIFNwZXJtYSBMdWRlciBUdW50ZSBQZW5uZXIgQXNzaSBOYXppIEtvdHplIEh1cmVuc29obiBMdXNjaGUgRmxpdHRjaGVuIE1pc3RzdMO8Y2sgRHJlY2tzYXUgRHJlY2tzYWNrIERyZWNrc2tlcmwgU2NoZWnDn2tlcmwgU2NobGl0emF1Z2UgUG9sYWNrZSBLw7xtbWVsdMO8cmtlIEl0YWtlciBNb2hyIEZ1cnogUHVwcyBTY2hlacOfZSBWZXJnZXdhbHRpZ3VuZyB2ZXJnZXdhbHRpZ2Vu').split()
STEMS = _d('c2NoZWlzcyBiZXNjaGlzcyBmaWNrIGZvdHogaHVyZSBudXR0ZSB3aWNocyB3aXh4IHdpeGVyIHNjaHd1Y2h0ZWwgbmVnZXIga2FuYWsgc3Bhc3QgdGl0dGUgcGltbWVsIHBvcm5vIHNwZXJtYSB6aWdldW5lciBrYWNrIHBpc3Mga290eiBnZWlsIGFyc2NoIGlkaW90IHRyb3R0ZWwgbWlzc2dlYnVydCB2ZXJnZXdhbHQgbmF6aSBqdWRlbnNhdSBzY2hsaXR6YXVnIHBvbGFjayBrdW1tZWx0dXJr').split()
def fold(s):
    return s.lower().replace('ä', 'a').replace('ö', 'o').replace('ü', 'u').replace('ß', 'ss')
def h(s):
    x = 0x811c9dc5
    for ch in s:
        x ^= ord(ch); x = (x * 0x01000193) & 0xffffffff
    d = '0123456789abcdefghijklmnopqrstuvwxyz'; o = ''
    while True:
        x, r = divmod(x, 36); o = d[r] + o
        if not x: return o
def walk(x, out):
    if isinstance(x, str): out.add(x)
    elif isinstance(x, dict):
        for v in x.values(): walk(v, out)
    elif isinstance(x, list):
        for v in x: walk(v, out)
def forms():
    D = 'data/'
    verbs = json.load(open(D + 'german-verbs-dict-3.3.0/package/dist/verbs.json'))
    adjs = json.load(open(D + 'german-adjectives-dict-3.3.0/package/dist/adjectives.json'))
    nouns = json.load(open(D + 'german-words-dict-3.3.0/package/dist/words.json'))
    out = set()
    for w in LEMMAS:
        s = {w}
        for src in (verbs, adjs, nouns):
            if w in src: walk(src[w], s)
        for f in s:
            for part in f.split():
                if len(part) > 2: out.add(fold(part))
    # Formen, die auch harmlose Wörter sind, nicht sperren
    out -= {'fresse', 'vogeln', 'mist', 'sau', 'piste'}
    return out
def is_bad(t, X, Y):
    f = fold(t)
    if h(f) in X: return True
    for i in range(len(f)):
        for l in range(4, 11):
            if i + l > len(f): break
            if h(f[i:i + l]) in Y:
                if h(f[i:i + 5]) == 'fw7bk' and i > 0 and not f[:i].endswith('ver'): continue
                if h(f[i:i + 4]) == 'w44bqz' and i > 0 and f[i - 1] == 'c': continue
                return True
    return False
def build():
    ex = forms()
    return sorted(set(h(x) for x in ex)), sorted(set(h(fold(s)) for s in STEMS))
