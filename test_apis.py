import requests
import json

BASE_URL = "http://localhost:8003"

def test_all_apis():
    print("=== 测试所有API ===\n")
    
    # 1. 先登录
    print("1. 登录获取token...")
    login_url = f"{BASE_URL}/api/v1/auth/login/access-token"
    login_data = {"username": "admin1", "password": "123456"}
    
    try:
        resp = requests.post(login_url, data=login_data)
        print(f"   登录状态: {resp.status_code}")
        if resp.status_code == 200:
            token = resp.json().get("access_token")
            headers = {"Authorization": f"Bearer {token}"}
            print(f"   Token获取成功\n")
        else:
            print(f"   登录失败: {resp.text}\n")
            return
    except Exception as e:
        print(f"   错误: {e}\n")
        return
    
    endpoints = [
        ("GET", "/users/me", "获取当前用户"),
        ("GET", "/babies/", "获取宝宝列表"),
        ("POST", "/babies/", "创建宝宝", {"name": "测试宝宝", "birth_date": "2024-01-01", "gender": "男"}),
        ("GET", "/records/", "获取成长记录"),
        ("GET", "/vaccinations/", "获取疫苗记录"),
    ]
    
    for endpoint in endpoints:
        method = endpoint[0]
        url = f"{BASE_URL}/api/v1{endpoint[1]}"
        desc = endpoint[2]
        data = endpoint[3] if len(endpoint) > 3 else None
        
        print(f"{method} {endpoint[1]} - {desc}")
        try:
            if method == "GET":
                resp = requests.get(url, headers=headers)
            else:
                resp = requests.post(url, json=data, headers=headers)
            print(f"   状态码: {resp.status_code}")
            if resp.status_code >= 400:
                print(f"   错误: {resp.text[:200]}")
            else:
                print(f"   成功: {resp.text[:100]}...")
        except Exception as e:
            print(f"   异常: {e}")
        print()

if __name__ == "__main__":
    test_all_apis()
