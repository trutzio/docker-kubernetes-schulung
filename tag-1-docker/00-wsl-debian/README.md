# Tag 1 Docker: Vor dem Start, Debian 13 in WSL

Übersicht über alle Kapitel: [../README.md](../README.md).

Gehört zur Tag-1-Seite des Kursskripts (Walkthrough „Debian 13 „Trixie" in WSL einrichten"). Nur unter Windows nötig: dort arbeiten wir im Workshop in Debian 13 im Windows-Subsystem für Linux (WSL 2), ohne Docker Desktop. Wer nativ unter Linux oder auf einem Cloud-Server arbeitet, braucht nur das Prüfskript.

| Datei | Inhalt | Wo ausführen |
| --- | --- | --- |
| [befehle.txt](befehle.txt) | WSL einschalten, Debian installieren, auf Debian 13 prüfen, systemd, git, Repository klonen | PowerShell (Administrator), dann Debian |
| `01-umgebung-pruefen.sh` | prüft Debian 13, systemd, git und curl (Java optional), ändert nichts und nennt bei jedem Fehler den Befehl, der ihn behebt | Debian 13 |

Hinweise:

1. Die WSL-Befehle (`wsl --install …`) laufen in der PowerShell unter Windows und lassen sich deshalb nicht als Shell-Skript ausliefern; sie stehen in der `befehle.txt`.
2. systemd muss laufen, denn k3s wird an Tag 2 als systemd-Dienst installiert.
3. Das Repository gehört ins Linux-Home (`~/docker-kubernetes-schulung`), nicht unter `/mnt/c`.
