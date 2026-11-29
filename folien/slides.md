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

## Ein Tag, vier Blöcke

<Diagramm h="400" style="margin-top: 24px">
<g v-for="(b, i) in [['09:00', '11:00'], ['11:00', '13:00'], ['13:00', '15:00'], ['15:00', '17:00']].slice(0, 1)" :key="i">
<text :x="i * 270" y="28" class="label-klein">{{ b[0] }} bis {{ b[1] }}</text>
<Box :x="i * 270" :y="48" :w="180" :h="168" :titel="`Block ${i + 1}`" unter="90 Minuten|gemeinsam" />
<Rahmen :x="i * 270 + 186" :y="48" :w="60" :h="168" />
<text :x="i * 270 + 216" y="128" text-anchor="middle" class="label-klein">Pause</text>
<text :x="i * 270 + 216" y="154" text-anchor="middle" class="label-klein">30</text>
<text :x="i * 270 + 216" y="180" text-anchor="middle" class="label-klein">min</text>
</g>
<g v-click="1">
<g v-for="i in [1, 2, 3]" :key="i">
<text :x="i * 270" y="28" class="label-klein">{{ 9 + 2 * i }}:00 bis {{ 11 + 2 * i }}:00</text>
<Box :x="i * 270" :y="48" :w="180" :h="168" :titel="`Block ${i + 1}`" unter="90 Minuten|gemeinsam" />
<Rahmen :x="i * 270 + 186" :y="48" :w="60" :h="168" />
<text :x="i * 270 + 216" y="128" text-anchor="middle" class="label-klein">Pause</text>
<text :x="i * 270 + 216" y="154" text-anchor="middle" class="label-klein">30</text>
<text :x="i * 270 + 216" y="180" text-anchor="middle" class="label-klein">min</text>
</g>
</g>
<g v-click="2">
<Box :x="0" :y="264" :w="1056" :h="120" titel="Pause heißt Pause" unter="Kopf frei bekommen, rausgehen, bewegen" art="betont" />
</g>
</Diagramm>

<!--
Jeder Tag hat vier Blöcke à zwei Stunden: 90 Minuten arbeiten wir zusammen, 30 Minuten sind Pause. Die Uhrzeiten sind ein Beispiel und richten sich nach der Absprache. [klick] Alle vier Blöcke gleich gebaut. [klick] Die Pause ist ernst gemeint: Kopf frei bekommen, spazieren gehen, auflockern. Danach geht es frisch weiter.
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

<p v-click style="margin-top: 48px">In jedem Block alles davon: erklären, zeigen, selbst machen, Stand sichern.</p>

<!--
Rhythmus jedes Kapitels erklären. Wichtig: die Blöcke sind nicht nach Art getrennt (kein reiner Theorie-Block), in jedem Block gibt es Erklärungen, Walkthroughs, Aufgaben und Checkpoints.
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

## Eure Arbeitsumgebung: Debian 13 in WSL

<Diagramm>
<Rahmen :x="0" :y="0" :w="1056" :h="400" titel="Windows" />
<Box :x="24" :y="176" :w="240" :h="120" code="localhost:8080" titel="Browser" />
<g v-click="1">
<Rahmen :x="312" :y="56" :w="720" :h="320" titel="WSL 2 · echter Linux-Kernel" code="wsl --install -d Debian" />
</g>
<g v-click="2">
<Rahmen :x="336" :y="112" :w="672" :h="240" titel="Debian 13 „Trixie“" code="systemd" />
<Box :x="696" :y="176" :w="288" :h="120" code="dockerd · containerd" titel="Docker Engine" unter="docker.io oder docker-ce" art="betont" />
</g>
<g v-click="3">
<Box :x="360" :y="176" :w="288" :h="120" code="petclinic" titel="Container" />
<Pfeil :x1="694" :y1="236" :x2="650" :y2="236" />
<Pfeil :x1="266" :y1="236" :x2="358" :y2="236" />
</g>
<g v-click="4">
<text x="0" y="448" class="label-klein">Kein Docker Desktop nötig · Repository ins Linux-Home klonen, nicht unter /mnt/c</text>
</g>
</Diagramm>

<!--
Wir arbeiten unter Windows, aber die Befehle des Kurses sind Linux. [klick] WSL 2 bringt einen echten Linux-Kernel in einer leichten VM mit, eingeschaltet mit wsl --install. [klick] Darin Debian 13 Trixie, unsere Referenzumgebung, mit systemd, das braucht k3s an Tag 2. Docker installieren wir im Installations-Kapitel selbst in Debian, docker.io oder docker-ce. [klick] Die Container laufen in Debian, und der Windows-Browser erreicht sie trotzdem unter localhost, WSL leitet weiter. [klick] Docker Desktop brauchen wir dafür nicht; ist es installiert, die WSL-Integration für Debian ausschalten. Die Einrichtung Schritt für Schritt steht auf der Tag-1-Seite im Skript und in tag-1-docker/00-wsl-debian.
-->

---
layout: tag
tag: 1
---

<!--
Überblick über Tag 1: wo wir hinwollen und welche Kapitel uns dahin bringen.
-->

---
layout: lektion
kapitel: 1 · Docker Architektur
---

---
kapitel: 1 · Docker Architektur
---

## Container sind Prozesse

<VmVsContainer style="margin-top: 12px" />

<!--
Erst nur die Hardware. [klick] Die VM: Hypervisor, darauf vollständige Gast-Betriebssysteme mit eigenem Kernel. [klick] Der Container: kein Hypervisor, ganz normale Prozesse, isoliert durch Namespaces (was sie sehen) und cgroups (was sie verbrauchen dürfen). [klick] Der entscheidende Unterschied: ein Kernel für alle. Deshalb starten Container in Millisekunden, deshalb isolieren sie aber auch schwächer.
-->

---
kapitel: 1 · Docker Architektur
---

## Drei Kernel-Bausteine machen den Container

<Diagramm style="margin-top: 12px">
<Box :x="444" :y="150" :w="168" :h="120" titel="Prozess" art="betont" />
<g v-click="1">
<Rahmen :x="0" :y="0" :w="372" :h="420" titel="Namespaces: was er sieht" />
<Box :x="24" :y="60" :w="324" :h="72" code="pid" unter="eigene Prozessliste" />
<Box :x="24" :y="144" :w="324" :h="72" code="net" unter="eigenes Netzwerk" />
<Box :x="24" :y="228" :w="324" :h="72" code="mnt" unter="eigene Mounts" />
<Box :x="24" :y="312" :w="324" :h="72" code="uts" unter="eigener Hostname" />
<Pfeil :x1="374" :y1="210" :x2="442" :y2="210" />
</g>
<g v-click="2">
<Rahmen :x="684" :y="0" :w="372" :h="420" titel="cgroups: was er verbrauchen darf" />
<Box :x="708" :y="60" :w="324" :h="96" titel="CPU" />
<Box :x="708" :y="168" :w="324" :h="96" titel="RAM" />
<Box :x="708" :y="276" :w="324" :h="96" titel="IO" />
<Pfeil :x1="682" :y1="210" :x2="614" :y2="210" />
</g>
<g v-click="3">
<Box :x="396" :y="336" :w="264" :h="84" titel="Image" unter="eigenes Wurzeldateisystem" />
<Pfeil :x1="528" :y1="334" :x2="528" :y2="272" />
</g>
</Diagramm>

<!--
In der Mitte ein ganz normaler Prozess. [klick] Namespaces bestimmen, was er sieht: eigene PIDs, eigenes Netzwerk, eigene Mounts, eigener Hostname. [klick] cgroups bestimmen, was er verbrauchen darf: CPU, RAM, IO. [klick] Und das Image liefert ihm sein eigenes Wurzeldateisystem. Mehr ist ein Container nicht.
-->

---
kapitel: 1 · Docker Architektur
---

## Was bei `docker run` passiert

<DockerRunKette style="margin-top: 36px" />

<!--
Der docker-Befehl ist nur ein Client. [klick] Er spricht per REST-API mit dem Daemon dockerd. [klick] containerd verwaltet die Images. [klick] Fehlt das Image lokal, lädt containerd es aus einer Registry. [klick] runc erzeugt den isolierten Prozess. [klick] Merksatz: am Ende der Kette steht kein Hypervisor, sondern ein Prozess.
-->

---
kapitel: 1 · Docker Architektur
---

## Image und Container

<ImageUndContainer style="margin-top: 12px" />

<!--
Das Image ist die Vorlage: Schichten, unveränderlich, auf jedem Rechner gleich. [klick] Ein docker run macht daraus einen laufenden Prozess mit eigener Schreibschicht. [klick] Und aus demselben Image beliebig viele weitere.
-->

---
layout: lektion
kapitel: 2 · Docker Installation
---

---
kapitel: 2 · Docker Installation
---

## Ein Client, viele Server

<Diagramm style="margin-top: 12px">
<Box :x="0" :y="96" :w="240" :h="120" code="docker" titel="Client" />
<g v-click="1">
<Pfeil :x1="242" :y1="156" :x2="694" :y2="60" bogen text="Unix Socket" :tx="0" :ty="-40" />
<Box :x="696" :y="0" :w="360" :h="120" code="dockerd" titel="dein Rechner" />
</g>
<g v-click="2">
<Pfeil :x1="242" :y1="156" :x2="694" :y2="210" bogen text="TCP" :tx="40" :ty="6" />
<Box :x="696" :y="150" :w="360" :h="120" code="dockerd" titel="Cloud-Server" />
</g>
<g v-click="3">
<Pfeil :x1="242" :y1="156" :x2="694" :y2="360" bogen text="SSH" :tx="40" :ty="60" />
<Box :x="696" :y="300" :w="360" :h="120" code="dockerd" titel="Kollegen-Rechner" />
</g>
<g v-click="4">
<Box :x="0" :y="300" :w="360" :h="120" code="docker context use" unter="wählt, mit welchem|Server der Client spricht" art="betont" />
</g>
</Diagramm>

<!--
Der Client ist nur die Fernbedienung. [klick] Lokal spricht er über einen Unix Socket mit dem eigenen dockerd. [klick] Er kann aber genauso einen Server in der Cloud ansprechen, über TCP. [klick] Oder über SSH. [klick] Welcher Server gemeint ist, steuert docker context.
-->

---
kapitel: 2 · Docker Installation
---

## Der Beweis: ein Container ist ein Prozess

<Diagramm style="margin-top: 12px">
<Rahmen :x="0" :y="0" :w="480" :h="420" titel="Sicht des Hosts" code="ps -ef" />
<Box :x="24" :y="60" :w="432" :h="64" titel="systemd" unter="PID 1" links />
<Box :x="24" :y="136" :w="432" :h="64" titel="dockerd" links />
<Box :x="24" :y="212" :w="432" :h="64" titel="containerd-shim" links />
<Box :x="24" :y="300" :w="432" :h="96" titel="nginx" unter="PID 4711" art="betont" links />
<g v-click="1">
<Rahmen :x="696" :y="180" :w="360" :h="240" titel="Sicht im Container" />
<Box :x="720" :y="300" :w="312" :h="96" titel="nginx" unter="PID 1" art="betont" links />
</g>
<g v-click="2">
<Pfeil :x1="458" :y1="348" :x2="718" :y2="348" beide text="derselbe Prozess" />
</g>
</Diagramm>

<!--
Auf dem Host listet ps den nginx-Prozess ganz normal, mit einer hohen PID. [klick] Im Container sieht derselbe Prozess sich selbst als PID 1, dank PID-Namespace. [klick] Es ist derselbe Prozess, nur aus zwei Blickwinkeln. Kein Gast-Betriebssystem weit und breit.
-->

