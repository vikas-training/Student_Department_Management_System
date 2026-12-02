from django.db.models import ProtectedError
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from students.serializers import StudentSerializer
from .models import Department
from .serializers import DepartmentSerializer
class DepartmentViewSet(viewsets.ModelViewSet):
    queryset=Department.objects.all().prefetch_related('students')
    serializer_class=DepartmentSerializer
    def get_queryset(self):
        qs=super().get_queryset()
        search=self.request.query_params.get('search')
        active=self.request.query_params.get('is_active')
        if search: qs=qs.filter(department_name__icontains=search) | qs.filter(department_code__icontains=search)
        if active is not None:
            if active.lower() in ('true','1','yes'): qs=qs.filter(is_active=True)
            elif active.lower() in ('false','0','no'): qs=qs.filter(is_active=False)
        return qs.distinct()
    @action(detail=True, methods=['get'])
    def students(self, request, pk=None):
        department=self.get_object()
        data=StudentSerializer(department.students.select_related('department'), many=True).data
        return Response(data)
    def destroy(self, request, *args, **kwargs):
        department=self.get_object()
        if department.students.exists():
            return Response({'detail':'This department cannot be deleted because students are associated with it.'}, status=status.HTTP_400_BAD_REQUEST)
        try: return super().destroy(request,*args,**kwargs)
        except ProtectedError:
            return Response({'detail':'This department is protected because students are associated with it.'},status=status.HTTP_400_BAD_REQUEST)
