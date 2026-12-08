
"""
ORM Practice - Django Internship Week 2

Run:
python manage.py shell -c "from orm_practice import *; print(b1())"
"""

from datetime import date

from django.db.models import Avg, Count, F, Max, Min, Q, Sum
from django.db import connection
from django.test.utils import CaptureQueriesContext

from courses.models import Course, Enrollment
from departments.models import Department
from students.models import Student

def count_queries(func):
    """Count how many SQL queries a function runs."""
    with CaptureQueriesContext(connection) as ctx:
        list(func())
    return len(ctx)


# B1 - B8: Basic ORM queries


def b1():
    """B1 - Retrieve all students."""
    return Student.objects.all()


def b2():
    """B2 - Retrieve only active students."""
    return Student.objects.filter(is_active=True)


def b3():
    """B3 - Retrieve all students in the CS department."""
    return Student.objects.filter(department__code="CS")


def b4():
    """B4 - Order students alphabetically by full name,
    breaking ties with roll number."""
    return Student.objects.order_by("full_name", "roll_number")


def b5():
    """B5 - Retrieve students who joined after January 1
    of the current year."""
    today = date.today()
    return Student.objects.filter(
        joined_at__date__gt=date(today.year, 1, 1)
    )


def b6():
    """B6 - Fetch one student by roll number safely."""
    try:
        return Student.objects.get(roll_number="CS001")
    except Student.DoesNotExist:
        return "Student not found."


def b7():
    """B7 - Find students whose full name contains 'an'."""
    return Student.objects.filter(full_name__icontains="an")


def b8():
    """B8 - Retrieve the 5 most recently joined students."""
    return Student.objects.order_by("-joined_at")[:5]


def i1():
    """I1 - Count the students in each department, including zero."""
    return Department.objects.annotate(
        student_count=Count("students")
    ).values("name", "student_count")

def i2():
    """I2 - Retrieve all courses belonging to the CS department."""
    return Course.objects.filter(department__code="CS")

def i3():
    """I3 - Find all students enrolled in one specific course."""
    return Student.objects.filter(
        enrollments__course__code="CS101"
    ).distinct()

def i4():
    """I4 - Count the enrollments of every course, including zero."""
    return Course.objects.annotate(
        enrollment_count=Count("enrollments")
    ).values("code", "title", "enrollment_count")

def i5():
    """I5 - Retrieve students who have no enrollments."""
    return Student.objects.filter(enrollments__isnull=True)

def i6():
    """I6 - Find students with at least one completed enrollment."""
    return Student.objects.filter(
        enrollments__status=Enrollment.Status.COMPLETED
    ).distinct()

def i7():
    """I7 - Retrieve departments that have no courses."""
    return Department.objects.filter(courses__isnull=True)

def i8():
    """I8 - Calculate total credit hours offered by each department."""
    return Department.objects.annotate(
        total_credit_hours=Sum("courses__credit_hours", default=0)
    ).values("name", "total_credit_hours")

#Advanced ORM

def a1():
    """A1 - Find students who are inactive or belong to MATH."""
    return Student.objects.filter(
        Q(is_active=False) | Q(department__code="MATH")
    )

def a2():
    """A2 - Find active students whose names start with A and are not in CS."""
    return Student.objects.filter(
        Q(is_active=True),
        Q(full_name__istartswith="A"),
        ~Q(department__code="CS")
    )

def a3():
    """A3 - Increase CS course credit hours by 1, then revert the change."""

    updated_rows = Course.objects.filter(
        department__code="CS"
    ).update(
        credit_hours=F("credit_hours") + 1
    )

    # Revert the change so the original data remains unchanged.
    Course.objects.filter(
        department__code="CS"
    ).update(
        credit_hours=F("credit_hours") - 1
    )

    return updated_rows

def a4():
    """A4 - Annotate courses with doubled credit hours and order descending."""
    return Course.objects.annotate(
        credits_doubled=F("credit_hours") * 2
    ).order_by("-credits_doubled")

def a5():
    """A5 - Get count, average, minimum and maximum credit hours."""
    return Course.objects.aggregate(
        total_courses=Count("id"),
        average_credit_hours=Avg("credit_hours"),
        minimum_credit_hours=Min("credit_hours"),
        maximum_credit_hours=Max("credit_hours")
    )

def a6():
    """A6 - Find courses with more than 3 enrollments."""
    return Course.objects.annotate(
        enrollment_count=Count("enrollments")
    ).filter(enrollment_count__gt=3)

def a7():
    """A7 - Find the top 3 courses by enrollment count."""
    return Course.objects.annotate(
        enrollment_count=Count("enrollments")
    ).order_by("-enrollment_count")[:3]

def a8():
    """A8 - Get students with their departments using one query."""
    return Student.objects.select_related("department")

def a9():
    """A9 - Get students and their enrolled courses efficiently."""
    return Student.objects.prefetch_related("enrollments__course")

def a10():
    """A10 - Demonstrate reverse ForeignKey queries."""

    department = Department.objects.first()
    course = Course.objects.first()
    student = Student.objects.first()

    return {
        "department_students": department.students.all(),
        "department_courses": department.courses.all(),
        "course_enrollments": course.enrollments.all(),
        "student_enrollments": student.enrollments.all(),
    }

def a11():
    """A11 - Find students with at least 2 non-dropped enrollments."""
    return Student.objects.annotate(
        valid_enrollment_count=Count(
            "enrollments",
            filter=~Q(enrollments__status=Enrollment.Status.DROPPED)
        )
    ).filter(valid_enrollment_count__gte=2)

def a12():
    """A12 - Calculate average course credit hours per department."""
    return Course.objects.values(
        "department__name"
    ).annotate(
        average_credit_hours=Avg("credit_hours")
    )