---
layout: lektion
kapitel: 3 · Docker Container
---

---
kapitel: 3 · Docker Container
---

## Der Lebenszyklus eines Containers

<Diagramm h="420" style="margin-top: 24px">
<Box :x="0" :y="120" :w="168" :h="96" titel="Image" />
<g v-click="1">
<Pfeil :x1="170" :y1="168" :x2="220" :y2="168" />
<text x="195" y="100" text-anchor="middle" class="code">create</text>
<Box :x="222" :y="120" :w="168" :h="96" titel="Created" />
</g>
<g v-click="2">
<Pfeil :x1="392" :y1="168" :x2="442" :y2="168" />
<text x="417" y="100" text-anchor="middle" class="code">start</text>
<Box :x="444" :y="120" :w="168" :h="96" titel="Up" art="betont" />
</g>
<g v-click="3">
<Pfeil :x1="614" :y1="168" :x2="664" :y2="168" />
<text x="639" y="100" text-anchor="middle" class="code">stop</text>
<Box :x="666" :y="120" :w="168" :h="96" titel="Exited" unter="Dateisystem bleibt" />
<path d="M 750 218 C 750 300, 528 300, 528 222" class="pfeil" />
<polygon points="528,218 521,232 535,232" class="pfeil-spitze" />
<text x="639" y="320" text-anchor="middle" class="code">start</text>
</g>
<g v-click="4">
<Pfeil :x1="836" :y1="168" :x2="886" :y2="168" />
<text x="861" y="100" text-anchor="middle" class="code">rm</text>
<Box :x="888" :y="120" :w="168" :h="96" titel="weg" unter="samt Daten" art="warn" />
</g>
</Diagramm>

<!--
Aus einem Image entsteht ein Container. [klick] create legt ihn an, er läuft noch nicht. [klick] start macht daraus einen laufenden Prozess, Status Up. [klick] stop beendet den Prozess, aber der Container ist nicht weg: sein Dateisystem bleibt, start holt ihn zurück. [klick] Erst rm löscht ihn endgültig, mit allen Daten, die darin entstanden sind. Wie Daten das überleben: Kapitel Volumes.
-->

---
kapitel: 3 · Docker Container
---

## Ports veröffentlichen

<Diagramm style="margin-top: 12px">
<Box :x="0" :y="168" :w="216" :h="120" titel="Browser" unter="localhost:8080" />
<Rahmen :x="336" :y="0" :w="720" :h="456" titel="Host" />
<Rahmen :x="624" :y="96" :w="408" :h="288" titel="Container" voll />
<Box :x="672" :y="168" :w="312" :h="120" titel="nginx" unter="lauscht auf Port 80" />
<g v-click="1">
<Pfeil :x1="218" :y1="228" :x2="334" :y2="228" />
<circle cx="336" cy="228" r="10" class="box-betont" />
<text x="360" y="276" class="code">8080</text>
</g>
<g v-click="2">
<Pfeil :x1="348" :y1="228" :x2="670" :y2="228" />
<text x="528" y="420" text-anchor="middle" class="code">-p 8080:80</text>
</g>
</Diagramm>

<!--
nginx lauscht im Container auf Port 80, aber der Container hat sein eigenes Netzwerk: von außen kommt da niemand hin. [klick] Mit -p öffnet Docker einen Port auf dem Host. [klick] Und leitet alles, was dort ankommt, an den Container-Port weiter. Links steht immer der Host, rechts der Container.
-->

---
kapitel: 3 · Docker Container
---

## In den Container hinein mit `exec`

<Diagramm h="420" style="margin-top: 24px">
<Rahmen :x="240" :y="0" :w="576" :h="400" titel="Container" code="nginx" voll />
<Box :x="288" :y="72" :w="480" :h="120" titel="nginx" unter="PID 1, der Hauptprozess" />
<g v-click="1">
<Box :x="288" :y="240" :w="480" :h="120" titel="bash" unter="zweiter Prozess, gleiche Namespaces" art="betont" />
<Pfeil :x1="0" :y1="300" :x2="286" :y2="300" text="docker exec -it" mono :tx="-20" />
</g>
</Diagramm>

<!--
Im Container läuft genau ein Hauptprozess. [klick] docker exec startet einen zweiten Prozess im selben Container: gleiche Namespaces, gleiches Dateisystem. So schauen wir hinein. Endet der Hauptprozess, endet der Container, egal was exec gestartet hat.
-->

---
layout: lektion
kapitel: 4 · Docker Netzwerke
---

---
kapitel: 4 · Docker Netzwerke
---

## Container finden sich über Namen

<Diagramm style="margin-top: 12px">
<Rahmen :x="0" :y="0" :w="456" :h="456" titel="Default Bridge" />
<Box :x="24" :y="72" :w="408" :h="96" titel="Container A" unter="172.17.0.2" />
<Box :x="24" :y="288" :w="408" :h="96" titel="Container B" unter="172.17.0.3" />
<Pfeil :x1="228" :y1="170" :x2="228" :y2="286" text="nur per IP, ohne Namen" :tx="16" :ty="6" anker="start" />
<g v-click="1">
<Rahmen :x="528" :y="0" :w="528" :h="456" code="petclinic-net" />
<Box :x="552" :y="72" :w="480" :h="96" code="petclinic" unter="App" />
<Box :x="552" :y="288" :w="480" :h="96" code="petclinic-db" unter="Postgres" />
</g>
<g v-click="2">
<Pfeil :x1="792" :y1="170" :x2="792" :y2="286" text="petclinic-db:5432" mono :tx="16" :ty="6" anker="start" />
<text x="552" y="436" class="label-klein">eingebauter DNS: Containername = Hostname</text>
</g>
</Diagramm>

<!--
Im Default-Netzwerk bekommt jeder Container eine IP, aber keinen Namen. IPs sind flüchtig wie der Container. [klick] Ein eigenes Netzwerk mit docker network create. [klick] Dort hat Docker einen eingebauten DNS-Server: der Containername ist der Hostname. Petclinic findet die Datenbank unter petclinic-db. In Kubernetes übernimmt das später der Service.
-->

---
kapitel: 4 · Docker Netzwerke
---

## Warum nicht alles in einen Container?

<Diagramm style="margin-top: 12px">
<Box :x="0" :y="24" :w="216" :h="96" code="petclinic" unter="v1" />
<Box :x="0" :y="336" :w="216" :h="96" code="petclinic-db" />
<Pfeil :x1="108" :y1="122" :x2="108" :y2="334" />
<g v-click="1">
<Box :x="240" :y="24" :w="216" :h="96" code="petclinic" unter="v1" />
<Box :x="480" :y="24" :w="216" :h="96" code="petclinic" unter="v1" />
<Pfeil :x1="348" :y1="122" :x2="150" :y2="334" />
<Pfeil :x1="588" :y1="122" :x2="190" :y2="334" />
<text x="732" y="80" class="label">Skalierung</text>
<text x="732" y="108" class="label-klein">drei Apps, eine Datenbank</text>
</g>
<g v-click="2">
<Box :x="480" :y="24" :w="216" :h="96" code="petclinic" unter="v2" art="betont" />
<text x="732" y="200" class="label">Updates</text>
<text x="732" y="228" class="label-klein">neue App, Datenbank bleibt</text>
</g>
<g v-click="3">
<Rahmen :x="0" :y="336" :w="216" :h="96" />
<rect x="2" y="338" width="212" height="92" rx="8" fill="var(--bg-base)" />
<Rahmen :x="0" :y="336" :w="216" :h="96" />
<text x="108" y="380" text-anchor="middle" class="label">Datenbank-</text>
<text x="108" y="408" text-anchor="middle" class="label">Dienst</text>
<text x="732" y="380" class="label">Austauschbar</text>
<text x="732" y="408" class="label-klein">nur die URL ändert sich</text>
</g>
</Diagramm>

<!--
App und Datenbank getrennt. Drei Gründe, sichtbar gemacht: [klick] Skalierung: mehr Last heißt mehr Apps, nicht mehr Datenbanken. [klick] Updates: eine neue App-Version, ohne die Datenbank anzufassen. [klick] Austauschbarkeit: in Produktion vielleicht ein verwalteter Datenbank-Dienst, die App merkt nur eine andere URL. Und viertens das Modell: ein Container, ein Prozess. Kubernetes gießt das an Tag 2 in den Pod.
-->

---
layout: lektion
kapitel: 5 · Docker Image
---

---
kapitel: 5 · Docker Image
---

## Aus dem Dockerfile werden Schichten

<Diagramm style="margin-top: 12px">
<Rahmen :x="0" :y="0" :w="504" :h="456" titel="Dockerfile" voll />
<text x="24" y="96" class="code">FROM eclipse-temurin:17-jre</text>
<text v-click="1" x="24" y="192" class="code">WORKDIR /app</text>
<text v-click="2" x="24" y="288" class="code">COPY … app.jar</text>
<text v-click="3" x="24" y="384" class="code">CMD ["java", "-jar", …]</text>
<Box :x="600" :y="348" :w="456" :h="84" titel="Basis-Image: JRE" />
<Pfeil :x1="440" :y1="90" :x2="598" :y2="390" bogen />
<g v-click="1"><Box :x="600" :y="252" :w="456" :h="84" titel="Arbeitsverzeichnis" /></g>
<g v-click="2"><Box :x="600" :y="156" :w="456" :h="84" titel="app.jar" /></g>
<g v-click="3"><text x="828" y="132" text-anchor="middle" class="label-klein">CMD: nur Metadaten, kein Inhalt</text></g>
<g v-click="4">
<Rahmen :x="600" :y="12" :w="456" :h="84" />
<text x="828" y="62" text-anchor="middle" class="label-klein">Container: beschreibbare Schicht</text>
</g>
</Diagramm>

<!--
Jede Zeile im Dockerfile, die Dateien verändert, ergibt eine Schicht. Ganz unten das Basis-Image mit der Java-Laufzeit. [klick] WORKDIR. [klick] COPY bringt unsere App dazu. [klick] CMD legt nur den Startbefehl fest, das sind Metadaten. Alle Schichten sind unveränderlich und werden gecacht. [klick] Erst beim Start legt Docker eine dünne beschreibbare Schicht obendrauf, die mit dem Container stirbt.
-->

---
kapitel: 5 · Docker Image
---

## Multi-Stage Build

<Diagramm style="margin-top: 12px">
<Rahmen :x="0" :y="0" :w="408" :h="420" titel="Stage build" code="17-jdk" />
<Box :x="24" :y="60" :w="360" :h="72" titel="JDK und Maven" />
<Box :x="24" :y="144" :w="360" :h="72" titel="Quellcode" />
<g v-click="1">
<Box :x="24" :y="300" :w="360" :h="84" code="app.jar" unter="fertig gebaut" art="betont" />
<Pfeil :x1="204" :y1="218" :x2="204" :y2="298" />
</g>
<g v-click="2">
<Rahmen :x="648" :y="0" :w="408" :h="420" titel="Stage 2" code="petclinic:local" voll />
<Box :x="672" :y="300" :w="360" :h="84" titel="JRE" />
<Box :x="672" :y="204" :w="360" :h="84" code="app.jar" />
<Pfeil :x1="386" :y1="342" :x2="670" :y2="246" bogen text="COPY --from=build" mono :ty="-60" />
</g>
<g v-click="3">
<text x="204" y="450" text-anchor="middle" class="label-klein">wird verworfen</text>
<text x="852" y="450" text-anchor="middle" class="label-klein">das ist das Image: klein, ohne Compiler</text>
</g>
</Diagramm>

