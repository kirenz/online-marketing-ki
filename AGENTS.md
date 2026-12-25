# AGENTS.md: Digitales Marketing & KI

Kurs-Repo für „Digitales Marketing & KI“ (`online-marketing-ki`): Online-Lehrbuch eines MBA-Moduls im Root, Folien unter `slides/`. Das Repo ist öffentlich. Durchgehendes Beispiel ist die erfundene Rösterei Morgenrot, eine kleine Kaffeerösterei mit Laden, Onlineshop und Abo.

Diese Datei gilt für das Buch, `slides/AGENTS.md` für die Folien. Widerspricht ihnen ein anderes Dokument im Repo, gelten die beiden AGENTS.md. `README.md` nennt Stand und Befehle, Struktur und Quickstart darin stammen noch aus der Kursvorlage.

- **Buch zuerst:** erst das Kapitel, dann das Deck daraus. Keine Folie ohne Buchkapitel als Quelle.
- **Reihenfolge** steht in `_quarto.yml`. Ein Kapitel kann in einem anderen Modul erscheinen, als sein Ordner sagt.
- **Veröffentlichung von Hand:** Ein Push auf `main` ändert die Website nicht. Der Branch `gh-pages` enthält das gerenderte Buch (`_book/`) und unter `slides/` die gerenderten Decks (`slides/_site/`).
- **Feste Adressen:** Die Lernplattform bindet Kapitel, einzelne Decks und die Szenenbilder unter `images/szenen/` über ihre Adresse ein. Ordner und Dateien deshalb nur umbenennen, wenn `kirenz/lernplattform` mitgezogen wird, und Bilder nicht löschen, nur weil das Buch sie nicht verwendet.
- **Literatur** für Buch und Folien steht in `slides/references.bib`.

## Buchstil

- **Stimme:** Vor dem Schreiben oder Überarbeiten von Kapiteltext den Skill `kurs-stimme` laden (Repo `kirenz/agents-skills`: Satzbau, KI-Marker, Redaktions-Pass). Wo er den Punkten hier widerspricht, gelten diese.
- **Wir-Form** im sichtbaren Text („Wir legen die Zielgruppe fest …“), daneben beschreibende Sätze ohne Anrede („Drei Kennzahlen reichen für den Anfang“). Kein du, kein Sie, kein „man“. Folien und Sprechernotizen sind indirekt formuliert, beim Übertragen also bewusst umschreiben.
- **Eine Lektion = ein Kapitel**, 5 bis 15 Minuten Lernzeit, ein H1 und ein Konzept. Mit einem zweiten Konzept oder einem Begriff samt drei Anwendungsfällen sind es zwei Lektionen. Kapitel-Slugs in kebab-case und beschreibend. Nur die Modulordner tragen eine Nummer (`05-content-persuasion/`).
- **Callouts:** `.callout-tip` für Faustregeln und Analogien (längere mit `collapse="true"`), `.callout-note` für Hintergrund und Querverweise, `.callout-important` für Sicherheit und häufige Fallstricke. Höchstens fünf je Kapitel, sonst das Kapitel teilen. Ein Titel ist bei `tip` und `important` Pflicht, bei `note` empfohlen.
- **Analogien** aus dem Berufsalltag (Werkstatt, Bibliothek, Büro, Küche, Labor, Kontrollraum), höchstens eine je Hauptbegriff und nur, wenn sie etwas erklärt. Dieselbe Analogie (Cockpit, Lager, Werkstatt) nicht in mehreren Kapiteln. Keine Märchen, Mythologie oder Zauberei, keine Cartoon-Tiere oder vermenschlichten Objekte, keine Superhelden, Videospiele oder Kindergarten-Beispiele, kein „cute“-Stil.
- **Code** wird direkt danach erklärt, als Liste („Erläuterung:“) oder im Callout.
- **Ton** sachlich, ohne Superlative und Werbesprache. Englische Begriffe nur, wenn sie der etablierte Fachbegriff sind, und dann im selben Satz erklärt. Emojis nur als Status in Tabellen (✅ 🟡).
- **Nur im Deck, nie im Buch:** `::: {.notes}`, Reveal.js-Klassen wie `.stage`, `.fragment`, `.codewindow`, `.key-badge` und Bild-Prompts (`<!-- image: … -->`).
- **Kapitelanfang** mit der Kernaussage, ohne Formel wie „In dieser Lesson lernen wir …“. Das Wort „Lesson“ bleibt intern, im sichtbaren Text heißt es „Kapitel“.
- **Keine rhetorischen Kontrastformeln** („kein Selbstzweck, sondern …“, „nicht an Applaus, sondern an Wirkung“).
- **Kein Status-Callout und kein TODO-Block im Kapitel**, weil das Buch so ausgeliefert wird. Offene Ausbau-Punkte stehen in `docs/ausbau-todos.md` und werden dort gepflegt.

## Abbildungen

Plan und Technik stehen in `docs/abbildungsplan.md`. Quelle ist die SVG in `figures-src/`. `uv run scripts/build_figures.py` bettet die Schrift ein und schreibt nach `images/` und `slides/images/`, dort also nichts von Hand ändern. Stammt die Quelle aus `scripts/generate_figure_sources.py`, die Änderung in diesem Skript machen, sonst überschreibt sie der nächste Lauf.

Einbinden als `![Bildunterschrift](../images/<name>.svg){#fig-<name> fig-alt="…"}`, `fig-alt` immer ausfüllen.

## Prüfen

`quarto render` läuft ohne Fehler, Warnungen inhaltlich ansehen.

**Achtung:** `scripts/generate_slides.py` nur mit `--module <slug>` aufrufen. Ohne Angabe überschreibt der Lauf alle fertigen Decks mit Rohentwürfen aus dem Buch, mit Angabe alle Decks dieses Moduls. Vorher committen und danach nur das neue Deck übernehmen (`git status`, `git restore slides/<modul>/<lesson>.qmd`).

<!-- slides-kit:start -->
## Folien aus slides-kit

Alle Decks in diesem Repo entstehen nach `kirenz/slides-kit` (lokal `~/code/slides-kit`). Dieser Abschnitt wird dort gepflegt (`scripts/repo_verweis.py`), hier nicht von Hand ändern.

1. Lies in slides-kit `AGENTS.md` und `auftraggeber.md` und lade den Skill `slide-design`.
2. Nutze zuerst die vorhandenen Templates und Vorlagen, statt neu zu bauen: Folienkatalog `katalog/README.md`, Animationen und Simulationen in `includes/` (Übersicht `includes/README.md`), Einzelfolien in `library/`, fertige Decks als Muster in `presentations/`.
3. Lege ein neues Deck mit `bash ~/code/slides-kit/scripts/neues_deck.sh <zielordner> <deckname> [baustein ...]` an.
4. Halte im `storyboard.md` neben dem Deck „Katalog geprüft“ mit Datum und je Folie die Herkunft fest („übernommen aus“, „angepasst aus“ oder „neu, weil“).
5. Prüfe das Deck mit `python3 ~/code/slides-kit/scripts/check_deck.py <deck.qmd>` und behebe alle Befunde.
<!-- slides-kit:end -->
