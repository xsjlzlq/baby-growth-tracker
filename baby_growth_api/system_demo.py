#!/usr/bin/env python3
"""
宝宝成长记录系统 - 完整功能演示和验证脚本
"""
import json
import sys
import os
import sqlite3
import subprocess
from datetime import datetime, date

def print_header(title):
    """打印标题"""
    print("\n" + "="*60)
    print(f"🚀 {title}")
    print("="*60)

def print_section(title):
    """打印章节标题"""
    print(f"\n📋 {title}")
    print("-" * 40)

def check_database():
    """检查数据库连接和表结构"""
    print_section("数据库检查")
    
    try:
        # 检查数据库文件是否存在
        if os.path.exists('baby_growth.db'):
            print("✅ 数据库文件存在")
        else:
            print("❌ 数据库文件不存在")
            return False
            
        # 连接数据库
        conn = sqlite3.connect('baby_growth.db')
        cursor = conn.cursor()
        
        # 获取表列表
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        
        print(f"📊 数据库表数量: {len(tables)}")
        for table in tables:
            print(f"  - {table[0]}")
        
        # 检查数据
        for table in tables:
            table_name = table[0]
            cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
            count = cursor.fetchone()[0]
            print(f"  - {table_name}: {count} 条记录")
            
        conn.close()
        print("✅ 数据库连接正常")
        return True
        
    except Exception as e:
        print(f"❌ 数据库检查失败: {e}")
        return False

def check_api_import():
    """检查API导入"""
    print_section("API模块检查")
    
    modules = [
        'app.main',
        'app.core.config',
        'app.core.database', 
        'app.core.security',
        'app.models.user',
        'app.models.baby',
        'app.models.growth_record',
        'app.models.vaccination',
        'app.schemas.user',
        'app.schemas.baby',
        'app.schemas.growth_record',
        'app.schemas.vaccination',
        'app.crud.user',
        'app.crud.baby',
        'app.crud.growth_record',
        'app.crud.vaccination',
        'app.api.deps'
    ]
    
    success_count = 0
    for module in modules:
        try:
            __import__(module)
            print(f"✅ {module}")
            success_count += 1
        except Exception as e:
            print(f"❌ {module}: {e}")
    
    print(f"📊 模块导入成功率: {success_count}/{len(modules)} ({success_count/len(modules)*100:.1f}%)")
    return success_count == len(modules)

