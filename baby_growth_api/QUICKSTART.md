# 宝宝成长记录系统 - 快速启动指南

## 🚀 立即开始

### 1. 启动服务器

如果遇到端口占用问题，请使用以下命令：

```bash
# 启动API服务器 (自动查找可用端口)
python start_api_fixed.py
```

服务器启动后会自动显示访问地址，例如：
- API文档: http://localhost:8001/docs
- API调试: http://localhost:8001/redoc  
- 主页: http://localhost:8001/

### 2. 登录系统

使用默认管理员账户：
- **用户名**: admin
- **密码**: admin123

### 3. 测试API

在另一个终端中运行API测试：

```bash
python test_auth.py
```

## 🔧 故障排除

### 端口占用问题
如果遇到 "以访问权限不允许的方式访问套接字" 错误：

1. **使用端口修复版**：
   ```bash
   python start_api_fixed.py
   ```

2. **手动选择其他端口**：
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8001
   ```

3. **检查端口占用**：
   ```bash
   netstat -an | findstr :8001
   ```

### 模块导入错误
确保在正确的目录中运行：
```bash
cd baby_growth_api
python start_api_fixed.py
```

### 权限问题
- Windows: 以管理员身份运行命令提示符
- Linux/Mac: 使用 `sudo` 或切换到有权限的用户

## 📋 功能演示

启动成功后，您可以测试以下功能：

### 用户认证
1. 访问API文档: `http://localhost:800X/docs`
2. 使用 `POST /auth/register` 注册新用户
3. 使用 `POST /auth/login/access-token` 登录

### 宝宝管理
1. `GET /babies/` - 查看所有宝宝
2. `POST /babies/` - 添加新宝宝
3. `PUT /babies/{id}` - 更新宝宝信息

### 成长记录
1. `GET /records/` - 查看成长记录
2. `POST /records/` - 添加成长记录
3. `GET /records/chart/{baby_id}` - 查看生长曲线

## 🐳 Docker部署

如果本地启动有问题，可以使用Docker：

```bash
# 构建和启动
docker-compose up -d

# 查看日志
docker-compose logs -f

# 停止服务
docker-compose down
```

## 📞 获取帮助

如果仍然遇到问题，请检查：
1. Python版本是否为3.8+
2. 所有依赖是否正确安装
3. 数据库文件是否存在 (`baby_growth.db`)
4. 防火墙是否阻止端口访问

---

🎉 祝您使用愉快！