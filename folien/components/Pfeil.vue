<!--
  Pfeil von (x1, y1) nach (x2, y2). bogen: weiche S-Kurve, die waagrecht
  startet und endet. gestrichelt: für „nur manchmal" oder „logisch, nicht physisch".
  text: kleine Beschriftung an der Mitte, verschiebbar mit tx/ty; mono: als Befehl (grün).
  beide: Spitze an beiden Enden.
-->
<script setup>
import { computed } from 'vue'

const p = defineProps({
  x1: Number, y1: Number, x2: Number, y2: Number,
  bogen: Boolean,
  gestrichelt: Boolean,
  beide: Boolean,
  text: String,
  tx: { type: Number, default: 0 },
  ty: { type: Number, default: -12 },
  anker: { type: String, default: 'middle' },
  art: { type: String, default: 'normal' },
  mono: Boolean,
})

const weg = computed(() => {
  if (!p.bogen) return `M ${p.x1} ${p.y1} L ${p.x2} ${p.y2}`
  const mx = (p.x1 + p.x2) / 2
  return `M ${p.x1} ${p.y1} C ${mx} ${p.y1}, ${mx} ${p.y2}, ${p.x2} ${p.y2}`
})

function spitze(xs, ys, xe, ye) {
  const a = Math.atan2(ye - ys, xe - xs)
  const l = 14, b = 7
  const bx = xe - l * Math.cos(a), by = ye - l * Math.sin(a)
  return `${xe},${ye} ${bx - b * Math.sin(a)},${by + b * Math.cos(a)} ${bx + b * Math.sin(a)},${by - b * Math.cos(a)}`
}

const ende = computed(() => p.bogen
  ? spitze(p.x2 - (p.x2 > p.x1 ? 1 : -1), p.y2, p.x2, p.y2)
  : spitze(p.x1, p.y1, p.x2, p.y2))
const anfang = computed(() => p.bogen
  ? spitze(p.x1 + (p.x2 > p.x1 ? 1 : -1), p.y1, p.x1, p.y1)
  : spitze(p.x2, p.y2, p.x1, p.y1))
</script>

<template>
  <g :class="art === 'betont' ? 'pfeil-betont' : art === 'warn' ? 'pfeil-warn' : ''">
    <path :d="weg" class="pfeil" :stroke-dasharray="gestrichelt ? '8 8' : null" />
    <polygon :points="ende" class="pfeil-spitze" />
    <polygon v-if="beide" :points="anfang" class="pfeil-spitze" />
    <text v-if="text" :x="(x1 + x2) / 2 + tx" :y="(y1 + y2) / 2 + ty" :text-anchor="anker" :class="mono ? 'code' : 'label-klein'">{{ text }}</text>
  </g>
</template>
