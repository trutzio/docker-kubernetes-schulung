#!/usr/bin/env bash
# Lösung 22.1: State und Abhängigkeiten ansehen
# Die Aufgabe gehört im Kapitel hinter den Walkthrough "Eine Umgebung aus Code".
# Das Skript legt die Umgebung zuerst wieder an und baut sie am Ende ab.
set -euo pipefail
source "$(dirname "$0")/../lib.sh"
cd "$(dirname "$0")/tofu-demo"

(set -x; tofu init > /dev/null; tofu apply -auto-approve)

set -x
# Die vier Resources, die OpenTofu verwaltet
tofu state list

# Was OpenTofu über ein Objekt weiß; die id verbindet die Resource mit dem Objekt im Cluster
tofu state show kubernetes_config_map_v1.gruss

# Die Abhängigkeiten: ConfigMap, Helm-Release und Ingress hängen vom Namespace ab
tofu graph | grep -- '->'

# Der State liegt als Datei neben main.tf und gehört nicht ins Repository (.gitignore)
ls -la
set +x

(set -x; tofu destroy -auto-approve)