<!--
Die erste Stage hat alles zum Bauen: JDK, Maven, Quellcode. [klick] Heraus kommt eine fertige app.jar. [klick] Die zweite Stage startet frisch mit der schlanken Java-Laufzeit und kopiert nur die jar herüber. [klick] Die Build-Stage wird verworfen. Ins Image kommt kein Compiler und kein Quellcode: kleiner, schneller, weniger Angriffsfläche.
-->

---
kapitel: 5 · Docker Image
---

## Dein Image läuft überall

<Diagramm style="margin-top: 12px">
<text x="528" y="40" text-anchor="middle" class="code" style="font-size: 30px">localhost:5000/petclinic:local</text>
<g v-click="1">
<text x="381" y="84" text-anchor="middle" class="label-klein">Registry</text>
<text x="611" y="84" text-anchor="middle" class="label-klein">Name</text>
<text x="757" y="84" text-anchor="middle" class="label-klein">Tag</text>
</g>
<Box :x="0" :y="216" :w="264" :h="120" titel="dein Rechner" />
<g v-click="2">
<Pfeil :x1="266" :y1="276" :x2="394" :y2="276" text="push" mono />
<Box :x="396" :y="216" :w="264" :h="120" titel="Registry" />
</g>
<g v-click="3">
<Pfeil :x1="662" :y1="276" :x2="790" :y2="276" text="pull" mono />
<Box :x="792" :y="216" :w="264" :h="120" titel="fremder Rechner" unter="gleiches Ergebnis" art="betont" />
</g>
<g v-click="4">
<text x="528" y="420" text-anchor="middle" class="label-klein">offener OCI-Standard: jede Registry, jede Runtime</text>
</g>
</Diagramm>

<!--
Der volle Name eines Images. [klick] Vorne die Registry, dann der Name, dann der Tag. Ohne Registry ist Docker Hub gemeint, ohne Tag latest. [klick] push lädt das Image in die Registry. [klick] pull holt es auf einen fremden Rechner, und dort läuft es genau gleich. [klick] Das Format ist der offene OCI-Standard, kein Hersteller-Format.
-->

---
layout: lektion
kapitel: 6 · Docker Volumes
---

---
kapitel: 6 · Docker Volumes
---

## Daten, die den Container überleben

<Diagramm style="margin-top: 12px">
<g v-click-hide="1">
<Box :x="0" :y="48" :w="408" :h="144" code="petclinic-db" unter="Container 1" />
</g>
<g v-click="1">
<Box :x="0" :y="48" :w="408" :h="144" titel="gelöscht" unter="docker container rm" art="warn" />
</g>
<g v-click-hide="1">
<Pfeil :x1="204" :y1="194" :x2="380" :y2="310" text="/var/lib/postgresql/data" :tx="-60" :ty="10" anker="end" />
</g>
<Box :x="384" :y="312" :w="288" :h="120" code="petclinic-data" titel="Volume" art="betont" />
<g v-click="2">
<Box :x="648" :y="48" :w="408" :h="144" code="petclinic-db" unter="Container 2, gleiche Daten" />
<Pfeil :x1="852" :y1="194" :x2="676" :y2="310" />
</g>
</Diagramm>

<!--
Postgres schreibt seine Daten in ein Volume, nicht in die Container-Schicht. [klick] Wir löschen den Container. Das Volume hat einen eigenen Lebenszyklus und bleibt. [klick] Ein neuer Container bindet dasselbe Volume ein, und alle Owner sind wieder da. Dasselbe Konzept kommt an Tag 2 als Persistent Volume wieder.
-->

---
kapitel: 6 · Docker Volumes
---

## Volume oder Bind Mount?

<Diagramm style="margin-top: 12px">
<Box :x="0" :y="0" :w="504" :h="96" code="petclinic-db" />
<Box :x="552" :y="0" :w="504" :h="96" code="petclinic" unter="Entwicklung" />
<Rahmen :x="0" :y="168" :w="1056" :h="288" titel="Host" />
<g v-click="1">
<Box :x="24" :y="228" :w="456" :h="120" code="petclinic-data" unter="von Docker verwaltet" />
<Pfeil :x1="252" :y1="98" :x2="252" :y2="226" text="Volume" :tx="16" :ty="-24" anker="start" />
<text x="252" y="400" text-anchor="middle" class="label-klein">Daten, die der Anwendung gehören</text>
</g>
<g v-click="2">
<Box :x="576" :y="228" :w="456" :h="120" code="./src" unter="dein Ordner" />
<Pfeil :x1="804" :y1="98" :x2="804" :y2="226" text="Bind Mount" :tx="16" :ty="-24" anker="start" />
<text x="804" y="400" text-anchor="middle" class="label-klein">Dateien, die dir gehören</text>
</g>
</Diagramm>

<!--
Zwei Wege, Speicher in einen Container zu bringen. [klick] Volume: Docker verwaltet den Speicherort, ideal für Datenbanken. [klick] Bind Mount: ein Ordner deines Rechners erscheint im Container, ideal für Quellcode und Konfiguration während der Entwicklung, aber abhängig von der Verzeichnisstruktur des Hosts.
-->

---
layout: lektion
kapitel: 7 · Docker Compose
---

---
kapitel: 7 · Docker Compose
---

## Imperativ oder deklarativ

<Diagramm style="margin-top: 12px">
<Rahmen :x="0" :y="0" :w="504" :h="456" titel="Imperativ: das Wie" />
<Box :x="24" :y="60" :w="456" :h="96" code="network create" unter="erst das Netzwerk" links />
<Box :x="24" :y="180" :w="456" :h="96" code="run … petclinic-db" unter="dann die Datenbank" links />
<Box :x="24" :y="300" :w="456" :h="96" code="run … petclinic" unter="dann die App, zwölf Optionen" links />
<g v-click="1">
<Rahmen :x="552" :y="0" :w="504" :h="456" titel="Deklarativ: das Was" />
<Box :x="576" :y="60" :w="456" :h="132" code="compose.yaml" unter="Zielzustand: Services,|Volumes, Netzwerk" art="betont" />
</g>
<g v-click="2">
<Pfeil :x1="804" :y1="194" :x2="804" :y2="298" text="docker compose up" mono :tx="16" :ty="6" anker="start" />
<Box :x="576" :y="300" :w="456" :h="96" titel="Stack läuft" />
</g>
</Diagramm>

<!--
Bisher imperativ: wir geben Befehle in der richtigen Reihenfolge und beschreiben das Wie. [klick] Compose ist deklarativ: eine Datei beschreibt das Was, den Zielzustand. [klick] docker compose up stellt ihn her. Genau dieses Denkmodell braucht Kubernetes an Tag 2.
-->

---
kapitel: 7 · Docker Compose
---

## Der ganze Stack in einer Datei

<Diagramm style="margin-top: 12px">
<Box :x="0" :y="156" :w="240" :h="144" code="compose.yaml" />
<g v-click="1">
<Rahmen :x="336" :y="0" :w="720" :h="456" titel="eigenes Netzwerk pro Projekt" />
<Box :x="360" :y="72" :w="300" :h="96" code="petclinic" unter="Port 8080" />
<Box :x="732" :y="72" :w="300" :h="96" code="petclinic-db" unter="postgres:17" />
<Pfeil :x1="242" :y1="228" :x2="334" :y2="228" />
</g>
<g v-click="2">
<Pfeil :x1="662" :y1="120" :x2="730" :y2="120" />
<text x="696" y="200" text-anchor="middle" class="label-klein">Servicename = DNS-Name</text>
</g>
<g v-click="3">
<Box :x="732" :y="312" :w="300" :h="96" code="petclinic-data" unter="Volume" />
<Pfeil :x1="882" :y1="170" :x2="882" :y2="310" />
</g>
</Diagramm>

<!--
Eine Datei. [klick] Compose legt für das Projekt automatisch ein eigenes Netzwerk an und startet beide Services. [klick] Servicenamen sind DNS-Namen, genau wie im Netzwerke-Kapitel, nur ohne Handarbeit. [klick] Und das Volume für die Datenbank gleich mit. Grenze: ein Rechner. Für mehrere Rechner, Ausfallsicherheit und Skalierung kommt morgen Kubernetes.
-->

---
layout: lektion
kapitel: 8 · Docker Scout
---

---
kapitel: 8 · Docker Scout
---

## Was steckt in meinem Image?

<Diagramm style="margin-top: 12px">
<Box :x="0" :y="72" :w="312" :h="96" titel="app.jar" unter="Java-Bibliotheken" />
<Box :x="0" :y="180" :w="312" :h="96" titel="JRE" />
<Box :x="0" :y="288" :w="312" :h="96" titel="Basis-Image" unter="Betriebssystem-Pakete" />
<g v-click="1">
<Pfeil :x1="314" :y1="228" :x2="406" :y2="228" />
<Box :x="408" :y="96" :w="264" :h="264" titel="SBOM" unter="Stückliste:|jedes Paket|mit Version" />
</g>
<g v-click="2">
<Pfeil :x1="674" :y1="228" :x2="766" :y2="228" text="Abgleich" />
<Box :x="768" :y="96" :w="288" :h="264" titel="CVE-Datenbank" unter="bekannte|Schwachstellen" />
</g>
<g v-click="3">
<text x="528" y="440" text-anchor="middle" class="label-klein">Wahl und Aktualität des Basis-Images sind Sicherheitsarbeit</text>
</g>
</Diagramm>

<!--
Ein Image bündelt Betriebssystem-Pakete, die Java-Laufzeit und die Bibliotheken der App. [klick] Die SBOM ist die Stückliste: jedes Paket mit Version. Ohne sie weiß man nicht, was man ausliefert. [klick] Scout gleicht die Stückliste mit den bekannten Schwachstellen ab. [klick] Konsequenz: das Basis-Image auszuwählen und aktuell zu halten ist Sicherheitsarbeit.
-->

---
kapitel: 8 · Docker Scout
---

## CVSS und EPSS: was zuerst?

<Diagramm style="margin-top: 12px">
<Pfeil :x1="120" :y1="420" :x2="1040" :y2="420" />
<Pfeil :x1="120" :y1="420" :x2="120" :y2="8" />
<text x="1040" y="452" text-anchor="end" class="label-klein">CVSS: wie schlimm wäre es?</text>
<text x="136" y="28" class="label-klein">EPSS: wie wahrscheinlich passiert es?</text>
<g v-click="1">
<Box :x="672" :y="252" :w="336" :h="120" titel="kann warten" unter="CVSS 9, niemand nutzt es aus" />
</g>
<g v-click="2">
<Box :x="216" :y="60" :w="336" :h="120" titel="nicht warten" unter="CVSS 6, wird ausgenutzt" art="warn" />
</g>
<g v-click="3">
<Box :x="672" :y="60" :w="336" :h="120" titel="sofort" unter="schlimm und wahrscheinlich" art="warn" />
</g>
</Diagramm>

<!--
Zwei Achsen. CVSS bewertet den Schweregrad, statisch. EPSS schätzt datenbasiert, wie wahrscheinlich ein Angriff wirklich passiert. [klick] Ein CVSS-9er, den niemand ausnutzt, kann warten. [klick] Ein CVSS-6er mit hohem EPSS nicht. [klick] Oben rechts: sofort. Erst die Kombination ergibt eine Priorisierung.
-->

---
layout: tag
tag: 2
---

<!--
Überblick über Tag 2: wo wir hinwollen und welche Kapitel uns dahin bringen.
-->

---
layout: lektion
kapitel: 9 · Kubernetes Architektur
---

---
kapitel: 9 · Kubernetes Architektur
---

## Control Plane und Nodes

