import requests 
BASE_URL = 'http://127.0.0.1:8000/app1/'
ENDPOINT = 'CBV'
res = requests.get(BASE_URL+ENDPOINT)
# print(res.json())
# print(res.status_code)
print(res.json())