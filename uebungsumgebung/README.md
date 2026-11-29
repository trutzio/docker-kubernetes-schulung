# Übungsumgebung: Debian-13-VMs für die Teilnehmenden

Übersicht über alle Kapitel: [../README.md](../README.md).

Fallback, falls die vom Schulungsanbieter bereitgestellten Windows-VMs nicht nutzbar sind: Mit OpenTofu entsteht pro Teilnehmerin und Teilnehmer eine Debian-13-VM in der Hetzner Cloud, auf der dieses Repository bereits unter `/root/docker-kubernetes-schulung` geklont ist.

| Ordner | Inhalt |
| --- | --- |
| [schulungs-vms](schulungs-vms/main.tf) | Debian-13-VMs (`cpx32`, Falkenstein), je VM `apt upgrade`, `git`, `yq` und ein Klon dieses Repositorys |

## Voraussetzungen

1. OpenTofu ist installiert (`tofu version`).
2. Das Hetzner-Cloud-API-Token steht in der Umgebungsvariable `HCLOUD_TOKEN`.
3. Im Hetzner-Projekt ist ein SSH-Key mit dem Namen `schulung` hinterlegt.
4. Das passende Schlüsselpaar liegt hier im Ordner als `schulung` (privat) und `schulung.pub`. Beide Dateien stehen in der `.gitignore` und werden nie committet.

## Installation

```sh
cd schulungs-vms
tofu init
tofu plan -var students=7
tofu apply -var students=7
```

Anmelden auf einer VM: `ssh -i ../schulung root@<IP>`. Die IPs zeigen `tofu show` und die Hetzner-Konsole.

## Abbau

```sh
tofu destroy -var students=7
```

State-Dateien (`terraform.tfstate*`) und `.terraform/` bleiben lokal und werden nicht committet.
