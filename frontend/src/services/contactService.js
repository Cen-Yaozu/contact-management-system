import api from './api';

export default {
  // 获取联系人列表
  async getContacts(params = {}) {
    const response = await api.get('/contacts/', { params });
    return response.data;
  },

  // 获取单个联系人
  async getContact(id) {
    const response = await api.get(`/contacts/${id}`);
    return response.data;
  },

  // 创建联系人
  async createContact(contactData) {
    const response = await api.post('/contacts/', contactData);
    return response.data;
  },

  // 更新联系人
  async updateContact(id, contactData) {
    const response = await api.put(`/contacts/${id}`, contactData);
    return response.data;
  },

  // 删除联系人
  async deleteContact(id) {
    const response = await api.delete(`/contacts/${id}`);
    return response.data;
  },

  // 导出联系人
  async exportContacts() {
    const response = await api.get('/contacts/export', {
      responseType: 'blob',
    });
    return response.data;
  },

  // 导入联系人
  async importContacts(file) {
    const formData = new FormData();
    formData.append('file', file);
    const response = await api.post('/contacts/import', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return response.data;
  },
};
