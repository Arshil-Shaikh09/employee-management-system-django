
from django.urls import path
from . import views

urlpatterns = [

    path('employees/', views.get_all_employees, name='get_all_employees'),

    path('employees/<int:pk>/', views.get_employee_by_id, name='get_employee_by_id'),

]
