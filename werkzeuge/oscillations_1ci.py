"""Erzeugt die Seite Oscillations der 1CI (1ci/oscillations/index.html) aus der Seite der 1CB_1CC
(1cb_1cc/oscillations/index.html). Kapitel 1CI „3. Oscillations“: ohne Reiter Énergie,
Dämpfung nur qualitativ (ohne Zeitkonstante τ und Exponentialgesetz).
Aufruf (im Repo-Ordner lesc-labo):  python3 werkzeuge/oscillations_1ci.py  [ziel.html]
"""
import re, sys
src, dst = '1cb_1cc/oscillations/index.html', (sys.argv[1] if len(sys.argv) > 1 else '1ci/oscillations/index.html')
s = open(src, encoding='utf-8').read()
def cut(s, a, b):
    i = s.index(a); j = s.index(b, i); return s[:i] + s[j:]
# Reiter Énergie: HTML, Code, Reiter-Link, FAQ- und Quiz-Einträge
s = cut(s, '<!-- ========== ENERGIE', '<!-- ========== AMORTIES')
s = cut(s, '/* ---------- 5 ENERGIE', '/* ---------- 6 AMORTIES')
s = '\n'.join(l for l in s.split('\n') if not l.startswith("['energie'") and not l.startswith("['amorties','Que représente τ"))
reps = [
 ('<a href="#energie">Énergie</a>\n', ''),
 ('<title>Oscillations – LESC Labo interactif</title>', '<title>Oscillations (1CI) – LESC Labo interactif</title>'),
 ('équation horaire, période propre, énergie, oscillations amorties', 'équation horaire, période propre, oscillations amorties'),
 ('lesc-labo/1cb_1cc/" target="_top">1CB_1CC</a>', 'lesc-labo/1ci/" target="_top">1CI</a>'),
 ("localStorage.getItem('osc-quiz-1cb_1cc')", "localStorage.getItem('osc-quiz-1ci')"),
 ("localStorage.setItem('osc-quiz-1cb_1cc',", "localStorage.setItem('osc-quiz-1ci',"),
 ('Frottements négligés sauf dans les onglets « Amorties », « Énergie » (option) et « Résonance ».',
  'Frottements négligés sauf dans les onglets « Amorties » et « Résonance ».'),
 # Amorties: qualitativ
 ('(le système et l\'air s\'échauffent un peu). Comme <i>E</i><sub>méc</sub> = ½ <i>C</i> <i>s</i><sub>m</sub>², l\'amplitude diminue.',
  '(le système et l\'air s\'échauffent un peu). Moins d\'énergie mécanique, c\'est une amplitude plus petite : les oscillations sont <b>amorties</b>.'),
 ("rng('r6-g',st,'g',v=>v===0?'aucun':'τ = '+nf(1/v,1)+' s');", "rng('r6-g',st,'g',v=>v===0?'aucun':v<.3?'faibles':v<.7?'moyens':'forts');"),
 ("rng('r7-g',st,'g',v=>'τ = '+nf(1/v,1)+' s');", "rng('r7-g',st,'g',v=>v<.3?'faibles':v<.6?'moyens':'forts');"),
]
for a, b in reps:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
s, n = re.subn(r"\['Constante de temps τ',[^\]]*\],", '', s); assert n == 1
s, n = re.subn(r'<div><h3>Pour aller plus loin</h3>\s*<p>Si l\'énergie diminue chaque seconde.*?</p></div>\n', '', s, flags=re.S); assert n == 1
assert "'τ = '" not in s and 'Constante de temps' not in s and "'energie'" not in s.replace("energie:'Énergie',", '')
open(dst, 'w', encoding='utf-8').write(s)
print('geschrieben:', dst, len(s), 'Zeichen')
