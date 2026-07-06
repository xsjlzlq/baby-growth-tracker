#!/usr/bin/env python3
"""
测试CORS和认证功能的脚本
"""
import requests
import json

def test_cors_options():
    """测试CORS预检请求"""
    url = "http://localhost:8003/api/v1/auth/register"
    headers = {
        "Origin": "http://localhost:8080",
        "Access-Control-Request-Method": "POST",
        "Access-Control-Request-Headers": "content-type,authorization"
    }
    
    try:
        response = requests.options(url, headers=headers)
        print(f"OPTIONS请求状态码: {response.status_code}")
        print(f"允许的方法: {response.headers.get('Access-Control-Allow-Methods', 'N/A')}")
        print(f"允许的头: {response.headers.get('Access-Control-Allow-Headers', 'N/A')}")
        return response.status_code == 200
    except Exception as e:
        print(f"OPTIONS请求失败: {e}")
        return False

def test_register():
    """测试用户注册"""
    url = "http://localhost:8003/api/v1/auth/register"
    data = {
        "username": "testuser",
        "email": "testuser@example.com", 
        "password": "test123"
    }
    headers = {
        "Content-Type": "application/json",
        "Origin": "http://localhost:8080"
    }
    
    try:
        response = requests.post(url, json=data, headers=headers)
        print(f"注册状态码: {response.status_code}")
        print(f"注册响应: {response.text}")
        return response.status_code == 200
    except Exception as e:
        print(f"注册请求失败: {e}")
        return False

def test_login():
    """测试用户登录"""
    url = "http://localhost:8003/api/v1/auth/login/access-token"
    data = {
        "username": "test",
        "password": "123"
    }
    headers = {
        "Content-Type": "application/x-www-form-urlencoded",
        "Origin": "http://localhost:8080"
    }
    
    try:
        response = requests.post(url, data=data, headers=headers)
        print(f"登录状态码: {response.status_code}")
        print(f"登录响应: {response.text}")
        return response.status_code == 200
    except Exception as e:
        print(f"登录请求失败: {e}")
        return False

if __name__ == "__main__":
    print("🧪 开始测试CORS和认证功能...")
    print("=" * 50)
    
    print("\n1. 测试CORS预检请求...")
    cors_ok = test_cors_options()
    
    print("\n2. 测试用户注册...")
    register_ok = test_register()
    
    print("\n3. 测试用户登录...")
    login_ok = test_login()
    
    print("\n" + "=" * 50)
    print("📊 测试结果汇总:")
    print(f"CORS预检: {'✅ 通过' if cors_ok else '❌ 失败'}")
    print(f"用户注册: {'✅ 通过' if register_ok else '❌ 失败'}")
    print(f"用户登录: {'✅ 通过' if login_ok else '❌ 失败'}")
    
    if cors_ok and register_ok and login_ok:
        print("\n🎉 所有测试通过！系统运行正常。")
    else:
        print("\n⚠️  部分测试失败，请检查服务器配置。")