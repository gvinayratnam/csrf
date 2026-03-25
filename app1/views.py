from django.views.generic import View
from .models import Employee
from django.http import HttpResponse,JsonResponse
from . mixins import ReturnResponse,All_data_data
from django.core.serializers import serialize
import json
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt,ensure_csrf_cookie
from .utils import valid_json
from django.middleware.csrf import get_token


@method_decorator(csrf_exempt,name='dispatch')
class RegisterationForm(ReturnResponse,All_data_data,View):
    def get(self,request,*args,**kwrags):
        emp_all = Employee.objects.all()
        # data = []
        # for i in emp_all:
        #     data.append({
        #         'eno' :i.eno,
        #         'ename': i.ename,
        #         'esal': i.esal,
        #     })
        # json_data = json.dumps(data)
        # return HttpResponse(json_data,content_type = 'application/json')
        # data = list(emp_all)
        # return JsonResponse(data,safe=False)
        # json_data = serialize('json',emp_all)
        jsson = self.all_data(emp_all)
        return self.return_httpresponse(jsson)
        #mixin
        # return 
    
    def post(self,request):
        recvied = request.body
        print(recvied)
        ornot = valid_json(recvied)
        print(ornot)
        if not ornot:
            json_data = {'msg':'send valid data'}
            return self.return_httpresponse(json_data,status=400)
        json_data = json.dumps({'msg':'sucessful'})
        return HttpResponse(json_data,content_type = 'application/json')


@method_decorator(ensure_csrf_cookie,name='dispatch')
class Errorgatdata(View):
    def get(self,request,*args,**kwargs):
        # token = get_token(request)
        print("COOKIES:", request.COOKIES)
        print("CSRF:", request.COOKIES.get('csrftoken'))
        return JsonResponse({'token':'token set'})
        


@csrf_exempt
def alldata(request):
    if request.method == 'GET':
        return JsonResponse({'msg':'method get working in fbv'})
    elif(request.method == 'POST'):
        return JsonResponse({'msg':'method post working in fbv'})