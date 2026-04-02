import requests

API_KEY = "afKDxuj1diwk8VDDWiMXUzVV"
SECRET_KEY = "yuPixQ5heK26PQX0nWMGXLDYAPEAXXRM"

# 手动构造认证URL
auth_url = f"https://aip.baidubce.com/oauth/2.0/token?grant_type=client_credentials&client_id={API_KEY}&client_secret={SECRET_KEY}"
response = requests.get(auth_url)
data = response.json()

print("认证响应:", data)  # 观察输出结果

if 'access_token' in data:
    print("✅ 认证成功！access_token:", data['access_token'])
else:
    print("❌ 认证失败！错误信息:", data.get('error_description', '未知错误'))