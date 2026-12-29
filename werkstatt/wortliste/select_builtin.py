"""Wählt neue eingebaute Wörter so aus, dass jede Probe eindeutig ausgeht."""
import json, re
import wordfreq
import kids
from closed import P as PCL

lex = json.load(open('lex.json'))
L = lex['L']; NOTE = lex['NOTE']
byw = {}
for e in L:
    byw.setdefault(e[0], []).append(e)

verbs = json.load(open('data/german-verbs-dict-3.3.0/package/dist/verbs.json'))
adjs = json.load(open('data/german-adjectives-dict-3.3.0/package/dist/adjectives.json'))
nouns = json.load(open('data/german-words-dict-3.3.0/package/dist/words.json'))
ALLDU = set()
ALLFORMS = set()
for inf, x in verbs.items():
    try:
        for t in ('PRÄ', 'PRT'):
            for p in ('1', '2', '3'):
                ALLFORMS.add(x[t]['S'][p].lower()); ALLFORMS.add(x[t]['P'][p].lower())
        ALLDU.add(x['PRÄ']['S']['2'].lower())
        for p2 in x['PA2']: ALLFORMS.add(p2.lower())
    except Exception:
        pass
    ALLFORMS.add(inf.lower())
top = wordfreq.top_n_list('de', 200000)
REAL = set(w for w in top[:40000])
def real(w):
    w = w.lower()
    return w.casefold() in REAL or w in ALLFORMS or w in adjs or w.capitalize() in nouns

old = open('/home/claude/wdata.js').read()
OLDW = re.findall(r"^ \['([^']+)', '([VANBPR])'", old, re.M)
OLD = set(w for w, c in OLDW)

def stem(w):
    return w[:-1] if w.endswith('e') else w

def check(e):
    w, c = e[0], e[1]
    lw = w.lower()
    why = []
    if w in NOTE:
        why.append('Hinweis')
    if len(set(x[1] for x in byw.get(w, []))) > 1:
        why.append('mehrdeutig')
    if c in 'ANBP':
        du = (stem(lw) + 'st')
        if du in ALLDU or real(du):
            why.append('du-Probe echt: ' + du)
        if (lw + 'en') in verbs or (lw + 'n') in verbs or (stem(lw) + 'en') in verbs:
            why.append('Verb dazu')
        ge = 'ge' + stem(lw) + 't'
        if real(ge):
            why.append('Partizip echt: ' + ge)
    if c in 'NBP':
        if lw in adjs:
            why.append('auch Adjektiv')
        k = lw + ('r' if lw.endswith('e') else 'er')
        if real(k):
            why.append('Steigerung echt: ' + k)
    if c == 'A':
        if not e[3]:
            why.append('nicht steigerbar')
        if lw.capitalize() in nouns and lw.capitalize() in byw:
            why.append('auch Nomen')
    if c == 'N':
        if not e[3] or e[2] == 'P':
            why.append('keine Mehrzahl')
        if not e[4]:
            why.append('keine Startform')
        if len(w) < 3:
            why.append('zu kurz')
    if c == 'V':
        if e[5] == w or ' ' in e[2]:
            why.append('Form')
    if c == 'R':
        s0 = lw + ('n' if lw.endswith('e') else 'e')
        if real(s0):
            why.append('Startform echt: ' + s0)
        if lw in adjs or lw.capitalize() in nouns or lw in ALLFORMS:
            why.append('auch andere Wortart')
    return why

out = {}; rej = {}
for c, cand in (('V', kids.V), ('A', kids.A), ('N', kids.N), ('P', kids.P), ('R', kids.R)):
    sel = []
    for w in dict.fromkeys(cand):
        if w in OLD:
            continue
        es = [x for x in byw.get(w, []) if x[1] == c]
        if not es:
            rej[w] = ['fehlt im Wörterbuch']; continue
        why = check(es[0])
        if why:
            rej[w] = why; continue
        sel.append(es[0])
    out[c] = sel
for c in out:
    print(c, len(out[c]))
json.dump({'sel': out, 'rej': rej}, open('builtin_sel.json', 'w'), ensure_ascii=False, indent=0)
print('abgelehnt:', len(rej))
for w, why in list(rej.items()):
    print(' ', w, why)
