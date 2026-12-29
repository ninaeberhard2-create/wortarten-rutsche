import json, re, sys
sys.path.insert(0, '/home/claude/lex'); sys.path.insert(0, '/home/claude/lex/chk')
src = open('/home/claude/lex/select_builtin.py').read().split("out = {}; rej = {}")[0]
G = {}; exec(src, G)
check, byw, real = G['check'], G['byw'], G['real']
from flags import rows, VF
lex = json.load(open('/home/claude/lex/lex.json')); NOTE = lex['NOTE']
TPL_NOTES = {'jeder', 'welcher', 'mancher', 'irgendein', 'sie'}
MANUAL = {'spannend': 'Partizip von spannen', 'wütend': 'Partizip von wüten'}

def problems(w, c, src='neu'):
    p = []
    if w in NOTE: p.append('Hinweis: ' + NOTE[w][22:])
    if w in TPL_NOTES: p.append('Hinweis im Spiel')
    cls = set(x[1] for x in byw.get(w, []))
    if len(cls) > 1: p.append('mehrere Wortarten: ' + ''.join(sorted(cls)))
    if w in MANUAL: p.append(MANUAL[w])
    if c in 'ANBPR' and w.lower() in VF and not (c == 'A' and False):
        infs = [i for i in VF[w.lower()] if i != w]
        if infs: p.append('Verbform von ' + ','.join(sorted(infs)[:3]))
    es = [x for x in byw.get(w, []) if x[1] == c]
    if es:
        why = [y for y in check(es[0]) if y != 'Hinweis' and y != 'mehrdeutig']
        if src == 'alt':
            why = [y for y in why if not y.startswith('Startform echt')]  # alte R-Zeilen haben eigene Startform
        p += why
    else:
        p.append('fehlt im Wörterbuch')
    return p

if __name__ == '__main__':
    bad = []
    for s, f in rows():
        pr = problems(f[0], f[1], s)
        if pr: bad.append((s, f[1], f[0], pr))
    for b in bad: print(*b)
    print(len(bad))
