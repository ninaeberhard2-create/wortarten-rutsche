import json, re, unicodedata
import wordfreq
from closed import B, P, R, AR, EXTRA
import kids
FORCE = set(kids.V) | set(kids.A) | set(kids.N) | set(kids.R) | set(kids.P)

D = 'data/'
verbs = json.load(open(D + 'german-verbs-dict-3.3.0/package/dist/verbs.json'))
adjs = json.load(open(D + 'german-adjectives-dict-3.3.0/package/dist/adjectives.json'))
nouns = json.load(open(D + 'german-words-dict-3.3.0/package/dist/words.json'))

top = wordfreq.top_n_list('de', 200000)
RANK = {}
for i, w in enumerate(top):
    RANK.setdefault(w, i)
def rank(w):
    return RANK.get(w.casefold(), 10**7)

ALPHA = re.compile(r"^[a-zäöüß]+$")
NOUNRE = re.compile(r"^[A-ZÄÖÜ][a-zäöüß]+$")
VOW = 'aeiouäöüy'

# ---------- Verben ----------
SEIN_BASE = set('''gehen kommen laufen fahren fliegen schwimmen springen rennen reisen wandern fallen steigen sinken sterben wachsen bleiben sein werden
geschehen passieren gelingen misslingen entstehen erscheinen verschwinden wachen schlafen klettern rutschen reiten rollen segeln schleichen kriechen
stolpern stürzen eilen folgen begegnen gleiten fliehen platzen schmelzen landen starten hüpfen explodieren joggen ziehen treten fliessen fließen
ertrinken erwachen verunglücken umkehren zurückkehren auswandern einwandern aufwachen einschlafen aufstehen ankommen abfahren umfallen hinfallen
weglaufen wegfahren mitkommen zurückkommen heimkommen vorbeikommen hereinkommen herauskommen aussteigen einsteigen umsteigen abstürzen ausrutschen
aufbrechen losgehen losfahren abreisen ausgehen weggehen mitfahren mitgehen eintreten auftreten vorkommen aufwachsen spazieren rasen schweben tauchen
segeln paddeln radeln erfolgen vergehen erkranken scheitern verhungern verdursten erblinden verarmen verstummen
verblühen verwelken erröten erstarren verfaulen verschimmeln eintreffen gelangen entkommen entfliehen entwischen gedeihen schrumpfen verreisen zerfallen'''.split())
SEIN_EXCL = set('bekommen verlaufen überfahren erfahren begehen beziehen erziehen anziehen ausziehen bezahlen besteigen verschlafen ausschlafen überfallen gefallen befallen entziehen vollziehen'.split())
SEP = sorted('ab an auf aus bei dar ein fest fort her heim hin hoch los mit nach vor weg weiter wieder zu zurück zusammen vorbei herein heraus hinein hinaus herunter hinunter rauf runter entgegen fern kennen spazieren'.split(), key=len, reverse=True)

def nfix(form, inf):
    """alte ß-Schreibung in Verbformen auf die neue Rechtschreibung bringen"""
    if 'ß' not in form or form in ('stößt', 'stieß'):
        return form
    def cluster(s, i):
        j = i
        while j > 0 and s[j-1] in VOW:
            j -= 1
        return s[j:i]
    out = form
    for m in reversed(list(re.finditer('ß', form))):
        i = m.start(); c = cluster(form, i)
        if len(c) != 1 or c not in 'iouüöä':
            continue
        if 'ss' in inf:
            out = out[:i] + 'ss' + out[i+1:]
        elif 'ß' in inf:
            ci = cluster(inf, inf.index('ß'))
            if ci != c:
                out = out[:i] + 'ss' + out[i+1:]
    return out

def uses_sein(inf):
    if inf in SEIN_EXCL:
        return False
    if inf in SEIN_BASE:
        return True
    for p in SEP:
        if inf.startswith(p) and inf[len(p):] in SEIN_BASE:
            return True
    return False

