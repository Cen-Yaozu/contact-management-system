import { createRouter, createWebHistory } from 'vue-router';
import { useAuthStore } from '../stores/auth';

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('../pages/Login.vue'),
    meta: { requiresAuth: false },
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('../pages/Register.vue'),
    meta: { requiresAuth: false },
  },
  {
    path: '/contacts',
    name: 'Contacts',
    component: () => import('../pages/ContactList.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/groups',
    name: 'Groups',
    component: () => import('../pages/GroupList.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/stats',
    name: 'Stats',
    component: () => import('../pages/StatsPage.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/system/logs',
    name: 'SystemLogs',
    component: () => import('../pages/system/SystemLogs.vue'),
    meta: { requiresAuth: true, requiresAdmin: true },
  },
  {
    path: '/system/settings',
    name: 'SystemSettings',
    component: () => import('../pages/system/SystemSettings.vue'),
    meta: { requiresAuth: true, requiresAdmin: true },
  },
  {
    path: '/system/backup',
    name: 'DataBackup',
    component: () => import('../pages/system/DataBackup.vue'),
    meta: { requiresAuth: true, requiresAdmin: true },
  },
  {
    path: '/',
    redirect: '/contacts',
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

// 路由守卫
router.beforeEach((to, from, next) => {
  const authStore = useAuthStore();

  if (to.meta.requiresAuth && !authStore.isAuthenticated) {
    next('/login');
  } else if (to.meta.requiresAdmin && authStore.user?.role !== 'admin') {
    // 需要管理员权限但用户不是管理员
    next('/contacts');
  } else if (
    (to.path === '/login' || to.path === '/register') &&
    authStore.isAuthenticated
  ) {
    next('/contacts');
  } else {
    next();
  }
});

export default router;
