from django.contrib import admin
from .models import Employee, Task


class TaskInline(admin.TabularInline):  # Show tasks in Employee detail
    model = Task
    extra = 1


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "department", "joining_date")
    inlines = [TaskInline]


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "employee", "status", "days_left")
    list_filter = ("status",)
    search_fields = ("title",)

    def days_left(self, obj):
        return obj.days_left()
