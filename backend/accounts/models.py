from django.db import models
from django.contrib.auth.models import AbstractUser
from .managers import EmployeeManager


class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    location = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.name


class Employee(AbstractUser):
    

    class Role(models.TextChoices):
        EMPLOYEE = "EMPLOYEE", "Employee"
        MANAGER = "MANAGER", "Manager"
        FINANCE = "FINANCE", "Finance Officer"
        ADMIN = "ADMIN", "Administrator"

    

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.EMPLOYEE
    )

    employee_code = models.CharField(
        max_length=100,
        unique=True
    )

    email = models.EmailField(unique=True)

    phone = models.CharField(max_length=20, blank=True)

    job_title = models.CharField(max_length=100, blank=True)

    hire_date = models.DateField(null=True, blank=True)

    department = models.ForeignKey(
        Department,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="employees"
    )

    manager = models.ForeignKey(
        "self",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="subordinates"
    )
    objects = EmployeeManager()

    username = None

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["employee_code"]

    def __str__(self):
        return self.email
