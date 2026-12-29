"""Baut index.html (und kopiert lexikon.js) aus der Werkstatt in den Repo-Hauptordner.
   python3 werkstatt/bauen.py            -> nur Spiel zusammensetzen
   python3 werkstatt/bauen.py --lexikon  -> vorher Wörterbuch neu bauen (braucht wortliste/data, siehe daten_holen.sh)"""
import json, os, re, shutil, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(H)
if '--lexikon' in sys.argv:
    subprocess.run([sys.executable, 'build.py'], cwd=os.path.join(H, 'wortliste'), check=True)
    shutil.copy(os.path.join(H, 'wortliste', 'lexikon.js'), os.path.join(ROOT, 'lexikon.js'))
t = open(os.path.join(H, 'spiel', 'template.html')).read()
wx = open(os.path.join(H, 'wortliste', 'wx.txt')).read()
t, k = re.subn(r'^const WX=".*?";$', lambda m: 'const WX=' + json.dumps(wx, ensure_ascii=False) + ';', t, count=1, flags=re.M)
assert k == 1, 'const WX nicht gefunden'
open(os.path.join(H, 'spiel', 'template.html'), 'w').write(t)
d = open(os.path.join(H, 'spiel', 'wdata.js')).read()
assert '/*WDATA*/' in t
open(os.path.join(ROOT, 'index.html'), 'w').write(t.replace('/*WDATA*/', d))
print('index.html gebaut', '(+ lexikon.js)' if '--lexikon' in sys.argv else '')
