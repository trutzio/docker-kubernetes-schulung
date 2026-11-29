<!-- Fußzeile im unteren Rand: Seitenzahl links, Chip-Icon rechts. -->
<template>
  <div class="fusszeile">
    <span class="seite">{{ $page }}</span>
    <img class="icon" src="/logo.svg" alt="" />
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
.icon {
  height: 24px;
  width: 24px;
}
</style>
