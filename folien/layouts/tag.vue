<!--
  Übersichtsfolie eines Kurstags: Ziel des Tages und alle Lektionen.
  Folienkopf: `layout: tag` und `tag: 1`.
-->
<script setup>
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'
import { tage, zweistellig } from '../components/kurs.js'

const { $frontmatter } = useSlideContext()
const tag = computed(() => tage.find((t) => t.nr === Number($frontmatter.tag)) ?? tage[0])
</script>

<template>
  <div class="slidev-layout tag">
    <p class="eyebrow">tag {{ tag.nr }}</p>
    <h1>{{ tag.titel }}</h1>
    <p class="ziel">{{ tag.ziel }}</p>
    <ol class="lektionen" :style="{ gridTemplateRows: `repeat(${Math.ceil(tag.kapitel.length / 3)}, auto)` }">
      <li v-for="k in tag.kapitel" :key="k.nr" class="lektion">
        <span class="nr">{{ zweistellig(k.nr) }}</span>
        <span class="text">
          <span class="titel">{{ k.titel }}</span>
          <span class="kern">{{ k.kern }}</span>
        </span>
      </li>
    </ol>
    <slot />
    <Fusszeile />
  </div>
</template>

<style scoped>
.tag h1 {
  margin-bottom: 12px;
}
.ziel {
  color: var(--text-secondary);
  margin-bottom: 24px;
}
.lektionen {
  list-style: none;
  padding: 0;
  margin: 0;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  grid-auto-flow: column;
  gap: 16px 24px;
}
.lektion {
  display: flex;
  gap: 16px;
  margin: 0;
  padding: 14px 20px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 8px;
}
.nr {
  font-family: var(--font-mono);
  color: var(--accent-green);
  font-size: 20px;
  line-height: 30px;
}
.text {
  display: flex;
  flex-direction: column;
}
.titel {
  font-size: 24px;
  line-height: 30px;
  font-weight: 500;
}
.kern {
  margin-top: 2px;
  font-size: 16px;
  line-height: 22px;
  color: var(--text-secondary);
}
</style>
