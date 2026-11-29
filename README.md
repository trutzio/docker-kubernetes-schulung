# Docker und Kubernetes Grundlagen: Begleitmaterial

Skripte und Quelltext-Dateien zum 3-Tage-Kurs „Docker und Kubernetes Grundlagen". Alles, was im Kurs als Datei angelegt oder als Befehl ausgeführt wird, liegt hier fertig vor, damit nichts aus dem Kursskript abgetippt oder kopiert werden muss.

Referenzumgebung ist Debian 13 („Trixie"), unter Windows in WSL 2 (Einrichtung: [tag-1-docker/00-wsl-debian](tag-1-docker/00-wsl-debian/README.md)).

| Ordner | Inhalt |
| --- | --- |
| [tag-1-docker](tag-1-docker/README.md) | Skripte zu allen Walkthroughs und Lösungen, Dockerfiles, Compose-Dateien |
| [tag-2-kubernetes-grundlagen](tag-2-kubernetes-grundlagen/README.md) | Skripte zu allen Walkthroughs und Lösungen (k3s), Kubernetes-Manifeste |
| [tag-3-kubernetes-betrieb](tag-3-kubernetes-betrieb/README.md) | Skripte zu allen Walkthroughs und Lösungen, Helm-Chart, Manifeste für Flux, cert-manager und External Secrets, OpenTofu-Code |
| [folien](folien/README.md) | Foliensammlung zum Workshop (Slidev), fertig als [PDF](folien/docker-kubernetes-folien.pdf) |
| [skript](skript/README.md) | Das komplette Kursskript als A4-PDF im trutz.io Design: [Druckfassung](skript/docker-kubernetes-skript.pdf), [Bildschirmfassung](skript/docker-kubernetes-skript-bildschirm.pdf) |
| [uebungsumgebung](uebungsumgebung/README.md) | OpenTofu-Code für Debian-13-Übungs-VMs in der Hetzner Cloud (Fallback zu den VMs des Schulungsanbieters) |

Die Ordner sind nach Kapiteln nummeriert, in der Reihenfolge des Kurses.

## Befehle zum Kopieren

In jedem Kapitelordner mit Befehlen liegt eine Datei `befehle.txt`: die reinen Befehle des Kapitels, in der Reihenfolge des Kursskripts, ohne Skriptlogik. Statt ein Skript laufen zu lassen, kopierst du jeden Befehl einzeln in die Konsole und siehst, was er tut. Die Lösungen zu den Aufgaben stehen jeweils am Ende der Datei. Die Skripte daneben zeigen, dass dasselbe auch automatisiert durchläuft.

Die Befehle verwenden dieselben festen Namen wie die Skripte (zum Beispiel Container `nginx-zufallsport` statt `[container id]`), damit nichts abgetippt werden muss. Wo ein Befehl einen Pfad zu deiner Kopie dieses Repositorys braucht, setzt die Datei oben einmal `KURS_REPO=~/docker-kubernetes-schulung`; passe den Pfad bei Bedarf an.

| Tag | Kapitel mit `befehle.txt` |
| --- | --- |
| Tag 1 Docker | Vorbereitung (`00-wsl-debian`, Debian 13 in WSL), 2 bis 8 |
| Tag 2 Kubernetes Grundlagen | 10 bis 17 |
| Tag 3 Kubernetes Betrieb | 18 bis 22 |

Kapitel 1, 9 und 23 kommen ohne Befehle aus.
