# Übungsumgebung: Debian-13-VMs für die Teilnehmenden

Übersicht über alle Kapitel: [../README.md](../README.md).

Fallback, falls die vom Schulungsanbieter bereitgestellten Windows-VMs nicht nutzbar sind: Mit OpenTofu entsteht pro Teilnehmerin und Teilnehmer eine Debian-13-VM in der Hetzner Cloud, auf der dieses Repository bereits unter `/root/docker-kubernetes-schulung` geklont ist.

| Ordner | Inhalt |
| --- | --- |
| [schulungs-vms](schulungs-vms/main.tf) | Debian-13-VMs (`cpx32`, Falkenstein), je VM `apt upgrade`, `git`, `yq` und ein Klon dieses Repositorys |

## Voraussetzungen

1. OpenTofu ist installiert (`tofu version`), siehe [OpenTofu installieren](#opentofu-installieren).
2. Das Hetzner-Cloud-API-Token steht in der Umgebungsvariable `HCLOUD_TOKEN` (Linux: `export HCLOUD_TOKEN=...`, Windows PowerShell: `$env:HCLOUD_TOKEN = "..."`).
3. Das Schulungs-Schlüsselpaar liegt hier im Ordner als `schulung` (privat) und `schulung.pub`. Beide Dateien stehen in der `.gitignore` und werden nie committet. Erzeugen: siehe [Schulungs-Schlüssel erzeugen](#schulungs-schlüssel-erzeugen).
4. Im Hetzner-Projekt ist der öffentliche Schlüssel als SSH-Key mit dem Namen `schulung` hinterlegt.

## OpenTofu installieren

### Windows

In der PowerShell:

```powershell
winget install --exact --id=OpenTofu.Tofu
```

Danach ein neues PowerShell-Fenster öffnen und mit `tofu version` prüfen.

### Linux (Debian 13)

Mit dem offiziellen Installationsskript als Debian-Paket, wie im OpenTofu-Kapitel von Tag 3 ([01-opentofu-installieren.sh](../tag-3-kubernetes-betrieb/05-opentofu/01-opentofu-installieren.sh)):

```sh
curl --proto '=https' --tlsv1.2 -fsSL https://get.opentofu.org/install-opentofu.sh -o install-opentofu.sh
chmod +x install-opentofu.sh
./install-opentofu.sh --install-method deb
rm install-opentofu.sh
tofu version
```

## Schulungs-Schlüssel erzeugen

Ein Ed25519-Schlüsselpaar ohne Passphrase, damit OpenTofu und die Teilnehmenden sich ohne Rückfrage anmelden können. Der Befehl ist unter Windows (PowerShell, OpenSSH-Client ist ab Windows 10 dabei) und Linux derselbe, ausgeführt in diesem Ordner `uebungsumgebung`:

```sh
ssh-keygen -t ed25519 -C schulung -f schulung
```

Die Frage nach der Passphrase zweimal mit Enter bestätigen. Es entstehen `schulung` (privater Schlüssel) und `schulung.pub` (öffentlicher Schlüssel).

Den öffentlichen Schlüssel im Hetzner-Projekt hinterlegen, entweder in der Hetzner Console unter *Sicherheit → SSH-Keys → SSH-Key hinzufügen* (Inhalt von `schulung.pub` einfügen, Name `schulung`) oder mit der `hcloud`-CLI:

```sh
hcloud ssh-key create --name schulung --public-key-from-file schulung.pub
```

Der Name muss genau `schulung` lauten, denn `schulungs-vms/main.tf` sucht den Key unter diesem Namen.

Den privaten Schlüssel `schulung` bekommen die Teilnehmenden zum Anmelden. SSH verweigert einen privaten Schlüssel, auf den andere Benutzer zugreifen dürfen; deshalb die Rechte einschränken:

```sh
# Linux
chmod 600 schulung
```

```powershell
# Windows (PowerShell)
icacls schulung /inheritance:r /grant:r "$($env:USERNAME):R"
```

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