<Diagramm style="margin-top: 12px">
<Box :x="0" :y="180" :w="156" :h="96" code="kubectl" titel="Client" />
<Rahmen :x="204" :y="0" :w="384" :h="456" titel="Control Plane" />
<Box :x="228" :y="60" :w="336" :h="84" titel="API-Server" art="betont" />
<Pfeil :x1="158" :y1="228" :x2="226" :y2="102" bogen />
<g v-click="1">
<Box :x="228" :y="156" :w="336" :h="84" titel="etcd" unter="Datenbank des Clusters" />
<Box :x="228" :y="252" :w="336" :h="84" titel="Scheduler" unter="welcher Pod auf welchen Node" />
<Box :x="228" :y="348" :w="336" :h="84" titel="Controller Manager" unter="Soll und Ist angleichen" />
</g>
<g v-click="2">
<Rahmen :x="660" :y="0" :w="396" :h="216" titel="Node" />
<Box :x="684" :y="48" :w="168" :h="72" titel="kubelet" />
<Box :x="864" :y="48" :w="168" :h="72" code="containerd" />
<Box :x="684" :y="132" :w="348" :h="60" titel="Pods" />
<Rahmen :x="660" :y="240" :w="396" :h="216" titel="Node" />
<Box :x="684" :y="288" :w="168" :h="72" titel="kubelet" />
<Box :x="864" :y="288" :w="168" :h="72" code="containerd" />
<Box :x="684" :y="372" :w="348" :h="60" titel="Pods" />
</g>
<g v-click="3">
<Pfeil :x1="566" :y1="102" :x2="682" :y2="84" bogen />
<Pfeil :x1="566" :y1="102" :x2="682" :y2="324" bogen />
</g>
</Diagramm>

<!--
Alles läuft über den API-Server, auch kubectl spricht nur mit ihm. [klick] Hinter ihm: etcd speichert den gesamten Zustand, der Scheduler verteilt Pods auf Nodes, der Controller Manager gleicht Soll und Ist an. [klick] Auf jedem Node: das kubelet und eine Container-Runtime, containerd, die wir von Tag 1 kennen. [klick] Die kubelets holen sich ihre Aufträge beim API-Server ab. Niemand redet direkt mit einem Node.
-->

---
kapitel: 9 · Kubernetes Architektur
---

## Soll und Ist: der Regelkreis

<Diagramm style="margin-top: 12px">
<Box :x="0" :y="144" :w="288" :h="168" code="replicas: 3" titel="Soll" unter="was du beschreibst" />
<Rahmen :x="768" :y="0" :w="288" :h="456" titel="Ist" />
<Box :x="792" :y="60" :w="240" :h="96" titel="Pod" />
<g v-click-hide="1"><Box :x="792" :y="180" :w="240" :h="96" titel="Pod" /></g>
<g v-click="1"><Box :x="792" :y="180" :w="240" :h="96" titel="Pod" unter="abgestürzt" art="warn" /></g>
<Box :x="792" :y="300" :w="240" :h="96" titel="Pod" />
<g v-click="2">
<Box :x="396" :y="168" :w="264" :h="120" titel="Controller" unter="Soll 3, Ist 2" art="betont" />
<Pfeil :x1="290" :y1="228" :x2="394" :y2="228" />
<Pfeil :x1="766" :y1="228" :x2="662" :y2="228" />
</g>
<g v-click="3">
<Box :x="792" :y="180" :w="240" :h="96" titel="Pod" unter="neu" art="betont" />
<path d="M 528 290 C 528 420, 700 420, 790 380" class="pfeil" />
<text x="560" y="420" class="label-klein">handelt</text>
</g>
</Diagramm>

<!--
Kubernetes ist deklarativ, wie Compose. Du beschreibst den Sollzustand: drei Pods. [klick] Die Wirklichkeit weicht ab, ein Pod stirbt. [klick] Ein Controller vergleicht ständig Soll und Ist. [klick] Und handelt: ein neuer Pod. Diese Schleife läuft endlos, für jede Ressource. Das ist der Kern von Kubernetes.
-->

---
kapitel: 9 · Kubernetes Architektur
---

## Von der `compose.yaml` zu Kubernetes-Objekten

<Diagramm style="margin-top: 12px">
<text x="0" y="24" class="label-klein">Tag 1</text>
<text x="456" y="24" class="label-klein">Tag 2</text>
<g v-for="(z, i) in [['Container', 'Pod'], ['Container von Hand neu starten', 'Deployment'], ['Servicename im Netzwerk', 'Service'], ['environment:', 'ConfigMap, Secret'], ['benanntes Volume', 'PVC, StatefulSet'], ['ports: 8080:8080', 'Ingress']]" :key="i" v-click="i + 1">
<Box :x="0" :y="44 + i * 70" :w="408" :h="58" :titel="z[0]" links />
<Pfeil :x1="410" :y1="73 + i * 70" :x2="454" :y2="73 + i * 70" />
<Box :x="456" :y="44 + i * 70" :w="600" :h="58" :code="z[1]" links />
</g>
</Diagramm>

<!--
Die Bausteine von gestern finden sich alle wieder, nur feiner geschnitten. [klick für jede Zeile] Container wird Pod. Neustart von Hand wird Deployment. Der Servicename im Compose-Netzwerk wird Service. environment wird ConfigMap und Secret. Das Volume wird PVC und StatefulSet. Und der veröffentlichte Port wird Ingress. Jedes davon ist ein YAML-Dokument mit apiVersion, kind, metadata und spec.
-->

---
layout: lektion
kapitel: 10 · Installation k3s und kubectl
---

---
kapitel: 10 · Installation k3s und kubectl
---

## k3s: ein ganzer Cluster in einem Prozess

<Diagramm style="margin-top: 12px">
<Rahmen :x="0" :y="0" :w="1056" :h="456" code="k3s" voll />
<g v-click="1">
<text x="24" y="40" class="label-klein">Control Plane</text>
<Box :x="24" :y="60" :w="240" :h="84" titel="API-Server" />
<Box :x="288" :y="60" :w="240" :h="84" titel="Scheduler" />
<Box :x="552" :y="60" :w="240" :h="84" titel="Controller" />
<Box :x="816" :y="60" :w="216" :h="84" titel="SQLite" unter="statt etcd" />
</g>
<g v-click="2">
<text x="24" y="196" class="label-klein">Node</text>
<Box :x="24" :y="216" :w="240" :h="84" titel="kubelet" />
<Box :x="288" :y="216" :w="240" :h="84" code="containerd" />
</g>
<g v-click="3">
<text x="24" y="352" class="label-klein">gleich mit dabei, begegnet uns später wieder</text>
<Box :x="24" :y="372" :w="240" :h="60" titel="CoreDNS" />
<Box :x="288" :y="372" :w="240" :h="60" titel="Traefik" />
<Box :x="552" :y="372" :w="240" :h="60" titel="ServiceLB" />
<Box :x="816" :y="372" :w="216" :h="60" titel="local-path" />
</g>
</Diagramm>

<!--
k3s packt einen kompletten Kubernetes-Cluster in ein einziges Programm. [klick] Die Control Plane, statt etcd standardmäßig mit SQLite. [klick] Und gleich den Node dazu: kubelet und containerd. [klick] Dazu Extras, die wir heute noch brauchen: CoreDNS für die Namensauflösung, Traefik als Ingress Controller, ServiceLB für Services vom Typ LoadBalancer und local-path für Persistent Volumes. Echtes Kubernetes, zertifiziert, nur schlank.
-->

---
kapitel: 10 · Installation k3s und kubectl
---

## kubectl, Kontext und Namespace

<Diagramm style="margin-top: 12px">
<Box :x="0" :y="180" :w="168" :h="96" code="kubectl" />
<g v-click="1">
<Box :x="216" :y="144" :w="240" :h="168" code="~/.kube/config" unter="Adresse|Zertifikat|Namespace" />
<Pfeil :x1="170" :y1="228" :x2="214" :y2="228" />
</g>
<g v-click="2">
<Rahmen :x="504" :y="0" :w="552" :h="456" titel="Cluster" />
<Rahmen :x="528" :y="60" :w="240" :h="168" code="kube-system" />
<Rahmen :x="792" :y="60" :w="240" :h="168" code="default" />
<Pfeil :x1="458" :y1="228" :x2="502" :y2="228" />
</g>
<g v-click="3">
<Box :x="528" :y="252" :w="504" :h="180" code="petclinic" titel="unser Arbeitsbereich" art="betont" />
</g>
</Diagramm>

<!--
kubectl ist wieder nur ein Client. [klick] Wohin er spricht, steht in der kubeconfig: Adresse des API-Servers, Zertifikat, Standard-Namespace. Wie docker context an Tag 1. [klick] Ein Cluster ist in Namespaces aufgeteilt, kube-system gehört Kubernetes selbst. [klick] Wir legen uns einen eigenen Namespace petclinic an und machen ihn zum Standard.
-->

---
layout: lektion
kapitel: 11 · Pods
---

---
kapitel: 11 · Pods
---

## Der Pod: eine Hülle um Container

<Diagramm style="margin-top: 12px">
<Rahmen :x="96" :y="0" :w="624" :h="456" titel="Pod" code="10.42.0.12" voll />
<Box :x="144" :y="72" :w="528" :h="132" code="petclinic" titel="Container" />
<g v-click="1">
<Box :x="144" :y="264" :w="528" :h="132" titel="zweiter Container" unter="selten: Hilfsprozess, gleiche IP, localhost" />
</g>
<g v-click="2">
<text x="768" y="200" class="label">eine IP</text>
<text x="768" y="228" class="label-klein">pro Pod</text>
<text x="768" y="300" class="label">kurzlebig</text>
<text x="768" y="328" class="label-klein">ersetzt, nicht repariert</text>
</g>
</Diagramm>

<!--
Kubernetes startet nie einen nackten Container, sondern immer einen Pod drumherum. [klick] Ein Pod kann mehrere Container haben, die sich Netzwerk und IP teilen und sich über localhost erreichen. In der Praxis meistens: ein Container pro Pod. [klick] Der Pod hat eine IP, und er ist kurzlebig: stirbt er, kommt ein neuer mit neuer IP. Pods werden ersetzt, nicht repariert.
-->

---
kapitel: 11 · Pods
---

## Das eigene Image in den Cluster bringen

<Diagramm style="margin-top: 12px">
<Rahmen :x="0" :y="48" :w="408" :h="360" titel="Docker" />
<Box :x="24" :y="168" :w="360" :h="120" code="petclinic:local" titel="Image Store" />
<Rahmen :x="648" :y="48" :w="408" :h="360" titel="k3s" />
<Box :x="672" :y="168" :w="360" :h="120" code="containerd" titel="eigener Image Store" />
<g v-click="[1, 2]">
<text x="528" y="230" text-anchor="middle" class="warn">sieht nichts</text>
</g>
<g v-click="2">
<Pfeil :x1="386" :y1="228" :x2="670" :y2="228" text="save | ctr import" mono :ty="-60" />
<Box :x="672" :y="168" :w="360" :h="120" code="petclinic:local" titel="importiert" art="betont" />
</g>
</Diagramm>

<!--
Unser Image von Tag 1 liegt im Image Store von Docker. [klick] k3s hat aber sein eigenes containerd mit eigenem Image Store, es sieht unser Image nicht. [klick] Also exportieren wir es mit docker image save und importieren es mit k3s ctr images import. Im echten Betrieb macht das eine Registry.
-->

---
kapitel: 11 · Pods
---

## Wenn ein Pod abstürzt

