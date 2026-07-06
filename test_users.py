import requests
import json

BASE_URL = "http://localhost:8003"

def test_user_apis():
    print("=== 测试用户相关API ===")
    
    # 1. 先登录获取token
    print("\n1. 登录获取token...")
    login_url = f"{BASE_URL}/api/v1/auth/login/access-token"
    login_data = {
        "username": "admin",
        "password": "admin123"
    }
    
    try:
        login_resp = requests.post(login_url, data=login_data)
        print(f"登录状态: {login_resp.status_code}")
        print(f"登录响应: {login_resp.text}")
        
        if login_resp.status_code == 200:
            token = login_resp.json().get("access_token")
            print(f"Token: {token[:20]}...")
            
            # 2. 获取当前用户
            print("\n2. 获取当前用户...")
            user_url = f"{BASE_URL}/api/v1/users/me"
            headers = {"Authorization": f"Bearer {token}"}
            
            user_resp = requests.get(user_url, headers=headers)
            print(f"用户信息状态: {user_resp.status_code}")
            print(f"用户信息: {user_resp.text}")
            
            # 3. 列出所有用户
            print("\n3. 列出所有用户...")
            users_url = f"{BASE_URL}/api/v1/users/"
            users_resp = requests.get(users_url, headers=headers)
            print(f"用户列表状态: {users_resp.status_code}")
            print(f"用户列表: {users_resp.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ 无法连接到服务器!")
        print("请启动后端: cd baby_growth_api && python -m uvicorn app.main:app --reload --port 8003")
    except Exception as e:
        print(f"错误: {e}")

if __name__ == "__main__":
    test_user_apis()
