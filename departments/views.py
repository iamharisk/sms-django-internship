from django.shortcuts import (
    render,
    redirect,
    get_object_or_404,
)

from django.db.models import Count
from django.contrib import messages
from django.db.models.deletion import ProtectedError
from django.core.paginator import Paginator

from .models import Department
from .forms import DepartmentForm


def department_list(request):
    departments = Department.objects.annotate(
        student_count=Count("students", distinct=True),
        course_count=Count("courses", distinct=True),
    ).order_by("name")

    # Pagination: 6 departments per page
    paginator = Paginator(departments, 6)
    departments = paginator.get_page(request.GET.get("page"))

    return render(
        request,
        "departments/department_list.html",
        {"departments": departments},
    )


def department_detail(request, pk):
    department = get_object_or_404(
        Department.objects.annotate(
            student_count=Count("students", distinct=True),
            course_count=Count("courses", distinct=True),
        ),
        pk=pk,
    )

    return render(
        request,
        "departments/department_detail.html",
        {"department": department},
    )


def department_create(request):
    if request.method == "POST":
        form = DepartmentForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Department created successfully!"
            )

            return redirect("departments:list")
    else:
        form = DepartmentForm()

    return render(
        request,
        "departments/department_form.html",
        {
            "form": form,
            "page_title": "Add Department",
        },
    )


def department_update(request, pk):
    department = get_object_or_404(Department, pk=pk)

    if request.method == "POST":
        form = DepartmentForm(
            request.POST,
            instance=department,
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Department updated successfully!"
            )

            return redirect(
                "departments:detail",
                pk=department.pk,
            )
    else:
        form = DepartmentForm(instance=department)

    return render(
        request,
        "departments/department_form.html",
        {
            "form": form,
            "page_title": "Edit Department",
            "department": department,
        },
    )


def department_delete(request, pk):
    department = get_object_or_404(
        Department.objects.annotate(
            student_count=Count("students", distinct=True),
            course_count=Count("courses", distinct=True),
        ),
        pk=pk,
    )

    if request.method == "POST":
        try:
            department.delete()

            messages.success(
                request,
                "Department deleted successfully!"
            )

            return redirect("departments:list")

        except ProtectedError:
            messages.error(
                request,
                "This department cannot be deleted because students "
                "are still assigned to it. Reassign or remove those "
                "students first."
            )

            return redirect(
                "departments:detail",
                pk=department.pk,
            )

    return render(
        request,
        "departments/department_confirm_delete.html",
        {"department": department},
    )