<Diagramm h="420" style="margin-top: 24px">
<Box :x="0" :y="120" :w="144" :h="96" titel="Start" />
<g v-click="1">
<Box :x="168" :y="120" :w="144" :h="96" titel="Absturz" art="warn" />
<Pfeil :x1="146" :y1="168" :x2="166" :y2="168" />
</g>
<g v-click="2">
<Pfeil :x1="314" :y1="168" :x2="370" :y2="168" text="10 s" />
<Box :x="372" :y="120" :w="144" :h="96" titel="Start" />
<Box :x="540" :y="120" :w="144" :h="96" titel="Absturz" art="warn" />
<Pfeil :x1="518" :y1="168" :x2="538" :y2="168" />
</g>
<g v-click="3">
<Pfeil :x1="686" :y1="168" :x2="742" :y2="168" text="20 s" />
<Box :x="744" :y="120" :w="144" :h="96" titel="…" />
<Pfeil :x1="890" :y1="168" :x2="910" :y2="168" />
<text x="1056" y="160" text-anchor="end" class="label-klein">40 s, 80 s …</text>
<text x="1056" y="186" text-anchor="end" class="label-klein">bis 5 min</text>
</g>
<g v-click="4">
<Box :x="0" :y="288" :w="1056" :h="96" code="CrashLoopBackOff" unter="restartPolicy: Always startet neu, mit wachsender Wartezeit" />
</g>
</Diagramm>

<!--
Der Container im Pod startet. [klick] Und stürzt ab, zum Beispiel weil die Datenbank fehlt. [klick] Das kubelet startet ihn neu, nach 10 Sekunden. Wieder Absturz. [klick] Dann 20 Sekunden, 40, 80, bis maximal 5 Minuten. [klick] Dieser Zustand heißt CrashLoopBackOff. Kein Fehler von Kubernetes, sondern die Meldung: deine App startet nicht. Logs lesen!
-->

---
layout: lektion
kapitel: 12 · Deployments und ReplicaSets
---

---
kapitel: 12 · Deployments und ReplicaSets
---

## Selbstheilung

<Diagramm style="margin-top: 12px">
<Rahmen :x="0" :y="0" :w="1056" :h="456" titel="Deployment" code="petclinic" voll />
<Rahmen :x="24" :y="60" :w="1008" :h="372" titel="ReplicaSet" code="replicas: 3" />
<Box :x="48" :y="168" :w="300" :h="168" titel="Pod" />
<g v-click-hide="1"><Box :x="378" :y="168" :w="300" :h="168" titel="Pod" /></g>
<g v-click="1"><g v-click-hide="2"><Box :x="378" :y="168" :w="300" :h="168" titel="Pod" unter="gelöscht" art="warn" /></g></g>
<g v-click="2"><Box :x="378" :y="168" :w="300" :h="168" titel="Pod" unter="neu, neue IP" art="betont" /></g>
<Box :x="708" :y="168" :w="300" :h="168" titel="Pod" />
</Diagramm>

<!--
Das Deployment legt ein ReplicaSet an, das ReplicaSet hält genau drei Pods am Leben. [klick] Wir löschen einen Pod von Hand. [klick] Sekunden später ist ein neuer da, mit neuem Namen und neuer IP. Genau deshalb braucht es gleich den Service.
-->

---
kapitel: 12 · Deployments und ReplicaSets
---

## Rolling Update

<Diagramm style="margin-top: 12px">
<Rahmen :x="0" :y="0" :w="1056" :h="204" titel="ReplicaSet alt" code="v1" />
<Rahmen :x="0" :y="252" :w="1056" :h="204" titel="ReplicaSet neu" code="v2" />
<g v-click-hide="3"><Box :x="24" :y="60" :w="320" :h="120" titel="Pod v1" /></g>
<g v-click-hide="2"><Box :x="368" :y="60" :w="320" :h="120" titel="Pod v1" /></g>
<g v-click-hide="1"><Box :x="712" :y="60" :w="320" :h="120" titel="Pod v1" /></g>
<g v-click="1"><Box :x="712" :y="312" :w="320" :h="120" titel="Pod v2" art="betont" /></g>
<g v-click="2"><Box :x="368" :y="312" :w="320" :h="120" titel="Pod v2" art="betont" /></g>
<g v-click="3"><Box :x="24" :y="312" :w="320" :h="120" titel="Pod v2" art="betont" /></g>
</Diagramm>

<!--
Ein neues Image im Deployment: Kubernetes legt ein zweites ReplicaSet an. [klick] Ein neuer Pod kommt, erst wenn er bereit ist, geht ein alter. [klick] Schritt für Schritt. [klick] Bis alles auf v2 läuft, ohne Ausfall. Das alte ReplicaSet bleibt leer stehen: das ist der Weg zurück, kubectl rollout undo.
-->

---
layout: lektion
kapitel: 13 · Services
---

---
kapitel: 13 · Services
---

## Eine stabile Adresse für flüchtige Pods

<DeploymentUndService style="margin-top: 12px" />

<!--
Wir beschreiben nur den Sollzustand: ein Deployment mit drei Replicas. [klick] Das Deployment legt ein ReplicaSet an, das die Zahl der Pods hält. [klick] Drei Pods, jeder mit eigener IP, aber Pods sind flüchtig. [klick] Darum gibt es den Service: eine stabile Adresse und ein DNS-Name, die auf alle passenden Pods verteilen. Gefunden werden die Pods über ihre Labels, app: petclinic.
-->

---
kapitel: 13 · Services
---

## Von innen und von außen

<Diagramm style="margin-top: 12px">
<Box :x="0" :y="72" :w="168" :h="96" titel="Browser" />
<Rahmen :x="216" :y="0" :w="840" :h="456" titel="Cluster" />
<Box :x="264" :y="60" :w="264" :h="120" code="petclinic" titel="Service" />
<Box :x="744" :y="60" :w="264" :h="120" titel="Pods" unter="petclinic" />
<Pfeil :x1="530" :y1="120" :x2="742" :y2="120" />
<g v-click="1">
<Box :x="264" :y="300" :w="264" :h="120" code="petclinic-db" titel="Service" />
<Box :x="744" :y="300" :w="264" :h="120" titel="Pod" unter="Postgres" />
<Pfeil :x1="530" :y1="360" :x2="742" :y2="360" />
<Pfeil :x1="876" :y1="182" :x2="530" :y2="330" bogen gestrichelt />
<text x="396" y="446" text-anchor="middle" class="code">ClusterIP</text>
<text x="876" y="446" text-anchor="middle" class="label-klein">nur im Cluster, per DNS-Name</text>
</g>
<g v-click="2">
<Pfeil :x1="170" :y1="120" :x2="262" :y2="120" />
<text x="396" y="216" text-anchor="middle" class="code">LoadBalancer</text>
<text x="396" y="244" text-anchor="middle" class="label-klein">von außen, Port 8080</text>
</g>
</Diagramm>

<!--
Der Petclinic-Service verteilt auf die App-Pods. [klick] Die Datenbank bekommt ebenfalls einen Service, Typ ClusterIP: nur innerhalb des Clusters erreichbar, unter dem DNS-Namen petclinic-db. Genau der Name aus der Verbindungs-URL. [klick] Der App-Service bekommt den Typ LoadBalancer: in k3s macht ServiceLB ihn von außen auf Port 8080 erreichbar.
-->

---
layout: lektion
kapitel: 14 · ConfigMaps und Secrets
---

---
kapitel: 14 · ConfigMaps und Secrets
---

## Konfiguration raus aus dem Deployment

<Diagramm style="margin-top: 12px">
<Box :x="672" :y="132" :w="384" :h="192" code="petclinic" titel="Deployment" unter="Umgebungsvariablen" />
<g v-click="1">
<Box :x="0" :y="0" :w="456" :h="192" code="petclinic-config" titel="ConfigMap" unter="SPRING_PROFILES_ACTIVE|POSTGRES_URL, POSTGRES_USER" />
<Pfeil :x1="458" :y1="96" :x2="670" :y2="196" bogen />
</g>
<g v-click="2">
<Box :x="0" :y="264" :w="456" :h="192" code="petclinic-secret" titel="Secret" unter="password" />
<Pfeil :x1="458" :y1="360" :x2="670" :y2="260" bogen />
</g>
<g v-click="3">
<text x="864" y="380" text-anchor="middle" class="label-klein">gleiches Image, andere Umgebung:</text>
<text x="864" y="408" text-anchor="middle" class="label-klein">nur Konfiguration tauschen</text>
</g>
</Diagramm>

<!--
Bisher standen die Umgebungsvariablen direkt im Deployment. [klick] Einstellungen wandern in eine ConfigMap: Profil, URL, Benutzer. [klick] Das Passwort in ein Secret. [klick] Das Deployment verweist nur noch darauf. Gleiches Image, gleiches Deployment, andere Umgebung: nur die Konfiguration wird getauscht.
-->

---
kapitel: 14 · ConfigMaps und Secrets
---

## Ein Secret ist nicht verschlüsselt

<Diagramm h="420" style="margin-top: 24px">
<Box :x="0" :y="96" :w="408" :h="144" code="cGV0Y2xpbmlj" titel="im Secret" />
<g v-click="1">
<Pfeil :x1="410" :y1="168" :x2="646" :y2="168" text="base64 -d" mono />
<Box :x="648" :y="96" :w="408" :h="144" code="petclinic" titel="das Passwort" art="warn" />
</g>
<g v-click="2">
<text x="528" y="320" text-anchor="middle" class="label">base64 ist Kodierung, keine Verschlüsselung</text>
<text x="528" y="356" text-anchor="middle" class="label-klein">wer das Secret lesen darf, kennt das Passwort. Und im Git hat es nichts verloren.</text>
</g>
</Diagramm>

<!--
Im Secret steht das Passwort base64-kodiert. [klick] Ein Befehl, und es steht im Klartext da. [klick] base64 ist keine Verschlüsselung. Secrets schützt man über Zugriffsrechte, und im Git-Repository haben sie nichts verloren. Wie das sauber geht, zeigt Tag 3 mit External Secrets.
-->

---
layout: lektion
kapitel: 15 · Persistent Volumes und StatefulSets
---

---
kapitel: 15 · Persistent Volumes und StatefulSets
---

## Speicher anfordern statt mitbringen

<Diagramm style="margin-top: 12px">
<Box :x="0" :y="168" :w="192" :h="120" titel="Pod" />
<g v-click="1">
<Pfeil :x1="194" :y1="228" :x2="262" :y2="228" />
<Box :x="264" :y="168" :w="240" :h="120" titel="PVC" unter="ich brauche 1 Gi" />
</g>
<g v-click="2">
<Pfeil :x1="506" :y1="228" :x2="574" :y2="228" />
<Box :x="576" :y="168" :w="216" :h="120" code="local-path" titel="StorageClass" />
</g>
<g v-click="3">
<Pfeil :x1="794" :y1="228" :x2="862" :y2="228" />
<Box :x="864" :y="168" :w="192" :h="120" titel="PV" unter="Ordner auf|dem Node" art="betont" />
</g>
<g v-click="4">
<text x="528" y="400" text-anchor="middle" class="label-klein">Der Pod fragt nach Speicher, der Cluster entscheidet, woher er kommt.</text>
</g>
</Diagramm>

<!--
Der Pod soll Daten behalten. [klick] Er fordert per PersistentVolumeClaim Speicher an: ich brauche 1 Gigabyte. [klick] Die StorageClass weiß, wie man so etwas beschafft, in k3s ist das local-path. [klick] Sie legt ein PersistentVolume an, hier ein Ordner auf dem Node. In der Cloud wäre es eine Cloud-Disk, der Pod merkt keinen Unterschied. [klick] Trennung: Anwendung fragt, Cluster liefert. Das Volume von Tag 1, nur übersetzt.
-->

---
kapitel: 15 · Persistent Volumes und StatefulSets
---

## StatefulSet: stabile Namen, eigener Speicher

