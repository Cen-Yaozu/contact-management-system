import api from './api';

export default {
  // 用户注册
  async register(username, password) {
    const response = await api.post('/auth/register', {
      username,
      password,
    });
    return response.data;
  },

  // 用户登录
  async login(username, password) {
    const response = await api.post('/auth/login', {
      username,
      password,
    });
    return response.data;
  },
};
