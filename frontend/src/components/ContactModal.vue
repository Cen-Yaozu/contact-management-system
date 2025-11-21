<template>
  <a-modal
    :title="isEdit ? '编辑联系人' : '添加联系人'"
    :open="open"
    :confirm-loading="loading"
    :width="640"
    @ok="handleOk"
    @cancel="handleCancel"
    class="contact-modal"
  >
    <a-form
      ref="formRef"
      :model="formState"
      :rules="rules"
      layout="vertical"
      class="contact-form"
    >
      <!-- 第一行：姓名（独占一行，强调重要性） -->
      <a-row :gutter="16">
        <a-col :span="24">
          <a-form-item name="name" label="姓名">
            <a-input 
              v-model:value="formState.name" 
              placeholder="请输入姓名" 
              size="large"
            >
              <template #prefix>
                <UserOutlined class="field-icon" />
              </template>
            </a-input>
          </a-form-item>
        </a-col>
      </a-row>

      <!-- 第二行：电话和邮箱 -->
      <a-row :gutter="16">
        <a-col :span="12">
          <a-form-item name="phone" label="电话">
            <a-input
              v-model:value="formState.phone"
              placeholder="请输入电话号码"
            >
              <template #prefix>
                <PhoneOutlined class="field-icon" />
              </template>
            </a-input>
          </a-form-item>
        </a-col>
        <a-col :span="12">
          <a-form-item name="email" label="邮箱">
            <a-input 
              v-model:value="formState.email" 
              placeholder="请输入邮箱"
            >
              <template #prefix>
                <MailOutlined class="field-icon" />
              </template>
            </a-input>
          </a-form-item>
        </a-col>
      </a-row>

      <!-- 第三行：地址和地区 -->
      <a-row :gutter="16">
        <a-col :span="12">
          <a-form-item name="address" label="地址">
            <a-input
              v-model:value="formState.address"
              placeholder="请输入地址"
            >
              <template #prefix>
                <HomeOutlined class="field-icon" />
              </template>
            </a-input>
          </a-form-item>
        </a-col>
        <a-col :span="12">
          <a-form-item name="region" label="地区">
            <a-input 
              v-model:value="formState.region" 
              placeholder="请输入地区"
            >
              <template #prefix>
                <EnvironmentOutlined class="field-icon" />
              </template>
            </a-input>
          </a-form-item>
        </a-col>
      </a-row>

      <!-- 第四行：生日和分组 -->
      <a-row :gutter="16">
        <a-col :span="12">
          <a-form-item name="birthday" label="生日">
            <a-date-picker
              v-model:value="formState.birthday"
              style="width: 100%"
              placeholder="请选择生日"
              format="YYYY-MM-DD"
            >
              <template #suffixIcon>
                <CalendarOutlined class="field-icon" />
              </template>
            </a-date-picker>
          </a-form-item>
        </a-col>
        <a-col :span="12">
          <a-form-item name="group_id" label="分组">
            <a-select
              v-model:value="formState.group_id"
              placeholder="请选择分组"
              allow-clear
            >
              <template #suffixIcon>
                <TeamOutlined class="field-icon" />
              </template>
              <a-select-option :value="null">未分组</a-select-option>
              <a-select-option
                v-for="group in groups"
                :key="group.id"
                :value="group.id"
              >
                {{ group.name }}
              </a-select-option>
            </a-select>
          </a-form-item>
        </a-col>
      </a-row>
    </a-form>
  </a-modal>
</template>

<script setup>
import { ref, reactive, watch, computed } from 'vue';
import { message } from 'ant-design-vue';
import {
  UserOutlined,
  PhoneOutlined,
  MailOutlined,
  HomeOutlined,
  EnvironmentOutlined,
  CalendarOutlined,
  TeamOutlined
} from '@ant-design/icons-vue';
import dayjs from 'dayjs';
import contactService from '../services/contactService';

const props = defineProps({
  open: Boolean,
  contact: Object,
  groups: {
    type: Array,
    default: () => [],
  },
});

const emit = defineEmits(['update:open', 'success']);

const formRef = ref();
const loading = ref(false);
const isEdit = computed(() => !!props.contact);

const formState = reactive({
  name: '',
  phone: '',
  email: '',
  address: '',
  region: '',
  birthday: null,
  group_id: null,
});

const rules = {
  name: [
    { required: true, message: '请输入姓名' },
    { max: 50, message: '姓名不能超过50个字符' },
  ],
  phone: [{ pattern: /^1[3-9]\d{9}$/, message: '请输入有效的手机号码' }],
  email: [{ type: 'email', message: '请输入有效的邮箱地址' }],
};

const resetForm = () => {
  Object.assign(formState, {
    name: '',
    phone: '',
    email: '',
    address: '',
    region: '',
    birthday: null,
    group_id: null,
  });
  formRef.value?.resetFields();
};

watch(
  () => props.contact,
  (newContact) => {
    if (newContact) {
      Object.assign(formState, {
        ...newContact,
        birthday: newContact.birthday ? dayjs(newContact.birthday) : null,
      });
    } else {
      resetForm();
    }
  },
  { immediate: true }
);

const handleOk = async () => {
  try {
    await formRef.value.validate();

    const contactData = {
      ...formState,
      birthday: formState.birthday
        ? formState.birthday.format('YYYY-MM-DD')
        : null,
      phone: formState.phone || null,
      email: formState.email || null,
      address: formState.address || null,
      region: formState.region || null,
      group_id: formState.group_id || null,
    };

    loading.value = true;

    if (isEdit.value) {
      await contactService.updateContact(props.contact.id, contactData);
      message.success('联系人更新成功！');
    } else {
      await contactService.createContact(contactData);
      message.success('联系人创建成功！');
    }

    emit('success');
    emit('update:open', false);
    resetForm();
  } catch (error) {
    if (error.errorFields) {
      return;
    }
    message.error(error.msg || `联系人${isEdit.value ? '更新' : '创建'}失败`);
  } finally {
    loading.value = false;
  }
};

const handleCancel = () => {
  emit('update:open', false);
  resetForm();
};
</script>

<style scoped>
.contact-form {
  padding: 12px 0;
}

.field-icon {
  color: #9ca3af;
  font-size: 14px;
}

:deep(.ant-input-affix-wrapper),
:deep(.ant-select-selector),
:deep(.ant-picker) {
  border-radius: 8px;
  border-color: #e5e7eb;
  box-shadow: none !important;
  transition: all 0.2s;
}

:deep(.ant-input-affix-wrapper:hover),
:deep(.ant-select-selector:hover),
:deep(.ant-picker:hover) {
  border-color: #4f46e5;
}

:deep(.ant-input-affix-wrapper:focus),
:deep(.ant-input-affix-wrapper-focused),
:deep(.ant-select-selector:focus),
:deep(.ant-select-focused .ant-select-selector),
:deep(.ant-picker-focused) {
  border-color: #4f46e5;
  box-shadow: 0 0 0 2px rgba(79, 70, 229, 0.1) !important;
}

:deep(.ant-form-item-label > label) {
  color: #4b5563;
  font-weight: 500;
}
</style>