<Diagramm style="margin-top: 12px">
<Rahmen :x="0" :y="0" :w="456" :h="456" titel="Deployment" />
<Box :x="24" :y="72" :w="408" :h="96" code="petclinic-7d9f8-x2k4q" />
<Box :x="24" :y="192" :w="408" :h="96" code="petclinic-7d9f8-m81zt" />
<text x="228" y="340" text-anchor="middle" class="label-klein">zufällige Namen, austauschbar</text>
<g v-click="1">
<Rahmen :x="600" :y="0" :w="456" :h="456" titel="StatefulSet" code="petclinic-db" />
<Box :x="624" :y="72" :w="408" :h="96" code="petclinic-db-0" titel="Pod" art="betont" />
<Box :x="624" :y="288" :w="408" :h="96" code="data-petclinic-db-0" titel="eigener PVC" />
<Pfeil :x1="828" :y1="170" :x2="828" :y2="286" />
</g>
<g v-click="2">
<text x="828" y="430" text-anchor="middle" class="label-klein">neu gestartet: gleicher Name, gleiche Daten</text>
</g>
</Diagramm>

<!--
Pods eines Deployments sind austauschbar, mit zufälligen Namen. Für eine App gut, für eine Datenbank nicht. [klick] Ein StatefulSet gibt jedem Pod einen festen Namen, petclinic-db-0, und über volumeClaimTemplates einen eigenen PVC. [klick] Stirbt der Pod, kommt er mit demselben Namen zurück und hängt sich an denselben Speicher. Die Owner überleben.
-->

---
layout: lektion
kapitel: 16 · Probes und Ressourcen
---

---
kapitel: 16 · Probes und Ressourcen
---

## Drei Fragen an die Anwendung

<Diagramm style="margin-top: 12px">
<Box :x="0" :y="0" :w="336" :h="168" code="startupProbe" titel="Schon gestartet?" unter="bis zu 30 × 5 s Geduld" />
<g v-click="1">
<Box :x="360" :y="0" :w="336" :h="168" code="readinessProbe" titel="Bereit für Anfragen?" />
<Pfeil :x1="528" :y1="170" :x2="528" :y2="286" text="nein" :tx="16" :ty="6" anker="start" />
<Box :x="360" :y="288" :w="336" :h="120" titel="raus aus dem Service" unter="bekommt keinen Traffic" />
</g>
<g v-click="2">
<Box :x="720" :y="0" :w="336" :h="168" code="livenessProbe" titel="Lebst du noch?" />
<Pfeil :x1="888" :y1="170" :x2="888" :y2="286" text="nein" :tx="16" :ty="6" anker="start" />
<Box :x="720" :y="288" :w="336" :h="120" titel="Neustart" art="warn" />
</g>
<g v-click="3">
<text x="168" y="440" text-anchor="middle" class="label-klein">erst danach die anderen beiden</text>
</g>
</Diagramm>

<!--
Spring Boot braucht ein paar Sekunden zum Starten. Die startupProbe gibt ihm Zeit: bis zu 30 Versuche à 5 Sekunden. [klick] Die readinessProbe fragt: bereit für Anfragen? Wenn nein, nimmt der Service den Pod aus der Verteilung, er wird aber nicht neu gestartet. [klick] Die livenessProbe fragt: lebst du noch? Wenn nein, Neustart. [klick] Beide laufen erst, wenn die startupProbe erfolgreich war. Petclinic liefert die Antworten über die Actuator-Endpunkte.
-->

---
kapitel: 16 · Probes und Ressourcen
---

## Requests und Limits

<Diagramm style="margin-top: 12px">
<text x="0" y="40" class="label-klein">Speicher eines Petclinic-Pods</text>
<rect x="0" y="72" width="1056" height="96" rx="8" class="box" />
<g v-click="1">
<rect x="0" y="72" width="528" height="96" rx="8" class="box-betont" />
<text x="264" y="128" text-anchor="middle" class="code">requests: 512Mi</text>
<text x="264" y="230" text-anchor="middle" class="label">garantiert</text>
<text x="264" y="260" text-anchor="middle" class="label-klein">danach plant der Scheduler</text>
</g>
<g v-click="2">
<line x1="792" y1="48" x2="792" y2="192" stroke="var(--accent-amber)" stroke-width="3" />
<text x="660" y="128" text-anchor="middle" class="code">limits: 768Mi</text>
<text x="792" y="230" text-anchor="middle" class="label">harte Grenze</text>
<text x="792" y="260" text-anchor="middle" class="label-klein">darüber: OOMKilled</text>
</g>
<g v-click="3">
<text x="0" y="380" class="label">CPU: 250m angefordert, kein Limit</text>
<text x="0" y="412" class="label-klein">zu wenig CPU macht langsam, zu wenig Speicher macht tot</text>
</g>
</Diagramm>

<!--
Wie viel Speicher bekommt ein Pod? [klick] requests: das ist garantiert, und danach entscheidet der Scheduler, auf welchen Node der Pod passt. [klick] limits: die harte Grenze. Wer darüber geht, wird vom Kernel beendet, OOMKilled. Die cgroups von Tag 1 bei der Arbeit. [klick] Bei CPU fordern wir eine Viertel-CPU an und setzen bewusst kein Limit: zu wenig CPU drosselt nur, zu wenig Speicher tötet.
-->

---
layout: lektion
kapitel: 17 · Ingress
---

---
kapitel: 17 · Ingress
---

## Ein Eingang mit Hostnamen

<Diagramm style="margin-top: 12px">
<Box :x="0" :y="168" :w="192" :h="120" titel="Browser" unter="petclinic.localhost" />
<Rahmen :x="240" :y="0" :w="816" :h="456" titel="Cluster" />
<g v-click="1">
<Box :x="264" :y="168" :w="216" :h="120" titel="Traefik" unter="Ingress Controller" />
<Pfeil :x1="194" :y1="228" :x2="262" :y2="228" />
</g>
<g v-click="2">
<Box :x="264" :y="336" :w="216" :h="96" code="petclinic" titel="Ingress" unter="Regel" art="betont" />
<Pfeil :x1="372" :y1="334" :x2="372" :y2="290" gestrichelt />
</g>
<g v-click="3">
<Box :x="552" :y="168" :w="216" :h="120" code="petclinic" titel="Service" />
<Pfeil :x1="482" :y1="228" :x2="550" :y2="228" />
<Box :x="840" :y="168" :w="192" :h="120" titel="Pods" />
<Pfeil :x1="770" :y1="228" :x2="838" :y2="228" />
</g>
</Diagramm>

<!--
Bisher hatte jede App ihren eigenen LoadBalancer-Port. [klick] Mit Ingress gibt es einen Eingang für alle: Traefik, in k3s schon eingebaut. [klick] Die Ingress-Ressource ist nur eine Regel: Anfragen für petclinic.localhost gehen an den Service petclinic. [klick] Und der verteilt wie gehabt auf die Pods.
-->

---
kapitel: 17 · Ingress
---

## Zwei Anwendungen, ein Eingang

<Diagramm style="margin-top: 12px">
<Box :x="0" :y="72" :w="264" :h="96" code="petclinic.localhost" />
<Box :x="384" :y="168" :w="264" :h="120" titel="Traefik" art="betont" />
<Box :x="768" :y="72" :w="288" :h="96" code="petclinic" titel="Service" />
<Pfeil :x1="266" :y1="120" :x2="382" :y2="210" bogen />
<Pfeil :x1="650" :y1="210" :x2="766" :y2="120" bogen />
<g v-click="1">
<Box :x="0" :y="288" :w="264" :h="96" code="webserver.localhost" />
<Box :x="768" :y="288" :w="288" :h="96" code="webserver" titel="Service" />
<Pfeil :x1="266" :y1="336" :x2="382" :y2="246" bogen />
<Pfeil :x1="650" :y1="246" :x2="766" :y2="336" bogen />
</g>
<g v-click="2">
<text x="516" y="440" text-anchor="middle" class="label-klein">Traefik entscheidet am Host-Header</text>
</g>
</Diagramm>

<!--
Petclinic läuft hinter Traefik. [klick] Eine zweite Anwendung, ein nginx-Webserver, bekommt einfach eine zweite Regel mit eigenem Hostnamen. [klick] Traefik schaut auf den Host-Header jeder Anfrage und leitet weiter. Ein Eingang, beliebig viele Anwendungen.
-->

---
kapitel: 17 · Ingress
---

## Das Ziel von Tag 2: der Stack aus sieben Dateien

<Diagramm style="margin-top: 12px">
<Box :x="0" :y="168" :w="168" :h="120" code="Ingress" />
<Box :x="216" :y="168" :w="168" :h="120" code="Service" unter="petclinic" />
<Box :x="432" :y="168" :w="192" :h="120" code="Deployment" unter="petclinic" art="betont" />
<Pfeil :x1="170" :y1="228" :x2="214" :y2="228" />
<Pfeil :x1="386" :y1="228" :x2="430" :y2="228" />
<g v-click="1">
<Box :x="432" :y="0" :w="192" :h="96" code="ConfigMap" />
<Box :x="432" :y="360" :w="192" :h="96" code="Secret" />
<Pfeil :x1="528" :y1="98" :x2="528" :y2="166" />
<Pfeil :x1="528" :y1="358" :x2="528" :y2="290" />
</g>
<g v-click="2">
<Box :x="672" :y="168" :w="168" :h="120" code="Service" unter="petclinic-db" />
<Box :x="888" :y="168" :w="168" :h="120" code="StatefulSet" unter="mit PVC" />
<Pfeil :x1="626" :y1="228" :x2="670" :y2="228" />
<Pfeil :x1="842" :y1="228" :x2="886" :y2="228" />
</g>
<g v-click="3">
<text x="864" y="380" text-anchor="middle" class="code">kubectl apply -f</text>
<text x="864" y="410" text-anchor="middle" class="label-klein">ein Befehl, der ganze Stack</text>
</g>
</Diagramm>

<!--
Der ganze Weg einer Anfrage: Ingress, Service, Deployment. [klick] Die Konfiguration aus ConfigMap und Secret. [klick] Und die Datenbank: eigener Service, StatefulSet mit persistentem Speicher. [klick] Sieben Dateien, ein kubectl apply. Das ist der Compose-Stack von gestern, jetzt im Cluster. Morgen machen wir ihn betreibbar.
-->

---
layout: tag
tag: 3
---

<!--
Überblick über Tag 3: wo wir hinwollen und welche Kapitel uns dahin bringen.
-->

---
layout: lektion
kapitel: 18 · Helm
---

---
kapitel: 18 · Helm
---

## Ein Chart: Vorlagen plus Werte

<Diagramm style="margin-top: 12px">
<Box :x="0" :y="24" :w="312" :h="144" code="templates/" titel="Manifeste" unter="mit Platzhaltern" />
<g v-click="1">
<Box :x="0" :y="264" :w="312" :h="144" code="values.yaml" titel="Werte" unter="Standard, mit --set änderbar" />
</g>
<g v-click="2">
<Box :x="408" :y="144" :w="264" :h="144" code="helm install" titel="setzt ein" art="betont" />
<Pfeil :x1="314" :y1="96" :x2="406" :y2="190" bogen />
<Pfeil :x1="314" :y1="336" :x2="406" :y2="242" bogen />
</g>
<g v-click="3">
<Box :x="768" :y="24" :w="288" :h="144" titel="API-Server" unter="fertige Manifeste" />
<Pfeil :x1="674" :y1="190" :x2="766" :y2="96" bogen />
</g>
<g v-click="4">
<Box :x="768" :y="264" :w="288" :h="144" titel="Release" unter="Revision 1, 2, 3 …" />
<Pfeil :x1="674" :y1="242" :x2="766" :y2="336" bogen />
</g>
</Diagramm>

