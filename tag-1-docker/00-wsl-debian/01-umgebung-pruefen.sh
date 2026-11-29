#!/usr/bin/env bash
# Vor dem Start: prüft die Arbeitsumgebung für den Kurs (Debian 13 „Trixie", gern in WSL 2).
# Ändert nichts am System, sondern nennt bei jedem Fehler den Befehl, der ihn behebt.
# Die Einrichtung von WSL selbst passiert in der PowerShell, siehe befehle.txt.
set -uo pipefail

fehler=0
ok() { echo "OK      $*"; }
nok() { echo "FEHLT   $*"; fehler=$((fehler + 1)); }

. /etc/os-release
if [[ "${ID:-}" == debian && "${VERSION_CODENAME:-}" == trixie ]]; then
  ok "Debian 13 (trixie)"
elif [[ "${ID:-}" == debian && "${VERSION_CODENAME:-}" == bookworm ]]; then
  nok "Debian 12 (bookworm) gefunden, auf Debian 13 anheben:"
  echo "        grep -rl bookworm /etc/apt/sources.list* | xargs sudo sed -i 's/bookworm/trixie/g'"
  echo "        sudo apt update && sudo apt full-upgrade"
else
  nok "Referenzumgebung ist Debian 13, gefunden: ${PRETTY_NAME:-unbekannt}"
fi

if grep -qi microsoft /proc/version 2> /dev/null; then
  ok "läuft in WSL"
  wsl=1
else
  echo "INFO    kein WSL (natives Linux oder Cloud-Server), auch gut"
  wsl=0
fi

if [[ "$(ps -p 1 -o comm=)" == systemd ]]; then
  ok "systemd läuft (braucht k3s an Tag 2)"
elif ((wsl)); then
  nok "systemd läuft nicht, einschalten mit:"
  echo "        printf '[boot]\\nsystemd=true\\n' | sudo tee -a /etc/wsl.conf"
  echo "        danach in der PowerShell: wsl --shutdown, Debian neu öffnen"
else
  nok "systemd läuft nicht (braucht k3s an Tag 2)"
fi

for werkzeug in git curl; do
  if command -v "$werkzeug" > /dev/null; then
    ok "$werkzeug installiert"
  else
    nok "$werkzeug fehlt: sudo apt install $werkzeug"
  fi
done

if command -v java > /dev/null; then
  ok "Java vorhanden (optional, nur für den Entwickler-Workflow im Compose-Kapitel)"
else
  echo "INFO    Java fehlt (optional, nur für den Entwickler-Workflow im Compose-Kapitel): sudo apt install default-jdk"
fi

if ((wsl)) && [[ "$PWD" == /mnt/* ]]; then
  echo "WARNUNG du arbeitest unter $PWD (Windows-Dateisystem): langsam, Ausführungsrechte gehen verloren."
  echo "        Besser ins Linux-Home klonen: git clone https://github.com/trutzio/docker-kubernetes-schulung.git ~/docker-kubernetes-schulung"
fi

if command -v docker > /dev/null && [[ "$(readlink -f "$(command -v docker)")" == *docker-desktop* ]]; then
  echo "WARNUNG Docker Desktop scheint mit Debian verbunden; WSL-Integration für Debian in Docker Desktop ausschalten."
fi

echo
if ((fehler)); then
  echo "$fehler Punkt(e) offen, siehe oben."
  exit 1
fi
echo "Alles bereit. Weiter mit dem Installations-Kapitel: ../02-installation"
