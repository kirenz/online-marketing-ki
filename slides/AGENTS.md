# AGENTS.md: Folien dieses Kurses

- **Neue und umgebaute Decks** entstehen im Hausstil KI-Grundlagen nach `kirenz/slides-kit`, Ablauf im Abschnitt „Folien aus slides-kit“ der [`../AGENTS.md`](../AGENTS.md). Inhaltliche Quelle ist das Buchkapitel. `scripts/generate_slides.py` liefert daraus nur den Rohentwurf; Tabellen, Listen und Textfolien werden zu Klickgrafiken umgebaut. `neues_deck.sh` braucht einen neuen Ordner: je Lektion `slides/<modul>/<lesson>/` anlegen und den Text aus dem Rohentwurf übernehmen.
- **Decks im alten Muster** (Stage und Schreibtisch: `video-template.qmd`, `elements.qmd`, `redesign/`) behalten ihren Stil und werden nur auf Auftrag umgestaltet. Das sind bisher alle 41 Decks. Vor jeder Änderung daran [`ALTPROFIL.md`](ALTPROFIL.md) lesen.
- **Ansprache** in beiden Fällen indirekt, auch in den Sprechernotizen: kein du, Sie oder „man“. Nur Präsenzdecks dürfen Fragen an den Raum in der Sie-Form stellen, auf der Folie und in den Notizen.
- **Prüfung** je nach Stil: Hausstil mit `check_deck.py` aus slides-kit, altes Muster mit `uv run python scripts/validate_deck.py <modul>/<lesson>.qmd` aus `slides/`. Der alte Validator lehnt die Klassen des Hausstils ab.
- **Klickgrafiken der Rösterei** liegen in `includes/roesterei-*.html` und werden von acht Decks eingebunden. `filters/stepwise.lua` baut Absätze, Karten und Spalten schrittweise auf.
- **Rendern:** `slides/` ist ein eigenes Quarto-Projekt. `quarto render` aus `slides/` heraus schreibt alle Decks nach `_site/`.
