from django.shortcuts import render
from django.db.models import Count

from .models import Department


def department_list(request):
    departments = Department.objects.annotate(
        student_count=Count("students", distinct=True),
        course_count=Count("courses", distinct=True),
    ).order_by("name")

    context = {
        "departments": departments,
    }

    return render(request, "departments/department_list.html", context)