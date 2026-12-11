# LESC – Labo interactif (Physik, Sekundarstufe Luxemburg)

Sammlung interaktiver Lernseiten (Simulationen, Erklärungen, FAQ, Quiz) für mehrere Klassen und Themen.
Repo: `AlainMaj/lesc-labo` (öffentlich), Website über GitHub Pages: https://alainmaj.github.io/lesc-labo/
Mehrere Lehrkräfte arbeiten mit. Sprache der Seiten: **Französisch**. Mit den Lehrkräften wird **Deutsch** gesprochen.

## Regeln
- **Nichts aus Lehrbüchern oder Kapiteln kopieren** (Urheberrecht): keine Texte, Abbildungen, Aufgaben.
  Alles selbst formulieren und selbst zeichnen (Canvas/SVG). Physikalische Fakten und Formeln sind erlaubt.
- **Keine PDFs, Scans oder Buchseiten ins Repo.** Das Repo ist öffentlich. Quellen bleiben lokal außerhalb des
  Repos (`.gitignore` sperrt *.pdf usw.; nie mit `git add -f` umgehen).
- Die Schüler nutzen iPads (Showbie): verteilt wird per **Link**.
- Kein Chat mit Claude in den Seiten (Schüler bräuchten eigene Konten, 18+, Datenschutz). Stattdessen gibt es
  den FAQ-Bereich „Je n'ai pas compris…“.
- Nur eigene Dateien ändern, die zur Aufgabe gehören. Vor größeren Änderungen an Themen anderer Lehrkräfte nachfragen.

## Aufbau: zuerst Klasse, dann Thema
```
index.html              Startseite: eine Karte pro Klasse
<klasse>/index.html     Klassenseite: eine Karte pro Thema
<klasse>/<thema>/index.html   Themenseite (eine einzige HTML-Datei, kein Server nötig)
werkzeuge/              Hilfsskripte
1c/, ondes/1c, ondes/1ci  nur Weiterleitungen von alten Adressen, nicht ändern
```
- **Neue Klasse:** Ordner `<klasse>/` mit `index.html` (Kopie einer bestehenden Klassenseite anpassen) und eine
  Karte auf der Startseite.
