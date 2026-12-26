from django.contrib.auth.forms import (
    UserCreationForm,
    UserChangeForm
)

from .models import Employee


class EmployeeCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Employee
        fields = (
            "email",
            "employee_code",
            "first_name",
            "last_name",
            "role",
            "department",
            "manager",
        )


class EmployeeChangeForm(UserChangeForm):
    class Meta(UserChangeForm.Meta):
        model = Employee
        fields = "__all__"