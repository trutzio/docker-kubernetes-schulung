<!-- Zentrierte Folie, z. B. für eine einzelne Frage oder ein Bild. -->
<template>
  <div class="slidev-layout center">
    <div class="inhalt">
      <slot />
    </div>
    <Fusszeile />
  </div>
</template>

<style scoped>
.center {
  display: flex;
  align-items: center;
  justify-content: center;
  text-align: center;
}
</style>