<!--
Helm ist der Paketmanager für Kubernetes, wie apt für Debian. Ein Chart enthält die Manifeste als Vorlagen mit Platzhaltern. [klick] Dazu die values.yaml mit den Stellschrauben und ihren Standardwerten. [klick] helm install setzt die Werte in die Vorlagen ein. [klick] Heraus kommen ganz normale Manifeste für den API-Server. [klick] Und Helm merkt sich jede Installation als nummerierte Revision eines Release.
-->

---
kapitel: 18 · Helm
---

## Ändern und zurückrollen

<Diagramm h="420" style="margin-top: 24px">
<Box :x="0" :y="96" :w="312" :h="144" code="replicaCount: 3" titel="Revision 1" unter="helm install" />
<g v-click="1">
<Pfeil :x1="314" :y1="168" :x2="370" :y2="168" />
<Box :x="372" :y="96" :w="312" :h="144" code="replicaCount: 2" titel="Revision 2" unter="helm upgrade --set" />
</g>
<g v-click="2">
<Pfeil :x1="686" :y1="168" :x2="742" :y2="168" />
<Box :x="744" :y="96" :w="312" :h="144" code="replicaCount: 3" titel="Revision 3" unter="helm rollback petclinic 1" art="betont" />
</g>
<g v-click="3">
<text x="528" y="330" text-anchor="middle" class="label">Ein Rollback ist eine neue Revision</text>
<text x="528" y="362" text-anchor="middle" class="label-klein">die Historie geht nur vorwärts, helm history zeigt alles</text>
</g>
</Diagramm>

<!--
Revision 1: der Chart mit Standardwerten. [klick] Ein Upgrade mit anderem Wert: Revision 2. [klick] Rollback auf Revision 1 erzeugt Revision 3 mit dem alten Inhalt. [klick] Die Historie geht nur vorwärts. Und derselbe Chart lässt sich mehrfach installieren, als petclinic und petclinic-test.
-->

---
layout: lektion
kapitel: 19 · GitOps mit Flux
---

---
kapitel: 19 · GitOps mit Flux
---

## Gezogen statt geschoben

<Diagramm style="margin-top: 12px">
<Rahmen :x="0" :y="0" :w="504" :h="456" titel="geschoben" />
<Box :x="24" :y="60" :w="456" :h="96" titel="Laptop oder Pipeline" unter="braucht Admin-Zugang" art="warn" />
<Box :x="24" :y="312" :w="456" :h="96" titel="Cluster" />
<Pfeil :x1="252" :y1="158" :x2="252" :y2="310" text="kubectl apply" mono :tx="16" :ty="6" anker="start" />
<g v-click="1">
<Rahmen :x="552" :y="0" :w="504" :h="456" titel="gezogen" />
<Box :x="576" :y="60" :w="456" :h="96" titel="Git-Repository" unter="Zielzustand, versioniert" />
<Box :x="576" :y="312" :w="456" :h="96" titel="Cluster mit Flux" unter="braucht nur Lesezugriff" art="betont" />
<Pfeil :x1="804" :y1="310" :x2="804" :y2="158" text="holt jede Minute" :tx="-16" :ty="6" anker="end" />
</g>
<g v-click="2">
<Pfeil :x1="1044" :y1="158" :x2="1044" :y2="310" gestrichelt />
<text x="1030" y="250" text-anchor="end" class="label-klein">gleicht ständig ab</text>
</g>
</Diagramm>

<!--
Bisher schieben wir: ein Laptop oder eine Pipeline ruft kubectl apply auf und braucht dafür Admin-Zugang zum Cluster. [klick] GitOps dreht das um: der Zielzustand steht in Git, Flux im Cluster holt ihn sich selbst. Der Cluster braucht nur Lesezugriff auf das Repository. [klick] Und Flux gleicht ständig ab: der Regelkreis aus dem Architektur-Kapitel, eine Ebene höher.
-->

---
kapitel: 19 · GitOps mit Flux
---

## Von `git push` zum laufenden Stack

<Diagramm style="margin-top: 12px">
<Box :x="0" :y="24" :w="216" :h="96" code="git push" />
<Box :x="0" :y="180" :w="216" :h="120" titel="GitHub" unter="petclinic-gitops" />
<Pfeil :x1="108" :y1="122" :x2="108" :y2="178" />
<Rahmen :x="288" :y="0" :w="768" :h="456" titel="Cluster" />
<g v-click="1">
<Box :x="312" :y="180" :w="216" :h="120" code="GitRepository" unter="source-controller" />
<Pfeil :x1="310" :y1="240" :x2="218" :y2="240" text="holt" :ty="-12" />
</g>
<g v-click="2">
<Box :x="576" :y="48" :w="216" :h="120" code="Kustomization" unter="clusters/k3s" />
<Pfeil :x1="530" :y1="240" :x2="574" :y2="108" bogen />
<Box :x="576" :y="288" :w="216" :h="120" code="HelmRelease" unter="petclinic" />
<Pfeil :x1="684" :y1="170" :x2="684" :y2="286" text="legt an" :tx="12" :ty="6" anker="start" />
</g>
<g v-click="3">
<Box :x="840" :y="288" :w="192" :h="120" titel="Petclinic" unter="der ganze Stack" art="betont" />
<Pfeil :x1="794" :y1="348" :x2="838" :y2="348" />
<text x="936" y="270" text-anchor="middle" class="label-klein">helm-controller</text>
</g>
</Diagramm>

<!--
Wir ändern etwas und pushen ins Repository. [klick] Der source-controller holt das Repository jede Minute. [klick] Der kustomize-controller wendet das Verzeichnis clusters/k3s an, dort liegt ein HelmRelease für die Petclinic. [klick] Der helm-controller installiert den Chart. Helm tippt niemand mehr, und jede Änderung ist ein Commit mit Autor und Begründung.
-->

---
kapitel: 19 · GitOps mit Flux
---

## Änderungen von Hand halten nicht

<Diagramm h="420" style="margin-top: 24px">
<Box :x="0" :y="96" :w="312" :h="144" code="replicaCount: 2" titel="in Git" />
<Box :x="372" :y="96" :w="312" :h="144" titel="Cluster" unter="2 Pods" />
<Pfeil :x1="314" :y1="168" :x2="370" :y2="168" />
<g v-click="1">
<Box :x="372" :y="96" :w="312" :h="144" code="--replicas=5" titel="Cluster" unter="kubectl scale, von Hand" art="warn" />
</g>
<g v-click="2">
<Pfeil :x1="686" :y1="168" :x2="742" :y2="168" />
<Box :x="744" :y="96" :w="312" :h="144" titel="Cluster" unter="wieder 2 Pods" art="betont" />
<text x="900" y="290" text-anchor="middle" class="label-klein">Flux erkennt die Abweichung</text>
<text x="900" y="318" text-anchor="middle" class="label-klein">und stellt Git wieder her</text>
</g>
<g v-click="3">
<text x="0" y="380" class="label">Wer etwas ändern will, ändert Git.</text>
</g>
</Diagramm>

<!--
In Git stehen zwei Replicas, im Cluster laufen zwei Pods. [klick] Jemand skaliert von Hand auf fünf. [klick] Flux erkennt die Abweichung, das HelmRelease hat Drift-Erkennung eingeschaltet, und stellt den Stand aus Git wieder her. [klick] Die Konsequenz: wer etwas ändern will, ändert Git. Alles andere ist morgen wieder weg.
-->

---
layout: lektion
kapitel: 20 · cert-manager
---

---
kapitel: 20 · cert-manager
---

## Zertifikate ohne Handarbeit

<Diagramm style="margin-top: 12px">
<Box :x="0" :y="0" :w="240" :h="96" code="selfsigned" titel="ClusterIssuer" />
<g v-click="1">
<Box :x="0" :y="180" :w="240" :h="96" code="kurs-ca" titel="eigene CA" />
<Pfeil :x1="120" :y1="98" :x2="120" :y2="178" text="stellt aus" :tx="12" :ty="6" anker="start" />
<Box :x="0" :y="360" :w="240" :h="96" code="kurs-ca" titel="ClusterIssuer" />
<Pfeil :x1="120" :y1="278" :x2="120" :y2="358" />
</g>
<g v-click="2">
<Box :x="384" :y="0" :w="288" :h="120" code="petclinic" titel="Ingress" unter="Annotation + tls" />
<Box :x="384" :y="252" :w="288" :h="120" code="petclinic-tls" titel="Certificate" art="betont" />
<Pfeil :x1="528" :y1="122" :x2="528" :y2="250" text="cert-manager legt an" :tx="12" :ty="6" anker="start" />
<Pfeil :x1="242" :y1="408" :x2="382" :y2="312" bogen text="unterschreibt" :tx="30" :ty="50" />
</g>
<g v-click="3">
<Box :x="816" :y="252" :w="240" :h="120" titel="Traefik" unter="HTTPS auf 443" />
<Pfeil :x1="674" :y1="312" :x2="814" :y2="312" text="Secret" />
<text x="1056" y="420" text-anchor="end" class="label-klein">erneuert rechtzeitig, automatisch</text>
</g>
</Diagramm>

<!--
Let's Encrypt braucht einen öffentlichen Hostnamen, petclinic.localhost ist keiner. Also bauen wir eine eigene CA, wie viele Unternehmen intern. Ein selbstsignierender Issuer startet die Kette. [klick] Er stellt das CA-Zertifikat kurs-ca aus, daraus wird ein zweiter Issuer. [klick] Am Ingress reicht eine Annotation: cert-manager legt das Certificate selbst an, unterschrieben von unserer CA. [klick] Das Ergebnis liegt als Secret bereit, Traefik liefert damit HTTPS aus. Und cert-manager erneuert es, bevor es abläuft.
-->

---
kapitel: 20 · cert-manager
---

## Wem vertraut der Browser?

<Diagramm h="420" style="margin-top: 24px">
<Box :x="0" :y="96" :w="288" :h="144" code="petclinic.localhost" titel="Zertifikat" />
<Box :x="384" :y="96" :w="288" :h="144" code="kurs-ca" titel="unterschrieben von" />
<Pfeil :x1="290" :y1="168" :x2="382" :y2="168" />
<g v-click="1">
<Box :x="768" :y="96" :w="288" :h="144" titel="Browser" unter="kennt kurs-ca nicht:|Warnung" art="warn" />
<Pfeil :x1="674" :y1="168" :x2="766" :y2="168" gestrichelt />
</g>
<g v-click="2">
<Box :x="768" :y="96" :w="288" :h="144" titel="Browser" unter="CA importiert:|vertraut" art="betont" />
<text x="912" y="300" text-anchor="middle" class="code">--cacert kurs-ca.crt</text>
</g>
<g v-click="3">
<text x="0" y="380" class="label-klein">Öffentliche Zertifikate: 90 Tage, bald nur noch 47. Von Hand ist das der sichere Weg zum Ausfall.</text>
</g>
</Diagramm>

<!--
Ein Zertifikat ist nur so gut wie die CA, die es unterschreibt. [klick] Unsere Kurs-CA kennt kein Browser, also kommt eine Warnung, und curl scheitert ohne -k. [klick] Importiert man das öffentliche CA-Zertifikat, vertraut der Client. Genau so funktioniert jede interne PKI. [klick] Warum Automatik: öffentliche Zertifikate laufen nach 90 Tagen ab, die erlaubte Laufzeit sinkt auf 47 Tage.
-->

---
layout: lektion
kapitel: 21 · External Secrets
---

---
kapitel: 21 · External Secrets
---

## Das Passwort kommt aus OpenBao

