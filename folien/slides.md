---
theme: none
title: Docker und Kubernetes Grundlagen
author: Christian Trutz
info: Foliensammlung zum 3-Tage-Workshop „Docker und Kubernetes Grundlagen"
layout: cover
canvasWidth: 1280
aspectRatio: 16/9
colorSchema: dark
fonts:
  provider: none
  sans: Space Grotesk
  mono: Space Mono
transition: none
highlighter: shiki
download: false
exportFilename: docker-kubernetes-folien
---

<p class="eyebrow">$ workshop start</p>

# Docker und Kubernetes Grundlagen

3 Tage · hands-on · vom Container zum betreibbaren Cluster

<!--
Begrüßung. Kurz sagen, worum es in drei Tagen geht: Petclinic als roter Faden, vom ersten Container bis zum GitOps-Deployment.
-->

---

## Christian Trutz

<div class="raster" style="grid-template-columns: 1fr 1fr; margin-top: 24px">
<div>

Docker- und Kubernetes-Trainer

Platform Engineering und DevOps mit offenen Werkzeugen

<p class="sekundaer">Plattformen bauen, die euch gehören.</p>

</div>
<div class="karte">

<p><span class="sekundaer">E-Mail</span><br><code>christian@trutz.io</code></p>
<p><span class="sekundaer">Web und Newsletter</span><br><code>trutz.io</code></p>
<p style="margin:0"><span class="sekundaer">LinkedIn</span><br><code>linkedin.com/in/christiantrutz</code></p>

</div>
</div>

<!--
Kurz vorstellen. Fragen dürfen jederzeit gestellt werden, auch nach dem Workshop per E-Mail oder LinkedIn.
-->

---

## Drei Tage, eine Reise

<div class="raster" style="grid-template-columns: repeat(3, 1fr); margin-top: 12px">
<div class="karte">
<p class="eyebrow">tag 1</p>

### Docker

<p class="sekundaer" style="margin:0">Petclinic läuft lokal in Containern, gestartet mit <code>docker compose up</code></p>
</div>
<div class="karte" v-click>
<p class="eyebrow">tag 2</p>

### Kubernetes Grundlagen

<p class="sekundaer" style="margin:0">Der Stack zieht in einen k3s-Cluster um: Pods, Deployments, Services, Ingress</p>
</div>
<div class="karte" v-click>
<p class="eyebrow">tag 3</p>

### Kubernetes Betrieb

<p class="sekundaer" style="margin:0">Betreibbar machen: Helm, GitOps mit Flux, Zertifikate, Secrets, OpenTofu</p>
</div>
</div>

<p v-click style="margin-top: 36px">Roter Faden ist die Beispiel-App <strong>Spring Petclinic</strong>: jeder Schritt baut auf dem vorherigen auf.</p>

<!--
Die Reise erklären: wir bauen nicht 23 unabhängige Übungen, sondern bringen eine Anwendung Schritt für Schritt vom Laptop in einen betreibbaren Cluster.
-->

---

## So arbeiten wir

<div class="raster" style="grid-template-columns: repeat(4, 1fr); margin-top: 12px">
<div class="karte">

### Konzept

<p class="sekundaer" style="margin:0">kurz erklärt, mit Bild</p>
</div>
<div class="karte" v-click>

### Walkthrough

<p class="sekundaer" style="margin:0">gemeinsam Schritt für Schritt</p>
</div>
<div class="karte" v-click>

### Aufgaben

<p class="sekundaer" style="margin:0">selbst ausprobieren</p>
</div>
<div class="karte" v-click>

### Checkpoint

<p class="sekundaer" style="margin:0">alle auf demselben Stand</p>
</div>
</div>

<div v-click class="raster" style="grid-template-columns: repeat(3, 1fr); margin-top: 48px">
<div><span class="sekundaer">Beginn</span><br>[09:00]</div>
<div><span class="sekundaer">Mittagspause</span><br>[12:30 bis 13:30]</div>
<div><span class="sekundaer">Ende</span><br>[17:00]</div>
</div>

<!--
Rhythmus jedes Kapitels erklären. Zeiten in eckigen Klammern sind Platzhalter: vor jedem Workshop an die Absprache mit dem Kunden anpassen.
-->

---

## Euer Material

<div class="raster" style="grid-template-columns: repeat(3, 1fr); margin-top: 12px">
<div class="karte">

### Kursskript

<p class="sekundaer" style="margin:0">alle Kapitel, Aufgaben und Lösungen als PDF</p>
</div>
<div class="karte">

### Begleit-Repository

<p class="sekundaer">alle Befehle als Skript, nichts abtippen</p>
<code>github.com/trutzio/docker-kubernetes-schulung</code>
</div>
<div class="karte">

### Diese Folien

<p class="sekundaer" style="margin:0">als PDF im selben Repository</p>
</div>
</div>

<p style="margin-top: 36px" class="sekundaer">Referenzumgebung: Debian 13 („Trixie")</p>

<!--
Wo liegt was. Das Repository nach dem Workshop gerne klonen und behalten.
-->

---
layout: section
---

<p class="eyebrow">tag 1</p>

# Docker

Petclinic läuft lokal, aus einem eigenen Image, mit Datenbank, Netzwerk und Volume

---

## Container sind Prozesse

<VmVsContainer style="margin-top: 12px" />

<!--
Erst nur die Hardware. [klick] Die VM: Hypervisor, darauf vollständige Gast-Betriebssysteme mit eigenem Kernel. [klick] Der Container: kein Hypervisor, ganz normale Prozesse, isoliert durch Namespaces (was sie sehen) und cgroups (was sie verbrauchen dürfen). [klick] Der entscheidende Unterschied: ein Kernel für alle. Deshalb starten Container in Millisekunden, deshalb isolieren sie aber auch schwächer.
-->

---

## Was bei `docker run` passiert

<DockerRunKette style="margin-top: 36px" />

<!--
Der docker-Befehl ist nur ein Client. [klick] Er spricht per REST-API mit dem Daemon dockerd. [klick] containerd verwaltet die Images. [klick] Fehlt das Image lokal, lädt containerd es aus einer Registry. [klick] runc erzeugt den isolierten Prozess. [klick] Merksatz: am Ende der Kette steht kein Hypervisor, sondern ein Prozess.
-->

---

## Image und Container

<ImageUndContainer style="margin-top: 12px" />

<!--
Das Image ist die Vorlage: Schichten, unveränderlich, auf jedem Rechner gleich. [klick] Ein docker run macht daraus einen laufenden Prozess mit eigener Schreibschicht. [klick] Und aus demselben Image beliebig viele weitere.
-->

---
layout: section
---

<p class="eyebrow">tag 2</p>

# Kubernetes Grundlagen

Der Compose-Stack zieht in einen Cluster um

---

## Deployment und Service

<DeploymentUndService style="margin-top: 12px" />

<!--
Wir beschreiben nur den Sollzustand: ein Deployment mit drei Replicas. [klick] Das Deployment legt ein ReplicaSet an, das die Zahl der Pods hält. [klick] Drei Pods, jeder mit eigener IP, aber Pods sind flüchtig. [klick] Darum gibt es den Service: eine stabile Adresse, die auf alle passenden Pods verteilt.
-->

---
layout: center
---

# Fragen?

<p class="sekundaer"><code>christian@trutz.io</code> · <code>trutz.io</code></p>
