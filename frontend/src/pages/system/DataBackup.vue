<template>
  <Layout>
    <div class="page-container">
      <div class="page-header">
        <h2 class="page-title">数据备份</h2>
        <span class="page-subtitle">备份和恢复您的系统数据</span>
      </div>

      <a-row :gutter="[24, 24]">
        <!-- 数据备份卡片 -->
        <a-col :span="12">
          <div class="glass-panel">
            <div class="panel-title-section">
              <h3>数据备份</h3>
              <a-tag color="blue">定期备份,保障数据安全</a-tag>
            </div>

            <a-form layout="vertical">
              <a-form-item label="备份格式">
                <a-radio-group v-model:value="backupFormat">
                  <a-radio value="json">JSON 格式</a-radio>
                  <a-radio value="sql" disabled>SQL 格式 (即将推出)</a-radio>
                </a-radio-group>
              </a-form-item>

              <a-form-item>
                <a-button
                  type="primary"
                  size="large"
                  :loading="backing"
                  @click="handleBackup"
                  block
                >
                  <template #icon><DownloadOutlined /></template>
                  立即备份
                </a-button>
              </a-form-item>
            </a-form>

            <a-divider />

            <div class="info-section">
              <h4>备份说明</h4>
              <ul>
                <li>备份将导出所有用户、联系人、分组和操作日志数据</li>
                <li>JSON 格式便于查看和编辑</li>
                <li>建议定期备份,防止数据丢失</li>
              </ul>
            </div>
          </div>
        </a-col>

        <!-- 数据恢复卡片 -->
        <a-col :span="12">
          <div class="glass-panel">
            <div class="panel-title-section">
              <h3>数据恢复</h3>
              <a-tag color="orange">谨慎操作,避免数据覆盖</a-tag>
            </div>

            <a-form layout="vertical">
              <a-form-item label="恢复模式">
                <a-radio-group v-model:value="restoreMode">
                  <a-radio value="merge">合并模式</a-radio>
                  <a-radio value="overwrite">覆盖模式</a-radio>
                </a-radio-group>
                <div class="mode-hint">
                  <span v-if="restoreMode === 'merge'">合并模式会保留现有数据,仅添加新记录</span>
                  <span v-else class="text-danger">覆盖模式会清空所有数据后恢复</span>
                </div>
              </a-form-item>

              <a-form-item label="选择备份文件">
                <a-upload
                  v-model:file-list="fileList"
                  :before-upload="beforeUpload"
                  :max-count="1"
                  accept=".json"
                >
                  <a-button>
                    <template #icon><UploadOutlined /></template>
                    选择文件
                  </a-button>
                </a-upload>
              </a-form-item>

              <a-form-item>
                <a-button
                  type="primary"
                  size="large"
                  danger
                  :loading="restoring"
                  :disabled="fileList.length === 0"
                  @click="showRestoreConfirm"
                  block
                >
                  <template #icon><CloudUploadOutlined /></template>
                  开始恢复
                </a-button>
              </a-form-item>
            </a-form>

            <a-divider />

            <div class="info-section">
              <h4>恢复说明</h4>
              <ul>
                <li><strong>合并模式：</strong> 仅添加备份中的新数据,不删除现有数据</li>
                <li><strong>覆盖模式：</strong> 清空数据库后完全恢复备份数据</li>
                <li>恢复失败时会自动回滚,不会破坏数据</li>
              </ul>
            </div>
          </div>
        </a-col>
      </a-row>
    </div>
  </Layout>
</template>

<script setup>
import { ref } from 'vue'
import { message, Modal } from 'ant-design-vue'
import {
  DownloadOutlined,
  UploadOutlined,
  CloudUploadOutlined,
} from '@ant-design/icons-vue'
import Layout from '../../components/Layout.vue'
import systemService from '../../services/systemService'

const backupFormat = ref('json')
const backing = ref(false)

const restoreMode = ref('merge')
const restoring = ref(false)
const fileList = ref([])

