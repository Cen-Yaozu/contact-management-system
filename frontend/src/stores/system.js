import { defineStore } from 'pinia'
import { ref } from 'vue'
import axios from 'axios'

const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:5000'

export const useSystemStore = defineStore('system', () => {
  // 系统设置状态
  const systemName = ref('通讯管理系统') // 默认值
  const pageSize = ref(20) // 默认分页大小
  const loading = ref(false)

  // 加载系统设置
  const loadSettings = async () => {
    loading.value = true
    try {
      // 获取系统设置（不需要认证，所有用户都能看）
      const response = await axios.get(`${API_BASE}/api/system/settings/public`)

      // 解析设置
      if (Array.isArray(response.data)) {
        response.data.forEach(setting => {
          switch (setting.key) {
            case 'system_name':
              systemName.value = setting.value
              break
            case 'page_size':
              pageSize.value = parseInt(setting.value)
              break
          }
        })
      }

      // 更新浏览器标题
      document.title = systemName.value

      console.log('系统设置已加载:', {
        systemName: systemName.value,
        pageSize: pageSize.value
      })
    } catch (error) {
      console.error('加载系统设置失败:', error)
      // 失败时使用默认值，不影响应用启动
    } finally {
      loading.value = false
    }
  }

  return {
    systemName,
    pageSize,
    loading,
    loadSettings
  }
})