<Diagramm style="margin-top: 12px">
<Box :x="0" :y="168" :w="216" :h="120" code="secret/petclinic" titel="OpenBao" />
<g v-click="1">
<Box :x="288" :y="0" :w="264" :h="96" code="SecretStore" unter="wo und wie anmelden" />
<Box :x="288" :y="360" :w="264" :h="96" code="ExternalSecret" unter="welcher Wert wohin" />
<Box :x="288" :y="168" :w="264" :h="120" titel="External Secrets" unter="Operator" art="betont" />
<Pfeil :x1="218" :y1="228" :x2="286" :y2="228" text="liest" />
<Pfeil :x1="420" :y1="98" :x2="420" :y2="166" />
<Pfeil :x1="420" :y1="358" :x2="420" :y2="290" />
</g>
<g v-click="2">
<Box :x="624" :y="168" :w="216" :h="120" code="petclinic-secret" titel="Secret" unter="jede Minute|abgeglichen" />
<Pfeil :x1="554" :y1="228" :x2="622" :y2="228" />
</g>
<g v-click="3">
<Box :x="912" :y="168" :w="144" :h="120" titel="Petclinic" unter="merkt nichts" />
<Pfeil :x1="842" :y1="228" :x2="910" :y2="228" />
</g>
</Diagramm>

<!--
Das Passwort liegt in OpenBao, dem offenen Fork von Vault. [klick] Der External Secrets Operator liest es: der SecretStore sagt, wo der Speicher ist und wie er sich anmeldet, das ExternalSecret, welcher Wert in welches Secret gehört. [klick] Heraus kommt ein ganz normales Kubernetes-Secret, jede Minute abgeglichen. [klick] Die Petclinic merkt vom Umbau nichts. Wechselt der Speicher, etwa zu Azure Key Vault, ändert sich nur der SecretStore.
-->

---
kapitel: 21 · External Secrets
---

## Was in Git steht, vorher und nachher

<Diagramm style="margin-top: 12px">
<Rahmen :x="0" :y="0" :w="504" :h="456" titel="vorher" code="petclinic-gitops" />
<Box :x="24" :y="72" :w="456" :h="120" code="petclinic-secret.yaml" unter="password: cGV0Y2xpbmlj" art="warn" />
<text x="252" y="260" text-anchor="middle" class="label-klein">in jedem Klon, in der ganzen Historie</text>
<g v-click="1">
<Rahmen :x="552" :y="0" :w="504" :h="456" titel="nachher" code="petclinic-gitops" />
<Box :x="576" :y="72" :w="456" :h="120" code="petclinic-externalsecret.yaml" unter="nur ein Verweis auf secret/petclinic" art="betont" />
</g>
<g v-click="2">
<text x="804" y="260" text-anchor="middle" class="label-klein">das Passwort lebt nur in OpenBao</text>
<text x="528" y="400" text-anchor="middle" class="label">Wer Passwörter verwaltet, braucht kein Repository.</text>
</g>
</Diagramm>

<!--
Vorher stand das Passwort, Base64-kodiert, in einer Datei im GitOps-Repository: in jedem Klon und für immer in der Historie. [klick] Nachher steht dort nur ein Verweis. [klick] Das Passwort selbst lebt nur in OpenBao. Das trennt Verantwortung, und Rotation geht ohne Commit. Aber Achtung: was einmal in der Git-Historie war, ist nicht weg, das zeigt Aufgabe 21.2.
-->

---
layout: lektion
kapitel: 22 · Infrastruktur als Code mit OpenTofu
---

---
kapitel: 22 · Infrastruktur als Code mit OpenTofu
---

## plan, dann apply

<Diagramm style="margin-top: 12px">
<Box :x="0" :y="168" :w="216" :h="120" code="main.tf" titel="Code" />
<g v-click="1">
<Box :x="0" :y="360" :w="216" :h="96" code="tfstate" titel="State" />
<Box :x="0" :y="0" :w="216" :h="96" titel="Wirklichkeit" unter="Cluster" />
<Box :x="336" :y="168" :w="264" :h="120" code="tofu plan" titel="vergleicht" unter="ändert nichts" />
<Pfeil :x1="218" :y1="228" :x2="334" :y2="228" />
<Pfeil :x1="218" :y1="48" :x2="334" :y2="200" bogen />
<Pfeil :x1="218" :y1="408" :x2="334" :y2="256" bogen />
</g>
<g v-click="2">
<Box :x="720" :y="168" :w="336" :h="120" code="tofu apply" titel="führt den Plan aus" art="betont" />
<Pfeil :x1="602" :y1="228" :x2="718" :y2="228" />
</g>
<g v-click="3">
<text x="888" y="360" text-anchor="middle" class="label-klein">Namespace, ConfigMap,</text>
<text x="888" y="388" text-anchor="middle" class="label-klein">Helm-Release, Ingress</text>
<text x="888" y="436" text-anchor="middle" class="code">tofu destroy</text>
</g>
</Diagramm>

<!--
Infrastruktur als Code: die Umgebung steht als Text im Repository. [klick] tofu plan vergleicht drei Dinge: den Code, den State, in dem OpenTofu sich merkt, was es angelegt hat, und die Wirklichkeit im Cluster. Plan ändert nichts. [klick] tofu apply führt genau diesen Plan aus. [klick] In der Demo: ein Namespace, eine ConfigMap, ein Helm-Release und ein Ingress. Und tofu destroy baut alles wieder ab.
-->

---
kapitel: 22 · Infrastruktur als Code mit OpenTofu
---

## Wer macht was?

<Diagramm style="margin-top: 12px">
<Rahmen :x="0" :y="0" :w="1056" :h="204" titel="OpenTofu baut die Plattform" code="tofu apply" />
<Box :x="24" :y="72" :w="240" :h="96" titel="Server" />
<Box :x="280" :y="72" :w="240" :h="96" titel="Cluster" />
<Box :x="536" :y="72" :w="496" :h="96" titel="Grundausstattung" unter="Flux, cert-manager, OpenBao" />
<g v-click="1">
<Rahmen :x="0" :y="252" :w="1056" :h="204" titel="Flux hält die Anwendungen" code="git push" />
<Box :x="24" :y="324" :w="1008" :h="96" titel="Petclinic und alles Weitere" unter="im Abgleich mit Git" art="betont" />
</g>
<g v-click="2">
<text x="1032" y="236" text-anchor="end" class="label-klein">OpenTofu: kein Regelkreis, nur wenn jemand plan aufruft</text>
</g>
</Diagramm>

<!--
OpenTofu baut die Plattform: Server, Cluster und die Grundausstattung. [klick] Flux hält die Anwendungen darauf im Abgleich mit Git. [klick] Der Grund für die Arbeitsteilung: OpenTofu ist kein Regelkreis, es gleicht nur ab, wenn jemand plan oder apply aufruft. Flux gleicht ständig ab.
-->

---
layout: lektion
kapitel: 23 · Fazit
---

---
kapitel: 23 · Fazit
---

## Die Reise im Rückblick

<Diagramm h="420" style="margin-top: 24px">
<Box :x="0" :y="120" :w="184" :h="120" code="docker run" unter="Tag 1" />
<g v-click="1">
<Pfeil :x1="186" :y1="180" :x2="216" :y2="180" />
<Box :x="218" :y="120" :w="184" :h="120" code="compose up" unter="Tag 1" />
</g>
<g v-click="2">
<Pfeil :x1="404" :y1="180" :x2="434" :y2="180" />
<Box :x="436" :y="120" :w="184" :h="120" code="kubectl apply" unter="Tag 2" />
</g>
<g v-click="3">
<Pfeil :x1="622" :y1="180" :x2="652" :y2="180" />
<Box :x="654" :y="120" :w="184" :h="120" code="helm install" unter="Tag 3" />
</g>
<g v-click="4">
<Pfeil :x1="840" :y1="180" :x2="870" :y2="180" />
<Box :x="872" :y="120" :w="184" :h="120" code="git push" unter="Tag 3" art="betont" />
</g>
<g v-click="5">
<text x="528" y="340" text-anchor="middle" class="label">Beschreiben, was sein soll, und einen Regelkreis die Arbeit machen lassen.</text>
</g>
</Diagramm>

<!--
Wir haben mit einem einzelnen docker run angefangen. [klick] Dann der Stack in einer compose.yaml. [klick] Dann sieben Manifeste im Cluster. [klick] Dann ein Helm-Chart. [klick] Und heute reicht ein git push. [klick] Der rote Faden: beschreiben, was sein soll, und einen Regelkreis die Arbeit machen lassen. Compose stellt den Zustand einmal her, Kubernetes hält ihn, Flux hält ihn sogar gegen Änderungen von Hand.
-->

---
kapitel: 23 · Fazit
---

## Was passiert bei einer Abweichung?

<Diagramm style="margin-top: 12px">
<Rahmen :x="0" :y="0" :w="336" :h="456" titel="Tag 1" voll />
<Box :x="24" :y="72" :w="288" :h="120" code="compose.yaml" unter="Zielzustand" />
<Box :x="24" :y="264" :w="288" :h="120" titel="nichts" unter="Container weg, bleibt weg" art="warn" />
<g v-click="1">
<Rahmen :x="360" :y="0" :w="336" :h="456" titel="Tag 2" voll />
<Box :x="384" :y="72" :w="288" :h="120" code="Manifeste" unter="Zielzustand im Cluster" />
<Box :x="384" :y="264" :w="288" :h="120" titel="Controller" unter="ersetzen Pods" />
</g>
<g v-click="2">
<Rahmen :x="720" :y="0" :w="336" :h="456" titel="Tag 3" voll />
<Box :x="744" :y="72" :w="288" :h="120" code="Git" unter="Zielzustand, versioniert" />
<Box :x="744" :y="264" :w="288" :h="120" titel="Flux" unter="korrigiert alles aus Git" art="betont" />
</g>
</Diagramm>

<!--
Die Frage, an der man die drei Tage am besten sieht: was passiert, wenn die Wirklichkeit abweicht? Tag 1: nichts. Ein gestorbener Container bleibt gestorben. [klick] Tag 2: Controller ersetzen Pods. [klick] Tag 3: Flux korrigiert alles, was aus Git kommt, auch Änderungen von Hand.
-->

---
kapitel: 23 · Fazit
---

## Offen auf beiden Säulen

<Diagramm style="margin-top: 12px">
<Rahmen :x="0" :y="0" :w="1056" :h="204" titel="Apache 2.0, MIT" />
<text x="24" y="90" class="code">docker engine · containerd · kubernetes · k3s · traefik</text>
<text x="24" y="140" class="code">helm · flux · cert-manager · external-secrets</text>
<g v-click="1">
<Rahmen :x="0" :y="252" :w="1056" :h="204" titel="MPL 2.0, offene Forks unter der Linux Foundation" />
<Box :x="24" :y="312" :w="492" :h="120" code="opentofu" unter="statt Terraform (BSL seit 2023)" art="betont" />
<Box :x="540" :y="312" :w="492" :h="120" code="openbao" unter="statt Vault (BSL seit 2023)" art="betont" />
</g>
</Diagramm>

<!--
Eine Plattform, die tragen soll, braucht zwei Säulen: das technische Verständnis, sie selbst zu betreiben, das waren diese drei Tage. Und Lizenzen, die kein Hersteller zurückdrehen kann. Alles, was wir verwendet haben, liegt bei einer Stiftung oder einer breiten Community. [klick] Zwei Werkzeuge gibt es nur, weil ein Hersteller 2023 die Lizenz gewechselt hat: OpenTofu und OpenBao. Wer auf den Originalen gebaut hat, musste sich entscheiden.
-->

---
layout: center
---

# Fragen?

<p class="sekundaer"><code>christian@trutz.io</code> · <code>trutz.io</code></p>
