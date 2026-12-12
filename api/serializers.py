from rest_framework import serializers
from apps.students.models import Student
from apps.employees.models import Employee

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'


class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = [
                  'emp_id',
                  'emp_name',
                  'designation'
        ]