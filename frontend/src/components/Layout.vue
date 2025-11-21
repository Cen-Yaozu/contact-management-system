<template>
  <a-layout class="main-layout">
    <a-layout-sider
      v-model:collapsed="collapsed"
      width="260"
      :collapsed-width="64"
      class="glass-sider"
      collapsible
      :trigger="null"
    >
      <div class="logo-container">
        <div class="logo-icon">
          <img src="/logo.svg" alt="Logo" class="logo-image" />
        </div>
        <span class="logo-text">{{ systemStore.systemName }}</span>
      </div>

      <a-menu
        v-model:selectedKeys="selectedKeys"
        mode="inline"
        class="glass-menu"
        :inline-collapsed="collapsed"
      >
        <a-menu-item key="/contacts" @click="router.push('/contacts')">
          <template #icon><TeamOutlined /></template>
          <span>联系人</span>
        </a-menu-item>
        <!-- 分组管理已合并至联系人页面 -->
        <a-menu-item key="/stats" @click="router.push('/stats')">
          <template #icon><BarChartOutlined /></template>
          <span>数据统计</span>
        </a-menu-item>
        <a-menu-item v-if="isAdmin" key="/system/logs" @click="router.push('/system/logs')">
          <template #icon><FileTextOutlined /></template>
          <span>操作日志</span>
        </a-menu-item>
        <a-menu-item v-if="isAdmin" key="/system/settings" @click="router.push('/system/settings')">
          <template #icon><SettingOutlined /></template>
          <span>系统设置</span>
        </a-menu-item>
        <a-menu-item v-if="isAdmin" key="/system/backup" @click="router.push('/system/backup')">
          <template #icon><DatabaseOutlined /></template>
          <span>数据备份</span>
        </a-menu-item>
      </a-menu>

      <!-- 折叠按钮 -->
      <div class="collapse-trigger" @click="toggleCollapse">
        <MenuFoldOutlined v-if="!collapsed" class="trigger-icon" />
        <MenuUnfoldOutlined v-else class="trigger-icon" />
      </div>
    </a-layout-sider>

    <a-layout class="content-layout">
      <a-layout-header class="glass-header">
        <div class="header-content">
          <h2 class="page-title">{{ getPageTitle() }}</h2>
          
          <div class="user-section">
            <a-dropdown placement="bottomRight" :trigger="['click']">
              <div class="user-profile">
                <a-avatar :size="40" class="user-avatar">
                  <template #icon><UserOutlined /></template>
                </a-avatar>
                <div class="user-details">
                  <span class="username">{{ authStore.user?.username || 'User' }}</span>
                  <span class="role">{{ authStore.user?.role === 'admin' ? '管理员' : '普通用户' }}</span>
                </div>
              </div>
              <template #overlay>
                <a-menu class="user-menu">
                  <a-menu-item key="profile">
                    <UserOutlined /> 个人中心
                  </a-menu-item>
                  <a-menu-divider />
                  <a-menu-item key="logout" @click="handleLogout" danger>
                    <LogoutOutlined /> 退出登录
                  </a-menu-item>
                </a-menu>
              </template>
            </a-dropdown>
          </div>
        </div>
      </a-layout-header>

      <a-layout-content class="main-content">
        <div class="content-wrapper">
          <slot />
        </div>
      </a-layout-content>
    </a-layout>
  </a-layout>
</template>

<script setup>
import { ref, watch, computed } from 'vue';
import { useRouter, useRoute } from 'vue-router';
import { useAuthStore } from '../stores/auth';
import { useSystemStore } from '../stores/system';
import {
  UserOutlined,
  TeamOutlined,
  BarChartOutlined,
  LogoutOutlined,
  FolderOutlined,
  MenuFoldOutlined,
  MenuUnfoldOutlined,
  FileTextOutlined,
  SettingOutlined,
  DatabaseOutlined,
} from '@ant-design/icons-vue';

const router = useRouter();
const route = useRoute();
const authStore = useAuthStore();
const systemStore = useSystemStore();

const selectedKeys = ref([route.path]);
const collapsed = ref(false);

// 检查是否为管理员
const isAdmin = computed(() => {
  return authStore.user?.role === 'admin';
});

watch(
  () => route.path,
  (newPath) => {
    selectedKeys.value = [newPath];
  }
);

const toggleCollapse = () => {
  collapsed.value = !collapsed.value;
};

const getPageTitle = () => {
  switch (route.path) {
    case '/contacts': return '联系人列表';
    case '/groups': return '分组管理';
    case '/stats': return '数据统计';
    case '/system/logs': return '操作日志';
    case '/system/settings': return '系统设置';
    case '/system/backup': return '数据备份';
    default: return '通讯录管理';
  }
};

const handleLogout = () => {
  authStore.logout();
  router.push('/login');
};
</script>

<style scoped>
.main-layout {
  min-height: 100vh;
  background: transparent; /* Let body gradient show through */
}

