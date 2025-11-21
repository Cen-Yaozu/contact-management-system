# 联系人管理系统 - 前端

基于 Vue 3 + Vite 的现代化前端应用。

## 技术栈

- **框架**: Vue 3 (Composition API)
- **构建工具**: Vite 5
- **路由**: Vue Router 4
- **状态管理**: Pinia
- **UI 组件库**: Ant Design Vue 4
- **HTTP 客户端**: Axios
- **日期处理**: Day.js
- **代码规范**: ESLint + Prettier

## 快速开始

### 安装依赖
```bash
npm install
```

### 开发模式
```bash
npm run dev
```

### 生产构建
```bash
npm run build
```

## 项目结构

```
src/
├── components/          # 可复用组件
├── pages/              # 页面组件
├── services/           # API 服务
├── stores/             # Pinia 状态管理
├── router/             # 路由配置
├── utils/              # 工具函数
├── App.vue             # 根组件
└── main.js             # 应用入口
```

## 环境配置

复制 `.env.example` 为 `.env` 并配置:

```
VITE_API_BASE_URL=http://localhost:5000/api
```

## 功能特性

- ✅ 用户认证(登录/注册)
- ✅ 联系人 CRUD
- ✅ 搜索与筛选
- ✅ 分组管理
- ✅ 导入导出 CSV
- ✅ 数据统计

详见项目根目录 README.md