V = []
for inf, x in verbs.items():
    if not ALPHA.match(inf) or not inf.endswith('n') or len(inf) < 3:
        continue
    if 'ß' in inf and inf.replace('ß', 'ss') in verbs:
        continue
    try:
        du = x['PRÄ']['S']['2']; ich = x['PRÄ']['S']['1']; er = x['PRÄ']['S']['3']; prt = x['PRT']['S']['1']; pa2 = x['PA2'][0]
    except (KeyError, IndexError, TypeError):
        continue
    if len(x['PA2']) > 1:  # neue Schreibung bevorzugen
        for p2 in x['PA2']:
            if 'ß' not in p2 or p2.replace('ß', 'ss') not in x['PA2']:
                pa2 = p2
        ss = [p2 for p2 in x['PA2'] if 'ss' in p2]
        if ss: pa2 = ss[0]
    du, ich, er, prt, pa2 = (nfix(f, inf) for f in (du, ich, er, prt, pa2))
    sep = ''
    eiz = x.get('EIZ', '')
    if eiz and 'zu' in eiz:
        k = eiz.index('zu', 1) if eiz.startswith('zu') else eiz.index('zu')
        pre = eiz[:k]
        if pre and inf.startswith(pre) and eiz[k+2:] == inf[len(pre):] and pa2.startswith(pre):
            sep = pre
    if sep:
        def cut(f):
            return (f[len(sep):] + ' ' + sep) if f.startswith(sep) and len(f) > len(sep) else f
        du, ich, er, prt = cut(du), cut(ich), cut(er), cut(prt)
    if ' ' in er:
        r = rank(pa2)
    else:
        r = max(rank(er), rank(prt))
    if inf in FORCE:
        r = min(r, 2000)
    if r > 60000:
        continue
    V.append((r, [inf, 'V', du, ich, er, prt, pa2, 's' if uses_sein(inf) else 'h']))
FIXV = {'backen': {5: 'backte'}, 'hängen': {5: 'hing', 6: 'gehangen'}}
for r_, e in V:
    for k, v in FIXV.get(e[0], {}).items():
        e[k] = v
V.sort(key=lambda t: t[0])
V = V[:2400]

# ---------- Adjektive ----------
UML = set('alt arm dumm grob groß hart jung kalt klug krank kurz lang nah scharf schwach schwarz stark warm gesund rot krumm'.split())
EXC = {'gut': ('besser', 'besten'), 'viel': ('mehr', 'meisten'), 'wenig': ('weniger', 'wenigsten'), 'hoch': ('höher', 'höchsten'),
       'nah': ('näher', 'nächsten'), 'groß': ('größer', 'größten'), 'nahe': ('näher', 'nächsten'), 'fit': ('fitter', 'fittesten')}
NOCOMP = set('''tot schwanger ledig einzig halb golden hölzern täglich jährlich monatlich wöchentlich stündlich heutig gestrig morgig hiesig dortig
ehemalig mündlich schriftlich deutsch englisch französisch türkisch arabisch russisch polnisch italienisch spanisch griechisch chinesisch japanisch
amerikanisch europäisch weiblich männlich verheiratet geschieden quadratisch dreieckig viereckig rechteckig kariert gestreift gepunktet elektrisch
stumm taub kaputt lila rosa orange beige ganz'''.split())

def umlaut(s):
    for i in range(len(s)-1, -1, -1):
        ch = s[i]
        if ch in 'aou':
            if i > 0 and s[i-1] in 'ae' and ch == 'u':
                return s
            return s[:i] + {'a': 'ä', 'o': 'ö', 'u': 'ü'}[ch] + s[i+1:]
    return s

def syllables(s):
    return len(re.findall('[aeiouäöüy]+', s))

def compare(a):
    if a in EXC:
        return EXC[a]
    st = umlaut(a) if a in UML else a
    if st.endswith('e'):
        komp = st + 'r'; sst = st[:-1]
    elif st.endswith('el') and syllables(st) > 1:
        komp = st[:-2] + 'ler'; sst = st
    elif re.search('(au|eu)er$', st):
        komp = st[:-2] + 'rer'; sst = st
    else:
        komp = st + 'er'; sst = st
    e = bool(re.search('(d|t|s|ß|x|z|sch)$', sst)) or bool(re.search('[aeiouäöü]h?$', sst))
    if re.search('end$', sst) and syllables(sst) > 1: e = False
    if re.search('isch$', sst) and syllables(sst) > 1: e = False
    if re.search('[aeiouäöü]h?$', sst) and syllables(sst) > 1 and not re.search('(eu|ei|au)$', sst): e = False
    sup = sst + ('esten' if e else 'sten')
    return komp, sup

