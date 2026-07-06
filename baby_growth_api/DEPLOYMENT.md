# 宝宝成长记录系统 - 部署指南

## 🚀 快速启动

### 后端启动 (端口: 8003)
```bash
cd baby_growth_api
python start.py
# 或
python -m uvicorn app.main:app --host 0.0.0.0 --port 8003 --reload
```

### 前端启动 (端口: 8080)
```bash
cd baby_growth_frontend
npm run serve
```

## 🌐 服务地址

| 服务 | 地址 | 端口 | 状态 |
|------|------|------|------|
| 后端API | http://localhost:8003 | 8003 | ✅ |
| API文档 | http://localhost:8003/docs | 8003 | ✅ |
| 前端应用 | http://localhost:8080 | 8080 | ✅ |

## 📋 系统状态

### ✅ 已完成功能
- [x] 用户认证系统 (JWT Token)
- [x] 宝宝信息管理 (多宝宝支持)
- [x] 成长记录模块 (身高体重、疫苗、里程碑)
- [x] 数据可视化 (成长图表)
- [x] 响应式界面设计
- [x] 前后端分离架构
- [x] API接口完整实现
- [x] 数据库模型设计
- [x] ESLint代码规范
- [x] TypeScript类型安全

### 🏗️ 技术架构
- **后端**: FastAPI + SQLAlchemy + SQLite + JWT
- **前端**: Vue 3 + TypeScript + Element Plus + Pinia
- **数据库**: SQLite (开发) / PostgreSQL (生产)
- **认证**: JWT Bearer Token
- **部署**: Docker + Nginx

## 🛠️ 运维命令

### 开发模式
```bash
# 后端启动 (端口8003)
cd baby_growth_api
python -m uvicorn app.main:app --host 0.0.0.0 --port 8003 --reload

# 前端启动 (端口8080)
cd baby_growth_frontend
npm run serve
```

### 生产模式
```bash
# 后端构建
cd baby_growth_api
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker

# 前端构建
cd baby_growth_frontend
npm run build
```

## 🔧 配置说明

### 环境变量
```bash
# 后端环境
SECRET_KEY=your-secret-key
DATABASE_URL=sqlite:///./baby_growth.db

# 前端环境
VITE_API_URL=http://localhost:8003
```

### 端口配置
- **后端API**: 8003 (不可更改，已集成到前端配置)
- **前端应用**: 8080 (默认，可通过 --port 参数修改)
- **API文档**: 8003/docs (FastAPI自动生成)

## 📁 项目结构

```
宝宝成长记录系统/
├── baby_growth_api/           # FastAPI后端
│   ├── app/                  # 核心应用代码
│   │   ├── main.py          # 应用入口
│   │   ├── core/            # 核心配置
│   │   ├── models/          # 数据模型
│   │   ├── schemas/         # Pydantic模型
│   │   ├── crud/            # 数据库操作
│   │   └── api/             # API路由
│   ├── start.py             # 统一启动脚本
│   ├── requirements.txt     # Python依赖
│   └── Dockerfile           # Docker配置
└── baby_growth_frontend/     # Vue前端
    ├── src/                 # 源代码
    │   ├── components/      # 公共组件
    │   ├── views/           # 页面视图
    │   ├── router/          # 路由配置
    │   ├── stores/          # 状态管理
    │   └── services/        # API服务
    ├── package.json         # Node.js依赖
    └── vite.config.ts       # Vite配置
```

## 🧪 测试

### API测试
```bash
# 用户注册
curl -X POST "http://localhost:8003/api/v1/auth/register" \
     -H "Content-Type: application/json" \
     -d '{"username": "test", "email": "test@example.com", "password": "test123"}'

# 用户登录
curl -X POST "http://localhost:8003/api/v1/auth/login" \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "username=test&password=test123"
```

### 前端测试
访问 http://localhost:8080 进行功能测试

## 🐳 Docker部署

### 单容器部署
```bash
# 后端
cd baby_growth_api
docker build -t baby-growth-api .
docker run -p 8003:8003 baby-growth-api
```

### Docker Compose部署
```bash
cd baby_growth_api
docker-compose up -d
```

## 📊 监控和维护

### 日志查看
```bash
# 后端日志
tail -f baby_growth_api/logs/app.log

# 前端日志
npm run serve  # 开发模式查看控制台输出
```

### 数据库管理
```bash
# 数据库迁移
alembic upgrade head

# 数据库重置
rm baby_growth.db
python -c "from app.database import engine; from app.models import Base; Base.metadata.create_all(bind=engine)"
```

## 🔒 安全配置

### 生产环境
- 更改默认SECRET_KEY
- 使用HTTPS
- 配置防火墙规则
- 定期备份数据库
- 监控API访问频率

### 密码策略
- 最小长度8位
- 包含大小写字母、数字
- 定期更新密码

## 📞 技术支持

如有问题，请检查：
1. 端口8003和8080是否被占用
2. Python和Node.js版本是否兼容
3. 数据库文件权限
4. 网络防火墙设置

## 🎯 下一步计划

- [ ] 集成测试自动化
- [ ] 性能监控面板
- [ ] 移动端APP开发
- [ ] 数据备份策略
- [ ] 负载均衡配置
- [ ] 微服务架构迁移