<!--
  Ein Kasten mit bis zu drei Zeilen, senkrecht zentriert:
  code (Space Mono, grün), titel (Grotesk), unter (Grotesk, sekundär).
  art: "normal", "betont" (grüner Rand) oder "warn" (Amber-Rand, nur für Hinweise).
  links: Text linksbündig statt zentriert.
-->
<script setup>
import { computed } from 'vue'

const p = defineProps({
  x: { type: Number, default: 0 },
  y: { type: Number, default: 0 },
  w: { type: Number, default: 168 },
  h: { type: Number, default: 96 },
  titel: String,
  code: String,
  unter: String,
  art: { type: String, default: 'normal' },
  links: Boolean,
})

const zeilen = computed(() => {
  const z = []
  if (p.code) z.push({ text: p.code, klasse: 'code', hoehe: 30 })
  if (p.titel) z.push({ text: p.titel, klasse: 'label', hoehe: 32 })
  if (p.unter) {
    for (const teil of p.unter.split('|')) z.push({ text: teil, klasse: 'label-klein', hoehe: 26 })
  }
  const gesamt = z.reduce((s, l) => s + l.hoehe, 0)
  let y = p.y + (p.h - gesamt) / 2
  return z.map((l) => {
    y += l.hoehe
    return { ...l, y: y - l.hoehe * 0.3 }
  })
})

const tx = computed(() => (p.links ? p.x + 24 : p.x + p.w / 2))
const anker = computed(() => (p.links ? 'start' : 'middle'))
const rahmen = computed(() => ({ normal: 'box', betont: 'box-betont', warn: 'box-warn' })[p.art] ?? 'box')
</script>

<template>
  <g>
    <rect :x="x" :y="y" :width="w" :height="h" rx="8" :class="rahmen" />
    <text v-for="(z, i) in zeilen" :key="i" :x="tx" :y="z.y" :text-anchor="anker" :class="z.klasse">{{ z.text }}</text>
  </g>
</template>
