# Handgeschriebene Daten für geschlossene Wortklassen.
# B = Artikelwort, P = Pronomen, R = Restekiste. Format je Eintrag:
# B: (wort, Startprobe, Kombinationstest, Hinweis)
# P: (wort, Startprobe, Ersatzprobe, Hinweis)
# R: (wort, Hinweis)

def kombi(m, f, n):
    return f'{m} Bruder · {f} Tasche · {n} Eis'

ALLEIN = 'Nicht ganz eindeutig: Allein, wie in „{ex}“, ist {w} ein Pronomen.'

B = [
 ('der', 'der → den', kombi('der', 'die', 'das'), ALLEIN.format(ex='Der da ist mein Bruder.', w='der')),
 ('die', 'die → der', kombi('der', 'die', 'das'), ALLEIN.format(ex='Die da ist meine Schwester.', w='die')),
 ('das', 'das → dem', kombi('der', 'die', 'das'), ALLEIN.format(ex='Das ist schön.', w='das')),
 ('den', 'den → der', kombi('der', 'die', 'das'), ''),
 ('dem', 'dem → der', kombi('der', 'die', 'das'), ''),
 ('des', 'des → der', kombi('der', 'die', 'das'), ''),
 ('ein', 'ein → einen', kombi('ein', 'eine', 'ein'), ''),
 ('einen', 'einen → ein', kombi('ein', 'eine', 'ein'), ''),
 ('einem', 'einem → ein', kombi('ein', 'eine', 'ein'), ''),
 ('eine', 'eine → einer', kombi('ein', 'eine', 'ein'), ''),
 ('kein', 'kein → keine', kombi('kein', 'keine', 'kein'), ''),
 ('keine', 'keine → keiner', kombi('kein', 'keine', 'kein'), ''),
 ('mein', 'mein → meine', kombi('mein', 'meine', 'mein'), ''),
 ('meine', 'meine → meinem', kombi('mein', 'meine', 'mein'), ''),
 ('dein', 'dein → deine', kombi('dein', 'deine', 'dein'), ''),
 ('deine', 'deine → deinem', kombi('dein', 'deine', 'dein'), ''),
 ('sein', 'sein → seine', kombi('sein', 'seine', 'sein'), ''),
 ('seine', 'seine → seinem', kombi('sein', 'seine', 'sein'), ''),
 ('ihr', 'ihr → ihre', kombi('ihr', 'ihre', 'ihr'), 'Nicht ganz eindeutig: In „Ihr kommt mit.“ ist ihr ein Pronomen.'),
 ('ihre', 'ihre → ihrem', kombi('ihr', 'ihre', 'ihr'), ''),
 ('unser', 'unser → unsere', kombi('unser', 'unsere', 'unser'), ''),
 ('unsere', 'unsere → unserem', kombi('unser', 'unsere', 'unser'), ''),
 ('euer', 'euer → eure', kombi('euer', 'eure', 'euer'), ''),
 ('eure', 'eure → eurem', kombi('euer', 'eure', 'euer'), ''),
 ('dieser', 'dieser → diese', kombi('dieser', 'diese', 'dieses'), ALLEIN.format(ex='Dieser gefällt mir.', w='dieser')),
 ('diese', 'diese → dieser', kombi('dieser', 'diese', 'dieses'), ALLEIN.format(ex='Diese gefällt mir.', w='diese')),
 ('dieses', 'dieses → diesem', kombi('dieser', 'diese', 'dieses'), ''),
 ('jener', 'jener → jene', kombi('jener', 'jene', 'jenes'), ''),
 ('jeder', 'jeder → jede', kombi('jeder', 'jede', 'jedes'), ALLEIN.format(ex='Jeder lacht.', w='jeder')),
 ('jede', 'jede → jeder', kombi('jeder', 'jede', 'jedes'), ALLEIN.format(ex='Jede lacht.', w='jede')),
 ('jedes', 'jedes → jedem', kombi('jeder', 'jede', 'jedes'), ''),
 ('welcher', 'welcher → welche', kombi('welcher', 'welche', 'welches'), ALLEIN.format(ex='Welcher ist deiner?', w='welcher')),
 ('welche', 'welche → welcher', kombi('welcher', 'welche', 'welches'), ALLEIN.format(ex='Welche ist deine?', w='welche')),
 ('mancher', 'mancher → manche', kombi('mancher', 'manche', 'manches'), ALLEIN.format(ex='Mancher mag das.', w='mancher')),
 ('solcher', 'solcher → solche', kombi('solcher', 'solche', 'solches'), ''),
 ('irgendein', 'irgendein → irgendeine', kombi('irgendein', 'irgendeine', 'irgendein'), 'Nicht ganz eindeutig: Als irgendeiner, wie in „Irgendeiner kommt.“, ist es ein Pronomen.'),
 ('alle', 'alle → allen', 'alle Brüder · alle Taschen', 'Nicht ganz eindeutig: alle steht nur vor der Mehrzahl, wie in „alle Kinder“. Allein, wie in „Alle lachen.“, ist es ein Pronomen.'),
 ('einige', 'einige → einigen', 'einige Brüder · einige Taschen', 'Nicht ganz eindeutig: einige steht nur vor der Mehrzahl, wie in „einige Kinder“. Allein ist es ein Pronomen.'),
 ('mehrere', 'mehrere → mehreren', 'mehrere Brüder · mehrere Taschen', 'Nicht ganz eindeutig: mehrere steht nur vor der Mehrzahl, wie in „mehrere Kinder“.'),
 ('beide', 'beide → beiden', 'beide Brüder · beide Taschen', 'Nicht ganz eindeutig: beide steht nur vor der Mehrzahl, wie in „beide Kinder“. Allein ist es ein Pronomen.'),
 ('manche', 'manche → manchen', 'manche Brüder · manche Taschen', 'Nicht ganz eindeutig: manche steht meist vor der Mehrzahl. Allein, wie in „Manche lachen.“, ist es ein Pronomen.'),
]

