# 宝宝成长记录系统 - 前端

## 🚀 项目概述

这是宝宝成长记录系统的前端部分，基于 Vue 3 + TypeScript 构建。

## 🛠️ 技术栈

- **框架**: Vue 3 + Composition API
- **语言**: TypeScript
- **UI组件**: Element Plus
- **状态管理**: Pinia
- **路由**: Vue Router 4
- **构建工具**: Vite
- **代码规范**: ESLint

## 🌐 服务配置

### 开发环境
```bash
# 启动开发服务器 (默认端口: 8080)
npm run serve

# 指定端口启动
npm run serve -- --port 3000
```

### 生产环境
```bash
# 构建生产版本
npm run build

# 预览构建结果
npm run preview
```

## 📋 端口配置

| 环境 | 端口 | 说明 |
|------|------|------|
| 开发模式 | 8080 | 主开发服务器 |
| 备用端口 | 8081 | 热重载开发服务器 |
| 生产模式 | 80/443 | Nginx代理端口 |

## 🏗️ 项目结构

```
src/
├── assets/          # 静态资源
├── components/      # 公共组件
│   ├── common/      # 通用组件
│   ├── layout/      # 布局组件
│   └── business/    # 业务组件
├── views/           # 页面视图
│   ├── auth/        # 认证相关
│   ├── dashboard/   # 仪表板
│   ├── baby/        # 宝宝管理
│   ├── records/     # 成长记录
│   └── vaccination/ # 疫苗管理
├── router/          # 路由配置
├── stores/          # 状态管理
├── services/        # API服务
├── types/           # TypeScript类型
└── utils/           # 工具函数
```

## 🔗 API配置

### 开发环境
```typescript
// src/services/api.ts
const API_BASE_URL = 'http://localhost:8003'
```

### 生产环境
```typescript
// src/services/api.ts
const API_BASE_URL = process.env.VITE_API_URL || 'https://your-api-domain.com'
```

## 🎨 UI组件

### 主要组件
- **Login.vue** - 登录页面
- **Register.vue** - 注册页面
- **Dashboard.vue** - 主控制面板
- **BabyProfile.vue** - 宝宝档案
- **GrowthRecords.vue** - 成长记录
- **VaccinationRecords.vue** - 疫苗记录

### 组件特性
- 响应式设计
- 响应式布局
- 暗黑模式支持
- 移动端优化

## 📱 响应式设计

### 断点配置
```scss
// 移动端: < 768px
// 平板端: 768px - 1024px
// 桌面端: > 1024px
```

### 适配特性
- 移动端导航栏
- 触摸友好的交互
- 自适应布局
- 图片自适应

## 🔒 认证系统

### 登录流程
1. 用户输入用户名/密码
2. 调用后端 `/api/v1/auth/login` 接口
3. 获取JWT Token
4. 存储到localStorage
5. 更新Pinia状态

### 路由守卫
```typescript
// 需要认证的页面
const routes = [
  {
    path: '/dashboard',
    component: Dashboard,
    meta: { requiresAuth: true }
  }
]
```

## 🧪 开发指南

### 代码规范
```bash
# ESLint检查
npm run lint

# 自动修复
npm run lint -- --fix
```

### 类型检查
```bash
# TypeScript类型检查
npm run type-check
```

### 开发调试
```bash
# 启动开发服务器
npm run serve

# 查看控制台输出
# 按F12打开开发者工具
```

## 🚀 部署

### 静态文件部署
```bash
# 构建生产版本
npm run build

# dist目录包含所有静态文件
# 部署到Nginx、Apache或CDN
```

### Docker部署
```dockerfile
# Dockerfile
FROM node:18-alpine
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build
EXPOSE 8080
CMD ["npm", "run", "serve"]
```

## 📊 性能优化

### 构建优化
- 代码分割
- 懒加载
- Tree Shaking
- 资源压缩

### 运行时优化
- 虚拟滚动（大列表）
- 防抖节流（搜索）
- 图片懒加载
- 缓存策略

## 🔧 环境配置

### 环境变量
```bash
# .env.development
VITE_API_URL=http://localhost:8003
VITE_APP_TITLE=宝宝成长记录系统

# .env.production
VITE_API_URL=https://api.baby-growth.com
VITE_APP_TITLE=宝宝成长记录系统
```

## 🐛 常见问题

### Q: 开发服务器启动失败？
A: 检查端口8080是否被占用，可使用 `npm run serve -- --port 3000`

### Q: API请求失败？
A: 确认后端服务运行在 http://localhost:8003

### Q: 类型错误？
A: 运行 `npm run type-check` 检查TypeScript类型

### Q: ESLint报错？
A: 运行 `npm run lint -- --fix` 自动修复

## 📞 技术支持

如有问题，请检查：
1. Node.js版本 >= 16
2. npm版本 >= 8
3. 后端服务是否正常运行
4. 网络连接是否正常
5. 浏览器控制台错误信息

## 🎯 下一步计划

- [ ] PWA支持
- [ ] 离线缓存
- [ ] 推送通知
- [ ] 国际化支持
- [ ] 主题切换
- [ ] 性能监控