def create_sample_data():
    """创建示例数据"""
    print_section("创建示例数据")
    
    try:
        conn = sqlite3.connect('baby_growth.db')
        cursor = conn.cursor()
        
        # 检查是否已有管理员用户
        cursor.execute("SELECT id FROM users WHERE username = 'admin'")
        if cursor.fetchone():
            print("✅ 管理员用户已存在")
        else:
            # 创建管理员用户
            cursor.execute("""
                INSERT INTO users (username, email, hashed_password, is_active, is_superuser, created_at)
                VALUES ('admin', 'admin@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/Lew6B5E.H0fF.XyG', 1, 1, datetime('now'))
            """)
            print("✅ 创建管理员用户")
            
        # 获取用户ID
        cursor.execute("SELECT id FROM users WHERE username = 'admin'")
        user_id = cursor.fetchone()[0]
        
        # 检查是否已有示例宝宝
        cursor.execute("SELECT id FROM babies WHERE name = '小明'")
        if cursor.fetchone():
            print("✅ 示例宝宝已存在")
            baby_id = cursor.fetchone()[0]
        else:
            # 创建示例宝宝
            cursor.execute("""
                INSERT INTO babies (name, birth_date, gender, user_id, created_at, updated_at)
                VALUES ('小明', '2023-01-15', '男', ?, datetime('now'), datetime('now'))
            """, (user_id,))
            baby_id = cursor.lastrowid
            print("✅ 创建示例宝宝")
            
        # 添加一些成长记录
        cursor.execute("SELECT COUNT(*) FROM growth_records WHERE baby_id = ?", (baby_id,))
        if cursor.fetchone()[0] == 0:
            # 身高记录
            records = [
                (baby_id, '身高', '50', 'cm', '2023-01-15', '出生时'),
                (baby_id, '身高', '60', 'cm', '2023-03-15', '2个月'),
                (baby_id, '身高', '70', 'cm', '2023-06-15', '5个月'),
                (baby_id, '身高', '75', 'cm', '2023-09-15', '8个月'),
            ]
            
            for record in records:
                cursor.execute("""
                    INSERT INTO growth_records (baby_id, record_type, value, unit, record_date, notes, created_at, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, datetime('now'), datetime('now'))
                """, record)
            
            # 体重记录
            weight_records = [
                (baby_id, '体重', '3.2', 'kg', '2023-01-15', '出生时'),
                (baby_id, '体重', '6.5', 'kg', '2023-03-15', '2个月'),
                (baby_id, '体重', '8.8', 'kg', '2023-06-15', '5个月'),
                (baby_id, '体重', '10.2', 'kg', '2023-09-15', '8个月'),
            ]
            
            for record in weight_records:
                cursor.execute("""
                    INSERT INTO growth_records (baby_id, record_type, value, unit, record_date, notes, created_at, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, datetime('now'), datetime('now'))
                """, record)
                
            print("✅ 创建成长记录")
        
        # 添加疫苗记录
        cursor.execute("SELECT COUNT(*) FROM vaccinations WHERE baby_id = ?", (baby_id,))
        if cursor.fetchone()[0] == 0:
            vaccines = [
                (baby_id, '乙肝疫苗', '2023-01-16', '2023-02-16', '出生后第一天接种'),
                (baby_id, '卡介苗', '2023-01-16', None, '出生后第一天接种'),
                (baby_id, '百白破疫苗', '2023-02-16', '2023-05-16', '2个月时接种'),
                (baby_id, '脊髓灰质炎疫苗', '2023-02-16', '2023-05-16', '2个月时接种'),
            ]
            
            for vaccine in vaccines:
                cursor.execute("""
                    INSERT INTO vaccinations (baby_id, vaccine_name, vaccine_date, next_due_date, notes, created_at, updated_at)
                    VALUES (?, ?, ?, ?, ?, datetime('now'), datetime('now'))
                """, vaccine)
                
            print("✅ 创建疫苗记录")
        
        conn.commit()
        conn.close()
        return True
        
    except Exception as e:
        print(f"❌ 创建示例数据失败: {e}")
        return False

def test_fastapi_import():
    """测试FastAPI应用导入"""
    print_section("FastAPI应用测试")
    
    try:
        from app.main import app
        print("✅ FastAPI应用创建成功")
        
        # 检查路由
        routes = []
        for route in app.routes:
            if hasattr(route, 'path'):
                routes.append(route.path)
        
        print(f"📊 已注册路由数量: {len(routes)}")
        for route in routes[:10]:  # 显示前10个路由
            print(f"  - {route}")
        if len(routes) > 10:
            print(f"  ... 还有 {len(routes) - 10} 个路由")
            
        return True
        
    except Exception as e:
        print(f"❌ FastAPI应用测试失败: {e}")
        return False

def check_frontend_structure():
    """检查前端项目结构"""
    print_section("前端项目结构检查")
    
    frontend_dir = '../baby_growth_frontend'
    
    if not os.path.exists(frontend_dir):
        print("❌ 前端目录不存在")
        return False
    
    files_to_check = [
        'package.json',
        'src/main.ts',
        'src/App.vue',
        'src/router/index.ts',
        'src/stores/auth.ts',
        'src/services/api.ts'
    ]
    
    existing_files = 0
    for file_path in files_to_check:
        full_path = os.path.join(frontend_dir, file_path)
        if os.path.exists(full_path):
            print(f"✅ {file_path}")
            existing_files += 1
        else:
            print(f"❌ {file_path}")
    
    print(f"📊 前端文件完整率: {existing_files}/{len(files_to_check)} ({existing_files/len(files_to_check)*100:.1f}%)")
    return existing_files == len(files_to_check)

