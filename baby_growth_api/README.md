# 宝宝成长记录系统

## 项目概述

这是一个基于 Vue.js + FastAPI 的宝宝成长记录系统，帮助家长记录和追踪宝宝的成长历程。

## 技术栈

### 后端
- FastAPI - 高性能异步框架
- SQLAlchemy - ORM框架
- SQLite/PostgreSQL - 数据库
- JWT - 身份认证
- Alembic - 数据库迁移

### 前端
- Vue 3 + TypeScript
- Element Plus - UI组件库
- Pinia - 状态管理
- Vue Router - 路由管理

## 快速开始

### 后端启动
```bash
cd baby_growth_api
python -m uvicorn app.main:app --host 0.0.0.0 --port 8003 --reload
```

### 前端启动
```bash
cd baby_growth_frontend
npm run serve
```

## 服务地址

- 后端API: http://localhost:8003
- API文档: http://localhost:8003/docs
- 前端应用: http://localhost:8080

## 项目结构

```
baby_growth_api/           # FastAPI后端
├── app/
│   ├── main.py           # 应用入口
│   ├── core/             # 核心配置
│   ├── models/           # 数据模型
│   ├── schemas/          # Pydantic模型
│   ├── crud/             # 数据库操作
│   └── api/              # API路由
├── alembic/              # 数据库迁移
└── requirements.txt      # Python依赖

baby_growth_frontend/      # Vue前端
├── src/
│   ├── components/       # 公共组件
│   ├── views/            # 页面视图
│   ├── router/           # 路由配置
│   ├── stores/           # 状态管理
│   └── services/         # API服务
└── package.json          # Node.js依赖
```

## 核心功能

- 用户认证系统（注册/登录/JWT）
- 宝宝信息管理（多宝宝支持）
- 成长记录（身高体重、疫苗、里程碑）
- 数据可视化（成长图表）
- 响应式界面设计

## API接口

### 认证接口
- POST /api/v1/auth/register - 用户注册
- POST /api/v1/auth/login - 用户登录

### 宝宝接口
- GET /api/v1/babies - 获取宝宝列表
- POST /api/v1/babies - 创建宝宝信息
- GET /api/v1/babies/{id} - 获取宝宝详情
- PUT /api/v1/babies/{id} - 更新宝宝信息
- DELETE /api/v1/babies/{id} - 删除宝宝信息

### 成长记录接口
- GET /api/v1/records - 获取成长记录列表
- POST /api/v1/records - 创建成长记录
- GET /api/v1/records/{id} - 获取成长记录详情
- PUT /api/v1/records/{id} - 更新成长记录
- DELETE /api/v1/records/{id} - 删除成长记录

### 疫苗记录接口
- GET /api/v1/vaccinations - 获取疫苗记录列表
- POST /api/v1/vaccinations - 创建疫苗记录
- GET /api/v1/vaccinations/{id} - 获取疫苗记录详情
- PUT /api/v1/vaccinations/{id} - 更新疫苗记录
- DELETE /api/v1/vaccinations/{id} - 删除疫苗记录

## 部署

### Docker部署
```bash
# 后端
cd baby_growth_api
docker build -t baby-growth-api .
docker run -p 8003:8003 baby-growth-api

# 前端
cd baby_growth_frontend
npm run build
# 将dist目录部署到Web服务器
```

### 生产环境
- 使用Gunicorn运行FastAPI应用
- 使用Nginx作为反向代理
- 配置SSL证书
- 使用PostgreSQL数据库