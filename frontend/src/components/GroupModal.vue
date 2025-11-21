<template>
  <a-modal
    :open="open"
    :title="isEdit ? '编辑分组' : '添加分组'"
    :confirm-loading="loading"
    @ok="handleSubmit"
    @cancel="handleCancel"
  >
    <a-form
      ref="formRef"
      :model="formData"
      :rules="rules"
      layout="vertical"
    >
      <a-form-item label="分组名称" name="name">
        <a-input
          v-model:value="formData.name"
          placeholder="请输入分组名称"
          allow-clear
        />
      </a-form-item>

      <a-form-item label="描述" name="description">
        <a-textarea
          v-model:value="formData.description"
          placeholder="请输入分组描述（可选）"
          :rows="4"
          allow-clear
        />
      </a-form-item>
    </a-form>
  </a-modal>
</template>

<script setup>
import { ref, watch, computed } from 'vue';
import { message } from 'ant-design-vue';
import groupService from '../services/groupService';

const props = defineProps({
  open: {
    type: Boolean,
    default: false,
  },
  group: {
    type: Object,
    default: null,
  },
});

const emit = defineEmits(['update:open', 'success']);

const formRef = ref();
const loading = ref(false);
const formData = ref({
  name: '',
  description: '',
});

const isEdit = computed(() => !!props.group);

const rules = {
  name: [
    { required: true, message: '请输入分组名称', trigger: 'blur' },
    { min: 1, max: 50, message: '分组名称长度应为 1-50 个字符', trigger: 'blur' },
  ],
  description: [
    { max: 200, message: '描述长度不能超过 200 个字符', trigger: 'blur' },
  ],
};

watch(
  () => props.visible,
  (newValue) => {
    if (newValue) {
      if (props.group) {
        // 编辑模式,填充表单数据
        formData.value = {
          name: props.group.name,
          description: props.group.description || '',
        };
      } else {
        // 新建模式,重置表单
        formData.value = {
          name: '',
          description: '',
        };
      }
      // 清除验证错误
      formRef.value?.clearValidate();
    }
  }
);

const handleSubmit = async () => {
  try {
    await formRef.value.validate();
    loading.value = true;

    if (isEdit.value) {
      await groupService.updateGroup(props.group.id, formData.value);
      message.success('更新成功');
    } else {
      await groupService.createGroup(formData.value);
      message.success('创建成功');
    }

    emit('update:open', false);
    emit('success');
  } catch (error) {
    if (error.msg) {
      message.error(error.msg);
    }
  } finally {
    loading.value = false;
  }
};

const handleCancel = () => {
  emit('update:open', false);
};
</script>
