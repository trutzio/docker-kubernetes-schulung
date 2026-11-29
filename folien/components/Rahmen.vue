<!--
  Gestrichelter Bereich, der andere Bausteine umfasst (Netzwerk, Node, Namespace ...).
  titel oben links (Grotesk, sekundär), code oben rechts (Mono, grün).
  voll: durchgezogene Fläche statt Strichlinie.
-->
<script setup>
defineProps({
  x: Number, y: Number, w: Number, h: Number,
  titel: String,
  code: String,
  voll: Boolean,
})
</script>

<template>
  <g>
    <rect :x="x" :y="y" :width="w" :height="h" rx="8" :class="voll ? 'box' : 'flaeche'" />
    <text v-if="titel" :x="x + 20" :y="y + 32" class="label-klein">{{ titel }}</text>
    <text v-if="code" :x="x + w - 20" :y="y + 32" text-anchor="end" class="code">{{ code }}</text>
  </g>
</template>
