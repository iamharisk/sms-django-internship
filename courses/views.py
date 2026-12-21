from django.shortcuts import (
    render,
    redirect,
    get_object_or_404,
)

from django.db.models import Count
from django.contrib import messages

from .models import Course, Enrollment
from .forms import CourseForm, EnrollmentForm


def course_list(request):
    courses = Course.objects.select_related(
        "department"
    ).annotate(
        enrollment_count=Count("enrollments")
    ).order_by("title")

    return render(
        request,
        "courses/course_list.html",
        {"courses": courses},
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