<!-- Titelfolie: Lockup oben links, Titel im goldenen Schnitt, Name unten. -->
<template>
  <div class="slidev-layout cover">
    <img class="lockup" src="/trutzio-lockup.svg" alt="trutz.io" />
    <div class="inhalt">
      <slot />
    </div>
  </div>
</template>

<style scoped>
.cover {
  display: grid;
  grid-template-rows: auto 1fr;
}
.lockup {
  height: 48px;
  width: auto;
  align-self: flex-start;
}
.inhalt {
  position: absolute;
  left: var(--rand-x);
  right: var(--rand-x);
  bottom: 132px;
}
.cover :deep(h1) {
  font-size: 84px;
  line-height: 96px;
  max-width: 1056px;
}
.cover :deep(p:not(.eyebrow)) {
  color: var(--text-secondary);
}
</style>
