<!--
  Deployment, ReplicaSet, Pods und Service.
  Klicks: 1 ReplicaSet, 2 drei Pods, 3 Service mit stabiler Adresse.
  Grundlage: Kapitel Deployments und ReplicaSets, Services.
-->
<script setup>
const pods = [96, 216, 336]
</script>

<template>
  <svg class="diagramm" viewBox="0 0 1056 504" role="img" aria-label="Ein Service vor den Pods eines Deployments">
    <defs><PfeilSpitze id="k8s-pfeil" /></defs>

    <!-- Deployment, sofort sichtbar -->
    <rect x="384" y="0" width="672" height="504" rx="8" class="box" />
    <text x="408" y="40" class="label">Deployment</text>
    <text x="1032" y="40" text-anchor="end" class="code">replicas: 3</text>

    <!-- 1: ReplicaSet -->
    <g v-click="1">
      <rect x="408" y="66" width="624" height="414" rx="8" class="flaeche" />
      <text x="432" y="102" class="label-klein">ReplicaSet: hält die Zahl der Pods</text>
    </g>

    <!-- 2: drei Pods -->
    <g v-click="2">
      <g v-for="(y, i) in pods" :key="i">
        <rect x="528" :y="y + 30" width="480" height="96" rx="8" class="box" />
        <text x="552" :y="y + 70" class="label">Pod</text>
        <text x="552" :y="y + 102" class="label-klein">eigene IP, kommt und geht</text>
        <text x="984" :y="y + 86" text-anchor="end" class="code">petclinic</text>
      </g>
    </g>

    <!-- 3: Service mit stabiler Adresse -->
    <g v-click="3">
      <rect x="0" y="198" width="288" height="168" rx="8" class="box-betont" />
      <text x="144" y="252" text-anchor="middle" class="label">Service</text>
      <text x="144" y="288" text-anchor="middle" class="code">petclinic</text>
      <text x="144" y="324" text-anchor="middle" class="label-klein">stabile Adresse</text>
      <path v-for="(y, i) in pods" :key="i" :d="`M 290 282 C 420 282, 400 ${y + 78}, 526 ${y + 78}`" class="pfeil" marker-end="url(#k8s-pfeil)" />
    </g>
  </svg>
</template>
