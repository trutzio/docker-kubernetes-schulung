#!/usr/bin/env bash
# Walkthrough: kubectl installieren
# Voraussetzung: 01-k3s-installieren.sh
# Der offizielle Client des Kubernetes-Projekts, in genau der Kubernetes-Version von k3s
set -euxo pipefail

# Kubernetes-Version von k3s, zum Beispiel v1.36.1 (aus "k3s version v1.36.1+k3s1 (...)")
KUBECTL_VERSION=$(k3s --version | head -1 | cut -d' ' -f3 | cut -d+ -f1)

# Prozessor-Architektur: amd64 oder arm64
ARCH=$(dpkg --print-architecture)

# In einem leeren Arbeitsordner herunterladen, damit nichts Fremdes überschrieben wird
arbeit=$(mktemp -d)
trap 'rm -rf "$arbeit"' EXIT
cd "$arbeit"

# Programmdatei und Prüfsumme aus der offiziellen Quelle
curl -fLO "https://dl.k8s.io/release/${KUBECTL_VERSION}/bin/linux/${ARCH}/kubectl"
curl -fLO "https://dl.k8s.io/release/${KUBECTL_VERSION}/bin/linux/${ARCH}/kubectl.sha256"

# Muss "kubectl: OK" melden
echo "$(cat kubectl.sha256)  kubectl" | sha256sum --check

# Ausführbar in den Pfad legen (ein vorhandener Verweis von k3s wird dabei ersetzt)
sudo install -m 0755 kubectl /usr/local/bin/kubectl

# Client-Version stimmt mit der von k3s überein
kubectl version --client
