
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





















# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from rest_framework import status
# from django.shortcuts import get_object_or_404

# from .models import Employee
# from .serializers import EmployeeSerializer


@api_view(['GET', 'POST'])
def get_all_employees(request):

    # GET: Retrieve all employees
    if request.method == 'GET':

        employees = Employee.objects.all()

        serializer = EmployeeSerializer(
            employees,
            many=True
        )

        return Response(serializer.data, status=status.HTTP_200_OK)

    # POST: Create a new employee
    elif request.method == 'POST':

        serializer = EmployeeSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


@api_view(['GET'])
def get_employee_by_id(request, pk):

    employee = get_object_or_404(Employee, pk=pk)

    serializer = EmployeeSerializer(employee)

    return Response(serializer.data)
