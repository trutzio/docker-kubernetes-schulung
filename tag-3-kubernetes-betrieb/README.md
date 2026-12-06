# Tag 3: Kubernetes Betrieb

Skripte und Quelltext-Dateien zu Tag 3, pro Kapitel ein Ordner, nummeriert nach der Kapitelnummer innerhalb von Tag 3 (jeder Tag zählt ab 1). Kapitel 6 (Fazit) hat keinen Ordner. Die Dozenten-Demo „Ein Cluster in der Cloud" im Kapitel Infrastruktur als Code mit OpenTofu hat kein Skript, sie braucht ein Konto bei einem Cloud-Anbieter.

Referenzumgebung ist Debian 13 („Trixie") mit k3s und dem Stand von Ende Tag 2. Die Skripte sind dort in dieser Reihenfolge getestet, mit einer Ausnahme: `02-gitops-mit-flux/02-bootstrap-github.sh` braucht einen eigenen GitHub-Account und Token und wurde nicht ausgeführt.

Zum Selbermachen liegt in jedem Kapitelordner eine `befehle.txt` mit den reinen Befehlen des Kapitels zum Kopieren, in der Reihenfolge des Kursskripts, die Lösungen am Ende der Datei (siehe [README](../README.md#befehle-zum-kopieren)). Dort bestätigst du `tofu apply` wie im Kapitel mit `yes`, und Commit, Push und `flux reconcile` stehen als einzelne Befehle da.

So unterscheiden sich die Skripte vom Kapiteltext:

1. `tofu apply` und `tofu destroy` laufen mit `-auto-approve`; im Kapitel bestätigst du den Plan mit `yes`.
2. Wo das Kapitel committen, pushen und auf Flux warten lässt, erledigt das die Hilfsfunktion `gitops_push` aus `lib.sh` (`git add -A`, `git commit`, `git push`, `flux reconcile`), danach wartet das Skript auf das HelmRelease.
3. Wo das Kapitel eine Datei im GitOps-Repository ändert, kopiert das Skript die fertige Datei aus dem Kapitelordner hinein.
4. Wie an Tag 2 warten die Skripte mit `kubectl wait`, `kubectl rollout status` oder einer kurzen Schleife, wo das Kapitel zuschauen lässt, und prüfen URLs mit `curl` statt im Browser.

Die Skripte zu den Lösungen 2.1 (`02-gitops-mit-flux/08-aufgabe-2.1-repository-ansehen.sh`) und 5.1 (`05-opentofu/05-aufgabe-5.1-state-ansehen.sh`) sind nachträglich zum Kursskript ergänzt und noch nicht auf der Referenzumgebung gelaufen.

Ab dem Kapitel GitOps mit Flux arbeiten mehrere Skripte in der Arbeitskopie des eigenen GitOps-Repositorys. Sie erwarten sie unter `~/petclinic-gitops`; ein anderer Ort lässt sich vor dem Aufruf mit `export GITOPS_REPO=[pfad]` angeben.

Dozenten-Demos (Argo CD, Azure Key Vault, Cluster in der Cloud) brauchen keine fremden Zugangsdaten in diesem Repository: die Datei zum Azure Key Vault enthält nur Platzhalter.

## Quelltext-Dateien zum Kopieren

Alle Dateien sind aus den Codeblöcken im Kursskript erzeugt.

| Datei | Kapitel und Abschnitt |
| --- | --- |
| `01-helm/petclinic-chart/` | Helm: Petclinic wird zum Chart (`Chart.yaml`, `values.yaml`, sieben Templates) |
| `02-gitops-mit-flux/petclinic.yaml` | GitOps mit Flux: das `HelmRelease`, gehört im Repository nach `clusters/k3s/` |
| `02-gitops-mit-flux/argocd-application.yaml` | GitOps mit Flux: Dozenten-Demo Argo CD |
| `03-cert-manager/kurs-ca.yaml` | cert-manager: Eine eigene Zertifizierungsstelle |
| `03-cert-manager/petclinic-chart/` | cert-manager: der Chart mit TLS im Ingress-Template |
| `04-external-secrets/secretstore.yaml` | External Secrets: SecretStore für OpenBao |
| `04-external-secrets/demo-externalsecret.yaml` | External Secrets: Ein Secret, das dem Speicher folgt |
| `04-external-secrets/petclinic-chart/` | External Secrets: der fertige Chart (ExternalSecret statt Secret, kein Passwort mehr) |
| `04-external-secrets/azure-keyvault-secretstore.yaml` | External Secrets: Dozenten-Demo Azure Key Vault (nur Platzhalter) |
| `05-opentofu/tofu-demo/main.tf` | Infrastruktur als Code mit OpenTofu: Eine Umgebung aus Code |

## 18 Helm

| Skript | Abschnitt im Kapitel |
| --- | --- |
| `01-helm-installieren.sh` | Helm installieren und ein fremder Chart, Schritte 1 bis 3 |
| `02-fremder-chart.sh` | Helm installieren und ein fremder Chart, Schritte 4 bis 9 (podinfo) |
| `03-petclinic-chart.sh` | Journey-Moment: Petclinic wird zum Chart |
| `04-aendern-und-zurueckrollen.sh` | Ändern und zurückrollen |
| `05-aufgabe-1.1-zweites-release.sh` | Lösung 1.1 |
| `06-aufgabe-1.2-chart-version.sh` | Lösung 1.2 |

## 19 GitOps mit Flux

| Skript | Abschnitt im Kapitel |
| --- | --- |
| `01-flux-installieren.sh` | Flux installieren und mit GitHub verbinden, Schritte 3 und 4 (Kommandozeile `flux`) |
| `02-bootstrap-github.sh` | Flux installieren und mit GitHub verbinden, Schritte 5 bis 7 (braucht `GITHUB_USER` und `GITHUB_TOKEN`) |
| `03-petclinic-aus-git.sh` | Journey-Moment: Petclinic kommt aus Git |
| `04-aendern-per-git-push.sh` | Ändern per git push |
| `05-dozenten-demo-argocd.sh` | Dozenten-Demo: Argo CD |
| `06-argocd-aufraeumen.sh` | Dozenten-Demo: Argo CD, Aufräumen |
| `07-aufgabe-2.2-service-loeschen.sh` | Lösung 2.2 |
| `08-aufgabe-2.1-repository-ansehen.sh` | Lösung 2.1 (ändert nichts, läuft jederzeit nach `02-bootstrap-github.sh`) |

## 20 cert-manager

| Skript | Abschnitt im Kapitel |
| --- | --- |
| `01-cert-manager-installieren.sh` | cert-manager installieren |
| `02-eigene-ca.sh` | Eine eigene Zertifizierungsstelle |
| `03-https-fuer-petclinic.sh` | Journey-Moment: HTTPS für die Petclinic |
| `04-aufgabe-3.1-zertifikat-ansehen.sh` | Lösung 3.1 |
| `05-aufgabe-3.2-secret-loeschen.sh` | Lösung 3.2 |

## 21 External Secrets

| Skript | Abschnitt im Kapitel |
| --- | --- |
| `01-openbao-installieren.sh` | OpenBao installieren |
| `02-eso-und-secretstore.sh` | External Secrets Operator und SecretStore |
| `03-secret-folgt-dem-speicher.sh` | Ein Secret, das dem Speicher folgt |
| `04-passwort-aus-git-entfernen.sh` | Journey-Moment: das Passwort verschwindet aus Git |
| `05-aufgabe-4.1-secret-loeschen.sh` | Lösung 4.1 |
| `06-aufgabe-4.2-historie.sh` | Lösung 4.2 |
| `07-aufgabe-4.3-aufraeumen.sh` | Lösung 4.3 |

## 22 Infrastruktur als Code mit OpenTofu

| Skript | Abschnitt im Kapitel |
| --- | --- |
| `01-opentofu-installieren.sh` | OpenTofu installieren |
| `02-umgebung-aus-code.sh` | Eine Umgebung aus Code |
| `03-aendern-abweichung-abbau.sh` | Ändern, Abweichungen und Abbau |
| `04-aufgabe-5.2-ingress-loeschen.sh` | Lösung 5.2 |
| `05-aufgabe-5.1-state-ansehen.sh` | Lösung 5.1 (legt die Umgebung selbst an und baut sie wieder ab) |
