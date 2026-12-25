# Digitales Marketing & KI

Kurs-Mono-Repo für die Lernplattform: Buch und Folien-Decks leben im selben Repository. Das Buch (Wir-Form, Callouts, Analogien) liegt im Repo-Root, die Folien-Decks unter `slides/`. Angelegt aus der Schablone `kirenz/lernplattform-templates`.

- **Live (öffentlich):** Buch <https://kirenz.github.io/online-marketing-ki/> · Folien-Decks unter `<root>/slides/<modul>/<lesson>.html` (Reveal.js, gerendert aus `slides/_site/`)
- **Buch bauen:** `quarto render` (Output in `_book/`)
- **Folien generieren:** `uv run python scripts/generate_slides.py --module <slug>` erzeugt Rohentwürfe und überschreibt die Decks dieses Moduls, danach Ausbau nach `slides/AGENTS.md`
- Vorbild-Repo: [`kirenz/n8n-grundlagen`](https://github.com/kirenz/n8n-grundlagen)

## Stand

Pro Modul entsteht erst das Buch-Kapitel (Wir-Form), dann das daraus generierte Folien-Deck.

| # | Modul | Buch | Folien |
|---|---|---|---|
| 1 | Marketing-Grundlagen | ✅ | ✅ |
| 2 | Kundenverständnis | ✅ | ✅ |
| 3 | Zielgruppe & Positionierung | ✅ | ✅ |
| 4 | Marketingziele & Strategie | ✅ | ✅ |
| 5 | Content-Marketing & Persuasion | ✅ | ✅ |
| 6 | Suchmaschinenoptimierung (SEO) | ✅ | ✅ |
| 7 | Suchmaschinenwerbung (Google Ads) | ✅ | ✅ |
| 8 | Social Media & LinkedIn Ads | ✅ | ✅ |
| 9 | Web-Analytics & Erfolgsmessung | ✅ | ✅ |
| 10 | KI im Marketing | ✅ | ✅ |
| 11 | Marktumfeld, Recht & Organisation | ✅ | ✅ |

Legende: ✅ fertig, 🟡 in Arbeit, ⬜ offen.

## 5-Minuten-Quickstart

```bash
# 1. Repo aus Template anlegen
gh repo create kirenz/<kurs-slug> --template kirenz/lernplattform-templates --private --clone
cd <kurs-slug>

# 2. Slide-Verzeichnis: Python-Umgebung aufsetzen
cd slides && uv sync --group dev && cd ..

# 3. Buch-Skelett anpassen
#    - _quarto.yml: project.render und book.chapters auf konkrete Modul-Slugs
#    - index.qmd: Kurs-Willkommen schreiben
#    - introduction.qmd: Begriffs-Glossar
#    - Pro Modul: Verzeichnis anlegen mit index.qmd + Lesson-Skeletten

# 4. Buch-Kapitel modulweise ausschreiben
quarto render          # Buch in _book/

# 5. Folien generieren
uv run python scripts/generate_slides.py

# 6. Ein Slide-Deck im Hausstil ausbauen (slides/AGENTS.md), prüfen, rendern
python3 ~/code/slides-kit/scripts/check_deck.py slides/<modul>/<lesson>/<lesson>.qmd
quarto render slides/<modul>/<lesson>/<lesson>.qmd
```

## Repo-Struktur

```
.
├── _quarto.yml              # Buch-Build-Konfiguration (project: book)
├── AGENTS.md                # Mono-Repo + Buch-Stilregeln
├── README.md                # Diese Datei
├── book-theme.scss          # Buch-Theme im A-Look (Schwester von slides/redesign/)
├── .gitignore
│
│  # — Buch-Welt —
├── index.qmd                # Schablone: Willkommen
├── introduction.qmd         # Schablone: Begriffs-Glossar
├── beispiel-modul/          # Schablone: Modul mit Lesson
│   ├── index.qmd
│   └── beispiel-lesson.qmd
│
│  # — Slide-Welt —
├── slides/
│   ├── AGENTS.md            # Folienregeln (Hausstil, Ansprache, Prüfung)
│   ├── ALTPROFIL.md         # Regeln für Decks im alten Muster
│   ├── _metadata.yml        # Reveal.js-Defaults für alle Slide-Files
│   ├── _extensions/
│   ├── custom-new.scss
│   ├── elements.qmd         # Altes Muster: Pattern-Bibliothek (Variante A)
│   ├── elements-redesign-a.qmd  # Pure-A-Demo (ohne custom-new.scss-Patterns)
│   ├── redesign/            # Default-Theme A (Geist, OKLch, Plattform-DNA)
│   ├── prompts/             # Bild-Generierung
│   ├── profiles/            # Image-Profile
│   ├── includes/            # D2-Diagramme, Footer, Fonts
│   ├── images/              # Slide-Bilder
│   ├── references.bib       # BibTeX
│   ├── scripts/             # validate_deck, generate_images, export_*
│   ├── tests/               # Pytest
│   ├── slide-template-*.qmd # Altes Muster: Layout-Vorlagen
│   ├── video-template.qmd   # Altes Muster: Schablone für ein komplettes Deck
│   ├── pyproject.toml
│   └── uv.lock
│
└── scripts/
    └── generate_slides.py   # Buch → Slides
```

## Stilwelten — bewusst getrennt

| Welt | Wo | Stil | AGENTS.md |
|---|---|---|---|
| Buch | Repo-Root + Modul-Verzeichnisse | **Wir-Form**, Callouts, Analogien | `./AGENTS.md` |
| Slides | `slides/` | **Indirekte Ansprache**, Hausstil KI-Grundlagen | `slides/AGENTS.md` |

Beim Übertrag von Buch zu Slide ist der Stilwechsel Pflicht.

## Buch-First-Workflow

Pro Lesson:

1. **Buch-Kapitel schreiben** im Repo-Root unter dem passenden Modul-Verzeichnis — Wir-Form, mit Callouts, Erstentwurf-Marker bei nicht ausgearbeiteten Kapiteln.
2. **Generator laufen lassen**: `uv run python scripts/generate_slides.py` — erzeugt `slides/<modul>/<lesson>.qmd` aus dem Buch-Kapitel als Rohentwurf. Vorhandene Decks der Module aus `MODULE_DIRS` werden überschrieben, also vorher committen.
3. **Slide-Deck ausbauen** im Hausstil KI-Grundlagen gemäß `slides/AGENTS.md`: Storyboard, Klickgrafiken, Speaker-Notes in indirekter Ansprache.
4. **Prüfen**: `python3 ~/code/slides-kit/scripts/check_deck.py slides/<modul>/<lesson>/<lesson>.qmd`.

Keine Slide-Inhalte ohne entsprechendes Buch-Kapitel als Quelle.

## Bauen

### Buch

```bash
quarto render
open _book/index.html
```

Erfasst nur Pfade aus `project.render` in `_quarto.yml`. Slides werden nicht gebaut.

### Einzelnes Slide-Deck

```bash
quarto render slides/<modul>/<lesson>/<lesson>.qmd   # Hausstil
quarto render slides/<modul>/<lesson>.qmd            # altes Muster
```

Im Hausstil steht die Reveal.js-Konfiguration im Kopf des Decks, beim alten Muster kommt sie aus `slides/_metadata.yml`.

### Alle Slide-Decks

```bash
cd slides
find <modul>-* -name '*.qmd' -exec quarto render {} \;
```

## Befehls-Cheatsheet

```bash
# Buch
quarto render

# Slide prüfen (vor jedem Commit), Hausstil
python3 ~/code/slides-kit/scripts/check_deck.py slides/<modul>/<lesson>/<lesson>.qmd

# Slide prüfen, altes Muster
cd slides && uv run python scripts/validate_deck.py <deck>.qmd

# Slide rendern, Hausstil (altes Muster: slides/<modul>/<lesson>.qmd)
quarto render slides/<modul>/<lesson>/<lesson>.qmd

# Slide-Bilder, Pfad A (automatisch über die OpenAI Images API)
cd slides && uv run python scripts/generate_images.py <deck>.qmd

# Slide-Bilder, Pfad B (manuell via GPT-Image-2 in Codex)
cd slides && uv run python scripts/export_image_prompts.py <deck>.qmd

# Speaker Notes für TTS exportieren
cd slides && uv run python scripts/export_speaker_notes.py <deck>.qmd

# Tests
cd slides && uv run pytest -q

# Buch → Slides Generator
uv run python scripts/generate_slides.py
```

## Voraussetzungen

- **Quarto** ≥ 1.6
- **Python** ≥ 3.11 mit **uv** für Dependency-Management
- **D2** für Diagramme: `brew install d2` (oder von <https://d2lang.com>)
- Für Pfad A: `OPENAI_API_KEY` als Umgebungsvariable oder der Schlüsselbund-Eintrag `openai-images`
- Für Pfad B (GPT-Image-2): aktiver Codex/ChatGPT-Zugang im Browser

## Kanonische Stilregel-Referenzen

- **Buch:** [`AGENTS.md`](AGENTS.md) — Wir-Form, Callouts, Analogien, Erstentwurf-Workflow
- **Slides:** [`slides/AGENTS.md`](slides/AGENTS.md) — Hausstil KI-Grundlagen aus `kirenz/slides-kit`, indirekte Ansprache, passende Prüfung
- **Slides im alten Muster:** [`slides/ALTPROFIL.md`](slides/ALTPROFIL.md) — Pattern-Bibliothek und Stage-Choreographie, nur für bestehende Decks. Theme ist **Variante A — Pure Platform-Mirror** aus [`slides/redesign/`](slides/redesign/) mit denselben Tokens wie [`book-theme.scss`](book-theme.scss) (Geist, Cream-Paper, Ink, Ochre, Terracotta). Das ältere **Premium-Blueprint-Theme** (`custom-new.scss` allein) bleibt per Deck-Frontmatter-Override aktivierbar.

## Anbindung an die Lernplattform

Pro Lesson verweist die Plattform auf bis zu drei Quellen (alle Felder dürfen leer bleiben):

- `quarto_url` — HTML-Kapitel des Buches (`_book/<modul>/<lesson>.html`)
- `slide_url` — Reveal.js-Deck (`slides/<modul>/<lesson>/<lesson>.html` nach Render, altes Muster `slides/<modul>/<lesson>.html`)
- `youtube_video_id` — Videoaufzeichnung des Decks (manuell ergänzt)

## Mitwirken

Wenn das alte Muster neue Slide-Patterns oder Profile braucht (neue Bausteine im Hausstil gehören nach `kirenz/slides-kit`):

1. Erst Diskussion (Issue / Notiz)
2. Pattern in `slides/elements.qmd` als Demo bauen
3. SCSS-Klasse in `slides/custom-new.scss`
4. Klassen-Name in `slides/scripts/qmd_utils.py` zu `ALLOWED_CLASSES` hinzufügen
5. Regel in `slides/ALTPROFIL.md` dokumentieren

Validator (`slides/scripts/validate_deck.py`) lehnt unbekannte Klassen ab, Tests müssen grün bleiben.