// 执行备份
const handleBackup = async () => {
  backing.value = true
  try {
    const response = await systemService.backup(backupFormat.value)

    // 创建下载链接
    const blob = new Blob([response.content], { type: 'application/json' })
    const url = window.URL.createObjectURL(blob)
    const link = document.createElement('a')
    link.href = url
    link.download = response.filename
    document.body.appendChild(link)
    link.click()
    document.body.removeChild(link)
    window.URL.revokeObjectURL(url)

    message.success(`备份成功! 共导出 ${response.stats.total_records} 条记录`)
  } catch (error) {
    console.error('备份失败:', error)
    message.error(error.response?.data?.message || '数据备份失败')
  } finally {
    backing.value = false
  }
}

// 文件上传前验证
const beforeUpload = (file) => {
  const isJSON = file.name.endsWith('.json')
  if (!isJSON) {
    message.error('只能上传 JSON 格式的备份文件')
    return false
  }

  const isLt50M = file.size / 1024 / 1024 < 50
  if (!isLt50M) {
    message.error('文件大小不能超过 50MB')
    return false
  }

  return false // 阻止自动上传
}

// 显示恢复确认对话框
const showRestoreConfirm = () => {
  Modal.confirm({
    title: restoreMode.value === 'overwrite' ? '确认覆盖恢复?' : '确认合并恢复?',
    content: restoreMode.value === 'overwrite'
      ? '覆盖模式将清空所有现有数据!此操作不可逆,确定继续吗?'
      : '合并模式将导入备份文件中的数据,确定继续吗?',
    okText: '确认恢复',
    okType: restoreMode.value === 'overwrite' ? 'danger' : 'primary',
    cancelText: '取消',
    onOk: handleRestore
  })
}

// 执行恢复
const handleRestore = async () => {
  if (fileList.value.length === 0) {
    message.warning('请先选择备份文件')
    return
  }

  restoring.value = true
  try {
    const file = fileList.value[0].originFileObj || fileList.value[0]
    const result = await systemService.restore(file, restoreMode.value)

    if (result.success) {
      message.success(
        `恢复成功! 成功导入 ${result.details.success_count} 条记录`
      )
      fileList.value = []

      // 建议用户刷新页面
      Modal.success({
        title: '恢复完成',
        content: '数据已成功恢复,建议刷新页面以查看最新数据',
        okText: '立即刷新',
        onOk: () => window.location.reload()
      })
    } else {
      message.error(result.message || '数据恢复失败')
    }
  } catch (error) {
    console.error('恢复失败:', error)
    message.error(error.response?.data?.message || '数据恢复失败')
  } finally {
    restoring.value = false
  }
}
</script>

<style scoped>
.page-container {
  padding: 24px;
}

.page-header {
  margin-bottom: 24px;
}

.page-title {
  font-size: 24px;
  font-weight: 700;
  color: #111827;
  margin: 0 0 8px 0;
}

.page-subtitle {
  font-size: 14px;
  color: #6b7280;
}

.glass-panel {
  background: rgba(255, 255, 255, 0.7);
  backdrop-filter: blur(20px);
  border-radius: 16px;
  padding: 24px;
  border: 1px solid rgba(255, 255, 255, 0.3);
  height: 100%;
}

.panel-title-section {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
}

.panel-title-section h3 {
  font-size: 18px;
  font-weight: 600;
  color: #111827;
  margin: 0;
}

.mode-hint {
  margin-top: 8px;
  font-size: 13px;
  color: #6b7280;
}

.text-danger {
  color: #ef4444;
  font-weight: 600;
}

.info-section {
  background: #f5f7fa;
  border-radius: 12px;
  padding: 16px;
}

.info-section h4 {
  margin-top: 0;
  margin-bottom: 12px;
  font-size: 14px;
  font-weight: 600;
  color: #374151;
}

.info-section ul {
  margin: 0;
  padding-left: 20px;
}

.info-section li {
  margin-bottom: 8px;
  color: #6b7280;
  font-size: 13px;
  line-height: 1.6;
}

:deep(.ant-upload-list) {
  margin-top: 8px;
}

:deep(.ant-form-item-label > label) {
  font-weight: 500;
  color: #374151;
}
</style>
