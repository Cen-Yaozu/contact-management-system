import { createApp } from 'vue';
import { createPinia } from 'pinia';
import Antd from 'ant-design-vue';
import 'ant-design-vue/dist/reset.css';
import router from './router';
import App from './App.vue';
import { useAuthStore } from './stores/auth';
import { useSystemStore } from './stores/system';

const app = createApp(App);
const pinia = createPinia();

app.use(pinia);
app.use(router);
app.use(Antd);

// 初始化认证状态
const authStore = useAuthStore();
authStore.initialize();

// 初始化系统设置（加载系统名称等配置）
const systemStore = useSystemStore();
systemStore.loadSettings();

app.mount('#app');
