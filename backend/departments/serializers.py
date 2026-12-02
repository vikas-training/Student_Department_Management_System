from django.utils import timezone
from rest_framework import serializers
from rest_framework.validators import UniqueValidator
from .models import Department


class DepartmentCodeField(serializers.CharField):
    def to_internal_value(self, data):
        return super().to_internal_value(data).upper()


class DepartmentSerializer(serializers.ModelSerializer):
    student_count = serializers.IntegerField(read_only=True)
    department_name = serializers.CharField(
        max_length=100,
        trim_whitespace=True,
        validators=[UniqueValidator(queryset=Department.objects.all())],
    )
    department_code = DepartmentCodeField(
        max_length=10,
        trim_whitespace=True,
        validators=[UniqueValidator(queryset=Department.objects.all())],
    )
    class Meta:
        model=Department
        fields=['id','department_name','department_code','description','hod_name','email','contact_number','established_date','is_active','student_count','created_at','updated_at']
        read_only_fields=['id','student_count','created_at','updated_at']
    def validate_contact_number(self, value):
        if not value.isascii() or not value.isdigit() or len(value) != 10:
            raise serializers.ValidationError('Enter exactly 10 digits.')
        return value
    def validate_established_date(self, value):
        if value > timezone.localdate(): raise serializers.ValidationError('Established date cannot be in the future.')
        return value
