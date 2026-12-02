from django.conf import settings
from django.shortcuts import render

def page(request, active, title, kind='dashboard', record_id=None):
 return render(request,'portal/index.html',{'active':active,'title':title,'page_kind':kind,'record_id':record_id,'api_base_url':settings.API_BASE_URL})
def dashboard(request): return page(request,'dashboard','Overview')
def departments(request): return page(request,'departments','Departments','department-list')
def department_form(request,record_id=None): return page(request,'departments','Department details','department-form',record_id)
def students(request): return page(request,'students','Students','student-list')
def student_form(request,record_id=None): return page(request,'students','Student details','student-form',record_id)
