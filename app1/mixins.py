from django.http import HttpResponse
import json
from django.core.serializers import serialize
class ReturnResponse:
    def return_httpresponse(self,json_data,status=200):
        data = json.dumps(json_data)
        return HttpResponse(data,content_type='application/json',status=status)
class All_data_data:
    def all_data(self,data):
        d = []
        for i in data:
            d.append({
                'eno' :i.eno,
                'ename': i.ename,
                'esal': i.esal,
            })
        return d