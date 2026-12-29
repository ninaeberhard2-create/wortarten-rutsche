import json, re, sys
sys.path.insert(0, '/home/claude/lex')
from wordfreq import zipf_frequency as zf
D = '/home/claude/lex/data/'
verbs = json.load(open(D + 'german-verbs-dict-3.3.0/package/dist/verbs.json'))
adjs = json.load(open(D + 'german-adjectives-dict-3.3.0/package/dist/adjectives.json'))
nouns = json.load(open(D + 'german-words-dict-3.3.0/package/dist/words.json'))
lex = json.load(open('/home/claude/lex/lex.json'))
byw = {}
for e in lex['L']:
    byw.setdefault(e[0], []).append(e)
def walk(x, out):
    if isinstance(x, str): out.add(x)
    elif isinstance(x, dict):
        for v in x.values(): walk(v, out)
    elif isinstance(x, list):
        for v in x: walk(v, out)
VF = {}
for inf, x in verbs.items():
    s = set([inf]); walk({k: v for k, v in x.items() if k in ('PRÄ', 'PRT', 'PA2', 'PA1', 'IMP', 'KJ1', 'KJ2')}, s)
    for f in s:
        if ' ' in f: continue
        VF.setdefault(f.lower(), set()).add(inf)
AF = {}
for a, x in adjs.items():
    s = set([a]); walk(x, s)
    for f in s:
        AF.setdefault(f.lower(), set()).add(a)
NF = {}
for n, x in nouns.items():
    s = set([n]); walk({k: v for k, v in x.items() if k != 'G'}, s)
    for f in s:
        NF.setdefault(f, set()).add(n)

def rows():
    out = []
    old = open('/home/claude/wdata.js').read()
    for m in re.finditer(r"^ \[('.*?)\],?\s*$", old, re.M):
        f = re.findall(r"'([^']*)'", m.group(1)); out.append(('alt', f))
    for l in open('/home/claude/lex/wx.txt').read().split('\n'):
        out.append(('neu', l.split('|')))
    return out

def readings(w, c):
    lw = w.lower(); r = []
    for x in byw.get(w, []):
        if x[1] != c: r.append(('gleich', x[1], w))
    if c != 'V':
        for inf in VF.get(lw, ()):
            r.append(('Verbform', inf, round(zf(inf, 'de'), 1)))
    else:
        for inf in VF.get(lw, ()):
            if inf != w: r.append(('Verbform', inf, round(zf(inf, 'de'), 1)))
    for a in AF.get(lw, ()):
        if c == 'A' and a == w: continue
        r.append(('Adjektivform', a, round(zf(a, 'de'), 1)))
    cap = w[0].upper() + w[1:]
    if c != 'N':
        for n in NF.get(cap, ()):
            g = nouns[n].get('G')
            r.append(('Nomen', n + '/' + str(g), round(zf(n, 'de'), 1)))
    else:
        low = w[0].lower() + w[1:]
        for n in NF.get(w, ()):
            if n != w: r.append(('Nomenform', n, round(zf(n, 'de'), 1)))
    return r

if __name__ == '__main__':
    R = rows(); print(len(R))
    from collections import Counter
    print(Counter(f[1] for s, f in R))
    for src, f in R:
        w, c = f[0], f[1]
        rd = readings(w, c)
        if rd:
            print(src, c, w, rd)
