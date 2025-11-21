<template>
  <a-space>
    <a-button @click="handleExport" :loading="exportLoading">
      <template #icon><DownloadOutlined /></template>
      导出联系人
    </a-button>
    <a-upload
      :file-list="fileList"
      :before-upload="beforeUpload"
      :custom-request="handleImport"
      accept=".csv"
      :show-upload-list="false"
    >
      <a-button :loading="importLoading">
        <template #icon><UploadOutlined /></template>
        导入联系人
      </a-button>
    </a-upload>
  </a-space>
</template>

<script setup>
import { ref } from 'vue';
import { message } from 'ant-design-vue';
import { DownloadOutlined, UploadOutlined } from '@ant-design/icons-vue';
import contactService from '../services/contactService';

const emit = defineEmits(['success']);

const exportLoading = ref(false);
const importLoading = ref(false);
const fileList = ref([]);

const handleExport = async () => {
  exportLoading.value = true;
  try {
    const blob = await contactService.exportContacts();

    // 创建下载链接
    const url = window.URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = `contacts_${new Date().toISOString().split('T')[0]}.csv`;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    window.URL.revokeObjectURL(url);

    message.success('导出成功');
  } catch (error) {
    message.error(error.msg || '导出失败');
  } finally {
    exportLoading.value = false;
  }
};

const beforeUpload = (file) => {
  // 验证文件类型
  const isCsv = file.type === 'text/csv' || file.name.endsWith('.csv');
  if (!isCsv) {
    message.error('只能上传 CSV 格式的文件!');
    return false;
  }

  // 验证文件大小(限制为 5MB)
  const isLt5M = file.size / 1024 / 1024 < 5;
  if (!isLt5M) {
    message.error('文件大小不能超过 5MB!');
    return false;
  }

  return true;
};

const handleImport = async ({ file }) => {
  importLoading.value = true;
  try {
    const result = await contactService.importContacts(file);

    // 显示导入结果
    const { success_count, error_count, errors } = result;

    if (error_count === 0) {
      message.success(`成功导入 ${success_count} 个联系人`);
    } else {
      let content = `成功导入 ${success_count} 个联系人，失败 ${error_count} 个`;
      if (errors && errors.length > 0) {
        content += `\n错误详情：${errors.slice(0, 3).join('; ')}`;
        if (errors.length > 3) {
          content += '...';
        }
      }
      message.warning(content);
    }

    emit('success');
  } catch (error) {
    message.error(error.msg || '导入失败');
  } finally {
    importLoading.value = false;
  }
};
</script>
