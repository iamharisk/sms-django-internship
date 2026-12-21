
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)

from django.urls import reverse_lazy, reverse
from django.db.models import Q
from django.contrib import messages

from .models import Student
from .forms import StudentForm, StudentSearchForm


# 1. Student List View
class StudentListView(ListView):
    model = Student
    template_name = "students/student_list.html"
    context_object_name = "students"
    paginate_by = 6

    def get_queryset(self):
        form = StudentSearchForm(self.request.GET or None)

        students = Student.objects.select_related(
            "department"
        )

        if form.is_valid():

            q = form.cleaned_data.get("q")

            if q:
                students = students.filter(
                    Q(full_name__icontains=q) |
                    Q(email__icontains=q) |
                    Q(roll_number__icontains=q)
                )

            department = form.cleaned_data.get("department")

            if department:
                students = students.filter(
                    department=department
                )

            status = form.cleaned_data.get("status")

            if status == "active":
                students = students.filter(is_active=True)

            elif status == "inactive":
                students = students.filter(is_active=False)

        self.search_form = form

        return students.order_by("full_name")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["form"] = getattr(
            self,
            "search_form",
            StudentSearchForm(self.request.GET or None)
        )

        context["total_students"] = self.get_queryset().count()

        return context


# 2. Student Detail View
class StudentDetailView(DetailView):
    model = Student
    template_name = "students/student_detail.html"
    context_object_name = "student"

    def get_queryset(self):
        return Student.objects.select_related("department")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["enrollments"] = (
            self.object.enrollments
            .select_related("course")
            .order_by("course__title")
        )

        return context


# 3. Student Create View
class StudentCreateView(CreateView):
    model = Student
    form_class = StudentForm
    template_name = "students/student_form.html"
    success_url = reverse_lazy("students:list")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["page_title"] = "Add Student"
        return context

    def form_valid(self, form):
        messages.success(
            self.request,
            "Student created successfully!"
        )

        return super().form_valid(form)


# 4. Student Update View
class StudentUpdateView(UpdateView):
    model = Student
    form_class = StudentForm
    template_name = "students/student_form.html"
    context_object_name = "student"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["page_title"] = "Edit Student"
        return context

    def get_success_url(self):
        return reverse(
            "students:detail",
            kwargs={"pk": self.object.pk}
        )

    def form_valid(self, form):
        messages.success(
            self.request,
            "Student updated successfully!"
        )

        return super().form_valid(form)


# 5. Student Delete View
class StudentDeleteView(DeleteView):
    model = Student
    template_name = "students/student_confirm_delete.html"
    context_object_name = "student"
    success_url = reverse_lazy("students:list")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["enrollment_count"] = (
            self.object.enrollments.count()
        )

        return context

    def form_valid(self, form):
        response = super().form_valid(form)

        messages.success(
            self.request,
            "Student deleted successfully!"
        )

        return response