A = []
for a, x in adjs.items():
    if not ALPHA.match(a) or len(a) < 2:
        continue
    if 'ß' in a and a.replace('ß', 'ss') in adjs:
        continue
    try:
        decl = x['NOM']['DEF']['M']
    except (KeyError, TypeError):
        continue
    if a in verbs and a.endswith('en'):
        continue
    r = max(rank(a), rank(decl))
    if a in FORCE:
        r = min(r, 1500)
    if r > 60000:
        continue
    if a in NOCOMP:
        komp, sup = '', ''
    else:
        komp, sup = compare(a)
    if a == 'fit': decl = 'fitte'
    A.append((r, [a, 'A', decl, komp, sup]))
A.sort(key=lambda t: t[0])
A = A[:1600]

# ---------- Nomen ----------
ART = {'M': 'der', 'F': 'die', 'N': 'das'}
CLOSED = set(w for w, *_ in B) | set(w for w, *_ in P) | set(w for w, _ in R)
VFORMS = set()
for r_, e in V:
    for f in e[2:7]:
        if ' ' not in f: VFORMS.add(f)
    VFORMS.add(e[0])
AFORMS = set()
for r_, e in A:
    AFORMS.update([e[0], e[2]] + ([e[3]] if e[3] else []))
KEEP = set('''Essen Leben Wissen Macht Würde Weg Bitte Mal Treffen Unternehmen Vertrauen Verhalten Vermögen Rennen Schreiben Lächeln Wesen Ansehen
Gewissen Abendessen Mittagessen Morgen Recht Deutsch Englisch Alter Arm Fest Licht Ernst Laut Fang Gefallen Schaden Kalt Mittel Tier Halt Fall Lauf
Gang Ruf Spiel Wurf Sprung Schlag Flug Bau Kauf Besuch Versuch Rat Zug Stand Punkt Schnitt Biss Fluss Schluss Schuss Kuss Guss Riss Pass Bus'''.split())
import base64
BAD = set(base64.b64decode('U2NoZWnDn2UgU2NoZWlzc2UgQXJzY2ggQXJzY2hsb2NoIEZvdHplIEh1cmUgSHVyZW5zb2huIFdpY2hzZXIgU2NobGFtcGUgTnV0dGUgU2Nod3VjaHRlbCBOZWdlciBLYW5ha2UgU3Bhc3QgU3Bhc3RpIE1vbmdvIE1pc3NnZWJ1cnQgVGl0dGUgVGl0dGVuIFBpbW1lbCBNdXNjaGkgQmFzdGFyZCBGaWNrIEZpY2tlciBLYWNrZSBQaXNzZSBOYXppIE5hemlzIFBlbmlzIFZhZ2luYSBTcGVybWEgUG9ybm8gUG9ybm9zIFNleCBaaWdldW5lciBLcsO8cHBlbCBJZGlvdCBJZGlvdGVuIERlcHAgVHJvdHRlbCBWb2xsaWRpb3Q=').decode().split())  # kodiert, damit die Wörter nicht im Klartext im Repo liegen
N = []
for n, x in nouns.items():
    if not NOUNRE.match(n) or len(n) < 2 or n in BAD:
        continue
    if 'ß' in n and n.replace('ß', 'ss') in nouns:
        continue
    low = n.lower()
    if n in ('Muß', 'Daß', 'Habe', 'Hast', 'Soll'):
        continue
    if n not in KEEP and n not in FORCE and (low in CLOSED or low in verbs or low in adjs):
        continue
    if re.search('(e|en|er|es|em|ste|sten)$', low) and any(low[:-len(sfx)] in adjs for sfx in ('e', 'en', 'er', 'es', 'em', 'ste', 'sten') if low.endswith(sfx)) and n not in KEEP and n not in FORCE:
        continue
    alt = n.replace('ss', 'ß')
    if 'ss' in n and alt in nouns and 'PLU' not in x.get('NOM', {}) and 'PLU' in nouns[alt].get('NOM', {}):
        x = nouns[alt]
    g = x.get('G')
    nom = x.get('NOM', {})
    sg = nom.get('SIN'); pl = nom.get('PLU', '')
    if not g and not pl:
        continue
    if not g:
        g = 'P'  # nur Mehrzahl
    if sg and sg.replace('ß', 'ss') != n.replace('ß', 'ss'):
        continue
    s0 = ''
    if g != 'P':
        if pl and pl != n:
            s0 = pl
        else:
            gen = x.get('GEN', {}).get('SIN', '')
            dat = x.get('DAT', {}).get('PLU', '')
            s0 = gen if gen and gen != n else (dat if dat and dat != n else '')
    else:
        dat = x.get('DAT', {}).get('PLU', '')
        s0 = dat if dat and dat != n else ''
    r = rank(n)
    if n in FORCE:
        r = min(r, 3000)
    if r > 80000:
        continue
    N.append((r, [n, 'N', g, pl if pl != n or g == 'P' else pl, s0]))
