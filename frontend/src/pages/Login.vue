<template>
  <div class="login-container">
    <div class="glass-panel login-card">
      <div class="login-header">
        <div class="logo-icon">
          <TeamOutlined />
        </div>
        <h2 class="welcome-text">欢迎回来</h2>
        <p class="subtitle">登录您的账户以管理通讯录</p>
      </div>

      <a-form
        :model="formState"
        name="login"
        autocomplete="off"
        size="large"
        @finish="onFinish"
        layout="vertical"
      >
        <a-form-item
          name="username"
          :rules="[{ required: true, message: '请输入用户名！' }]"
        >
          <a-input v-model:value="formState.username" placeholder="用户名">
            <template #prefix>
              <UserOutlined class="input-icon" />
            </template>
          </a-input>
        </a-form-item>

        <a-form-item
          name="password"
          :rules="[{ required: true, message: '请输入密码！' }]"
        >
          <a-input-password
            v-model:value="formState.password"
            placeholder="密码"
          >
            <template #prefix>
              <LockOutlined class="input-icon" />
            </template>
          </a-input-password>
        </a-form-item>

        <a-form-item>
          <a-button
            type="primary"
            html-type="submit"
            :loading="loading"
            block
            class="submit-btn"
          >
            登录
          </a-button>
        </a-form-item>

        <div class="form-footer">
          还没有账号？ <router-link to="/register" class="link">立即注册</router-link>
        </div>
      </a-form>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue';
import { useRouter } from 'vue-router';
import { message } from 'ant-design-vue';
import { UserOutlined, LockOutlined, TeamOutlined } from '@ant-design/icons-vue';
import { useAuthStore } from '../stores/auth';
import authService from '../services/authService';

const router = useRouter();
const authStore = useAuthStore();
const loading = ref(false);

const formState = reactive({
  username: '',
  password: '',
});

const onFinish = async (values) => {
  loading.value = true;
  try {
    const response = await authService.login(values.username, values.password);
    // 使用后端返回的完整用户信息（包含 role 字段）
    authStore.login(response.access_token, response.user);
    message.success('登录成功！');
    router.push('/contacts');
  } catch (error) {
    message.error(error.msg || '登录失败，请检查用户名和密码');
  } finally {
    loading.value = false;
  }
};
</script>

<style scoped>
.login-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
  padding: 20px;
}

.login-card {
  width: 100%;
  max-width: 420px;
  padding: 40px;
  background: rgba(255, 255, 255, 0.8);
}

.login-header {
  text-align: center;
  margin-bottom: 32px;
}

.logo-icon {
  width: 48px;
  height: 48px;
  background: #4f46e5;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-size: 24px;
  margin: 0 auto 16px;
  box-shadow: 0 4px 12px rgba(79, 70, 229, 0.3);
}

.welcome-text {
  font-size: 24px;
  font-weight: 700;
  color: #1f2937;
  margin: 0 0 8px;
}

.subtitle {
  color: #6b7280;
  margin: 0;
}

.input-icon {
  color: #9ca3af;
}

.submit-btn {
  height: 44px;
  font-size: 16px;
  border-radius: 8px;
  background: #4f46e5;
  border-color: #4f46e5;
  margin-top: 8px;
}

.submit-btn:hover {
  background: #4338ca;
  border-color: #4338ca;
}

.form-footer {
  text-align: center;
  color: #6b7280;
}

.link {
  color: #4f46e5;
  font-weight: 500;
}

.link:hover {
  color: #4338ca;
  text-decoration: underline;
}
</style>
