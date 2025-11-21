<template>
  <a-select
    v-model:value="selectedGroup"
    placeholder="按分组筛选"
    allow-clear
    size="large"
    style="min-width: 200px"
    @change="handleChange"
  >
    <template #suffixIcon>
      <FilterOutlined />
    </template>
    <a-select-option :value="null">全部分组</a-select-option>
    <a-select-option
      v-for="group in groups"
      :key="group.id"
      :value="group.id"
    >
      {{ group.name }}
    </a-select-option>
  </a-select>
</template>

<script setup>
import { ref, watch } from 'vue';
import { FilterOutlined } from '@ant-design/icons-vue';

const props = defineProps({
  modelValue: {
    type: [Number, null],
    default: null,
  },
  groups: {
    type: Array,
    default: () => [],
  },
});

const emit = defineEmits(['update:modelValue', 'change']);

const selectedGroup = ref(props.modelValue);

watch(
  () => props.modelValue,
  (newValue) => {
    selectedGroup.value = newValue;
  }
);

const handleChange = (value) => {
  emit('update:modelValue', value);
  emit('change', value);
};
</script>
