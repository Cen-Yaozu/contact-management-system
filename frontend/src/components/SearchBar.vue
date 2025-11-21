<template>
  <a-input-search
    v-model:value="searchValue"
    placeholder="搜索联系人（姓名、电话、邮箱）"
    allow-clear
    size="large"
    style="max-width: 400px"
    @search="handleSearch"
    @change="handleChange"
  >
    <template #prefix>
      <SearchOutlined />
    </template>
  </a-input-search>
</template>

<script setup>
import { ref, watch } from 'vue';
import { SearchOutlined } from '@ant-design/icons-vue';
import { debounce } from '../utils/debounce';

const props = defineProps({
  modelValue: {
    type: String,
    default: '',
  },
});

const emit = defineEmits(['update:modelValue', 'search']);

const searchValue = ref(props.modelValue);

watch(
  () => props.modelValue,
  (newValue) => {
    searchValue.value = newValue;
  }
);

const handleSearch = (value) => {
  emit('update:modelValue', value);
  emit('search', value);
};

const handleChange = debounce((e) => {
  const value = e.target.value;
  emit('update:modelValue', value);
  emit('search', value);
}, 500);
</script>
