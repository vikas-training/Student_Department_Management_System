from datetime import date
from django.utils import timezone
from rest_framework import serializers
from departments.models import Department
from .models import Student
class StudentSerializer(serializers.ModelSerializer):
    department_name=serializers.CharField(source='department.department_name',read_only=True)
    department_code=serializers.CharField(source='department.department_code',read_only=True)
    department=serializers.PrimaryKeyRelatedField(queryset=Department.objects.all())
    class Meta:
        model=Student
        fields=['id','roll_number','first_name','last_name','email','phone_number','date_of_birth','gender','address','admission_date','course_name','percentage','student_status','department','department_name','department_code','created_at','updated_at']
        read_only_fields=['id','created_at','updated_at','department_name','department_code']
    def validate_phone_number(self,value):
        if not value.isascii() or not value.isdigit() or len(value) != 10:
            raise serializers.ValidationError('Enter exactly 10 digits.')
        return value
    def validate_date_of_birth(self,value):
        today=timezone.localdate()
        if value>today: raise serializers.ValidationError('Date of birth cannot be in the future.')
        age=today.year-value.year-((today.month,today.day)<(value.month,value.day))
        if age<16: raise serializers.ValidationError('Student must be at least 16 years old.')
        return value
    def validate_admission_date(self,value):
        if value>timezone.localdate(): raise serializers.ValidationError('Admission date cannot be in the future.')
        return value
    def validate_percentage(self,value):
        if value<0 or value>100: raise serializers.ValidationError('Percentage must be between 0 and 100.')
        return value
    def validate_department(self,value):
        if not value.is_active and not (self.instance and self.instance.department_id == value.pk):
            raise serializers.ValidationError('Select an active department for admission or transfer.')
        return value
