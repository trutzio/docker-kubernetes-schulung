# Folien zum Workshop

Die Foliensammlung zum Workshop „Docker und Kubernetes Grundlagen", gebaut mit [Slidev](https://sli.dev). Die Folien sind kein Abbild des Kursskripts, sondern die Bilder, die beim freien Erklären an der Wand stehen: wenig Text, Grafiken, die sich Schritt für Schritt aufbauen.

Das fertige PDF liegt daneben: [docker-kubernetes-folien.pdf](docker-kubernetes-folien.pdf). Eine PowerPoint-Fassung im ppedv-Design lässt sich daraus erzeugen, siehe [ppedv/README.md](ppedv/README.md).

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

Eine neue Folie ist ein Abschnitt in `slides.md`. Erklärfolien zu einem Kapitel tragen das Kapitel im Kopf, es erscheint dann unten links in der Fußzeile:

```markdown
---
kapitel: 5 · Docker Image
---

## Die Aussage der Folie als Überschrift

<Diagramm>
<Box :x="0" :y="168" :w="240" :h="120" code="petclinic:local" titel="Image" />
<g v-click="1">
<Pfeil :x1="242" :y1="228" :x2="398" :y2="228" text="push" mono />
<Box :x="400" :y="168" :w="240" :h="120" titel="Registry" art="betont" />
</g>
</Diagramm>

<!--
Notizen für die Referentenansicht. [klick] markiert, wo der nächste Klick kommt.
-->
```

1. **Grafiken aus Bausteinen:** `<Diagramm>` ist die Leinwand, 1056 Einheiten breit (die Inhaltsbreite der Folie) und standardmäßig 480 hoch (`h="420"` ändert das). Darin:
    - `<Box>` ein Kasten mit bis zu drei Zeilen: `code` (Mono, grün), `titel`, `unter` (klein, mehrere Zeilen mit `|` trennen); `art="betont"` für den grünen Rand, `art="warn"` für Amber, `links` für linksbündigen Text
    - `<Pfeil>` von `x1, y1` nach `x2, y2`; `bogen` für eine weiche S-Kurve, `gestrichelt`, `beide` für zwei Spitzen, `text` als Beschriftung (`mono` macht daraus einen Befehl), verschiebbar mit `tx`/`ty`
    - `<Rahmen>` ein gestrichelter Bereich mit `titel` oben links und `code` oben rechts; `voll` für eine Fläche
    - dazu normale SVG-Elemente wie `<text class="label-klein">`
2. **Schrittweiser Aufbau:** `v-click="1"` an einer Gruppe `<g>` blendet sie beim ersten Klick ein, `v-click="2"` beim zweiten. `v-click-hide="2"` blendet etwas beim zweiten Klick aus, `v-click="[1, 2]"` zeigt es nur zwischen erstem und zweitem Klick. So lässt sich ein Pod „löschen" und durch einen neuen ersetzen. Bewusst sparsam: kein Fliegen, kein Drehen, nur weiches Auftauchen.
3. **Layouts:** über `layout:` im Kopf einer Folie. Es gibt `cover` (Titel), `tag` (Übersicht eines Kurstags mit allen Kapiteln, Kopf `tag: 1`), `lektion` (Übersicht eines Kapitels mit Fortschrittsleiste im Tag, Kopf `kapitel: 5 · Docker Image`, sonst kein Inhalt nötig), `section` (freier Trenner), `center` (eine zentrierte Aussage) und ohne Angabe die Standardfolie. Titel und Kerngedanke der Tage und Kapitel stehen in `components/kurs.js`.
4. **Gliederung:** Tag-Übersicht, dann je Kapitel eine Lektions-Übersicht und danach die Erklärfolien des Kapitels. So sieht man im Foliensatz immer, wo man gerade ist.
5. **Größere Grafiken** können auch eine eigene Komponente unter `components/` sein, zum Beispiel `<DockerRunKette />`. Mermaid-Diagramme (` ```mermaid `) gehen ebenfalls, lassen sich aber nicht schrittweise aufbauen.
6. **Notizen:** der letzte HTML-Kommentar einer Folie erscheint in der Referentenansicht.

Die Inhalte der Erklärfolien stammen aus den Konzept-Abschnitten des Kursskripts (Longform im Obsidian-Vault): pro Kapitel zwei bis vier Folien mit den wichtigsten Gedanken als Bild, keine Kopie des Textes.

## Design

Das Aussehen folgt dem trutz.io Design 2.0 (Repository `trutzio/trutzio`, `src/design/design-2.0-regeln.md`) und steckt in vier Ordnern, getrennt vom Inhalt:

| Ordner | Inhalt |
| --- | --- |
| `styles/` | Farben, Schriften, Typografie-Skala, Grid (1280 × 720, Rand 112 / 60) |
| `layouts/` | die Folien-Layouts |
| `components/` | Fußzeile, Grafik-Bausteine (`Diagramm`, `Box`, `Pfeil`, `Rahmen`) und größere Grafiken |
| `public/` | Logo, Chip-Icon und die Schriften Space Grotesk und Space Mono |

Die Design-Regeln in Kurzform: Grün gehört zur Mono-Schrift (Befehle, Namen, Code), Fließtext ist nie grün. Ein Retro-Element pro Folie. Grün ist der Akzent, Amber nur für Warnungen.

