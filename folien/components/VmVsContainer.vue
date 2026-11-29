<!--
  Virtuelle Maschine gegen Container, in drei Schritten:
  1 VM-Seite, 2 Container-Seite, 3 der gemeinsame Kernel wird betont.
  Grundlage: Kapitel Docker Architektur, „Container sind Prozesse".
-->
<template>
  <svg class="diagramm" viewBox="0 0 1056 504" role="img" aria-label="Virtuelle Maschine und Container im Vergleich">
    <!-- Überschriften -->
    <text x="258" y="28" text-anchor="middle" class="label">Virtuelle Maschine</text>
    <text x="798" y="28" text-anchor="middle" class="label">Container</text>

    <!-- Fundament, sofort sichtbar -->
    <rect x="0" y="432" width="516" height="72" rx="8" class="box" />
    <text x="258" y="476" text-anchor="middle" class="label-klein">Hardware</text>
    <rect x="540" y="432" width="516" height="72" rx="8" class="box" />
    <text x="798" y="476" text-anchor="middle" class="label-klein">Hardware</text>

    <!-- 1: VM-Seite -->
    <g v-click="1">
      <rect x="0" y="348" width="516" height="72" rx="8" class="box" />
      <text x="258" y="392" text-anchor="middle" class="label">Hypervisor</text>
      <g v-for="(x, i) in [0, 270]" :key="i">
        <rect :x="x" y="60" width="246" height="276" rx="8" class="flaeche" />
        <rect :x="x + 18" y="252" width="210" height="66" rx="8" class="box" />
        <text :x="x + 123" y="292" text-anchor="middle" class="label">Gast-Kernel</text>
        <rect :x="x + 18" y="174" width="210" height="66" rx="8" class="box" />
        <text :x="x + 123" y="214" text-anchor="middle" class="label-klein">Bibliotheken</text>
        <rect :x="x + 18" y="96" width="210" height="66" rx="8" class="box" />
        <text :x="x + 123" y="136" text-anchor="middle" class="label">App</text>
      </g>
    </g>

    <!-- 2: Container-Seite -->
    <g v-click="2">
      <rect x="540" y="348" width="516" height="72" rx="8" class="box" />
      <text x="798" y="392" text-anchor="middle" class="label">Host-Kernel</text>
      <g v-for="(x, i) in [540, 720, 900]" :key="i">
        <rect :x="x" y="174" width="156" height="162" rx="8" class="box" />
        <text :x="x + 78" y="226" text-anchor="middle" class="label">Prozess</text>
        <text :x="x + 78" y="262" text-anchor="middle" class="label-klein">Namespaces</text>
        <text :x="x + 78" y="290" text-anchor="middle" class="label-klein">cgroups</text>
      </g>
    </g>

    <!-- 3: ein Kernel für alle -->
    <g v-click="3">
      <rect x="540" y="348" width="516" height="72" rx="8" class="box-betont" />
      <text x="798" y="392" text-anchor="middle" class="label">Host-Kernel</text>
      <text x="798" y="110" text-anchor="middle" class="label-klein">ein Kernel für alle Container</text>
      <text x="798" y="140" text-anchor="middle" class="label-klein">kein Hypervisor, kein Gast-Kernel</text>
    </g>
  </svg>
</template>
