<template>
  <div class="loading-container">
    <a-spin size="large" :tip="tip" />
  </div>
</template>

<script setup>
defineProps({
  tip: {
    type: String,
    default: '加载中...',
  },
});
</script>

<style scoped>
.loading-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 200px;
  width: 100%;
}
</style>
