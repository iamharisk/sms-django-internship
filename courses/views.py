from django.shortcuts import (
    render,
    redirect,
    get_object_or_404,
)

from django.db.models import Count, Q
from django.contrib import messages
from django.core.paginator import Paginator

from .models import Course, Enrollment
from .forms import CourseForm, EnrollmentForm
from departments.models import Department



def course_list(request):
    courses = Course.objects.select_related(
        "department"
    ).annotate(
        enrollment_count=Count("enrollments")
    )

    # Search by course title or code
    search_query = request.GET.get("q", "").strip()

    if search_query:
        courses = courses.filter(
            Q(title__icontains=search_query) |
            Q(code__icontains=search_query)
        )

    # Filter by department
    department_id = request.GET.get("department", "")

    if department_id.isdigit():
        courses = courses.filter(department_id=int(department_id))
    else:
        department_id = ""

    # Filter by credit hours
    credit_hours = request.GET.get("credit_hours", "")

    if credit_hours in ["1", "2", "3", "4", "5", "6"]:
        courses = courses.filter(credit_hours=int(credit_hours))
    else:
        credit_hours = ""

    # Sorting
    sort_by = request.GET.get("sort", "title")

    allowed_sorting = [
        "title",
        "-title",
        "code",
        "-code",
        "credit_hours",
        "-credit_hours",
        "created_at",
        "-created_at",
    ]

    if sort_by not in allowed_sorting:
        sort_by = "title"

    # Apply sorting
    courses = courses.order_by(sort_by)

    # Pagination: 6 courses per page
    paginator = Paginator(courses, 6)
    courses = paginator.get_page(request.GET.get("page"))

    departments = Department.objects.order_by("name")
    context = {
        "courses": courses,
        "departments": departments,
        "search_query": search_query,
        "selected_department": department_id,
        "selected_credit_hours": credit_hours,
        "selected_sort": sort_by,
    }

    return render(
        request,
        "courses/course_list.html",
        context
    )


def course_detail(request, pk):
    course = get_object_or_404(
        Course.objects.select_related(
            "department"
        ).annotate(
            enrollment_count=Count("enrollments")
        ),
        pk=pk,
    )

    enrollments = course.enrollments.select_related(
        "student"
    ).order_by("student__full_name")

    return render(
        request,
        "courses/course_detail.html",
        {
            "course": course,
            "enrollments": enrollments,
        },
    )


def course_create(request):
    if request.method == "POST":
        form = CourseForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Course created successfully!"
            )

            return redirect("courses:list")
    else:
        form = CourseForm()

    return render(
        request,
        "courses/course_form.html",
        {
            "form": form,
            "page_title": "Add Course",
        },
    )


def course_update(request, pk):
    course = get_object_or_404(Course, pk=pk)

    if request.method == "POST":
        form = CourseForm(
            request.POST,
            instance=course,
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Course updated successfully!"
            )

            return redirect(
                "courses:detail",
                pk=course.pk,
            )
    else:
        form = CourseForm(instance=course)

    return render(
        request,
        "courses/course_form.html",
        {
            "form": form,
            "page_title": "Edit Course",
            "course": course,
        },
    )


def course_delete(request, pk):
    course = get_object_or_404(
        Course.objects.select_related("department").annotate(
            enrollment_count=Count("enrollments")
        ),
        pk=pk,
    )

    if request.method == "POST":
        course.delete()

        messages.success(
            request,
            "Course and its associated enrollments deleted successfully!"
        )

        return redirect("courses:list")

    return render(
        request,
        "courses/course_confirm_delete.html",
        {"course": course},
    )

def enrollment_list(request):
    enrollments = Enrollment.objects.select_related(
        "student", "course", "course__department"
    ).order_by("-enrolled_at")

    return render(
        request,
        "courses/enrollment_list.html",
        {"enrollments": enrollments}
    )


def enrollment_create(request):
    if request.method == "POST":
        form = EnrollmentForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Enrollment created successfully!")
            return redirect("courses:enrollment_list")
    else:
        form = EnrollmentForm()

    return render(
        request,
        "courses/enrollment_form.html",
        {"form": form, "page_title": "Create Enrollment"}
    )


def enrollment_update(request, pk):
    enrollment = get_object_or_404(Enrollment, pk=pk)

    if request.method == "POST":
        form = EnrollmentForm(request.POST, instance=enrollment)

        if form.is_valid():
            form.save()
            messages.success(request, "Enrollment updated successfully!")
            return redirect("courses:enrollment_list")
    else:
        form = EnrollmentForm(instance=enrollment)

    return render(
        request,
        "courses/enrollment_form.html",
        {
            "form": form,
            "page_title": "Edit Enrollment",
            "enrollment": enrollment,
        }
    )


def enrollment_delete(request, pk):
    enrollment = get_object_or_404(
        Enrollment.objects.select_related("student", "course"),
        pk=pk
    )

    if request.method == "POST":
        enrollment.delete()
        messages.success(request, "Enrollment deleted successfully!")
        return redirect("courses:enrollment_list")

    return render(
        request,
        "courses/enrollment_confirm_delete.html",
        {"enrollment": enrollment}
    )