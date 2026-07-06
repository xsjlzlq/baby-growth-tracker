import requests
import json

BASE_URL = "http://localhost:8001"

def test_login():
    print("=== 测试登录API ===")
    url = f"{BASE_URL}/api/v1/auth/login/access-token"
    
    data = {
        "username": "admin",
        "password": "admin123"
    }
    
    try:
        # 使用URLSearchParams确保正确格式化为表单数据
        from urllib.parse import urlencode
        form_data = urlencode({
            "username": "admin",
            "password": "admin123"
        })
        response = requests.post(url, data=form_data, timeout=5, headers={
            "Content-Type": "application/x-www-form-urlencoded"
        })
        print(f"状态码: {response.status_code}")
        print(f"响应头: {dict(response.headers)}")
        print(f"响应内容: {response.text}")
        
        if response.status_code == 200:
            return response.json()
    except requests.exceptions.ConnectionError:
        print("❌ 无法连接到后端服务器!")
        print("请启动后端服务: cd baby_growth_api && python -m uvicorn app.main:app --reload --port 8003")
    except Exception as e:
        print(f"错误: {e}")
    
    return None

if __name__ == "__main__":
    test_login()
