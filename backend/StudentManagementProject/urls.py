from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from departments.views import DepartmentViewSet
from students.views import StudentViewSet, DashboardSummaryView
router = DefaultRouter()
router.register('departments', DepartmentViewSet, basename='department')
router.register('students', StudentViewSet, basename='student')
urlpatterns = [path('admin/', admin.site.urls), path('api/dashboard/summary/', DashboardSummaryView.as_view(), name='dashboard-summary'), path('api/', include(router.urls))]