P = [
 ('ich', 'ich → mich', 'Tom ruft: „Tom hat Hunger!“ → „Ich habe Hunger!“', ''),
 ('du', 'du → dich', 'Zu Lena: „Kommt Lena mit?“ → „Kommst du mit?“', ''),
 ('er', 'er → ihn', 'Der Hund bellt. → Er bellt.', ''),
 ('sie', 'sie → ihnen', 'Die Kinder spielen. → Sie spielen.', 'Nicht ganz eindeutig: sie hat auch die Form ihr. Und „ihr Bruder“ geht – dann ist ihr ein Artikelwort.'),
 ('es', 'es → ihm', 'Das Kind lacht. → Es lacht.', 'Nicht ganz eindeutig: In „Es regnet.“ ersetzt es kein Nomen.'),
 ('wir', 'wir → uns', 'Tom und ich spielen. → Wir spielen.', 'Nicht ganz eindeutig: „du wirst“ gibt es – aber das kommt von werden, nicht von wir.'),
 ('ihr', 'ihr → euch', 'Lena und du kommt mit. → Ihr kommt mit.', ''),
 ('Sie', 'Sie → Ihnen', 'Kommt Frau Kim mit? → Kommen Sie mit?', 'Nicht ganz eindeutig: Großgeschrieben ist Sie die höfliche Anrede, kleingeschrieben heißt sie „die anderen“.'),
 ('mich', 'mich → mir', 'Tom sieht Mia. → Tom sieht mich.', ''),
 ('dich', 'dich → dir', 'Ich sehe Mia. → Ich sehe dich.', ''),
 ('mir', 'mir → mich', 'Gib Mia das Buch! → Gib mir das Buch!', ''),
 ('dir', 'dir → dich', 'Ich helfe Mia. → Ich helfe dir.', ''),
 ('ihn', 'ihn → ihm', 'Ich rufe Tom. → Ich rufe ihn.', ''),
 ('ihm', 'ihm → ihn', 'Ich helfe Tom. → Ich helfe ihm.', ''),
 ('uns', 'uns → wir', 'Tom hilft Mia und mir. → Tom hilft uns.', ''),
 ('euch', 'euch → ihr', 'Ich sehe Mia und dich. → Ich sehe euch.', ''),
 ('ihnen', 'ihnen → sie', 'Ich helfe den Kindern. → Ich helfe ihnen.', ''),
 ('man', 'man → einen', 'Die Leute sagen das. → Man sagt das.', ''),
 ('jemand', 'jemand → jemanden', 'Ein Kind ruft. → Jemand ruft.', 'Nicht ganz eindeutig: „jemandes Bruder“ gibt es zwar. Trotzdem ist jemand ein Pronomen.'),
 ('niemand', 'niemand → niemanden', 'Kein Kind ruft. → Niemand ruft.', 'Nicht ganz eindeutig: „niemandes Bruder“ gibt es zwar. Trotzdem ist niemand ein Pronomen.'),
 ('wer', 'wer → wen', 'Tom ruft. → Wer ruft?', ''),
 ('was', 'was → wessen', 'Der Ball fällt. → Was fällt?', 'Nicht ganz eindeutig: was verändert sich kaum. Es ist trotzdem ein Pronomen.'),
 ('alles', 'alles → allem', 'Der Kuchen und das Eis sind weg. → Alles ist weg.', 'Nicht ganz eindeutig: In „alle Kinder“ ist alle ein Artikelwort.'),
 ('einer', 'einer → einen', 'Ein Kind lacht. → Einer lacht.', ''),
 ('keiner', 'keiner → keinen', 'Kein Kind lacht. → Keiner lacht.', 'Nicht ganz eindeutig: In „kein Bruder“ ist kein ein Artikelwort.'),
]