/* Sidebar Styling */
.glass-sider {
  background: rgba(255, 255, 255, 0.6) !important;
  backdrop-filter: blur(20px);
  border-right: 1px solid rgba(255, 255, 255, 0.3);
  transition: all 0.3s ease;
  position: relative;
}

.logo-container {
  height: 80px;
  display: flex;
  align-items: center;
  padding: 0 24px;
  gap: 12px;
  transition: all 0.3s ease;
}



.logo-icon {
  width: 40px;
  height: 40px;
  flex-shrink: 0; /* Prevent compression */
  background: #4f46e5;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-size: 20px;
  box-shadow: 0 4px 12px rgba(79, 70, 229, 0.3);
}

.logo-image {
  width: 100%;
  height: 100%;
  object-fit: contain;
  padding: 6px;
}

.logo-text {
  font-size: 18px;
  font-weight: 700;
  color: #111827;
  opacity: 1;
  max-width: 200px;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  white-space: nowrap;
  overflow: hidden;
}

.glass-menu {
  background: transparent;
  border-right: none;
  padding: 16px;
  padding-bottom: 80px; /* Prevent overlap with collapse trigger */
}

:deep(.ant-menu-item) {
  border-radius: 12px;
  margin-bottom: 8px;
  color: #4b5563;
  height: 48px;
  line-height: 48px;
}

:deep(.ant-menu-item-selected) {
  background: rgba(79, 70, 229, 0.1);
  color: #4f46e5;
  font-weight: 600;
}

:deep(.ant-menu-item::after) {
  display: none; /* Remove default right border */
}

/* Header Styling */
.content-layout {
  background: transparent;
}

.glass-header {
  background: transparent;
  padding: 0 32px;
  height: 80px;
  line-height: 80px;
}

.header-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
  height: 100%;
}

.page-title {
  font-size: 24px;
  margin: 0;
  color: #111827;
}

.user-profile {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 6px 12px;
  background: rgba(255, 255, 255, 0.5);
  border-radius: 30px;
  cursor: pointer;
  transition: all 0.3s ease;
  border: 1px solid rgba(255, 255, 255, 0.5);
}

.user-profile:hover {
  background: rgba(255, 255, 255, 0.8);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
}

.user-avatar {
  background: #4f46e5;
}

.user-details {
  display: flex;
  flex-direction: column;
  line-height: 1.2;
  margin-right: 8px;
}

.username {
  font-weight: 600;
  font-size: 14px;
  color: #1f2937;
}

.role {
  font-size: 12px;
  color: #6b7280;
}

/* Main Content */
.main-content {
  padding: 0 32px 32px 32px;
  overflow-y: auto;
}

.content-wrapper {
  /* No background here, let individual pages define their containers or use transparent */
  min-height: 100%;
}

/* Collapse Trigger Button */
.collapse-trigger {
  position: absolute;
  bottom: 24px;
  left: 50%;
  transform: translateX(-50%);
  width: 40px;
  height: 40px;
  background: rgba(255, 255, 255, 0.9);
  border-radius: 10px;
  display: flex;
  z-index: 100;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.3s ease;
  border: 1px solid rgba(79, 70, 229, 0.2);
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
}

.collapse-trigger:hover {
  background: rgba(79, 70, 229, 0.1);
  border-color: #4f46e5;
  box-shadow: 0 4px 12px rgba(79, 70, 229, 0.2);
}

.trigger-icon {
  font-size: 16px;
  color: #4f46e5;
  transition: all 0.3s ease;
}

.collapse-trigger:hover .trigger-icon {
  transform: scale(1.1);
}

/* Collapsed State Adjustments */
:deep(.ant-layout-sider-collapsed) .logo-container {
  padding: 0 12px;
  justify-content: center;
}

:deep(.ant-layout-sider-collapsed) .logo-text {
  opacity: 0;
  max-width: 0;
  margin: 0;
}

:deep(.ant-layout-sider-collapsed) .glass-menu {
  padding: 8px 12px; /* Match logo container padding (12px) for perfect alignment */
}

:deep(.ant-layout-sider-collapsed .ant-menu-item) {
  padding: 0 !important;
  width: 40px !important;
  height: 40px !important;
  line-height: 40px !important;
  margin: 0 auto 8px auto !important;
  display: flex !important;
  align-items: center;
  justify-content: center;
  border-radius: 12px;
}

/* Explicitly hide text to prevent it from pushing the icon out */
:deep(.ant-layout-sider-collapsed .ant-menu-item .ant-menu-title-content),
:deep(.ant-layout-sider-collapsed .ant-menu-item span:not(.anticon)) {
  display: none !important;
}

:deep(.ant-layout-sider-collapsed .ant-menu-item .anticon) {
  font-size: 20px; /* Increase icon size slightly for better visibility */
  line-height: 1;
  margin: 0 !important; /* Ensure no margin pushes it */
}
</style>
