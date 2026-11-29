#!/usr/bin/env bash
# Lösung 19.1: was hat flux bootstrap ins Repository geschrieben?
# Voraussetzung: 02-bootstrap-github.sh und die Arbeitskopie unter ~/petclinic-gitops (anderer Ort: GITOPS_REPO setzen).
# Die Aufgabe gehört im Kapitel hinter den Walkthrough "Flux installieren und mit GitHub verbinden";
# das Skript ändert nichts und kann jederzeit laufen.
set -euo pipefail
source "$(dirname "$0")/../lib.sh"
pruefe_gitops_repo
cd "$GITOPS_REPO"

set -x
# Drei Dateien unter clusters/k3s/flux-system: gotk-components.yaml, gotk-sync.yaml, kustomization.yaml
ls -R clusters

# GitRepository (Adresse, Branch main, interval 1m0s) und Kustomization (path ./clusters/k3s, prune true)
cat clusters/k3s/flux-system/gotk-sync.yaml

# Dieselben beiden Objekte im Cluster
kubectl get gitrepository,kustomization -n flux-system

# Die Zugangsdaten stehen nicht im Repository, sondern im Secret flux-system
kubectl get secret flux-system -n flux-system
