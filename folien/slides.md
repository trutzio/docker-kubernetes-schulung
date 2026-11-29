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
<text :x="i * 270 + 216" y="154" text-anchor="middle" class="label-klein">30 min</text>
</g>
<g v-click="1">
<g v-for="i in [1, 2, 3]" :key="i">
<text :x="i * 270" y="28" class="label-klein">{{ 9 + 2 * i }}:00 bis {{ 11 + 2 * i }}:00</text>
<Box :x="i * 270" :y="48" :w="180" :h="168" :titel="`Block ${i + 1}`" unter="90 Minuten|gemeinsam" />
<Rahmen :x="i * 270 + 186" :y="48" :w="60" :h="168" />
<text :x="i * 270 + 216" y="128" text-anchor="middle" class="label-klein">Pause</text>
<text :x="i * 270 + 216" y="154" text-anchor="middle" class="label-klein">30 min</text>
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
layout: section
---

<p class="eyebrow">tag 1</p>

# Docker

Petclinic läuft lokal, aus einem eigenen Image, mit Datenbank, Netzwerk und Volume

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
<Pfeil :x1="252" :y1="98" :x2="252" :y2="226" text="Volume" :tx="16" :ty="6" anker="start" />
<text x="252" y="400" text-anchor="middle" class="label-klein">Daten, die der Anwendung gehören</text>
</g>
<g v-click="2">
<Box :x="576" :y="228" :w="456" :h="120" code="./src" unter="dein Ordner" />
<Pfeil :x1="804" :y1="98" :x2="804" :y2="226" text="Bind Mount" :tx="16" :ty="6" anker="start" />
<text x="804" y="400" text-anchor="middle" class="label-klein">Dateien, die dir gehören</text>
</g>
</Diagramm>

<!--
Zwei Wege, Speicher in einen Container zu bringen. [klick] Volume: Docker verwaltet den Speicherort, ideal für Datenbanken. [klick] Bind Mount: ein Ordner deines Rechners erscheint im Container, ideal für Quellcode und Konfiguration während der Entwicklung, aber abhängig von der Verzeichnisstruktur des Hosts.
-->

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
layout: section
---

<p class="eyebrow">tag 2</p>

# Kubernetes Grundlagen

Der Compose-Stack zieht in einen Cluster um

---
kapitel: 12 · Deployments und ReplicaSets
---

## Deployment und Service

<DeploymentUndService style="margin-top: 12px" />

---
layout: center
---

# Fragen?

<p class="sekundaer"><code>christian@trutz.io</code> · <code>trutz.io</code></p>
