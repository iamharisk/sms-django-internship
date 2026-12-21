from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from django.core.paginator import Paginator

from .models import Student
from departments.models import Department

from django.shortcuts import redirect
from django.contrib import messages
from .forms import StudentForm, StudentSearchForm



def student_list(request):

    # Create the search form using GET parameters
    form = StudentSearchForm(request.GET or None)

    # Start with all students
    students = Student.objects.select_related("department")

    # Apply filters only when the form is valid
    if form.is_valid():

        # Search by name, email, or roll number
        q = form.cleaned_data.get("q")

        if q:
            students = students.filter(
                Q(full_name__icontains=q) |
                Q(email__icontains=q) |
                Q(roll_number__icontains=q)
            )

        # Filter by department
        department = form.cleaned_data.get("department")

        if department:
            students = students.filter(
                department=department
            )

        # Filter by active/inactive status
        status = form.cleaned_data.get("status")

        if status == "active":
            students = students.filter(is_active=True)

        elif status == "inactive":
            students = students.filter(is_active=False)

    # Explicit ordering
    students = students.order_by("full_name")

   # Count students matching current filters
    total_students = students.count()

    # Pagination: 6 students per page
    paginator = Paginator(students, 6)
    students = paginator.get_page(request.GET.get("page"))

    context = {
        "students": students,
        "total_students": total_students,
        "form": form,
    }  

    context = {
        "students": students,
        "total_students": total_students,
        "form": form,
    }

    return render(
        request,
        "students/student_list.html",
        context
    )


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


def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)

    # Count enrollments before deletion
    enrollment_count = student.enrollments.count()

    if request.method == "POST":
        student.delete()

        messages.success(
            request,
            "Student deleted successfully!"
        )

        return redirect("students:list")

    context = {
        "student": student,
        "enrollment_count": enrollment_count,
    }

    return render(
        request,
        "students/student_confirm_delete.html",
        context
    )