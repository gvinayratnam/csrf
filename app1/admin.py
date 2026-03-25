from django.contrib import admin
from .models import Employee
# Register your models here.
class EmpAdmin(admin.ModelAdmin):
    list_display = ('ename','esal','eno')
admin.site.register(Employee,EmpAdmin)