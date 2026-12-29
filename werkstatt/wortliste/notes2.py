"""Weitere Hinweise für eigene Wörter: andere Lesarten, Groß/klein, verwandte Wörter."""
PFX = 'Nicht ganz eindeutig: '
ART = {'M': 'der', 'F': 'die', 'N': 'das', 'P': 'die'}
ART1 = {'V': 'ein Verb', 'A': 'ein Adjektiv', 'N': 'ein Nomen', 'B': 'ein Artikelwort', 'P': 'ein Pronomen'}
ORD = 'VANBPR'

CUSTOM = {
 'bitte': 'In „Bitte komm!“ verändert sich bitte nicht. Es kann aber auch ein Verb sein (ich bitte, bittend) oder großgeschrieben ein Nomen (die Bitte).',
 'danke': 'In „Danke!“ verändert sich danke nicht. Es kann aber auch ein Verb sein (ich danke dir).',
 'morgen': 'Großgeschrieben, „der Morgen“, ist es ein Nomen. morgig wie in „der morgige Tag“ ist ein anderes Wort, ein Adjektiv.',
 'sehr': 'sehr bleibt fast immer gleich. Manche Grammatikbücher steigern es aber: sehr, mehr, am meisten.',
 'meistens': 'meistens verändert sich nicht. „die meisten“ ist eine Form von viel.',
 'modern': 'modern kann auch ein Verb sein: „Das Holz modert.“',
 'er': '„Du erst!“ kann man sagen – aber erst ist keine Form von er.',
 'Tisch': '„du tischst auf“ gibt es – das kommt aber vom Verb auftischen.',
}
# verwandte Wörter, die wie eine Form aussehen
DERIV = {
 'jetzt': ('jetzig', 'der jetzige Zeitpunkt'), 'heute': ('heutig', 'die heutige Zeitung'),
 'gestern': ('gestrig', 'der gestrige Tag'), 'damals': ('damalig', 'die damalige Zeit'),
 'sofort': ('sofortig', 'die sofortige Hilfe'), 'sonst': ('sonstig', 'sonstige Fragen'),
 'hier': ('hiesig', 'die hiesige Schule'), 'dort': ('dortig', 'die dortige Schule'),
 'oben': ('obere', 'das obere Regal'), 'unten': ('untere', 'das untere Regal'),
 'unter': ('untere', 'die untere Schublade'), 'hinter': ('hintere', 'die hintere Tür'),
 'vorne': ('vordere', 'die vordere Tür'), 'hinten': ('hintere', 'die hintere Tür'),
 'links': ('linke', 'die linke Hand'), 'rechts': ('rechte', 'die rechte Hand'),
 'bereits': ('bereit', 'Ich bin bereit.'),
 'morgens': (None, 'der Morgen'), 'abends': (None, 'der Abend'), 'nachts': (None, 'die Nacht'), 'mittags': (None, 'der Mittag'),
}

def deriv_text(w):
    d, ex = DERIV[w]
    if d is None:
        return f'{w} verändert sich nicht. „{ex}“ ist ein anderes Wort, ein Nomen.'
    return f'{w} verändert sich nicht. {d} wie in „{ex}“ ist ein anderes Wort, ein Adjektiv.'

def adj_ex(f):
    if f.endswith('en'): return f'den {f} Blins'
    if f.endswith('em'): return f'dem {f} Blins'
    if f.endswith('es'): return f'ein {f} Eis'
    if f.endswith('er'): return f'ein {f} Blins'
    return f'der {f} Blins'

def make(L, NOTE):
    byw, low = {}, {}
    for e in L:
        byw.setdefault(e[0], []).append(e)
        low.setdefault(e[0].lower(), set()).add(e[0])
    vf, af = {}, {}
    for e in L:
        if e[1] == 'V':
            for f, how in ((e[3], 'ich'), (e[2], 'du'), (e[4], 'er'), (e[5], 'ich'), (e[6], 'pa2')):
                if f and ' ' not in f and f != e[0]:
                    ex = ('es ist ' if e[7] == 's' else 'ich habe ') + f if how == 'pa2' else how + ' ' + f
                    vf.setdefault(f.lower(), (e[0], ex))
        elif e[1] == 'A' and e[2]:
            forms = [e[2] + x for x in ('', 'n', 'r', 's', 'm')]
            if e[3]:
                forms += [e[3]] + [e[3] + x for x in ('e', 'en', 'es', 'em')]
            for f in forms:
                if f != e[0]:
                    af.setdefault(f.lower(), (e[0], f))
    added = {}
    for w, es in byw.items():
        cls = [c for c in ORD if any(x[1] == c for x in es)]
        c = cls[0]
        parts = []
        if w in CUSTOM:
            NOTE[w] = PFX + CUSTOM[w]; added[w] = NOTE[w]; continue
        base = NOTE.get(w)
        if base:
            parts.append(base[len(PFX):] if base.startswith(PFX) else base)
        # dieselbe Schreibung, andere Wortart
        if not base and len(cls) > 1:
            o = cls[1]; g = next(x for x in es if x[1] == o)
            if o == 'R':
                parts.append(f'{w} bleibt manchmal unverändert. Dann kommt es in die Restekiste.')
            else:
                ex = {'V': lambda g: 'du ' + g[2], 'A': lambda g: 'der ' + g[2] + ' Blins', 'B': lambda g: g[3].split(' · ')[0]}.get(o)
                exs = ex(g) if ex and len(g) > 3 and g[2] else ''
                parts.append(f'{w} kann auch {ART1[o]} sein' + (f', wie in „{exs}“.' if exs else '.'))
        lw = w.lower()
        # Form eines anderen Verbs oder Adjektivs (gleiche Schreibung)
        if c != 'N':
            v = vf.get(lw)
            if v and v[0] != w and 'Form von' not in (base or '') and not any(x[1] == 'V' and x[0] == v[0] for x in es):
                parts.append(f'{w} kann auch eine Form vom Verb {v[0]} sein: „{v[1]}“.')
            a = af.get(lw)
            if a and a[0] != w and c != 'A':
                parts.append(f'{w} kann auch eine Form vom Adjektiv {a[0]} sein: „{adj_ex(a[1])}“.')
        # Groß- und Kleinschreibung
        if c != 'N':
            W = w[0].upper() + w[1:]
            n = next((x for x in byw.get(W, []) if x[1] == 'N'), None)
            if n and not (c == 'V' and n[2] == 'N'):
                parts.append(f'Großgeschrieben, „{ART[n[2]]} {W}“, ist es ein Nomen.')
        else:
            l = w[0].lower() + w[1:]
            o = next((x for x in byw.get(l, []) if x[1] != 'N'), None)
            if o:
                parts.append(f'Kleingeschrieben, „{l}“, kommt es in die Restekiste.' if o[1] == 'R' else f'Kleingeschrieben, „{l}“, ist es {ART1[o[1]]}.')
        if w in DERIV:
            parts.append(deriv_text(w))
        seen = []
        for p in parts:
            if p not in seen: seen.append(p)
        seen = seen[:2]
        if seen and (not base or len(seen) > 1):
            NOTE[w] = PFX + ' '.join(seen); added[w] = NOTE[w]
    return added