- **Neues Thema:** Ordner `<klasse>/<thema>/index.html` und eine Karte auf der Klassenseite.
- Ordnernamen klein, ohne Akzente und Leerzeichen (z. B. `1cb_1cc`, `1ci`, `optique`).
- Jede Themenseite hat oben die Brotkrumen „LESC – Labo interactif › <Klasse>“ (absolute Links auf
  https://alainmaj.github.io/lesc-labo/…) und den Titel „<Thema> – LESC Labo interactif“.
- Stil wie bisher: Farben siehe CSS-Variablen in `1cb_1cc/ondes/index.html`, Schriften Sora (Titel) und Inter (Text),
  helles und dunkles Farbschema über `light-dark()`.

## Klassen
- `1cb_1cc/` – Anzeige „1CB_1CC“ (früher „1C“)
- `1ci/` – Anzeige „1CI“

## Thema Oscillations (1CB_1CC)
- `1cb_1cc/oscillations/index.html`, Quelle: Kapitel „4. Oscillations“ (`1CB_1CC_4.pdf`, lokal). Gleicher Aufbau und Stil wie Ondes
  (CSS und Hilfsfunktionen von dort übernommen).
- Reiter: `#caracteristiques #rappel #horaire #periode #energie #amorties #resonance #quiz`.
- Bezeichnungen wie im Kurs: Elongation `s`, Amplitude `s_m`, Rückstellkraft `F_τ = −C·s`, `s(t) = s_m sin(ωt + φ)`,
  Phasen nur 0, π/2, π, −π/2. Dämpfung als `s̈ + (2/τ)·ṡ + ω₀²·s = 0` (Amplitude ∝ e^(−t/τ)).
- Quiz in localStorage `osc-quiz-1cb_1cc`.
- In jedem Reiter Wahl Pendule élastique / Pendule simple (`sysSeg`, Elemente mit `data-s`).

## Thema Oscillations (1CI)
- `1ci/oscillations/index.html` wird aus der 1CB_1CC-Seite erzeugt: `python3 werkzeuge/oscillations_1ci.py`
  (Quelle Kapitel „3. Oscillations“ der 1CI, `1CI_3-2.pdf`, lokal). Ohne Reiter Énergie, Dämpfung nur qualitativ
  (kein τ). Nicht von Hand ändern. Code-Marker `<!-- ========== ENERGIE`, `/* ---------- 5 ENERGIE`, `/* ---------- 6 AMORTIES`
  nicht umbenennen. Quiz in localStorage `osc-quiz-1ci`.

## Thema Ondes (1CB_1CC und 1CI)
- `1cb_1cc/ondes/index.html` ist die **Quelle** (volles Kapitel, 10 Reiter). `1ci/ondes/index.html` wird daraus erzeugt:
  `python3 werkzeuge/ondes_1ci.py` (entfernt Tuyaux bis Réseau samt Code, Quiz- und FAQ-Einträgen, passt Titel,
  Brotkrumen und Speicher-Schlüssel an). Die 1CI-Datei nicht von Hand ändern, sonst geht es beim nächsten Erzeugen verloren.
- Reiter per Hash: `#propagation #periodes #superposition #melde #tuyaux #cuve #diffraction #young #reseau #quiz`.
  Abschnitte haben die id `s-<reiter>`. Jede Simulation ist ein Modul in `mods`; die Schleife zeichnet nur den aktiven Reiter.
  `mods.melde.extra` ist die Zeitlupen-Erklärung „Comment naissent les fuseaux ?“.
- Quiz: Array `Q` mit `[reiter, frage, antworten (richtige zuerst), erklärung]`; localStorage `ondes-quiz` bzw. `ondes-quiz-1ci`.
- FAQ: Array `F` mit `[reiter, frage, antwort-HTML, „Essaie“-Tipp]`, Box `.faq[data-topic]` vor jedem Quiz-Block.
- Code-Marker wie `/* ---------- 5 TUYAUX`, `/* ---------- MELDE : explication`, `/* ---------- AIDE / FAQ`,
  `/* ---------- QUIZ`, `<!-- ========== TUYAUX` nicht umbenennen (das Skript braucht sie).

## Steuerleiste (beide Themen)
- `play(id, st, {speeds})` ersetzt einen Knopf `b<n>-play` durch die Leiste ⏸/▶ · „Image par image“ · Vitesse
  (Standard × ¼ × ½ × 1; `speeds:null` = ohne Vitesse, z. B. bei Bildern, die sich nicht bewegen sollen).
  Die Schleife rechnet `dt × st.spd`; Simulationen nutzen nur das übergebene `dt`, nie `st.run` für die Zeit.

## Arbeitsablauf
1. Vor dem Arbeiten `git pull` (andere Lehrkräfte ändern vielleicht auch etwas).
2. Ändern, im Browser prüfen (file://-URL; der lokale Python-Server funktioniert auf Alains Mac nicht).
3. Committen mit kurzer Beschreibung und `git push`. Die Website ist nach ca. 1 Minute aktuell.

## Nur für Alain (Besitzer)
Die Ondes-Seiten gibt es zusätzlich als öffentliche claude.ai-Artifacts (ältere Links, nur aus Alains Konto
aktualisierbar). Hauptadresse ist GitHub. Wenn Alain Ondes ändert, auch diese neu veröffentlichen
(`shared_live: "public"`, `artifact_title` = aktueller Titel):
- 1CB_1CC: Slug `da02a8bf-8539-45d2-bf4b-c4b81a555844`, https://claude.ai/artifact/TvQkHh6xj5Um3Jf2zYQaQ3,
  Titel „Ondes et lumière – LESC Labo interactif“
- 1CI: Slug `1f0446b9-df65-4d95-b58e-331566f60560`, https://claude.ai/artifact/4q9NZtifFY3PpJdqfJaLHV,
  Titel „Ondes (1CI) – LESC Labo interactif“
