from django.contrib import admin
from .models import Course
# Register your models here.

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = (
        "code",
        "title",
        "department",
        "credit_hours",
        "created_at",
    )

    search_fields = (
        "title",
        "code",
    )

    list_filter = (
        "department",
        "credit_hours",
    )

    ordering = ("code",)
    list_per_page = 10
    readonly_fields = ("created_at",)