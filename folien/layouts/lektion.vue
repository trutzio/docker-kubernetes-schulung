<!--
  Übersichtsfolie einer Lektion: Nummer, Titel, Kerngedanke und wo wir im Tag stehen.
  Folienkopf: `layout: lektion` und `kapitel: 5 · Docker Image` (wie bei den Erklärfolien).
-->
<script setup>
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'
import { finde, kapitelNr, zweistellig } from '../components/kurs.js'

const { $frontmatter } = useSlideContext()
const nr = computed(() => kapitelNr($frontmatter.kapitel))
const ort = computed(() => finde($frontmatter.kapitel))
</script>

<template>
  <div class="slidev-layout lektion">
    <div v-if="ort" class="inhalt">
      <p class="eyebrow">tag {{ ort.tag.nr }} · kapitel {{ zweistellig(nr) }}</p>
      <h1>{{ ort.kapitel.titel }}</h1>
      <p class="kern">{{ ort.kapitel.kern }}</p>
      <slot />
    </div>
    <ol v-if="ort" class="fortschritt">
      <li
        v-for="k in ort.tag.kapitel"
        :key="k.nr"
        :class="{ erledigt: k.nr < nr, aktuell: k.nr === nr }"
      >
        <span class="balken" />
        <span v-if="k.nr === nr" class="nr mono">{{ zweistellig(k.nr) }}</span>
        <span v-else class="nr">{{ zweistellig(k.nr) }}</span>
      </li>
    </ol>
    <Fusszeile />
  </div>
</template>

<style scoped>
.lektion {
  display: flex;
  flex-direction: column;
}
.inhalt {
  margin-top: auto;
  margin-bottom: auto;
  max-width: 900px;
}
.lektion h1 {
  font-size: 68px;
  line-height: 72px;
}
.kern {
  color: var(--text-secondary);
  margin: 0;
}
.fortschritt {
  list-style: none;
  padding: 0;
  margin: 0 0 36px;
  display: flex;
  gap: 12px;
}
.fortschritt li {
  flex: 1;
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.balken {
  display: block;
  height: 6px;
  border-radius: 3px;
  background: var(--border);
}
.erledigt .balken {
  background: var(--text-secondary);
}
.aktuell .balken {
  background: var(--accent-green);
}
.nr {
  font-size: 16px;
  line-height: 24px;
  color: var(--text-secondary);
}
.nr.mono {
  font-family: var(--font-mono);
  color: var(--accent-green);
}
</style>
