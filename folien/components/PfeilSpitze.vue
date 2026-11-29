<!-- Gemeinsame Pfeilspitze für alle Diagramme: <PfeilSpitze id="..." /> in <defs>. -->
<script setup>
defineProps({ id: { type: String, required: true } })
</script>

<template>
  <marker :id="id" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="12" markerHeight="12" orient="auto-start-reverse" markerUnits="userSpaceOnUse">
    <path d="M0,0 L12,6 L0,12 z" class="pfeil-spitze" />
  </marker>
</template>
