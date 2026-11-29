# Kursskript als PDF

Das komplette Kursskript „Docker und Kubernetes Grundlagen" als ein A4-PDF im trutz.io Design 2.0, passend zu den [Folien](../folien/README.md):

- [docker-kubernetes-skript.pdf](docker-kubernetes-skript.pdf): Druckfassung, hell (Regel R4 „Print immer Light Mode")
- [docker-kubernetes-skript-bildschirm.pdf](docker-kubernetes-skript-bildschirm.pdf): Bildschirmfassung, dunkel wie die Folien

Aufbau: Titelseite, Trainer-Seite mit Kontakt und Newsletter, Inhaltsverzeichnis mit Seitenzahlen, die drei Tag-Seiten mit ihren 23 Kapiteln, Kontaktseite „Nach dem Workshop" am Ende.

## Quelle

Der Text kommt unverändert aus dem Longform-Projekt im Obsidian-Vault (`trutzio/zettelkasten`, Ordner `Longform/Docker und Kubernetes Grundlagen`). Reihenfolge und Tage liefert `Index.md`, die Kurzbeschreibung je Kapitel im Inhaltsverzeichnis und der Untertitel je Tag kommen aus `folien/components/kurs.js`, damit Folien und Skript dieselbe Gliederung zeigen. Schriften liegen in `folien/public/fonts`, das Logo in `assets/` (Design-2.0-Lockup aus `trutzio/trutzio`, `src/design`).

Der Longform-Compile von Obsidian wird nicht gebraucht. Die Pipeline übersetzt die Obsidian-Eigenheiten selbst:

| Obsidian | im PDF |
| --- | --- |
| `[[Zettel]]`, `[[Zettel\|Text]]` | reiner Text (wie der Longform-Compile) |
| `![[Bild.png]]` | Bild aus dem Vault |
| `![[Notiz]]`, `![[Notiz#Abschnitt]]` | Inhalt der Notiz bzw. des Abschnitts, eingerückt |
| `> [!note] Titel` | Kasten mit Titel, Warnungen in Amber |
| ` ```mermaid ` | Diagramm (mermaid-cli, Palette des Designs, Space Grotesk) |
| `<!-- … -->`, `%% … %%` | entfernt |
| `==markiert==` | hervorgehoben |
| `> **Journey:**`, `### Walkthrough: …`, `**Aufgabe X.Y:**`, `**Lösung X.Y:**` | eigene Bausteine nach der Kapitel-Vorlage |

Codeblöcke bleiben unangetastet (ein `[[ -f x ]]` im Shell-Skript ist kein Wiki-Link).

## Bauen

Voraussetzungen: Python 3.10+, [Pandoc](https://pandoc.org) 3, Node.js 20+ (für `npx @mermaid-js/mermaid-cli`).

```bash
cd skript
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt   # einmalig
.venv/bin/python build.py                    # Druckfassung
.venv/bin/python build.py --theme screen     # Bildschirmfassung
```

Standardmäßig wird der Vault als Nachbar-Checkout erwartet (`../zettelkasten` neben diesem Repository). Liegt er woanders: `--vault "/pfad/zu/Longform/Docker und Kubernetes Grundlagen"`.

Weitere Schalter: `--stand 01.12.2026` (Datum auf der Titelseite, Standard heute), `--out datei.pdf`. Mit `SKRIPT_HTML=1` entsteht zusätzlich das HTML neben dem PDF, praktisch zum Debuggen im Browser.

Mermaid-Diagramme werden in `.cache/` zwischengespeichert, ein zweiter Lauf dauert nur noch Sekunden. Findet mermaid-cli keinen eigenen Browser, zeigt `MERMAID_CHROME=/pfad/zu/chrome` auf einen vorhandenen Chrome oder Chromium.

## Anpassen

- Kontaktdaten und Texte der Trainer- und Schlussseite: Konstante `KONTAKT` und Funktionen `trainerseite`, `schlussseite` in `build.py`
- Farben, Grid, Typografie: `PALETTEN` und `css()` in `build.py`, Werte aus `design-2.0-regeln.md` und der Print-Vorlage in `trutzio/trutzio` (`src/design/print`)
