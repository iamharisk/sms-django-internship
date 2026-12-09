from django.shortcuts import render
from django.db.models import Count

from .models import Department

from django.shortcuts import redirect
from django.contrib import messages
from .forms import DepartmentForm


def department_list(request):
    departments = Department.objects.annotate(
        student_count=Count("students", distinct=True),
        course_count=Count("courses", distinct=True),
    ).order_by("name")

    context = {
        "departments": departments,
    }

    return render(request, "departments/department_list.html", context)


def department_create(request):
    values = {
        "name": "",
        "code": "",
        "description": "",
    }

    errors = {}

    if request.method == "POST":
        values = {
            "name": request.POST.get("name", "").strip(),
            "code": request.POST.get("code", "").strip(),
            "description": request.POST.get("description", "").strip(),
        }

        name = values["name"]
        code = values["code"]

        # Required field validation
        if not name:
            errors["name"] = "Department name is required."
        elif len(name) > 100:
            errors["name"] = "Name cannot exceed 100 characters."
        elif Department.objects.filter(name__iexact=name).exists():
            errors["name"] = "This department name already exists."

        if not code:
            errors["code"] = "Department code is required."
        elif len(code) > 20:
            errors["code"] = "Code cannot exceed 20 characters."
        elif Department.objects.filter(code__iexact=code).exists():
            errors["code"] = "This department code already exists."

        # Save only when there are no errors
        if not errors:
            Department.objects.create(
                name=name,
                code=code,
                description=values["description"],
            )

            messages.success(
                request,
                "Department created successfully!"
            )

            return redirect("departments:list")

    context = {
        "values": values,
        "errors": errors,
        "page_title": "Add Department",
    }

    return render(
        request,
        "departments/department_form.html",
        context
    )
