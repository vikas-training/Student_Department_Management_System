from django.db.models import Q, Count
from rest_framework import viewsets
from rest_framework.views import APIView
from rest_framework.response import Response
from departments.models import Department
from .models import Student
from .serializers import StudentSerializer
class StudentViewSet(viewsets.ModelViewSet):
    queryset=Student.objects.select_related('department').all()
    serializer_class=StudentSerializer
    def get_queryset(self):
        qs=super().get_queryset()
        search=self.request.query_params.get('search')
        department=self.request.query_params.get('department')
        status_value=self.request.query_params.get('status')
        if search: qs=qs.filter(Q(first_name__icontains=search)|Q(last_name__icontains=search)|Q(roll_number__icontains=search))
        if department: qs=qs.filter(department_id=department)
        if status_value: qs=qs.filter(student_status__iexact=status_value)
        return qs
class DashboardSummaryView(APIView):
    def get(self,request):
        counts=Student.objects.aggregate(total=Count('id'))
        return Response({
            'total_departments':Department.objects.count(),
            'total_students':counts['total'],
            'active_students':Student.objects.filter(student_status=Student.Status.ACTIVE).count(),
            'inactive_students':Student.objects.filter(student_status=Student.Status.INACTIVE).count(),
            'graduated_students':Student.objects.filter(student_status=Student.Status.GRADUATED).count(),
            'department_counts':list(Department.objects.annotate(student_count=Count('students')).values('id','department_name','department_code','is_active','student_count')),
        })
