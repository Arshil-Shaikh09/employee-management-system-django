
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from .models import Employee
from .serializers import EmployeeSerializer


# 1. GET ALL EMPLOYEES
@api_view(['GET'])
def get_all_employees(request):

    employees = Employee.objects.all()

    serializer = EmployeeSerializer(employees, many=True)

    return Response(serializer.data)


# 2. GET EMPLOYEE BY ID
@api_view(['GET'])
def get_employee_by_id(request, pk):

    employee = get_object_or_404(Employee, pk=pk)

    serializer = EmployeeSerializer(employee)

    return Response(serializer.data)



















