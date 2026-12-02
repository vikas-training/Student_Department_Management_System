from django.urls import path
from portal import views
urlpatterns=[path('',views.dashboard,name='dashboard'),path('departments/',views.departments,name='departments'),path('departments/add/',views.department_form,name='department-add'),path('departments/<int:record_id>/',views.department_form,name='department-edit'),path('students/',views.students,name='students'),path('students/add/',views.student_form,name='student-add'),path('students/<int:record_id>/',views.student_form,name='student-edit')]