ZAHL = 'Nicht ganz eindeutig: Zahlwörter wie {w} stehen oft vor Nomen ({w} Hunde). Weil sie sich nicht verändern, kommen sie in die Restekiste.'
STEIG = 'Nicht ganz eindeutig: {w} kann man steigern ({k}). Es ist aber kein Adjektiv – „der {e} Blins“ geht nicht – und kommt in die Restekiste.'
R = [(w, '') for w in '''
an auf aus bei bis durch für gegen hinter in mit nach neben ohne seit über um unter von vor wegen während zu zwischen trotz statt außer entlang gegenüber ab innerhalb außerhalb
und oder aber denn sondern doch weil dass ob wenn als bevor nachdem obwohl damit sobald solange falls sodass sowie weder noch
heute gestern übermorgen erst vorgestern jetzt dann damals immer nie niemals manchmal selten schon wieder hier dort da oben unten links rechts vorne hinten draußen drinnen überall nirgends irgendwo irgendwann irgendwie
fast nur auch sogar vielleicht leider hoffentlich sofort zuerst danach endlich etwa ungefähr genug kaum bereits inzwischen trotzdem deshalb darum deswegen also sonst jedoch dennoch außerdem ebenfalls nämlich überhaupt wohl mal halt eben ja nein bitte danke hallo tschüss oh ach aua juhu hurra nun zurück vorbei dabei dafür dagegen daran darauf darin davon dazu wo wann wie warum wieso weshalb woher wohin nicht zusammen umsonst meistens morgens abends nachts mittags einmal heraus hinaus herein hinein herunter hinunter drüben dahin daher dorthin hierher jederzeit schließlich sehr zu
'''.split()]
R = list(dict.fromkeys(R))
R += [
 ('morgen', 'Nicht ganz eindeutig: Großgeschrieben, „der Morgen“, ist es ein Nomen.'),
 ('etwas', 'Nicht ganz eindeutig: etwas verändert sich nicht und landet darum in der Restekiste. In Grammatikbüchern heißt es Pronomen.'),
 ('nichts', 'Nicht ganz eindeutig: nichts verändert sich nicht und landet darum in der Restekiste. In Grammatikbüchern heißt es Pronomen.'),
 ('sich', 'Nicht ganz eindeutig: sich verändert sich nicht und landet darum in der Restekiste. In Grammatikbüchern heißt es Pronomen.'),
 ('oft', STEIG.format(w='oft', k='öfter, am öftesten', e='ofte')),
 ('gern', STEIG.format(w='gern', k='lieber, am liebsten', e='gerne')),
 ('gerne', STEIG.format(w='gerne', k='lieber, am liebsten', e='gerne')),
 ('bald', STEIG.format(w='bald', k='eher, am ehesten', e='balde')),
]
for z in 'null zwei drei vier fünf sechs sieben acht neun zehn elf zwölf zwanzig hundert tausend'.split():
    R.append((z, ZAHL.format(w=z)))

# Wörter, die als Adjektiv im Wörterbuch stehen, aber oft unverändert gebraucht werden
AR = {
 'gleich': 'Ich komme gleich.',
 'ganz': 'Das ist ganz toll.',
 'laut': 'laut Wetterbericht',
 'genau': 'Genau!',
 'lange': 'Das dauert lange.',
 'einfach': 'Mach es einfach!',
 'rein': 'Komm rein!',
}

# Einträge, die in den Wörterbüchern fehlen
EXTRA = [
 ['frühstücken', 'V', 'frühstückst', 'frühstücke', 'frühstückt', 'frühstückte', 'gefrühstückt', 'h'],
 ['schräg', 'A', 'schräge', 'schräger', 'schrägsten'],
 ['stumpf', 'A', 'stumpfe', 'stumpfer', 'stumpfsten'],
 ['munter', 'A', 'muntere', 'munterer', 'muntersten'],
 ['schief', 'A', 'schiefe', 'schiefer', 'schiefsten'],
 ['wach', 'A', 'wache', 'wacher', 'wachsten'],
 ['lahm', 'A', 'lahme', 'lahmer', 'lahmsten'],
 ['scheu', 'A', 'scheue', 'scheuer', 'scheuesten'],
 ['Bleistift', 'N', 'M', 'Bleistifte', 'Bleistifte'],
 ['Schnecke', 'N', 'F', 'Schnecken', 'Schnecken'],
 ['Fußball', 'N', 'M', 'Fußbälle', 'Fußbälle'],
 ['Hausaufgabe', 'N', 'F', 'Hausaufgaben', 'Hausaufgaben'],
 ['Schaukel', 'N', 'F', 'Schaukeln', 'Schaukeln'],
 ['Sandkasten', 'N', 'M', 'Sandkästen', 'Sandkästen'],
 ['Schildkröte', 'N', 'F', 'Schildkröten', 'Schildkröten'],
 ['Handschuh', 'N', 'M', 'Handschuhe', 'Handschuhe'],
 ['Spielplatz', 'N', 'M', 'Spielplätze', 'Spielplätze'],
]
