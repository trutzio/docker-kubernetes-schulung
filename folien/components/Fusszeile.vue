<!--
  Fußzeile im unteren Rand: Kapitel links (aus dem Folienkopf, `kapitel: 3 · Docker Container`),
  Seitenzahl und Chip-Icon rechts.
-->
<script setup>
import { useSlideContext } from '@slidev/client'

const { $page, $frontmatter } = useSlideContext()
</script>

<template>
  <div class="fusszeile">
    <span>{{ $frontmatter.kapitel ? `Kapitel ${$frontmatter.kapitel}` : $frontmatter.tag ? `Tag ${$frontmatter.tag}` : '' }}</span>
    <span class="rechts">{{ $page }}<img class="icon" src="/logo.svg" alt="" /></span>
  </div>
</template>

<style scoped>
.fusszeile {
  position: absolute;
  left: var(--rand-x);
  right: var(--rand-x);
  bottom: 18px;
  height: 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 16px;
  line-height: 24px;
  color: var(--text-secondary);
}
.rechts {
  display: flex;
  align-items: center;
  gap: 12px;
}
.icon {
  height: 24px;
  width: 24px;
}
</style>
