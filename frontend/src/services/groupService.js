import api from './api';

/**
 * 分组相关 API 服务
 */
export default {
  /**
   * 获取所有分组
   * @returns {Promise<Array>} 分组列表
   */
  async getGroups() {
    const response = await api.get('/groups/');
    return response.data;
  },

  /**
   * 获取单个分组详情
   * @param {number} id - 分组ID
   * @returns {Promise<Object>} 分组详情
   */
  async getGroup(id) {
    const response = await api.get(`/groups/${id}`);
    return response.data;
  },

  /**
   * 创建新分组
   * @param {Object} groupData - 分组数据 {name, description}
   * @returns {Promise<Object>} 创建的分组
   */
  async createGroup(groupData) {
    const response = await api.post('/groups/', groupData);
    return response.data;
  },

  /**
   * 更新分组
   * @param {number} id - 分组ID
   * @param {Object} groupData - 分组数据 {name, description}
   * @returns {Promise<Object>} 更新后的分组
   */
  async updateGroup(id, groupData) {
    const response = await api.put(`/groups/${id}`, groupData);
    return response.data;
  },

  /**
   * 删除分组
   * @param {number} id - 分组ID
   * @returns {Promise<Object>} 删除结果
   */
  async deleteGroup(id) {
    const response = await api.delete(`/groups/${id}`);
    return response.data;
  },
};
