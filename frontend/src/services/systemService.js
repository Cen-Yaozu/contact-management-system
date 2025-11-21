/**
 * 系统管理 API 服务
 */
import axios from 'axios'

const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:5000'

const systemService = {
  /**
   * 获取所有系统设置
   * @returns {Promise} 系统设置列表
   */
  getSettings() {
    return axios.get(`${API_BASE}/api/system/settings`, {
      headers: {
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      }
    }).then(res => res.data)
  },

  /**
   * 批量更新系统设置
   * @param {Array} settings - 设置数组 [{key, value}, ...]
   * @returns {Promise} 更新结果
   */
  updateSettings(settings) {
    return axios.put(`${API_BASE}/api/system/settings`, {
      settings
    }, {
      headers: {
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      }
    }).then(res => res.data)
  },

  /**
   * 执行数据备份
   * @param {string} format - 备份格式 ('json' 或 'sql')
   * @returns {Promise} 备份结果
   */
  backup(format = 'json') {
    return axios.post(`${API_BASE}/api/system/backup`, {
      format
    }, {
      headers: {
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      }
    }).then(res => res.data)
  },

  /**
   * 执行数据恢复
   * @param {File} file - 备份文件
   * @param {string} mode - 恢复模式 ('overwrite' 或 'merge')
   * @returns {Promise} 恢复结果
   */
  restore(file, mode = 'merge') {
    const formData = new FormData()
    formData.append('file', file)
    formData.append('mode', mode)

    return axios.post(`${API_BASE}/api/system/restore`, formData, {
      headers: {
        'Authorization': `Bearer ${localStorage.getItem('token')}`,
        'Content-Type': 'multipart/form-data'
      }
    }).then(res => res.data)
  }
}

export default systemService
