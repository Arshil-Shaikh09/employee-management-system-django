from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Employee(models.Model):

    # Gender Choices
     GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    # Employee Status
     STATUS_CHOICES = [
        ('Active', 'Active'),
        ('Inactive', 'Inactive'),
        ('On Leave', 'On Leave'),
    ]

    # Basic Information
     employee_id = models.CharField( max_length=20,unique=True )

     first_name = models.CharField(max_length=100)

     last_name = models.CharField(max_length=100)

     email = models.EmailField(unique=True)

     phone = models.CharField(max_length=15, unique=True)

     gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    # Professional Information
     department = models.CharField(max_length=100)

     designation = models.CharField(max_length=100)

     salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

     joining_date = models.DateField()

     status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Active'
    )

    # Address Information
     address = models.TextField()

    # Timestamps
     created_at = models.DateTimeField(auto_now_add=True)

     updated_at = models.DateTimeField(auto_now=True)

    # Display Employee Information
     def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.employee_id})"




                     







