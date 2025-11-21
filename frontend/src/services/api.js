import axios from 'axios';
import { useAuthStore } from '../stores/auth';

// 创建 Axios 实例
const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:5000/api',
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// 请求拦截器 - 添加 token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// 响应拦截器 - 处理错误
api.interceptors.response.use(
  (response) => {
    return response;
  },
  (error) => {
    if (error.response) {
      // 服务器返回错误状态码
      if (error.response.status === 401) {
        // Token 过期或无效，清除并跳转登录
        const authStore = useAuthStore();
        authStore.logout();
        window.location.href = '/login';
      }
      return Promise.reject(error.response.data);
    } else if (error.request) {
      // 请求已发送但没有收到响应
      return Promise.reject({
        msg: '网络错误，请检查您的网络连接',
      });
    } else {
      // 其他错误
      return Promise.reject({
        msg: error.message || '请求失败',
      });
    }
  }
);

export default api;
