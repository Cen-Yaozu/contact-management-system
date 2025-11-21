<template>
  <Layout>
    <div class="page-container">
      <div class="page-header">
        <h2 class="page-title">系统设置</h2>
        <span class="page-subtitle">配置系统参数和行为</span>
      </div>

      <div class="glass-panel">
        <a-form
          :model="formData"
          layout="vertical"
          @finish="handleSubmit"
        >
          <a-row :gutter="24">
            <a-col :span="12">
              <a-form-item
                label="系统名称"
                name="system_name"
                :rules="[{ required: true, message: '请输入系统名称' }, { max: 100, message: '长度不能超过100字符' }]"
              >
                <a-input
                  v-model:value="formData.system_name"
                  placeholder="输入系统显示名称"
                />
              </a-form-item>
            </a-col>

            <a-col :span="12">
              <a-form-item
                label="分页大小"
                name="page_size"
                :rules="[
                  { required: true, message: '请输入分页大小' },
                  { type: 'number', min: 10, max: 500, message: '必须是10-500之间的整数', transform: (value) => Number(value) }
                ]"
              >
                <a-input-number
                  v-model:value="formData.page_size"
                  :min="10"
                  :max="500"
                  placeholder="10-500"
                  style="width: 100%"
                />
                <div class="field-hint">列表默认每页显示的记录数</div>
              </a-form-item>
            </a-col>
          </a-row>


          <a-form-item style="margin-top: 24px; margin-bottom: 0">
            <a-space>
              <a-button type="primary" html-type="submit" :loading="saving">
                <template #icon><SaveOutlined /></template>
                保存设置
              </a-button>
              <a-button @click="resetForm">
                <template #icon><ReloadOutlined /></template>
                重置
              </a-button>
            </a-space>
          </a-form-item>
        </a-form>

        <a-divider />

        <div class="info-section">
          <h4>设置说明</h4>
          <ul>
            <li><strong>系统名称：</strong>显示在侧边栏 logo 和浏览器标题，修改后立即生效</li>
            <li><strong>分页大小：</strong>作为列表的默认每页显示数量（如：操作日志），修改后对新打开的页面生效</li>
          </ul>

          <a-alert
            message="提示"
            description="修改系统名称后会立即更新；修改分页大小后，需要重新访问列表页面才会使用新的分页大小。"
            type="info"
            show-icon
            style="margin-top: 16px"
          />
        </div>
      </div>
    </div>
  </Layout>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { message, Modal } from 'ant-design-vue'
import { SaveOutlined, ReloadOutlined } from '@ant-design/icons-vue'
import Layout from '../../components/Layout.vue'
import systemService from '../../services/systemService'
import { useSystemStore } from '../../stores/system'

const loading = ref(false)
const saving = ref(false)
const systemStore = useSystemStore()

const formData = reactive({
  system_name: '',
  page_size: 100
})

// 原始数据备份
const originalSettings = {}

// 获取系统设置
const fetchSettings = async () => {
  loading.value = true
  try {
    const settings = await systemService.getSettings()

    // 将设置数组转换为键值对
    settings.forEach(setting => {
      const value = setting.key === 'page_size'
        ? parseInt(setting.value)
        : setting.value

      formData[setting.key] = value
      originalSettings[setting.key] = value
    })
  } catch (error) {
    console.error('获取系统设置失败:', error)
    message.error(error.response?.data?.message || '获取系统设置失败')
  } finally {
    loading.value = false
  }
}

// 提交表单
const handleSubmit = async () => {
  saving.value = true
  try {
    const settings = Object.keys(formData).map(key => ({
      key,
      value: String(formData[key])
    }))

    await systemService.updateSettings(settings)
    message.success('系统设置已更新')

    // 更新原始数据
    Object.assign(originalSettings, formData)

    // 重新加载系统设置，使修改立即生效
    await systemStore.loadSettings()

    // 提示用户某些修改可能需要刷新页面
    if (formData.system_name !== systemStore.systemName) {
      Modal.info({
        title: '提示',
        content: '系统名称已更新，侧边栏和浏览器标题已自动更新。',
        okText: '知道了'
      })
    }

    if (formData.page_size !== systemStore.pageSize) {
      Modal.info({
        title: '提示',
        content: '分页大小已更新，新打开的列表页面将使用新的分页大小。',
        okText: '知道了'
      })
    }
  } catch (error) {
    console.error('更新系统设置失败:', error)
    message.error(error.response?.data?.message || '更新系统设置失败')
  } finally {
    saving.value = false
  }
}

// 重置表单
const resetForm = () => {
  Object.assign(formData, originalSettings)
  message.info('已重置为上次保存的值')
}

// 初始化
onMounted(() => {
  fetchSettings()
})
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
}

.field-hint {
  margin-top: 4px;
  font-size: 12px;
  color: #9ca3af;
}

.info-section {
  background: #f5f7fa;
  border-radius: 12px;
  padding: 20px;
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

:deep(.ant-form-item-label > label) {
  font-weight: 500;
  color: #374151;
}
</style>
