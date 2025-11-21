/**
 * 操作日志 API 服务
 */
import axios from 'axios'

const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:5000'

const logService = {
  /**
   * 获取操作日志列表
   * @param {Object} params - 查询参数
   * @param {string} params.operation_type - 操作类型筛选
   * @param {string} params.username - 用户名筛选
   * @param {string} params.start_date - 开始日期
   * @param {string} params.end_date - 结束日期
   * @param {number} params.page - 页码
   * @param {number} params.page_size - 每页数量
   * @returns {Promise} 日志列表数据
   */
  getLogs(params = {}) {
    return axios.get(`${API_BASE}/api/logs`, {
      params,
      headers: {
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      }
    }).then(res => res.data)
  }
}

export default logService
