<!--
  Leinwand für eine Erklärgrafik: 1056 Einheiten breit (die Inhaltsbreite der Folie),
  Höhe frei wählbar (Standard 480, passt unter eine Folienüberschrift).
  Darin: <Box>, <Pfeil>, <Rahmen> und normale SVG-Elemente.
  Schrittweiser Aufbau: v-click="n" an jedem Baustein oder an einer <g>-Gruppe.
-->
<script setup>
defineProps({ h: { type: [Number, String], default: 480 } })
</script>

<template>
  <svg class="diagramm" :viewBox="`0 0 1056 ${h}`" role="img">
    <slot />
  </svg>
</template>
