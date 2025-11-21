<template>
  <Layout>
    <div class="page-container">
      <div class="page-header">
        <h2 class="page-title">操作日志</h2>
        <span class="page-subtitle">查看系统所有用户的操作记录</span>
      </div>

      <div class="glass-panel">
        <!-- 筛选条件 -->
        <div class="filter-section">
          <a-space wrap>
            <a-select
              v-model:value="filters.operation_type"
              placeholder="操作类型"
              style="width: 200px"
              allowClear
            >
              <a-select-option value="auth.register">用户注册</a-select-option>
              <a-select-option value="auth.login">用户登录</a-select-option>
              <a-select-option value="contact.create">创建联系人</a-select-option>
              <a-select-option value="contact.update">更新联系人</a-select-option>
              <a-select-option value="contact.delete">删除联系人</a-select-option>
              <a-select-option value="group.create">创建分组</a-select-option>
              <a-select-option value="group.update">更新分组</a-select-option>
              <a-select-option value="group.delete">删除分组</a-select-option>
              <a-select-option value="system.backup">数据备份</a-select-option>
              <a-select-option value="system.restore">数据恢复</a-select-option>
            </a-select>

            <a-input
              v-model:value="filters.username"
              placeholder="用户名"
              style="width: 150px"
              allowClear
            />

            <a-button type="primary" @click="fetchLogs">
              <template #icon><SearchOutlined /></template>
              查询
            </a-button>

            <a-button @click="resetFilters">
              <template #icon><ReloadOutlined /></template>
              重置
            </a-button>
          </a-space>
        </div>

        <!-- 日志表格 -->
        <a-table
          :columns="columns"
          :data-source="logs"
          :pagination="pagination"
          :loading="loading"
          :row-key="record => record.id"
          @change="handleTableChange"
          style="margin-top: 16px"
        >
          <template #bodyCell="{ column, record }">
            <template v-if="column.key === 'created_at'">
              {{ formatDate(record.created_at) }}
            </template>
            <template v-else-if="column.key === 'details'">
              <a-tooltip v-if="record.details && Object.keys(record.details).length > 0">
                <template #title>
                  <pre>{{ JSON.stringify(record.details, null, 2) }}</pre>
                </template>
                <a-tag color="blue">查看详情</a-tag>
              </a-tooltip>
              <span v-else class="text-muted">-</span>
            </template>
          </template>
        </a-table>
      </div>
    </div>
  </Layout>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { message } from 'ant-design-vue'
import { SearchOutlined, ReloadOutlined } from '@ant-design/icons-vue'
import dayjs from 'dayjs'
import Layout from '../../components/Layout.vue'
import logService from '../../services/logService'
import { useSystemStore } from '../../stores/system'

// 使用系统设置
const systemStore = useSystemStore()

// 表格列定义
const columns = [
  {
    title: 'ID',
    dataIndex: 'id',
    key: 'id',
    width: 80
  },
  {
    title: '操作人',
    dataIndex: 'username',
    key: 'username',
    width: 120
  },
  {
    title: '操作类型',
    dataIndex: 'operation_type',
    key: 'operation_type',
    width: 150
  },
  {
    title: '详情',
    dataIndex: 'details',
    key: 'details',
    width: 100
  },
  {
    title: 'IP地址',
    dataIndex: 'ip_address',
    key: 'ip_address',
    width: 150
  },
  {
    title: '操作时间',
    dataIndex: 'created_at',
    key: 'created_at',
    width: 180
  }
]

// 数据状态
const logs = ref([])
const loading = ref(false)
const filters = ref({
  operation_type: undefined,
  username: undefined
})
const pagination = ref({
  current: 1,
  pageSize: systemStore.pageSize, // 使用系统设置的分页大小
  total: 0,
  showSizeChanger: true,
  showQuickJumper: true,
  showTotal: (total) => `共 ${total} 条记录`,
  pageSizeOptions: ['10', '20', '50', '100', '200'] // 分页大小选项
})

// 获取日志数据
const fetchLogs = async () => {
  loading.value = true
  try {
    const params = {
      ...filters.value,
      page: pagination.value.current,
      page_size: pagination.value.pageSize
    }

    // 移除未定义的参数
    Object.keys(params).forEach(key => {
      if (params[key] === undefined || params[key] === '') {
        delete params[key]
      }
    })

    const response = await logService.getLogs(params)
    logs.value = response.logs
    pagination.value.total = response.total
  } catch (error) {
    console.error('获取日志失败:', error)
    message.error(error.response?.data?.message || '获取操作日志失败')
  } finally {
    loading.value = false
  }
}

// 重置筛选条件
const resetFilters = () => {
  filters.value = {
    operation_type: undefined,
    username: undefined
  }
  pagination.value.current = 1
  fetchLogs()
}

// 处理表格变化
const handleTableChange = (pag) => {
  pagination.value.current = pag.current
  pagination.value.pageSize = pag.pageSize
  fetchLogs()
}

// 格式化日期
const formatDate = (dateStr) => {
  return dayjs(dateStr).format('YYYY-MM-DD HH:mm:ss')
}

// 初始化
onMounted(() => {
  fetchLogs()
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

.filter-section {
  padding-bottom: 16px;
  border-bottom: 1px solid rgba(0, 0, 0, 0.06);
}

.text-muted {
  color: #999;
}

:deep(.ant-table) {
  font-size: 14px;
}

:deep(.ant-table-thead > tr > th) {
  background-color: #fafafa;
}
</style>
