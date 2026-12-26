from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Employee, Department
from .forms import EmployeeCreationForm, EmployeeChangeForm


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):

    list_display = ("id", "name", "location")
    search_fields = ("name", "location")

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Employee)
class EmployeeAdmin(UserAdmin):

    add_form = EmployeeCreationForm
    form = EmployeeChangeForm

    list_display = (
        "email",
        "employee_code",
        "first_name",
        "last_name",
        "role",
        "department",
        "is_active",
    )

    list_filter = (
        "role",
        "department",
        "is_active",
    )

    search_fields = (
        "email",
        "employee_code",
        "first_name",
        "last_name",
    )

    ordering = ("email",)

    fieldsets = (
        ("Authentication", {
            "fields": ("email", "password")
        }),
        ("Personal information", {
            "fields": (
                "first_name",
                "last_name",
                "phone",
            )
        }),
        ("Employment information", {
            "fields": (
                "employee_code",
                "role",
                "job_title",
                "department",
                "manager",
                "hire_date",
            )
        }),
        ("Account status", {
            "fields": ("is_active",)
        }),
    )

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": (
                "email",
                "employee_code",
                "first_name",
                "last_name",
                "role",
                "department",
                "manager",
                "password1",
                "password2",
            ),
        }),
    )

    def has_delete_permission(self, request, obj=None):
        return False