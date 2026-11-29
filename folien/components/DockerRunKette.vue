<!--
  Was passiert bei docker run: die Kette vom Client bis zum Prozess.
  Klicks: 1 dockerd, 2 containerd, 3 Registry, 4 runc, 5 Prozess.
  Grundlage: Kapitel Docker Architektur, „Was passiert, wenn ein Container startet".
-->
<script setup>
const glieder = [
  { x: 0, name: 'docker', rolle: 'Client' },
  { x: 222, name: 'dockerd', rolle: 'Daemon' },
  { x: 444, name: 'containerd', rolle: 'Image Store' },
  { x: 666, name: 'runc', rolle: 'Runtime' },
]
</script>

<template>
  <svg class="diagramm" viewBox="0 0 1056 456" role="img" aria-label="Die Kette von docker run bis zum Prozess">
    <defs><PfeilSpitze id="kette-pfeil" /></defs>

    <!-- Client, sofort sichtbar -->
    <rect x="0" y="96" width="168" height="120" rx="8" class="box" />
    <text x="84" y="150" text-anchor="middle" class="code">docker</text>
    <text x="84" y="182" text-anchor="middle" class="label-klein">Client</text>

    <!-- Klick 1, 2, 4: die Glieder der Kette -->
    <g v-for="(g, i) in glieder.slice(1)" :key="g.name" v-click="[1, 2, 4][i]">
      <line :x1="g.x - 54" y1="156" :x2="g.x - 2" y2="156" class="pfeil" marker-end="url(#kette-pfeil)" />
      <rect :x="g.x" y="96" width="168" height="120" rx="8" class="box" />
      <text :x="g.x + 84" y="150" text-anchor="middle" class="code">{{ g.name }}</text>
      <text :x="g.x + 84" y="182" text-anchor="middle" class="label-klein">{{ g.rolle }}</text>
    </g>
    <text v-click="1" x="195" y="138" text-anchor="middle" class="label-klein">API</text>

    <!-- Klick 3: Registry, nur wenn das Image fehlt -->
    <g v-click="3">
      <line x1="528" y1="218" x2="528" y2="322" class="pfeil" stroke-dasharray="8 8" marker-end="url(#kette-pfeil)" />
      <text x="546" y="276" class="label-klein">Image nicht lokal?</text>
      <rect x="444" y="324" width="168" height="108" rx="8" class="box" />
      <text x="528" y="372" text-anchor="middle" class="label">Registry</text>
      <text x="528" y="402" text-anchor="middle" class="label-klein">Docker Hub</text>
    </g>

    <!-- Klick 5: am Ende steht ein Prozess -->
    <g v-click="5">
      <line x1="834" y1="156" x2="886" y2="156" class="pfeil" marker-end="url(#kette-pfeil)" />
      <rect x="888" y="96" width="168" height="120" rx="8" class="box-betont" />
      <text x="972" y="150" text-anchor="middle" class="label">Prozess</text>
      <text x="972" y="182" text-anchor="middle" class="label-klein">isoliert</text>
    </g>
  </svg>
</template>