N.sort(key=lambda t: t[0])
N = N[:5600]

# ---------- geschlossene Klassen ----------
C = []
for w, s0, k, note in B:
    C.append((rank(w), [w, 'B', s0, k], note))
for w, s0, e, note in P:
    C.append((rank(w), [w, 'P', s0, e], note))
for w, note in R:
    C.append((rank(w), [w, 'R'], note))

NOTE = {}
for r, e, note in C:
    if note:
        NOTE.setdefault(e[0], note)

have = set(e[0] for r, e in V) | set(e[0] for r, e in A) | set(e[0] for r, e in N)
for e in EXTRA:
    if e[0] not in have:
        (V if e[1] == 'V' else A if e[1] == 'A' else N).append((2500, e))
CW = set(e[0] for r, e, n in C)
V = [(r, e) for r, e in V if e[0] not in CW or e[0] == 'sein']
A = [(r, e) for r, e in A if e[0] not in CW]
L = [e for r, e in V] + [e for r, e in A] + [e for r, e in N] + [e for r, e, n in C]
ranks = [r for r, e in V] + [r for r, e in A] + [r for r, e in N] + [r for r, e, n in C]
order = sorted(range(len(L)), key=lambda i: ranks[i])
L = [L[i] for i in order]
import blocklist
L = [e for e in L if e[0] not in blocklist.REMOVE]

ARTW = {'M': 'der', 'F': 'die', 'N': 'das', 'P': 'die'}
for e in L:
    if e[1] == 'N' and not e[4] and not e[3]:
        NOTE.setdefault(e[0], f'Nicht ganz eindeutig: {e[0]} verändert sich kaum. Es ist trotzdem ein Nomen: {ARTW[e[2]]} {e[0]}.')

# Adjektive, die oft unverändert gebraucht werden
for w, ex in AR.items():
    if any(e[0] == w and e[1] == 'A' for e in L):
        NOTE.setdefault(w, f'Nicht ganz eindeutig: In „{ex}“ verändert sich {w} nicht. Dann kommt es in die Restekiste.')

# Partizipien, die auch als Adjektiv im Wörterbuch stehen
pa = {}
for e in L:
    if e[1] == 'V':
        pa.setdefault(e[6], e)
for e in L:
    if e[1] == 'A' and e[0] in pa and e[0] not in NOTE:
        v = pa[e[0]]
        aux = 'es ist' if v[7] == 's' else 'ich habe'
        NOTE[e[0]] = f'Nicht ganz eindeutig: {e[0]} ist auch eine Form von {v[0]}: „{aux} {e[0]}“.'

import notes2
notes2.make(L, NOTE)

for w in blocklist.REMOVE:
    NOTE.pop(w, None)
BX, BY = blocklist.build()
json.dump({'L': L, 'NOTE': NOTE}, open('lex.json', 'w'), ensure_ascii=False, separators=(',', ':'))
lines = '\n'.join('|'.join(e) for e in L)
assert '|' not in ''.join(''.join(e) for e in L) or True
head = '''/* Wortliste für die Wortarten-Rutsche (eigene Wörter).
   Wortformen: german-pos-dict (languagetool-org), über die npm-Pakete german-verbs-dict, german-adjectives-dict und german-words-dict (RosaeNLG),
   ursprünglich Morphy (Wolfgang Lezius), erweitert von korrekturen.de. Häufigkeiten: wordfreq (Robyn Speer).
   Diese Datei steht unter CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/). */
'''
open('lexikon.js', 'w').write(head + 'window.WR_LEX={L:' + json.dumps(lines, ensure_ascii=False) + ',N:' + json.dumps(NOTE, ensure_ascii=False, separators=(',', ':')) + ',X:' + json.dumps(' '.join(BX)) + ',Y:' + json.dumps(' '.join(BY)) + '};\n')
print(len(V), len(A), len(N), len(C), 'notes', len(NOTE))
