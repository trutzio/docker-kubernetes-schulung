# Folien im ppedv-Design

Dieselben Folien wie in `slides.md`, als PowerPoint auf Basis der ppedv-Masterfolie. Slidev bleibt die Quelle: Inhalt, Grafiken und Klick-Reihenfolge werden aus dem laufenden Slidev ausgelesen und in native PowerPoint-Formen übersetzt.

- Jede Grafik besteht aus echten Formen (Kästen, Pfeile, Text), in PowerPoint editierbar.
- Der schrittweise Aufbau (`v-click`) wird zu Einblende-Animationen „Verblassen“ auf Klick; was in Slidev mit `v-click-hide` verschwindet, blendet in PowerPoint aus. Pro Klick-Schritt ist eine Gruppe angelegt („Klick 1“, „Klick 2 (weg bei Klick 3)“ …), im Auswahlbereich gut zu finden.
- Tag- und Kapitel-Übersichten entstehen aus `components/kurs.js`, Referentennotizen kommen aus den Kommentaren in `slides.md`.
- Farben: Slidev-Grün wird ppedv-Orange (betonte Kästen), Code-Text dunkelblau, Amber-Hinweise rot.

Die ppedv-Vorlage selbst und das Ergebnis liegen bewusst nicht im Repository.

## Neu erzeugen

Voraussetzung: `npm install` in `folien/`, Python 3 mit `python-pptx` und `lxml`.

```bash
cd folien
npm run dev                                   # Slidev auf Port 3030, in einem eigenen Terminal laufen lassen
node ppedv/extrahieren.cjs ppedv/folien.json  # alle Folien in allen Klick-Zuständen auslesen
node --input-type=module -e "import {tage} from './components/kurs.js'; import fs from 'fs'; fs.writeFileSync('ppedv/kurs.json', JSON.stringify(tage))"
python3 ppedv/bauen.py "<pfad>/ppedv Vorlage Masterfolie.pptx" ppedv/folien.json ppedv/kurs.json docker-kubernetes-folien-ppedv.pptx
```

Die Folien 2, 3, 5 und 6 (Kontakt, Reise, Arbeitsweise, Material) sind in Slidev HTML statt Grafik und stehen deshalb als kleiner Bauplan direkt in `bauen.py` (`HTML = {…}`). Wer ihren Text in `slides.md` ändert, zieht ihn dort nach.
