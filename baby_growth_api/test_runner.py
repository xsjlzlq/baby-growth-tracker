import sys
# 禁用 SSL 密钥日志
import os
os.environ['SSLKEYLOGFILE'] = ''

import requests
import json
from datetime import datetime

# API 基础URL
BASE_URL = "http://localhost:8000"

def test_register():
    """测试用户注册"""
    print("=== 测试用户注册 ===")
    url = f"{BASE_URL}/api/v1/auth/register"
    
    data = {
        "email": "test@example.com",
        "username": "testuser",
        "password": "testpass123",
        "is_active": True,
        "is_superuser": False
    }
    
    response = requests.post(url, json=data)
    print(f"状态码: {response.status_code}")
    print(f"响应: {response.text}")
    return response.status_code == 200

def test_login():
    """测试用户登录"""
    print("\n=== 测试用户登录 ===")
    url = f"{BASE_URL}/api/v1/auth/login/access-token"
    
    data = {
        "username": "testuser",
        "password": "testpass123"
    }
    
    response = requests.post(url, data=data)
    print(f"状态码: {response.status_code}")
    print(f"响应: {response.text}")
    
    if response.status_code == 200:
        token_data = response.json()
        return token_data.get("access_token")
    return None

def test_get_user_info(token):
    """测试获取用户信息"""
    print("\n=== 测试获取用户信息 ===")
    url = f"{BASE_URL}/api/v1/users/me"
    
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(url, headers=headers)
    
    print(f"状态码: {response.status_code}")
    print(f"响应: {response.text}")
    return response.status_code == 200

def main():
    print("开始测试宝宝成长记录系统API...")
    
    # 确保服务器已启动
    try:
        response = requests.get(f"{BASE_URL}/")
        print(f"服务器状态: {response.status_code}")
        if response.status_code not in [200, 401, 403]:
            print("请先启动服务器：uvicorn app.main:app --reload")
            return
    except requests.exceptions.ConnectionError:
        print("无法连接到服务器，请先启动：uvicorn app.main:app --reload")
        return
    
    # 测试注册
    if test_register():
        print("✅ 用户注册成功")
    else:
        print("❌ 用户注册失败")
    
    # 测试登录
    token = test_login()
    if token:
        print("✅ 用户登录成功")
        
        # 测试获取用户信息
        if test_get_user_info(token):
            print("✅ 获取用户信息成功")
        else:
            print("❌ 获取用户信息失败")
    else:
        print("❌ 用户登录失败")

if __name__ == "__main__":
    main()