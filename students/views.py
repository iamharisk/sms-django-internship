from django.shortcuts import render, get_object_or_404
from django.db.models import Q

from .models import Student
from departments.models import Department

from django.shortcuts import redirect
from django.contrib import messages
from .forms import StudentForm


def student_list(request):
    # Get search and department filter values from the URL
    q = request.GET.get("q", "").strip()
    department_id = request.GET.get("department", "").strip()

    # Fetch students with their department in one optimized query
    students = Student.objects.select_related("department")

    # Search by name, email, or roll number
    if q:
        students = students.filter(
            Q(full_name__icontains=q) |
            Q(email__icontains=q) |
            Q(roll_number__icontains=q)
        )

    # Filter by department
    if department_id:
        students = students.filter(department_id=department_id)

    # Explicit ordering
    students = students.order_by("full_name", "roll_number")

    # Count students matching the current filters
    total_students = students.count()

    # Get departments for the dropdown
    departments = Department.objects.order_by("name")

    context = {
        "students": students,
        "total_students": total_students,
        "departments": departments,
        "form": None,  # We'll connect the search form in Task 8
    }

    return render(request, "students/student_list.html", context)

def student_detail(request, pk):
    student = get_object_or_404(
        Student.objects.select_related("department"),
        pk=pk
    )

    enrollments = student.enrollments.select_related(
        "course"
    ).order_by("course__title")

    context = {
        "student": student,
        "enrollments": enrollments,
    }

    return render(
        request,
        "students/student_detail.html",
        context
    )

def student_create(request):
    if request.method == "POST":
        form = StudentForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Student created successfully!"
            )

            return redirect("students:list")

    else:
        form = StudentForm()

    context = {
        "form": form,
        "page_title": "Add Student",
    }

    return render(
        request,
        "students/student_form.html",
        context
    )

def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == "POST":
        form = StudentForm(
            request.POST,
            request.FILES,
            instance=student
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Student updated successfully!"
            )

            return redirect(
                "students:detail",
                pk=student.pk
            )

    else:
        form = StudentForm(instance=student)

    context = {
        "form": form,
        "page_title": "Edit Student",
        "student": student,
    }

    return render(
        request,
        "students/student_form.html",
        context
    )