# Folien zum Workshop

Die Foliensammlung zum Workshop „Docker und Kubernetes Grundlagen", gebaut mit [Slidev](https://sli.dev). Die Folien sind kein Abbild des Kursskripts, sondern die Bilder, die beim freien Erklären an der Wand stehen: wenig Text, Grafiken, die sich Schritt für Schritt aufbauen.

Das fertige PDF liegt daneben: [docker-kubernetes-folien.pdf](docker-kubernetes-folien.pdf).

## Was ist Slidev?

Slidev ist ein Open-Source-Werkzeug (MIT-Lizenz), kein Produkt mit Konto oder Abo. Die Folien sind eine einzige Markdown-Datei, [slides.md](slides.md); Slidev macht daraus eine Präsentation, die im Browser läuft. Es gibt nichts zu programmieren: Text, Überschriften und Listen sind normales Markdown, Folien werden mit `---` getrennt.

## Einmalig einrichten

Voraussetzung ist Node.js ab Version 20.

```bash
cd folien
npm install   # lädt auch den Browser für den PDF-Export
```

## Präsentieren

```bash
npm run dev
```

Der Browser öffnet die Präsentation unter `http://localhost:3030`. Dann:

| Taste | Wirkung |
| --- | --- |
| `→` oder Leertaste | nächster Klick: das nächste Element erscheint, danach die nächste Folie |
| `←` | einen Schritt zurück |
| `f` | Vollbild |
| `o` | Übersicht aller Folien |
| `g` | zu einer Folie springen |

Die **Referentenansicht** liegt unter `http://localhost:3030/presenter`: aktuelle und nächste Folie, die Notizen und eine Uhr. Am Beamer läuft das normale Fenster im Vollbild, auf dem Laptop-Bildschirm die Referentenansicht; beide bleiben synchron. Ein Presenter (Clicker) funktioniert, weil er nur Pfeiltasten sendet.

Änderungen an `slides.md` erscheinen beim Speichern sofort im Browser.

## PDF erzeugen

```bash
npm run export
```

Das schreibt `docker-kubernetes-folien.pdf` mit dem Endzustand jeder Folie. Mit `npx slidev export --with-clicks` entsteht stattdessen eine Seite pro Klick-Schritt.

## Folien schreiben

Eine neue Folie ist ein Abschnitt in `slides.md`:

```markdown
---

## Titel der Folie

<p v-click>erscheint beim ersten Klick</p>

<!--
Notizen für die Referentenansicht.
-->
```

1. **Schrittweiser Aufbau:** `v-click` an einem Element blendet es beim nächsten Klick ein, `v-click="2"` beim zweiten. Das funktioniert auch an Teilen einer Grafik (siehe `components/`). Bewusst sparsam: kein Fliegen, kein Drehen, nur weiches Auftauchen.
2. **Layouts:** über `layout:` im Kopf einer Folie. Es gibt `cover` (Titel), `section` (Trenner zwischen den Tagen), `center` (eine zentrierte Aussage) und ohne Angabe die Standardfolie.
3. **Grafiken:** liegen als Vue-Komponenten mit SVG unter `components/` und werden mit ihrem Namen eingebunden, zum Beispiel `<DockerRunKette />`. Eine neue Grafik am besten nach dem Muster einer bestehenden anlegen. Mermaid-Diagramme (` ```mermaid `) gehen ebenfalls, lassen sich aber nicht schrittweise aufbauen.
4. **Notizen:** der letzte HTML-Kommentar einer Folie erscheint in der Referentenansicht.

## Design

Das Aussehen folgt dem trutz.io Design 2.0 (Repository `trutzio/trutzio`, `src/design/design-2.0-regeln.md`) und steckt in vier Ordnern, getrennt vom Inhalt:

| Ordner | Inhalt |
| --- | --- |
| `styles/` | Farben, Schriften, Typografie-Skala, Grid (1280 × 720, Rand 112 / 60) |
| `layouts/` | die Folien-Layouts |
| `components/` | Fußzeile und die Grafiken |
| `public/` | Logo, Chip-Icon und die Schriften Space Grotesk und Space Mono |

Die Design-Regeln in Kurzform: Grün gehört zur Mono-Schrift (Befehle, Namen, Code), Fließtext ist nie grün. Ein Retro-Element pro Folie. Grün ist der Akzent, Amber nur für Warnungen.

## Platzhalter

Die Zeiten auf der Folie „So arbeiten wir" stehen in eckigen Klammern und werden vor jedem Workshop an die Absprache angepasst.
