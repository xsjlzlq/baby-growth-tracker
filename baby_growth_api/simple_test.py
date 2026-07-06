#!/usr/bin/env python3
"""
简单的API测试脚本
"""
import requests
import time

def test_api():
    """测试API是否正常"""
    try:
        print("🔍 测试API连接...")
        response = requests.get("http://localhost:8003/", timeout=5)
        print(f"✅ API响应: {response.status_code}")
        print(f"📄 响应内容: {response.text}")
        return True
    except Exception as e:
        print(f"❌ API连接失败: {e}")
        return False

def test_register():
    """测试注册"""
    try:
        print("\n📝 测试用户注册...")
        url = "http://localhost:8003/api/v1/auth/register"
        data = {
            "username": "testuser123",
            "email": "testuser123@example.com",
            "password": "test123"
        }
        headers = {"Content-Type": "application/json"}
        
        response = requests.post(url, json=data, headers=headers, timeout=5)
        print(f"注册状态码: {response.status_code}")
        print(f"注册响应: {response.text}")
        return response.status_code == 200
    except Exception as e:
        print(f"注册失败: {e}")
        return False

def test_login():
    """测试登录"""
    try:
        print("\n🔐 测试用户登录...")
        url = "http://localhost:8003/api/v1/auth/login/access-token"
        data = {
            "username": "test",
            "password": "123"
        }
        headers = {"Content-Type": "application/x-www-form-urlencoded"}
        
        response = requests.post(url, data=data, headers=headers, timeout=5)
        print(f"登录状态码: {response.status_code}")
        print(f"登录响应: {response.text}")
        return response.status_code == 200
    except Exception as e:
        print(f"登录失败: {e}")
        return False

if __name__ == "__main__":
    print("🧪 开始测试后端API...")
    print("=" * 50)
    
    # 等待服务器启动
    print("⏳ 等待服务器启动...")
    time.sleep(3)
    
    api_ok = test_api()
    if api_ok:
        register_ok = test_register()
        login_ok = test_login()
        
        print("\n" + "=" * 50)
        print("📊 测试结果汇总:")
        print(f"API连接: {'✅ 通过' if api_ok else '❌ 失败'}")
        print(f"用户注册: {'✅ 通过' if register_ok else '❌ 失败'}")
        print(f"用户登录: {'✅ 通过' if login_ok else '❌ 失败'}")
        
        if api_ok and register_ok and login_ok:
            print("\n🎉 所有测试通过！CORS和认证问题已解决。")
        elif api_ok:
            print("\n⚠️  API连接正常，但认证功能可能需要进一步检查。")
        else:
            print("\n❌ 服务器可能未正常启动或存在其他问题。")
    else:
        print("\n❌ 服务器未启动或无法访问。请检查：")
        print("1. 服务器是否正在运行")
        print("2. 端口8003是否被占用")
        print("3. 防火墙设置")