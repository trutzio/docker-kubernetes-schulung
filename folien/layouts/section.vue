<!-- Trenner zwischen den Kurstagen oder großen Themen. -->
<template>
  <div class="slidev-layout section">
    <div class="inhalt">
      <slot />
    </div>
    <Fusszeile />
  </div>
</template>

<style scoped>
.section {
  display: flex;
  align-items: center;
}
.inhalt {
  max-width: 840px;
}
.section :deep(h1) {
  font-size: 84px;
  line-height: 96px;
}
.section :deep(p:not(.eyebrow)) {
  color: var(--text-secondary);
}
</style>
