"""Erzeugt die Seite Ondes der 1CI (1ci/ondes/index.html) aus der Seite Ondes der 1CB_1CC (1cb_1cc/ondes/index.html).
Entfernt die Reiter Tuyaux, Cuve, Diffraction, Young, Réseau samt Code, Quiz- und FAQ-Einträgen.
Aufruf (im Repo-Ordner lesc-labo):  python3 werkzeuge/ondes_1ci.py  [ziel.html]
"""
import re, sys
src, dst = '1cb_1cc/ondes/index.html', (sys.argv[1] if len(sys.argv) > 1 else '1ci/ondes/index.html')
s = open(src, encoding='utf-8').read()
def cut(s, a, b):
    i = s.index(a); j = s.index(b); assert i < j, (a, b); return s[:i] + s[j:]
s = cut(s, '<!-- ========== TUYAUX', '<!-- ========== QUIZ')
# Code von Tuyaux bis Réseau entfernen: bis zum nächsten Block, der in beiden Versionen bleibt
i = s.index('/* ---------- 5 TUYAUX')
ends = [s.find(m, i) for m in ('/* ---------- MELDE : explication', '/* ---------- AIDE / FAQ', '/* ---------- QUIZ')]
j = min(e for e in ends if e > 0)
s = s[:i] + s[j:]
drop = ['tuyaux', 'cuve', 'diffraction', 'young', 'reseau']
s = '\n'.join(l for l in s.split('\n') if not any(l.startswith("['%s'" % k) for k in drop))
for h in drop:
    s = re.sub(r'<a href="#%s">[^<]*</a>\n' % h, '', s)
reps = [
 ('<title>Ondes et lumière – LESC Labo interactif</title>', '<title>Ondes (1CI) – LESC Labo interactif</title>'),
 ('<h1>Ondes et lumière</h1>', '<h1>Ondes</h1>'),
 ("Laboratoire interactif de physique sur les ondes et la lumière, en français, pour des élèves du secondaire. On y manipule des simulations animées : propagation sur une corde, longueur d'onde, superposition et réflexion, corde de Melde, tuyaux sonores, cuve à ondes, diffraction, fentes de Young et réseau.",
  "Laboratoire interactif de physique sur les ondes mécaniques, en français, pour des élèves du secondaire. On y manipule des simulations animées : propagation sur une corde, longueur d'onde et équation d'onde, superposition et réflexion, corde de Melde et instruments à cordes."),
 ('lesc-labo/1cb_1cc/" target="_top">1CB_1CC</a>', 'lesc-labo/1ci/" target="_top">1CI</a>'),
 ("localStorage.getItem('ondes-quiz')", "localStorage.getItem('ondes-quiz-1ci')"),
 ("localStorage.setItem('ondes-quiz',", "localStorage.setItem('ondes-quiz-1ci',"),
]
for a, b in reps:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
s = s.replace(",tuyaux:'Tuyaux sonores',cuve:'Cuve à ondes',diffraction:'Diffraction',young:'Fentes de Young',reseau:'Réseau'", "")
open(dst, 'w', encoding='utf-8').write(s)
print('geschrieben:', dst, len(s), 'Zeichen')
