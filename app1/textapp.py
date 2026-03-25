import requests
import json
BASE_URl = 'http://127.0.0.1:8000/'
ENDPOINT = 'getallemp'
data_1 = {
    'emp':'ragu'
}
json_data = json.dumps(data_1)
res = requests.post(BASE_URl+ENDPOINT,data=data_1)
print(res.json())