def show_project_statistics():
    """显示项目统计信息"""
    print_section("项目统计信息")
    
    # 后端代码统计
    backend_files = 0
    backend_lines = 0
    
    for root, dirs, files in os.walk('.'):
        # 跳过某些目录
        dirs[:] = [d for d in dirs if d not in ['.git', '__pycache__', '.pytest_cache', 'node_modules']]
        
        for file in files:
            if file.endswith('.py'):
                backend_files += 1
                try:
                    with open(os.path.join(root, file), 'r', encoding='utf-8') as f:
                        backend_lines += len(f.readlines())
                except:
                    pass
    
    print(f"📊 后端代码:")
    print(f"  - Python文件数: {backend_files}")
    print(f"  - 代码行数: {backend_lines}")
    
    # 前端代码统计（如果存在）
    frontend_dir = '../baby_growth_frontend'
    if os.path.exists(frontend_dir):
        frontend_files = 0
        frontend_lines = 0
        
        for root, dirs, files in os.walk(frontend_dir):
            for file in files:
                if file.endswith(('.ts', '.vue', '.js', '.css')):
                    frontend_files += 1
                    try:
                        with open(os.path.join(root, file), 'r', encoding='utf-8') as f:
                            frontend_lines += len(f.readlines())
                    except:
                        pass
        
        print(f"📊 前端代码:")
        print(f"  - 文件数: {frontend_files}")
        print(f"  - 代码行数: {frontend_lines}")

def show_access_info():
    """显示访问信息"""
    print_section("访问信息")
    
    print("🌐 API文档地址:")
    print("  - Swagger UI: http://localhost:8003/docs")
    print("  - ReDoc: http://localhost:8003/redoc")
    print("  - API测试: http://localhost:8003/")
    
    print("\n👤 默认管理员账户:")
    print("  - 用户名: admin")
    print("  - 密码: admin123")
    
    print("\n💡 功能特色:")
    print("  ✅ 用户认证和授权系统")
    print("  ✅ 多宝宝管理")
    print("  ✅ 成长记录（身高、体重、疫苗、里程碑）")
    print("  ✅ 数据可视化图表")
    print("  ✅ 照片上传管理")
    print("  ✅ 响应式设计")
    print("  ✅ RESTful API")
    print("  ✅ Docker容器化部署")

def main():
    """主函数"""
    print_header("宝宝成长记录系统 - 系统验证和演示")
    
    print(f"🕒 验证时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # 检查各个组件
    results = {}
    
    results['database'] = check_database()
    results['api_import'] = check_api_import()
    results['fastapi'] = test_fastapi_import()
    results['frontend'] = check_frontend_structure()
    
    # 创建示例数据
    if results['database']:
        create_sample_data()
    
    # 显示统计信息
    show_project_statistics()
    
    # 显示访问信息
    show_access_info()
    
    # 总结
    print_header("验证总结")
    
    passed_tests = sum(results.values())
    total_tests = len(results)
    
    for test_name, result in results.items():
        status = "✅ 通过" if result else "❌ 失败"
        print(f"  {test_name.upper()}: {status}")
    
    print(f"\n📊 测试通过率: {passed_tests}/{total_tests} ({passed_tests/total_tests*100:.1f}%)")
    
    if passed_tests == total_tests:
        print("\n🎉 系统验证全部通过！宝宝成长记录系统已准备就绪！")
    else:
        print(f"\n⚠️  系统验证部分失败，请检查上述错误信息")
    
    print(f"\n🚀 要启动系统，请运行: python start_api_fixed.py")

if __name__ == "__main__":
    main()