<template>
  <div class="register-container">
    <div class="glass-panel register-card">
      <div class="register-header">
        <div class="logo-icon">
          <UserAddOutlined />
        </div>
        <h2 class="welcome-text">创建账户</h2>
        <p class="subtitle">加入我们，开始高效管理您的通讯录</p>
      </div>

      <a-form
        :model="formState"
        name="register"
        autocomplete="off"
        size="large"
        @finish="onFinish"
        layout="vertical"
      >
        <a-form-item
          name="username"
          :rules="[
            { required: true, message: '请输入用户名！' },
            { min: 3, message: '用户名至少3个字符！' },
          ]"
        >
          <a-input v-model:value="formState.username" placeholder="用户名">
            <template #prefix>
              <UserOutlined class="input-icon" />
            </template>
          </a-input>
        </a-form-item>

        <a-form-item
          name="password"
          :rules="[
            { required: true, message: '请输入密码！' },
            { min: 6, message: '密码至少6个字符！' },
          ]"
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

        <a-form-item
          name="confirm"
          :rules="[
            { required: true, message: '请确认密码！' },
            { validator: validateConfirm },
          ]"
        >
          <a-input-password
            v-model:value="formState.confirm"
            placeholder="确认密码"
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
            注册
          </a-button>
        </a-form-item>

        <div class="form-footer">
          已有账号？ <router-link to="/login" class="link">立即登录</router-link>
        </div>
      </a-form>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue';
import { useRouter } from 'vue-router';
import { message } from 'ant-design-vue';
import { UserOutlined, LockOutlined, UserAddOutlined } from '@ant-design/icons-vue';
import authService from '../services/authService';

const router = useRouter();
const loading = ref(false);

const formState = reactive({
  username: '',
  password: '',
  confirm: '',
});

const validateConfirm = async (_rule, value) => {
  if (!value || formState.password === value) {
    return Promise.resolve();
  }
  return Promise.reject('两次输入的密码不一致！');
};

const onFinish = async (values) => {
  loading.value = true;
  try {
    await authService.register(values.username, values.password);
    message.success('注册成功！请登录');
    router.push('/login');
  } catch (error) {
    message.error(error.msg || '注册失败，请重试');
  } finally {
    loading.value = false;
  }
};
</script>

<style scoped>
.register-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
  padding: 20px;
}

.register-card {
  width: 100%;
  max-width: 420px;
  padding: 40px;
  background: rgba(255, 255, 255, 0.8);
}

.register-header {
  text-align: center;
  margin-bottom: 32px;
}

.logo-icon {
  width: 48px;
  height: 48px;
  background: linear-gradient(135deg, #ec4899 0%, #4f46e5 100%);
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-size: 24px;
  margin: 0 auto 16px;
  box-shadow: 0 4px 12px rgba(236, 72, 153, 0.3);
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
  background: #ec4899;
  border-color: #ec4899;
  margin-top: 8px;
}

.submit-btn:hover {
  background: #db2777;
  border-color: #db2777;
}

.form-footer {
  text-align: center;
  color: #6b7280;
}

.link {
  color: #ec4899;
  font-weight: 500;
}

.link:hover {
  color: #db2777;
  text-decoration: underline;
}
</style>
