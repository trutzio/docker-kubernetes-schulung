<!--
  Image = Vorlage, Container = laufender Prozess aus dieser Vorlage.
  Klicks: 1 der erste Container, 2 zwei weitere aus demselben Image.
  Grundlage: Kapitel Docker Architektur und Docker Image.
-->
<script setup>
const schichten = ['Anwendung', 'Abhängigkeiten', 'Basis-Image']
const container = [
  { y: 24, klick: 1 },
  { y: 180, klick: 2 },
  { y: 336, klick: 2 },
]
</script>

<template>
  <svg class="diagramm" viewBox="0 0 1056 480" role="img" aria-label="Aus einem Image entstehen beliebig viele Container">
    <defs><PfeilSpitze id="image-pfeil" /></defs>

    <!-- Das Image: ein Stapel unveränderlicher Schichten -->
    <text x="180" y="72" text-anchor="middle" class="code">petclinic:local</text>
    <g v-for="(s, i) in schichten" :key="s">
      <rect x="24" :y="108 + i * 96" width="312" height="84" rx="8" class="box" />
      <text x="180" :y="158 + i * 96" text-anchor="middle" class="label">{{ s }}</text>
    </g>
    <text x="180" y="420" text-anchor="middle" class="label-klein">Image: Vorlage, unveränderlich</text>

    <!-- Container: laufende Prozesse aus derselben Vorlage -->
    <g v-for="(c, i) in container" :key="i" v-click="c.klick">
      <path :d="`M 348 252 C 480 252, 480 ${c.y + 60}, 622 ${c.y + 60}`" class="pfeil" marker-end="url(#image-pfeil)" />
      <rect x="624" :y="c.y" width="408" height="120" rx="8" class="box" />
      <text x="828" :y="c.y + 54" text-anchor="middle" class="label">Container {{ i + 1 }}</text>
      <text x="828" :y="c.y + 88" text-anchor="middle" class="label-klein">laufender Prozess, eigene Schreibschicht</text>
    </g>
  </svg>
</template>
