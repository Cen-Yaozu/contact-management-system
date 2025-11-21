import api from './api';

/**
 * 统计相关 API 服务
 */
export default {
  /**
   * 获取联系人统计数据
   * @returns {Promise<Object>} 统计数据
   */
  async getStats() {
    const response = await api.get('/stats/');
    return response.data;
  },

  /**
   * 获取即将到来的生日提醒
   * @param {number} days 天数，默认30天
   * @returns {Promise<Array>} 生日列表
   */
  async getBirthdays(days = 30) {
    const response = await api.get('/stats/birthdays', { params: { days } });
    return response.data;
  },
};
