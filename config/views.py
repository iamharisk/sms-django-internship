
from django.shortcuts import render

from students.models import Student
from departments.models import Department
from courses.models import Course, Enrollment


def dashboard(request):

    # Dashboard statistics
    total_students = Student.objects.count()
    active_students = Student.objects.filter(is_active=True).count()
    total_departments = Department.objects.count()
    total_courses = Course.objects.count()
    total_enrollments = Enrollment.objects.count()

    # Latest 5 registered students
    recent_students = (
        Student.objects
        .select_related("department")
        .order_by("-joined_at")[:5]
    )

    # Latest 5 enrollments
    recent_enrollments = (
        Enrollment.objects
        .select_related("student", "course")
        .order_by("-enrolled_at")[:5]
    )

    context = {
        "total_students": total_students,
        "active_students": active_students,
        "total_departments": total_departments,
        "total_courses": total_courses,
        "total_enrollments": total_enrollments,
        "recent_students": recent_students,
        "recent_enrollments": recent_enrollments,
    }

    return render(request, "dashboard.html", context)
